"""月次更新を一括で回す：収集 → ふるい分け・振り分け → 画面用の記事表 → 段5の入力 → 画面の作り直し。

使い方: python pipeline/run_all.py [--skip-collect]
最後に機関ごとの累計と今回の追加件数を出し、0件・追加なしの機関に印を付ける。
"""
import argparse, csv, collections, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
SIG = os.path.join(ROOT, "data", "signals")


def run(*args, cwd=ROOT):
    print("▶", " ".join(os.path.basename(a) if a.endswith(".py") else a for a in args), flush=True)
    subprocess.run([PY, *args], cwd=cwd, check=True)


def org_counts(path):
    if not os.path.exists(path): return collections.Counter()
    return collections.Counter(r["org"] for r in csv.DictReader(open(path, encoding="utf-8-sig")))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--skip-collect", action="store_true"); a = ap.parse_args()
    before = org_counts(os.path.join(SIG, "raw.csv")) + org_counts(os.path.join(SIG, "conf_raw.csv"))
    if not a.skip_collect:
        run(os.path.join(ROOT, "pipeline", "collect.py"))
        if os.path.exists(os.path.join(ROOT, "pipeline", "collect_conf.py")):
            run(os.path.join(ROOT, "pipeline", "collect_conf.py"))  # 学会の招待講演・Best Paper
    run(os.path.join(ROOT, "pipeline", "sift_and_tag.py"))
    run(os.path.join(ROOT, "pipeline", "build_signals.py"))
    if not a.skip_collect: run(os.path.join(ROOT, "pipeline", "extract_targets.py"))  # 新しい採用記事の本文から目標年（1件1.5秒）
    run(os.path.join(ROOT, "pipeline", "prep_summary.py"))  # 段5の入力。Claude が読んで data/signals/summaries.json を書く
    tmp = os.path.join(SIG, "_dashboard_data.json")
    run("build_data.py", os.path.join(ROOT, "data"), tmp, cwd=os.path.join(ROOT, "mock"))
    run("assemble.py", "template.html", tmp, "dashboard_mock.html", cwd=os.path.join(ROOT, "mock"))
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)  # GitHub Pages の公開用
    run("assemble.py", "template.html", tmp, os.path.join(ROOT, "docs", "index.html"), cwd=os.path.join(ROOT, "mock"))
    os.remove(tmp)

    after = org_counts(os.path.join(SIG, "raw.csv")) + org_counts(os.path.join(SIG, "conf_raw.csv"))
    orgs = [r["player"] for r in csv.DictReader(open(os.path.join(ROOT, "data", "master", "players.csv"), encoding="utf-8-sig"))]
    print("\n機関ごとの件数（収集の累計）")
    for o in orgs:
        new = after[o] - before[o]
        mark = "  ← 0件：未収集か、一覧ページの形が変わった可能性" if after[o] == 0 else ("  ← 今回の追加なし（1か月以上なら確認）" if new == 0 else "")
        print(f"  {o}: 累計 {after[o]}（今回追加 {new}）{mark}")
    print("\n次に：data/signals/summary_input.md を Claude に読ませ、data/signals/summaries.json（今月の動き）を書き直してから、もう一度 --skip-collect で画面を作り直す。")


if __name__ == "__main__":
    main()
