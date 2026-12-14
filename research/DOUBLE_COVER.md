# 二重分岐を持つ三変数 chain と Serre 双対による判別候補

2026-12-15 / v0.4。研究途中の補題と候補。独立した証明監査・下記の各引用の適用条件の照合は未完。主稿の定理の入力にはしない。

Gammage, arXiv:2010.15570v3, (1.15), (1.16), Proposition 3.9, §4.3, Proposition 5.8 の証明を参照する。係数は標数 0 の体、向き付き brane の 2 周期 dg 圏を用い、有限 cone と冪等完備化をとる。以下では代数補題と幾何への適用条件を分ける。後者の照合は未完である。

## 補助写像と曲線

\(V=\{x^2 y+y^3 z+z^7=3\}\) 上で
\[
 (u,v,w)=(x^2y,y^3z,z^7),\qquad f=uvw=h^2,\qquad h=xy^2 z^4 .
\]
トーラス上の写像は次数 42 の被覆である。境界へ延長した写像は有限でない。例えば \(y=0,z^7=3\) の各直線は一点 \((0,0,3)\) に写り、\((u,0,w),uw\ne0\) は像に入らない。従って §3.3 の「ramified G-cover」を有限被覆として sector 全体に使うことはできない。

\(f^{-1}(0)_{\rm red}\) は \(D_x=\{x=0,y^3 z+z^7=3\}\)、\(D_y=\{y=0,z^7=3\}\)、\(D_z=\{z=0,x^2 y=3\}\) の和である。\(D_x,D_y\) のみが 7 点で横断的に交わる。\(F=f^{-1}(\epsilon)\) は \(h=\pm\sqrt\epsilon\) の開閉部分からなり、一周の monodromy は両者を交換する。従って \(D=\mathcal W(F)=D_+\oplus D_-\) において \(\operatorname{Nat}(\mu^{-1},1)=0\) は複体として成り立つ。実際、二つのグラフ双加群は積圏の異なる開閉成分に台を持つ。これは \(s=0\) を与える。正則切断が存在しないことも \(\operatorname{ord}_0 f\) の偶性から従う。これらから cap 核の有無は従わない。

\(D_x^\circ=D_x\setminus D_y\) はコンパクト化の種数が 6 の曲線である。\(y^3=(3-z^7)/z\) は 7 個の単純零点、0 に単純極、無限遠に 6 位の極をもつ。従って三重被覆は連結で、Riemann–Hurwitz は \(2g-2=-6+8\cdot2=10\) を与える。標準 Liouville 形式の制限について exact な非分離単純閉曲線 \(L\subset D_x^\circ\) を選べる。実際、任意の非分離曲線から出発し、補集合の連結性を使って希望する側から細い帯を伸ばし、無限遠の端にある円板と帯和をとる。\(z\) の十分遠い単連結な角領域は三枚に分かれ、その一枚の面積形式は \(z\) 平面の面積形式以上である。従って任意に大きい面積の円板がとれる。Stokes の公式で周期の変化は符号付きの付加面積である。帯と円板の厚みを連続に調節し、必要な符号と大きさの変化を与える。曲線は非分離のままである。\(L\) の近傍では \(dh\ne0\) であり、十分小さい \(h\) 円板上で \(L\) の近傍だけを平行移動できる。ここでは無限遠の接続の完全性を使っていない。

## 穿孔圏の代数的障害

\(D\) を小さい冪等完備安定 dg 圏、\(T\) をその自己同値とする。\(D=D_+\oplus D_-\) で \(T\) が成分を交換するとする。\(C\) を
\[
 (M,m:TM\longrightarrow M),\qquad M\in\operatorname{Ind}D
\]
の安定圏のコンパクト対象とする。射は可換正方形と可換性のホモトピーを含む。零作用の埋め込みを対象上 \(iM=(M,0)\) と書く（充満とはしない）。\(P_A\) は \(A\) の右 proper な対象、すなわち全 \(Y\in A\) に対し \(\operatorname{Hom}^*(Y,X)\) が有限次元となる \(X\in A\) の充満部分圏とする。

**補題 1（標識付き）**。\(iD_+\) と \(iD_-\) の間の逆向きの二射の合成は零である。

