.. raw:: latex

   \part{解析}
   % 章番号を HTML と同じく 1 から振り直す。リンク先の重複を避けるため hyperref 用の番号も分ける
   \setcounter{chapter}{0}
   \renewcommand{\theHchapter}{qmanalysis.\arabic{chapter}}

============
解析方法
============

密度行列
========

.. math::

    P^{\sigma}_{pq} = \sum_{i}^{N_{occ.}^{\sigma}} C^{\sigma}_{pi} C^{\sigma *}_{qi}


電荷密度行列
------------

.. math::

    P_{pq} = P^{\alpha}_{pq} + P^{\beta}_{pq}


スピン密度行列
--------------

.. math::

    ^{s}P_{pq} = P^{\alpha}_{pq} - P^{\beta}_{pq}



各MOごとのAOの割合
==================

2つのAO :math:`\phi_{1}, \phi_{2}` からなるMO :math:`\psi = C_{1}\phi_{1} + C_{2}\phi_{2}` において、
AO :math:`\phi_{1}` の割合(Mulliken の分割による)は次のようになる。

.. math::

    \frac{{C_{1}}^{2} + C_{1} C_{2} S_{12}}{{C_{1}}^{2} + 2 C_{1} C_{2} S_{12} + {C_{2}}^{2}}


電子数解析
===========

Mulliken population
--------------------

.. math::

    Q_{p} = \sum_{q} P_{pq} S_{pq}

原子 :math:`A` に属する電子の数 :math:`Q_{A}` (gross atomic population)は
次のように求められる。

.. math::

    Q_{A} = \sum_{p \in A} Q_{p} = \sum_{p \in A}\sum_{q} P_{pq} S_{pq}


したがって原子の正味の電荷 :math:`q_{A}` は、 :math:`Q_{A}` と原子核の電荷 :math:`Z_{A}` を用いてあらわされる。

.. math::

    q_{A} = Z_{A} - Q_{A}

- atomic bond population

.. math::

    N_{AB} = \sum_{p \in A}\sum_{q \in B} P_{pq} S_{pq}

:math:`N_{AB} > 0` なら結合性、:math:`N_{AB} < 0` なら反結合性と判断する。


Löwdin population
-------------------

.. math::

    \bar{P}_{pp} = (S^{\frac{1}{2}} P S^{\frac{1}{2}})_{pp}


.. math::

    Q_{A} = \sum_{p \in A} \bar{P}_{pp}


Merz-Kollman (MK) 電荷
----------------------

MKグリッドを生成する。
vdW半径の :math:`1.4, 1.6, 1.8, 2.0` 倍の分子表面上に 
:math:`1~5 \mathrm{grid \cdot {\mathring{ A }}^{-2}}` の密度で評価点を配置する [ref:MK]_ 。 

各評価点上の静電ポテンシャルを計算する。
そのときの計算精度は HF/6-31G* 以上が必要とされる。

評価点 :math:`i` における真のESPを :math:`V_{i}` 、
原子電荷から算出したESPを :math:`\hat{V}_{i}` とする。

.. math::

    \hat{V}_{i} = \sum_{A}^{N_{atom}} \frac{q_{A}}{r_{iA}}


真のESPと原子電荷から求めたESPの誤差 :math:`\chi_{esp}^{2}` は次のように求められる。

.. math::

    \chi_{esp}^{2} = \sum_{i}^{N_{grid}} (V_{i} - \hat{V}_{i})^{2}


求めたい電荷の総和が系全体の電荷 :math:`Q_{total}` と等しいという拘束条件のもと、
ESPの誤差が最小となる原子電荷を求めれば良い。
すなわち、Lagrangeの未定乗数法により原子電荷 :math:`\pmb{q}` を求める。

.. math::

    g(\pmb{q}) = \sum_{A}^{N_{atom}} q_{A} - Q_{total} = 0

    Z^{MK} = \chi_{esp}^{2} + \lambda g(\pmb{q})


すべての原子電荷に対して、 :math:`\frac{\partial Z}{\partial q_{A}} = 0` になれば良いから

