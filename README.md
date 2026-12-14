# catres-ai — 特異点の関手的ミラー対称性

2026-12-15 / v0.9。公開研究プロジェクト。高次元の幾何的充填、一般の HMS、解消・変形の自然性は未証明。

**最初に [研究方針](00_research_plan.md) を読む。** 次に [AGENTS.md](AGENTS.md) と [優先課題](research/TASKS.md)。Cloud再開指示は [CLOUD_CODEX.md](CLOUD_CODEX.md)。正本はmain。

**最優先は研究全体の数学的価値の最大化。** 以下のR/H/FとR0は野心的な出発点であり、固定目標ではない。数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性を総合し、研究の進展・障害・反例・先行研究・より有望な着想に応じて、目標そのもの・優先順位・方法を柔軟に変更する。変更理由と元の問題の解決済み／未解決部分を整理し、有効な成果を保持する。具体的な運用は研究方針第0節とAGENTSの冒頭に従う。

## 現在の出発点として何を解くか

境界を除いた圏から、境界を埋めた特異点の圏を高次積と関手まで復元する。その一般原理で、**任意変数の非退化invertible多項式についてLekili–Uedaの整数次数付きMilnor HMS予想を解き、圏的解消・stop除去・変形との自然性へ進む。**

## [主原稿](papers/catres-ai.tex) の結果と未解決点

* [分岐円板](papers/sections/ramification.tex) では一周の自然変換が零でも、充填によって固有性が変わる。Gammage 2010.15570v3 の予想4.21の記載された式と補題4.22の第一主張への反例を示し、巡回高次積と多項式曲率を分類した。
* [球面随伴](papers/sections/extension.tex) では cup の厚閉包と cap 核は両側直交し、[円環](papers/sections/gluing.tex) では両者が生成しない。全圏を商圏からの関手 J で復元する定理と、その逆構成を与えた。
* [任意次元の代数側](papers/sections/descent.tex) で次数付き導来零点の順像図式を証明し、[二変数](papers/sections/seams.tex) の両側の cup と stop 除去を整数次数込みで比較した。二変数の全圏の HMS には Habermann の先行結果がある。
* [巡回型の剛性](papers/sections/rigidity.tex) では、商が滑らかで連結なアフィン多様体の二周期完全圏のとき、全圏が滑らかな場合を分類した。商は曲線に限られ、J は相異なる欠点での Laurent 展開になる。逆に根スタックで全て実現する。滑らかで固有な定数係数圏を入れると同じ点での複数の接着は両側直交する例外対象で分類される。一般の Verdier 局所化に沿う引戻しについても、元の図式だけで滑らかさを判定できる。
* [高次元の消滅条件](papers/sections/chain.tex) と [三変数 chain](papers/sections/double.tex) では、一周項が消えるのに二つの cup の像の交わりが変わることを指定した有限領域で示した。さらに [標識を忘れた非同値](research/DOUBLE_COVER.md) を証明した。充填側に現れる種数6の交叉形式を、穿孔側の自由対象との Euler 数が排除する。全体の積と J は未解決。
* [固有な巡回充填の復元](papers/sections/automatic.tex) では商の生成対象の自己射環から全ての非零接着関手を復元する。商が滑らかで固有な充填が一つあれば、全ての滑らかな巡回拡張が点の部分集合と根の次数で決まる。商の同値の持上げと部分集合への局所化も示した。
* [有限モノドロミー](papers/sections/inertia.tex) のある係数圏を商に置くと、接着の分岐指数は両側直交する例外対象の慣性軌道の長さで決まる。各欠点での厚生成が固有性に対応する。
* [任意の分岐次数](papers/sections/ends.tex) での判別は、二つだけ stop を残す商から元の右固有部分に関係式を持ち上げて示す。適用範囲は x^a y+y^b z+z^c で a が b+1 と c+1 を割る場合。充填領域のホモトピー型と交叉形式の計算にはこの整除条件は不要。

E12、四次、トーラス臨界値の分割、対角12型は独立した試験として保持する。

一般再構成の障害と着手方法は [再構成ノート](research/RECONSTRUCTION.md)、原ノートの有用な幾何は [E12・四次ノート](research/NOTES.md)、既知範囲は [一次資料](research/SOURCES.md)。privateの別repo `catres` の成果を入力にしていない。

## 再現と確認

Python 3.10以上の標準ライブラリで `make check`、従来の表は `make packets`。日本語LuaLaTeX・latexmk・BibTeXで `make paper` を実行すると `build/catres-ai.pdf` とSyncTeXを生成する。PDF・中間物・キャッシュは追跡しない。

[検証状態](research/VALIDATION.md)に証明点検・計算・組版・未実施事項を分けて記す。原稿は研究中であり、独立査読と先取性の確認は未了。main保存とCloud環境の作成・タスク起動は別の操作である。
