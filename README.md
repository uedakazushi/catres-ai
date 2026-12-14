# catres-ai — 特異点の関手的ミラー対称性

2026-12-14 / v0.2。公開研究プロジェクト。主要な再構成定理・HMS・圏的解消は未証明。

**最初に [研究方針](00_research_plan.md) を読む。** 次に [AGENTS.md](AGENTS.md) と [優先課題](research/TASKS.md)。Cloud初回指示は [CLOUD_CODEX.md](CLOUD_CODEX.md)。正本はmain。

## 何を解くか

境界を除いた圏から、境界を埋めた特異点の圏を高次積と関手まで復元する。その一般原理で、**任意変数の非退化invertible多項式についてLekili–Uedaの整数次数付きMilnor HMS予想を解き、圏的解消・stop除去・変形との自然性へ進む。**

中心はGammageの境界充填予想における非conservativeなcap関手の核と混合射である。E12の一対象追加、四次の16対象追加、全12型は試験例として保持し、これらの個別完了を一般理論の着手条件にしない。既存予想の解決と独自の関手的強化を区別する。

## 現在あるもの

[主原稿](papers/catres-ai.tex)には研究問題、一般指数行列のMorse束・転置重みによる臨界値分割の証明、三変数対角型の12例・同変分離障害を収録。chainと転置では同じ9点が9値／3値に分かれる。これら準備命題の新規性は主張しない。

一般再構成の障害と着手方法は [再構成ノート](research/RECONSTRUCTION.md)、原ノートの有用な幾何は [E12・四次ノート](research/NOTES.md)、既知範囲は [一次資料](research/SOURCES.md)。privateの別repo `catres` の成果を入力にしていない。

## 再現と確認

Python 3.10以上の標準ライブラリで `make check`、従来の表は `make packets`。日本語LuaLaTeX・latexmk・BibTeXで `make paper` を実行すると `build/catres-ai.pdf` とSyncTeXを生成する。PDF・中間物・キャッシュは追跡しない。

[検証状態](research/VALIDATION.md)に証明点検・計算・組版・未実施事項を分けて記す。main保存とCloud環境の作成・タスク起動は別の操作である。
