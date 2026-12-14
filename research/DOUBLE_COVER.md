# 二重分岐を持つ三変数 chain と Serre 双対による判別候補

2026-12-15 / v0.5。幾何の定義と標識付きの定理は [主稿第8節](../papers/sections/chain.tex) と [第10節](../papers/sections/double.tex) を参照。以下は標識を忘れた場合の判定候補。独立した証明監査・下記の各引用の適用条件の照合は未完で、主稿の定理の入力にしない。体は標数0、圏は二周期である。

\(V=\{x^2 y+y^3 z+z^7=3\}\) 上の \(h=xy^2z^4,\ f=h^2\) を考える。小さい \(r>0\) に対し \(h=\pm r\) の二つの stop の圏を \(D_\pm\) とする。二つの cup が共通像を持つ性質は圏同値だけでは輸送できない。そこで右 proper 対象の Serre 関手を使う。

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

* 主稿の有限切出しで停止面の交換と非零な共通像は得られた。さらに swap の移送 \(\mu\) が、対向する二つの曲線を brane として実際に移し合うことを確かめる。標識付き定理は単に各成分のどこかの対象で像が一致すればよい。
* 穿孔側で Gammage 2010.15570v3 Proposition 3.9 と Proposition 5.8 の証明に現れる対の表示を、主稿の二片の押出しから関手とシフト込みで導く。二つの cup の比較だけに必要な完全忠実性から、全圏の同値への移行を確認する。
* \(D\) の smoothness と弱 smooth 1-CY の候補は Ganatra arXiv:1304.7312v1 Theorems 1.2, 1.3、arXiv:1912.13510v2 §6.2 Theorem 6 の証明の \(\sigma=OC^{-1}(1)\)。右 proper 部分圏へのトレースは arXiv:2104.06516v2 Proposition 14 の証明の Shklyarov ペアリング \(\langle\sigma,-\rangle\) を用いる。Weinstein の非退化性、2 周期化、摂動データの輸送による \(OC\) の自然性と \(T\) の brane lift がこのトレースを保つことまで確認する。とくに \(T\) の次数シフトを無視して不変性を仮定しない。

この適用は未完である。補題1は対の表示を使えた場合の別証明に役立つ。主稿ではこの表示を要しない。
