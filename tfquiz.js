/* =========================================================
   SOUND TO SPEECH – Trắc nghiệm ĐÚNG / SAI, mỗi câu 20 giây
   · Chế độ "unit": phản hồi + giải thích ngay sau mỗi câu
   · Chế độ "test": làm liên tục, xem đáp án & giải thích khi nộp
   Giám sát rời trang (5 lần → huỷ, làm lại từ đầu), kết quả gửi về GV Hub.
   ========================================================= */
(function () {
  "use strict";
  var C = window.APP_CONFIG, E = window.EXAM, $ = U.$, esc = U.esc;
  var PASS = E.passMark || 6.0, PASS_PCT = Math.round(PASS * 10), MAX_LEAVES = E.maxLeaves || 5, SEC = E.secPerQ || 20;
  var IS_TEST = E.mode === "test", WORD = IS_TEST ? "bài thi" : "bài luyện";
  var SK = "pron_state_" + E.id, STUK = "tp_student_v1";
  var LVN = { NB: "Nhận biết", TH: "Thông hiểu", VD: "Vận dụng", VDC: "Vận dụng cao" };
  var S = null, stu = null, prog = null, tick = null, submitting = false, blurTimer = null, awayFrom = null, awayKind = "", lastRes = null;

  /* ---------- tiện ích ---------- */
  function load(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function persist() { if (S) store(SK, S); }
  function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function shuffle(a, r) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function api(action, data) {
    if (!C.API_URL) return Promise.reject(new Error("Chưa nối GV Hub (API_URL trống)"));
    return fetch(C.API_URL, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify(Object.assign({ action: action, appId: E.id, preview: C.PREVIEW || undefined }, data || {})) })
      .then(function (r) { return r.text(); }).then(function (t) { var j; try { j = JSON.parse(t); } catch (e) { throw new Error("Máy chủ đang quá tải hoặc quá thời gian xử lý"); } if (!j.ok) throw new Error(j.error || "Lỗi máy chủ"); return j.data; });
  }
  function show(id) {
    ["scr-info", "scr-list", "scr-run", "scr-grading", "scr-result"].forEach(function (s) { $("#" + s).classList.toggle("hidden", s !== id); });
    $("#masthead").classList.toggle("hidden", id === "scr-run");
    window.scrollTo(0, 0);
  }
  function lesson(id) { return E.lessons.filter(function (l) { return l.id === id; })[0]; }
  function logEv(type, detail) { if (!S) return; S.events.push({ t: new Date().toISOString(), type: type, detail: detail || "" }); persist(); }
  /* "... {đúng|sai} ..." → câu đúng / câu sai */
  function textOf(q, truth) { return q.s.replace(/\{([^|{}]*)\|([^{}]*)\}/, function (m, a, b) { return truth ? a : b; }); }
  function hl(q, truth) {
    return esc(q.s).replace(/\{([^|{}]*)\|([^{}]*)\}/, function (m, a, b) { return '<span class="hlw">' + (truth ? a : b) + '</span>'; });
  }

  /* ---------- thông tin SV ---------- */
  var sel = $("#fStt");
  for (var i = 1; i <= 300; i++) { var o = document.createElement("option"); o.value = o.textContent = (i < 10 ? "0" : "") + i; sel.appendChild(o); }
  (function () { var sc = $("#fClass"); for (var i = 1; i <= 15; i++) { var o = document.createElement("option"); o.value = o.textContent = "Ngôn ngữ Anh " + i + " (Ngôn ngữ Anh " + String.fromCharCode(64 + i) + ")"; sc.appendChild(o); } })();
  function classCourseOf() { var c = $("#fClass").value, k = $("#fKhoa").value.trim().toUpperCase(); return c && k ? c + " – " + k : ""; }
  function fillClass(cc) { var m = String(cc || "").split(" – "); $("#fClass").value = m[0] || ""; $("#fKhoa").value = m.slice(1).join(" – "); }
  var L0 = E.lessons[0];
  $("#rulesList").innerHTML = [
    "Có <b>" + E.lessons.length + " " + WORD + "</b>, mỗi bài <b>" + L0.qs.length + " câu Đúng/Sai</b>. Mỗi câu chỉ có <b>" + SEC + " giây</b> suy nghĩ – hết giờ tự chuyển câu và tính là sai.",
    IS_TEST ? "Đề gồm <b>60% câu Nhận biết – Thông hiểu</b> và <b>40% câu Vận dụng – Vận dụng cao</b>. Làm liên tục; đáp án và giải thích hiện sau khi nộp."
            : "Trả lời xong mỗi câu sẽ thấy ngay <b>đáp án và giải thích</b>, bấm “Câu tiếp” để sang câu mới. Câu hỏi đi từ dễ đến khó.",
    "Điểm thang 10 (mỗi câu 0,25 điểm). Đạt từ <b>" + PASS.toFixed(1).replace(".", ",") + " điểm (" + PASS_PCT + "%)</b>; chưa đạt nên làm lại – không giới hạn số lần. Mỗi lần làm, thứ tự câu và nội dung Đúng/Sai được xáo lại.",
    "Không rời khỏi trang khi đang làm (chuyển tab, mở ứng dụng khác, tải lại trang). Mỗi lần rời trang bị ghi lại; đến lần thứ <b>" + MAX_LEAVES + "</b> lượt làm <b>bị huỷ và phải làm lại từ đầu</b>."
  ].map(function (x) { return "<li>" + x + "</li>"; }).join("");
  var st0 = load(STUK);
  if (st0) { $("#fName").value = st0.name || ""; $("#fDob").value = st0.dob || ""; $("#fId").value = st0.studentId || ""; fillClass(st0.classCourse); $("#fStt").value = st0.stt || ""; }
  $("#infoForm").addEventListener("submit", function (e) {
    e.preventDefault();
    var s = { name: $("#fName").value.trim().replace(/\s+/g, " "), dob: $("#fDob").value, studentId: $("#fId").value.trim().toUpperCase(), classCourse: classCourseOf(), stt: $("#fStt").value };
    var miss = [];
    if (s.name.split(" ").length < 2) miss.push("họ và tên đầy đủ"); if (!s.dob) miss.push("ngày sinh"); if (s.studentId.length < 4) miss.push("mã sinh viên");
    if (!$("#fClass").value) miss.push("lớp"); if (!$("#fKhoa").value.trim()) miss.push("khoá"); if (!s.stt) miss.push("số thứ tự");
    if (!$("#fAgree").checked) miss.push("xác nhận quy định");
    if (miss.length) { $("#infoErr").textContent = "Vui lòng điền/chọn: " + miss.join(", ") + "."; return; }
    $("#infoErr").textContent = ""; stu = s; store(STUK, s); openList();
  });
  $("#btnChange").onclick = function () { show("scr-info"); };

  /* ---------- danh sách bài ---------- */
  function openList() {
    show("scr-list");
    $("#whoLine").textContent = stu.name + " · " + stu.studentId + " · STT " + stu.stt;
    $("#lessons").innerHTML = '<div class="spinner"></div>'; $("#listErr").textContent = "";
    api("progress", { studentId: stu.studentId, dob: stu.dob }).then(function (p) { prog = p; renderList(); })
      .catch(function (e) { $("#listErr").textContent = "Không tải được tiến độ (" + e.message + "). Bạn vẫn có thể làm bài."; prog = { lessons: [] }; renderList(); });
  }
  function renderList() {
    $("#lessons").innerHTML = E.lessons.map(function (l, i) {
      var p = prog.lessons.filter(function (x) { return x.id === l.id; })[0] || { unlocked: true };
      var unlocked = E.openAll || p.unlocked;
      var status = p.passed ? '<span class="pill ok">✓ Đạt – cao nhất ' + Number(p.best).toFixed(1) + ' điểm</span>'
        : p.attempts ? '<span class="pill bad">Chưa đạt – cao nhất ' + Number(p.best).toFixed(1) + ' điểm · ' + p.attempts + ' lần</span>'
        : '<span class="pill">Chưa làm</span>';
      var btn = unlocked ? '<button class="btn sm' + (p.passed ? " ghost" : "") + '" data-l="' + l.id + '">' + (p.passed || p.attempts ? "Làm lại" : "Bắt đầu") + '</button>' : "";
      var title = IS_TEST ? l.title : l.title.replace(/^Unit (\d+): /, "");
      var num = IS_TEST ? (i + 1) : l.id.replace(/^U0?/, "");
      return '<div class="lesson ' + (p.passed ? "done" : "") + '"><div class="num">' + (p.passed ? "✓" : num) + '</div><div class="info"><b>' + (IS_TEST ? "" : "Unit " + num + " · ") + esc(title) + '</b>' +
        '<div class="muted small">' + esc(l.desc) + '</div><div class="small" style="margin-top:4px">' + l.qs.length + ' câu · ' + SEC + ' giây/câu · ' + status + '</div></div>' + btn + '</div>';
    }).join("");
    Array.prototype.forEach.call(document.querySelectorAll("#lessons button[data-l]"), function (b) { b.onclick = function () { startLesson(b.dataset.l, b); }; });
  }
  function startLesson(lid, btn) {
    if (btn) { btn.disabled = true; btn.textContent = "Đang mở…"; }
    var L = lesson(lid);
    api("start", { student: stu, lesson: lid }).then(function (r) {
      var seed = Math.floor(Math.random() * 1e9), rr = rng(seed);
      /* xáo trong từng mức độ (NB → TH → VD → VDC), chọn ngẫu nhiên phiên bản Đúng/Sai */
      var order = [];
      ["NB", "TH", "VD", "VDC"].forEach(function (lv) {
        order = order.concat(shuffle(L.qs.map(function (q, i) { return q.lv === lv ? i : -1; }).filter(function (i) { return i >= 0; }), rr));
      });
      var variant = L.qs.map(function () { return rr() < 0.5; });
      S = { phase: "run", lesson: lid, student: stu, sessionId: r.sessionId, startedAt: r.startedAt, attemptNo: r.attemptNo,
        liveRow: r.liveRow || 0, deadline: Date.now() + L.durationMin * 60000, order: order, variant: variant, idx: 0, qStart: Date.now(), fb: false, answers: {}, leaves: 0, events: [] };
      logEv("start", L.title + " – lần " + r.attemptNo); persist(); enterRun();
    }).catch(function (e) { alert(e.message); if (btn) { btn.disabled = false; btn.textContent = "Bắt đầu"; } });
  }

  /* ---------- báo cho GV biết đang làm bài (mỗi 30 giây + khi có thay đổi) ---------- */
  var lastBeat = 0, beatT = null;
  function beat(status, now) {
    if (!S || !C.API_URL || C.PREVIEW) return;
    clearTimeout(beatT);
    if (!now && Date.now() - lastBeat < 8000) { beatT = setTimeout(function () { beat(status, true); }, 8000); return; }
    lastBeat = Date.now();
    var k = counts();
    try {
      fetch(C.API_URL, { method: "POST", keepalive: true, headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify({ action: "beat", appId: E.id, sessionId: S.sessionId, row: S.liveRow, done: k.n, total: lesson(S.lesson).qs.length, correct: k.ok, leaves: S.leaves,
          status: status || (IS_TEST ? "Đang làm câu " : "Đang luyện câu ") + Math.min(S.idx + 1, lesson(S.lesson).qs.length) }) })
        .then(function (r) { return r.json(); }).then(function (j) { if (j && j.data && j.data.row && S) S.liveRow = j.data.row; }).catch(function () {});
    } catch (e) {}
  }
  setInterval(function () { if (S && S.phase === "run" && Date.now() - lastBeat > 30000) beat("", true); }, 5000);

  /* ---------- làm bài ---------- */
  function enterRun() {
    var L = lesson(S.lesson);
    show("scr-run");
    $("#exName").textContent = S.student.name;
    $("#exMeta").textContent = S.student.studentId + " · " + (IS_TEST ? L.title : L.title.split(":")[0]) + " · Lần " + S.attemptNo;
    updLeaves(); clearInterval(tick); tick = setInterval(loop, 200); beat("", true);
    renderQ();
  }
  function cur() { var L = lesson(S.lesson), qi = S.order[S.idx]; return { L: L, q: L.qs[qi], qi: qi, truth: S.variant[qi] }; }
  function counts() { var ok = 0, n = 0; Object.keys(S.answers).forEach(function (k) { n++; if (S.answers[k].ok) ok++; }); return { ok: ok, n: n }; }
  function renderQ() {
    var L = lesson(S.lesson);
    if (S.idx >= L.qs.length) return finish();
    var c = cur(), k = counts();
    $("#progBar").style.width = (S.idx / L.qs.length * 100) + "%";
    $("#scorePill").textContent = IS_TEST ? "Câu " + (S.idx + 1) + "/" + L.qs.length : "✓ " + k.ok + "/" + k.n;
    var ans = S.answers[c.q.id];
    var h = '<div class="qtop"><span class="qcount">Câu ' + (S.idx + 1) + '/' + L.qs.length + '</span><span class="lvtag lv-' + c.q.lv + '">' + LVN[c.q.lv] + '</span></div>' +
      '<div class="qring"><svg viewBox="0 0 44 44"><circle cx="22" cy="22" r="19" class="rbg"/><circle cx="22" cy="22" r="19" class="rfg" id="ringFg"/></svg><b id="qsec">' + SEC + '</b></div>' +
      '<div class="stmt">' + esc(textOf(c.q, c.truth)) + '</div>' +
      '<div class="tfbtns"><button class="tfb t" id="bT"><span>ĐÚNG</span><small>True · phím Đ / ←</small></button><button class="tfb f" id="bF"><span>SAI</span><small>False · phím S / →</small></button></div><div id="fbk"></div>';
    $("#qbox").innerHTML = h;
    $("#bT").onclick = function () { answer(true); }; $("#bF").onclick = function () { answer(false); };
    if (ans) showFb(c, ans);
    loop();
  }
  function answer(v) {
    if (!S || S.phase !== "run") return;
    var c = cur();
    if (S.answers[c.q.id]) return;
    var ok = v === c.truth;
    S.answers[c.q.id] = { given: v, ok: ok, timeout: false, ms: Date.now() - S.qStart };
    after(c);
  }
  function timeout() {
    var c = cur();
    if (S.answers[c.q.id]) return;
    S.answers[c.q.id] = { given: null, ok: false, timeout: true, ms: SEC * 1000 };
    logEv("timeout", c.q.id);
    after(c);
  }
  function after(c) {
    beat();
    if (IS_TEST) { S.idx++; S.qStart = Date.now(); persist(); flash(S.answers[c.q.id]); renderQ(); return; }
    S.fb = true; persist(); showFb(c, S.answers[c.q.id]);
  }
  function flash(a) { var b = $("#qbox"); if (!b) return; b.classList.remove("blink"); void b.offsetWidth; b.classList.add("blink"); }
  function showFb(c, a) {
    $("#bT").disabled = $("#bF").disabled = true;
    $("#bT").classList.toggle("picked", a.given === true); $("#bF").classList.toggle("picked", a.given === false);
    (c.truth ? $("#bT") : $("#bF")).classList.add("right");
    $(".qring").classList.add("done");
    var k = counts(); $("#scorePill").textContent = "✓ " + k.ok + "/" + k.n;
    $("#fbk").innerHTML = '<div class="fb ' + (a.ok ? "ok" : "bad") + '">' + (a.timeout ? "⏰ Hết " + SEC + " giây! " : "") + (a.ok ? "✓ Chính xác!" : "✗ Chưa đúng.") +
      ' Câu này <b>' + (c.truth ? "ĐÚNG" : "SAI") + '</b>.' + (c.truth ? "" : '<div class="small" style="margin-top:4px">Câu đúng phải là: ' + hl(c.q, true) + '</div>') +
      '<div class="small" style="margin-top:6px">💡 ' + esc(c.q.x) + '</div></div>' +
      '<div class="row" style="justify-content:flex-end;margin-top:12px"><button class="btn" id="btnNextQ">' + (S.idx + 1 < lesson(S.lesson).qs.length ? "Câu tiếp →" : "Nộp & xem kết quả") + '</button></div>';
    $("#btnNextQ").onclick = nextQ; $("#btnNextQ").focus();
  }
  function nextQ() { if (!S || !S.fb) return; S.fb = false; S.idx++; S.qStart = Date.now(); persist(); renderQ(); }
  function loop() {
    if (!S || S.phase !== "run") return;
    var now = Date.now(), left = Math.max(0, S.deadline - now), sec = Math.floor(left / 1000), mm = Math.floor(sec / 60), ss = sec % 60;
    var el = $("#timer"); el.textContent = (mm < 10 ? "0" : "") + mm + ":" + (ss < 10 ? "0" : "") + ss;
    el.className = "timer" + (sec <= 60 ? " crit" : sec <= 180 ? " low" : "");
    if (left <= 0) return autoSubmit("Hết thời gian làm bài");
    if (S.fb || S.idx >= lesson(S.lesson).qs.length) return;
    var qleft = Math.max(0, SEC * 1000 - (now - S.qStart)), qs = Math.ceil(qleft / 1000);
    var t = $("#qsec"), ring = $("#ringFg");
    if (t) { t.textContent = qs; $(".qring").className = "qring" + (qs <= 5 ? " crit" : qs <= 10 ? " low" : ""); }
    if (ring) ring.style.strokeDashoffset = String(119.4 * (1 - qleft / (SEC * 1000)));
    if (qleft <= 0) timeout();
  }

  /* ---------- nộp ---------- */
  function itemsOut() {
    var L = lesson(S.lesson);
    return S.order.map(function (qi) {
      var q = L.qs[qi], t = S.variant[qi], a = S.answers[q.id];
      return { id: q.id, kind: q.lv, correct: !!(a && a.ok), given: !a ? "(chưa làm)" : a.timeout ? "Hết giờ" : a.given ? "Đúng" : "Sai",
        expected: ((t ? "Đúng" : "Sai") + " – " + q.x).slice(0, 200), prompt: textOf(q, t).slice(0, 200) };
    });
  }
  function finish() { if (!submitting) submit(false, ""); }
  function submit(auto, reason) {
    if (submitting || !S) return;
    submitting = true; clearInterval(tick);
    logEv(auto ? "auto_submit" : "submit", reason || "Nộp bài");
    S.phase = "submitting";
    S.review = { lesson: S.lesson, order: S.order, variant: S.variant, answers: S.answers };
    S.payload = { sessionId: S.sessionId, startedAt: S.startedAt, student: S.student, lesson: S.lesson, practice: itemsOut(), leaves: S.leaves, events: S.events, autoSubmitted: auto, autoReason: reason };
    persist(); send();
  }
  function send() {
    show("scr-grading"); $("#gradeErr").textContent = ""; $("#btnRetrySubmit").classList.add("hidden");
    api("submit", S.payload).then(function (res) { var rv = S.review; stu = S.student; S = null; localStorage.removeItem(SK); submitting = false; showResult(res, rv); })
      .catch(function (e) { $("#gradeErr").textContent = "Chưa nộp được: " + e.message + ". Kết quả vẫn lưu trên máy – kiểm tra mạng rồi bấm thử lại."; $("#btnRetrySubmit").classList.remove("hidden"); });
  }
  $("#btnRetrySubmit").onclick = send;

  function showResult(r, rv) {
    show("scr-result");
    var L = lesson(r.lesson), g = r.grading, score = r.finalScore != null ? r.finalScore : g.total, passed = r.passed;
    var by = {}; ["NB", "TH", "VD", "VDC"].forEach(function (lv) { by[lv] = { ok: 0, n: 0 }; });
    rv.order.forEach(function (qi) { var q = L.qs[qi], a = rv.answers[q.id]; by[q.lv].n++; if (a && a.ok) by[q.lv].ok++; });
    var idx = E.lessons.map(function (l) { return l.id; }).indexOf(r.lesson), next = E.lessons[idx + 1];
    var h = ['<div class="card"><div class="scorehero"><div class="bigscore ' + (passed ? "" : "fail") + '">' + Number(score).toFixed(1) + '</div><div>',
      '<div class="muted small">' + esc(L.title) + '</div>',
      '<div class="verdict ' + (passed ? "ok" : "fail") + '">' + (passed ? "ĐẠT" : "CHƯA ĐẠT – NÊN LÀM LẠI") + '</div>',
      '<div>Đúng <b>' + g.correct + '/' + g.n + '</b> câu (' + g.percent + '%) · Thang điểm 10 · Mức đạt ' + PASS.toFixed(1) + '</div>',
      '<div class="muted small">' + esc(r.student.name) + ' · Mã SV ' + esc(r.student.studentId) + ' · Lần thứ ' + r.attemptNo + ' · ' + r.durationMin + ' phút' + (r.leaves ? ' · Rời trang ' + r.leaves + ' lần' : '') + '</div>'];
    if (r.autoSubmitted) h.push('<div class="pill bad" style="display:inline-block;margin-top:6px">Tự động nộp: ' + esc(r.autoReason) + '</div>');
    if (r.preview) h.push('<div class="pill warn" style="display:inline-block;margin-top:6px">Bài XEM THỬ của giảng viên – không lưu</div>');
    h.push('</div></div><div class="kinds">' + ["NB", "TH", "VD", "VDC"].filter(function (lv) { return by[lv].n; }).map(function (lv) {
      var b = by[lv], p = Math.round(b.ok / b.n * 100);
      return '<div class="kind"><span>' + LVN[lv] + '</span><b class="' + (p >= PASS_PCT ? "okc" : "badc") + '">' + b.ok + '/' + b.n + '</b></div>';
    }).join("") + '</div>');
    h.push('<div class="row no-print" style="margin-top:14px">' + (next ? '<button class="btn ' + (passed ? "ok" : "ghost") + '" id="btnNext">' + esc(IS_TEST ? next.title : next.title.split(":")[0]) + ' →</button>' : "") +
      '<button class="btn ' + (passed ? "ghost" : "danger") + '" id="btnRedo">Làm lại ' + (IS_TEST ? "đề" : "unit") + ' này</button><button class="btn ghost" id="btnList">Danh sách</button></div></div>');
    var wrongN = rv.order.filter(function (qi) { var a = rv.answers[L.qs[qi].id]; return !(a && a.ok); }).length;
    h.push('<div class="card"><div class="row"><h2 style="margin:0">Xem lại bài làm</h2><div class="spacer"></div><label class="check small"><input type="checkbox" id="onlyWrong"' + (wrongN ? " checked" : "") + '> Chỉ câu sai (' + wrongN + ')</label></div><div id="revList" style="margin-top:10px"></div></div>');
    $("#resultBox").innerHTML = h.join("");
    function drawRev() {
      var only = $("#onlyWrong").checked;
      $("#revList").innerHTML = rv.order.map(function (qi, n) {
        var q = L.qs[qi], t = rv.variant[qi], a = rv.answers[q.id], ok = !!(a && a.ok);
        if (only && ok) return "";
        var given = !a ? "(chưa làm)" : a.timeout ? "⏰ Hết giờ" : a.given ? "Đúng" : "Sai";
        return '<div class="vq ' + (ok ? "ok" : "bad") + '"><div class="vqh"><span class="vqn">Câu ' + (n + 1) + ' · ' + LVN[q.lv] + '</span><span class="small ' + (ok ? "okc" : "badc") + '">' + (ok ? "✓ Đúng" : "✗ Sai") + '</span></div>' +
          '<div class="vqp stmt-sm">' + esc(textOf(q, t)) + '</div>' +
          '<div class="small">Bạn chọn: <b>' + given + '</b> · Đáp án: <b>' + (t ? "ĐÚNG" : "SAI") + '</b></div>' +
          (t ? "" : '<div class="small">Câu đúng: ' + hl(q, true) + '</div>') +
          '<div class="small muted" style="margin-top:4px">💡 ' + esc(q.x) + '</div></div>';
      }).join("") || '<p class="muted">Không có câu sai – tuyệt vời!</p>';
    }
    $("#onlyWrong").onchange = drawRev; drawRev();
    var b;
    if ((b = $("#btnNext"))) b.onclick = function () { startLesson(next.id, b); };
    $("#btnRedo").onclick = function () { startLesson(r.lesson, $("#btnRedo")); };
    $("#btnList").onclick = openList;
  }

  /* ---------- giám sát rời trang ---------- */
  function updLeaves() { var p = $("#leavePill"); p.textContent = (window.innerWidth < 520 ? "⚠ " : "Rời trang: ") + S.leaves + "/" + MAX_LEAVES; p.className = "pill" + (S.leaves >= MAX_LEAVES - 1 ? " bad" : S.leaves ? " warn" : ""); }
  function away(kind) { if (!S || S.phase !== "run" || awayFrom) return; awayFrom = Date.now(); awayKind = kind; logEv("leave_start", kind); beat("⚠ Rời trang: " + kind, true); }
  function back() { if (!S || S.phase !== "run" || !awayFrom) return; var secs = Math.round((Date.now() - awayFrom) / 1000); awayFrom = null; registerLeave(awayKind + " (" + secs + " giây)"); }
  function registerLeave(desc) {
    S.leaves++; logEv("leave", desc); updLeaves(); beat("Quay lại sau khi rời trang (lần " + S.leaves + ")", true);
    if (S.leaves >= MAX_LEAVES) { voidAttempt(); return; }
    $("#warnText").innerHTML = "Hệ thống ghi nhận bạn đã rời khỏi trang: <b>" + esc(desc) + "</b>.<br>Lần thứ <b>" + S.leaves + "/" + MAX_LEAVES + "</b>. Đồng hồ từng câu vẫn chạy khi bạn rời trang. Đến lần thứ " + MAX_LEAVES + " bài sẽ <b>bị huỷ và phải làm lại từ đầu</b>.";
    $("#mWarn").classList.remove("hidden");
  }
  function voidAttempt() {
    if (submitting || !S) return;
    submitting = true; clearInterval(tick); logEv("void", "Rời trang " + S.leaves + " lần – huỷ bài");
    var lid = S.lesson, payload = { sessionId: S.sessionId, startedAt: S.startedAt, student: S.student, lesson: S.lesson, practice: itemsOut(), leaves: S.leaves, events: S.events,
      autoSubmitted: true, autoReason: "Rời trang " + S.leaves + " lần – bài bị huỷ, làm lại từ đầu", voided: true };
    stu = S.student; S.phase = "voided"; persist();
    $("#warnText").innerHTML = "Bạn đã rời khỏi trang <b>" + S.leaves + " lần</b>. Theo quy định, <b>lượt làm này bị huỷ</b> và bạn phải <b>làm lại từ đầu</b>.";
    var btn = $("#btnWarnOk"); btn.textContent = "Đang ghi nhận…"; btn.disabled = true; $("#mWarn").classList.remove("hidden");
    var go = function () {
      try { localStorage.removeItem(SK); } catch (e) {}
      S = null; submitting = false; btn.disabled = false; btn.textContent = "Làm lại từ đầu";
      btn.onclick = function () { $("#mWarn").classList.add("hidden"); btn.textContent = "Tôi hiểu, quay lại làm bài"; btn.onclick = function () { $("#mWarn").classList.add("hidden"); }; show("scr-list"); startLesson(lid, null); };
    };
    api("submit", payload).then(go, go);
  }
  function autoSubmit(reason) { if (submitting) return; $("#mWarn").classList.add("hidden"); U.toast("Bài được tự động nộp: " + reason, 6000); submit(true, reason); }
  $("#btnWarnOk").onclick = function () { $("#mWarn").classList.add("hidden"); };
  $("#btnQuit").onclick = function () { if (confirm("Nộp bài ngay bây giờ? Các câu chưa làm sẽ tính là sai.")) submit(false, "Nộp sớm"); };
  document.addEventListener("keydown", function (e) {
    if (!S || S.phase !== "run" || !$("#mWarn").classList.contains("hidden")) return;
    var k = e.key.toLowerCase();
    if (S.fb) { if (k === "enter" || k === " ") { e.preventDefault(); nextQ(); } return; }
    if (k === "arrowleft" || k === "đ" || k === "d" || k === "t") { e.preventDefault(); answer(true); }
    else if (k === "arrowright" || k === "s" || k === "f") { e.preventDefault(); answer(false); }
  });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") { clearTimeout(blurTimer); away("Chuyển tab / ứng dụng khác"); } else back(); });
  window.addEventListener("blur", function () { clearTimeout(blurTimer); blurTimer = setTimeout(function () { if (document.visibilityState === "visible" && !document.hasFocus()) away("Rời khỏi cửa sổ làm bài"); }, 700); });
  window.addEventListener("focus", function () { clearTimeout(blurTimer); if (document.visibilityState === "visible") back(); });
  window.addEventListener("beforeunload", function (e) { if (S && S.phase === "run") { persist(); e.preventDefault(); e.returnValue = "Bạn đang làm bài."; return e.returnValue; } });
  ["copy", "cut", "paste", "contextmenu"].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (!S || S.phase !== "run") return; e.preventDefault(); }, true);
  });

  /* ---------- khởi động ---------- */
  var saved = load(SK);
  if (saved && saved.phase === "run") { S = saved; stu = S.student; if (Date.now() >= S.deadline) { enterRun(); autoSubmit("Hết thời gian làm bài"); } else { enterRun(); registerLeave("Tải lại / mở lại trang"); } }
  else if (saved && saved.phase === "voided") { localStorage.removeItem(SK); show("scr-info"); }
  else if (saved && saved.phase === "submitting") { S = saved; stu = S.student; submitting = true; send(); }
  else show("scr-info");
})();
