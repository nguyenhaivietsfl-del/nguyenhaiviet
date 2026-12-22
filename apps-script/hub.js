/* =====================================================================
   TRANG GIẢNG VIÊN TRUNG TÂM (GV HUB) – Google Apps Script
   • Mở URL Web App  → trang quản lý của giảng viên (đăng nhập bằng mật khẩu)
   • Các web trên GitHub gửi bài về đây (POST) → lưu Google Sheet + chấm bằng AI
   • Một Hub dùng chung cho nhiều ứng dụng (mỗi ứng dụng một trang tính riêng)
   Không cần cấu hình gì trong code: khoá AI, mật khẩu… nhập ở mục "Cài đặt".
   ===================================================================== */

var DEFAULT_PASSWORD = "__HUB_PASSWORD__"; /* thay khi build, lấy từ private/hub-config.json */
var SES_SHEET = "_PhienLamBai", APPS_SHEET = "_UngDung";
var LIVE_HEAD = ["lesson", "classCourse", "stt", "lastSeen", "done", "total", "correct", "leaves", "status"];
var COLS = ["id", "submittedAt", "startedAt", "durationMin", "late", "attemptNo", "name", "dob", "studentId", "classCourse", "stt",
  "leaves", "autoSubmitted", "autoReason", "machineScore", "method", "teacherScore", "finalScore", "passed", "teacherComment", "events", "answers", "grading", "lesson"];
var HEAD_VI = ["ID", "Nộp lúc", "Bắt đầu", "Số phút", "Quá giờ", "Lần làm", "Họ và tên", "Ngày sinh", "Mã SV", "Lớp + Khoá", "STT",
  "Rời trang", "Tự nộp", "Lý do tự nộp", "Điểm máy", "Cách chấm", "Điểm GV", "Điểm cuối", "Đạt", "Nhận xét GV", "Nhật ký (JSON)", "Bài làm (JSON)", "Chấm chi tiết (JSON)", "Bài"];
var DEFAULT_MODELS = { claude: "claude-sonnet-5-5", openai: "gpt-4.1-mini", gemini: "gemini-2.5-flash" };

/* ===================== TRANG GIẢNG VIÊN ===================== */
function doGet() {
  return HtmlService.createHtmlOutput(DASHBOARD_HTML)
    .setTitle("GV Hub – ThS. Nguyễn Hải Việt")
    .addMetaTag("viewport", "width=device-width, initial-scale=1")
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

/* ===================== API CHO CÁC WEB SINH VIÊN ===================== */
function doPost(e) {
  try {
    var req = JSON.parse(e.postData.contents || "{}");
    var app = getApp_(req.appId), a = req.action, data;
    if (req.preview) {                       /* chế độ xem thử của GV: không lưu, mở mọi bài */
      verifyPreview_(req.preview);
      return out_({ ok: true, data: previewAction_(app, req) });
    }
    if (a === "start") data = start_(app, req);
    else if (a === "submit") data = submit_(app, req);
    else if (a === "history") data = history_(app, req);
    else if (a === "progress") data = progress_(app, req);
    else if (a === "grade") data = grade_(app, req);
    else if (a === "ping") data = { ok: true, app: app.id };
    else if (a === "beat") data = beat_(app, req);
    else throw new Error("Hành động không hợp lệ");
    return out_({ ok: true, data: data });
  } catch (err) {
    return out_({ ok: false, error: String(err && err.message || err) });
  }
}
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

/* ===================== CÀI ĐẶT & ĐĂNG NHẬP ===================== */
function props_() { return PropertiesService.getScriptProperties(); }
function auth_(pw) {
  var real = props_().getProperty("HUB_PASSWORD") || DEFAULT_PASSWORD;
  if (String(pw || "") !== real) { Utilities.sleep(800); throw new Error("Sai mật khẩu"); }
}
function ss_() {
  var p = props_(), id = p.getProperty("SS_ID"), ss = null;
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (e) { ss = null; } }
  if (!ss) {
    ss = SpreadsheetApp.create("GV Hub – Kết quả các web luyện tập (Nguyễn Hải Việt)");
    p.setProperty("SS_ID", ss.getId());
  }
  return ss;
}
function sheet_(name, head) {
  var ss = ss_(), sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight("bold").setBackground("#14213d").setFontColor("#ffffff");
    sh.setFrozenRows(1);
    var first = ss.getSheetByName("Sheet1") || ss.getSheetByName("Trang tính1");
    if (first && first.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(first);
  }
  return sh;
}

function hub_login(pw) {
  auth_(pw);
  return { apps: listApps_().map(function (a) {
    var sh = ss_().getSheetByName(a.id);
    return { id: a.id, name: a.name, url: a.url || "", type: a.type, count: sh ? Math.max(0, sh.getLastRow() - 1) : 0, builtin: !!a.builtin };
  }), settings: hub_getSettings(pw) };
}
function mask_(k) { return k ? k.slice(0, 6) + "…" + k.slice(-4) : ""; }
function hub_getSettings(pw) {
  auth_(pw);
  var p = props_();
  return { provider: p.getProperty("AI_PROVIDER") || "claude",
    claudeKey: mask_(p.getProperty("CLAUDE_KEY")), openaiKey: mask_(p.getProperty("OPENAI_KEY")), geminiKey: mask_(p.getProperty("GEMINI_KEY")),
    claudeModel: p.getProperty("CLAUDE_MODEL") || DEFAULT_MODELS.claude, openaiModel: p.getProperty("OPENAI_MODEL") || DEFAULT_MODELS.openai,
    geminiModel: p.getProperty("GEMINI_MODEL") || DEFAULT_MODELS.gemini, sheetUrl: ss_().getUrl(),
    webAppUrl: ScriptApp.getService().getUrl() };
}
function hub_saveSettings(pw, s) {
  auth_(pw);
  var p = props_();
  if (s.provider) p.setProperty("AI_PROVIDER", String(s.provider));
  [["claudeKey", "CLAUDE_KEY"], ["openaiKey", "OPENAI_KEY"], ["geminiKey", "GEMINI_KEY"], ["claudeModel", "CLAUDE_MODEL"], ["openaiModel", "OPENAI_MODEL"], ["geminiModel", "GEMINI_MODEL"]]
    .forEach(function (f) { var v = String(s[f[0]] || "").trim(); if (v) p.setProperty(f[1], v); });
  (s.clear || []).forEach(function (k) { p.deleteProperty({ claude: "CLAUDE_KEY", openai: "OPENAI_KEY", gemini: "GEMINI_KEY" }[k]); });
  if (s.newPassword) {
    if (String(s.newPassword).length < 6) throw new Error("Mật khẩu mới phải từ 6 ký tự");
    p.setProperty("HUB_PASSWORD", String(s.newPassword));
  }
  return hub_getSettings(s.newPassword || pw);
}
function hub_testAI(pw) {
  auth_(pw);
  var t0 = Date.now();
  var r = callAI_('Trả về JSON {"ok":true,"msg":"Xin chào"}');
  return { provider: r.provider, ms: Date.now() - t0, reply: r.json };
}

