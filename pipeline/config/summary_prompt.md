data/signals/summary_input.md を読み、そこに書かれた形と決まりに従って data/signals/summaries.json を書き直してください。

- 前回の data/signals/summaries.json を読み、"by"・"quiet_note"・"hypotheses_note" の値と、まだ当てはまる hypotheses は引き継ぐ。
- period は summary_input.md の見出しの期間、generated は今日の日付。
- 見出しから読み取れる範囲だけを書き、推測は「〜の可能性」と書く。記事の内容だけを書き、収集・辞書・件数の増減など制作作業のことは書かない。
- points と evidence の url は summary_input.md にある元記事のURLだけを使う。
- 辞書に足す語の候補があれば data/signals/new_tags.csv の末尾に status「候補（日付）」で追記する（既にある語は足さない）。
- ほかのファイルは変えない。書き終えたら、書いた大テーマの数と new_tags の追加数だけを1行で答える。
