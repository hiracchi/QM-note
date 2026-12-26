.. raw:: latex

   \part{SCF計算の数値計算法}
   % 章番号を HTML と同じく 1 から振り直す。リンク先の重複を避けるため hyperref 用の番号も分ける
   \setcounter{chapter}{0}
   \renewcommand{\theHchapter}{qmscf.\arabic{chapter}}

===============================
エルミート行列
===============================

https://risalc.info/src/Hermitian-matrix.html

エルミート行列の定義
===============================

正方行列 :math:`H` の随伴行列 :math:`H^{\dagger}` が :math:`H` 自身に等しいとき、すなわち

.. math::

    H^{\dagger} = H


を満たすとき、 :math:`H` をエルミート行列という。


エルミート行列の大切な性質
===============================

固有値が実数
-------------------------------

エルミート行列 :math:`H` の固有値 :math:`\lambda` は実数である。すなわち

.. math::

    \lambda^{*} = \lambda


を満たす。


異なる固有値の固有ベクトルは直交
--------------------------------

エルミート行列 :math:`H` の2つの異なる固有値 :math:`\lambda_{i}` と :math:`\lambda_{j}` の固有ベクトルを
それぞれ :math:`u_{i}` , :math:`u_{j}` とする。このとき

.. math::

    \left(u_{i}, u_{j} \right) = 0

が成り立つ。すなわち異なる固有値を持つ固有ベクトルは直交する。


ユニタリ行列によって対角化可能
--------------------------------

任意のエルミート行列 :math:`H` は、ユニタリ行列によって対角化可能である。
すなわち

.. math::

    U^{\dagger}HU = \Lambda


を満たす対角行列 :math:`\Lambda` とユニタリ行列 :math:`U` が存在する。


固有ベクトルが正規直交基底
--------------------------------

任意のエルミート行列 :math:`H` の固有ベクトルによって、正規直交基底を構成することができる。


:math:`B^{\dagger} B` はエルミート行列
--------------------------------------

任意の正方行列 :math:`B` によって

.. math::

    H = B^{\dagger} B 


を定義すると、 :math:`H` はエルミート行列である。


:math:`B^{\dagger} + B` はエルミート行列
----------------------------------------

任意の正方行列 :math:`B` によって

.. math::

    H = B^{\dagger} + B 


を定義すると、 :math:`H` はエルミート行列である。



ユニタリ行列を生成
----------------------------------------

任意のユニタリ行列 :math:`U` には、

.. math::

    U = e^{iH}


が成り立つエルミート行列 :math:`H` が存在する。

https://risalc.info/src/unitary-Hermite-exponential.html


証明
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:math:`U` を :math:`n \times n` のユニタリ行列とする。
すなわち :math:`U` は

.. math::

    U^{\dagger} U = U U^{\dagger} = I


を満たす :math:`n` 次正方行列とする。

この定義の

.. math::

    U^{\dagger} U = U U^{\dagger} 

より、 :math:`U` は正規行列である。

一般に正規行列はユニタリ行列によって対角化可能である。
したがって :math:`U` には

.. math::

    V^{\dagger} U V = \Lambda

を満たすユニタリ行列 :math:`V` と対角行列 :math:`\Lambda` が存在する。

また、一般的に対角化された行列の対角成分はその行列の固有値に等しい。
したがって :math:`U` の固有値を :math:`\lambda_{1} \cdots \lambda_{n}` とすると、
:math:`\Lambda` は

.. math::

    \Lambda = 
    \begin{pmatrix}
    \lambda_{1}      & 0                & \cdots & 0 \\
    0                & \lambda_{2}      & \cdots & 0 \\
    \vdots           & \vdots           & \ddots & \vdots \\
    0                & 0                & \cdots & \lambda_{n} \\
    \end{pmatrix}


ところで、:math:`U` がユニタリ行列であることから、固有値 :math:`\lambda_{j}` は大きさ1の複素数である。
そこで各固有値を

.. math::

    \lambda_{j} = e^{i \theta_{j}}


と表すと (:math:`j = 1,2,\cdots,n` )、 :math:`\Lambda` は

.. math::

    \Lambda = 
    \begin{pmatrix}
    e^{i \theta_{1}} & 0                & \cdots & 0 \\
    0                & e^{i \theta_{2}} & \cdots & 0 \\
    \vdots           & \vdots           & \ddots & \vdots \\
    0                & 0                & \cdots & e^{i \theta_{n}} \\
    \end{pmatrix}


と表すことができる。よって

.. math::

    V^{\dagger} U V =
    \begin{pmatrix}
    e^{i \theta_{1}} & 0                & \cdots & 0 \\
    0                & e^{i \theta_{2}} & \cdots & 0 \\
    \vdots           & \vdots           & \ddots & \vdots \\
    0                & 0                & \cdots & e^{i \theta_{n}} \\
    \end{pmatrix}

が成り立つ。
:math:`e^{i \theta_{j}}` はテーラー展開すると

.. math::

    e^{i \theta_{j}} = \sum_{k=0}^{\infty}{\frac{1}{k!} \left( i \theta_{j} \right)^{k}}

となる。
したがって、

.. math::

    & V^{\dagger} U V \\
    &=
    \begin{pmatrix}
    \sum_{k=0}^{\infty}{\frac{1}{k!} \left( i \theta_{1} \right)^{k}} & 0                                                               & \cdots & 0 \\
    0                                                               & \sum_{k=0}^{\infty}{\frac{1}{k!} \left( i \theta_{2} \right)^{k}} & \cdots & 0 \\
    \vdots                                                          & \vdots                                                          & \ddots & \vdots \\
    0                                                               & 0                                                               & \cdots & \sum_{k=0}^{\infty}{\frac{1}{k!} \left( i \theta_{n} \right)^{k}} \\
    \end{pmatrix} 
    \\
    &= \sum_{k=0}^{\infty} {\frac{i^{k}}{k!}}
    \begin{pmatrix}
    \theta_{1}^{k} & 0              & \cdots & 0 \\
    0              & \theta_{2}^{k} & \cdots & 0 \\
    \vdots         & \vdots         & \ddots & \vdots \\
    0              & 0              & \cdots & \theta_{n}^{k} \\
    \end{pmatrix} 


となる。
対角行列 :math:`\Theta` を

.. math::

    \Theta = 
    \begin{pmatrix}
    \theta_{1} & 0          & \cdots & 0 \\
    0          & \theta_{2} & \cdots & 0 \\
    \vdots     & \vdots     & \ddots & \vdots \\
    0          & 0          & \cdots & \theta_{n} \\
    \end{pmatrix}

とおくと、 :math:`V^{\dagger} U V = \sum_{k=0}^{\infty} \frac{1}{k!} (i \Theta)^{k} = e^{i \Theta}` である。
:math:`V` はユニタリ行列なので

.. math::

    U = V e^{i \Theta} V^{\dagger} = e^{i V \Theta V^{\dagger}}

が成り立つ。ここで :math:`H = V \Theta V^{\dagger}` とおくと、 :math:`\Theta` は実数を対角要素にもつ対角行列なので
:math:`H^{\dagger} = V \Theta^{\dagger} V^{\dagger} = H` となり、 :math:`H` はエルミート行列である。
したがって :math:`U = e^{iH}` を満たすエルミート行列 :math:`H` が存在する。

