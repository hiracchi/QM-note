=============================
数学公式
=============================


Taylor級数
=============================


.. math::

    f(x) = f(a) + f^{'}(a)(x-a) + \frac{1}{2!} f^{''}(a)(x-a)^{2} + \cdots + \frac{1}{(n-1)!} f^{(n-1)}(a)(x-a)^{n-1}


特に :math:`a = 0` のとき、Maclaurin級数とよばれる。

.. math::

    f(x) = f(0) + f^{'}(0)x + \frac{1}{2!} f^{''}(0)x^{2} + \cdots + \frac{1}{(n-1)!} f^{(n-1)}(0)x^{n-1}


よく出現する級数
-----------------------------

.. math::

    e^{x} = 1 + x + \frac{x^{2}}{2!} + \frac{x^{3}}{3!} + \cdots 
    \qquad -\infty < x < \infty


交換子
=============================

演算子 :math:`A, B` に対し、次のような操作をする括弧を交換子、あるいは :math:`A` と :math:`B` の交換関係とよぶ。

.. math::

    [A, B] = AB - BA


今、:math:`x, P` を演算子、 :math:`A` は :math:`x` および :math:`P` の関数とする。
また、:math:`x` と :math:`P` の間に次の関係があるとする。

.. math::
    :label: commutator_alpha

    [x, P] = \alpha \qquad ただし \alpha \neq 0


このとき、Aの微分は次のようにあらわすことができる。

.. math::

    \frac{\partial}{\partial x}A &= - \frac{1}{\alpha}[P, A] \\
    \frac{\partial}{\partial P}A &=   \frac{1}{\alpha}[x, A]


上記の関係式は次のように確認できる。例えば :math:`A = x^{m}P^{n}` の場合、

.. math::

    [P, A] = [p, x^{m}P^{n}] = Px^{m}P^{n} - x^{m}P^{n}P = Pxx^{m-1}P^{n} - x^{m}P^{n+1}

:eq:`commutator_alpha` より、 :math:`Px = xP - \alpha` なので

.. math::

    [P, A] &= (xP - \alpha)x^{m-1} P^{n} - x^{m}P^{n+1} \\
           &= xPx^{m-1} P^{n} - \alpha x^{m-1} P^{n} - x^{m}P^{n+1}

上記の操作は、第1項に注目すると :math:`Px^{m}` から :math:`xP^{m-1}` へと、 :math:`P` の後ろから前へ :math:`x` を移動させると、
その度に :math:`- \alpha x^{m-1} P^{n}` が現れることを意味する。したがって、この操作を :math:`m` 回行うと、

.. math::

    [P, A] &= x^{m}PP^{n} - m (\alpha x^{m-1} P^{n}) - x^{m}P^{n+1} \\
           &= - m \alpha x^{m-1} P^{n}

したがって、

.. math::

    -\frac{1}{\alpha}[P, A] = mx^{m-1} P^{n}

この形は、 :math:`A = x^{m}P^{n}` を :math:`x` で偏微分した形( :math:`\frac{\partial}{\partial x}A` )と同じである。


:math:`x, P` が3次元ベクトルの場合は次のようになる。

.. math::

    [x_{i}, P_{j}] = \alpha \delta_{i,j} \\
    \frac{\partial}{\partial x_{i}}A = - \frac{1}{\alpha}[P_{i}, A] \\
    \frac{\partial}{\partial P_{i}}A =  \frac{1}{\alpha}[x_{i}, A] 


Legendre陪関数
================

.. math::

    P^{|m|}_{l}(x) = (1-x^{2})^{|m|/2} \frac{d^{|m|}}{dx^{|m|}}P_{l}(x)


.. math::

    P^{0}_{0}(x) &= 1

    P^{0}_{1}(x) &= x = \cos \theta

    P^{1}_{1}(x) &= (1-x^{2})^{1/2} = \sin \theta

    P^{0}_{2}(x) &= \frac{1}{2}(3x^{2} -1) = \frac{1}{2} (3 \cos^{2} \theta -1)

    P^{1}_{2}(x) &= 3x(1-x^{2})^{1/2} = 3 \cos \theta \sin \theta

    P^{2}_{2}(x) &= 3x(1-x^{2})       = 3 \sin^{2} \theta

    P^{0}_{3}(x) &= \frac{1}{2}(5x^{3} -3x) = \frac{1}{2} (5 \cos^{3} \theta -3 \cos \theta)

    P^{1}_{3}(x) &= \frac{3}{2}(5x^{2} -1)(1-x^{2})^{1/2} = \frac{3}{2} (5 \cos^{2} \theta -1) \sin \theta

    P^{2}_{3}(x) &= 15x(1-x^{2}) = 15 \cos \theta \sin^{2} \theta

    P^{3}_{3}(x) &= 15x(1-x^{2})^{3/2} = 15 \sin^{3} \theta



球面調和関数
================


.. math::

    Y^{m}_{l}(\theta, \phi) = \left[ \frac{(2l+1)}{4\pi} \frac{(l-|m|)!}{(l+|m|)!} \right]^{1/2} P^{|m|}_{l} (\cos \theta) e^{im\phi}

:math:`Y^{m}_{l}(\theta, \phi)` は規格直交系を形成する。
すなわち

.. math::

    \int_{0}^{\pi} d\theta \sin \theta \int_{0}^{2\pi} d\phi Y^{m}_{l}(\theta, \phi) \cdot Y^{k}_{n}(\theta, \phi) = \delta_{ln} \delta_{mk}


.. math::

    Y^{ 0}_{0}  &= \left( \frac{ 1}{ 4\pi} \right)^{1/2}

    Y^{ 0}_{1}  &= \left( \frac{ 3}{ 4\pi} \right)^{1/2}

    Y^{ 1}_{1}  &= \left( \frac{ 3}{ 8\pi} \right)^{1/2} \sin \theta e^{ i \phi}

    Y^{-1}_{1}  &= \left( \frac{ 3}{ 8\pi} \right)^{1/2} \sin \theta e^{-i \phi}

    Y^{ 0}_{2}  &= \left( \frac{ 5}{16\pi} \right)^{1/2} (3 \cos^{2} \theta -1)

    Y^{ 1}_{2}  &= \left( \frac{15}{ 8\pi} \right)^{1/2} \sin \theta \cos \theta e^{ i \phi}

    Y^{-1}_{2}  &= \left( \frac{15}{ 8\pi} \right)^{1/2} \sin \theta \cos \theta e^{-i \phi}

    Y^{ 2}_{2}  &= \left( \frac{15}{32\pi} \right)^{1/2} \sin^{2} \theta e^{ 2i \phi}

    Y^{ 2}_{2}  &= \left( \frac{15}{32\pi} \right)^{1/2} \sin^{2} \theta e^{-2i \phi}
