"""月次更新を一括で回す：収集 → ふるい分け・振り分け → 画面用の記事表 → 段5の入力 → 段5の要約（Claude）→ 画面の作り直し。

使い方: python pipeline/run_all.py [--skip-collect] [--no-ai] [--no-pull]
- 最初に GitHub の main を git pull で取り込む（未コミットの変更があるときは取り込まない）。
- 段5（今月の動き byAI）は PC の Claude Code を claude -p で呼んで書き直す（指示は pipeline/config/summary_prompt.md）。--no-ai で飛ばす。
最後に機関ごとの累計と今回の追加件数を出し、0件・追加なしの機関に印を付ける。
"""
import argparse, csv, collections, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
SIG = os.path.join(ROOT, "data", "signals")


def run(*args, cwd=ROOT):
    print("▶", " ".join(os.path.basename(a) if a.endswith(".py") else a for a in args), flush=True)
    subprocess.run([PY, *args], cwd=cwd, check=True)


def org_counts(path):
    if not os.path.exists(path): return collections.Counter()
    return collections.Counter(r["org"] for r in csv.DictReader(open(path, encoding="utf-8-sig")))


def git_sync():
    """最初に GitHub の main を取り込む（Claude が GitHub 側で直した分を手元に揃える）。
    手元に未コミットの変更があるとき・main 以外のときは何もしない（変更を消さないため）。"""
    git = shutil.which("git")
    if not git or not os.path.isdir(os.path.join(ROOT, ".git")): return
    q = lambda *a: subprocess.run([git, *a], cwd=ROOT, capture_output=True, text=True)
    branch = q("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    dirty = [l for l in q("status", "--porcelain").stdout.splitlines() if l.strip()]
    if branch != "main" or dirty:
        print(f"  [skip] git pull：{'main 以外のブランチ（' + branch + '）' if branch != 'main' else '未コミットの変更あり'}のため取り込みません", file=sys.stderr); return
    r = q("pull", "--ff-only", "origin", "main")
    print("▶ git pull：" + ((r.stdout.strip().splitlines() or ["最新"])[-1] if r.returncode == 0 else "失敗（" + r.stderr.strip()[:200] + "）"), flush=True)


def find_claude():
    """claude コマンドを探す。環境変数 CLAUDE_CMD → PATH → Windows でよく入る場所 → デスクトップアプリ同梱（最新版）の順。"""
    if os.environ.get("CLAUDE_CMD") and os.path.exists(os.environ["CLAUDE_CMD"]): return os.environ["CLAUDE_CMD"]
    exe = shutil.which("claude")
    if exe: return exe
    home = os.path.expanduser("~"); appdata = os.environ.get("APPDATA", os.path.join(home, "AppData", "Roaming"))
    for c in [os.path.join(home, ".local", "bin", "claude.exe"), os.path.join(home, ".local", "bin", "claude"),
              os.path.join(appdata, "npm", "claude.cmd"), os.path.join(home, ".claude", "local", "claude.exe"),
              os.path.join(home, ".claude", "local", "claude")]:
        if os.path.exists(c): return c
    # デスクトップアプリ同梱の claude.exe（版ごとにフォルダが変わるので、いちばん新しい版を選ぶ）
    import glob, re as _re
    local = os.environ.get("LOCALAPPDATA", os.path.join(home, "AppData", "Local"))
    found = glob.glob(os.path.join(local, "Claude-Data", "*", "claude-code", "*", "*", "claude.exe"))
    ver = lambda p: [int(x) for x in _re.findall(r"\d+", os.path.basename(os.path.dirname(os.path.dirname(p))))]
    return max(found, key=ver) if found else None


def summarize():
    """段5：PC の Claude Code を非対話（claude -p）で呼び、summary_input.md から summaries.json を書かせる。
    claude が無い・失敗した・JSON が壊れた場合は前回の summaries.json に戻して先へ進む（画面は前回の要約のまま）。"""
    exe = find_claude()
    if not exe:
        print("  [skip] claude コマンドが見つからないため、今月の動き（byAI）は前回のまま", file=sys.stderr); return
    path = os.path.join(SIG, "summaries.json"); backup = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    prompt = open(os.path.join(ROOT, "pipeline", "config", "summary_prompt.md"), encoding="utf-8").read()
    print("▶ claude -p（今月の動き byAI）", flush=True)
    try:
        r = subprocess.run([exe, "-p", "--allowedTools", "Read", "Write", "Edit", "--permission-mode", "acceptEdits"],
                           input=prompt, text=True, encoding="utf-8", capture_output=True, cwd=ROOT, timeout=1800)
        print("  " + (r.stdout.strip().splitlines() or [""])[-1])
        d = json.load(open(path, encoding="utf-8"))
        assert r.returncode == 0 and d.get("themes") and d.get("period"), "出力が不完全"
    except Exception as e:
        print(f"  [warn] 要約に失敗したため前回の summaries.json に戻しました：{e}", file=sys.stderr)
        if backup is not None: open(path, "w", encoding="utf-8").write(backup)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--skip-collect", action="store_true")
    ap.add_argument("--no-ai", action="store_true", help="今月の動き（byAI）を書き直さない")
    ap.add_argument("--no-pull", action="store_true", help="最初の git pull をしない")
    a = ap.parse_args()
    if not a.no_pull: git_sync()
    before = org_counts(os.path.join(SIG, "raw.csv")) + org_counts(os.path.join(SIG, "conf_raw.csv"))
    if not a.skip_collect:
        run(os.path.join(ROOT, "pipeline", "collect.py"))
        if os.path.exists(os.path.join(ROOT, "pipeline", "collect_conf.py")):
            run(os.path.join(ROOT, "pipeline", "collect_conf.py"))  # 学会の招待講演・Best Paper
    run(os.path.join(ROOT, "pipeline", "sift_and_tag.py"))
    run(os.path.join(ROOT, "pipeline", "build_signals.py"))
    if not a.skip_collect: run(os.path.join(ROOT, "pipeline", "extract_targets.py"))  # 新しい採用記事の本文から目標年（1件1.5秒）
    run(os.path.join(ROOT, "pipeline", "prep_summary.py"))  # 段5の入力。Claude が読んで data/signals/summaries.json を書く
    if not a.no_ai: summarize()  # 段5：今月の動き（byAI）を Claude Code で書き直す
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
    if a.no_ai: print("\n今月の動き（byAI）は書き直していません。書き直すときは --skip-collect だけを付けてもう一度実行する。")


if __name__ == "__main__":
    main()
