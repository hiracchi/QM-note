.. raw:: latex

   \part{付録}
   % 章番号を HTML と同じく 1 から振り直す。リンク先の重複を避けるため hyperref 用の番号も分ける
   \setcounter{chapter}{0}
   \renewcommand{\theHchapter}{appendix.\arabic{chapter}}

===============================================================================
数学公式
===============================================================================


平均
===============================================================================

対象とする集合を以下とする。

.. math::

    x = \left\{ x_{1}, x_{2}, x_{3}, \cdots, x_{n} \right\}

    y = \left\{ y_{1}, y_{2}, y_{3}, \cdots, y_{n} \right\}


相加平均 (arithmetic mean)
-------------------------------------------------------------------------------

.. math::

    \mu = \frac{1}{n} \sum_{i=1}^{n}{x_{i}}



標準偏差 (standard deviation)
-------------------------------------------------------------------------------

.. math::

    \sigma^{2} = \frac{1}{n} \sum_{i=1}^{n}{ \left( x_{i} - \mu \right)^{2}}



標本標準偏差 (sample standard deviation)
-------------------------------------------------------------------------------

.. math::

    \bar{x} &= \frac{1}{n} \sum_{i=1}^{n}{x_{i}}

    s^{2} &= \frac{1}{n-1} \sum_{i=1}^{n}{ \left( x_{i} - \bar{x} \right)^{2}}



偏差値 (standard score; T-score)
-------------------------------------------------------------------------------

.. math::

    z_{i} = \frac{x_{i} - \mu}{\sigma}

    T_{i} = 10 z_{i} + 50




相乗平均 (geometric mean)
-------------------------------------------------------------------------------

.. math::

    GM = \left( \prod_{i=1}^{n}{x_{i}} \right)^{\frac{1}{n}}



対数平均 (logarithmic mean)
-------------------------------------------------------------------------------

.. math::

    L(a, b) = \frac{a - b}{\ln a - \ln b} \qquad (a, b > 0, \ a \neq b)

なお、 :math:`\exp{\left( \frac{1}{n} \sum_{i=1}^{n}{\ln x_{i}} \right)}` は相乗平均に等しい。





調和平均 (harmonic mean)
-------------------------------------------------------------------------------

.. math::

    H = \frac{n}{\sum_{i=1}^{n}{\frac{1}{x_{i}}}}



重み付き調和平均 
-------------------------------------------------------------------------------

.. math::

    H = \frac{\sum_{i=1}^{n}{\omega_{i}}}{\sum_{i=1}^{n}{\frac{\omega_{i}}{x_{i}}}}



期待値
-------------------------------------------------------------------------------

.. math::

    \mu = \sum_{i=1}^{n}{x_{i} p_{i}}


ここで :math:`\mu`, :math:`x_{i}`, :math:`p_{i}` はそれぞれ期待値、確率変数、確率変数 :math:`x_{i}` の確率をあらわす。


共分散 (covariance)
-------------------------------------------------------------------------------

.. math::

    Cov_{x,y} = \frac{1}{n} \sum_{i=1}^{n}{ \left(x_{i} - \bar{x} \right) \left(y_{i} - \bar{y} \right)}



相関係数 (correlation coefficient)
-------------------------------------------------------------------------------

.. math::

    \frac{Cov_{x,y}}{\sigma_{x} \sigma_{y}}


2乗平均平方根
-------------------------------------------------------------------------------

.. math::

    \sqrt{\frac{a^{2} + b^{2}}{2}}


不等式
-------------------------------------------------------------------------------

.. math::

    \sqrt{\frac{a^{2} + b^{2}}{2}} \geq \frac{a+b}{2} \geq \sqrt{ab} \geq \frac{2ab}{a+b}


:math:`\sum` 公式
===============================================================================

