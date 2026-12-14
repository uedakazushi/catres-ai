# catres-ai — Morse束から圏的解消へ

2026-12-14 / v0.1 — 公開研究プロジェクト、主定理は未証明。

**最初に [研究方針](00_research_plan.md) を読む。** 次に [AGENTS.md](AGENTS.md)、[現行ノート](research/NOTES.md)、[優先課題](research/TASKS.md)。Cloud Codexでの開始は [CLOUD_CODEX.md](CLOUD_CODEX.md)。正本はこのrepoのmain。

## 研究の芯

カスプ変形 `x^p+y^q+z^r+xyz` の原点外のMorse臨界点の束と、特異Calabi–Yau曲面の残余gerbeの表現圏を、**接着双加群・境界関手・stop除去まで含めて対応させる**。E12の「一頂点追加」と四次の「16頂点追加」を、単なる数の一致でなく同じ幾何学的機構として説明する。

第一目標はE12の関手付き手術定理。第二目標は `L=lcm(p,q,r)`、`L-L/p-L/q-L/r=1` の全12型に対するMorse束–gerbe原理。一般の次数差・高次元は、この核心を実際に解決する方法が得られてから進める。

## 現在あるもの／まだないもの

主原稿 [papers/catres-ai.tex](papers/catres-ai.tex) に、原点外臨界点の個数・非退化性・臨界値の束・全12型の尽性・同変な臨界値分離の障害の初等的証明がある。これらの新規性は主張しない。HMS、圏的解消、Weinstein手術、局所化図式は未証明。数値検算をその証明とは扱わない。

原ノートの二例・接着構想・一次元類比・有用な幾何は現行ノートに統合し、主張の状態を付した。旧TeXと専用マクロを現在のビルド入力にはしない。非公開の別repo `catres` の成果・証明・計算は取り込んでいない。

## 再現

Python 3.10以上、標準ライブラリだけで `make check` と `make packets` を実行できる。日本語LuaLaTeX、latexmk、BibTeX、LuaTeX-jaと和文フォントを用意し、`make paper` で `build/catres-ai.pdf` とSyncTeXを生成する。PDF・キャッシュ・組版中間物は追跡しない。

現行の検証範囲と未実施事項は [research/VALIDATION.md](research/VALIDATION.md)、一次資料の確認箇所は [research/SOURCES.md](research/SOURCES.md)。mainへの保存、Cloud環境の作成、Cloudタスクの起動は別の操作である。
