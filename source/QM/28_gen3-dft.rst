第三世代密度汎関数計算法(3G DFT)
================================


.. math::

    V^{ERI}_{pq,rs} = \langle pq | rs \rangle \approx \sum_{K=1}^{M}{L^{ERI}_{K,pq} L^{ERI}_{K,rs}}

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