.. math::

    \sum_{k=1}^{n} a &= an

    \sum_{k=1}^{n} k &= \frac{n(n+1)}{2}

    \sum_{k=1}^{n} k^{2} &= \frac{n(n+1)(2n+1)}{6}

    \sum_{k=1}^{n} k^{3} &= \left\{ \frac{n(n+1)}{2} \right\}^{2}

    \sum_{k=1}^{n} ar^{k-1} &= \frac{a(r^{n} -1)}{r-1}


三角関数
===============================================================================

実装
-------------------------------------------------------------------------------

.. math::

    \sin z = \sum_{n=0}^{\infty}{\frac{(-1)^{n}}{(2n+1)!}z^{2n+1}}

    \cos z = \sum_{n=0}^{\infty}{\frac{(-1)^{n}}{(2n)!}z^{2n}}


加法定理
-------------------------------------------------------------------------------

.. math::

    \sin(\alpha \pm \beta) = \sin \alpha \cos \beta \pm \cos \alpha  \sin \beta

.. math::

    \cos(\alpha \pm \beta) = \cos \alpha \cos \beta \mp \sin \alpha \sin \beta

.. math::

    \tan(\alpha \pm \beta) = \frac{\tan \alpha \pm \tan \beta}{1 \mp \tan \alpha \tan \beta}


積和の公式
-------------------------------------------------------------------------------

.. math::

    \sin\alpha \cos \beta = \frac{1}{2} \left\{ \sin(\alpha + \beta) + \sin(\alpha - \beta) \right\}


.. math::

    \cos\alpha \cos \beta = \frac{1}{2} \left\{ \cos(\alpha + \beta) + \cos(\alpha - \beta) \right\}


.. math::

    \sin\alpha \sin \beta = -\frac{1}{2} \left\{ \cos(\alpha + \beta) - \cos(\alpha - \beta) \right\}




曲線
===============================================================================

シグモイド関数 (sigmoid function)
-----------------------------------------------------------------------

.. math::

    \sigma_{1} = \frac{1}{1+\exp{-x}}

    \sigma_{a} = \frac{1}{1+\exp{-ax}}


Logit
-----------------------------------------------------------------------

.. math::

    ln{\frac{x}{1-x}}


シグモイド関数の逆関数


ソフトマックス関数 (softmax function)
-----------------------------------------------------------------------

.. math::

    input: x = \left\{ x_{1}, x_{2}, x_{3}, \cdots, x_{n} \right\}

    y_{j} = \frac{e^{x_{j}}}{\sum_{k=1}^{n}{e^{x_{k}}}}

    output: y = \left\{ y_{1}, y_{2}, y_{3}, \cdots, y_{n} \right\}


当然だが、出力 :math:`\{y\}` の合計は1になる。

.. math::

    \sum_{j=1}^{n}{y_{j}} = 1


ベジェ曲線 (Bezier Curve)
-----------------------------------------------------------------------

.. math::

    p(t) = \sum_{i=0}^{n-1}{b_{i} {}_{n-1}C_{i} (1-t)^{n-i-1} t^{i}}

    {}_{n}C_{i} = \binom{n}{i} = \frac{n!}{i! (n-i)!}



リーマン積分 (Riemann integral)
-----------------------------------------------------------------------

.. math::

    lim_{n \to \infty}{\sum_{k=1}^{n}{\frac{b - a}{n} f\left( a + k \cdot \frac{b - a}{n} \right)}} = \int_{a}^{b} f(x) dx


cf. 台形公式


ガンマ関数 (gamma function)
-----------------------------------------------------------------------

.. math::

    \Gamma(z) &= \int_{0}^{\infty}{t^{z-1} e^{-t}} dt, \quad (\Re z > 0)

    \Gamma(n) &= (n-1)! \quad (n = 1, 2, 3, \cdots)


ここで :math:`\Re z` は複素数 :math:`z` の実部をあらわす。


Stirlingの近似
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. math::

    \Gamma(z) \sim \sqrt{\frac{2 \pi}{z}}(\frac{z}{e})^{z}



ベータ関数 (beta function)
-----------------------------------------------------------------------

