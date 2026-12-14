# 一次資料と適用範囲

2026-12-14 / v0.2。限定的な一次資料調査であり、網羅的新規性調査の完了ではない。書誌はpapers/references.bib。旧確認記録と今回読んだ箇所を区別する。

## 主目標の固定出典

**Gammage, Mirror symmetry for Berglund–Hübsch Milnor fibers.** arXiv:2010.15570v3（2024-03-01）、Advances in Mathematics 443 (2024),109563、doi:10.1016/j.aim.2024.109563。https://arxiv.org/html/2010.15570v3 。今回、一次HTMLのTheorem 1.8、Examples 1.10–1.11、Conjecture 1.13、§4.3のConjecture 4.21・Lemmas 4.22/4.24、§4.4、§5末尾Theorem 5.21、Appendix Aの次数の論点を確認。PDFのp.3とp.26の画像を照合した。全証明の独立再監査ではない。

一般のTheorem 1.8/5.21は4.21を入力とする2周期版。4.22はconservative capとcup像、4.24はX=X°の極端例。核心はcap核とcup像の混合部分を全対象について比較すること。4.21は穿孔した全圏と実際の円板計数からの曲率を入力とし、monadだけからの任意圏の復元を主張しない。非対角というだけで既知の無条件例の外とは言えない。Gammage自身が整数次数の整合を本文で行わない点と、一般充填の予想依存を分ける。

**Lekili–Ueda, Homological mirror symmetry for Milnor fibers via moduli of A-infinity-structures.** J.Topol.15 (2022),1058–1106、doi:10.1112/topo.12248、arXiv:1806.04345。主目標Hは公刊本文Conjecture 1.4（Gammage Conjecture 1.13の引用）であり、本研究の新予想ではない。今回は一次掲載の該当予想・既知範囲を照合した。LG模型そのものの有向HMS予想とMilnor fibreのwrapped予想を区別する。全証明の監査は未実施。

**後続結果の確認範囲。** Lekili–Uedaの公刊論文 *Rabinowitz Fukaya categories as cluster categories*, C.R.Math.364 (2026),563–582、doi:10.5802/crmath.791（2026-09-16公開）の一次掲載を確認。double suspensionとnon-CY BPの範囲を参照する。主稿のLU2024は固定arXiv:2406.15915v1の題名・本文を参照するため保持した。公刊版との全番号照合、全invertible型に関する2026年までの後続研究の完全調査は未了。「一般予想に既に証明がない」と網羅的に保証していない。CloudのR0で追加調査し、既知部分を外してなお意味のある関手的強化を選ぶ。

## 元の模型の入力（v0.1時の限定確認を保持）

| 資料 | 固定参照と確認 | 使用範囲／留保 |
|---|---|---|
| Keating, Homological mirror symmetry for hypersurface cusp singularities | arXiv:1510.08911v2、§1.2、Prop.2.2、§4–6、Cor.5.2、Thm.6.3。本文とp.4画像。Selecta Math.24 (2018),1411–1452、doi:10.1007/s00029-017-0334-6。 | 三穿孔トーラスのLF、N=p+q+r+3、有向・境界・開曲面の比較。stack商やBPへの追加手術は結論に含めない。全符号監査未了。 |
| Kuznetsov–Lunts, Categorical resolutions of irrational singularities | arXiv:1212.6170v1、Def.1.3、Prop.4.9、Def.6.1、Prop.6.5、Thm.6.8、Rem.6.10の本文。IMRN2015(13),4536–4625、doi:10.1093/imrn/rnu072。 | nonrational centre、厚化とAuslander block。reduced pointやstackへの適用は未証明。v0.1でPDF画像取得失敗、公刊版番号照合未了。 |
| Ganatra–Pardon–Shende, Sectorial descent for wrapped Fukaya categories | arXiv:1809.03427v4、§1.5–1.6、Cor.1.17、Thm.1.20、Example1.23。本文とp.16画像。 | mostly Legendrian等の仮定付き生成・局所化。具体的sector交叉、stop、cup像、全核の構成が本研究の義務。 |
| Futaki–Ueda, Homological mirror symmetry for Brieskorn–Pham singularities | arXiv:0912.0316、一次掲載の題名・概要。 | BP有向HMSの先行性。全文・grading照合未了。μ対象の通常模型と曲面上μ+4対象の別LFを混同しない。 |
| Lekili–Ueda, Milnor fibers via moduli | 上記2022論文。v0.1では一次概要、v0.2で目標予想を照合。 | A∞変形自体を新しい研究方針と称さず、一般充填と関手適合性を特定する。 |
| Lekili–Ueda, Rabinowitz Fukaya categories of Milnor fibers of Brieskorn–Pham singularities | arXiv:2406.15915v1、§1、§3–4、Thm.4.1の一次HTML。 | compact/wrapped/stable/RabinowitzとMFを区別。既知非CY BPの同値は新成果でない。接着関手との全比較未了。 |

## 調査を進める順序

R0ではGammageの実際のsectorの混合性と後続研究を先に調べる。Nadler、microlocal sheaves、sectorial descent、曲率付き圏の接着の近接結果について、仮定・具体的構成を比較する。HではMaslovデータと最大対角群の指標の対応、Fでは解消・局所化・衝突の自然変換を照合する。題名検索だけで新規性を断定しない。

## Cloudと成果水準（数学の証明入力ではない）

OpenAI, Sharing AI progress in mathematics (2026-10-06, update 2026-10-15), https://openai.com/index/sharing-ai-progress-in-mathematics/ 。公開研究成果の水準を示す参照であり、本研究の正しさを保証しない。
OpenAI Help Center, Using Codex Cloud, https://help.openai.com/en/articles/20001545-using-codex-cloud 。v0.1で環境設定・別taskの未コミット変更に関する記述を確認。アカウント依存の権限・画面・利用可否、実際の起動は別に確認する。
