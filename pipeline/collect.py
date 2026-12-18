"""一覧ページから記事の見出し・日付・URLを集める（段1）。

使い方: python pipeline/collect.py [--org 産総研] [--out data/signals/raw.csv]
- 記事本文は取得しない。見出し・日付・URLのみ。
- 既に取得済みのURLは追記しない（差分のみ追加）。
- render="js" の機関は Playwright があれば使い、無ければ飛ばして警告する。
- 続きのページ（page_url / year_url / more_button）も読む。初回は backfill_since まで遡り、
  2回目以降は前回取れた最新の日付に届いたところで打ち切る（機関ごとの状態は data/signals/collect_state.json）。
"""
import argparse, csv, html as htmllib, json, os, re, sys, time, tomllib
from datetime import date
from html.parser import HTMLParser
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (research dashboard collector; monthly)"
MONTHS = {m: i+1 for i, m in enumerate(["january","february","march","april","may","june","july","august","september","october","november","december"])}
EN_DATE = re.compile(r"\b(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+(\d{1,2}),\s*(20\d{2})", re.I)
EN_DATE_DMY = re.compile(r"\b(\d{1,2})\s+(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)\b\.?\s*,?\s*(20\d{2})\b", re.I)  # 10 December 2026（住友電工）、02 Apr 2025（MediaTek）、13 Oct , 2026（ASE）
LEAD_JUNK = [
    re.compile(r"^\s*UPDATE:\s*", re.I),
    re.compile(r"^\s*(20\d{2})[./年-]\d{1,2}[./月-]\d{1,2}(?!\d)日?(?!日)(?!\s*(から|まで|より|に|の|〜|～|-))\s*"),  # 「…日からの大雪」のような見出し本体の日付は残す
    EN_DATE and re.compile(r"^\s*" + EN_DATE.pattern + r"\s*", re.I),
]
DATE_RES = [
    re.compile(r"(20\d{2})[./年-](\d{1,2})[./月-](\d{1,2})(?!\d)"),  # /2026/11/20261127 の「2026/11/20」は拾わない（JAXA）
    re.compile(r"/(20\d{2})/(\d{2})/(\d{2})(?!\d)"),          # /2026/12/09
    re.compile(r"/(20\d{2})/(\d{2})(\d{2})(?:_\d+)?\.html"),  # /2026/1203.html（NTTドコモビジネス）
    re.compile(r"(20\d{2})(\d{2})(\d{2})"),            # 20261209
]


class LinkParser(HTMLParser):
    """<a href> と、そのリンク文字列、直前のテキスト（日付拾い用）を集める。"""
    HEADS = {"h1", "h2", "h3", "h4", "h5"}
    def __init__(self, title_class=None):
        self.title_class = title_class; self._tc = None  # 見出しが h1〜h5 でなく <p class="title"> などの一覧用（Samsung・鴻海）
        super().__init__(); self.links = []; self._a = None; self._buf = []; self._head = []; self._inhead = 0; self._recent = []
        self.heads = []; self._h = None  # リンクの外にある見出し要素（title_after 用）：[位置, 文字列]
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._a = dict(attrs).get("href"); self._buf = []; self._head = []; self._inhead = 0; self._tc = None
        elif tag in self.HEADS:
            if self._a is not None: self._inhead += 1
            else: self._h = []
        elif self.title_class and self._a is not None and self._tc is None and self.title_class in (dict(attrs).get("class") or "").split():
            self._tc = tag; self._inhead += 1
    def handle_endtag(self, tag):
        if self._tc == tag: self._tc = None; self._inhead -= 1
        if tag in self.HEADS and self._inhead: self._inhead -= 1
        elif tag in self.HEADS and self._h is not None:
            self.heads.append([len(self._recent), re.sub(r"\s+", " ", " ".join(self._h)).strip()]); self._h = None
        if tag == "a" and self._a is not None:
            norm = lambda b: re.sub(r"\s+", " ", " ".join(b)).strip()
            text, head = norm(self._buf), norm(self._head)
            # リンクの中に見出し要素（h1〜h5）があれば、それを見出しとする（抜粋文の混入を防ぐ）
            self.links.append([self._a, head or text, text, " ".join(self._recent[-6:]), len(self._recent)])
            self._a = None
    def handle_data(self, data):
        if self._a is not None:
            self._buf.append(data)
            if self._inhead: self._head.append(data)
        elif self._h is not None: self._h.append(data)
        d = data.strip()
        if d: self._recent.append(d)