/* ===================== XEM THỬ CỦA GIẢNG VIÊN ===================== */
function previewSecret_() {
  var p = props_(), k = p.getProperty("PREVIEW_SECRET");
  if (!k) { k = Utilities.getUuid() + Utilities.getUuid(); p.setProperty("PREVIEW_SECRET", k); }
  return k;
}
function sign_(msg) {
  return Utilities.base64EncodeWebSafe(Utilities.computeHmacSha256Signature(msg, previewSecret_())).replace(/=+$/, "");
}
function hub_previewToken(pw) {
  auth_(pw);
  var exp = String(Date.now() + 12 * 3600 * 1000);
  return exp + "." + sign_(exp);
}
function verifyPreview_(tok) {
  var parts = String(tok || "").split(".");
  if (parts.length !== 2 || sign_(parts[0]) !== parts[1]) throw new Error("Mã xem thử không hợp lệ. Hãy mở lại từ GV Hub.");
  if (Number(parts[0]) < Date.now()) throw new Error("Mã xem thử đã hết hạn (12 giờ). Hãy mở lại từ GV Hub.");
}
function previewAction_(app, req) {
  var a = req.action, now = new Date().toISOString();
  if (a === "ping" || a === "beat") return { ok: true, app: app.id, preview: true };
  if (a === "history") return [];
  if (a === "progress") return { lessons: (app.exam.lessons || []).map(function (l) { return { id: l.id, attempts: 0, best: null, passed: false, unlocked: true }; }) };
  if (a === "start") {
    var l = (app.type === "vocab" || app.type === "practice" || app.type === "writing") ? lessonOf_(app, req.lesson) : null;
    return { sessionId: "preview-" + Utilities.getUuid(), startedAt: now, attemptNo: 1, passedBefore: false, durationMin: l ? l.durationMin : (app.durationMin || 120) };
  }
  if (a === "submit") {
    var st = { name: clean_((req.student || {}).name, 80) || "GV xem thử", dob: clean_((req.student || {}).dob, 10), studentId: "GV-XEMTHU",
      classCourse: clean_((req.student || {}).classCourse, 60), stt: clean_((req.student || {}).stt, 3) };
    var answers = {}, lesson = null, grading;
    if (req.voided) { lesson = (app.type === "vocab" || app.type === "practice") ? lessonOf_(app, req.lesson) : null; grading = { type: app.type, method: "void", items: [], correct: 0, n: 0, percent: 0, total: 0, texts: [] }; }
    else if (app.type === "practice") { lesson = lessonOf_(app, req.lesson); grading = gradePractice_(lesson, req.practice); }
    else if (app.type === "writing") { lesson = lessonOf_(app, req.lesson); answers = { text: clean_(req.writing, 20000) }; grading = gradeWriting_(app, lesson, answers.text, Number(req.leaves) || 0); }
    else if (app.type === "vocab") { lesson = lessonOf_(app, req.lesson); lesson.items.forEach(function (it) { answers[it.id] = clean_((req.answers || {})[it.id], 300); }); grading = gradeVocab_(app, lesson, answers); }
    else { app.exam.texts.forEach(function (t) { t.segments.forEach(function (sg) { answers[sg.id] = clean_((req.answers || {})[sg.id], 6000); }); }); grading = gradeTranslation_(app, answers, Date.now() + 270000); }
    var dur = Math.round((Date.now() - new Date(req.startedAt)) / 6000) / 10;
    var rec = { id: "preview", submittedAt: now, startedAt: clean_(req.startedAt, 40), durationMin: isNaN(dur) ? 0 : dur, late: false, lesson: lesson ? lesson.id : "",
      attemptNo: 1, student: st, leaves: Number(req.leaves) || 0, autoSubmitted: !!req.autoSubmitted, autoReason: clean_(req.autoReason, 120),
      grading: grading, teacherScore: "", teacherComment: "Bài XEM THỬ của giảng viên – không được lưu.", events: [], answers: answers, preview: true };
    finalOf_(app, rec);
    if (app.type === "practice" || app.type === "writing") { /* không có đáp án riêng */ }
    else if (lesson) { var k = {}; lesson.items.forEach(function (it) { k[it.id] = app.key[it.id]; }); rec.key = k; } else rec.key = app.key;
    return rec;
  }
  throw new Error("Hành động không hợp lệ");
}
function hub_appKey(pw, appId) { auth_(pw); var a = getApp_(appId); return { exam: a.exam, key: a.key, type: a.type, name: a.name }; }

/* ===================== DANH SÁCH ỨNG DỤNG ===================== */
function listApps_() {
  var list = Object.keys(BUILTIN_APPS).map(function (k) { var a = BUILTIN_APPS[k]; a.builtin = true; return a; });
  var sh = ss_().getSheetByName(APPS_SHEET);
  if (sh) sh.getDataRange().getValues().slice(1).forEach(function (r) {
    try { var a = JSON.parse(r[1]); list = list.filter(function (x) { return x.id !== a.id; }); list.push(a); } catch (e) {}
  });
  return list;
}
function getApp_(id) {
  var apps = listApps_();
  if (!id) return apps[0];
  var a = apps.filter(function (x) { return x.id === id; })[0];
  if (!a) throw new Error("Không có ứng dụng " + id + " trên Hub");
  return a;
}
function hub_saveApp(pw, json) {
  auth_(pw);
  var a = typeof json === "string" ? JSON.parse(json) : json;
  if (!a.id || !a.name || !a.exam || !a.key) throw new Error("Tệp ứng dụng thiếu id / name / exam / key");
  a.type = a.type || "translation";
  var sh = sheet_(APPS_SHEET, ["id", "json"]), v = sh.getDataRange().getValues();
  for (var i = 1; i < v.length; i++) if (v[i][0] === a.id) { sh.getRange(i + 1, 2).setValue(JSON.stringify(a)); return true; }
  sh.appendRow([a.id, JSON.stringify(a)]);
  return true;
}