実際、\(E=(M,m),N'=(N,n)\) に対する射複体は
\[
 \operatorname{fib}\big(\operatorname{RHom}_D(M,N)
 \xrightarrow{\phi\mapsto\phi m-nT\phi}\operatorname{RHom}_D(TM,N)\big)
\]
である（必要なら Ind 内で計算）。零作用同士の場合、右項を一つ下げた直和因子は二乗零イデアルである。ホモトピー付き正方形の合成は基礎射を合成し、ホモトピーを左右の基礎射で合成して足す。基礎射のない二射の積が零になる。これは自由な一矢印の圏なので、関係式から来る高次の補正はない。異なる成分の基礎射は零である。

**補題 2（標識なし）**。さらに \(D\) が smooth、\(P_D\) が \(T\) 不変な弱 proper 1-Calabi–Yau 構造をもつとする。不変性は双加群の同値とその \(T\) 移送とのホモトピーを含む。このとき \(P_C\) に
\[
 \operatorname{End}^0 E=k,\qquad S_{P_C} E\simeq E[1]
\]
となる対象は存在しない。\(S\) は右 Serre 関手である。

証明。自由対象 \(\operatorname{Free} U\) の基礎対象は \(\bigoplus_{j\ge0}T^j U\) で、構造射は尾部の包含である。忘却は filtered colimit を保つので \(U\in D\) なら自由対象はコンパクトである。\(iU\) は \(\operatorname{Free} TU\to\operatorname{Free} U\) の余錐ゆえコンパクトである。右 proper な \(E=(M,m)\in C\) を自由対象で試すと \(M\) は右 proper \(D\)-加群になる。smoothness により \(M\) はコンパクトである。実際、対角双加群を外積表現可能加群から有限 cone と直和因子で作り、\(M\) をテンソルすればよい。従って \(M\in P_D\) である。

上の射複体を双対化すると \(P_C\) の Serre 関手は \(S=T[2]\simeq T\) である。詳しくは、1-CY 双対により二項の双対は順に \(\operatorname{RHom}(N,M)[1]\)、\(\operatorname{RHom}(N,TM)[1]\) となる。双対矢印は
\[
 \psi\longmapsto m\psi-T^{-1}(\psi n).
\]
第二項でトレースの \(T\) 不変性を使った。値域に \(-T\) を作用させれば \(\psi n-(Tm)T\psi\) となる。従って双対の余錐は \(\operatorname{RHom}_C(N',TE)[2]\) である。この計算は射を双加群の写像として行う。\(m,n\) は忘却関手上の自然変換の成分であり、不変性のホモトピーにより矢印図式の同値を双関手として得る。

構造射は次数零の自然変換 \(t:S\to1\) を与え、\(S t=t S\) を満たす。奇同型 \(a:E\to SE\) があれば \(p=t_E a\) は奇自己射で、\((S p)a=ap\) である。次数付き Serre 巡回性から
\[
 \operatorname{tr}_E(ap)=-\operatorname{tr}_E((S p)a)=-\operatorname{tr}_E(ap).
\]
\(\operatorname{Hom}^1(E,SE)=ka\) ゆえ完全性から \(p=0\)、従って \(t_E=0\) である。

ゆえに \(E\) は \(\operatorname{Cone}(t_E)\) の直和因子になる。その基礎対象は \(Q=\operatorname{Cone}(m)\) であり、構造射 \(TQ\to Q\) は \(Tm,m\) の正方形から誘導される。これは \(TM\) の恒等射で零ホモトピックであるため、余錐は \(iQ\) と同値である。\(Q\) を両成分に分解する。\(\operatorname{End}^0 E=k\) なので、恒等射の分解の少なくとも一項は可逆なスカラー、従って \(E\) は一方の成分の \(iQ_+\) の直和因子になる（必要なら記号を交換）。\(SE\) は反対成分から来る。補題 1 が奇同型とその逆の存在に矛盾する。□

## 充填側の判定と未確認点

\(U:D\to B\) を球面関手、\(A\dashv U\dashv R\)、\(J=\operatorname{Cone}(1\to RU)=\mu^{-1}[1]\)、\(R\simeq JA\) とし、\(\mu\) が成分を交換するとする。\(D\) が上の仮定を満たし、\(L_+\in P_D\cap D_+\) に対し \(\operatorname{End}^*L_+=H^*(S^1;k)\)、\(U\mu L_+\simeq UL_+[r]\) とする。このとき \(B\not\simeq C\) が従う。

実際 \(E=UL_+\) は左随伴 \(A\) により右 proper、単位の余錐の台から \(\operatorname{End}^* E=H^*(S^1;k)\) である。\(N\in P_B\) に対し \(RN\in P_D\) で、自然に
\[
 \operatorname{RHom}_B(E,N)^\vee
 \simeq\operatorname{RHom}_D(RN,L_+[1])
 \simeq\operatorname{RHom}_D(AN,J^{-1}L_+[1])
 \simeq\operatorname{RHom}_B(N,U\mu L_+).
\]
従って右 Serre 対象は \(E[r]\) である。偶数 \(r\) なら奇生成元の平方が零であるため偶トレースの積ペアリングは退化する。従って \(r\) は奇数であり補題 2 が適用される。

この判定を実際の左 sector に適用するためには、次の事項を閉じる必要がある。

* 充填側で \(h\) の小円板の境界と無限遠を切る Liouville domain を構成し、\(F_+,F_-\) が stop、円周に沿う移動が swap であることを示す。さらに \(L\) の近傍で同じ構造を正確な積に取り、二停止円板の対向する linking arc の isotopy を用いて \(U\mu L_+\simeq UL_+[r]\) を証明する。局所的に \(dh\ne0\) だけでは無限遠に適合する isotopy を得ていない。Sylvan, arXiv:1908.02317v1, Theorem 1.3 と Proposition 3.6(c) の適用条件（swappability、stop removal、最小回転の次数）を確認する。
* 穿孔側で Gammage Proposition 3.9 と Proposition 5.8 の証明に現れる対の表示を、近傍の Liouville 構造で確定する。標識付き比較なら cup が零作用に対応することも必要である。成分の交換を変える単項写像の分岐拡張や、Lemma 5.19 は使わない。
* \(D\) の smoothness と弱 smooth 1-CY の候補は Ganatra arXiv:1304.7312v1 Theorems 1.2, 1.3、arXiv:1912.13510v2 §6.2 Theorem 6 の証明の \(\sigma=OC^{-1}(1)\)。右 proper 部分圏へのトレースは arXiv:2104.06516v2 Proposition 14 の証明の Shklyarov ペアリング \(\langle\sigma,-\rangle\) を用いる。Weinstein の非退化性、2 周期化、摂動データの輸送による \(OC\) の自然性と \(T\) の brane lift がこのトレースを保つことまで確認する。とくに \(T\) の次数シフトを無視して不変性を仮定しない。

この適用は未完で、cap 核の非消滅や HMS の否定を結論しない。標識付き反証には補題 1 と充填側の対向 arc の同型で足りる。補題 2 は標識を忘れた反証を目的とする。

## 有限領域の切出しと局所積の補足

以下は上の第一の照合に向けた微分幾何的構成である。全域の sectorial gluing や異なる completion 間の比較を主張しない。\(\rho=|x|^2+|y|^2+|z|^2\)、\(t=|h|^2\) とする。十分小さい \(\delta>0\) を固定し、\(\delta/2\le |s|\le\delta\) で \(\rho|_{h=s}\) に臨界点が現れない一様な高レベル \(R\) を選ぶことができる。実際、
\[
 v^2-(3-z^7)v+s^2/z^7=0,\quad y^3=v/z,\quad x=s/(y^2 z^4).
\]
\(z\) がコンパクトな円環にあれば \(v,y,x\) と逆数は一様有界である。\(z\to 0\) では \(v\sim\pm is z^{-7/2}\)、\(y,x\) の先頭指数は \(-3/2,-1\)。\(z\to\infty\) では \(v\sim-z^7\) または \(v\sim -s^2 z^{-14}\) であり、\(y,x\) の先頭指数はそれぞれ \((2,-8)\)、\((-5,6)\) である。二次公式と三乗根の収束展開は径方向の微分を含め一様である（係数はコンパクトな \(s\) 円環上で先頭項が消えない）。従って両端で \(\rho\) の径方向微分は消えない。\(\rho|_V\) の正則値にも \(R\) を選ぶ。

\(b\) を \(t\le\delta^2/4\) で零、端で \(-\log(\delta^2-t)+\text{定数}\) となる滑らかな凸非減少関数とする。例えば導関数を \((\delta^2-t)^{-1}\) と非減少 cutoff の積にする。正の微小な \(\eta\) に対する厳密多重劣調和関数
\[
 \Phi=\rho+\eta b(t)
\]
は \(\{|h|<\delta\}\) を exhaust する。\(\rho\le R, |h|\le r\) を \(r<\delta\) が十分 \(\delta\) に近いときの切出しとする。\(\lambda=-d^c\Phi\) の符号は \(d\lambda\) が正となるようにとる。\(\rho=R\) 上で Liouville 場が外向きであることを示す。\(b'\) が零の部分は自明である。他では標準 Kähler 計量を \(h\) の垂直接空間と水平空間に分ける。\(\Phi\) の計量は垂直方向では不変、水平成分は \(1+\eta c(b'+tb'')\) 倍になる。ここで \(c\) は \(|dh|^2\) に比例し、対象とするコンパクト円環上で正の下界をもつ。Liouville 場はこの計量での \(\Phi\) の勾配の正の定数倍である。\(d\rho\) をこれに作用させると、垂直項 \(|\nabla_v\rho|^2\) は正の一様下界をもち、水平項は平方完成で
\[
 \frac{|\nabla_H\rho|^2+\eta b'\langle\nabla_H\rho,\nabla t\rangle}{1+\eta c(b'+tb'')}
 \ge -C\eta\frac{(b')^2}{b'+tb''}
\]
となる。右端の比は一様有界であり、\(\eta\) を小さくすればよい。\(|h|=r\) 上では \(\rho\le R\) の範囲で \(dt\ne0\)、\(\eta b'\to\infty\) により外向きである。従って角を丸めて Liouville domain を得る。垂直面の \(h=s\) の各ファイバーには元の \(-d^c\rho\) が制限され、各々が Liouville hypersurface をなす。角丸め部分から少し離れた共通の大きい \(\rho\) レベルを stop の境界にできる。

局所積には次の変形が使える。\(L\) の相対コンパクトな管状近傍 \(K\subset D_x^\circ\) を取り、\(h\) に沿う滑らかな自明化でその近傍を \(K\times\Delta_\delta\) と書く。\(\lambda_0=-d^c\rho\)、\(\lambda_D=\lambda_0|_{D_x^\circ}\) とする。\(L\) 上の \(\lambda_D\) の原始関数を \(K\) に台をもつ関数 \(g\) に延長する。まず \(\lambda\) に \(A\chi(p)\lambda_{\mathbb C}(s)\) を足し、次に \(\chi=1\) の領域の内部で \(\lambda_0\) を
\[
 \lambda_0+\xi(p)(\lambda_D-\lambda_0)-dg
\]
へ線形補間する。\(p\in K\)、\(s=h\)、\(\lambda_{\mathbb C}\) は円板の標準原始形式、\(0\le\chi,\xi\le1\) は \(K\) 内に台をもち \(L\) の近傍で 1、\(\operatorname{supp}\xi\cup\operatorname{supp} g\subset\{\chi=1\}^\circ\) とする。第一段階の微分の主項 \(A\chi d\lambda_{\mathbb C}\) は水平に非負、混合誤差は \(O(A\delta)\) である。第二段階では垂直二形式の変化が \(O(\delta)\)、混合ブロックは一様有界で、水平ブロックを \(A\) が支配する。従って先に \(A\) を十分大きく、次に \(\delta\) を小さく、以後 \(R,\eta,r\) を上記の順で選べば変形中もシンプレクティックである。\(\rho=R\) では変化せず、\(|h|=r\) では \(\eta b'\) の発散により外向きを保つ。後者は、\(d\lambda\) の垂直ブロックを消去した二次元水平ブロックが正の面積形式であり、原始形式の水平成分の \(\eta b'\lambda_{\mathbb C}\) 以外が有界なことからもわかる。

この変形後、\(L\) の近傍は厳密な積で、\((\lambda_D-dg)|_L=0\) である。\(h=\pm r\) の二つの stop の間の上半円と下半円にそれぞれ一端をもつ円板内の二つの対向 linking arc は、両端を各開半円内に保ち、端で径方向にして isotopy できる。\(L\) との積は exact で端が Legendrian の円筒となる。また \(|h|=r\) に沿うシンプレクティック接続はこの近傍では積である。残る照合は、この具体的な停止領域での移送・円筒が Sylvan の functor と monodromy の選択に一致すること、およびこの領域と穿孔側の完成・停止の比較である。
