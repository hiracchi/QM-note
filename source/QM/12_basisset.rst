基底関数
========

Slater型
--------

.. math::

    S_{nlm}(r, \theta, \phi) = \frac{(2\zeta)^{n+1/2}}{[(2n)!]^{1/2}} r^{n-1} e^{-\zeta r} Y^{m}_{r}(\theta, \phi)

.. math::

    \varphi(r; \zeta, n, R) = N (x-R_{x})^{n_{x}} (y-R_{y})^{n_{y}} (z-R_{z})^{n_{z}} exp[-\zeta (r - R)]


Gauss型
-------

.. math::

    G_{nlm}(r, \theta, \phi) = N_{n} r^{n-1} e^{-\alpha r^{2}} Y^{m}_{r}(\theta, \phi)

.. math::

    \varphi(r; \zeta, n, R) = N (x-R_{x})^{n_{x}} (y-R_{y})^{n_{y}} (z-R_{z})^{n_{z}} exp[-\zeta (r - R)^{2}]

:math:`N` は規格化定数である。
:math:`n_{x}` 、 :math:`n_{y}` 、 :math:`n_{z}` は軌道角運動量の方位量子数に相当し、それぞれ0以上の自然数をとる。
これら3つの数の和は :math:`0, 1, 2, \cdots` はそれぞれ :math:`s, p, d, \cdots` に対応する。


縮約基底関数
------------

.. math::

    \phi(r) = \sum_{i=1}^{N}d_{i} \exp(-\alpha_{i} r^{2})



