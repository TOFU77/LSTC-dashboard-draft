# LSTC-dashboard-draft

半導体を中心に、シーズ（研究・要素技術）とアプリケーション（産業・領域）の動向を集め、接続済みと未接続を並べて見る俯瞰ダッシュボードの試作です。見る人は産官学を結ぶコーディネーターで、最初の萌芽と方向を見出すことが目的です。

## 中身

- `plan/構想.md` … 検討メモ（決定事項・未決事項・決定ログ）
- `data/master/` … 大テーマ（29）、テーマのグループ（10）、小テーマ→大テーマの同義語辞書、プレイヤー一覧
- `data/initial/` … 資料から起こした事例・学統単元、実記事サンプル（見出し要約・URLのみ。本文は保持しない）
- `mock/` … 第1階層の画面モック
  - `dashboard_mock.html` … 1ファイルで完結。ブラウザで開くだけで動く
  - 作り直し：`python build_data.py ../data data.json` → `python assemble.py template.html data.json dashboard_mock.html`

## 方針（抜粋）

- 収集・ふるい落とし・振り分け・集計・描画は Python で機械化。Claude は要約と未接続の推測だけに使う。
- 月次実行は手元PCで行い、表示は GitHub Pages を想定（Pagesに載せるのは公開情報のみ。閲覧者の選択やメモはブラウザ内に保存）。
