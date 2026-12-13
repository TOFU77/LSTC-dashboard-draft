"""学会の招待講演（プレナリー・基調を含む）と Best Paper だけを集める（段1の学会版）。

使い方: python pipeline/collect_conf.py [--conf ISSCC] [--out data/signals/conf_raw.csv]
- 学会ごと・年ごとの設定は pipeline/config/conferences.toml。プログラム（PDF / HTML）と受賞ページの URL を書く。
- 書き出し：data/signals/conf_raw.csv（org,date,title,url,collected,kind）。kind は「招待講演」か「Best Paper」。
- date は学会の初日（受賞は、その論文が発表された回の初日）。
- 一般の発表は入れない。既に入っている（url・見出しが同じ）行は追記しない（差分のみ）。
- PDF は pypdf で文字を取り出す（pip install pypdf）。

取り出し方（[[conf.source]] の mode）
  marker … プログラムの文字から「(Invited)」「(Plenary)」などの印が付いた講演の題を拾う（印は marker で変えられる）
  class  … HTML の class 名の要素（例：SSDM の isTitle / plenaryTitle）の文字を題とする
  regex  … 正規表現 pattern の title（と year：発表年）で拾う。受賞ページ向け
"""
import argparse, csv, hashlib, html as htmlmod, io, logging, os, re, sys, time, tomllib, unicodedata
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (research dashboard collector; monthly)"
FIELDS = ["org", "date", "title", "url", "collected", "kind"]
BLOCK_END = re.compile(r"<(/p|br\s*/?|/li|/h\d|/tr|/td|/th|/div|/dt|/dd|/section|/article)\b[^>]*>", re.I)


def fetch(url):
    import requests
    r = requests.get(url, headers={"User-Agent": UA}, timeout=60); r.raise_for_status()
    if url.lower().split("#")[0].endswith(".pdf") or r.headers.get("content-type", "").startswith("application/pdf"):
        return "pdf", r.content
    r.encoding = r.apparent_encoding or r.encoding
    return "html", r.text


def pdf_text(data):
    from pypdf import PdfReader
    logging.getLogger("pypdf").setLevel(logging.ERROR)  # 字体の警告は出さない
    return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages)


def html_clean(h):
    """HTML のコメント・script・style を除く（コメントアウトされた前年の講演を拾わないため）。"""
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
    return re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", h, flags=re.S | re.I)


def html_text(h):
    """行の区切りはブロック要素の終わりだけ。上付き（cm<sup>2</sup>）などは同じ行につなぐ。"""
    t = BLOCK_END.sub("\n", html_clean(h))
    t = htmlmod.unescape(re.sub(r"<[^>]+>", "", t))
    return norm_lines(t)


def norm_lines(t):
    lines = [re.sub(r"[ \t 　]+", " ", l).strip() for l in t.replace("\r", "").split("\n")]
    return "\n".join(l for l in lines if l)


def tidy(title):
    t = unicodedata.normalize("NFKC", title)              # ﬁ などの合字・全角を直す
    t = re.sub(r"(?<=[a-z])M(?=c[a-z])", "fi", t)          # PDF の合字が M に化けたもの（ArtiMcial → Artificial）
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"\s*\.{3,}\s*\d*\s*$", "", t)          # 目次の「……17」
    t = re.sub(r"\s*\((?:Invited|Plenary|Keynote)\)\s*", " ", t, flags=re.I).strip()
    t = t.strip(" ,;:.\"“”'")
    return t


# 講演番号・時刻（1-2 / 24-2 / 15-2 | / PL1-1 - 8:40 / JFS2.3 / P1.1 – 8:35 AM / 8:00 – 8:35 AM など）
TIME = r"\d{1,2}:\d{2}\s*(?:AM|PM)?(?:\s*[–-]\s*\d{1,2}:\d{2}\s*(?:AM|PM)?)?"
ENTRY = re.compile(r"^\s*(?:[–-]\s*)?(?:[A-Z]{0,4}\d{1,2}[-.]\d{1,2}(?:\s*[–-]\s*" + TIME + r")?|" + TIME + r")\s*[|:]?\s*")