def find_date(*texts):
    for t in texts:
        m = EN_DATE_DMY.search(t or "")
        if m:
            try:
                d = date(int(m.group(3)), next(v for k, v in MONTHS.items() if k.startswith(m.group(2).lower()[:3])), int(m.group(1)))
                if d <= date.today(): return d.isoformat()
            except ValueError: pass
        m = EN_DATE.search(t or "")
        if m:
            mo = MONTHS.get(m.group(1).lower()) or next(v for k, v in MONTHS.items() if k.startswith(m.group(1).lower()[:3]))
            try:
                d = date(int(m.group(3)), mo, int(m.group(2)))
                if d <= date.today(): return d.isoformat()  # 未来の日付（「12月17日に発表予定」など）は記事の日付ではない
            except ValueError: pass
        for r in DATE_RES:
            m = r.search(t or "")
            if m:
                y, mo, d = map(int, m.groups())
                try:
                    d = date(y, mo, d)
                    if d <= date.today(): return d.isoformat()
                except ValueError: pass
    return ""


def find_date_last(text):
    """直前のテキストからは、いちばん後ろ（＝リンクに最も近い）日付を取る。前の記事の日付を拾わないため。"""
    best = None
    for r in [EN_DATE, EN_DATE_DMY] + DATE_RES:
        for m in r.finditer(text or ""):
            if best is None or m.start() > best.start(): best = m
    return find_date(best.group(0)) if best else ""


def fetch(url, render=None, more=None, wait_for=None):
    """一覧ページの HTML を返す。render="js" はブラウザ描画。
    wait_for: 通信が止まらないページ用。この CSS セレクタの要素が出るまで待つ（Qualcomm）。
    more: JavaScript の「もっとみる」ボタン用。more(html) が True を返す間、最大 max_clicks 回押す。"""
    if render == "js":
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print(f"  [skip] {url}: Playwright が無いため JavaScript 描画のページを取れません", file=sys.stderr); return ""
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(user_agent=UA)
            if wait_for:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000); pg.wait_for_selector(wait_for, state="attached", timeout=60000)
            else: pg.goto(url, wait_until="networkidle")
            if more:
                more["capped"] = True; size = -1
                for _ in range(more["max_clicks"]):
                    html = pg.content(); btn = pg.get_by_text(more["label"], exact=True).locator("visible=true")  # 隠れた同名ボタン（トヨタ）を避ける
                    # ボタンが無い／floor に届いた／押しても増えない（＝一覧の終わり）なら止める
                    n = more["count"](html)
                    if not btn.count() or not more["want"](html) or n == size: more["capped"] = False; break
                    size = n
                    try: btn.first.click(timeout=10000)
                    except Exception: btn.first.evaluate("e => e.click()")  # クッキー同意の帯などに隠れて押せないとき（imec）
                    pg.wait_for_timeout(2000)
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


def parse_page(org, lu, html, seen):
    pat = re.compile(org["link_pattern"]); skips = [re.compile(s) for s in org.get("skip_url", [])]
    strips = [re.compile(s) for s in org.get("strip_title", [])]; minlen = org.get("min_title_len", 8)
    rows = []
    p = LinkParser(org.get("title_class")); p.feed(html)
    for href, text, full, before, pos in p.links:
        if org.get("date_after"): before = " ".join(p._recent[pos:pos + 3])  # 日付がリンクの後ろに書かれる一覧（住友電工）
        if org.get("title_after") and not text:  # 文字の無いリンクの後ろに、見出しと「13 Oct , 2026」の形の日付が続く一覧（ASE）
            head = next((h for h in p.heads if h[0] > pos), None)
            if not href or not head: continue
            text = head[1]; before = full = " ".join(p._recent[head[0]:head[0] + 3])
        if not href or not text: continue
        url = urljoin(lu, href)
        if not pat.search(url) or any(s.search(url) for s in skips) or url in seen: continue
        title = clean_title(text, strips)
        if len(title) < minlen: continue
        if org.get("title_class"): full = full.replace(text, " ", 1) if full.startswith(text) else full.split(text)[0]  # 見出しの後ろの抜粋文にある別の日付を拾わない
        seen.add(url)
        rows.append({"org": org["id"], "date": find_date(full, url) or (find_date(before) if org.get("date_after") else find_date_last(before)), "title": title[:300], "url": url})
    return rows


