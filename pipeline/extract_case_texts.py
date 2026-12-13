# 資料（PDF）の事例ごとに、根拠となる段落を抜き出して data/initial/case_texts.json に保存する。
# 月次の流れには入らない。資料や事例（cases.csv）を直したときだけ手で回す。
#
#   pip install pymupdf
#   python pipeline/extract_case_texts.py <資料フォルダ>
#
# 資料フォルダには次の3つを置く（ファイル名の一部で探す）：
#   牽引の系譜 … 「半導体産業牽引の系譜」を含む PDF
#   学統の地図 … 「学統の地図」を含む PDF
#   AI21     … 「AI_21players」を含む .md
# どの段落を使うかは data/initial/case_excerpt_keys.csv（事例ID・資料・段落の書き出し数文字を | 区切り）で決める。
# 記事の本文は持たない方針の例外：URL の無い資料由来の事例だけ、根拠の段落を文字で持つ。
import csv, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = {"系譜": ("*半導体産業牽引の系譜*.pdf", "牽引の系譜"), "学統": ("*学統の地図*.pdf", "学統の地図"), "AI21": ("*AI_21players*.md", "AI21社の検証レポート")}
SEC_RE = re.compile(r"^(序章|第.章|補章|終章|付[一二三四五六]|付録編 序)(\s|$)")
END = "。」）!?！？…"


def pdf_paragraphs(path):
    """PDF を段落に分ける。字下げ・行末の短さ・文字の大きさで段落の切れ目を見る。"""
    import pymupdf
    doc = pymupdf.open(path); out = []; cur = None; sec = ""
    for pno, page in enumerate(doc):
        W, H = page.rect.width, page.rect.height
        lines = []; folio = str(pno + 1)
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                t = "".join(s["text"] for s in l["spans"]).strip()
                if not t: continue
                x0, y0, x1, y1 = l["bbox"]
                m = re.fullmatch(r"-\s*(\d+)\s*-", t)
                if m and y0 > H - 60: folio = m.group(1)
                if y0 < 60 or y1 > H - 45: continue  # 柱と頁番号
                lines.append((round(y0), x0, x1, t, max(s["size"] for s in l["spans"])))
        lines.sort()
        merged = []  # 同じ高さに分かれて並ぶ断片を1行にまとめる
        for L in lines:
            if merged and abs(L[0] - merged[-1][0]) <= 3 and L[1] > merged[-1][2] - 2 and abs(L[4] - merged[-1][4]) < 0.5:
                p = merged[-1]; sep = " " if re.search(r"[A-Za-z0-9]$", p[3]) and re.match(r"[A-Za-z0-9]", L[3]) else ""
                merged[-1] = (p[0], p[1], L[2], p[3] + sep + L[3], p[4])
            else:
                merged.append(L)
        for y, x0, x1, t, sz in merged:
            m = SEC_RE.match(t)
            if m and (sz > 11 or t == m.group(1)): sec = m.group(1)
            if re.fullmatch(r"[一二三四五六七八九]・\d+", t): sec = t  # 学統の地図の単元番号（例 一・1）
            ends = x1 < W - 90 and t[-1] in END
            if cur and not cur["end"] and x0 < cur["x0"] + 4 and abs(sz - cur["sz"]) < 0.5 and (y - cur["y"] < 30 or cur["pno"] != pno):
                cur["text"] += t; cur["y"] = y; cur["pno"] = pno; cur["x0"] = min(cur["x0"], x0); cur["end"] = ends
            else:
                cur = {"sec": sec, "page": folio, "pno": pno, "x0": x0, "y": y, "sz": sz, "text": t, "end": ends}
                out.append(cur)
    clean = lambda s: s.replace("&;", "&").replace("&amp;", "&")
    return [{"sec": p["sec"], "page": p["page"], "text": clean(p["text"])} for p in out if p["sz"] >= 9.2 and len(p["text"]) >= 40]


def md_paragraphs(path):
    out = []; sec = ""
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read()):
        b = block.strip()
        if b.startswith("#"): sec = b.lstrip("# ").strip(); continue
        if b and not b.startswith("|"): out.append({"sec": sec, "page": "", "text": b})
    return out


def main(src):
    paras = {}
    for key, (pat, _) in DOCS.items():
        hit = sorted(glob.glob(os.path.join(src, pat)))
        if not hit: sys.exit(f"資料が見つかりません: {pat}")
        paras[key] = md_paragraphs(hit[0]) if hit[0].endswith(".md") else pdf_paragraphs(hit[0])
    cases = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "initial", "cases.csv"), encoding="utf-8-sig"))}
    out = {}; miss = []
    for r in csv.DictReader(open(os.path.join(ROOT, "data", "initial", "case_excerpt_keys.csv"), encoding="utf-8-sig")):
        cid, key = r["case_id"], r["doc"]
        got = []
        for a in [a for a in r["anchors"].split("|") if a]:
            if key == "AI21":  # 見出しの直後の段落
                p = next((p for p in paras[key] if a in p["sec"]), None)
            else:
                p = next((p for p in paras[key] if p["text"].startswith(a)), None)
            if p: got.append({"sec": p["sec"], "page": p["page"], "text": p["text"]})
            else: miss.append(f"{cid}: {a}")
        if cid in cases and got:
            out[cid] = {"doc": DOCS[key][1], "source": cases[cid]["source"], "paras": got}
    dst = os.path.join(ROOT, "data", "initial", "case_texts.json")
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)}/{len(cases)} 件の事例に段落を付けました → {os.path.relpath(dst, ROOT)}")
    for m in miss: print("  見つからない段落:", m)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
