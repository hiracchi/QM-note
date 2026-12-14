=============================
電子相関
=============================


電子相関エネルギー
=============================

Hartree-Fock法では、電子間のクーロン相互作用を平均場として取り込むだけで、電子どうしが互いを避け合う運動の相関(特に異なるスピンを持った電子間の相関)は考慮されていない。

真のエネルギーとHF近似のエネルギーの差を電子相関エネルギーとよぶ。

.. math::

    E_{corr} = E_{exact} - E_{HF}

この電子相関によるエネルギーは、基底状態よりも励起状態において大きくなることがある。



静的電子相関
------------

異なる電子配置がエネルギー的に近接した際に重要となる電子相関を静的電子相関とよぶ。


動的電子相関
------------

クーロン反発によって電子が避け合う電子相関を動的電子相関とよぶ。

 
配置間相互作用(CI)法
=============================

Hartree-Fock法では、波動関数として1つのSlater行列式のみを用いる近似をしていた。
配置間相互作用法ではこの拡張として、
波動関数を複数のSlater行列式の線型結合で表現する。
Hartree-Fock波動関数 :math:`\Psi_{0}` を参照波動関数とし、
1電子励起配置として1つの占有軌道( :math:`i` )と空軌道( :math:`a` )を入れ替えた
スレーター行列式( :math:`\Psi_{i}^{a}` )を作成する。
この配置数は、1電子励起配置という最も単純な配置でさえ :math:`N_{occ.} (N_{bf} - N_{occ.})` 個になる。


完全CI行列
----------

.. math::

    \Phi_{0} = c_{0}|\Psi_{0} \rangle + \sum_{ai}{c^{i}_{a} | \Psi^{i}_{a}} \rangle + \sum_{\substack{a<b \\ i<j}}{c^{ij}_{ab} | \Psi^{ij}_{ab}} \rangle 
    + \sum_{\substack{a<b<c \\ i<j<k}}{c^{ijk}_{abc} | \Psi^{ijk}_{abc}} \rangle + \sum_{\substack{a<b<c<d \\ i<j<k<l}}{c^{ijkl}_{abcd} | \Psi^{ijkl}_{abcd}} \rangle + \cdots


.. math::

    \Phi_{0} = c_{0}|\Psi_{0} \rangle 
    + {\left( \frac{1}{1!} \right)}^{2} \sum_{ai}{c^{i}_{a} | \Psi^{i}_{a}} \rangle 
    + {\left( \frac{1}{2!} \right)}^{2} \sum_{abij}{c^{ij}_{ab} | \Psi^{ij}_{ab}} \rangle \\
    + {\left( \frac{1}{3!} \right)}^{2} \sum_{abcijk}{c^{ijk}_{abc} | \Psi^{ijk}_{abc}} \rangle
    + {\left( \frac{1}{4!} \right)}^{2} \sum_{abcd ijkl}{c^{ijkl}_{abcd} | \Psi^{ijkl}_{abcd}} \rangle + \cdots


.. math::

    \Phi_{CI} = c_{0}|\Psi_{0}
    + \sum_{i}^{occ} \sum_{a}^{vir} c_{i}^{a} \Psi_{i}^{a}
    + \sum_{i>j}^{occ} \sum_{a>b}^{vir} c_{ij}^{ab} \Psi_{ij}^{ab} \\
    + \sum_{i>j>k}^{occ} \sum_{a>b>c}^{vir} c_{ijk}^{abc} \Psi_{ijk}^{abc} \\
    + \sum_{i>j>k>l}^{occ} \sum_{a>b>c>d}^{vir} c_{ijkl}^{abcd} \Psi_{ijkl}^{abcd}
     + \cdots


.. math::

    \Phi_{0} = c_{0}|\Psi_{0} \rangle 
    + c_{s}|S \rangle 
    + c^{D}|D \rangle 
    + c^{T}|T \rangle 
    + c^{Q}|Q \rangle 
    + \cdots


:math:`|S \rangle` は1電子励起を含む項、 :math:`|D \rangle` は2電子励起を含む項をあらわす。


このとき、重要なポイントは次の通り。

- Hartree-Fock基底状態と1電子励起状態は直接混ざらない( :math:`\langle \Psi_{0}| \mathcal{H}| S\rangle = 0` )
- スピン軌道が3つ以上異なるSlater行列式間のハミルトンの行列要素はすべて0である
- CIS法の基底状態はHF法のものと等しい (CIS法で新たに求まるのは励起状態のみ)


完全CI行列は次のようになる。

.. math::

    H_{CI} = \left( 
    \begin{array}{cccccc}
    \langle \Psi_{0} | \mathcal{H} | \Psi_{0} \rangle & 0                                   & \langle \Psi_{0} | \mathcal{H} | D \rangle & 0                                   & 0                                   & \cdots \\
                                                      & \langle S | \mathcal{H} | S \rangle & \langle S | \mathcal{H} | D \rangle        & \langle S | \mathcal{H} | T \rangle & 0                                   & \cdots \\
                                                      &                                     & \langle D | \mathcal{H} | D \rangle        & \langle D | \mathcal{H} | T \rangle & \langle D | \mathcal{H} | Q \rangle & \cdots \\
                                                      &                                     &                                            & \langle T | \mathcal{H} | T \rangle & \langle T | \mathcal{H} | Q \rangle & \cdots \\
                                                      &                                     &                                            &                                     & \langle Q | \mathcal{H} | Q \rangle & \cdots \\
    \vdots                                            &                                     &                                            &                                     & \vdots \\
    \end{array}
    \right)


結合クラスター(CC)法
=============================

結合クラスター(CC)法では、参照波動関数(通常はHartree-Fock波動関数) :math:`\Psi_{0}` に、
励起演算子 :math:`\hat{T} = \hat{T}_{1} + \hat{T}_{2} + \cdots` の指数関数を作用させて波動関数をあらわす。

.. math::

    \Psi_{CC} = e^{\hat{T}} \Psi_{0}

ここで :math:`\hat{T}_{1}` 、 :math:`\hat{T}_{2}` はそれぞれ1電子励起、2電子励起の配置を生成する演算子である。
励起を途中で打ち切った配置間相互作用法とは違って、指数関数の形を用いることで解の示量性(大きさについての無矛盾性)が保証される。
しかしCC法の大きさについての無矛盾性は参照波動関数の大きさの無矛盾性に依存する。
CC法の欠点は、変分原理を用いないところである。