.. math::

    B(x,y) &= \int_{0}^{1}{t^{x-1} (1-t)^{y-1}}dt, \quad (\Re x > 0, \Re y > 0)

    &= \frac{\Gamma(x) \Gamma(y)}{\Gamma(x+y)}


ベータ分布
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. math::

    \frac{x^{\alpha -1} (1-x)^{\beta -1}}{B(\alpha, \beta)}


誤差関数 (error function)
-----------------------------------------------------------------------

.. math::

    erf(x) = \frac{2}{\sqrt{\pi}} \int_{0}^{x}{e^{-t^{2}}} dt


ベクトル
===============================================================================


内積
-----------------------------------------------------------------------

.. math:: 

    \boldsymbol{x} \cdot \boldsymbol{y} = \sum_{i=1}^{n}{x_{i} y_{i}} = ||\boldsymbol{x}|| ||\boldsymbol{y}|| cos\theta



ユークリッド距離 (euclidean distance)
-----------------------------------------------------------------------

.. math::

    d(x, y) = \sqrt{\sum_{i=1}^{n}{(x_{i} - y_{i})^{2}}}




標準ユークリッド距離 (standard euclidean distance)
-----------------------------------------------------------------------

.. math::

    d(x, y) = \sqrt{\sum_{i=1}^{n}{\frac{(x_{i} - y_{i})^{2}}{\sigma_{i}^{2}}}}


:math:`\sigma` は標準偏差。
分散(標準偏差の2乗)で割るので、1つの次元(要素)が他に比べて非常に大きい場合に有効。


マンハッタン距離 (manhattan distance)
-----------------------------------------------------------------------

.. math::

    d(x, y) = \sum_{i=1}^{n}{|x_{i} - y_{i}|}



