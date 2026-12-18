"""ふるい落とし（段2）と振り分け（段3）。AIは使わない。

使い方: python pipeline/sift_and_tag.py [--raw data/signals/raw.csv] [--out data/signals/tagged.csv]
- 機関別の除外語・採用語（orgs.toml の exclude_title・include_title）→ 共通の除外・採用語（sift.toml）の順に判定。
- 小テーマは同義語辞書（data/master/theme_synonyms.csv）の見出し語が見出しに含まれるかで付ける（複数可）。
- 当たらなかったものは status=未分類 で残す。辞書を育てれば自然に減る。
"""
import argparse, csv, os, re, tomllib, unicodedata


def hit(keyword, title):
    """英数字だけの語は単語境界で（"AI" が "maintain" に当たらないように）、日本語を含む語は部分一致で探す。"""
    k = keyword.strip()
    if re.fullmatch(r"[A-Za-z0-9 ./+-]+", k):
        # 前後が英字でなければ当たり（複数形の s/es と、ISPSD2023 のような数字の続きは許す）
        # 大文字を含む短い略語（IP, AI, SoC, GaN など）は大文字小文字を区別する（"iPS" が "IP" に、"AI SOC" が "SoC" に当たらないように）
        flags = 0 if re.fullmatch(r"[A-Za-z0-9]{2,5}", k) and re.search(r"[A-Z]", k) else re.I
        # 数字で始まる語（2nm など）は、前に数字が続くとき（22nm）も当てない
        before = r"(?<![A-Za-z0-9])" if k[0].isdigit() else r"(?<![A-Za-z])"
        return re.search(before + re.escape(k) + r"(?:s|es)?(?![A-Za-z])", title, flags) is not None
    return k.lower() in title.lower()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_synonyms():
    syn = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "data", "master", "theme_synonyms.csv"), encoding="utf-8-sig")):
        k = r["subtag_or_alias"].strip()
        if k: syn[k] = [t for t in r["big_theme_ids"].split("|") if t]
    # 長い語から当てる（「パワー半導体(SiC/GaN)」より先に「SiC」単体だけが当たるのを避ける）
    return dict(sorted(syn.items(), key=lambda kv: -len(kv[0])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(ROOT, "data", "signals", "raw.csv"))
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "signals", "tagged.csv"))
    a = ap.parse_args()
    orgs = {o["id"]: o for o in tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "orgs.toml"), "rb"))["org"]}
    sift = tomllib.load(open(os.path.join(ROOT, "pipeline", "config", "sift.toml"), "rb"))
    syn = load_synonyms()
    out, stat = [], {"除外": 0, "採用": 0, "未分類": 0}
    rows = list(csv.DictReader(open(a.raw, encoding="utf-8-sig")))
    conf = os.path.join(ROOT, "data", "signals", "conf_raw.csv")  # 学会の招待講演・受賞論文（collect_conf.py）。選び済みなので除外語は当てない
    if os.path.exists(conf) and os.path.abspath(a.raw) == os.path.join(ROOT, "data", "signals", "raw.csv"):
        rows += [dict(r, _conf=1) for r in csv.DictReader(open(conf, encoding="utf-8-sig"))]
    for r in rows:
        t = unicodedata.normalize("NFKC", r["title"])  # 全角英数（ＳｏＣ）を半角に
        t_nospace = re.sub(r"(?<=(?<![A-Za-z])[A-Za-z]) (?=[A-Za-z](?![A-Za-z]))", "", t) if re.search(r"[ぁ-んァ-ン一-龥]", t) else t  # 日本語見出し中の「Ｓ ｏ Ｃ」の字間空白
        t = t_nospace
        org_ex = orgs.get(r["org"], {}).get("exclude_title", [])
        org_in = orgs.get(r["org"], {}).get("include_title", [])  # 半導体以外の発表が大半の機関（Apple・IBM）：どれにも当たらなければ除外
        is_conf = r.pop("_conf", None)  # 学会の行は除外語を当てず、振り分けだけする
        if not is_conf and (any(hit(k, t) for k in org_ex) or (org_in and not any(hit(k, t) for k in org_in)) or (any(hit(k, t) for k in sift["exclude"]) and not any(hit(k, t) for k in sift["include"]))):
            r["status"] = "除外"; r["subtags"] = ""; r["themes"] = ""
        else:
            subs, themes = [], []
            for k, ids in syn.items():
                if hit(k, t) and not any(k.lower() in s.lower() for s in subs):
                    subs.append(k); themes += [i for i in ids if i not in themes]
            r["subtags"] = "|".join(subs); r["themes"] = "|".join(themes)
            r["status"] = "採用" if themes else "未分類"
        stat[r["status"]] += 1; out.append(r)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["org", "date", "title", "url", "collected", "status", "subtags", "themes"], extrasaction="ignore"); w.writeheader(); w.writerows(out)
    print(f"採用 {stat['採用']} / 未分類 {stat['未分類']} / 除外 {stat['除外']} → {a.out}")


if __name__ == "__main__":
    main()
