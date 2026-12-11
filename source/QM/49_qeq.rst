電荷平衡法
==========

電荷平衡法 (charge equilibration method; QEq法)は、
原子のエネルギーを部分電荷の関数として表現し、実験で得られたイオン化ポテンシャルや電子親和力、
原子軌道の広がりをパラメータとして用いて、簡便に原子の部分電荷を計算する方法である。
原子のエネルギーをTaylor展開する。

.. math::

    E_{A}(Q_{A}) = E_{A0} + Q_{A}\left(\frac{\partial E_{A}}{\partial Q_{A}} \right)  
    + \frac{1}{2}Q_{A}^{2}\left(\frac{\partial^{2} E_{A}}{\partial Q_{A}^{2}} \right) + \cdots

:math:`E_{A0}` は電荷が無いときの原子 :math:`A` のエネルギーをあらわす。
これを第3項までで近似し、:math:`Q_{A}=1, -1` を代入すると次の2式が得られる。

.. math::

    E_{A}(+1) = E_{A0} + \left( \frac{\partial E_{A}}{\partial Q_{A}}  \right) + \frac{1}{2}\left( \frac{\partial^{2} E_{A}}{\partial Q_{A}^{2}} \right) \\
    E_{A}(-1) = E_{A0} - \left( \frac{\partial E_{A}}{\partial Q_{A}}  \right) + \frac{1}{2}\left( \frac{\partial^{2} E_{A}}{\partial Q_{A}^{2}} \right)

連立して解くと

.. math::

    \left( \frac{\partial E_{A}}{\partial Q_{A}}  \right) 
    = \frac{1}{2} \left[\left\{ E_{A}(+1) - E_{A0} \right\} + \left\{ E_{A0} - E_{A}(-1) \right\} \right] 
    = \frac{1}{2} (IP + EA) = \chi_{A}^{0}

.. math::

    \left( \frac{\partial^{2} E_{A}}{\partial Q_{A}^{2}} \right) 
    = \left\{ E_{A}(+1) - E_{A0} \right\} - \left\{ E_{A0} - E_{A}(-1) \right\} 
    = IP - EA = J_{AA}^{0}

.. math::

    E_{A}(+1) - E_{A0} = IP \\
    E_{A0} - E_{A}(-1) = EA

ここで :math:`IP` はイオン化ポテンシャル、 :math:`EA` は電子親和力である。
また、 :math:`\frac{1}{2} (IP + EA)` はMullikenの電気陰性度 :math:`\chi_{A}^{0}` 、
:math:`IP-EA` はハードネス :math:`J_{AA}^{0}` である。

原子数 :math:`N` の分子のエネルギー :math:`E` を、原子のエネルギーと原子間のクーロンエネルギーの相互作用の和で近似する。

.. math::

    E(Q_{1} \cdots Q_{N}) = \sum_{A} (E_{A0} + \chi_{A}^{0}Q_{A} + \frac{1}{2}Q_{A}^{2}J_{AA}^{0}) + \sum_{A<B}{Q_{A} Q_{B} J_{AB}}

:math:`J_{AB}` は原子A, B間のクーロン積分である。これを書き直して

.. math::

    E(Q_{1} \cdots Q_{N}) = \sum_{A} (E_{A0} + \chi_{A}^{0}Q_{A} ) + \frac{1}{2}\sum_{A,B}{Q_{A} Q_{B} J_{AB}}


参考文献
--------

- A.K.Rappe, W.A.Goddard III, J. Phys. Chem., 95, 3358-3363 (1991).
- 柏木研, 96 住田豊洲