マハラノビス距離 (mahalanobis' distance)
-----------------------------------------------------------------------

.. math:: 

    d(x, y) = \sqrt{(x-y)^{T} \Sigma^{-1} (x-y)}


:math:`\Sigma` は共分散行列。

.. math::

    \Sigma = 
    \begin{pmatrix}
    \sigma_{1}^{2} & Cov_{1,2}      & \cdots & Cov_{1,n}      \\
    Cov_{2,1}      & \sigma_{2}^{2} &        &                \\
    \vdots         &                & \ddots & \vdots         \\
    Cov_{n,1}      &                & \cdots & \sigma_{n}^{2} \\
    \end{pmatrix}


コサイン距離 (Cosine distance)
-------------------------------------------------------------------------------

.. math::

    d(x, y) = 1 - cos\theta = 1 - \frac{\bf{x} \cdot \bf{y}}{||\boldsymbol{x}|| ||\boldsymbol{y}||}


Taylor級数
===============================================================================


.. math::

    f(x) = f(a) + f^{'}(a)(x-a) + \frac{1}{2!} f^{''}(a)(x-a)^{2} + \cdots + \frac{1}{(n-1)!} f^{(n-1)}(a)(x-a)^{n-1}


特に :math:`a = 0` のとき、Maclaurin級数とよばれる。

.. math::

    f(x) = f(0) + f^{'}(0)x + \frac{1}{2!} f^{''}(0)x^{2} + \cdots + \frac{1}{(n-1)!} f^{(n-1)}(0)x^{n-1}


よく出現する級数
-------------------------------------------------------------------------------

.. math::

    e^{x} = 1 + x + \frac{x^{2}}{2!} + \frac{x^{3}}{3!} + \cdots 
    \qquad -\infty < x < \infty


交換子
===============================================================================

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
===============================================================================

.. math::

    P^{|m|}_{l}(x) = (1-x^{2})^{|m|/2} \frac{d^{|m|}}{dx^{|m|}}P_{l}(x)


.. math::

    P^{0}_{0}(x) &= 1

    P^{0}_{1}(x) &= x = \cos \theta

    P^{1}_{1}(x) &= (1-x^{2})^{1/2} = \sin \theta

    P^{0}_{2}(x) &= \frac{1}{2}(3x^{2} -1) = \frac{1}{2} (3 \cos^{2} \theta -1)

    P^{1}_{2}(x) &= 3x(1-x^{2})^{1/2} = 3 \cos \theta \sin \theta

    P^{2}_{2}(x) &= 3(1-x^{2})        = 3 \sin^{2} \theta

    P^{0}_{3}(x) &= \frac{1}{2}(5x^{3} -3x) = \frac{1}{2} (5 \cos^{3} \theta -3 \cos \theta)

    P^{1}_{3}(x) &= \frac{3}{2}(5x^{2} -1)(1-x^{2})^{1/2} = \frac{3}{2} (5 \cos^{2} \theta -1) \sin \theta

    P^{2}_{3}(x) &= 15x(1-x^{2}) = 15 \cos \theta \sin^{2} \theta

    P^{3}_{3}(x) &= 15(1-x^{2})^{3/2}  = 15 \sin^{3} \theta



球面調和関数
===============================================================================


.. math::

    Y^{m}_{l}(\theta, \phi) = \left[ \frac{(2l+1)}{4\pi} \frac{(l-|m|)!}{(l+|m|)!} \right]^{1/2} P^{|m|}_{l} (\cos \theta) e^{im\phi}

:math:`Y^{m}_{l}(\theta, \phi)` は規格直交系を形成する。
すなわち

.. math::

    \int_{0}^{\pi} d\theta \sin \theta \int_{0}^{2\pi} d\phi Y^{m *}_{l}(\theta, \phi) Y^{k}_{n}(\theta, \phi) = \delta_{ln} \delta_{mk}


.. math::

    Y^{ 0}_{0}  &= \left( \frac{ 1}{ 4\pi} \right)^{1/2}

    Y^{ 0}_{1}  &= \left( \frac{ 3}{ 4\pi} \right)^{1/2} \cos \theta

    Y^{ 1}_{1}  &= \left( \frac{ 3}{ 8\pi} \right)^{1/2} \sin \theta e^{ i \phi}

    Y^{-1}_{1}  &= \left( \frac{ 3}{ 8\pi} \right)^{1/2} \sin \theta e^{-i \phi}

    Y^{ 0}_{2}  &= \left( \frac{ 5}{16\pi} \right)^{1/2} (3 \cos^{2} \theta -1)

    Y^{ 1}_{2}  &= \left( \frac{15}{ 8\pi} \right)^{1/2} \sin \theta \cos \theta e^{ i \phi}

    Y^{-1}_{2}  &= \left( \frac{15}{ 8\pi} \right)^{1/2} \sin \theta \cos \theta e^{-i \phi}

    Y^{ 2}_{2}  &= \left( \frac{15}{32\pi} \right)^{1/2} \sin^{2} \theta e^{ 2i \phi}

    Y^{-2}_{2}  &= \left( \frac{15}{32\pi} \right)^{1/2} \sin^{2} \theta e^{-2i \phi}


オイラーの公式 (Euler's Formula)
===============================================================================

.. math::

    e^{i \theta} = \cos{\theta} + i \sin{\theta}

オイラーの等式 (Euler's identity)
----------------------------------

オイラーの公式における :math:`\theta = \pi` の特殊バージョン。

.. math::

    e^{i \pi} = \cos{\pi} + i \sin{\pi} = -1 

    e^{i \pi} + 1 = 0



フーリエ変換
===============================================================================


.. math::

    F(\omega) = \int_{-\infty}^{\infty} f(t) e^{-i \omega t} dt

:math:`f(t)` に :math:`e^{-i \omega t}` をかけて
:math:`(-\infty, +\infty)` の範囲で時間積分すると、
角周波数 :math:`\omega` の関数 :math:`F(\omega)` が得られる。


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
-------------------------------------------------------------------------------

.. math::

    & \int_{-\pi}^{\pi} \sin(ax) \sin(bx) dx \\
    &= \int_{-\pi}^{\pi} \frac{\cos(a-b)x - \cos(a+b)x}{2} dx \\
    &= \frac{1}{2} \left[ \frac{1}{a-b} \sin(a-b)x - \frac{1}{a+b}\sin(a+b)x \right]_{- \pi}^{\pi}

ここで三角関数の積和の公式を用いた。

:math:`a = b` のとき、同じ三角関数の内積になる(第1項の分母が0になる)。

したがって :math:`a, b` が整数で :math:`a \ne b` のとき、
:math:`\int_{-\pi}^{\pi} \sin(ax) sin(bx) dx` は 0になる。
つまり、角周波数の異なる三角関数同士は直交する。


オイラーの公式によるフーリエ級数展開の簡略化
-------------------------------------------------------------------------------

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

    \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} + ib_{\omega}}{2} e^{-i \omega t} \right\} = \sum_{\omega=-\infty}^{-1} \left\{ \frac{a_{-\omega} + ib_{-\omega}}{2} e^{i \omega t} \right\}

また、 :math:`e^{0} = 1` より

.. math::

    f(t) = a_{0} e^{i0t} + \sum_{\omega=1}^{\infty} \left\{ \frac{a_{\omega} - ib_{\omega}}{2} e^{i \omega t} \right\} + \sum_{\omega=-\infty}^{-1} \left\{ \frac{a_{-\omega} + ib_{-\omega}}{2} e^{i \omega t} \right\}

となる。したがって

.. math::

    f(t) = \sum_{\omega=-\infty}^{\infty} \left\{ F_{\omega} e^{i \omega t} \right\}


フーリエ係数
-------------------------------------------------------------------------------

フーリエ係数 :math:`F_{\omega}` は :math:`f(t)` と :math:`e^{i \omega t}` の内積(複素関数の場合は共役で内積をとる)を求めれば良い。

.. math::

    F_{\omega} = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) \cdot e^{-i\omega t} dt

これは :math:`\omega` の関数ともいえるので

.. math::

    F(\omega) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) \cdot e^{-i\omega t} dt

