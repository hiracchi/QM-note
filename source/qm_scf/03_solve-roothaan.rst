=============================
Roothaan方程式の解法
=============================

閉殻系のKohn-Sham-Roothaan方程式
================================

閉殻系のKohn-Sham-Roothaan (Hartree-Fock-Roothaan) 方程式は次の通りである。

.. math::
    :label: rks-eq

    \pmb{F} \pmb{C} = \pmb{S} \pmb{C} \pmb{\epsilon}

その行列要素は

.. math::

    F_{pq} = h_{pq} + J_{pq} + \alpha K_{pq} + \beta \mu^{XC}_{pq}

と記述できる。
:math:`\alpha` 、:math:`\beta` は係数である。
:math:`\alpha=1, \beta=0` のときHartree-Fock法、
:math:`\alpha=0, \beta=1` のとき純粋密度汎関数法であり、
:math:`\alpha\ne0, \beta\ne0` のときハイブリッド密度汎関数法となる。
1電子項 :math:`h` 、クーロン項 :math:`J` 、Fock交換項 :math:`K`、そして交換相関項 :math:`\mu^{XC}` は
それぞれ以下のとおりである。

.. math::

    h_{pq} &= \int \phi^{*}_{p}(r) \left[ -\frac{1}{2} \Delta -\sum_{A}^{N_{atom}} \frac{Z_{A}}{|r-R_{A}|}  \right] \phi_{q}(r) dr \\
    J_{pq} &= \sum_{rs} P_{rs} \langle pq|rs \rangle \\
    K_{pq} &= -\frac{1}{2} \sum_{rs} P_{rs} \langle pr|qs \rangle \\
    S_{pq} &= \int \phi^{*}_{p}(r) \phi_{q}(r)dr \\
    \mu^{XC}_{pq} &= \int \phi^{*}_{p}(r) \mu^{XC}(\rho) \phi_{q}(r)dr

また、4中心2電子積分 :math:`\langle pq|rs \rangle` および密度行列 :math:`P` は次の通りである。

.. math::

    \langle pq|rs \rangle &= \int \int \phi^{*}_{p}(r_{1}) \phi_{q}(r_{1}) \frac{1}{|r_{1} - r_{2}|} \phi^{*}_{r}(r_{2}) \phi_{s}(r_{2}) dr_{1}dr_{2} \\
    P_{pq} &= 2 \sum_{i} C^{*}_{pi} C_{qi}



基底関数の規格直交化
=============================

基底関数はふつう規格化されているが、直交化はしていないため、重なり積分 :math:`S` は単位行列にならない。
そこで :math:`S` の直交化行列 :math:`X` を求める。
:math:`S` を対角化するユニタリ行列 :math:`U` を使い、直交化行列 :math:`X` をつくる。
この直交化行列 :math:`X` は正準直交化の行列とよばれる。

.. math::

    U^{\dagger} S U = s \\
    X = U s^{-\frac{1}{2}}

:math:`s` は :math:`S` の固有値を対角要素にもつ対角行列であり、-1/2乗はその対角要素の平方根の逆数をとることを意味する。

この他にLöwdin直交化の行列(または対称直交化の行列)も知られている。
Löwdinの直交化は :math:`\sum_{p} \int \left( g'_{p} - g_{p}\right)^{2} d\pmb{r}` を最小にする変換なので、
元の関数にできるだけ近い形で直交化していることになる [ref:Carlson]_ [ref:Kashiwagi]_ 。

.. math::

    \pmb{X} = \pmb{U} \pmb{s}^{-\frac{1}{2}} \pmb{U}^{\dagger}


直交化行列 :math:`X` は以下の式を満たす。

.. math::

    X^{\dagger} S X = I


式 :eq:`rks-eq` の両辺に左から :math:`X^{\dagger}` をかける。

.. math::

    X^{\dagger} F (X X^{-1}) C = X^{\dagger} S (X X^{-1}) C \epsilon

ここで :math:`F' = X^{\dagger} F X` 、 :math:`C' = X^{-1} C` とすると 

.. math::

        F' C' = C' \epsilon

が得られる。
これで一般的な固有値問題として解くことができた。
新しい係数行列 :math:`C` は得られた :math:`C'` から :math:`C = XC'` の変換により得られる。
この係数行列 :math:`C` から密度行列を計算することで新しい全エネルギーが求められる。


.. math::

    E = \sum_{pq}P_{pq}h_{pq} 
    + \frac{1}{2} \sum_{pq} P_{pq} \left( J_{pq} + \alpha K_{pq} \right)
    + \beta E^{XC} 
    + \sum_{A}^{N_{atom}} \sum_{B>A}^{N_{atom}} \frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}


線形従属性の排除
=============================

基底関数の張る空間は線型独立でなければならない。
しかし、巨大分子系で大きな基底関数セットを用いるにつれて線形従属の問題が生じ、
Roothaan方程式の解が一意に決まらなくなる懸念が起こる。

