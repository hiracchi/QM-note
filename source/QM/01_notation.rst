=====================
記号と物理定数 
=====================

特に断りのない限り、以下のルールにより記されている。

変数
=====================

変数は斜体(italic)であらわす。

.. remark:

    \pmb は poor man's bold の略


.. csv-table::
    :header: "型", "太さ", "文字", "例"

    "スカラー", "ノーマル", "小文字", ":math:`x`"
    "ベクトル", "ボールド", "小文字", ":math:`\pmb{x}`"
    "行列", "ボールド", "大文字", ":math:`\pmb{X}`"


ローマン体
=====================

:math:`\mathrm{x}`

:math:`\mathbf{x}`

:math:`\mathit{diff}`




記号
=====================

- :math:`\Psi` (psi; 大文字): 分子波動関数
- :math:`\psi` (psi; 小文字): 空間軌道
- :math:`\phi` (phi; 小文字): 基底関数/原子軌道


添字
=====================

- :math:`p, q, r, s` : 原子軌道
- :math:`i, j` : 分子軌道(占有)
- :math:`a, b` : 分子軌道(空)


単位
=====================

- angstrom :math:`\mathrm{\mathring{A}}`


演算子
=====================

ナブラ(:math:`\nabla`) と ラプラシアン(:math:`\Delta`) 
-------------------------------------------------------


.. math::

    \begin{align}
    \nabla &:= (\frac{\partial}{\partial x}, \frac{\partial}{\partial y}, \frac{\partial}{\partial z}) \\
           &= \boldsymbol{i}\frac{\partial}{\partial x} + \boldsymbol{j}\frac{\partial}{\partial y} + \boldsymbol{k}\frac{\partial}{\partial z}
    \end{align}



ここで :math:`\boldsymbol{i}, \boldsymbol{j}, \boldsymbol{k}` はそれぞれx, y, z方向の単位ベクトルをあらわす。
すなわち、 ナブラ( :math:`\nabla` )により偏微分作用素を項とするベクトルが得られる。


ラプラシアン(:math:`\Delta`)は :math:`\nabla` の二乗と定義される。


.. math::

    \begin{align}
    \Delta &:= \nabla^{2} \\
       &= (\boldsymbol{i}\frac{\partial}{\partial x} + \boldsymbol{j}\frac{\partial}{\partial y} + \boldsymbol{k}\frac{\partial}{\partial z}) (\boldsymbol{i}\frac{\partial}{\partial x} + \boldsymbol{j}\frac{\partial}{\partial y} + \boldsymbol{k}\frac{\partial}{\partial z}) \\
       &= (\frac{\partial^{2}}{\partial x^{2}}, \frac{\partial^{2}}{\partial y^{2}}, \frac{\partial^{2}}{\partial z^{2}}) \\
       &= \boldsymbol{i}^{2} \frac{\partial^{2}}{\partial x^{2}} + \boldsymbol{ij} \frac{\partial}{\partial x} \frac{\partial}{\partial y} + \boldsymbol{ik} \frac{\partial}{\partial x} \frac{\partial}{\partial z}
        + \boldsymbol{ji} \frac{\partial}{\partial y} \frac{\partial}{\partial x} + \boldsymbol{j}^{2} \frac{\partial^{2}}{\partial y^{2}} + \boldsymbol{jl} \frac{\partial}{\partial y} \frac{\partial}{\partial z} 
        + \boldsymbol{ki} \frac{\partial}{\partial z} \frac{\partial}{\partial x} + \boldsymbol{kj} \frac{\partial}{\partial z} \frac{\partial}{\partial y} + \boldsymbol{k}^{2} \frac{\partial^{2}}{\partial l^{2}} \\
       &= \frac{\partial^{2}}{\partial x^{2}} + \frac{\partial^{2}}{\partial y^{2}} + \frac{\partial^{2}}{\partial z^{2}}
    \end{align}



項の記号
========

原子の項の記号
--------------

Russel-Saunders結合(Russel-Saunders coupling)
----------------------------------------------

全オービタルの角運動量 :math:`\pmb{L}` と全スピン角運動量 :math:`\pmb{S}` を
ベクトル的にたしあわせて全角運動量 :math:`\pmb{J}` を得る考え方。

.. math::

    ^{2S+1}L_{J}

の形で表現される。 :math:`L` は :math:`0, 1, 2, \cdots` といった値を取らなければならない。
オービタル角運動量の :math:`l=0,1,2,3` に :math:`s,p,d,f` と文字を当てたのと同様に
:math:`L=0,1,2,3,\cdots` に :math:`S,P,D,F,G,H,\cdots` と割り当てる。
全スピン角運動量 :math:`S` が :math:`0,\frac{1}{2},1,\frac{3}{2},\cdots` といった値を取ることから、
項の記号の左上付き添字 :math:`2S+1` が :math:`1,2,3,\cdots` となる。
この :math:`2S+1` をスピン多重度とよぶ。


分子の項の記号
--------------

分子軌道を占有している電子の軌道角運動量の和である全軌道角運動量 :math:`M_{L}` の可能な値を計算する。

.. math::

    M_{L} = m_{l1} + m_{l2} + \cdots

電子配置が異なると :math:`M_{L}` の許される値も異なる。
:math:`|M_{L}|` の値を大文字のギリシャ文字で次のようにあらわす。

.. csv-table:: :math:`M_{L}` と記号
   :header: :math:`|M_{L}|`, "記号"

    0, :math:`\Sigma`
    1, :math:`\Pi`
    2, :math:`\Delta`
    3, :math:`\Phi`

分子の項の記号は

.. math::

    ^{2S+1}|M_{L}|

であらわされる。
左上付き添字 :math:`2S+1` はスピン多重度で、
ある :math:`S` の値に対して可能な :math:`M_{S}` の値の個数をあらわす。
:math:`2S+1=1` ならば1重項、 :math:`2S+1=2` ならば2重項、 :math:`2S+1=3` ならば3重項といわれる。


分子の項の記号と対称性
----------------------

対称性をg(偶関数)かu(奇関数)であらわし、分子の項の記号の右側下付き添字とする。

:math:`\Sigma` 電子状態( :math:`M_{L}=0` )に対しては、
鏡映に対する分子波動関数の振る舞いを示すために+または-を右上に添える。


化学式のテスト
====================

.. math::

   \require{mhchem}
   \ce{E + S <=> ES -> ES* -> E + P}



参考文献
=====================

- A.R.リーチ 分子モデリング概説 p. xvii
- D.A. McQuarrie, J.D.Simon
