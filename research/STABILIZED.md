# 次元 4 の安定化された付着円と linking disk

独立検討用。主稿未反映。以下の補題が与えるのはハンドル表示が既に分かっている場合の消滅である。chain の特定のハンドル表示は仮定していない。

## 主張

$X$ を実 4 次元の subcritical Weinstein ハンドル体の完成、$\Lambda\subset\partial_\infty X$ を有限 Legendrian link とする。各成分が**他の成分の補集合で**少なくとも一度安定化されているとする。すなわち当該成分だけに接する Darboux 球で通常の正または負の zigzag を入れた link に Legendrian isotopic である。$Y$ は $\Lambda$ に沿い Weinstein 2-handles を付けたものとする。すると
\[
 \mathcal W(X,\Lambda)=0,\qquad \mathcal W(Y)=0 .
\]
$Y$ の grading / orientation datum があればそこから制限した datum でよい。特に留数による整数次数の場合に適用できる。GPS の整数係数の議論を用い、体上でも同じ結論を得る。2 周期での主張には同じ円板と余芯の恒等射を使う。

## 証明

**局所的な余接束の用意。** 各連結成分で一つの 0-handle を選ぶ。有限個の 1-handle の足は接触境界内の点の小さい近傍であり、以下の余接束の patch の閉包の外へ動かせる。付着位置の同位や下の Liouville 変形の際は上の link も接触同位または Gray の同一視で運ぶ。原点中心の十分大きい球を $(q,p)\in\mathbb R^2\times (\mathbb R^2)^*$ に取り、$r=|q|$ として
\[
 \lambda=p\,dq-d(p\cdot V(q)),\quad V(q)=f(r)q,\quad
 f=0\ (r\le 1),\quad f=1/2\ (r\ge R),\quad
 0\le f\le f+rf'<1 .
\]
$\log r$ 上で十分ゆっくり増やせばよい。Liouville 場は
$(V,(1-DV^t)p)$ なので $|q|^2+|p|^2$ の大きな球面で外向きである。$f_s=(1-s)/2+sf$ でも同じで、標準 0-handle からの Liouville 変形である。最終時刻で Morse 性は要らない。$|q|<1$ では $Z=p\partial_p$。この範囲で $|p|$ の全ての値を取る余接束が完成に入り、円板 $U\Subset\{|q|<1\}$ のコンパクトな滑らかな部分領域 $U_0$ ごとに $T^*U_0$ は Liouville subsector となる。実際には外側の collar で付着域を避けるので、完成した後もこの patch の正の Liouville 流は同じである。

**zigzag の配置。** 対象成分で一度安定化を解いた link を考える。境界の同じ連結成分上では接触同位で指定した点を $S^*\{|q|<1\}$ 内へ動かせる。実際、接触 Hamiltonian の値と接触面内の一次微分で点での速度を任意に指定できる。そこで前面図を一般位置にし、正則な一枝だけが上にある小さい基底円板 $U$ を取る。接触元を余接方向とする射影では、一般位置の前面図は正則点の近くで埋め込まれた弧であり、他の枝の交叉を避けられる。必要なら初めの点の近くで Legendrian をグラフにし、他の枝をその点の余球面ファイバーから離す。後者は次元 $1+1<3$ の接触同位による横断性で足りる。グラフは小さい部分で直線に直し、そこで同じ符号の安定化を再挿入する。安定化の位置によらないことは Etnyre, arXiv:math/0306256 §2.7（特に Fig.19 とその直後）参照。移動は対象成分の管状近傍内で実行できる。$U$ 内には二つの半立方 cusp を持つ通常の zigzag だけを置き、前面の各枝は subanalytic に取る。例えば小さい矩形内で多項式パラメータ
\[
 q_1=t^3-3t,\qquad dq_2/dt=\delta(1-t^2)^2
\]
を用いると、$dq_2/dq_1=\delta(t^2-1)/3$ が正則に延びる。$t=\pm1$ が cusp であり、$q_2$ は単調で自己交叉はない。$\delta$ の符号で二種を得る。両端の普通のグラフへの滑らかな接続は $U$ の外で行う。面の余向きは一様に下向きとする。動かした後の停止圏は接触同位で同一視する（GPS, 1809.03427v4 Thm.1.4）。各成分ごとに異なる同位を使ってよい。

**局所消滅。** $\Lambda_U=\Lambda\cap S^*U$ は $S^*U$ の閉 subanalytic Legendrian である。端が $U$ の境界へ行ってよい。GPS, 1809.08807v3 Thm.1.1 により、$\operatorname{Perf}\mathcal W(T^*U,\Lambda_U)^{op}$ は非有界の $\operatorname{Sh}_{\Lambda_U}(U)$ の compact 部分であり、滑らかな点の linking disk は microstalk の余表現対象になる。$T^*U$ は可縮なので、制限した grading / orientation datum と余接束上の標準のものを比較できる。円板のシフトは消滅に影響しない。

