.. raw:: latex

   \part{さまざまな計算手法}
   % 章番号を HTML と同じく 1 から振り直す。リンク先の重複を避けるため hyperref 用の番号も分ける
   \setcounter{chapter}{0}
   \renewcommand{\theHchapter}{qmmethods.\arabic{chapter}}

=============================
QM/MM法
=============================


QM/MM法の概略
=============================

巨大系の正準分子軌道計算は非常に達成が困難である。
QM/MM (quantum mechanical / molecular mechanical) 法は、
高精度な量子化学計算結果が必要な計算領域(QM)と、古典的な分子力場による取扱い(MM)の領域に分割することで、
計算コストの高い量子化学計算の負荷を減らす計算方法である。

全系のハミルトニアンを量子系および古典系のエネルギーと、それらの相互作用の和であらわす。

.. math::

    \pmb{H}^{QM/MM} = \pmb{H}^{QM} + \pmb{H}^{MM} + \pmb{H}^{QM-MM} 

ここで :math:`\pmb{H}^{QM}` は量子系のハミルトニアン、
:math:`\pmb{H}^{MM}` は古典系のハミルトニアン、
そして :math:`\pmb{H}^{QM-MM}` が量子系と古典系の相互作用をあらわすハミルトニアンである。


量子系と古典系の相互作用ハミルトニアン :math:`\pmb{H}^{QM-MM}` の代表的な形は以下の通りである [ref:Field]_ 。

.. math::

    \pmb{H}^{QM-MM} = -\sum_{i \in QM} \sum_{B \in MM} \frac{q_{B}}{r_{iB}} 
    + \sum_{A \in QM} \sum_{B \in MM} \frac{Z_{A} q_{B}}{R_{AB}} 
    + \sum_{A \in QM} \sum_{B \in MM} \left\{ \frac{a_{AB}}{R_{AB}^{12}} - \frac{b_{AB}}{R_{AB}^{6}} \right\}

ここで :math:`i, A, B` はそれぞれQM領域の電子、原子核、MM領域の原子核(点電荷)のインデックスである。
第1項はQM領域にある電子とMM領域の原子とのクーロン相互作用、
第2項はQM領域にある原子とMM領域の原子とのクーロン相互作用をあらわす。
第3項はQM領域にある原子とMM領域の原子との斥力およびvan der Waals力をあらわし、
ここではLennard-Jones型ポテンシャルで記述している。
:math:`a, b` は経験的パラメータである。


ONIOM法
=============================

ONIOM (our own n-layered integrated MO and MM) 法は、
Morokumaらが開発したQM/MM法の発展形である [ref:Svensson]_ 。



参考文献
=============================

.. [ref:Field] M.J. Field, P.A. Bash, M. Karplus, "A combined quantum mechanical and molecular mechanical potential for molecular dynamics simulations", J. Comput. Chem., 11(6), 700-733 (1990); https://doi.org/10.1002/jcc.540110605
.. [ref:Svensson] M. Svensson, S. Humbel, R.D.J. Froese, T. Matsubara, S. Sieber, K. Morokuma, "ONIOM:  A Multilayered Integrated MO + MM Method for Geometry Optimizations and Single Point Energy Predictions. A Test for Diels−Alder Reactions and Pt(P(t-Bu)3)2 + H2 Oxidative Addition", J. Phys. Chem., 100, 19357–19363 (1996); https://doi.org/10.1021/jp962071j