/* ===================== NGHIỆP VỤ BÀI LÀM ===================== */
function clean_(s, max) { return String(s == null ? "" : s).slice(0, max || 200); }
function cleanStudent_(s) {
  s = s || {};
  var st = { name: clean_(s.name, 80).trim(), dob: clean_(s.dob, 10), studentId: clean_(s.studentId, 30).trim().toUpperCase(),
    classCourse: clean_(s.classCourse, 60).trim(), stt: clean_(s.stt, 3) };
  if (!st.name || !st.dob || !st.studentId || !st.classCourse || !st.stt) throw new Error("Thiếu thông tin sinh viên");
  return st;
}
function subSheet_(app) { var sh = sheet_(app.id, HEAD_VI); return sh; }

function start_(app, req) {
  var st = cleanStudent_(req.student);
  var lesson = null;
  if (app.type === "vocab" || app.type === "practice" || app.type === "writing") {
    lesson = lessonOf_(app, req.lesson);
    var prog = progress_(app, { studentId: st.studentId, dob: st.dob, _skipDob: true });
    var me = prog.lessons.filter(function (x) { return x.id === lesson.id; })[0];
    if (!me.unlocked) throw new Error("Bài này chưa mở. Cần đạt tối thiểu " + Math.round(app.passMark * 10) + "% ở bài trước.");
  }
  var id = Utilities.getUuid(), now = new Date().toISOString();
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try { var ses = sheet_(SES_SHEET, ["sessionId", "appId", "studentId", "name", "startedAt", "used"]), row = ses.getLastRow() + 1;
    ses.getRange(row, 1, 1, 6).setNumberFormat("@").setValues([[id, app.id, st.studentId, st.name, now, ""]]);
    if (ses.getRange(1, 7).getValue() !== "lesson") ses.getRange(1, 7, 1, LIVE_HEAD.length).setValues([LIVE_HEAD]);
    ses.getRange(row, 7, 1, LIVE_HEAD.length).setNumberFormat("@").setValues([[lesson ? lesson.id : "", st.classCourse, st.stt, now, "0", String(liveTotal_(app, lesson)), "0", "0", "Bắt đầu"]]); }
  finally { lock.releaseLock(); }
  var prev = all_(app).filter(function (r) { return r.student.studentId === st.studentId && (!lesson || r.lesson === lesson.id); });
  return { sessionId: id, liveRow: row, startedAt: now, attemptNo: prev.length + 1, passedBefore: prev.some(function (r) { return r.passed; }),
    durationMin: lesson ? lesson.durationMin : (app.durationMin || 120) };
}

function submit_(app, req) {
  var st = cleanStudent_(req.student), answers = {}, lesson = null;
  if (app.type === "vocab") {
    lesson = lessonOf_(app, req.lesson);
    lesson.items.forEach(function (it) { answers[it.id] = clean_((req.answers || {})[it.id], 300); });
  } else if (app.type === "practice") {
    lesson = lessonOf_(app, req.lesson);
  } else if (app.type === "writing") {
    lesson = lessonOf_(app, req.lesson);
    answers = { text: clean_(req.writing, 20000) };
  } else {
    app.exam.texts.forEach(function (t) { t.segments.forEach(function (s) { answers[s.id] = clean_((req.answers || {})[s.id], 6000); }); });
  }
  var startedAt = clean_(req.startedAt, 40), sesRow = 0;
  var ses = sheet_(SES_SHEET, ["sessionId", "appId", "studentId", "name", "startedAt", "used"]), sv = ses.getDataRange().getValues();
  for (var i = 1; i < sv.length; i++) if (sv[i][0] === req.sessionId) {
    startedAt = sv[i][4]; sesRow = i + 1;
    if (sv[i][5]) throw new Error("Phiên làm bài này đã được nộp trước đó"); break;
  }
  var now = new Date(), dur = Math.round((now - new Date(startedAt)) / 6000) / 10;
  if (isNaN(dur)) dur = Number(req.clientDurationMin) || 0;

  var grading = req.voided ? { type: app.type === "practice" ? "practice" : app.type === "vocab" ? "vocab" : "translation", method: "void", lesson: lesson ? lesson.id : "",
      items: [], correct: 0, n: 0, percent: 0, total: 0, texts: [], feedback: [] }
    : app.type === "practice" ? gradePractice_(lesson, req.practice) : app.type === "writing" ? quickWriting_(app, lesson, answers.text, Number(req.leaves) || 0) : lesson ? gradeVocab_(app, lesson, answers) : quickTranslation_(app, answers);
  var limit = lesson ? lesson.durationMin : (app.durationMin || 120);
  var lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    var prev = all_(app).filter(function (r) { return r.student.studentId === st.studentId && (!lesson || r.lesson === lesson.id); });
    var rec = { id: Utilities.getUuid(), submittedAt: now.toISOString(), startedAt: startedAt, durationMin: dur, late: dur > limit + 1, lesson: lesson ? lesson.id : "",
      attemptNo: prev.length + 1, student: st, leaves: Number(req.leaves) || 0, autoSubmitted: !!req.autoSubmitted, autoReason: clean_(req.autoReason, 120),
      grading: grading, teacherScore: "", teacherComment: "", events: (req.events || []).slice(-300), answers: answers };
    finalOf_(app, rec); write_(app, rec, 0);
    if (sesRow) ses.getRange(sesRow, 6).setValue(rec.submittedAt);
  } finally { lock.releaseLock(); }
  return withKey_(app, rec, prev.concat([rec]));
}

/* Bước 1 của bài dịch: chấm tạm bằng thuật toán để LƯU NGAY; AI chấm ở bước 2 (action "grade") */
function quickTranslation_(app, answers) {
  var g = Grader.gradeHeuristic(app.exam, app.key, answers);
  var filled = Object.keys(answers).some(function (k) { return String(answers[k] || "").trim(); });
  g.aiPending = hasAIKey_() && filled;
  return g;
}

