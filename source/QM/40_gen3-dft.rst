第三世代密度汎関数計算法(3G DFT)
================================

4中心積分 :math:`\langle pq | rs \rangle` を行列要素とするスーパーマトリックス :math:`\pmb{V}` を考える。
これは正定値対称行列なのでCholesky分解できる。

.. math::

    V^{ERI}_{pq,rs} = \langle pq | rs \rangle \approx \sum_{K=1}^{M}{L^{ERI}_{K,pq} L^{ERI}_{K,rs}}

得られたコレスキーベクトル :math:`\pmb{L}` を使うと
クーロン項、Fock交換項は以下のように求められる。


.. math::

    J_{pq} = \sum_{rs}{P_{rs} \langle pq | rs \rangle} \approx \sum_{rs}\sum_{I}{L_{I,pq} L_{I,rs} P_{rs}}


.. math::

    K_{pq} &= - \frac{1}{2} \sum_{rs}{P_{rs} \langle pr | qs \rangle} \approx - \frac{1}{2} \sum_{I}\sum_{i}{X_{I,pi} X_{I,qi}} 

    X_{I,pi} &= \sum_{r} {L^{ERI}_{I,pr} Q_{ri}}

    P_{rs} &= \sum_{i}{Q_{ri} Q_{si}}


.. math::

    \left| \langle pq | rs \rangle - \sum_{K=1}^{M}{L_{K,pq} L_{K,rs}} \right| \leq \delta


.. math::

    \langle pq | pq \rangle \ge \tau

