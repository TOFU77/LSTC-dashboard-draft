"""段5（Claudeによる要約）の入力を作る。AIはここでは使わない。

使い方: python pipeline/prep_summary.py [--since 2026-11-12] [--until 2026-12-12]
- 期間内の「採用」記事の見出しを大テーマごとに並べ、前の同じ長さの期間との件数比較を付ける。
- 期間内の「未分類」の見出しも並べる（辞書に無い新しいタグ候補を探すため）。
- 出力：data/signals/summary_input.md。記事本文は使わない（見出し・日付・機関・URLだけ）。

この入力を読んだ Claude が data/signals/summaries.json を書く（形式は SUMMARY_FORMAT を参照）。
画面（mock/build_data.py）は summaries.json があれば「今月の動き」として表示する。
"""
import argparse, csv, collections, os
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIG = os.path.join(ROOT, "data", "signals")

SUMMARY_FORMAT = """{
  "period": {"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"},
  "generated": "YYYY-MM-DD",
  "overall": "期間全体の動き（3〜5文）",
  "themes": {
    "T06": {"summary": "この大テーマの期間内の動き（1〜3文）", "points": [{"text": "注目記事の一言", "url": "元記事URL"}]}
  },
  "hypotheses": {
    "自動車": [{"pair": "T17 パワー半導体（デバイス）× 自動車（モジュール・システム）", "reason": "つながりそうな理由（研究だけ・上流だけのテーマなどから）", "evidence": [{"text": "根拠の記事", "url": "URL"}]}]
  },
  "quiet": {
    "T05": {"level": "全期間0件 | 期間0件", "note": "記事が無い理由の見立て（見落とし・辞書不足・発表が少ない分野など）", "candidates": ["収集先に足す候補の機関"]}
  }
}"""


def main():
    rows = list(csv.DictReader(open(os.path.join(SIG, "tagged.csv"), encoding="utf-8-sig")))
    latest = min(max(r["date"] for r in rows if r["date"]), date.today().isoformat())  # 未来の日付が紛れても今日まで
    ap = argparse.ArgumentParser()
    ap.add_argument("--until", default=latest)
    ap.add_argument("--since", default=(date.fromisoformat(latest) - timedelta(days=30)).isoformat())
    a = ap.parse_args()
    span = date.fromisoformat(a.until) - date.fromisoformat(a.since)
    prev_from = (date.fromisoformat(a.since) - span).isoformat()
    themes = {r["id"]: r["big_theme"] for r in csv.DictReader(open(os.path.join(ROOT, "data", "master", "big_themes.csv"), encoding="utf-8-sig"))}

    cur = [r for r in rows if a.since <= r["date"] <= a.until]
    prev = [r for r in rows if prev_from <= r["date"] < a.since]
    by_t, prev_n = collections.defaultdict(list), collections.Counter()
    for r in cur:
        if r["status"] == "採用":
            for t in r["themes"].split("|"): by_t[t].append(r)
    for r in prev:
        if r["status"] == "採用":
            for t in r["themes"].split("|"): prev_n[t] += 1

    out = [f"# 段5 要約の入力（{a.since}〜{a.until}）", "",
           f"採用 {sum(r['status']=='採用' for r in cur)} 件・未分類 {sum(r['status']=='未分類' for r in cur)} 件（前の期間 {prev_from}〜：採用 {sum(r['status']=='採用' for r in prev)} 件）", "",
           "## 書いてほしいもの", "data/signals/summaries.json に次の形で。見出しから読み取れる範囲だけを書き、推測は「〜の可能性」と明記する。",
           "**記事の内容だけを書く。** 収集先の追加・辞書の修正・件数の増減の理由など、制作作業のメモは書かない（画面に出るため）。特に「〇〇を足した（直した・調べた）が、〇〇だった」という、作業した側の行為を書いた文は書かない。",
           "辞書に足す語の候補は data/signals/new_tags.csv（tag,themes,reason,example,status）に別に書き、toru の承認を受ける。", "", "```json", SUMMARY_FORMAT, "```", "",
           "## 大テーマごとの採用記事"]
    for tid in sorted(by_t, key=lambda t: -len(by_t[t])):
        out += ["", f"### {tid} {themes.get(tid, '')}（{len(by_t[tid])}件、前の期間 {prev_n[tid]}件）"]
        out += [f"- {r['date']}｜{r['org']}｜{r['title']}｜{r['url']}" for r in sorted(by_t[tid], key=lambda r: r["date"], reverse=True)]
    quiet = [t for t in themes if t not in by_t]
    out += ["", f"### 期間内の記事が無い大テーマ：{'・'.join(quiet) if quiet else 'なし'}"]
    # 見落としの手がかり：収集した全期間での件数と、扱っている機関。0件のテーマは、注目プレイヤーの見落としか辞書の不足の可能性
    tot, orgs = collections.Counter(), collections.defaultdict(collections.Counter)
    for r in rows:
        if r["status"] == "採用":
            for t in r["themes"].split("|"): tot[t] += 1; orgs[t][r["org"]] += 1
    first = min(r["date"] for r in rows if r["date"])
    out += ["", f"## 大テーマ別の件数（収集した全期間 {first}〜）と主な機関", "全期間で0件のテーマは、見落としているプレイヤーがいる（または辞書の不足）可能性が高い。summaries.json の quiet に、0件の理由の見立てと、収集先に足す候補の機関を書く。", ""]
    out += [f"- {t} {themes[t]}：期間 {len(by_t.get(t, []))}件／全期間 {tot[t]}件" + (f"（{'、'.join(f'{o}{n}' for o, n in orgs[t].most_common(3))}）" if tot[t] else "") for t in themes]
    unc = [r for r in cur if r["status"] == "未分類"]
    out += ["", f"## 未分類の見出し（{len(unc)}件。新しいタグ候補を探す）"]
    out += [f"- {r['date']}｜{r['org']}｜{r['title']}" for r in sorted(unc, key=lambda r: r["date"], reverse=True)]
    path = os.path.join(SIG, "summary_input.md")
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"期間 {a.since}〜{a.until}：採用 {sum(len(v) for v in by_t.values())} 件（テーマ延べ）、未分類 {len(unc)} 件 → {path}")


if __name__ == "__main__":
    main()