function history_(app, req) {
  var id = clean_(req.studentId, 30).trim().toUpperCase(), dob = clean_(req.dob, 10);
  var list = all_(app).filter(function (r) { return r.student.studentId === id && r.student.dob === dob && (!req.lesson || r.lesson === req.lesson); });
  return list.map(function (r) { return withKey_(app, r, list); }).reverse();
}
function withKey_(app, r, list) {
  var same = list.filter(function (x) { return (x.lesson || "") === (r.lesson || ""); });
  if (app.type === "practice" || app.type === "writing") return r;
  if (r.grading && r.grading.aiPending) return r;          /* điểm tạm tính – chưa mở đáp án */
  if (app.showKeyOnlyWhenPassed === false || same.some(function (x) { return x.passed; })) {
    if (app.type === "vocab") { var k = {}; lessonOf_(app, r.lesson).items.forEach(function (it) { k[it.id] = app.key[it.id]; }); r.key = k; }
    else r.key = app.key;
  }
  return r;
}

/* ---- dạng bài từ vựng ---- */
function lessonOf_(app, id) {
  var l = (app.exam.lessons || []).filter(function (x) { return x.id === id; })[0];
  if (!l) throw new Error("Không có bài " + id);
  return l;
}
function progress_(app, req) {
  var id = clean_(req.studentId, 30).trim().toUpperCase(), dob = clean_(req.dob, 10);
  var mine = all_(app).filter(function (r) { return r.student.studentId === id && (req._skipDob || r.student.dob === dob); });
  var prevPassed = true;
  var lessons = (app.exam.lessons || []).map(function (l) {
    var rs = mine.filter(function (r) { return r.lesson === l.id; });
    var best = rs.reduce(function (m, r) { return Math.max(m, r.finalScore); }, -1);
    var o = { id: l.id, attempts: rs.length, best: best < 0 ? null : best, passed: rs.some(function (r) { return r.passed; }), unlocked: !!app.openAll || prevPassed };
    prevPassed = o.passed;
    return o;
  });
  return { lessons: lessons };
}
function normAns_(s) {
  return String(s == null ? "" : s).toLowerCase().replace(/[\u2018\u2019\u02bc]/g, "'").replace(/[\u201c\u201d]/g, '"')
    .replace(/[\u2013\u2014]/g, "-").replace(/\s+/g, " ").replace(/[\s.!;,]+$/, "").trim();
}
function gradePractice_(lesson, items) {
  var it = (items || []).slice(0, 250).map(function (x) {
    return { id: clean_(x.id, 20), kind: clean_(x.kind, 10), correct: !!x.correct, given: clean_(x.given, 200), expected: clean_(x.expected, 200), prompt: clean_(x.prompt, 200) };
  });
  var c = it.filter(function (x) { return x.correct; }).length, n = it.length || 1;
  return { type: "practice", method: "practice", lesson: lesson.id, items: it, correct: c, n: it.length, percent: Math.round(c / n * 100), total: Math.round(c / n * 100) / 10, texts: [] };
}
function gradeVocab_(app, lesson, answers) {
  var items = lesson.items.map(function (it) {
    var ok = (app.key[it.id].answers || []).some(function (a) { return normAns_(a) === normAns_(answers[it.id]); });
    return { id: it.id, correct: ok };
  });
  var c = items.filter(function (x) { return x.correct; }).length, n = items.length;
  var total = Math.round(c / n * 100) / 10;
  return { type: "vocab", method: "key", lesson: lesson.id, items: items, correct: c, n: n, percent: Math.round(c / n * 100), total: total, texts: [] };
}
function finalOf_(app, r) {
  var s = (r.teacherScore !== "" && r.teacherScore != null) ? Number(r.teacherScore) : Number(r.grading.total);
  if (r.grading && r.grading.type === "writing" && r.teacherScore !== "" && r.teacherScore != null) s = Math.max(0, s - (r.grading.penalty || 0));
  r.finalScore = Math.round(s * 10) / 10; r.passed = r.finalScore >= (app.passMark || 6); return r;
}

function toRow_(r) {
  return [r.id, r.submittedAt, r.startedAt, r.durationMin, r.late ? "1" : "", r.attemptNo, r.student.name, r.student.dob, r.student.studentId, r.student.classCourse, r.student.stt,
    r.leaves, r.autoSubmitted ? "1" : "", r.autoReason, r.grading.total, r.grading.method, r.teacherScore, r.finalScore, r.passed ? "Đạt" : "Chưa đạt", r.teacherComment,
    JSON.stringify(r.events || []), JSON.stringify(r.answers || {}), JSON.stringify(r.grading), r.lesson || ""].map(String);
}
function fromRow_(app, v) {
  var o = {}; COLS.forEach(function (c, i) { o[c] = v[i]; });
  function j(s, d) { try { return JSON.parse(s); } catch (e) { return d; } }
  var r = { id: String(o.id), submittedAt: String(o.submittedAt), startedAt: String(o.startedAt), durationMin: Number(o.durationMin), late: !!o.late,
    attemptNo: Number(o.attemptNo), student: { name: String(o.name), dob: String(o.dob), studentId: String(o.studentId), classCourse: String(o.classCourse), stt: String(o.stt) },
    leaves: Number(o.leaves) || 0, autoSubmitted: !!o.autoSubmitted, autoReason: String(o.autoReason), teacherScore: o.teacherScore === "" ? "" : Number(o.teacherScore),
    teacherComment: String(o.teacherComment || ""), events: j(o.events, []), answers: j(o.answers, {}), grading: j(o.grading, { total: Number(o.machineScore), texts: [] }),
    lesson: String(o.lesson || "") };
  return finalOf_(app, r);
}
function all_(app) {
  var v = subSheet_(app).getDataRange().getValues(), out = [];
  for (var i = 1; i < v.length; i++) if (v[i][0]) out.push(fromRow_(app, v[i]));
  return out;
}
function find_(app, id) {
  var v = subSheet_(app).getDataRange().getValues();
  for (var i = 1; i < v.length; i++) if (String(v[i][0]) === String(id)) return { row: i + 1, rec: fromRow_(app, v[i]) };
  throw new Error("Không tìm thấy bài nộp");
}
function write_(app, r, row) {
  var sh = subSheet_(app); row = row || sh.getLastRow() + 1;
  sh.getRange(row, 1, 1, COLS.length).setNumberFormat("@").setValues([toRow_(r)]);
}