周期性がない場合は全領域で積分しないといけないので、

.. math::

    F(\omega) = \int_{-\infty}^{\infty} f(t) \cdot e^{-i\omega t} dt

参考
-------------------------------------------------------------------------------

- https://www.yukisako.xyz/entry/fourier-transform



ラプラス変換
===============================================================================

時間 :math:`t` の関数 :math:`f(t)` と複素数 :math:`s` の関数 :math:`F(s)` の間の変換。
時間 :math:`t` で扱うのが難しかった微分積分などを簡単に処理できる。

- https://www.yukisako.xyz/entry/laplace


線形代数
===============================================================================

行列指数関数 (matrix exponential)
-------------------------------------------------------------------------------

:math:`n \times n` の実または複素正方行列 :math:`X` の指数関数 :math:`e^{X}` は、冪級数

.. math::

    e^{X} = \sum_{k=0}^{\infty}{\frac{1}{k!}} X^{k}


で定義される n次正方行列である。
この級数は任意の :math:`X` に対して収束するから、行列 :math:`X` の指数関数は well-defined である。



複素関数論
===============================================================================

* 複雑な計算が楽になる
  * 実定積分において複素関数をあえて使うことで計算可能なる
* 量子力学において複素関数は本質的な意味をもつ
* 一般的に可視化は困難 (cf. 複素平面)



最適化問題
===============================================================================

最急降下 (steepest descent) 法
-------------------------------------------------------------------------------

関数(ポテンシャル)の傾き(1階微分)のみから、関数の最小値を探索する方法。

.. math::

    x^{(k+1)} = x^{(k)} - \alpha grad f(x^{(k)})


ここで :math:`\alpha` は更新量を決める重みパラメータ。ステップサイズ。


確率的勾配降下法
-------------------------------------------------------------------------------



その他
===============================================================================

特殊な関数
-------------------------------------------------------------------------------

* arg inf

下限を与える変数を求める関数
the argument of the function such that the function attains its infimum (or minimum).