def by_marker(text, marker):
    """印（(Invited) など）の付いた行から題を拾う。講演番号か時刻で始まる行（またはその次の行）だけを見る（会場説明の文は拾わない）。
    - 題が印の前にあればそれ。前の行が講演番号で始まり、この行が番号無しなら、前の行からの続きとしてつなぐ
    - 印の前に題が無ければ（「PL1-1 - 8:40 (Plenary)」「P2.1 – 8:35 AM」）、次の行の「, 発表者」より前を題とする"""
    lines = text.split("\n"); out = []
    mk = re.compile(marker)
    for i, l in enumerate(lines):
        m = mk.search(l)
        if not m: continue
        prev = lines[i - 1] if i > 0 else ""
        has_id, prev_id = bool(ENTRY.match(l)), bool(ENTRY.match(prev)) and not mk.search(prev)
        if not has_id and not prev_id: continue
        pre = ENTRY.sub("", l[:m.start()]).strip(" ,;")
        if not has_id and prev_id:
            pre = (ENTRY.sub("", prev).strip() + " " + pre).strip()
        if len(pre) >= 8:
            out.append(tidy(pre)); continue
        if i + 1 < len(lines):
            nxt = lines[i + 1]
            cut = re.search(r",\s+(?:Dr\.\s*)?(?:[A-Z]\.|[A-Z][a-z]+ [A-Z])|;", nxt)
            out.append(tidy(nxt[:cut.start()] if cut else nxt))
    return [(None, t) for t in out]


def by_class(h, names):
    out = []
    for n in names:
        for m in re.finditer(r'<(\w+)[^>]*class="[^"]*\b' + re.escape(n) + r'\b[^"]*"[^>]*>(.*?)</\1>', html_clean(h), re.S):
            out.append((None, tidy(htmlmod.unescape(re.sub(r"<[^>]+>", "", m.group(2))))))
    return out


def by_regex(text, pattern):
    out = []
    for m in re.finditer(pattern, text, re.M | re.S):
        g = m.groupdict()
        out.append((int(g["year"]) if g.get("year") else None, tidy(g["title"])))
    return out


def collect_source(conf, src, since):
    kind, mode = src["kind"], src.get("mode", "marker")
    typ, body = fetch(src["url"])
    text = pdf_text(body) if typ == "pdf" else html_text(body)
    if mode == "marker":
        items = by_marker(text, src.get("marker", r"\((?:Invited|Plenary|Keynote)\)"))
    elif mode == "class":
        if typ != "html": raise ValueError("mode=class は HTML のみ")
        items = by_class(body, src["class"] if isinstance(src["class"], list) else [src["class"]])
    elif mode == "regex" and src.get("section"):  # 年の見出しで区切り、各区切りの項目をその年とする
        items, parts = [], re.split("(?m)" + src["section"], text)
        for y, part in zip(parts[1::2], parts[2::2]):
            items += [(int(y), t) for _, t in by_regex(part + "\n", src["pattern"])]
    elif mode == "regex":
        items = by_regex(text, src["pattern"])
    else:
        raise ValueError(f"mode が不明: {mode}")
    events = {int(k): v for k, v in conf["events"].items()}
    skip = [re.compile(s, re.I) for s in src.get("skip_title", [])]
    rows, seen = [], set()
    for year, title in items:
        year = year or src.get("year")
        d = events.get(year)
        if not d or d < since or len(title) < 10 or any(s.search(title) for s in skip): continue
        key = re.sub(r"\W+", "", title.lower())
        if key in seen: continue  # 目次と本文の二重
        seen.add(key)
        # 同じページから複数の行が出るので、見出しごとに URL を分ける（# 以降はページの表示に影響しない）
        url = src["url"] + "#" + hashlib.sha1(title.encode("utf-8")).hexdigest()[:10]
        rows.append({"org": conf["id"], "date": d, "title": title[:300], "url": url, "kind": kind})
    return rows


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--conf"); ap.add_argument("--dry", action="store_true", help="書き出さずに拾った題を表示")
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "signals", "conf_raw.csv")); a = ap.parse_args()
    cfg = tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "conferences.toml"), "rb"))
    since = cfg.get("since", "2024-01-01")
    confs = [c for c in cfg["conf"] if not a.conf or c["id"] == a.conf]
    old = {}
    if os.path.exists(a.out):
        for r in csv.DictReader(open(a.out, encoding="utf-8-sig")): old[(r["url"], r["title"])] = r
    added = 0
    for c in confs:
        for s in c.get("source", []):
            try:
                rows = collect_source(c, s, since)
            except Exception as e:
                print(f"  [error] {c['id']} {s.get('year', '')} {s['kind']}: {s['url']} … {e}", file=sys.stderr); continue
            new = [r for r in rows if (r["url"], r["title"]) not in old]
            print(f"  {c['id']} {s.get("year", "")} {s['kind']}: {len(rows)} 件（新規 {len(new)}）")
            if a.dry:
                for r in rows: print(f"     {r['date']} {r['title'][:100]}")
            for r in new:
                r["collected"] = date.today().isoformat(); old[(r["url"], r["title"])] = r; added += 1
            time.sleep(1.5)  # 相手サイトへの負荷を抑える
    if a.dry: return
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader()
        for r in sorted(old.values(), key=lambda r: (r["date"], r["org"], r["kind"], r["title"]), reverse=True): w.writerow(r)
    print(f"追加 {added} 件 / 合計 {len(old)} 件 → {a.out}")


if __name__ == "__main__":
    main()