/* ---- các hàm trang GV gọi ---- */
function hub_list(pw, appId) { auth_(pw); var app = getApp_(appId); return all_(app).map(function (r) { delete r.answers; return r; }).reverse(); }
function hub_detail(pw, appId, id) {
  auth_(pw); var app = getApp_(appId), r = find_(app, id).rec;
  r.key = app.key; r.exam = app.exam; r.passMark = app.passMark || 7; r.durationMin = r.durationMin; return r;
}
function hub_update(pw, appId, id, score, comment) {
  auth_(pw); var app = getApp_(appId);
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var f = find_(app, id), r = f.rec;
    r.teacherScore = (score === "" || score == null) ? "" : Math.max(0, Math.min(10, Math.round(Number(score) * 10) / 10));
    r.teacherComment = clean_(comment, 2000); finalOf_(app, r); write_(app, r, f.row);
  } finally { lock.releaseLock(); }
  return true;
}
function hub_delete(pw, appId, id) {
  auth_(pw); var app = getApp_(appId);
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try { var f = find_(app, id); subSheet_(app).deleteRow(f.row); } finally { lock.releaseLock(); }
  return true;
}
function hub_appMeta(pw, appId) { auth_(pw); var a = getApp_(appId); return { id: a.id, name: a.name, url: a.url, type: a.type, exam: a.exam, passMark: a.passMark || 6, durationMin: a.durationMin || 120 }; }

/* ===================== CHẤM BÀI DỊCH (song song, có giới hạn thời gian) ===================== */
function aiRequest_(prov, key, model, prompt) {
  var r = { method: "post", contentType: "application/json", muteHttpExceptions: true };
  if (prov === "claude") {
    r.url = "https://api.anthropic.com/v1/messages";
    r.headers = { "x-api-key": key, "anthropic-version": "2023-06-01" };
    r.payload = JSON.stringify({ model: model, max_tokens: 2500, temperature: 0.2,
      system: "Bạn là giảng viên chấm bài dịch. Chỉ trả lời bằng một đối tượng JSON hợp lệ, ngắn gọn, không thêm chữ nào khác.",
      messages: [{ role: "user", content: prompt }] });
  } else if (prov === "openai") {
    r.url = "https://api.openai.com/v1/chat/completions";
    r.headers = { Authorization: "Bearer " + key };
    r.payload = JSON.stringify({ model: model, temperature: 0.2, response_format: { type: "json_object" },
      messages: [{ role: "system", content: "Bạn là giảng viên chấm bài dịch. Chỉ trả lời bằng JSON ngắn gọn." }, { role: "user", content: prompt }] });
  } else {
    r.url = "https://generativelanguage.googleapis.com/v1beta/models/" + encodeURIComponent(model) + ":generateContent?key=" + encodeURIComponent(key);
    r.payload = JSON.stringify({ contents: [{ role: "user", parts: [{ text: prompt }] }], generationConfig: { temperature: 0.2, responseMimeType: "application/json" } });
  }
  return r;
}
function aiText_(prov, resp) {
  var j = JSON.parse(resp.getContentText());
  if (prov === "claude") return j.content.map(function (c) { return c.text || ""; }).join("");
  if (prov === "openai") return j.choices[0].message.content;
  return j.candidates[0].content.parts.map(function (x) { return x.text || ""; }).join("");
}
function providers_() {
  var p = props_(), pref = p.getProperty("AI_PROVIDER") || "claude";
  return [pref].concat(["claude", "openai", "gemini"].filter(function (x) { return x !== pref; }))
    .filter(function (x) { return p.getProperty({ claude: "CLAUDE_KEY", openai: "OPENAI_KEY", gemini: "GEMINI_KEY" }[x]); })
    .map(function (x) { return { prov: x, key: p.getProperty({ claude: "CLAUDE_KEY", openai: "OPENAI_KEY", gemini: "GEMINI_KEY" }[x]), model: p.getProperty(x.toUpperCase() + "_MODEL") || DEFAULT_MODELS[x] }; });
}
/* Gửi nhiều prompt cùng lúc; thử lần lượt các nhà cung cấp cho tới khi hết thời gian */
function callAIMany_(prompts, deadline) {
  var provs = providers_(), out = prompts.map(function () { return null; }), errs = [];
  var pending = prompts.map(function (_, i) { return i; });
  for (var k = 0; k < provs.length * 2 && pending.length; k++) {
    var P = provs[k % provs.length];
    if (Date.now() > deadline - 20000) break;
    var reqs = pending.map(function (i) { return aiRequest_(P.prov, P.key, P.model, prompts[i]); }), resps;
    try { resps = UrlFetchApp.fetchAll(reqs); }
    catch (e) {   /* một yêu cầu lỗi mạng → thử từng cái */
      resps = reqs.map(function (r) { try { return Date.now() < deadline - 20000 ? UrlFetchApp.fetch(r.url, r) : null; } catch (x) { errs.push(P.prov + ": " + x.message); return null; } });
    }
    var next = [];
    pending.forEach(function (i, n) {
      var rs = resps[n];
      try {
        if (!rs) throw new Error("không phản hồi");
        if (rs.getResponseCode() !== 200) throw new Error("HTTP " + rs.getResponseCode() + " " + rs.getContentText().slice(0, 120));
        out[i] = { provider: P.prov, json: parseJson_(aiText_(P.prov, rs)) };
      } catch (e) { errs.push(P.prov + ": " + e.message); next.push(i); }
    });
    pending = next;
    if (pending.length && k + 1 < provs.length * 2) Utilities.sleep(2000);
  }
  if (errs.length) Logger.log("AI lỗi: " + errs.join(" | "));
  return out;
}
function callAI_(prompt) {
  var r = callAIMany_([prompt], Date.now() + 120000)[0];
  if (!r) throw new Error("AI không phản hồi – kiểm tra khoá / model trong Cài đặt (xem nhật ký Executions)");
  return r;
}
function parseJson_(txt) {
  txt = String(txt).replace(/```json|```/g, "");
  var a = txt.indexOf("{"), b = txt.lastIndexOf("}");
  return JSON.parse(txt.slice(a, b + 1));
}
function hasAIKey_() { var p = props_(); return !!(p.getProperty("CLAUDE_KEY") || p.getProperty("OPENAI_KEY") || p.getProperty("GEMINI_KEY")); }

