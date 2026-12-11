=====================
量子力学の基礎
=====================

古典力学から量子力学へ
======================

要請1
-----


粒子系の状態を波動関数 :math:`\Psi` であらわす。これは粒子の座標 :math:`\pmb{r}` と時刻 :math:`t` を変数にもつ。

.. math::

    \Psi = \Psi(\pmb{r}, t)


- 波動関数 :math:`\Psi` は、定義域内で一価、連続、有限である。
- 波動関数 :math:`\Psi` には、粒子系に関するすべての情報が含まれる。
- 波動関数 :math:`\Psi` は、直接観察することはできないが、:math:`|\Psi|^{2} d^{3}\pmb{r}` は、粒子が位置 :math:`\pmb{r}` 近傍の微小体積 :math:`d^{3}\pmb{r}` に存在する確率を与える。


要請2
-----


古典力学における運動量 :math:`\pmb{p}` を微分演算子 :math:`\hat{\pmb{p}}` (演算子として区別するためhatを付ける)で置き換える。
すなわち、 :math:`\pmb{p} = m\pmb{v}` を :math:`\hat{\pmb{p}} = - i\hbar\nabla` と置き換える。

ここで、 :math:`\hbar := \frac{h}{2\pi}` は、換算Planck定数(またはDirac定数)である。

古典力学において、質量 :math:`m` の運動エネルギー :math:`K` は、座標 :math:`\pmb{r}` 、速度 :math:`\pmb{v}` 、運動量 :math:`\pmb{p}` であらわすと次のようになる。

.. math::

    K = \frac{m\pmb{v}^{2}}{2} = \frac{(m\pmb{v})^{2}}{2m} = \frac{\pmb{p}^{2}}{2m}


量子力学における対応する運動量演算子 :math:`\hat{K}` は、次のように書き換えられる。


.. math::

    \hat{K} = \frac{(-i\hbar\nabla)^{2}}{2m} = -\frac{\hbar}{2m}\nabla^{2}



一方、位置エネルギー(ポテンシャル)には運動量が含まれない。
したがって、古典力学における位置エネルギー :math:`U(\pmb{r})` は、そのまま量子力学における位置ポテンシャル演算子 :math:`\hat{U}(\pmb{r})` に対応する。

.. math::

    \hat{U} = U(\pmb{r})


運動エネルギーと位置エネルギーの和は、全エネルギーとよばれる。
これをHamilton関数 :math:`H` であらわす。
古典力学では、

.. math::

    H(\pmb{p}, \pmb{r}) = \frac{\pmb{p}^{2}}{2m} + U(\pmb{r})


となる。一方、量子力学では、

.. math::

    \hat{H} = -\frac{\hbar^{2}}{2m} \nabla^{2} + U(\pmb{r})


となる。


Schrödinger方程式
=====================

時間を含むSchrödinger方程式は、次の通りである。

.. math::
    :label: Schrodinger-eq 

    i\hbar\frac{\partial}{\partial t}\Phi = \hat{\pmb{H}}\Phi


全波動関数 :math:`\Phi(\pmb{r}, \pmb{R}; t)` は、電子の座標 :math:`\pmb{r}` 、原子核の座標 :math:`\pmb{R}` 、時刻 :math:`t` に依存する。
Hamilton演算子(Hamiltonian) :math:`\hat{\pmb{H}}` は、外場がない場合、次のように表される。

.. math::

    \hat{\pmb{H}} = &-\sum_{A}^{N_{atom}}{\frac{\hbar^{2}}{2M_{A}} \Delta(\pmb{R}_{A})} 
                            -\sum_{i}^{N_{elec}}{\frac{\hbar^{2}}{2m} \Delta(\pmb{r}_{i})}  \\
                           &-\sum_{i}^{N_{elec}}\sum_{A}^{N_{atom}}{\frac{Z_{A} e^{2}}{|\pmb{r}_{i} - \pmb{R}_{A}|}}
                            -\sum_{i}^{N_{elec}}\sum_{j>i}^{N_{elec}}{\frac{e^{2}}{|\pmb{r}_{i} - \pmb{r}_{j}|}}
                            -\sum_{A}^{N_{atom}}\sum_{B>A}^{N_{atom}}{\frac{Z_{A}Z_{B} e^{2}}{|\pmb{R}_{A} - \pmb{R}_{B}|}}


