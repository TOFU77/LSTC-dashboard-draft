"""記事の本文から「実装・量産の目標年」を拾う（AIは使わない）。

使い方:
  python pipeline/extract_targets.py --sample   … 第2階層のマス（分野×大テーマ×年）ごとに最新の記事1件だけ（試し）
  python pipeline/extract_targets.py            … 採用記事のうち、まだ読んでいないもの全部
- 本文は保存しない。保存するのは目標年と、その年が出てくる短い一文（80字まで）だけ。
- PDF の記事は読まない。相手サイトへの負荷を抑えるため1件ごとに1.5秒空ける。
- 結果：data/signals/targets_found.csv（url, target_year, snippet, checked, status）。
  mock/build_data.py が、見出しに年が無い記事の目標年としてこれを使う（見出し > 本文 > 推定ルール）。
"""
import argparse, csv, os, re, sys, time
from datetime import date
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIG = os.path.join(ROOT, "data", "signals")
OUT = os.path.join(SIG, "targets_found.csv")
UA = "Mozilla/5.0 (research dashboard collector; monthly)"
FIELDS = ["url", "org", "date", "target_year", "snippet", "checked", "status"]

YEAR = re.compile(r"(?<!\d)(20[2-4]\d)\s*(?:年度|年)(?!\s*\d{1,2}\s*月\s*\d{1,2}\s*日)(?!\d*月期)|(?:by|in|toward|until|FY)\s?(20[2-4]\d)", re.I)
# 目標・実装を表す語が同じ文にあるときだけ目標年とみなす（イベントの日付や過去の実績を拾わないため）
GOAL = re.compile(r"量産|実用化|商用|社会実装|実装|目指|目標|までに|開始予定|稼働|完成|導入|提供開始|供給開始|出荷|上市|展開|達成|mass production|commercial|launch|deploy|target|aim", re.I)


class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "header", "footer", "noscript"): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "header", "footer", "noscript") and self.skip: self.skip -= 1
    def handle_data(self, d):
        if not self.skip and d.strip(): self.out.append(d.strip())


# 中期ビジョン・目指す姿などの年は、技術の実装目標ではないので除く（toru指示）
# あわせて、SDGsの定型文・売上目標・市場予測・周年や大学の目標なども、技術の実装目標ではないので除く
NOT_GOAL = re.compile(r"ビジョン|目指す姿|将来像|ありたい姿|vision|SDGs|持続可能な開発|アジェンダ|周年|大学トップ", re.I)
NOT_NEAR = re.compile(r"売上|市場|予測|revenue|market", re.I)  # 年のすぐ近く（前後20字）にあるときだけ除く
STRONG = re.compile(r"量産|実用化|商用|社会実装|mass production|commercial", re.I)


def find_target(text, pub_year):
    """目標の語がある文の将来の年を拾う。年の直後に「量産・実用化・商用」が続くものを優先し、その中で近い年を選ぶ
    （例「2025年上期にサンプル出荷、2027年下期に量産」なら 2027）。"""
    best = None  # (優先度, 年, 抜粋)
    for sent in re.split(r"(?<=[。．.!?！？])\s*|\n", text):
        if not GOAL.search(sent) or NOT_GOAL.search(sent): continue
        s = re.sub(r"\s+", " ", sent).strip()
        for m in YEAR.finditer(s):
            y = int(m.group(1) or m.group(2))
            if not (pub_year < y <= pub_year + 20): continue
            if NOT_NEAR.search(s[max(0, m.start() - 20):m.end() + 20]): continue
            pri = 1 if STRONG.search(s[m.end():m.end() + 25]) or STRONG.search(s[max(0, m.start() - 25):m.start()]) else 0
            cand = (pri, -y, s[max(0, m.start() - 30):m.start() + 50])
            if best is None or cand[:2] > best[:2]: best = cand
    return (-best[1], best[2]) if best else None


def fetch_text(url):
    import requests
    r = requests.get(url, headers={"User-Agent": UA}, timeout=30); r.raise_for_status()
    if "pdf" in r.headers.get("content-type", "").lower(): return None
    r.encoding = r.apparent_encoding or r.encoding
    p = Text(); p.feed(r.text); return "\n".join(p.out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--sample", action="store_true"); ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    sig = [r for r in csv.DictReader(open(os.path.join(SIG, "signals.csv"), encoding="utf-8-sig"))
           if r["themes"] != "UNC" and r["url"].startswith("http") and not r["url"].lower().endswith(".pdf")]
    done = {}
    if os.path.exists(OUT):
        for r in csv.DictReader(open(OUT, encoding="utf-8-sig")): done[r["url"]] = r
    todo = [r for r in sig if r["url"] not in done]
    if a.sample:  # 第2階層のマス（分野×大テーマ×年）ごとに最新の1件
        pick = {}
        for r in sorted(todo, key=lambda r: r["date"], reverse=True):
            for d in [x for x in r["domain"].split("/") if x]:
                for t in r["themes"].split("|"):
                    pick.setdefault((d, t, r["date"][:4]), r)
        todo = list({r["url"]: r for r in pick.values()}.values())
    if a.limit: todo = todo[:a.limit]
    print(f"読む記事 {len(todo)} 件（読了済み {len(done)} 件）", flush=True)
    found = 0
    for i, r in enumerate(todo, 1):
        row = {"url": r["url"], "org": r["org"], "date": r["date"], "target_year": "", "snippet": "", "checked": date.today().isoformat(), "status": ""}
        try:
            text = fetch_text(r["url"])
            if text is None: row["status"] = "PDFのため読まない"
            else:
                hit = find_target(text, int(r["date"][:4]) if r["date"] else date.today().year)
                if hit: row.update(target_year=hit[0], snippet=hit[1], status="あり"); found += 1
                else: row["status"] = "なし"
        except Exception as e:
            row["status"] = f"読めない（{type(e).__name__}）"
        done[r["url"]] = row
        if i % 20 == 0: print(f"  {i}/{len(todo)}（目標年あり {found}）", flush=True)
        time.sleep(1.5)
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(sorted(done.values(), key=lambda r: r["date"], reverse=True))
    print(f"今回 {len(todo)} 件読み、目標年あり {found} 件 → {OUT}")


if __name__ == "__main__":
    main()
