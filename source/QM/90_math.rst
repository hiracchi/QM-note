=============================
数学公式
=============================


平均
=============================

相加平均
-----------------------------

.. math::

    \frac{a+b}{2}

相乗平均
-----------------------------

.. math::

    \sqrt{ab}

2乗平均平方根
-----------------------------

.. math::

    \sqrt{\frac{a^{2} + b^{2}}{2}}

調和平均
-----------------------------

.. math::

    \frac{2ab}{a+b}

不等式
-----------------------------

.. math::

    \sqrt{\frac{a^{2} + b^{2}}{2}} \geq \frac{a+b}{2} \geq \sqrt{ab} \geq \frac{2ab}{a+b}


:math:`\sum` 公式
=============================

.. math::

    \sum_{k=1}^{n} a &= an

    \sum_{k=1}^{n} k &= \frac{n(n+1)}{2}

    \sum_{k=1}^{n} k^{2} &= \frac{n(n+1)(2n+1)}{6}

    \sum_{k=1}^{n} k^{3} &= \left\{ \frac{n(n+1)}{2} \right\}^{2}

    \sum_{k=1}^{n} ar^{k-1} &= \frac{a(r^{n} -1)}{r-1}


三角関数
=============================

加法定理
-----------------------------

.. math::

    \sin(\alpha \pm \beta) = \sin \alpha \cos \beta \pm \cos \alpha  \sin \beta

.. math::

    \cos(\alpha \pm \beta) = \cos \alpha \cos \beta \mp \sin \alpha \sin \beta

.. math::

    \tan(\alpha \pm \beta) = \frac{\tan \alpha \pm \tan \beta}{1 \mp \tan \alpha \tan \beta}


積和の公式
-----------------------------

.. math::

    \sin\alpha \cos \beta = \frac{1}{2} \left\{ \sin(\alpha + \beta) + \sin(\alpha - \beta) \right\}


.. math::

    \cos\alpha \cos \beta = \frac{1}{2} \left\{ \cos(\alpha + \beta) + \cos(\alpha - \beta) \right\}


.. math::

    \sin\alpha \sin \beta = -\frac{1}{2} \left\{ \cos(\alpha + \beta) - \cos(\alpha - \beta) \right\}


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


オイラーの公式 (Euler's Formula)
==================================

.. math::

    e^{i \theta} = \cos{\theta} + i \sin{\theta}

オイラーの等式 (Euler's identity)
----------------------------------

オイラーの公式における :math:`\theta = \pi` の特殊バージョン。

.. math::

    e^{i \pi} = \cos{\pi} + i \sin{\pi} = -1 

    e^{i \pi} + 1 = 0



フーリエ変換
=============================


.. math::

    F(\omega) = \int_{-\infty}^{\infty} f(t) e^{-i \omega t} dt

:math:`f(t)` に :math:`e^{-i \omega t}` をかけて
:math:`(-\infty, +\infty)` の範囲で時間積分すると、
角周波数 :math:`\omega` の関数 :math:`f(\omega)` が得られる。


フーリエ級数展開
-----------------------------

- 元の関数が周期関数の場合: フーリエ級数展開
- 元の関数が非周期関数の場合: フーリエ変換


関数の内積
------------------------------

.. math::

    \int_{-\infty}^{\infty} f(x) g(x)

ベクトルの内積と同様に、
:math:`x` における関数の積 :math:`f(x) g(x)` の和を全領域で取ったものと考える。


三角関数(正弦波)の内積の直交性
------------------------------

.. math::

    & \int_{-\pi}^{\pi} \sin(ax) \sin(bx) dx \\
    &= \int_{-\pi}^{\pi} \frac{\cos(a-b)x - \cos(a+b)x}{2} dx \\
    &= \frac{1}{2} \left[ \frac{1}{a-b} \sin(a-b)x + \frac{1}{a+b}\sin(a+b)x \right]_{- \pi}^{\pi}

ここで三角関数の積和の公式を用いた。

:math:`a = b` のとき、同じ三角関数の内積になる(第1項の分母が0になる)。

したがって :math:`a \ne b` のとき、
:math:`\int_{-\pi}^{\pi} \sin(ax) sin(bx) dx` は 0になる。
つまり、角周波数の異なる三角関数同士は直交する。


オイラーの公式によるフーリエ級数展開の簡略化
--------------------------------------------

.. math::

    f(t) = a_{0} + \sum_{\omega=1}^{\infty} \left\{ a_{\omega} \cos(\omega t) + b_{\omega} \sin(\omega t) \right\}

オイラーの公式より

.. math::

    e^{i \omega t} = \cos(\omega t) + i \sin(\omega t)

.. math::

    e^{- i \omega t} = \cos(\omega t) - i \sin(\omega t)

2式を連立すると

.. math::

    \cos(\omega t) = \frac{1}{2} \left( e^{i \omega t} + e^{-i \omega t} \right)

.. math::

    \sin(\omega t) = \frac{1}{2i}\left( e^{i \omega t} - e^{-i \omega t} \right)

したがって、フーリエ級数展開の式は

.. math::

    f(t) &= a_{0} + \sum_{\omega=1}^{\infty} \left\{ a_{\omega} \frac{e^{i \omega t} + e^{-i \omega t}}{2} + b_{\omega} \frac{e^{i \omega t} - e^{-i \omega t}}{2i} \right\} \\
    &= a_{0} + \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} - ib_{\omega}}{2} e^{i \omega t} \right\} + \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} + ib_{\omega}}{2} e^{-i \omega t} \right\}

ここで

.. math::

    \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} + ib_{\omega}}{2} e^{-i \omega t} \right\} = \sum_{\omega=-\infty}^{-1} \left\{ \frac{a_{\omega} + ib_{\omega}}{2} e^{i \omega t} \right\}

また、 :math:`e^{0} = 1` より

.. math::

    f(t) = a_{0} e^{i0t} + \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} - ib_{\omega}}{2} e^{i \omega t} \right\} + \sum_{\omega=-\infty}^{-1} \left\{ \frac{a_{\omega} + ib_{\omega}}{2} e^{i \omega t} \right\}

となる。したがって

.. math::

    f(t) = \sum_{\omega=-\infty}^{\infty} \left\{ F_{\omega} e^{i \omega t} \right\}


フーリエ係数
--------------------

フーリエ係数 :math:`F_{\omega}` は :math:`f(t)` と :math:`e^{i \omega t}` の内積(複素関数の場合は共役で内積をとる)を求めれば良い。

.. math::

    F_{\omega} = \int_{-\pi}^{\pi} f(t) \cdot e^{-i\omega t} dt

これは :math:`\omega` の関数ともいえるので

.. math::

    F(\omega) = \int_{-\pi}^{\pi} f(t) \cdot e^{-i\omega t} dt

周期性がない場合は全領域で積分しないといけないので、

.. math::

    F(\omega) = \int_{-\infty}^{\infty} f(t) \cdot e^{-i\omega t} dt

参考
-----------------------------

- https://www.yukisako.xyz/entry/fourier-transform



ラプラス変換
=============================

時間 :math:`t` の関数 :math:`f(t)` と複素数 :math:`s` の関数 :math:`F(s)` の間の変換。
時間 :math:`t` で扱うのが難しかった微分積分などを簡単に処理できる。

- https://www.yukisako.xyz/entry/laplace
