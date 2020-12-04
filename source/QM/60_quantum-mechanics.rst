量子力学の基礎
==============

古典力学から量子力学へ
----------------------

要請1
^^^^^

粒子系の状態を波動関数$\Psi$であらわす。これは粒子の座標$\boldsymbol{r}$と時刻$t$を変数にもつ。

.. math::

    \Psi = \Psi(\boldsymbol{r}, t)


- 波動関数 :math:`\Psi` は、定義域内で一価、連続、有限である。
- 波動関数 :mathL`\Psi` には、粒子系に関するすべての情報が含まれる。
- 波動関数 :math:`\Psi` は、直接観察することはできないが、:math:`|\Psi|^{2} d^{3}r` は、粒子が位置$r$近傍の微小体積 :math:`d^{3}r` に存在する確率を与える。


要請2
^^^^^

古典力学における運動量 :math:`\boldsymbol{p}` を微分演算子 :math:`\hat{\boldsymbol{p}}` (演算子として区別するためhatを付ける)で置き換える。
すなわち、 :math:`\boldsymbol{p} = m\boldsymbol{v}` を :math:`\hat{\boldsymbol{p}} = - i\hbar\nabla` と置き換える。

ここで、 :math:`\hbar := \frac{h}{2\pi}` は、換算Plank定数(またはDrac定数)である。

古典力学において、質量 :math:`m` の運動エネルギー :math:`K` は、座標 :math:`\boldsymbol{r}` 、速度 :math:`\boldsymbol{v}` 、運動量 :math:`\boldsymbol{p}` であらわすと次のようになる。

.. math::

    K = \frac{m\boldsymbol{v}^{2}}{2} = \frac{(m\boldsymbol{v})^{2}}{2m} = \frac{\boldsymbol{p}^{2}}{2m}


量子力学における対応する運動量演算子 :math:`\hat{K}` は、次のように書き換えられる。


.. math::

    \hat{K} = \frac{(-i\hbar\nabla)^{2}}{2m} = -\frac{\hbar}{2m}\nabla^{2}



一方、位置エネルギー(ポテンシャル)には運動量が含まれない。
したがって、古典力学における位置エネルギー :math:`U(\boldsymbol{r})` は、そのまま量子力学における位置ポテンシャル演算子 :math:`\hat{U}(\boldsymbol{r})` に対応する。

.. math::

    \hat{U} = U(\boldsymbol{r})


運動エネルギーと位置エネルギーの和は、全エネルギーとよばれる。
これをHamilton関数$H$であらわす。
古典力学では、

.. math::

    H(\boldsymbol{p}, \boldsymbol{r}) = \frac{\boldsymbol{p}^{2}}{2m} + U(\boldsymbol{r})


となる。一方、量子力学では、

.. math::

    \hat{H} = -\frac{\hbar^{2}}{2m} \nabla^{2} + U(\boldsymbol{r})


となる。


Schrödinger方程式
-----------------

時間を含むSchrödinger方程式は、次の通りである。

.. math::
    :label: Schrodinger-eq 

    i\hbar\frac{\partial}{\partial t}\Phi = \hat{\boldsymbol{H}}\Phi


全波動関数 :math:`\Phi(\boldsymbol{r}, \boldsymbol{R}; t)` は、電子の座標 :math:`\boldsymbol{r}` 、原子核の座標 :math:`\boldsymbol{R}` 、時刻 :math:`t` に依存する。
Hamilton演算子(Hamiltonian) :math:`\hat{\boldsymbol{H}}` は、外場がない場合、次のように表される。

.. math::

    \hat{\boldsymbol{H}} = &-\sum_{A}^{N_{atom}}{\frac{\hbar^{2}}{2M_{A}} \Delta(\boldsymbol{R}_{A})} 
                            -\sum_{i}^{N_{elec}}{\frac{\hbar^{2}}{2m} \Delta(\boldsymbol{r}_{i})}  \\
                           &-\sum_{i}^{N_{elec}}\sum_{A}^{N_{atom}}{\frac{Z_{A} e^{2}}{|\boldsymbol{r}_{i} - \boldsymbol{R}_{A}|}}
                            -\sum_{i}^{N_{elec}}\sum_{j>i}^{N_{elec}}{\frac{e^{2}}{|\boldsymbol{r}_{i} - \boldsymbol{r}_{j}|}}
                            -\sum_{A}^{N_{atom}}\sum_{B>A}^{N_{atom}}{\frac{Z_{A}Z_{B} e^{2}}{|\boldsymbol{R}_{A} - \boldsymbol{R}_{B}|}}


