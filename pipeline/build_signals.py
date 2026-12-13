"""画面に載せる記事表を作る（段4の手前。AIは使わない）。

使い方: python pipeline/build_signals.py [--tagged data/signals/tagged.csv] [--out data/signals/signals.csv]
- tagged.csv の「除外」以外を対象に、列（材料〜サービス）・記事の性格・用途の領域を付ける。
- 手で付けた表（URLで照合）があればそれを最優先。column が「対象外」なら画面に載せない。
    data/master/signal_overrides.csv（今後の手直し用）
    data/initial/sample_signals.csv, data/initial/sample_signals_temp_menlo.csv（初期の手作業ラベル）
- 手の表に無い記事は pipeline/config/classify.toml のキーワード規則で付ける。
"""
import argparse, csv, os, sys, tomllib, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from sift_and_tag import hit  # 語の当て方はふるい分けと同じにする

OVERRIDES = ["data/master/signal_overrides.csv", "data/initial/sample_signals.csv", "data/initial/sample_signals_temp_menlo.csv"]
FIELDS = ["org", "date", "title", "headline", "url", "column", "article_type", "domain", "themes", "sub", "label_source"]


def load_overrides():
    ov = {}
    for p in OVERRIDES:  # 先に読んだ表が優先
        fp = os.path.join(ROOT, p)
        if not os.path.exists(fp): continue
        for r in csv.DictReader(open(fp, encoding="utf-8-sig")):
            if r.get("url") and r["url"] not in ov: ov[r["url"]] = r
    return ov


def first_hit(rules, t):
    for rule in rules:
        if any(hit(w, t) for w in rule["words"]): return rule["name"]
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tagged", default=os.path.join(ROOT, "data", "signals", "tagged.csv"))
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "signals", "signals.csv"))
    a = ap.parse_args()
    cf = tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "classify.toml"), "rb"))
    theme_cols = {r["id"]: r["main_columns"].split("/")[0] for r in csv.DictReader(open(os.path.join(ROOT, "data", "master", "big_themes.csv"), encoding="utf-8-sig"))}
    ov = load_overrides()
    conf_fp = os.path.join(ROOT, "data", "signals", "conf_raw.csv")  # 学会：記事の性格は collect_conf.py が付けた kind（招待講演／Best Paper）
    conf_kind = {r["url"]: r["kind"] for r in csv.DictReader(open(conf_fp, encoding="utf-8-sig"))} if os.path.exists(conf_fp) else {}
    out, n_manual, n_rule, n_off = [], 0, 0, 0
    for r in csv.DictReader(open(a.tagged, encoding="utf-8-sig")):
        if r["status"] == "除外": continue
        t = unicodedata.normalize("NFKC", r["title"])
        themes = [x for x in r["themes"].split("|") if x]
        subs = [x for x in r["subtags"].split("|") if x]
        row = {"org": r["org"], "date": r["date"], "title": r["title"], "headline": r["title"], "url": r["url"],
               "themes": "|".join(themes) or "UNC", "sub": subs[0] if subs else "未分類"}
        m = ov.get(r["url"])
        if m:
            if m.get("column") == "対象外": n_off += 1; continue
            row.update(column=m["column"], article_type=m.get("article_type", ""), domain=m.get("domain", ""), label_source="手作業")
            if m.get("headline_summary"): row["headline"] = m["headline_summary"]
            n_manual += 1
        else:
            tc = t
            for w in cf.get("column_ignore", []): tc = tc.replace(unicodedata.normalize("NFKC", w), "")
            col = first_hit(cf["column"], tc) or cf["org_column"].get(r["org"], "") or theme_cols.get(themes[0] if themes else "", "") or "サービス"
            doms = [d for d, ws in cf["domain"].items() if any(hit(w, t) for w in ws)]
            row.update(column=col, article_type=conf_kind.get(r["url"]) or first_hit(cf["type"], t) or "その他", domain="/".join(doms), label_source="規則")
            n_rule += 1
        out.append(row)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(out)
    print(f"画面に載せる {len(out)} 件（手作業ラベル {n_manual} / 規則 {n_rule}）、対象外 {n_off} 件 → {a.out}")


if __name__ == "__main__":
    main()
