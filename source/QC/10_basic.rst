.. raw:: latex

   \part{量子コンピュータ}
   % 章番号を HTML と同じく 1 から振り直す。リンク先の重複を避けるため hyperref 用の番号も分ける
   \setcounter{chapter}{0}
   \renewcommand{\theHchapter}{QC.\arabic{chapter}}

=======================================================================
量子コンピュータの基本
=======================================================================

量子ビット
=======================================================================

Diracのbra-ket記法
-----------------------------------------------------------------------

.. math::

    |\psi \rangle = 
    \left( 
    \begin{matrix} 
    \alpha \\
    \beta \\
    \end{matrix}
    \right)

.. math::

    \langle \psi | = \left( | \psi \rangle \right)^{\dagger} = 
    \left( 
    \begin{matrix} 
    \alpha^{*} && \beta^{*} \\
    \end{matrix}
    \right)



規格化条件
-----------------------------------------------------------------------

.. math::

    \langle \psi | \psi \rangle = 
    \left( 
    \begin{matrix} 
    \alpha^{*} && \beta^{*} \\
    \end{matrix}
    \right)
    \left( 
    \begin{matrix} 
    \alpha \\
    \beta \\
    \end{matrix}
    \right) =
    \alpha^{*} \alpha + \beta^{*} \beta = 
    |\alpha|^{2} + |\beta|^{2} = 1



ブロッホ球
-----------------------------------------------------------------------

.. math::

    | \psi = e^{i \Phi} \left( \cos{\frac{\theta}{2}} |0\rangle + \sin{\frac{\theta}{2}} e^{i\phi}|1\rangle \right)


計算基底(Z基底)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Z軸上の点で表される。


アマダール基底(X基底)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ブロッホ球のX軸上の正規直交基底 :math:`\left\{ |+\rangle, |-\rangle \right\}`

.. math::

    |+\rangle := \frac{1}{\sqrt{2}} \left( |0\rangle + |1\rangle \right)

    |-\rangle := \frac{1}{\sqrt{2}} \left( |0\rangle - |1\rangle \right)


円基底(Y基底)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. math::

    |+i\rangle := \frac{1}{\sqrt{2}} \left( |0\rangle + i|1\rangle \right)

    |-i\rangle := \frac{1}{\sqrt{2}} \left( |0\rangle - i|1\rangle \right)



量子ゲート
=======================================================================

1量子ビットゲート
-----------------------------------------------------------------------

パウリゲート
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- X ゲート

.. math::

    X = 
    \left( 
    \begin{matrix} 
    0 && 1 \\
    1 && 0 \\
    \end{matrix}
    \right)


または

.. math::

    X = |0\rangle \langle 1| + |1\rangle \langle 0|

と書ける。

XゲートはNOT演算に相当する。

.. math::

    X | 0 \rangle = | 1 \rangle

    X | 1 \rangle = | 0 \rangle



- Z ゲート

.. math::

    Z = 
    \left( 
    \begin{matrix} 
    1 && 0 \\
    0 && -1 \\
    \end{matrix}
    \right)


または

.. math::

    Z = |0\rangle \langle 0| - |1\rangle \langle 1|


Zゲートは位相を反転させる。

.. math::

    Z | 0 \rangle =   | 0 \rangle

    Z | 0 \rangle = - | 1\rangle


- Y ゲート

.. math::

    Y = 
    \left( 
    \begin{matrix} 
    0 && -i \\
    i && 0 \\
    \end{matrix}
    \right)


Yゲートは :math:`Y = iXZ` と書け、ビット反転と位相反転を組み合わせた操作となる。


アダマールゲート
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:math:`|0\rangle` と :math:`|1\rangle` の重ね合わせ状態を作り出す操作である。

.. math::

    H = \frac{1}{\sqrt{2}} 
    \left( 
    \begin{matrix} 
    1 && 1 \\
    1 && -1 \\
    \end{matrix}
    \right)



コピーとテレポーテーション
=======================================================================

量子もつれ(エンタングルメント)
-----------------------------------------------------------------------

2つの量子ビットの状態 :math:`|\psi\rangle_{A}` と :math:`|\psi\rangle_{B}` からなる状態 :math:`|\Psi\rangle_{AB}` が
個別の個別の量子状態のテンソル積で **書き表せない** 状態を量子もつれ(エンタングルメント)という。


- ベル状態

.. math::

    | B_{00} \rangle := \frac{1}{\sqrt{2}} \left( |00\rangle + |11\rangle \right) = \frac{1}{\sqrt{2}} \left( |0\rangle_{A} |0\rangle_{B} + |1\rangle_{A} |1\rangle_{B} \right)



量子コンピュータへのデータ入力
=======================================================================

デジタル入力(基底エンコーディング)
-----------------------------------------------------------------------

古典データのnビット列をそのまま量子ビットに置き換える。
4桁のビット列を表すと以下のようになる。

.. math::

    0 = |0000\rangle \\
    1 = |0001\rangle \\
    2 = |0010\rangle \\
    3 = |0011\rangle 


量子コンピュータにはIEEE754のような標準規格はまだない。


アナログ入力(振幅エンコーディング)
-----------------------------------------------------------------------


古典データからなる :math:`2^{n}` 次元のベクトル :math:`x` を振幅エンコードすると

.. math::

    x = 
    \left( 
    \begin{matrix} 
    x_{0} \\
    x_{1} \\
    \vdots \\
    x_{2^{n}-1} \\
    \end{matrix}
    \right)
    \xrightarrow{振幅エンコード}
    \sum_{j=0}^{2^{n}-1}{x_{j}|j\rangle}

という量子状態に対応づけられる。ここでベクトル :math:`x` は規格化されている (:math:`\sum_{k}|x_{k}|^{2} = 1`) 。

配列であれば行列として振幅エンコードできる。

.. math::

    A = 
    \left( 
    \begin{matrix} 
    a_{0,0}       && a_{0,1}       && \cdots && a_{0, 2^{n}-1} \\
    a_{1,0}       && a_{1,1}       && \cdots && a_{1, 2^{n}-1} \\
    \vdots        && \vdots        && \ddots && \vdots \\
    a_{2^{n}-1,0} && a_{2^{n}-1,1} && \cdots && a_{2^{n}-1,2^{n}-1}\\
    \end{matrix}
    \right)
    \xrightarrow{振幅エンコード}
    \sum_{i=0}^{2^{n}-1} \sum_{j=0}^{2^{n}-1} {a_{ij} |i\rangle |j\rangle}

ただし、 :math:`\sum_{ij}|a_{ij}|^{2} = 1` と規格化されていること。
