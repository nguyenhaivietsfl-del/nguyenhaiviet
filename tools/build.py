#!/usr/bin/env python3
"""Sound to Speech – tạo dữ liệu câu hỏi, các trang units/tests và dist/Code.gs (GV Hub riêng).
    python3 tools/build.py
Mật khẩu GV Hub lấy từ private/hub-config.json (không đưa lên GitHub)."""
import json, pathlib, random, sys
root = pathlib.Path(__file__).resolve().parent.parent
def rd(p): return (root / p).read_text(encoding="utf-8")
sys.path.insert(0, str(root / "tools"))
import pron_content as PC
VER = "3"
SITE = "https://nguyenhaivietsfl-del.github.io/nguyenhaiviet/"
LV = {"NB": 0, "TH": 1, "VD": 2, "VDC": 3}
rnd = random.Random(20261221)
def q_of(qid, f): return {"id": qid, "lv": f[0], "s": f[1], "x": f[2]}
apps, units, pools = {}, [], {}
for un in PC.UNITS:
    facts = [("U%02d-%03d" % (un["n"], i + 1), f) for i, f in enumerate(un["facts"])]
    by = {lv: [x for x in facts if x[1][0] == lv] for lv in LV}
    for lv in by: rnd.shuffle(by[lv])
    nbth = by["NB"] + by["TH"]; vdc = by["VDC"][:5]; vd = by["VD"][:40 - len(nbth) - len(vdc)]
    sel = sorted(nbth + vdc + vd, key=lambda x: (LV[x[1][0]], x[0])); assert len(sel) == 40
    pools[un["n"]] = {"NB": by["NB"], "TH": by["TH"], "VD": by["VD"][len(vd):], "VDC": by["VDC"][5:]}
    units.append({"id": "U%02d" % un["n"], "title": un["title"], "desc": un["desc"], "durationMin": 30, "qs": [q_of(i, f) for i, f in sel]})
tests, used = [], set()
def pick(n, lv, t):
    lst = [x for x in pools[n][lv] if x[1][1] not in used] or pools[n][lv]
    x = lst[t % len(lst)] if lv in ("NB", "TH") else lst[0]; used.add(x[1][1]); return x
for t in range(10):
    ch = [pick(n, lv, t) for n in range(1, 13) for lv in ("NB", "TH")]
    ch += [pick((t * 10 + j) % 12 + 1, "VD", t) for j in range(10)] + [pick((t * 6 + j + 5) % 12 + 1, "VDC", t) for j in range(6)]
    ch.sort(key=lambda x: (LV[x[1][0]], x[0])); assert len({x[1][1] for x in ch}) == 40
    tests.append({"id": "T%02d" % (t + 1), "title": "Đề tổng hợp số %d" % (t + 1),
        "desc": "40 câu Đúng/Sai Unit 1–12 · 24 câu Nhận biết–Thông hiểu (60%) · 16 câu Vận dụng–Vận dụng cao (40%)",
        "durationMin": 16, "qs": [q_of("T%02d-%s" % (t + 1, i), f) for i, f in ch]})