function gradeTranslation_(app, answers, deadline) {
  var heur = Grader.gradeHeuristic(app.exam, app.key, answers);
  if (!hasAIKey_()) return heur;
  deadline = deadline || (Date.now() + 240000);
  var idx = [], prompts = [];
  app.exam.texts.forEach(function (t, i) {
    var filled = t.segments.filter(function (s) { return String(answers[s.id] || "").trim(); }).length;
    if (filled) { idx.push(i); prompts.push(textPrompt_(app, t, answers)); }
  });
  var res = prompts.length ? callAIMany_(prompts, deadline) : [], used = [], allAi = idx.length === app.exam.texts.length;
  var texts = app.exam.texts.map(function (t, i) {
    var k = idx.indexOf(i), r = k >= 0 ? res[k] : null, g = null;
    if (r) { try { g = textResult_(t, r); used.push(r.provider); } catch (e) { Logger.log("JSON AI lỗi: " + e); } }
    if (!g) { if (k >= 0) allAi = false; g = heur.texts[i]; if (k >= 0) g.feedback = g.feedback.concat(["(Điểm tạm tính bằng thuật toán – AI chưa chấm được phần này.)"]); }
    return g;
  });
  if (!idx.length) allAi = false;
  var out = Grader.finalize(texts, allAi ? "ai:" + (used[0] || "") : "auto");
  out.aiPending = !allAi && idx.length > 0;
  return out;
}

function textPrompt_(app, t, answers) {
  var rub = Grader.RUBRIC.map(function (c) {
    return "### " + c.key + " – " + c.name + "\n" + Grader.BANDS.map(function (b) { return "- " + b.name + " (" + b.min.toFixed(1) + "–" + b.max.toFixed(1) + "): " + c.bands[b.key]; }).join("\n");
  }).join("\n\n");
  var segs = t.segments.map(function (s) {
    return "[" + s.id + "]\nNGUỒN: " + (s.heading ? s.heading + "\n" : "") + s.text + "\nĐÁP ÁN THAM KHẢO: " + (app.key[s.id] || "") +
      "\nBẢN DỊCH SV: " + (String(answers[s.id] || "").trim() || "(BỎ TRỐNG)");
  }).join("\n\n");
  var dirTxt = t.direction === "vi-en" ? "tiếng Việt sang tiếng Anh" : "tiếng Anh sang tiếng Việt";
  return [
    "Bạn là giảng viên chấm bài biên dịch " + dirTxt + " của sinh viên đại học ngành Ngôn ngữ Anh. Chấm nghiêm túc, công bằng, đúng tiêu chí.",
    "QUY TẮC:",
    "- Chấm 5 tiêu chí, mỗi tiêu chí một điểm từ 1.0 đến 10.0 (một chữ số thập phân), chọn đúng khung điểm theo mô tả mức độ bên dưới.",
    "- Đáp án tham khảo dùng dấu \"/\" và ngoặc đơn để ghi các phương án chấp nhận được. Chấp nhận mọi bản dịch đúng nghĩa, tự nhiên dù khác đáp án.",
    "- Đoạn bỏ trống = bỏ ý: trừ mạnh Accuracy và Shifts/Omissions, tỉ lệ với phần bỏ trống.",
    "- Sai số liệu, năm, tên riêng, thuật ngữ chuyên ngành là lỗi chính xác. Đổi đơn vị đo (dặm/feet → km/m) đúng hoặc giữ nguyên đơn vị gốc đều được.",
    "- Nếu bản dịch có dấu hiệu dịch máy (văn phong máy, sai ngữ cảnh kiểu Google Translate) hoặc chép văn bản nguồn, chấm theo mức Trung bình/Kém của Accuracy.",
    "- Viết nhận xét bằng tiếng Việt, cụ thể, ngắn gọn, có dẫn ví dụ lỗi và gợi ý sửa.",
    "", "TIÊU CHÍ (Mẫu 8-TNN):", rub, "",
    (app.markingGuide ? "HƯỚNG DẪN CHẤM BỔ SUNG CỦA GIẢNG VIÊN (dùng để quyết định mức trừ điểm trong từng tiêu chí):\n" + app.markingGuide + "\n" : ""),
    (app.teacherNotes && app.teacherNotes[t.id] ? "GHI CHÚ CHẤM RIÊNG CHO BÀI NÀY (thuật ngữ bắt buộc, lỗi hay gặp):\n" + app.teacherNotes[t.id] + "\n" : ""),
    "Đáp án tham khảo có thể kèm dòng ★ (cấu trúc → cách chuyển dịch, cấu trúc tương đương): mọi cấu trúc tương đương đều được chấp nhận.",
    "", "BÀI LÀM (" + t.title + "):", segs, "",
    'Trả về DUY NHẤT JSON đúng cấu trúc (mỗi comment tối đa 2 câu): {"criteria":{"accuracy":{"score":0,"comment":""},"choice":{"score":0,"comment":""},"register":{"score":0,"comment":""},"grammar":{"score":0,"comment":""},"shifts":{"score":0,"comment":""}},' +
    '"feedback":["2–4 nhận xét tổng quát"],"notes":{"<mã đoạn>":"lỗi chính và gợi ý sửa (chỉ ghi cho tối đa 8 đoạn có lỗi đáng kể nhất, mỗi đoạn tối đa 2 câu)"}}'
  ].join("\n");
}
function textResult_(t, res) {
  var o = res.json, crit = {};
  Grader.RUBRIC.forEach(function (c) {
    var v = o.criteria && o.criteria[c.key]; var sc = Number(v && v.score);
    if (isNaN(sc)) throw new Error("Thiếu điểm tiêu chí " + c.key);
    sc = Math.max(1, Math.min(10, Math.round(sc * 10) / 10));
    crit[c.key] = { score: sc, comment: String(v.comment || "").slice(0, 600) };
  });
  var tot = Grader.r1((crit.accuracy.score + crit.choice.score + crit.register.score + crit.grammar.score + crit.shifts.score) / 5);
  var notes = {}; Object.keys(o.notes || {}).forEach(function (k) { if (/^T\d-\d\d+$/.test(k)) notes[k] = String(o.notes[k]).slice(0, 400); });
  return { id: t.id, title: t.title, criteria: crit, total: tot, band: Grader.bandOf(tot).name, provider: res.provider,
    feedback: (o.feedback || []).slice(0, 5).map(function (x) { return String(x).slice(0, 400); }), notes: notes, method: "ai" };
}

/* Bước 2: chấm AI một bài đã lưu (SV gọi ngay sau khi nộp; GV gọi lại từ trang GV) */
function gradeSaved_(app, id) {
  var f = find_(app, id), r = f.rec;
  if (!r.grading || !r.grading.aiPending) return r;
  var g = app.type === "writing" ? gradeWriting_(app, lessonOf_(app, r.lesson), (r.answers || {}).text, r.leaves) : gradeTranslation_(app, r.answers, Date.now() + 270000);
  var lock = LockService.getScriptLock(); lock.waitLock(30000);
  try { f = find_(app, id); r = f.rec; r.grading = g; finalOf_(app, r); write_(app, r, f.row); }
  finally { lock.releaseLock(); }
  return r;
}
function grade_(app, req) {
  var r = gradeSaved_(app, clean_(req.id, 60));
  var list = all_(app).filter(function (x) { return x.student.studentId === r.student.studentId; });
  return withKey_(app, r, list);
}
function hub_gradePending(pw, appId, id) { auth_(pw); var r = gradeSaved_(getApp_(appId), id); delete r.answers; return r; }