局所計算は Shende–Treumann–Zaslow, arXiv:1402.0490v2 Thm.3.12（pp.24–25）と Prop.5.8（p.48）である。有限ランク・有界性を仮定しないため必要な方向を記す。前面の層別の余法に microsupport が入るので各層上で局所定数であり、局所の有限胞体上で generization の図を使える（GPS, 1809.08807v3 Lemma 4.7、Prop.4.8、p.26 脚注 7,8）。下向き余法しか許さないので、各枝の stalk から直下の領域への射は同型である。これは上向き微分の局所 Morse 群が零という条件である。従って下から上に隣接する領域へ、枝を介して射がある。

一つの cusp $c$ で上枝を $a$、下枝を $b$、内側と外側を $I,O$ と書く。$b\to O, a\to I$ が同型である。cusp から見て外側にある半円板を負の側とする横向き線形関数は微分が microsupport の外なので $c\to O$ も同型である。実際、負の半円板は一つの外部領域内で可縮であるからその切断は外部の stalk である。$c\to b\to O$ より $c\to b$ は同型であり、$c\to b\to I$ と $c\to a\to I$ の一致及び $c\to a\to O=c\to O$ から
\[
 O\xleftarrow{\sim} b\to I\xleftarrow{\sim}a\to O
\]
の合成は恒等になる。二つの cusp の間で縦に三枝を横切ると、四領域の射 $A\to B\to C\to D$ において $A\to C$ と $B\to D$ が同型である。従って三射とも同型で、各枝の microstalk は零。ここで用いた stalk の計算は有限の極限と同値の判定だけなので、非有界かつ任意ランクで成り立つ。よって局所 linking disk は零対象である。

**大域への移行。** GPS, 1809.08807v3 §5.2 pp.34–35 は stopped sector の包含で $\mathcal W(T^*U_0,\Lambda\cap (\partial_\infty T^*U_0)^\circ)\to\mathcal W(X,\Lambda)$ という共変性を与え、また開基底を exhaustion により扱う。局所の linking disk と大域のものは同じ円板に取れる（GPS, 1809.03427v4 §5.3 pp.61–62 の Darboux chart 内での構成）。したがって大域でも零。開 sector に対する共変性を別途仮定する必要はない。実際、局所で恒等射が消えるという式は exhaustion の有限時点で成立する。§5.2 の localization では一つの境界を与える鎖は有限和であり、使う対象・continuation・Floer データは共通のコンパクト基底の範囲に入る。あるいは wrapped Floer の filtered colimit で恒等射が消えた有限の正同位を同じ sector から押し出せばよい。

**付着。** 以上で各成分の linking disk が消えた。同じ成分上での linking disk の同型類はシフトを除き一定。GPS, 1809.03427v4 Thm.1.13 で $\mathcal W(X,\Lambda)=0$。各ハンドルについて、他の付着円を stop として残し GPS Cor.1.29 の証明（pp.110–111、式 (11.13) の直後）を適用すると、linking disk はそのハンドルの余芯へ送られる。残る成分の linking disk は付着部から離した局所円板のまま、先に付けた余芯は後の付着から離して完成される。この同定は同じ論文の式 (9.6) とその直後でも有限個の付着に用いられている。ゆえに全ての新しい余芯が消える。$Y$ に他の指数 2 の余芯はないので同じ生成定理から $\mathcal W(Y)=0$。この証明に Legendrian contact homology と wrapped Floer の比較は不要である。

## 補足と適用の限界

* 有限型 Weinstein の $SH$ には Chantraine–Dimitroglou Rizell–Ghiggini–Golovko, arXiv:1712.09126v4 Thm.1.4（p.3, §11）を使える。同定理は quadratic model の余芯の充満部分圏からの open–closed 同型である。必要な両模型の比較は余芯の自己 wrapped Floer **群**だけである。Sylvan, arXiv:1908.02317v1 Prop.2.6 の証明 pp.7–8、特に式 (2.3) の直接極限を stop のない場合に使う。すると中間の二つの線形模型は同一である。全ての余芯で自己 $HW$ が零なので、quadratic model の余芯の圏も零であり、従って $SH^*(Y)=0$ である。係数と符号について同稿 Remark 1.3 参照。圏の消滅だけを使うならこの補足に依存しない。
* ある一成分だけが安定化されていても、その余芯の消滅までは同じ議論が通る。$X$ に既存の critical handles がある場合は既存の寄与の消滅を別に示す必要がある。0-handle の patch を使えない場合は対象境界成分に cancelling $(0,1)$ 対を生やしてから適用できるが、上の主張には不要。
* 球面内の重み $(1,-a)$ の Legendrian unknot が $tb=-a$ という計算だけでは、他の付着成分の補集合での安定化は出ない。局所球面での unknot を他の成分から離したまま扱えること、または他の足が有限個の点で済み安定化同位の二次元の軌跡を避けられることが必要。とくに別の曲線がその近くを通る場合、点の場合の横断性は使えない。
* $\Lambda$ 自身の grading は仮定していない。stop とした局所計算には円板の brane 構造だけで足りる。最終的に $Y$ に入れたい grading datum が延長することは適用時の別の条件となる。$Y$ が留数自明化を持つ実際の領域に Weinstein 変形で同定されれば、その datum を輸送してはじめから使う。
* これは消滅を導く既知手法の組合せであり、新規性は主張しない。有限 chain 領域で残る義務は具体的な Weinstein 変形、他のハンドルの整理、link が他成分も含めて上記状態にあることの確認である。
