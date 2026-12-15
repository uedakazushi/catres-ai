# 現行研究ノート

2026-12-15 / v0.18。一般の再構成は[RECONSTRUCTION](RECONSTRUCTION.md)、本書は元ノートの幾何・具体的障害を保持する。完全証明は主稿を参照する。

## 1. 記法と確実性

体はC。対角型では`g=x^p+y^q+z^r`、`f=g+xyz`、`L=lcm(p,q,r)`、`a=(L/p,L/q,L/r)`、`h=L-sum(a)>0`、`m=pqr-pq-pr-qr`。Hは`A=diag(p,q,r)-J`のトーラス準同型の核、GはH上の積指標の核。HとGのSmith因子はh=1の場合だけ同一視する。

一般指数行列ではq=E^-1·1とq∨=E^-t·1を区別する。臨界値数は転置重みのh∨である。主稿の一般行列命題・対角型・12型・同変分離障害は証明記載と限定的論理点検がある。有限検算は別途実行。新規性は主張しない。一般のR/H/Fは未証明。旧幾何の独立再監査は未了。新しい再構成の監査範囲は[検証状態](VALIDATION.md)を参照。

## 2. 元ノートの数学的入力を統合した形

### E12の幾何と元の予測

`Z={x²+y³+z⁷+xyzw=0}⊂P(21,14,6,1)`。coarse spaceではp=[0,0,0,1]がcusp、無限遠w=0にA1,A2,A6がそれぞれ[0,1,-1,0]、[1,0,-1,0]、[1,-1,0,0]にあるという元の記述を保持する。stack版を使う際はcoarseの特異点とstackの滑らかさを区別する。無限遠因子X={w=0}のcoarse curveはP¹という記述も保持する。この特異点型の全chart監査は未完。

重み付き射影平面のcoarse map `[x,y,z]↦[x²,y³,z⁷]` はP²への同型候補として元ノートで用いられる。42次Veroneseで確認すること。解消の射影は[0,1,-1]、[1,0,-1]、[1,-1,0]でのweighted blow-upと記されているが、stack版の同定・非被約中心・次数を計算する必要がある。

元ノートの変換式は `v(x²+y³+z⁷)+xyzw=0`、Dはv=0の三角形で反標準という構想である。局所weighted blow-upで `x_orig=v^21 x, y_orig=v^14 y, z_orig=v^6 z` と代入すると、共通因子v^41を除いてこの式になる。**一律に[xv,yv,zv,w]と書く式を、重みを無視した通常の座標射として使用しない。** Cox座標と商の規約を先に定める。これは候補局所式の検査であって、大域射の構成の証明ではない。

局所式から、元の極大idealの引戻しは `(v^21 x,v^14 y,v^6 z)` であって一般には `(v)` ではない。reduced Dとscheme-theoretic inverse image Tの差を無視してKLを適用してはいけない。これがG0の出発点である。

元ノートはtildeZの充満例外列E1,…,E15（E15=O）を取り、Fi=Li*Ei、Aを旧有向部分、BをD上の制限圏として、追加対象との射を `RHom_D(Fi,O_D)` と予測する。A→Bをnoncommutative anticanonical divisorと見る着想を保持する。元ノートのE12に対するtriangle型D_{2,3,7}という呼称も、この例の識別子として保持する。ただし例外列の実在・指定末項・全積・接着の向き／shiftは検証対象。KeatingのYとの同値を暗黙に使わない。

### 四次と同変性

`Z={x⁴+y⁴+z⁴+xyzw=0}⊂P³`。通常の点blow-upのstrict transformは `v(x⁴+y⁴+z⁴)+xyzw=0`。射影P²への写像は `x⁴+y⁴+z⁴=xyz=0` の12点（各座標辺に4点）のblow-upという幾何を保持する。これらは相異なる点で、Keatingの各辺のinfinitely-near点の模型と自動的に同じではない。

元の対角射影群Kは `α⁴=β⁴=γ⁴=αβγδ=1` を満たす代表の商で、wを固定する代表を取れば `G={α⁴=β⁴=γ⁴=αβγ=1}≅μ4²` と比較できる。候補stackは[Z/G]、pの残余gerbeはBG。したがって追加source候補はPerf(BG)、単一のPerf(C)ではない。char0で16指標を持つことだけから、正しい解消や16個の独立した接着対象は従わない。

