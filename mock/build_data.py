# 画面モック用データを CSV から JSON にまとめる
import csv, json, re, sys, os
base = sys.argv[1]  # project data dir
rd = lambda p: list(csv.DictReader(open(os.path.join(base, p), encoding="utf-8-sig")))
themes = rd("master/big_themes.csv")
syn = {r["subtag_or_alias"]: [t for t in r["big_theme_ids"].split("|") if t] for r in rd("master/theme_synonyms.csv")}
players = rd("master/players.csv")
seeds = rd("initial/seed_units.csv")
cases = rd("initial/cases.csv")
# 実記事（pipeline/build_signals.py の出力）。無ければ初期の試作データで描く
SIG_REAL = os.path.join(base, "signals", "signals.csv")
sig = rd("signals/signals.csv") if os.path.exists(SIG_REAL) else rd("initial/sample_signals.csv") + rd("initial/sample_signals_temp_menlo.csv")
COLS = ["材料", "製造", "デバイス", "モジュール・システム", "サービス"]
DEC = ["1950s","1960s","1970s","1980s","1990s","2000s","2010s","2020s"]
def dec_index(s):
    m = re.search(r"(19|20)\d0s", s); return DEC.index(m.group(0)) if m else None
out_themes = []
seed_by_theme = {}
for u in seeds:
    for t in themes:
        if u["unit_id"] in t["seed_units"].split(","):
            seed_by_theme.setdefault(t["id"], []).append({"id": u["unit_id"], "unit": u["unit"], "decade": u["decade"], "rnd": u["adjacent_rnd"], "lineage": u.get("lineage","")})
for t in themes:
    out_themes.append({"id": t["id"], "name": t["big_theme"], "cols": t["main_columns"].split("/"),
        "first": dec_index(t["first_seen_in_sources"]), "firstLabel": t["first_seen_in_sources"],
        "barriers": [b for b in t["barrier_tags(仮)"].split(",") if b], "seeds": seed_by_theme.get(t["id"], [])})
# case theme -> big theme via synonyms
out_cases = []
for c in cases:
    ids = syn.get(c["theme"], [])
    for col in c["column"].split("/"):
        for i in ids:
            out_cases.append({"id": c.get("case_id", ""), "theme": i, "col": col, "decade": c["decade"], "app": c["driving_application"],
                "domain": c["domain"], "req": c["requirement"], "event": c["event"], "status": c["status"], "src": c["source"]})
# 実装の目標年：見出しに書かれた将来の年（例「2027年の量産」）。無ければ data/master/targets.csv の推定ルール
TGT_RE = re.compile(r"(?<!\d)(20[2-4]\d)\s*(?:年度|年)(?!\d*月期)(?!\s*\d+月\d+日)|(?:FY|by|in|toward|until)\s?(20[2-4]\d)", re.I)
TGT_RULES = rd("master/targets.csv") if os.path.exists(os.path.join(base, "master", "targets.csv")) else []
# 本文から拾った目標年（pipeline/extract_targets.py）。本文そのものは持たず、年と短い一文だけ
TGT_FOUND = {r["url"]: r for r in rd("signals/targets_found.csv") if r["status"] == "あり"} if os.path.exists(os.path.join(base, "signals", "targets_found.csv")) else {}
def target_of(org, date, *titles, url=""):
    y0 = int(date[:4]) if date else 0
    for t in titles:
        ys = [int(m.group(1) or m.group(2)) for m in TGT_RE.finditer(t or "")]
        ys = [y for y in ys if y > y0]
        if ys: return max(ys), "見出し", ""
    f = TGT_FOUND.get(url)
    if f and f["target_year"] and int(f["target_year"]) > y0: return int(f["target_year"]), "本文", f["snippet"]
    for r in TGT_RULES:
        if r["org"] == org and any(re.search(r["pattern"], t or "") for t in titles):
            y = int(r["target_year"])
            if y > y0: return y, "推定", r["basis"]
    return None, "", ""
out_sig = []
for s in sig:
    if "themes" in s:  # 実記事の形式
        ty, tsrc, tbasis = target_of(s["org"], s["date"], s["title"], s["headline"], url=s["url"])
        out_sig.append({"org": s["org"], "date": s["date"], "title": s["headline"], "url": s["url"], "target": ty, "targetSrc": tsrc, "targetBasis": tbasis,
            "col": s["column"], "type": s["article_type"], "domains": [d for d in s["domain"].split("/") if d],
            "themes": [t for t in s["themes"].split("|") if t] or ["UNC"], "sub": s["sub"]})
        continue
    if s["column"] == "対象外": continue
    th = s["theme"]
    m = re.match(r"^((?:T\d\d\|?)+)\s*(.*)$", th)
    if m:
        ids = m.group(1).split("|"); sub = m.group(2) or th
    else:
        ids = syn.get(th, []); sub = th
    if not ids: ids = ["UNC"]
    out_sig.append({"org": s["org"], "date": s["date"], "title": s["headline_summary"], "url": s["url"],
        "col": s["column"], "type": s["article_type"], "domains": [d for d in s["domain"].split("/") if d],
        "themes": ids, "sub": sub})
pl = [{"id": p["player"], "name": p["official_name"], "country": p["country"], "mode": p["mode"], "side": p.get("side") or "技術側"} for p in players]
data = {"themes": out_themes + [{"id": "UNC", "name": "未分類", "cols": [], "first": None, "firstLabel": "", "barriers": [], "seeds": []}],
        "cols": COLS, "cases": out_cases, "signals": out_sig, "players": pl,
        "domains": ["自動車","医療","フィジカルAI","記憶産業","防衛防災","航空宇宙","エネルギー"]}
# 第2階層へのアイコン（mock/assets/icons/dom_<領域>.png, grp_<グループID>.png）を埋め込む
import base64 as _b64, glob as _glob
_IC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "icons")
data["icons"] = {os.path.basename(f)[:-4]: "data:image/png;base64," + _b64.b64encode(open(f, "rb").read()).decode()
                 for f in sorted(_glob.glob(os.path.join(_IC, "*.png")))}
# 資料の事例の根拠段落（pipeline/extract_case_texts.py）。URL の無い事例だけ、本文の段落を持つ
CT = os.path.join(base, "initial", "case_texts.json")
data["caseTexts"] = json.load(open(CT, encoding="utf-8")) if os.path.exists(CT) else {}
data["groups"] = [{"id": g["group_id"], "name": g["group_name"], "ids": g["theme_ids"].split("|")} for g in rd("master/theme_groups.csv")]
# 段5：Claude が書いた「今月の動き」（pipeline/prep_summary.py → data/signals/summaries.json）
SUM = os.path.join(base, "signals", "summaries.json")
data["summary"] = json.load(open(SUM, encoding="utf-8")) if os.path.exists(SUM) else None
data["updated"] = max([s["date"] for s in out_sig if s["date"]], default="")
json.dump(data, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
print(len(out_sig), len(out_cases))
