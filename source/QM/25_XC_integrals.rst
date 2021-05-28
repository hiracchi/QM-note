交換相関項
==========


グリッド法
----------


.. math::

    \mu^{XC. \alpha}_{pq} = \int \left[ \frac{\partial f}{\partial \rho^{\alpha}} g_{p} g_{q} 
    + \left\{ 2 \frac{\partial f}{\partial \gamma^{\alpha \alpha}} + \frac{\partial f}{\partial \gamma^{\alpha \beta}} \right\} \cdot \nabla(g_{p} g_{q}) \right] dr


.. math::

    \mu^{XC, \alpha}_{pq} = \int F^{XC, \alpha}_{pq}(r) dr


.. math::

    I = \sum_{A} \int w_{A}(r) F(r) dr


.. math::

    \sum_{A}{\omega_{A} (r)} = 1

.. math::

    \omega_{A}(r) = \left\{
    \begin{array}{ll}
    1 & (r \in \Omega_{A}) \\
    0 & (r \notin \Omega_{A})
    \end{array}
    \right.

.. math::

    \mu_{AB} = \frac{r_{A} - r_{B}}{R_{AB}} \\
    r_{A} = | r - R_{A} | \\
    R_{AB} = | R_{A} - R_{B} |

.. math::

    s(\mu_{AB}) = \left\{
    \begin{array}{ll}
    1 & (-1 \leq \mu_{AB} \leq 0) \\
    0 & ( 0 <    \mu_{AB} \leq 1)
    \end{array}
    \right.

.. math::

    P_{A}(r) = \prod_{B \ne A}{s(\mu_{AB})} \\

.. math::

    p(\mu_{AB}) = \frac{3}{2} \mu_{AB} - \frac{1}{2} \mu_{AB}^{3} \\
    g_{k}(\mu_{AB}) = p(p(p(\cdots p(\mu_{AB})))) \\
    s(\mu_{AB}) = \frac{1}{2} \left[ 1 - g_{k} \right]


.. math::

    \omega_{A}(r) = \frac{P_{A}(r)}{\sum_{A} P_{A}(r)}


.. math::

    I \approx \sum_{A=1}^{N_{atom}} \sum_{i=1}^{N_{grid}} C_{i} \omega_{A} (r_{Ai}) f_{A}(r_{Ai})

