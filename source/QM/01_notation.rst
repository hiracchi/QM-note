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


参考文献
=====================

- A.R.リーチ 分子モデリング概説 p. xvii
