# 現行課題 — 結論を出すためのゲート

2026-12-14 / v0.1。全ゲート未完。現在の主担当は **G0**。詳細証明は主稿、探索上の知識はNOTESに統合する。この表は作業ログではない。

| ID | 具体的な操作 | 完了の判定 | 依存 |
|---|---|---|---|
| G0 | E12のweighted charts、元の極大idealの引戻し、reduced Dとscheme fibre Tを計算。`I_p→Rf_*I_T` と必要なcohomologyを評価する。KLの適用対象とstack版の降下を確認。 | 一頂点模型を正当化する補題の完全証明、または明示した非零coneと修正centre。単なる引用やK0一致は不可。 | KL Def.6.1, Prop.6.5, Thm.6.8 |
| A0 | `f_λ=x^p+y^q+z^r+λxyz` のMorse束をMilnor ball内で追い、三次元LGモデルと曲面上のLFを区別する。四次の同変な値分離不能を踏まえblockの実幾何を描く。 | 候補手術のattaching locus、grading、exactness、水平境界と全空間の記述、または具体的障害。 | 主稿のpacket命題、Keating Prop.2.2 |
| G1 | 正しい解消上に旧15対象を選び、Dへの導来制限と追加対象とのRHomをdg双加群として計算する。四次では各指標を標識する。 | 射の複体・微分・左右作用・高次積またはformalityの証明。 | G0 |
| A1 | E12でKeatingの三穿孔トーラスの標識付きLFから実際の追加cycle/handleを構成し、総空間をBP Milnor fibreと同定する。 | 停止条件・boundary・Weinstein同値の証明と、G1に対応する全接着加群。 | A0, G1 |
| F1 | 境界関手を保つMorita同値と、解消関手に対応するstop除去を構成。商の全核を生成関手の像として同定する。 | functor/natural transformationレベルの可換図式、単位と生成、compact/Indの正確な範囲。 | G1,A1,GPS |
| U1 | 四次16点と残り10型を共通のG-equivariant/braided構成へ延長。正しいstackとKeatingのYの対応を各型で確認。 | 全12型を覆う仮定のない構造定理、または成立域と失敗域の判定。表だけでは不可。 | F1、四次G0/A0 |
| R1 | 文献上の最も近い定理に主張を照合し、別workerが反証・符号・graded比較・局所化を監査する。 | 独立に再現できる証明、引用、最小証明書、公表に適した原稿。 | 各ゲートごとに並行 |

## 最初の一回で求める成果

G0で、E12の局所式からscheme-theoretic fibreとreduced Dの差を明示し、必要なderived ideal comparisonを一つの具体的複体へ落とす。可能ならその場で是非を証明する。できなければ未計算の写像・cohomology群を正確に残す。既存のpacket表の再計算だけで終えない。

## 分岐と停止条件

G0で原ノートのcentreが不適切なら、厚化・別の重み付きideal・Auslander blockの必要性を調べる。修正後の追加rankとMorse束rankが違えば数を合わせるために不要なexceptional summandを加えず、最小モデル間の変異・縮約または不可能性を証明する。

A0/A1で値の分離が同変性を壊す場合、(i) blockを保つモデル、(ii)非同変模型からのcoherent群作用の回復、の二経路を比較する。「一般摂動でよい」で同変性を済ませない。

F1で標的がDbCoh(Z)でなく別の商だと判明したら、実際の標的と元の予想との差を主稿に明記する。compact Fukaya、wrapped Fukaya、Rabinowitz quotientを交換しない。h>1や高次元への拡張は核心の代用品にしない。