/* ===================== THEO DÕI SINH VIÊN ĐANG LÀM BÀI ===================== */
function liveTotal_(app, lesson) {
  if (lesson && lesson.qs) return lesson.qs.length;
  if (lesson && lesson.minWords) return lesson.minWords;
  if (lesson && lesson.items) return lesson.items.length;
  if (app.exam && app.exam.texts) return app.exam.texts.reduce(function (n, t) { return n + t.segments.length; }, 0);
  return 0;
}
function beat_(app, req) {
  var ses = sheet_(SES_SHEET, ["sessionId", "appId", "studentId", "name", "startedAt", "used"]);
  var row = Number(req.row) || 0;
  if (row < 2 || row > ses.getLastRow() || String(ses.getRange(row, 1).getValue()) !== String(req.sessionId)) {
    row = 0; var col = ses.getRange(1, 1, ses.getLastRow(), 1).getValues();
    for (var i = col.length - 1; i >= 1; i--) if (String(col[i][0]) === String(req.sessionId)) { row = i + 1; break; }
    if (!row) return { ok: false };
  }
  ses.getRange(row, 10, 1, 6).setNumberFormat("@").setValues([[new Date().toISOString(), String(Number(req.done) || 0), String(Number(req.total) || 0),
    String(Number(req.correct) || 0), String(Number(req.leaves) || 0), clean_(req.status, 60)]]);
  return { ok: true, row: row };
}
function hub_live(pw) {
  auth_(pw);
  var ss = ss_(), sh = ss.getSheetByName(SES_SHEET); if (!sh || sh.getLastRow() < 2) return [];
  var names = {}, lessons = {};
  var types = {};
  listApps_().forEach(function (a) { names[a.id] = a.name; types[a.id] = a.type; (a.exam.lessons || []).forEach(function (l) { lessons[a.id + "|" + l.id] = l.title; }); });
  var n = sh.getLastRow() - 1, from = Math.max(2, sh.getLastRow() - 1500 + 1);
  var v = sh.getRange(from, 1, sh.getLastRow() - from + 1, 15).getValues(), now = Date.now(), out = [];
  v.forEach(function (r) {
    var started = Date.parse(r[4]), seen = Date.parse(r[9]) || started, used = String(r[5] || "");
    if (!r[0] || isNaN(started)) return;
    var idle = (now - seen) / 1000;
    if (used) { if (now - Date.parse(used) > 20 * 60000) return; }
    else if (idle > 3 * 3600) return;
    out.push({ app: names[r[1]] || r[1], appId: r[1], type: types[r[1]] || "", lesson: lessons[r[1] + "|" + r[6]] || r[6] || "", studentId: r[2], name: r[3], classCourse: r[7], stt: r[8],
      startedAt: String(r[4]), lastSeen: new Date(seen).toISOString(), idleSec: Math.round(idle), done: Number(r[10]) || 0, total: Number(r[11]) || 0,
      correct: Number(r[12]) || 0, leaves: Number(r[13]) || 0, status: String(r[14] || ""), submittedAt: used });
  });
  return out.reverse();
}