ここで、:math:`N_{atom}` 、:math:`N_{elec}` はそれぞれ原子核、電子の総数をあらわす。
:math:`M_{A}` 、:math:`Z_{A}` 、 :math:`\pmb{R}_{A}` はそれぞれ原子核 :math:`A` の質量、電荷、座標であり、同様に :math:`m` 、:math:`e` 、:math:`\pmb{r}_{i}` は電子 :math:`i` の質量、電荷(電気素量)、座標である。


Hamilton演算子の第1項、第2項は運動エネルギーをあわらしており、順に全原子核の運動エネルギー、全電子の運動エネルギーの項である。
Hamilton演算子の第3項以降はクーロン相互作用であり、順に電子と原子核のクーロン引力、電子間のクーロン斥力、原子核間のクーロン斥力をあらわしている。


時間に依存しないSchrödinger方程式
=================================

Hamilton演算子の各項は、時間に依存しないため、全波動関数 :math:`\Phi(\pmb{r}, \pmb{R}; t)` は次のように変数分離した形で取り扱うことができる。

.. math::

    \Phi(\pmb{r}, \pmb{R}; t) = \Psi(\pmb{r}, \pmb{R}) f(t)

これを :eq:`Schrodinger-eq` に代入すると

.. math::

    \hat{\pmb{H}} \Psi(\pmb{r}, \pmb{R}) f(t) = i\hbar\frac{\partial}{\partial t} \Psi(\pmb{r}, \pmb{R}) f(t)


演算に関与しない部分(左辺は時間に依存する関数 :math:`f(t)` 、左辺は座標に依存する関数 :math:`\Psi(\pmb{r}, \pmb{R})` )はくくり出すことができる。


.. math::

    f(t) \hat{\pmb{H}} \Psi(\pmb{r}, \pmb{R})  = i\hbar\Psi(\pmb{r}, \pmb{R}) \frac{\partial}{\partial t} f(t) 


両辺を :math:`\Psi(\pmb{r}, \pmb{R}) f(t)` で割ると

.. math::
    :label: time-independent Schrödinger equation 4

    \frac{1}{\Psi(\pmb{r}, \pmb{R})} \hat{\pmb{H}} \Psi(\pmb{r}, \pmb{R}) = \frac{i\hbar}{f(t)} \frac{\partial}{\partial t} f(t) 


となり、左辺は座標 :math:`\pmb{r}, \pmb{R}` だけが含まれ、右辺は時刻 :math:`t` だけが含まれる。

時間 :math:`t` に依存しない(定常状態)の場合、右辺は定数になる。これを定数 :math:`E` と置くと、


.. math::

    \frac{1}{\Psi(\pmb{r}, \pmb{R})} \hat{\pmb{H}} \Psi(\pmb{r}, \pmb{R}) = E 


両辺に :math:`\Psi(\pmb{r}, \pmb{R})` をかけると

.. math::

    \hat{\pmb{H}} \Psi(\pmb{r}, \pmb{R}) = E \Psi(\pmb{r}, \pmb{R})


となり、時間に依存しないSchrödinger方程式が得られる。

同様に、:eq:`time-independent Schrödinger equation 4` において、 :math:`\pmb{r}, \pmb{R}` が一定であれば左辺は定数になる。これを定数 :math:`E` とすると

.. math::
    :label: time-independent Schrödinger equation

    \frac{i\hbar}{f(t)} \frac{\partial}{\partial t} f(t) = E


となる。
両辺に :math:`f(t)` をかけると

.. math::

    \frac{\partial}{\partial t} f(t) = E f(t)

が得られる。なお、 :math:`f(t) = f(0) e^{-i(E/h)t}` はこの方程式を満たす。実際に代入してみると

.. math::

    i\hbar \frac{\partial}{\partial t} (f(0) e^{-i(E/\hbar)t}) = i\hbar \frac{-iE}{\hbar} f(0) e^{-i(E/\hbar)t} = E f(0) e^{-i(E/\hbar)t} = E f(t)

となり、:math:`f(t) = f(0) e^{-i(E/h)t}` は :eq:`time-independent Schrödinger equation` を満たすことがわかる。

以上から、波動関数 :math:`\Phi(\pmb{r}, \pmb{R}; t)` は次のようにあらわすことができる。

.. math::

    \Phi(\pmb{r}, \pmb{R}; t) = \Psi(\pmb{r}, \pmb{R}) e^{-i(E/\hbar)t}




参考文献
=====================


- 類家正稔, "詳解 量子化学の基礎", 東京電機大学出版局 (2012).