ここで、:math:`N_{atom}` 、:math:`N_{elec}` はそれぞれ原子核、電子の総数をあらわす。
:math:`M_{A}` 、:math:`Z_{A}` 、 :math:`\boldsymbol{R}_{A}` はそれぞれ原子核 :math:`A` の質量、電荷、座標であり、同様に :math:`m` 、:math:`e` 、:math:`\boldsymbol{r}_{i}` は電子 :math:`i` の質量、電荷(電気素量)、座標である。


Hamilton演算子の第1項、第2項は運動エネルギーをあわらしており、順に全原子核の運動エネルギー、全電子の運動エネルギーの項である。
Hamilton演算子の第3項以降はクーロン相互作用であり、順に電子と原子核のクーロン引力、電子間のクーロン斥力、原子核間のクーロン斥力をあらわしている。


時間に依存しないSchrödinger方程式
----------------------------------

Hamilton演算子の各項は、時間に依存しないため、全波動関数 :math:`\Phi(\boldsymbol{r}, \boldsymbol{R}; t)` は次のように変数分離した形で取り扱うことができる。

.. math::

    \Phi(\boldsymbol{r}, \boldsymbol{R}; t) = \Psi(\boldsymbol{r}, \boldsymbol{R}) f(t)

これを :eq:`Schrodinger-eq` に代入すると

.. math::

    \hat{\boldsymbol{H}} \Psi(\boldsymbol{r}, \boldsymbol{R}) f(t) = i\hbar\frac{\partial}{\partial t} \Psi(\boldsymbol{r}, \boldsymbol{R}) f(t)


演算に関与しない部分(左辺は時間に依存する関数 :math:`f(t)` 、左辺は座標に依存する関数 :math:`\Psi(\boldsymbol{r}, \boldsymbol{R})` )はくくり出すことができる。


.. math::

    f(t) \hat{\boldsymbol{H}} \Psi(\boldsymbol{r}, \boldsymbol{R})  = i\hbar\Psi(\boldsymbol{r}, \boldsymbol{R}) \frac{\partial}{\partial t} f(t) 


両辺を :math:`\Psi(\boldsymbol{r}, \boldsymbol{R}) f(t)` で割ると

.. math::
    :label: time-independent Schrödinger equation 4

    \frac{1}{\Psi(\boldsymbol{r}, \boldsymbol{R})} \hat{\boldsymbol{H}} \Psi(\boldsymbol{r}, \boldsymbol{R}) = \frac{i\hbar}{f(t)} \frac{\partial}{\partial t} f(t) 


となり、左辺は座標 :math:`\boldsymbol{r}, \boldsymbol{R}` だけが含まれ、右辺は時刻 :math:`t` だけが含まれる。

時間 :math:`t` に依存しない(定常状態)の場合、右辺は定数になる。これを定数 :math:`E` と置くと、


.. math::

    \frac{1}{\Psi(\boldsymbol{r}, \boldsymbol{R})} \hat{\boldsymbol{H}} \Psi(\boldsymbol{r}, \boldsymbol{R}) = E 


両辺に :math:`\Psi(\boldsymbol{r}, \boldsymbol{R})` をかけると

.. math::

    \hat{\boldsymbol{H}} \Psi(\boldsymbol{r}, \boldsymbol{R}) = E \Psi(\boldsymbol{r}, \boldsymbol{R})


となり、時間に依存しないSchrödinger方程式が得られる。

同様に、:eq:`time-independent Schrödinger equation 4` において、 :math:`\boldsymbol{r}, \boldsymbol{R}` が一定であれば左辺は定数になる。これを定数 :math:`E` とすると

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

以上から、波動関数 :math:`\Phi(\boldsymbol{r}, \boldsymbol{R}; t)` は次のようにあらわすことができる。

.. math::

    \Phi(\boldsymbol{r}, \boldsymbol{R}; t) = \Psi(\boldsymbol{r}, \boldsymbol{R}) e^{-i(E/\hbar)t}




参考文献
--------

- 類家正稔, "詳解 量子化学の基礎", 東京電機大学出版局 (2012).
