# 一次資料と適用範囲

2026-12-14 / v0.1。これは限定的な立上げ調査であり、網羅的な新規性調査の完了宣言ではない。本文の数学的証明と、原典の内容確認を区別する。書誌はpapers/references.bib。

| 資料 | 固定参照と今回の確認 | 使用範囲／残る確認 |
|---|---|---|
| Keating, Homological mirror symmetry for hypersurface cusp singularities | arXiv:1510.08911v2、§1.2、Prop.2.2、§4–6、Cor.5.2、Thm.6.3。本文テキストとp.4画像を確認。Selecta Math.24 (2018),1411–1452、doi:10.1007/s00029-017-0334-6。 | 三穿孔トーラスのLF、N=p+q+r+3、有向圏・境界・開曲面の比較。stack quotientやBPへの追加手術をこの定理の結論に含めない。figure/cycleの全符号監査は未了。 |
| Kuznetsov–Lunts, Categorical resolutions of irrational singularities | arXiv:1212.6170v1、Def.1.3、Prop.4.9、Def.6.1、Prop.6.5、Thm.6.8、Rem.6.10。該当本文を確認。IMRN2015(13),4536–4625、doi:10.1093/imrn/rnu072。 | nonrational centreのideal比較と厚化・Auslander blockを重視。reduced pやstack版への適用は未証明。PDF画像取得はこの実行では失敗し、本文読解による確認。公刊版との番号照合は未了。 |
| Ganatra–Pardon–Shende, Sectorial descent for wrapped Fukaya categories | arXiv:1809.03427v4、§1.5–1.6、Cor.1.17、Thm.1.20、Example1.23。本文とp.16画像を確認。 | mostly Legendrian等の仮定の下の生成・局所化。具体的stopとcup像の構成、核の識別は本研究の証明義務。一般定理を再証明することは目標でない。 |
| Futaki–Ueda, Homological mirror symmetry for Brieskorn–Pham singularities | arXiv:0912.0316、一次掲載の題名・概要を確認。 | BP有向HMSの先行性。全文・grading・本研究のLFとの関係は今後の確認。通常のBPのμ個の有向模型と、本研究の曲面上のμ+4個の模型を同一視しない。 |
| Lekili–Ueda, Homological mirror symmetry for Milnor fibers via moduli of A-infinity-structures | arXiv:1806.04345、一次概要を確認。J.Topol.15 (2022),1058–1106、doi:10.1112/topo.12248。 | A∞変形・Milnor fibreの既知HMSとの比較。今回、全定理の仮定と証明を監査していない。 |
| Lekili–Ueda, Homological mirror symmetry for Rabinowitz Fukaya categories of Milnor fibers of Brieskorn–Pham singularities | arXiv:2406.15915v1、§1の圏の定義、§3–4の記述とThm.4.1を一次HTMLで確認。 | compact/wrapped/stable/RabinowitzとMFの範囲を区別する。既知の非CY BPの同値を新規と呼ばない。接着関手との全比較は未了。 |

## 次の文献調査

G0ではnonrational centre、weighted blow-up、同変categorical resolutionの最も近い構成を調べる。A0/A1ではcusp adjacencyのvanishing cycles、同値臨界値を持つequivariant LF、boundary-marked HMSを調べる。F1ではcategorical compactification、cup/stop localization、nodal Auslander模型を一次資料で照合する。各新定理を公表する前に、題名検索だけでなく、近い結果の仮定・結論・証明中の構成を対比する。

## Cloudと成果水準の参照（数学の証明入力ではない）

OpenAI, Sharing AI progress in mathematics (2026-10-06, update 2026-10-15), https://openai.com/index/sharing-ai-progress-in-mathematics/ 。公開原稿・改訂引用規則・一部Lean形式化の記述を確認。個々の全結果の正しさを保証する基準としては用いない。

OpenAI Help Center, Using Codex Cloud, https://help.openai.com/en/articles/20001545-using-codex-cloud （2026-12-14確認）。環境を作成・publishし選択してtaskを開始すること、別taskが未コミット変更を継承しないことを確認。画面や利用可否はアカウント・workspaceの設定に従う。
