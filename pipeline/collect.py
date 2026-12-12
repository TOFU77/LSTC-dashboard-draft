"""一覧ページから記事の見出し・日付・URLを集める（段1）。

使い方: python pipeline/collect.py [--org 産総研] [--out data/signals/raw.csv]
- 記事本文は取得しない。見出し・日付・URLのみ。
- 既に取得済みのURLは追記しない（差分のみ追加）。
- render="js" の機関は Playwright があれば使い、無ければ飛ばして警告する。
"""
import argparse, csv, os, re, sys, time, tomllib
from datetime import date
from html.parser import HTMLParser
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (research dashboard collector; monthly)"
MONTHS = {m: i+1 for i, m in enumerate(["january","february","march","april","may","june","july","august","september","october","november","december"])}
EN_DATE = re.compile(r"\b(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+(\d{1,2}),\s*(20\d{2})", re.I)
LEAD_JUNK = [
    re.compile(r"^\s*UPDATE:\s*", re.I),
    re.compile(r"^\s*(20\d{2})[./年-]\d{1,2}[./月-]\d{1,2}(?!\d)日?(?!日)(?!\s*(から|まで|より|に|の|〜|～|-))\s*"),  # 「…日からの大雪」のような見出し本体の日付は残す
    EN_DATE and re.compile(r"^\s*" + EN_DATE.pattern + r"\s*", re.I),
]
DATE_RES = [
    re.compile(r"(20\d{2})[./年-](\d{1,2})[./月-](\d{1,2})"),
    re.compile(r"/(20\d{2})/(\d{2})/(\d{2})"),          # /2026/12/09
    re.compile(r"/(20\d{2})/(\d{2})(\d{2})(?:_\d+)?\.html"),  # /2026/1203.html（NTTドコモビジネス）
    re.compile(r"(20\d{2})(\d{2})(\d{2})"),            # 20261209
]


class LinkParser(HTMLParser):
    """<a href> と、そのリンク文字列、直前のテキスト（日付拾い用）を集める。"""
    HEADS = {"h1", "h2", "h3", "h4", "h5"}
    def __init__(self):
        super().__init__(); self.links = []; self._a = None; self._buf = []; self._head = []; self._inhead = 0; self._recent = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._a = dict(attrs).get("href"); self._buf = []; self._head = []; self._inhead = 0
        elif tag in self.HEADS and self._a is not None:
            self._inhead += 1
    def handle_endtag(self, tag):
        if tag in self.HEADS and self._inhead: self._inhead -= 1
        if tag == "a" and self._a is not None:
            norm = lambda b: re.sub(r"\s+", " ", " ".join(b)).strip()
            text, head = norm(self._buf), norm(self._head)
            # リンクの中に見出し要素（h1〜h5）があれば、それを見出しとする（抜粋文の混入を防ぐ）
            self.links.append((self._a, head or text, text, " ".join(self._recent[-6:])))
            self._a = None
    def handle_data(self, data):
        if self._a is not None:
            self._buf.append(data)
            if self._inhead: self._head.append(data)
        d = data.strip()
        if d: self._recent.append(d)


def find_date(*texts):
    for t in texts:
        m = EN_DATE.search(t or "")
        if m:
            mo = MONTHS.get(m.group(1).lower()) or next(v for k, v in MONTHS.items() if k.startswith(m.group(1).lower()[:3]))
            try: return date(int(m.group(3)), mo, int(m.group(2))).isoformat()
            except ValueError: pass
        for r in DATE_RES:
            m = r.search(t or "")
            if m:
                y, mo, d = map(int, m.groups())
                try: return date(y, mo, d).isoformat()
                except ValueError: pass
    return ""


def fetch(url, render=None):
    if render == "js":
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print(f"  [skip] {url}: Playwright が無いため JavaScript 描画のページを取れません", file=sys.stderr); return ""
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(user_agent=UA); pg.goto(url, wait_until="networkidle")
            for _ in range(2):  # 「もっとみる」を押して件数を増やす
                btn = pg.get_by_text("もっとみる", exact=True)
                if btn.count(): btn.first.click(); pg.wait_for_timeout(2000)
            html = pg.content(); b.close(); return html
    import requests
    r = requests.get(url, headers={"User-Agent": UA}, timeout=30); r.raise_for_status()
    r.encoding = r.apparent_encoding or r.encoding
    return r.text


def clean_title(text, strips):
    t = text
    for r in LEAD_JUNK:  # 頭の UPDATE: と日付は1回だけ消す（見出し自体が日付で始まる場合を守る）
        t = r.sub("", t, count=1)
    for _ in range(3):  # 社名・分類は重なっていることがある
        before = t
        for r in strips: t = r.sub("", t, count=1)
        if t == before: break
    return t.strip()


def collect_org(org):
    pat = re.compile(org["link_pattern"]); skips = [re.compile(s) for s in org.get("skip_url", [])]
    strips = [re.compile(s) for s in org.get("strip_title", [])]; minlen = org.get("min_title_len", 8)
    seen, rows = set(), []
    for lu in org["list_urls"]:
        print(f"  {org['id']}: {lu}")
        html = fetch(lu, org.get("render"))
        p = LinkParser(); p.feed(html)
        for href, text, full, before in p.links:
            if not href or not text: continue
            url = urljoin(lu, href)
            if not pat.search(url) or any(s.search(url) for s in skips) or url in seen: continue
            title = clean_title(text, strips)
            if len(title) < minlen: continue
            seen.add(url)
            rows.append({"org": org["id"], "date": find_date(full, url, before), "title": title[:300], "url": url})
        time.sleep(1.5)  # 相手サイトへの負荷を抑える
    return rows


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--org"); ap.add_argument("--out", default=os.path.join(ROOT, "data", "signals", "raw.csv"))
    a = ap.parse_args()
    orgs = tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "orgs.toml"), "rb"))["org"]
    if a.org: orgs = [o for o in orgs if o["id"] == a.org]
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    old = {}
    if os.path.exists(a.out):
        for r in csv.DictReader(open(a.out, encoding="utf-8-sig")): old[r["url"]] = r
    added = 0
    for o in orgs:
        try:
            for r in collect_org(o):
                if r["url"] not in old:
                    r["collected"] = date.today().isoformat(); old[r["url"]] = r; added += 1
        except Exception as e:
            print(f"  [error] {o['id']}: {e}", file=sys.stderr)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["org", "date", "title", "url", "collected"]); w.writeheader()
        for r in sorted(old.values(), key=lambda r: (r["date"], r["org"]), reverse=True): w.writerow(r)
    print(f"追加 {added} 件 / 合計 {len(old)} 件 → {a.out}")


if __name__ == "__main__":
    main()