PT = rd("tools/pron_template.html")
SUB = "Sound to Speech · A practical course in English Pronunciation · ThS. Nguyễn Hải Việt"
for app_id, name, title, mode, lessons, page, data, extra in [
    ("PRON-UNITS", "[Phát âm] Luyện tập 12 Units (Đúng/Sai)", "Sound to Speech – Luyện tập theo Unit", "unit", units, "units.html", "data-units.js",
     {"TITLE": "Sound to Speech – Luyện tập 12 Units (Đúng/Sai)", "HEAD": "Luyện phát âm – 12 Units", "LISTH": "Các Unit", "RULEH": "Cách luyện tập", "GO": "Vào danh sách Unit",
      "INTRO": "Luyện tập lý thuyết phát âm theo giáo trình Sound to Speech: 12 units, mỗi unit 40 câu Đúng/Sai, mỗi câu 20 giây. Trả lời xong có ngay đáp án và giải thích."}),
    ("PRON-TESTS", "[Phát âm] 10 Đề tổng hợp (Đúng/Sai)", "Sound to Speech – Đề tổng hợp", "test", tests, "tests.html", "data-tests.js",
     {"TITLE": "Sound to Speech – 10 Đề tổng hợp (Đúng/Sai)", "HEAD": "Đề tổng hợp – Unit 1 đến 12", "LISTH": "10 đề tổng hợp", "RULEH": "Quy chế làm bài", "GO": "Vào danh sách đề",
      "INTRO": "10 đề tổng hợp kiến thức Unit 1–12, mỗi đề 40 câu Đúng/Sai: 60% Nhận biết – Thông hiểu, 40% Vận dụng – Vận dụng cao. Mỗi câu 20 giây."})]:
    ex = {"id": app_id, "title": title, "mode": mode, "secPerQ": 20, "passMark": 6.0, "maxLeaves": 5, "openAll": True, "lessons": lessons}
    apps[app_id] = {"id": app_id, "name": name, "type": "practice", "url": SITE + page, "passMark": 6.0, "maxLeaves": 5, "openAll": True, "exam": ex, "key": {}}
    (root / data).write_text("/* Sound to Speech – dữ liệu câu Đúng/Sai. Tự sinh bởi tools/build.py */\nwindow.EXAM = " + json.dumps(ex, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    h = PT
    for k, v in dict(extra, ROOT="", LOGO="S", SUB=SUB, BACK="./", BACKTXT="Trang chủ Sound to Speech", DATA=data).items(): h = h.replace("{{" + k + "}}", v)
    (root / page).write_text(h.replace("{{V}}", VER), encoding="utf-8")

# ---------- READING WRITING 1 – Writing Skills ----------
RW1_TOPICS = json.loads(rd("tools/rw1_topics.json"))
rw1_lessons = [{"id": t["code"], "title": t["title"], "prompt": t["prompt"], "minWords": t["minWords"], "durationMin": 45} for t in RW1_TOPICS]
rw1_exam = {"id": "RW1-WRITING", "title": "Reading Writing 1 – Writing Skills", "timeMin": 45, "passMark": 6.0, "openAll": True,
            "penaltyPerViolation": 0.2, "freeViolations": 1, "lessons": rw1_lessons}
apps["RW1-WRITING"] = {"id": "RW1-WRITING", "name": "[Viết] Reading Writing 1 – Writing Skills", "type": "writing", "url": SITE + "reading-writing-1/",
                       "passMark": 6.0, "openAll": True, "durationMin": 45, "exam": rw1_exam, "key": {}}
(root / "reading-writing-1/rw1-data.js").write_text("/* Reading Writing 1 – danh sách đề. Tự sinh bởi tools/build.py */\nwindow.EXAM = " + json.dumps(rw1_exam, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")

dash = rd("apps-script/dashboard.html").replace("{{CSS}}", rd("css/style.css")).replace("{{GRADER}}", rd("js/grader.js")) \
    .replace("{{COMMON}}", rd("js/common.js")).replace("{{DASH}}", rd("apps-script/dashboard.js"))
pw = json.loads(rd("private/hub-config.json"))["password"]
out = "\n\n".join(["/* GV HUB – SOUND TO SPEECH (Phát âm). File tự sinh bởi tools/build.py. Dán TOÀN BỘ vào Apps Script. */",
    rd("apps-script/hub.js").replace("__HUB_PASSWORD__", pw),
    "var BUILTIN_APPS = " + json.dumps(apps, ensure_ascii=False, indent=1) + ";",
    rd("js/grader.js"), "var DASHBOARD_HTML = " + json.dumps(dash, ensure_ascii=False) + ";"])
(root / "dist").mkdir(exist_ok=True); (root / "dist/Code.gs").write_text(out, encoding="utf-8")
print("OK – dist/Code.gs", len(out), "ký tự")
