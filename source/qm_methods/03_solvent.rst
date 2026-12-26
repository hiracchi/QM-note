=============================
溶媒効果
=============================

基礎方程式
=============================

Poisson方程式
-----------------------------

与えられた電荷分布 :math:`\rho` のとき、
静電ポテンシャル :math:`\phi` は次のPoisson方程式を満たす。

.. math::

    \Delta \phi = - \frac{\rho}{\epsilon_{0}}


手法
=============================

Polarizable Continuum Model (PCM) [ref:PCM_review]_
---------------------------------------------------

分極連続体モデル(polarizable continuum model; PCM)は、溶質を原子を中心とする重なり合った球の集まりでできた空孔(cavity)の中に置き、
溶媒を誘電率で特徴づけられる連続誘電体として扱う方法である。
溶質の電荷分布によって空孔表面に誘起される分極電荷を求め、その静電ポテンシャルを溶質のハミルトニアンに加えて自己無撞着に解く(自己無撞着反応場; SCRF)。
積分方程式の形式を用いた IEF-PCM (integral equation formalism PCM) が広く用いられている。


SMD [ref:SMD]_
-----------------------------

SMD は Truhlar らによる溶媒和モデルで、IEF-PCM による静電的な寄与に、
空孔の形成・分散相互作用・溶媒構造の変化などの非静電的な寄与(原子ごとの表面張力に基づく項)を加えたものである。
溶媒和自由エネルギーを求める目的でよく用いられる。



参考文献
===================

.. [ref:PCM_review] J. Tomasi, B. Mennucci, and R. Cammi, “Quantum mechanical continuum solvation models,” Chem. Rev., 105 (2005) 2999-3093. DOI: 10.1021/cr9904009
.. [ref:SMD] A.V. Marenich, C.J. Cramer, D.G. Truhlar, "Universal Solvation Model Based on Solute Electron Density and on a Continuum Model of the Solvent Defined by the Bulk Dielectric Constant and Atomic Surface Tensions", J. Phys. Chem. B, 113(18), 6378-6396 (2009); https://doi.org/10.1021/jp810292n
