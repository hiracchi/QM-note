フロンティア軌道解析
====================


イオン化エネルギーと電子親和力
--------------------------------------

原子または分子から電子1個を放出して
1価の陽イオンを生成するときに必要なエネルギーを
イオン化エネルギー(ionization potential; IP)とよぶ。
クープマンスの定理によると、IPは以下の式から得られる。

.. math::

    IP = - \epsilon_{HOMO}

一方、原子または分子から電子1個を獲得して
1価の陰イオンを生成するときに放出されるエネルギーを
電子親和力(electron affinity; EA)とよぶ。
EAは以下の式で近似される。

.. math::

    EA = - \epsilon_{LUMO}

電気陰性度
----------

原子が電子を引く尺度を電気陰性度(electronegativity)とよぶ。

Mullikenの電気陰性度は以下の式から得られる。

.. math::

    \chi_{M}^{A} = (IP + EA) /2 = | \epsilon_{HOMO} + \epsilon_{LUMO} | / 2

Paulingの電気陰性度とMullikenの電気陰性度の換算式 [ref:Shriver2001]_ は

.. math::
    
    \chi_{P} = 1.35 \sqrt{\chi_{M}} - 1.37


HSAB(hard and soft, acids and bases)理論の硬さ
----------------------------------------------

HSAB理論における硬さ :math:`\eta` は次式で得られる。

.. math::

    \eta = | \epsilon_{LUMO} - \epsilon_{HOMO} | / 2

またやわらかさ :math:`\sigma` は :math:`\eta` の逆数で得られる。

.. math::

    \sigma = \frac{1}{\eta}


Klopmanの反応性予測
-------------------

G. Klopman は半経験的分子軌道法による摂動法を用いて化学反応性を予測した [ref:Klopman1974]_。
:math:`\Delta E` は、反応初期における2つの化学種の相互作用によるエネルギー変化であり、負の値が安定化をあらわす。
:math:`|\Delta E|` が大きい(安定化が大きい)と活性化エネルギーの低下に寄与し、反応速度が大きくなる。

.. math::

    \Delta E = - \frac{q_{nucleophile} q_{electrophile}}{\varepsilon R} 
    + \frac{2 (C_{nucleophile} C_{electrophile} \beta_{nucleophile, electrophile})^{2}}{\epsilon_{HOMO (nucleophile)} - \epsilon_{LUMO (electrophile)}}


ここで
:math:`q_{nucleophile}` 、 :math:`q_{electrophile}` は求核剤、求電子剤の反応点の全電荷、
:math:`\varepsilon` は反応点局部の比誘電率、
:math:`R` は反応点間の距離、
:math:`C_{nucleophile}` 、 :math:`C_{electrophile}` は求核剤、求電子剤の分子軌道の係数、
:math:`\epsilon_{HOMO (nucleophile)}` 、 :math:`\epsilon_{LUMO (electrophile)}` は求核剤のHOMO、求電子剤のLUMOの軌道エネルギー、
:math:`\beta` は反応点の軌道間共鳴積分(Fock演算子)をあらわす。


参考文献
--------

.. [ref:Shriver2001] Shriver & Atkins (2001), p.47
.. [ref:Klopman1974] G.Klopman, Chemical Reactivity and Reaction Paths, Wiley (NewYork, 1974)
