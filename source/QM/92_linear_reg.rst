==============
線形回帰法
==============

:math:`n` 個のデータについて、 :math:`p` 個の説明変数(特徴量)から目的変数を予測する線形のモデルを考える。
:math:`i` 番目のデータの説明変数を :math:`i` 行目に並べた :math:`n \times p` 行列を :math:`\pmb{X}` (計画行列)、
目的変数を並べた :math:`n` 次元ベクトルを :math:`\pmb{y}` 、回帰係数を :math:`p` 次元ベクトル :math:`\pmb{q}` とすると、
モデルによる予測値は :math:`\pmb{X}\pmb{q}` である。


最小2乗法
==============

予測値と実測値の差(残差)の2乗和

.. math::

    J_{LS}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) = \| \pmb{y} - \pmb{X}\pmb{q} \|_{2}^{2}

を最小にする :math:`\pmb{q}` を求める。 :math:`J_{LS}` を :math:`\pmb{q}` で微分して0とおくと

.. math::

    \frac{\partial J_{LS}}{\partial \pmb{q}} = -2 \pmb{X}^{T} (\pmb{y} - \pmb{X}\pmb{q}) = \pmb{0}

より、正規方程式

.. math::

    \pmb{X}^{T} \pmb{X} \pmb{q} = \pmb{X}^{T} \pmb{y}

が得られる。 :math:`\pmb{X}^{T} \pmb{X}` が正則であれば、解は次のようになる。

.. math::

    \hat{\pmb{q}}_{LS} = (\pmb{X}^{T} \pmb{X})^{-1} \pmb{X}^{T} \pmb{y}


Ridge回帰( :math:`\ell_{2}` 正則化)
====================================

説明変数の数が多い場合や、説明変数どうしの相関が強い場合、最小2乗法の解は訓練データに過剰に適合しやすい(過学習)。
そこで、係数が大きくなりすぎないように、係数の大きさに応じた罰則(正則化項)を目的関数に加える。
係数の :math:`\ell_{2}` ノルムの2乗を加えたものがRidge回帰である。

.. math::

    J_{Ridge}(\pmb{q}) = \| \pmb{y} - \pmb{X}\pmb{q} \|_{2}^{2} + \lambda \| \pmb{q} \|_{2}^{2} \qquad (\lambda > 0)

:math:`\lambda` は正則化の強さを決めるパラメータ(ハイパーパラメータ)で、交差検証などで決める。
最小2乗法と同様に微分して0とおくと

.. math::

    (\pmb{X}^{T} \pmb{X} + \lambda \pmb{I}) \pmb{q} = \pmb{X}^{T} \pmb{y}

となり、解は次のようになる。

.. math::

    \hat{\pmb{q}}_{Ridge} = (\pmb{X}^{T} \pmb{X} + \lambda \pmb{I})^{-1} \pmb{X}^{T} \pmb{y}

:math:`\lambda > 0` であれば :math:`\pmb{X}^{T} \pmb{X} + \lambda \pmb{I}` は常に正則なので、解は安定に求まる。


Lasso回帰( :math:`\ell_{1}` 正則化)
====================================

正則化項に係数の :math:`\ell_{1}` ノルムを用いたものがLasso回帰である [ref:LASSO]_ 。

.. math::

    J_{Lasso}(\pmb{q}) = \| \pmb{y} - \pmb{X}\pmb{q} \|_{2}^{2} + \lambda \| \pmb{q} \|_{1}
    = \| \pmb{y} - \pmb{X}\pmb{q} \|_{2}^{2} + \lambda \sum_{j=1}^{p} |q_{j}|

Lasso回帰では多くの係数がちょうど0になる(解がスパースになる)ため、重要な説明変数を選び出す効果がある。
:math:`|q_{j}|` は :math:`q_{j} = 0` で微分できないので、解を式の形で直接書くことはできず、数値的に求める。

解法の一つに、 :math:`|q_{j}|` を2次関数で上から抑えて、繰り返し解く方法がある。
任意の :math:`c_{j} > 0` について、相加平均と相乗平均の関係から

.. math::

    |q_{j}| \leq \frac{q_{j}^{2}}{2 c_{j}} + \frac{c_{j}}{2}

が成り立ち、等号は :math:`c_{j} = |q_{j}|` のときに成り立つ。
そこで、 :math:`n` 回目の解 :math:`\pmb{q}^{(n)}` を用いて :math:`c_{j} = |q^{(n)}_{j}|` とおいた関数

.. math::

    \tilde{J}(\pmb{q}) = \| \pmb{y} - \pmb{X}\pmb{q} \|_{2}^{2} + \lambda \sum_{j=1}^{p} \left( \frac{q_{j}^{2}}{2 |q^{(n)}_{j}|} + \frac{|q^{(n)}_{j}|}{2} \right)

を最小化する。 :math:`\tilde{J}` は :math:`\pmb{q}` の2次関数なので、Ridge回帰と同様に

.. math::

    \pmb{q}^{(n+1)} = \left( \pmb{X}^{T} \pmb{X} + \frac{\lambda}{2} \pmb{W}^{(n)} \right)^{-1} \pmb{X}^{T} \pmb{y},
    \qquad \pmb{W}^{(n)} = \mathrm{diag} \left( \frac{1}{|q^{(n)}_{1}|}, \cdots, \frac{1}{|q^{(n)}_{p}|} \right)

で解を更新できる。これを収束するまで繰り返す。
:math:`\tilde{J}(\pmb{q}) \geq J_{Lasso}(\pmb{q})` かつ :math:`\tilde{J}(\pmb{q}^{(n)}) = J_{Lasso}(\pmb{q}^{(n)})` なので、
繰り返しのたびに :math:`J_{Lasso}` は増加しない。
なお、 :math:`q^{(n)}_{j} = 0` となった成分は以後0に固定し、その成分を除いて計算する。


参考文献
===========

- 杉山将, 『イラストで学ぶ機械学習』, 講談社 (2013).

.. [ref:LASSO] R. Tibshirani, "Regression Shrinkage and Selection via the Lasso", J. R. Stat. Soc. B, 58(1), 267-288 (1996); https://doi.org/10.1111/j.2517-6161.1996.tb02080.x