.. math::

    \frac{\partial Z}{\partial q_{A}} = -2 \sum_{i}^{N_{grid}} \frac{(V_{i} - \hat{V}_{i})}{r_{iA}} + \lambda &= 0

    \sum_{i}^{N_{grid}} \frac{\hat{V}_{i}}{r_{iA}} + \frac{1}{2} \lambda &= \sum_{i}^{N_{grid}} \frac{V_{i}}{r_{iA}}

    \sum_{i}^{N_{grid}}\sum_{B}^{N_{atom}} \frac{q_{B}}{r_{iA} r_{iB}} + \lambda' &= \sum_{i}^{N_{grid}} \frac{V_{i}}{r_{iA}} 
    \qquad (\lambda' = \frac{1}{2} \lambda)

また :math:`\frac{\partial Z}{\partial \lambda} = 0` より

.. math::

    \frac{\partial Z}{\partial \lambda} = \sum_{A}^{N_{atom}} q_{A} - Q_{total} = 0


以上より

.. math::

    \left(
    \begin{array}{ccccc}
    \alpha_{1, 1}         & \alpha_{1, 2}         & \ldots & \alpha_{1, N_{atom}}          & 1 \\
    \alpha_{2, 1}         & \alpha_{2, 2}         & \ldots & \alpha_{2, N_{atom}}          & 1 \\
    \vdots                & \vdots                & \ddots & \vdots                        & 1 \\
    \alpha_{N_{atom}, 1}  & \alpha_{N_{atom}, 2}  & \ldots & \alpha_{N_{atom}, N_{atom}}  & 1 \\
    1                     & 1                     & \ldots & 1                             & 0 \\
    \end{array}
    \right)
    \left(
    \begin{array}{c}
    q_{1}   \\
    q_{2} \\
    \vdots  \\
    q_{N_{atom}}   \\
    \lambda' \\
    \end{array}
    \right)
    = 
    \left(
    \begin{array}{c}
    \beta_{1}      \\
    \beta_{2}      \\
    \vdots \\
    \beta_{N_{atom}}      \\
    Q_{total}      \\
    \end{array}
    \right)


.. math::

    \alpha_{A, B} &= \sum_{i}^{N_{grid}} \frac{1}{r_{iA} r_{iB}}

    \beta_{A} &= \sum_{i}^{N_{grid}} \frac{V_{i}}{r_{iA}}

の連立一次方程式を解けば良い。


CHELPG電荷
-----------

CHELPG(CHarge from Electrostatic Potentials using a Grid-based method)電荷 [ref:CHELPG]_ における
原子電荷の算出方法はMK電荷と同じであるが、評価点の選び方が異なる。
CHELPGの評価点は、原子から :math:`2.8 \mathrm{\mathring{A}}` 以内に :math:`0.3 \verb|~| 0.8 \mathrm{\mathring{A}}` 間隔の格子状に配置し、
vdW 半径内の評価点は除去する。


RESP電荷
--------

ESP評価関数 :math:`\chi_{esp}^{2}` に制限関数 :math:`\chi_{restrained}^{2}` を加える方法をRESP(Restrained ESP)電荷とよぶ [ref:RESP]_ 。

制限関数 :math:`\chi_{restrained}^{2}` は2種類提案され、調和型(harmonic form)と双曲型(hyperbolic form)がある。

調和型のかたちは以下の通り。

.. math::

    \chi_{restrained}^{2} = a \sum_{A}^{N_{atom}} (q_{A} - q_{0A})^{2}

一方、双曲型は以下の通り。

.. math::

    \chi_{restrained}^{2} = a \sum_{A}^{N_{atom}} \left[ \left\{ (q_{A} - q_{0A})^{2} + b^{2} \right\}^{1/2} - b \right]

ここで :math:`a` は制限の強さをあらわす重み、 :math:`q_{0A}` は制限の目標値(通常は0)である。

したがって、RESP電荷を求めるには、以下の関数の最小値を求めれば良い。

.. math::

    Z^{RESP} = \chi_{esp}^{2} + \chi_{restrained}^{2} + \lambda g(\pmb{q})


よって、連立一次方程式の行列要素は以下のようになる。
調和型では

.. math::

    \alpha_{A,B} &= \sum_{i}^{N_{grid}} \frac{1}{r_{iA} r_{iB}} + a \delta_{A,B}

    \beta_{A} &= \sum_{i}^{N_{grid}} \frac{V_{i}}{r_{iA}} + a q_{0A}


双曲型では

.. math::

    \alpha_{A,B} &= \sum_{i}^{N_{grid}} \frac{1}{r_{iA} r_{iB}} + \delta_{A,B} \frac{a}{2\sqrt{(q_{A} - q_{0A})^{2} + b^{2}} }

    \beta_{A} &= \sum_{i}^{N_{grid}} \frac{V_{i}}{r_{iA}} + \frac{a q_{0A}}{2\sqrt{(q_{A} - q_{0A})^{2} + b^{2}} }


ESP電荷の評価方法
-----------------

.. math::

    RRMS = \sqrt{ \frac{\sum_{i}^{N_{grid}} (V_{i} - \hat{V}_{i})^2 }{ \sum_{i}^{N_{grid}} V_{i}^{2}} }



Hirshfeld 原子電荷
-----------------------------

.. math::

    q_{A} = Z_{A} - \int d\pmb{r} \frac{\rho^{0}_{A}(\pmb{r})}{\sum_{B} \rho^{0}_{B}(\pmb{r})} \rho(\pmb{r})

ここで :math:`\rho^{0}_{A}(\pmb{r})` 単独の基底状態の原子の電子密度をあらわす。
それぞれの電子密度はgrid法で求める。


GAPT
-----------------------------

10.1021/acs.jcim.1c00165


差密度行列解析
==============

参考文献 [ref:yamaki]_




参考文献
==============

.. [ref:yamaki] D. Yamaki, "Analysis method for comparison of two similar molecules using natural orbitals of the difference density matrix: application to substituent effects", Mol. Phys., 113(3-4), 342-347 (2015); https://doi.org/10.1080/00268976.2014.951702
.. [ref:MK] U.C. Singh, P. A. Kollman; “An Approach to Computing Electrostatic Charges for Molecules”; J. Comput. Chem. 5 (1984) 129-145.
.. [ref:CHELPG] C. M. Breneman, K. B. Wiberg; “Determining Atom-Centered Monopoles from Molecular Electrostatic Potentials. The Need for High Sampling Density in Formamide Conformational Analysis”; J. Comput. Chem. 11 (1990) 361-373
.. [ref:RESP] C.I. Bayly, P. Cieplak, W.D. Cornell, P.A. Kollman, "A Well-Behaved Electrostatic Potential Based Method Using Charge Restraints for Deriving Atomic Charges: The RESP Model", J. Phys. Chem. 1993, 97, 10269-10280.