/* ===================== BÀI VIẾT (Reading Writing 1) ===================== */
function countWords_(s) { var t = String(s || "").trim(); return t ? t.split(/\s+/).filter(Boolean).length : 0; }
function round1_(n) { return Math.round(Number(n) * 10) / 10; }
function violationPenalty_(n) { n = Number(n) || 0; return n >= 2 ? round1_((n - 1) * (WRITING_RULES.penaltyPerViolation)) : 0; }
var WRITING_RULES = { penaltyPerViolation: 0.2, freeViolations: 1 };
function lengthPolicy_(wc, minWords) {
  var ratio = minWords > 0 ? wc / minWords : 1;
  if (wc === 0) return { cap: 0, label: "Không có bài viết" };
  if (ratio < 0.5) return { cap: 4, label: "Thiếu nhiều số từ (<50% yêu cầu) – điểm tối đa 4,0" };
  if (ratio < 0.8) return { cap: 5, label: "Thiếu số từ (50–79% yêu cầu) – điểm tối đa 5,0" };
  if (ratio < 1) return { cap: 6, label: "Chưa đủ số từ tối thiểu (80–99%) – điểm tối đa 6,0" };
  return { cap: 10, label: "Đủ số từ tối thiểu" };
}
function inferCefr_(n) { n = Number(n); return n >= 8.5 ? "B1+" : n >= 7 ? "B1" : n >= 5.5 ? "A2+" : "A2"; }
function quickWriting_(app, lesson, text, leaves) {
  var wc = countWords_(text), pen = violationPenalty_(leaves);
  return { type: "writing", method: wc ? "pending" : "empty", lesson: lesson.id, wordCount: wc, minWords: lesson.minWords, violations: Number(leaves) || 0, penalty: pen,
    criteria: null, raw: null, cap: lengthPolicy_(wc, lesson.minWords).cap, capLabel: lengthPolicy_(wc, lesson.minWords).label,
    total: 0, cefr: "", feedback: wc ? "Bài đã được lưu, đang chờ AI chấm." : "Không có bài viết.", errors: [], sample: "", aiPending: wc > 0 && hasAIKey_(), texts: [] };
}
function writingPrompt_(lesson, text, wc) {
  var ratio = lesson.minWords ? Math.round(wc / lesson.minWords * 100) : 100;
  return [
    "You are a STRICT university paragraph-writing examiner for Reading Writing 1 at the School of Foreign Languages – Thai Nguyen University.",
    "", "STUDENT TASK", "Topic: " + lesson.title, "Prompt: " + lesson.prompt, "Minimum length: " + lesson.minWords + " words",
    "Actual length: " + wc + " words (" + ratio + "% of the minimum)", "Student text:", text || "", "",
    "SCORING SCALE", "Score each criterion as an INTEGER from 1 to 10. Be strict. Do not reward length alone. Do not invent content that is not present.", "",
    "COURSE RUBRIC", "",
    "1) GRAMMAR USE – Level A2",
    "9–10: Perfect/great use of grammar with almost no or very few mistakes; high-level sentence structure appropriate to the level.",
    "7–8: Good use of grammar with a few mistakes; a few problems with sentence structure.",
    "5–6: Appropriate grammar with some mistakes that may make some parts hard to understand.",
    "3–4: Grammar is used but mistakes sometimes make the text hard to follow; many sentence-structure problems.",
    "1–2: Poor grammar use, inappropriate to the level; many sentence-structure problems causing considerable strain.", "",
    "2) VOCABULARY & SPELLING – Level A2",
    "9–10: Wide range of vocabulary; new vocabulary used in correct context, meaning and form with almost no mistakes; almost no spelling errors affecting fluency.",
    "7–8: Good range; occasional wrong context/meaning/form; a few spelling mistakes that do not obscure meaning.",
    "5–6: Appropriate vocabulary with some meaning/form mistakes; repetition; some spelling errors that sometimes make the text harder to follow.",
    "3–4: Limited range; excessive repetition; context/form problems; many spelling mistakes that strain the reader.",
    "1–2: Very little appropriate vocabulary; heavy repetition; wrong context/meaning/form obscures meaning; spelling errors severely strain the reader.", "",
    "3) ORGANIZATION & UNITY",
    "9–10: Logical organization, easy to understand; original topic sentence; clear transitions; coherent supporting ideas; no irrelevant sentences.",
    "7–8: Logical organization and generally easy to follow; good topic sentence and supporting ideas; a few flow problems; minor irrelevance tolerated.",
    "5–6: Flow is sometimes unclear; topic sentence is problematic; supporting ideas may lack focus; some irrelevance makes the text harder to follow.",
    "3–4: Very poor organization; many irrelevant sentences; poor topic sentence; supporting ideas poorly organized.",
    "1–2: No organization; unclear/no topic sentence or supporting ideas; transitions make little sense.", "",
    "4) TASK ACHIEVEMENT",
    "9–10: Fully addresses the chosen topic, develops a clear main idea with relevant and sufficiently extended supporting details, and meets the required length.",
    "7–8: Addresses the task effectively and develops the topic with relevant supporting ideas; minor gaps may remain.",
    "5–6: Addresses most of the task but development is limited, uneven or occasionally unfocused.",
    "3–4: Many parts are missing; main idea/support is weak or incomplete.",
    "1–2: Does not address most of the task; no clear topic sentence and little/no relevant support.", "",
    "5) CAPITALIZATION & PUNCTUATION",
    "9–10: Nearly flawless capitalization and punctuation; consistently supports readability.",
    "7–8: Only a few minor problems that do not affect readability.",
    "5–6: Generally appropriate; some errors but meaning remains clear.",
    "3–4: Several problems that sometimes make parts hard to follow.",
    "1–2: Frequent serious problems that obscure meaning.", "",
    "STRICT LENGTH POLICY", "The web server independently caps the FINAL score:",
    "- less than 50% of the minimum length: final score cannot exceed 4.0/10;", "- 50–79%: cannot exceed 5.0/10;", "- 80–99%: cannot exceed 6.0/10;",
    "- meets/exceeds minimum: no length cap.", "So judge the actual quality honestly, but do not ignore underlength in Task Achievement.", "",
    "ERROR CORRECTION", "List genuine errors only. Keep the student's intended meaning.",
    "For each error return the exact original wording, a minimal correction, issue type, and concise Vietnamese explanation.", "",
    "ABILITY-MATCHED SAMPLE", "Create ONE sample paragraph answering the same topic.", "Target CEFR must be B1 or B1+ only.",
    "Make it realistically about 0.5 point higher than the student's final level, not an unrealistic advanced essay.",
    "If the student's score is low, keep grammar/vocabulary accessible. Do not exceed B1+.",
    "Respect the required minimum length and keep the sample concise enough for a first-year student to copy into a notebook.", "",
    "Return ONLY valid JSON:",
    '{"criteria":{"grammar":1,"vocab":1,"organization":1,"task":1,"capPunc":1},"cefr":"A2|A2+|B1|B1+","overallFeedback":"Vietnamese concise feedback",' +
    '"sentenceErrors":[{"original":"...","correction":"...","issueType":"Grammar|Vocabulary|Spelling|Organization|Punctuation|Capitalization","explanation":"..."}],"sampleAnswer":"..."}'
  ].join("\n");
}
function clampScore_(v) { var n = Number(v); if (!isFinite(n)) return 1; return Math.max(1, Math.min(10, Math.round(n))); }
function gradeWriting_(app, lesson, text, leaves) {
  var g = quickWriting_(app, lesson, text, leaves);
  if (!g.wordCount) { g.aiPending = false; return g; }
  if (!hasAIKey_()) { g.aiPending = false; g.method = "pending"; g.feedback = "Chưa cài khoá AI trong GV Hub – giảng viên sẽ chấm tay."; return g; }
  var res = null;
  try { res = callAI_(writingPrompt_(lesson, text, g.wordCount)); } catch (e) { g.aiPending = true; g.feedback = "AI chưa chấm được (" + e.message + "). Giảng viên sẽ chấm lại."; return g; }
  var o = res.json || {}, c = o.criteria || {};
  var crit = { grammar: clampScore_(c.grammar), vocab: clampScore_(c.vocab), organization: clampScore_(c.organization), task: clampScore_(c.task), capPunc: clampScore_(c.capPunc) };
  var raw = round1_((crit.grammar + crit.vocab + crit.organization + crit.task + crit.capPunc) / 5);
  var capped = round1_(Math.min(raw, g.cap));
  g.criteria = crit; g.raw = raw; g.capped = capped;
  g.total = Math.max(0, round1_(capped - g.penalty));
  g.cefr = /^(A2\+?|B1\+?)$/.test(String(o.cefr || "")) ? String(o.cefr) : inferCefr_(capped);
  g.feedback = String(o.overallFeedback || "").slice(0, 3000);
  g.errors = (Array.isArray(o.sentenceErrors) ? o.sentenceErrors : []).slice(0, 40).map(function (x) {
    return { original: clean_(x.original, 400), correction: clean_(x.correction, 400), issueType: clean_(x.issueType, 30), explanation: clean_(x.explanation, 400) };
  });
  g.sample = String(o.sampleAnswer || "").slice(0, 4000);
  g.method = "ai:" + res.provider; g.aiPending = false;
  return g;
}
