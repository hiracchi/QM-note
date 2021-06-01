============
解析方法
============

密度行列
========

.. math::

    P^{\sigma}_{pq} = 2 \sum_{i}^{N_{occ.}} C^{\sigma}_{pi} C^{\sigma *}_{qi}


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

.. math::

    \frac{C_{1} S_{12} C_{2}}{{C_{1}}^{2} + 2 C_{1}C_{2} + {C_{2}}^{2}}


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

:math:`N_{AB} > 0` なら結合軸あり、:math:`N_{AB} < 0` なら結合軸なしと判断する。


Löwdin population
-------------------

.. math::

    \bar{P}_{pp} = S^{\frac{1}{2}} P S^{\frac{1}{2}}


.. math::

    Q_{A} = \sum_{p \in A} \bar{P}_{pp}



差密度行列解析
==============

参考文献 [yamaki]_




参考文献
==============

.. [ref:yamaki] D. Yamaki, "Analysis method for comparison of two similar molecules using natural orbitals of the difference density matrix: application to substituent effects", https://doi.org/10.1080/00268976.2014.951702


