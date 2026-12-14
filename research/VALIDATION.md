# 現行検証範囲

2026-12-14 / v0.1。現行ソースに対する検証であり、作業履歴ではない。

## 実行・確認済み

- `make check`：7個のunittestが成功。次数差1の全12型、整数小行列式によるSmith因子、別実装の有理数によるSL群元数、E12と四次、h>1例、非双曲入力の排除、Hessianの行列式、有限範囲での恒等式を検査した。全般の証明を有限テストで置き換えてはいない。
- `scripts/check_sources.py`：ローカルMarkdownリンク、BibTeX引用キー、TeXのlabel/ref、主原稿の存在とLuaLaTeX形式を確認。
- 主稿の初等的命題には完全な証明を記載し、同一実行内で論理を点検。新規性は主張しない。
- LuaLaTeX・latexmk・BibTeXによる組版成功。引用・相互参照が解決し、最終logに警告、欠字、Overfull/Underfull boxなし。PDFを描画して全頁の配置を確認。SyncTeXを生成し、主原稿からPDFへの一箇所の順検索を確認。VS Code UI操作・全座標の同期は未検証。

## 環境上の制約

今回のコンテナでは標準`bibtex`のalternativesリンクが切れていたため、既設`bibtex.original`を外部PATHのshimから呼んだ。repoの設定は通常の`bibtex`のままとし、このコンテナ固有のパスやshimは追跡しない。通常のTeX環境では`bibtex`を実行可能にする。Python計算は外部依存なし。

## 未実施／未証明

独立した別worker・人間の監査、Lean等の形式検証、G0以降の圏的主定理、全stack chartと全A∞演算の検証、Cloud環境の作成・publish・Cloudタスク起動は未実施。リポジトリ保存の成功をCloud実行と呼ばない。GitHub mainの反映とhubの反映は、それぞれ実際のcommit/refを読んで別に確認する。
