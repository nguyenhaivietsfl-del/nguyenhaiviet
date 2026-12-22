/* =========================================================
   READING WRITING 1 – Writing Skills (bản GitHub, nối GV Hub)
   · 45 phút · đếm từ · lưu nháp · tự nộp khi hết giờ
   · Giám sát: rời tab / thoát toàn màn hình / chia đôi màn hình → cảnh báo đỏ, ghi lại, KHÔNG tự nộp
   · Vi phạm lần 1 không trừ; từ lần 2 mỗi lần trừ 0,2 điểm (máy chủ tính)
   · Báo tiến độ (số từ, vi phạm) về GV Hub mỗi 30 giây để GV theo dõi trực tiếp
   ========================================================= */
(function () {
  "use strict";
  var C = window.APP_CONFIG || {}, E = window.EXAM;
  var TIME_MIN = E.timeMin || 45, PEN = E.penaltyPerViolation || 0.2, FREE = E.freeViolations == null ? 1 : E.freeViolations;
  var SK = "rw1_state_v2", STUK = "tp_student_v1";
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;" }[m]; }); };
  var fmt = function (s) { s = Math.max(0, Math.floor(s)); return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); };
  var countWords = function (s) { var t = String(s || "").trim(); return t ? t.split(/\s+/).filter(Boolean).length : 0; };
  var penaltyOf = function (n) { return n > FREE ? Math.round((n - FREE) * PEN * 10) / 10 : 0; };
  var isMobile = function () { return /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent || ""); };
  var MAJORS = { "Ngôn ngữ Anh": range(20, "Ngôn ngữ Anh "), "Sư phạm Anh": range(5, "SPA "), "Ngôn ngữ Trung": ["Ngôn ngữ Trung – Anh"], "Ngôn ngữ Pháp": ["Ngôn ngữ Pháp – Anh"] };
  function range(n, p) { var a = []; for (var i = 1; i <= n; i++) a.push(p + i); return a; }
  function lesson(id) { return E.lessons.filter(function (l) { return l.id === id; })[0]; }

  var S = null, tick = null, wakeLock = null, hiddenAt = 0, wakeHeldAtHide = false, suppressFs = false, lastWarn = 0, lastBeat = 0, beatT = null, submitting = false;

  function api(action, data) {
    if (!C.API_URL) return Promise.reject(new Error("Chưa nối GV Hub"));
    return fetch(C.API_URL, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify(Object.assign({ action: action, appId: E.id, preview: C.PREVIEW || undefined }, data || {})) })
      .then(function (r) { return r.text(); }).then(function (t) {
        var j; try { j = JSON.parse(t); } catch (e) { throw new Error("Máy chủ đang quá tải hoặc quá thời gian xử lý – thử lại sau ít phút"); }
        if (!j.ok) throw new Error(j.error || "Lỗi máy chủ"); return j.data;
      });
  }
  function persist() { try { if (S) { S.writing = $("writingBox").value; localStorage.setItem(SK, JSON.stringify(S)); } } catch (e) {} }

  /* ---------- trang & form ---------- */
  Array.prototype.forEach.call(document.querySelectorAll(".nav-btn[data-page]"), function (b) {
    b.onclick = function () { showPage(b.dataset.page, b); };
  });
  function showPage(id, btn) {
    Array.prototype.forEach.call(document.querySelectorAll(".page"), function (x) { x.classList.add("hidden"); });
    $(id).classList.remove("hidden");
    Array.prototype.forEach.call(document.querySelectorAll(".nav-btn"), function (x) { x.classList.toggle("active", x === btn || x.dataset.page === id); });
  }
  $("major").innerHTML = '<option value="">-- Chọn ngành --</option>' + Object.keys(MAJORS).map(function (m) { return "<option>" + esc(m) + "</option>"; }).join("");
  $("major").onchange = function () {
    var arr = MAJORS[this.value] || [];
    $("specialization").innerHTML = '<option value="">-- Chọn --</option>' + arr.map(function (x) { return "<option>" + esc(x) + "</option>"; }).join("");
  };
  $("stt").innerHTML = '<option value="">-- Chọn STT --</option>' + range(300, "").map(function (n) { var v = (n.length < 2 ? "0" : "") + n; return '<option value="' + v + '">' + v + "</option>"; }).join("");
  $("topicCode").innerHTML = '<option value="">-- Chọn đề viết --</option>' + E.lessons.map(function (t) { return '<option value="' + t.id + '">' + t.id + " · " + esc(t.title) + " · " + t.minWords + "+ words</option>"; }).join("");
  $("topicCode").onchange = function () {
    var t = lesson(this.value), p = $("topicPreview");
    p.classList.toggle("hidden", !t);
    p.innerHTML = t ? "<b>" + esc(t.id + " · " + t.title) + "</b><br>" + esc(t.prompt) + "<br><b>Tối thiểu: " + t.minWords + " từ</b>" : "";
  };
  (function prefill() {
    var st; try { st = JSON.parse(localStorage.getItem(STUK)); } catch (e) {}
    if (!st) return;
    $("studentName").value = st.name || ""; $("dob").value = st.dob || ""; $("studentId").value = st.studentId || ""; $("stt").value = st.stt || "";
    if (st.major) { $("major").value = st.major; $("major").onchange(); $("specialization").value = st.group || ""; }
    if (st.khoa) $("khoa").value = st.khoa;
    $("historyId").value = st.studentId || ""; $("historyDob").value = st.dob || "";
  })();

  /* ---------- bắt đầu ---------- */
  $("startBtn").onclick = function () {
    var miss = [], t = lesson($("topicCode").value);
    var st = { name: $("studentName").value.trim().replace(/\s+/g, " "), dob: $("dob").value, studentId: $("studentId").value.trim().toUpperCase(),
      major: $("major").value, group: $("specialization").value, khoa: $("khoa").value.trim().toUpperCase(), stt: $("stt").value };
    if (st.name.split(" ").length < 2) miss.push("họ và tên đầy đủ"); if (!st.dob) miss.push("ngày sinh"); if (st.studentId.length < 4) miss.push("mã sinh viên");
    if (!st.major) miss.push("ngành"); if (!st.group) miss.push("lớp / nhóm"); if (!st.khoa) miss.push("khoá"); if (!st.stt) miss.push("số thứ tự"); if (!t) miss.push("đề viết");
    if (miss.length) { $("startErr").textContent = "Vui lòng điền/chọn: " + miss.join(", ") + "."; return; }
    $("startErr").textContent = "";
    try { localStorage.setItem(STUK, JSON.stringify(st)); } catch (e) {}
    var student = { name: st.name, dob: st.dob, studentId: st.studentId, classCourse: st.group + " – " + st.khoa + " (" + st.major + ")", stt: st.stt };
    var btn = $("startBtn"); btn.disabled = true; btn.textContent = "Đang mở đề…";
    api("start", { student: student, lesson: t.id }).then(function (r) {
      S = { phase: "write", lesson: t.id, student: student, sessionId: r.sessionId, liveRow: r.liveRow || 0, startedAt: r.startedAt, attemptNo: r.attemptNo,
        deadline: Date.now() + TIME_MIN * 60000, warnings: 0, log: [], events: [{ t: new Date().toISOString(), type: "start", detail: t.id + " – lần " + r.attemptNo }],
        writing: "", baseW: window.innerWidth, baseH: window.innerHeight, fsEver: false };
      persist(); enterWriting(true);
    }).catch(function (e) { $("startErr").textContent = e.message; })
      .then(function () { btn.disabled = false; btn.textContent = "BẮT ĐẦU VIẾT 🌸✏️"; });
  };

  function enterWriting(fresh) {
    var t = lesson(S.lesson);
    showPage("writePage");
    $("startCard").classList.add("hidden"); $("resultArea").classList.add("hidden"); $("writingArea").classList.remove("hidden");
    $("activeTopic").textContent = t.id + " · " + t.title; $("promptTitle").textContent = t.title; $("promptText").textContent = t.prompt;
    $("minWords").textContent = t.minWords; $("promptMinWords").textContent = t.minWords;
    $("writingBox").value = S.writing || "";
    updateWords(); renderTop(); clearInterval(tick); tick = setInterval(loop, 500);
    if (fresh) tryFullscreen();
    requestWake(); beat("", true);
    window.scrollTo(0, 0);
  }
  function loop() {
    if (!S || S.phase !== "write") return;
    var left = (S.deadline - Date.now()) / 1000;
    $("timer").textContent = fmt(left); $("timer").classList.toggle("timer-low", left <= 300);
    if (left <= 0) submit(true, "Hết " + TIME_MIN + " phút");
    if (Date.now() - lastBeat > 30000) beat("", true);
  }
  function renderTop() {
    $("warningCount").textContent = S.warnings;
    var p = penaltyOf(S.warnings); $("penaltyTop").textContent = p ? "(−" + p.toFixed(1) + " đ)" : "";
  }
  function updateWords() {
    var wc = countWords($("writingBox").value), min = lesson(S.lesson).minWords, s = $("lengthStatus");
    $("wordCount").textContent = wc;
    if (wc >= min) { s.textContent = "Đã đạt số từ tối thiểu 🌟"; s.classList.add("good"); }
    else { s.textContent = "Còn " + (min - wc) + " từ để đạt yêu cầu"; s.classList.remove("good"); }
    return wc;
  }
  var saveT = null;
  $("writingBox").addEventListener("input", function () {
    if (!S || S.phase !== "write") return;
    updateWords(); clearTimeout(saveT); saveT = setTimeout(persist, 600); beat();
  });
  $("writingBox").addEventListener("paste", function (e) {
    if (!S || S.phase !== "write") return;
    var txt = (e.clipboardData && e.clipboardData.getData("text")) || "";
    if (txt.length > 30) { S.events.push({ t: new Date().toISOString(), type: "paste", detail: "Dán " + countWords(txt) + " từ vào ô viết" }); persist(); }
  });

  /* ---------- báo tiến độ cho GV ---------- */
  function beat(status, now) {
    if (!S || S.phase !== "write" || !C.API_URL || C.PREVIEW) return;
    clearTimeout(beatT);
    if (!now && Date.now() - lastBeat < 15000) { beatT = setTimeout(function () { beat(status, true); }, 15000); return; }
    lastBeat = Date.now();
    var wc = countWords($("writingBox").value);
    try {
      fetch(C.API_URL, { method: "POST", keepalive: true, headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify({ action: "beat", appId: E.id, sessionId: S.sessionId, row: S.liveRow, done: wc, total: lesson(S.lesson).minWords, correct: 0, leaves: S.warnings,
          status: status || ("Đang viết – " + wc + " từ, còn " + Math.max(0, Math.round((S.deadline - Date.now()) / 60000)) + " phút") }) })
        .then(function (r) { return r.json(); }).then(function (j) { if (j && j.data && j.data.row && S) S.liveRow = j.data.row; }).catch(function () {});
    } catch (e) {}
  }

  /* ---------- giám sát ---------- */
  function warn(reason) {
    if (!S || S.phase !== "write") return;
    var now = Date.now(); if (now - lastWarn < 1500) return; lastWarn = now;
    S.warnings++; S.log.push({ time: new Date().toISOString(), reason: reason });
    S.events.push({ t: new Date().toISOString(), type: "violation", detail: "Lần " + S.warnings + ": " + reason });
    var p = penaltyOf(S.warnings);
    $("warningReason").textContent = reason;
    $("warningCountText").innerHTML = "Vi phạm lần <b>" + S.warnings + "</b>. " + (S.warnings <= FREE ? "Lần đầu chưa trừ điểm – từ lần sau mỗi lần trừ " + PEN.toString().replace(".", ",") + " điểm."
      : 'Tổng điểm bị trừ: <span class="pen">−' + p.toFixed(1).replace(".", ",") + " điểm</span>");
    $("warningOverlay").classList.remove("hidden"); renderTop(); persist();
    beat("⚠ Rời trang: " + reason, true);
  }
  function typing() { var el = document.activeElement, tag = el && (el.tagName || "").toUpperCase(); return tag === "TEXTAREA" || tag === "INPUT" || tag === "SELECT"; }
  function requestWake() {
    if (!S || S.phase !== "write" || !("wakeLock" in navigator) || wakeLock) return;
    navigator.wakeLock.request("screen").then(function (l) { wakeLock = l; l.addEventListener("release", function () { wakeLock = null; }); }).catch(function () { wakeLock = null; });
  }
  function releaseWake() { try { if (wakeLock) wakeLock.release(); } catch (e) {} wakeLock = null; }
  function tryFullscreen() {
    try { var d = document.documentElement; if (d.requestFullscreen && !document.fullscreenElement) { var p = d.requestFullscreen(); if (p && p.then) p.then(function () { if (S) S.fsEver = true; }).catch(function () {}); } } catch (e) {}
  }
  document.addEventListener("visibilitychange", function () {
    if (!S || S.phase !== "write") return;
    if (document.hidden) {
      hiddenAt = Date.now(); wakeHeldAtHide = !!wakeLock;
      if (isMobile()) { suppressFs = true; return; }
      warn("Bạn đã rời/ẩn tab hoặc mở sang tab khác."); return;
    }
    requestWake();
    if (isMobile() && hiddenAt) {
      var ms = Date.now() - hiddenAt; hiddenAt = 0; suppressFs = false;
      /* Màn hình được giữ sáng (Wake Lock) mà trang vẫn bị ẩn ≥ 5 giây → SV đã chuyển sang ứng dụng/tab khác.
         Nếu trình duyệt không hỗ trợ giữ sáng thì coi như điện thoại tự tắt màn hình → không tính. */
      if (wakeHeldAtHide && ms >= 5000) warn("Bạn đã rời khỏi trang làm bài " + Math.round(ms / 1000) + " giây (chuyển ứng dụng / tab khác).");
      tryFullscreen(); return;
    }
    hiddenAt = 0;
  });
  window.addEventListener("blur", function () {
    if (!S || S.phase !== "write" || isMobile()) return;
    setTimeout(function () { if (!S || S.phase !== "write") return; if (document.hidden || !document.hasFocus()) warn("Bạn đã rời khỏi cửa sổ làm bài (chuyển sang cửa sổ/ứng dụng khác)."); }, 300);
  });
  document.addEventListener("fullscreenchange", function () {
    if (!S || S.phase !== "write") return;
    if (document.fullscreenElement) { S.fsEver = true; return; }
    if (!S.fsEver || document.hidden) return;
    if (suppressFs) { suppressFs = false; return; }
    if (isMobile()) return;
    warn("Bạn đã thoát chế độ toàn màn hình.");
  });
  window.addEventListener("resize", function () {
    if (!S || S.phase !== "write" || typing() || isMobile()) return;
    if (!S.baseW || S.baseW < 850) return;
    var dw = Math.abs(window.innerWidth - S.baseW) / S.baseW, dh = Math.abs(window.innerHeight - S.baseH) / S.baseH;
    if (document.fullscreenElement) { S.baseW = window.innerWidth; S.baseH = window.innerHeight; return; }
    if (dw > 0.25 || dh > 0.35) warn("Kích thước cửa sổ thay đổi lớn – có thể bạn đang chia đôi màn hình hoặc thu nhỏ cửa sổ.");
  });
  ["copy", "cut", "paste"].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (S && S.phase === "write" && !(e.target && e.target.closest && e.target.closest("#writingArea"))) e.preventDefault(); });
  });
  window.addEventListener("beforeunload", function (e) { if (S && S.phase === "write") { persist(); e.preventDefault(); e.returnValue = ""; } });

  /* ---------- nộp ---------- */
  $("submitBtn").onclick = function () {
    var wc = countWords($("writingBox").value), min = lesson(S.lesson).minWords;
    if (!confirm("Nộp bài ngay bây giờ?" + (wc < min ? "\nBài mới có " + wc + "/" + min + " từ – bài thiếu số từ sẽ bị giới hạn điểm." : ""))) return;
    submit(false, "");
  };
  function submit(auto, reason) {
    if (!S || submitting) return;
    submitting = true; clearInterval(tick);
    S.writing = $("writingBox").value; S.phase = "submitting";
    S.events.push({ t: new Date().toISOString(), type: auto ? "auto_submit" : "submit", detail: reason || "SV nộp bài" });
    S.payload = { sessionId: S.sessionId, startedAt: S.startedAt, student: S.student, lesson: S.lesson, writing: S.writing, leaves: S.warnings,
      events: S.events.slice(-300), autoSubmitted: auto, autoReason: reason };
    persist(); releaseWake();
    try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) {}
    send();
  }
  function send() {
    $("writingArea").classList.add("hidden"); var R = $("resultArea"); R.classList.remove("hidden");
    R.innerHTML = '<div class="card"><h2>💌 Đang nộp bài…</h2><div class="spin"></div><p class="muted" style="text-align:center">Đừng đóng trang.</p></div>';
    api("submit", S.payload).then(function (rec) {
      var keep = S; S = null; submitting = false; try { localStorage.removeItem(SK); } catch (e) {}
      if (rec.grading && rec.grading.aiPending) {
        R.innerHTML = '<div class="card"><h2>✅ Đã nộp bài!</h2><p>AI đang chấm bài của bạn (khoảng 20–60 giây)…</p><div class="spin"></div></div>';
        return api("grade", { id: rec.id }).then(showResult).catch(function () {
          rec.grading.feedback = "Bài đã được lưu. AI đang bận – điểm sẽ có sau; xem lại ở mục “Bài đã làm”.";
          showResult(rec);
        });
      }
      showResult(rec);
    }).catch(function (e) {
      R.innerHTML = '<div class="card"><h2>⚠️ Chưa nộp được</h2><p class="err">' + esc(e.message) + '</p><p>Bài viết vẫn được lưu trên máy này. Kiểm tra mạng rồi bấm thử lại.</p><button class="primary" id="retryBtn">THỬ NỘP LẠI</button></div>';
      $("retryBtn").onclick = send;
    });
  }

  /* ---------- hiển thị kết quả ---------- */
  var CR = [["grammar", "Grammar"], ["vocab", "Vocabulary & Spelling"], ["organization", "Organization & Unity"], ["task", "Task Achievement"], ["capPunc", "Capitalization & Punctuation"]];
  function resultHTML(r) {
    var g = r.grading, t = lesson(r.lesson) || {}, pend = (g.aiPending || g.method === "pending") && (r.teacherScore === "" || r.teacherScore == null);
    var stat = function (k, v, cls) { return '<div class="mini-stat ' + (cls || "") + '"><span>' + esc(k) + "</span><b>" + esc(v) + "</b></div>"; };
    var h = ['<div class="card result-card"><h2>🌟 Kết quả bài viết</h2><div class="muted">' + esc(r.lesson + " · " + (t.title || "")) + " · " + esc(r.student.name) + " · Lần " + r.attemptNo + " · " + r.durationMin + " phút</div>"];
    h.push(pend ? '<div class="verdict wait">⏳ Bài đã lưu – đang chờ chấm</div>' : '<div class="verdict ' + (r.passed ? "ok" : "fail") + '">' + (r.passed ? "ĐẠT" : "CHƯA ĐẠT") + (g.cefr ? " · CEFR " + esc(g.cefr) : "") + "</div>");
    h.push('<div class="score-grid">');
    if (g.criteria) CR.forEach(function (c) { h.push(stat(c[1], g.criteria[c[0]])); });
    h.push(stat("Số từ", g.wordCount + " / " + g.minWords));
    h.push(stat("Vi phạm", g.violations + " lần", g.violations > FREE ? "warn" : ""));
    h.push(stat("Điểm cuối", pend ? "…" : Number(r.finalScore).toFixed(1) + "/10", "final"));
    h.push("</div>");
    var lines = [];
    if (g.raw != null) lines.push("Trung bình 5 tiêu chí: <b>" + g.raw + "</b>");
    if (g.cap < 10 && g.raw != null) lines.push("Giới hạn độ dài: <b>" + g.capped + "</b> <span class='muted'>(" + esc(g.capLabel) + ")</span>");
    if (r.teacherScore !== "" && r.teacherScore != null) lines.push("Điểm giảng viên chấm: <b>" + r.teacherScore + "</b>");
    lines.push("Trừ vi phạm: <b>" + (g.penalty ? "−" + Number(g.penalty).toFixed(1) : "0") + "</b> <span class='muted'>(lần 1 không trừ; từ lần 2 mỗi lần −0,2)</span>");
    if (!pend) lines.push("Điểm cuối: <b>" + Number(r.finalScore).toFixed(1) + "</b>");
    h.push('<div class="feedback calc">' + lines.join("<br>") + "</div>");
    if (r.teacherComment) h.push('<div class="feedback"><b>👩‍🏫 Nhận xét của giảng viên:</b><br>' + esc(r.teacherComment) + "</div>");
    if (g.feedback) h.push('<div class="feedback">' + esc(g.feedback) + "</div>");
    h.push("</div>");
    h.push('<div class="card"><h3>✍️ Bài viết của bạn</h3><div class="text-block">' + esc((r.answers || {}).text || "") + "</div></div>");
    h.push('<div class="card"><h3>🩹 Lỗi cần sửa</h3>' + ((g.errors || []).length ? g.errors.map(function (e) {
      return '<div class="error-card"><div><b>' + esc(e.issueType) + '</b></div><div class="old">❌ ' + esc(e.original) + '</div><div class="new">✅ ' + esc(e.correction) + "</div><div>" + esc(e.explanation) + "</div></div>";
    }).join("") : "<p>Chưa có lỗi được đánh dấu hoặc bài chưa được chấm.</p>") + "</div>");
    h.push('<div class="card sample-card"><h3>🌱 Bài gợi ý theo năng lực B1 / B1+</h3><div class="sample-text">' + esc(g.sample || "Bài mẫu sẽ xuất hiện sau khi AI chấm.") + "</div></div>");
    return h.join("");
  }
  function showResult(r) {
    var R = $("resultArea"); R.classList.remove("hidden"); $("writingArea").classList.add("hidden"); $("startCard").classList.add("hidden");
    R.innerHTML = resultHTML(r) + '<div class="actions"><button class="secondary" id="toHist">📚 XEM BÀI ĐÃ LÀM</button><button class="primary" id="again">🌷 VIẾT BÀI KHÁC</button></div>';
    $("historyId").value = r.student.studentId; $("historyDob").value = r.student.dob;
    $("toHist").onclick = function () { showPage("historyPage"); loadHistory(); };
    $("again").onclick = function () { R.classList.add("hidden"); $("startCard").classList.remove("hidden"); window.scrollTo(0, 0); };
    window.scrollTo(0, 0);
  }

  /* ---------- bài đã làm ---------- */
  var histRows = [];
  $("historyBtn").onclick = loadHistory;
  function loadHistory() {
    var id = $("historyId").value.trim().toUpperCase(), dob = $("historyDob").value;
    if (!id || !dob) { $("historyErr").textContent = "Nhập Mã SV và ngày sinh."; return; }
    $("historyErr").textContent = ""; var L = $("historyList"); L.classList.remove("hidden"); L.innerHTML = '<div class="spin"></div>'; $("historyDetail").classList.add("hidden");
    api("history", { studentId: id, dob: dob }).then(function (rows) {
      histRows = rows;
      if (!rows.length) { L.innerHTML = "<h3>Chưa có bài nào.</h3>"; return; }
      L.innerHTML = "<h3>Danh sách bài đã làm</h3>" + rows.map(function (r, i) {
        var g = r.grading, t = lesson(r.lesson) || {}, pend = (g.aiPending || g.method === "pending") && (r.teacherScore === "" || r.teacherScore == null);
        return '<div class="history-card"><b>' + esc(r.lesson + " · " + (t.title || "")) + "</b><br>" + esc(new Date(r.submittedAt).toLocaleString("vi-VN")) + " · " + g.wordCount + " từ · Vi phạm " + g.violations +
          " · Điểm <b>" + (pend ? "đang chờ chấm" : Number(r.finalScore).toFixed(1)) + "</b>" + (g.cefr ? " · " + esc(g.cefr) : "") + '<br><button class="secondary" data-i="' + i + '">XEM</button></div>';
      }).join("");
      Array.prototype.forEach.call(L.querySelectorAll("button[data-i]"), function (b) {
        b.onclick = function () { var d = $("historyDetail"); d.classList.remove("hidden"); d.innerHTML = resultHTML(histRows[+b.dataset.i]); d.scrollIntoView({ behavior: "smooth" }); };
      });
    }).catch(function (e) { L.innerHTML = '<p class="err">' + esc(e.message) + "</p>"; });
  }

  /* ---------- khởi động: khôi phục bài đang viết ---------- */
  window.RW = { dismissWarning: function () { RW_dismiss(); } };
  var RW_dismiss;
  RW_dismiss = function () { $("warningOverlay").classList.add("hidden"); tryFullscreen(); };
  try { var saved = JSON.parse(localStorage.getItem(SK)); } catch (e) { saved = null; }
  if (saved && saved.phase === "write") { S = saved; enterWriting(false); if (Date.now() >= S.deadline) submit(true, "Hết " + TIME_MIN + " phút"); }
  else if (saved && saved.phase === "submitting") { S = saved; submitting = true; send(); }
})();