def page_urls(org, floor):
    """続きのページの URL を順に出す。
    page_url = "…/p{n}"   … 2ページ目から max_pages まで（0始まりのサイトは {m}）
    year_url = "…/{year}/" … 今年の前の年から、floor の年まで
    month_url = "…/{ym}…" … 今月から、floor の月まで"""
    if org.get("page_url"):
        for n in range(2, org.get("max_pages", 30) + 1): yield org["page_url"].format(n=n, m=n - 1)  # {m} は0始まりのページ番号用
    if org.get("year_url"):
        for y in range(date.today().year - 1, int(floor[:4]) - 1, -1): yield org["year_url"].format(year=y)
    if org.get("month_url"):  # month_url = "…/archive.{ym}.html" … 今月から floor の月まで（{ym} は 202612 の形）
        y, m = date.today().year, date.today().month
        while (y, m) >= (int(floor[:4]), int(floor[5:7])):
            yield org["month_url"].format(ym=f"{y}{m:02d}")
            y, m = (y, m - 1) if m > 1 else (y - 1, 12)


def json_items(node, kt, ku):
    """JSON の入れ子のどこにあっても、見出しと URL のキーを持つ項目を拾う（Broadcom は年ごとの入れ子）。"""
    if isinstance(node, list):
        for x in node: yield from json_items(x, kt, ku)
    elif isinstance(node, dict):
        if kt.split(".")[0] in node and ku in node: yield node
        else:
            for x in node.values(): yield from json_items(x, kt, ku)


def feed_items(text):
    """RSS の <item> を {title, link, pubDate} にする。"""
    import xml.etree.ElementTree as ET
    for it in ET.fromstring(text).iter("item"):
        d = {k: (it.findtext(k) or "").strip() for k in ("title", "link", "pubDate")}
        yield d


def collect_json(org):
    """一覧が JSON で返る機関（Infineon・Broadcom・Arm・Microsoft）と RSS の機関（feed = true、Google）。
    json_fields = [見出し, URL, 日付] のキー名（WordPress の title.rendered のように . で入れ子を書ける）。
    全件が1回で返る前提（RSS は直近分だけ）。"""
    import requests
    kt, ku, kd = org.get("json_fields") or ["title", "link", "pubDate"]; pat = re.compile(org["link_pattern"]); rows, seen = [], set()
    strips = [re.compile(s) for s in org.get("strip_title", [])]; skips = [re.compile(s) for s in org.get("skip_url", [])]
    for lu in org["list_urls"]:
        print(f"  {org['id']}: {lu}")
        for wait in (10, 30, 0):  # 一時的な 5xx・時間切れ（Azure ブログで時々起きる）は、間を空けて2回まで読み直す
            try:
                r = requests.get(lu, headers={"User-Agent": UA}, timeout=60)
                if r.status_code < 500 or not wait: break
            except requests.exceptions.Timeout:
                if not wait: raise
            time.sleep(wait)
        r.raise_for_status()
        items = feed_items(r.content) if org.get("feed") else json_items(r.json(), kt, ku)
        for it in items:
            t = it
            for k in kt.split("."): t = (t or {}).get(k)
            url = urljoin(lu, it.get(ku) or ""); title = clean_title(re.sub(r"\s+", " ", htmllib.unescape(t or "")).strip(), strips)
            if not pat.search(url) or any(s.search(url) for s in skips) or url in seen or len(title) < org.get("min_title_len", 8): continue
            seen.add(url); rows.append({"org": org["id"], "date": find_date(it.get(kd) or "", url), "title": title[:300], "url": url})
        time.sleep(1.5)
    return [r for r in rows if not r["date"] or r["date"] >= BACKFILL_SINCE], True