線形従属性の簡単な排除法は、重なり積分 :math:`S` の固有値を使うことである。
重なり積分 :math:`S` の固有値が0に近い固有ベクトルは重要度が低い。
具体的には、 :math:`S` の固有値が閾値よりも小さい固有ベクトルを取り除く [ref:orb-cut]_。


自己無撞着場(self-consistent field; SCF)計算
============================================

Kohn-Sham-Roothaan方程式 (式 :eq:`rks-eq` )において、
Kohn-Sham行列 :math:`F` は 密度行列 :math:`P` を経由して LCAO係数行列 :math:`C` に依存している。
つまり、固有値問題を解くことで得られる、出力としてのLCAO係数行列 :math:`C` と
Kohn-Sham行列 :math:`F` を作る、入力としてのLCAO係数行列 :math:`C` は同じでなくてはならない。
この問題の解の公式は知られていないため、
矛盾が無いように解くために繰り返し計算する。
これを自己無撞着(SCF)計算とよぶ。

1. 分子構造、基底関数、その他計算条件を読み込む。
2. 1電子積分(コアハミルトニアン) :math:`h` と重なり積分 :math:`S` を計算する。
3. 規格直交化行列 :math:`X` を求める。
4. 密度汎関数法の場合はグリッドとその重みを生成する。
5. SCF繰り返し計算の初期値として、電子密度を作成する。LCAO係数や密度行列が与えて、それを初期値としてもよい。
6. 電子密度を元に分子積分・数値積分を行い、Kohn-Sham(またはFock)行列を作成する。
7. Kohn-Sham(またはFock)行列を規格直交化する。
8. 固有値問題を解く。
9. 直交化基底のLCAO行列を元の非直交基底に戻す。
10. LCAO行列から密度行列やエネルギー、その他物理量を計算する。
11. 収束の判定を行う。収束した場合は、繰り返し計算を終了する。収束しなかった場合は、新しい電子密度を作成して6に戻る。

.. graphviz::

    digraph scf {
        node [width = 4];

        "start" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "converged?" [shape = diamond, fillcolor = "#fff4d6", color = "#c9a227"];
        "end" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];

        "start" -> "calculate core Hamiltonian" -> "calculate and store ERIs" -> "setup density matrix"
        -> "use stored ERIs to calculate J and K" -> "calculate XC by grid-based integration" -> "construct the Kohn-Sham matrix" -> "solve FC=SCe"
        -> "converged?";
        "converged?" -> "end" [label = "yes", color = "#3c8d5a", fontcolor = "#3c8d5a"];
        "converged?" -> "setup density matrix" [label = "no", color = "#b5453a", fontcolor = "#b5453a"];
    }


SCF計算における計算量
=============================

分子積分
-----------------------------

最も計算量の多い分子積分は2電子4中心積分 :math:`\langle pq | rs \rangle` である。
:math:`p, q, r, s` はそれぞれ基底関数の総数だけ独立して回るインデックスなので、
その計算量は(カットオフなどをしない形式上) :math:`O(N_{bf}^{4})` となる。


数値積分
-----------------------------

密度汎関数法における交換相関項は、

.. math::

    \mu^{XC}_{pq} = \int g_{p}(\pmb{r}) \mu^{XC}\left[ \rho(\pmb{r}) \right] g_{q}(\pmb{r}) d\pmb{r}

で求められる。ここで 

.. math::

    \rho(\pmb{r}) = \sum_{pq} P_{pq} g_{p}(\pmb{r}) g_{q}(\pmb{r}) 

なので、グリッド点の数を :math:`N_{grid}` とすると、その計算量は :math:`O(N_{grid} N_{bf}^{2})` となる。グリッド点の数は原子数(すなわち :math:`N_{bf}` )に比例するので、形式上は :math:`O(N_{bf}^{3})` である。


行列積
-----------------------------

行列積は直交基底への変換ならびに逆変換と、密度行列の計算などに使われる。
Mulliken電荷の計算や各種収束法の選択により、行列積の利用回数はさらに増える。
一般に密行列の行列積の計算量は :math:`O(N^{3})` である。
したがって正準分子軌道計算における行列積の計算量は :math:`O(N_{bf}^{3})` となる。


対角化
-----------------------------

行列対角化は直交基底に変換されたKohn-Sham(Fock)行列の固有値問題を解く際にあらわれる。
密行列の固有値・固有ベクトルが全て必要になる。
一般的には、ハウスホルダー・QR・逆反復法が用いられるが、
対角化の計算量は :math:`O(N_{bf}^{3})` となる。


参考文献
=============================

.. [ref:orb-cut] T. Inaba, F. Sato, J. Comput. Chem., 28, p.984 (2007)
.. [ref:Carlson] B.C. Carlson, J.M. Keller, "Orthogonalization Procedures and the Localization of Wannier Functions", Phys. Rev. 105, 102 (1957); https://doi.org/10.1103/PhysRev.105.102
.. [ref:Kashiwagi] H. Kashiwagi, F. Sasaki, "A generalization of the löwdin orthogonalization", Int. J. Quant. Chem. Symp., 7, 515-520 (1973); https://doi.org/10.1002/qua.560070758



