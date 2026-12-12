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
            out_cases.append({"theme": i, "col": col, "decade": c["decade"], "app": c["driving_application"],
                "domain": c["domain"], "req": c["requirement"], "event": c["event"], "status": c["status"], "src": c["source"]})
out_sig = []
for s in sig:
    if "themes" in s:  # 実記事の形式
        out_sig.append({"org": s["org"], "date": s["date"], "title": s["headline"], "url": s["url"],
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
pl = [{"id": p["player"], "name": p["official_name"], "country": p["country"], "mode": p["mode"]} for p in players]
data = {"themes": out_themes + [{"id": "UNC", "name": "未分類", "cols": [], "first": None, "firstLabel": "", "barriers": [], "seeds": []}],
        "cols": COLS, "cases": out_cases, "signals": out_sig, "players": pl,
        "domains": ["自動車","医療","フィジカルAI","記憶産業","防衛防災","航空宇宙","エネルギー"]}
data["groups"] = [{"id": g["group_id"], "name": g["group_name"], "ids": g["theme_ids"].split("|")} for g in rd("master/theme_groups.csv")]
# 段5：Claude が書いた「今月の動き」（pipeline/prep_summary.py → data/signals/summaries.json）
SUM = os.path.join(base, "signals", "summaries.json")
data["summary"] = json.load(open(SUM, encoding="utf-8")) if os.path.exists(SUM) else None
data["updated"] = max([s["date"] for s in out_sig if s["date"]], default="")
json.dump(data, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
print(len(out_sig), len(out_cases))
