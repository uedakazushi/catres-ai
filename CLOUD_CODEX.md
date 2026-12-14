# Cloud Codexで研究を開始する

2026-12-14 / v0.1。リポジトリを整えることとCloudタスクを実際に起動することは別である。

## 環境

Codex Cloudの環境に`uedakazushi/catres-ai`を追加し、mainから開始する。hub更新も行う環境では`uedakazushi/research-hub`への必要な権限を別に設定する。privateの`catres`はこの環境の研究入力に追加しない。公開範囲を変えない。

必須はGit、Python 3.10以上、make。検算にpip依存はない。セットアップの検査コマンドは `python3 --version && make check`。論文組版にはlatexmk、BibTeX、LuaLaTeX、LuaTeX-ja、日本語フォントが必要。Debian/Ubuntu系でパッケージ管理を使える環境なら`latexmk texlive-luatex texlive-lang-japanese texlive-latex-extra`を導入する。巨大なCAS・Leanを最初から導入しない。必要性のある具体的証明が生じたときに依存を追加する。

セットアップ後に`make check`と`make paper`をテストし、環境をpublishする。ネットワークは一次文献とGitHub保存に必要な範囲で許可し、秘密情報をrepoやログへ保存しない。作成権限・publish・ネットワーク・GitHub接続はアカウント設定による。権限不足を数学の失敗と報告しない。

## 最初のタスクに渡す指示

> mainの00_research_plan.md、AGENTS.md、research/NOTES.md、research/TASKS.mdと主稿を読んで、T1のためのG0を研究してください。E12のweighted blow-upを明示的chartで定義し、元の極大idealの引戻し、scheme-theoretic exceptional fibre Tとreduced D、KLの写像 I_p→Rf_*I_T を計算してください。一頂点接着による圏的解消を証明するか、具体的な障害と必要な修正centreを証明してください。関手の向き・shift・compact/Indの違いを固定してください。計画や数値表を増やすだけで終えず、証明可能な新しい数学的判断を出してください。既知結果との違いを一次資料で確認し、未解決箇所を正確に限定してください。可能なら別workerに反証と符号の監査を依頼してください。成果は主稿・ノート・方針へ統合しmake checkと必要な組版を行い、通常コミットでmainへ保存してください。他の変更を保持し、force pushとActionsは禁止です。その後、最新のresearch-hubのcatres-ai項目を更新し、研究保存とhub更新の成否を別々に報告してください。

## 継続の運転規則

統合担当は常に一人。独立workerが使えるならG0/A0/R1を分担し、重複ファイルを同時に編集しない。別workerがなければ独立監査済みと装わない。各taskは一つの明確な数学的ゲートを進めるが、解決に必要な隣接課題へ自律的に移ってよい。研究ノートを作業日誌にしない。

各節目に「何を証明したか、仮定、依存、どの証明を点検したか、何を計算したか、未解決の最小部分」を現行資料へ反映する。既存の数学を削って短くすることや、条件付き結論を無条件に書き換えることは禁止。別taskは未コミット作業を引き継がないため、切りのよいところでcommitする。

主要な成果が出たら、元の目標を読まずに証明の穴を探すadversarial reviewを別taskで行う。主張が崩れたら、依存する要約・方針・hubを訂正する。人間の最終精読と公表判断をCloudの成功表示で代替しない。

## 認めない終了条件

既知のHMSの再記述、12型の再列挙、Euler数一致、実装のPASS、未証明の関手を仮定した条件付き図式だけではT1/T2の完成にしない。正しい反例と修正定理は成果であるが、反例が一つの構成を否定する範囲と全ての構成を否定する範囲を区別する。