同次四次をA3⊗A3⊗A3型と呼ぶ元の記法はThom–Sebastiani型の識別として保持する。Dは三角形という元の着想、`Y→P²`の12点blow-up、quotient stackとcoarse resolutionの比較を別の主張として保つ。滑らかなstackとcoarse resolutionの導来同値は一般には自動でない。固定点表示・crepancy・McKayの仮定を調べる。

### 一次元の試験模型

元ノートの類比は節点有理曲線の非可換解消（3頂点・2関係）と、`x²+y³`（A2）から`x²+y³+xy`（原点A1）への変形。符号・接着方向・局所化の試験として価値があるが、本研究ではそのquiverを未導出。既知のAuslander order/gentle模型と一次資料を照合してから使う。二次元の核心をこの玩具模型の再発見で置換しない。

## 3. 数値と幾何を混同しないための障害

KeatingのLFは三穿孔トーラスをfiberに持ちN=p+q+r+3。fiberのEuler数は−3。BP Milnor fibreで同じfiberを保つならN=μ_BP+4が必要なので追加数はmになる。E12は15→16、四次は15→31。**この必要条件は十分条件でない。** 「余分な4」はfiberのb1=4に由来し、核に4個の例外対象があることを意味しない。

fの原点外臨界点はm個。これはC³上の関数の臨界点で、Milnor surface上のLFの臨界点そのものではない。fの多項式Jacobian環を全アフィン空間で計算した次元を、原点の局所Milnor数として報告してはいけない。localization/saturation/primary componentを指定する。

h=1の全12型では臨界点は一つのG-torsor、一つの非零臨界値を持つ。四次ではxyz=−1/64、f=−1/256。G不変関数はG軌道上一定なので、同じ自由軌道を保った同変摂動で16値を相異ならせることはできない。非同変morsificationの選択、Hurwitz移動とcoherent群作用の回復、または同値臨界値を許すblock模型が必要。

G-torsorの点と既約指標集合G^∨は、個数が同じでも標準的に同じ集合ではない。離散Fourier変換にも基点・標識・規格化の選択が入り、周辺monodromyとの両立は証明義務となる。

## 4. B側候補と検証順序

h=1で重み(a1,a2,a3,1)、次数Lの `Z0={g+xyzw=0}` と、wを固定するG作用による `[Z0/G]` を統一的な**候補**とする。E12と四次の式を含むが、全12型で正しい鏡stack・解消と同定したわけではない。p=[0,0,0,1]のresidual gerbeはBGである。

解消f:Y→Z、reduced D→pを選び、`M(E,V)=RHom_D(Li*E,varpi*V)` を提案する。old Eからnew Vへの射をMとするupper-triangular conventionを固定し、逆方向を0とする。この定義上の接着と、KLの実際の解消圏との同定は別課題。元ノートの二例でSODの順が異なっていたので、順の表記だけで作用の方向を判断しない。

KLのcentreは `I_S→Rf_*I_{f^{-1}S}` が同型である必要があり、T=f^{-1}Sはscheme-theoretic fibre。厚化SやAuslander algebraを必要とする場合がある。stackへの適用には有限群同変化・降下・perfectnessを確認する。Ind版の解消の随伴対と、compact版からDbCoh(Z)への商／pushforwardを分ける。Perf(Z)の埋込みをDbCoh(Z)のcompactな完全忠実埋込みへ勝手に拡張しない。

## 5. 一般理論との接続

境界付き接着の認識、幾何学的実現、局所化の自然性という元の三つの核心をR/H/Fへ組み込む。E12のcentre判定は独立した試験であり、一般再構成の前提ではない。全12型を順に解くことを主目標とせず、非対角・高次元にも通じる構成を優先する。

KLの存在定理、Keatingのcusp HMS、FUのBP有向HMS、GPSのstop removal、LUの既知HMSとGammageの条件付き結果を新定理としない。cupと核で生成されない対象を記録する関手J、整数次数、変形における自然同型を新しい証明義務として扱う。詳細はRECONSTRUCTIONと主稿の一般再構成節。