def collect_org(org, floor):
    """一覧の先頭ページ → 続きのページ の順に読み、floor（この日付より古い記事）に届いたら打ち切る。"""
    if org.get("json_fields") or org.get("feed"): return collect_json(org)
    seen, rows = set(), []
    more = None
    if org.get("more_button"):
        pat = re.compile(org["link_pattern"])
        def want(html):  # まだ floor まで届いていなければ、もっと押す
            ds = [find_date(u) for u in re.findall(r'href="([^"]+)"', html) if pat.search(u)]
            ds = [d for d in ds if d]
            return not ds or min(ds) >= floor
        count = lambda html: len({u for u in re.findall(r'href="([^"]+)"', html) if pat.search(u)})  # 記事リンクの数
        more = {"label": org["more_button"], "max_clicks": org.get("max_clicks", 30), "want": want, "count": count}
    for lu in org["list_urls"]:
        lu = lu.format(year=date.today().year) if "{year}" in lu else lu  # 年ごとの一覧は今年のページから
        print(f"  {org['id']}: {lu}")
        rows += parse_page(org, lu, fetch(lu, org.get("render"), more, org.get("wait_for")), seen)
        time.sleep(1.5)  # 相手サイトへの負荷を抑える
    oldest = lambda: min((r["date"] for r in rows if r["date"]), default="9999")
    # reached：floor まで届いた／最後のページまで読んだ（＝遡りは済み）。上限回数で止まったときは False で、次回また遡る
    reached = not (org.get("page_url") or org.get("year_url") or org.get("month_url") or more) or oldest() < floor
    if more and not reached:
        reached = not more.get("capped")
    for lu in page_urls(org, floor):
        if oldest() < floor: reached = True; break  # 前回の続きまで届いた
        try:
            got = parse_page(org, lu, fetch(lu, org.get("render"), wait_for=org.get("wait_for")), seen)
        except Exception as e:
            print(f"  {org['id']}: {lu} … 読めないため打ち切り（{e}）"); break
        time.sleep(1.5)
        print(f"  {org['id']}: {lu} … {len(got)} 件")
        if not got and not org.get("month_url"): reached = True; break  # 新しいリンクが無い＝最後のページ
        rows += got
    else:
        if org.get("year_url") or org.get("month_url"): reached = True  # 年・月を floor まで読み切った
    # backfill_since より古い記事は入れない（年ごとの一覧に過去分がまとめて載っている機関があるため）
    return [r for r in rows if not r["date"] or r["date"] >= BACKFILL_SINCE], reached




def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--org"); ap.add_argument("--out", default=os.path.join(ROOT, "data", "signals", "raw.csv"))
    a = ap.parse_args()
    cfg = tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "orgs.toml"), "rb"))
    global BACKFILL_SINCE
    BACKFILL_SINCE = cfg.get("backfill_since", "2024-01-01")
    orgs = cfg["org"]
    if a.org: orgs = [o for o in orgs if o["id"] == a.org]
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    old = {}
    if os.path.exists(a.out):
        for r in csv.DictReader(open(a.out, encoding="utf-8-sig")): old[r["url"]] = r
    STATE = os.path.join(os.path.dirname(os.path.abspath(a.out)), "collect_state.json")  # 出力先と同じフォルダ
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    added = 0
    for o in orgs:
        st = state.get(o["id"], {})
        # 初回（遡りが済んでいない機関）は backfill_since まで、2回目以降は前回取れた最新の日付まで読む
        floor = st["latest"] if st.get("backfilled_to", "9999") <= BACKFILL_SINCE and st.get("latest") else BACKFILL_SINCE
        try:
            rows, reached = collect_org(o, floor)
            for r in rows:
                if r["url"] not in old:
                    r["collected"] = date.today().isoformat(); old[r["url"]] = r; added += 1
            ds = [r["date"] for r in old.values() if r["org"] == o["id"] and r["date"]]
            state[o["id"]] = {"latest": max(ds, default=st.get("latest", "")),
                              "backfilled_to": min(st.get("backfilled_to", "9999"), BACKFILL_SINCE if floor == BACKFILL_SINCE and reached else "9999"),
                              "last_run": date.today().isoformat()}
            print(f"  {o['id']}: 打ち切り日 {floor}、今回 {len(rows)} 件読んだ" + ("" if reached else "（上限で停止。次回も続きを遡る）"))
        except Exception as e:
            print(f"  [error] {o['id']}: {e}", file=sys.stderr)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["org", "date", "title", "url", "collected"]); w.writeheader()
        for r in sorted(old.values(), key=lambda r: (r["date"], r["org"]), reverse=True): w.writerow(r)
    json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"追加 {added} 件 / 合計 {len(old)} 件 → {a.out}")


if __name__ == "__main__":
    main()
