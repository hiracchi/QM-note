==============
線形回帰法
==============

最小2乗法
==============

訓練出力 :math:`\pmb{y}` (n次元縦ベクトル) と
モデルの出力 :math:`\pmb{X}\pmb{q}` との
2乗誤差 :math:`\pmb{J}_{LS} (\pmb{q})` を目的関数としてこれを最小とする係数 :math:`\hat{\pmb{q}}` を推定する回帰法である。
2乗誤差が残差 :math:`\pmb{y} - \pmb{X}\pmb{q}` の :math:`\ell_{2}` ノルムであることから :math:`\ell_{2}` 損失最小化学習ともよばれる.

ここで :math:`\pmb{X}` は計画行列とよばれる :math:`n \times p` の行列である。
また、:math:`\mathrm{argmin}` (argument of the minimum) は 関数値が最小となる定義域を返す。

.. math::

    \pmb{J}_{LS}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q})

    \hat{\pmb{q}}_{LS} = \mathrm{argmin}_{q} \left(\pmb{J}_{LS}(\pmb{q}) \right)

解 :math:`\hat{\pmb{q}}_{LS}` は目的関数 :math:`\pmb{J}_{LS}(\pmb{q})` を :math:`\pmb{q}` で偏微分することで解析的に求められる。

.. math::

    \frac{\partial \pmb{J}_{LS}(\pmb{q})}{\partial \pmb{q}} &= \frac{\partial \left\{ (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) \right\} }{\partial \pmb{q}} \\
    &= 2 \left( \pmb{q}^{T} \pmb{X}^{T} \pmb{X} - \pmb{y}^{T} \pmb{X} \right) = 0

したがって

.. math::

    \pmb{q}^{T} \pmb{X}^{T} \pmb{X} = \pmb{y}^{T} \pmb{X}

    \pmb{X}^{T} \pmb{X} \pmb{q}= \pmb{X}^{T} \pmb{y}

    \pmb{q}= (\pmb{X}^{T} \pmb{X} )^{-1} \pmb{X}^{T} \pmb{y} 



:math:`\ell_{2}` 制約付き最小2乗法
====================================

最小2乗法は過学習(over learning)に陥る恐れがある。
そこで、最小2乗法の目的関数 :math:`\pmb{J}_{LS} (\pmb{q})` に、
ベクトル :math:`\pmb{q}` の :math:`\ell_{2}` ノルム :math:`||\pmb{q}||^{2}` を正則化項として加え、
過学習を避けた :math:`\ell_{2}` 制約付き最小2乗法(Ridge回帰)が知られている。

.. math::

    \pmb{J}_{Ridge}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) + \lambda_{Ridge} ||\pmb{q}||^{2}

    \hat{\pmb{q}}_{Ridge} = \mathrm{argmin}_{q} \left(\pmb{J}_{Ridge}(\pmb{q}) \right)

:math:`\lambda_{Ridge} (> 0)` は Ridgeパラメータとよばれ、
最小2乗法の目的関数 :math:`\pmb{J}_{LS} (\pmb{q})` と正則化項 :math:`||\pmb{q}||^{2}` のバランスを取る。

Ridge回帰の解 :math:`\hat{\pmb{q}}_{Ridge}` は最小2乗法と同様に目的関数 :math:`\pmb{J}_{Ridge}(\pmb{q})` を
:math:`\pmb{q}` で偏微分することで解析的に得られる。

.. math::

    \frac{\partial \pmb{J}_{Ridge}(\pmb{q})}{\partial \pmb{q}} 
    &= \frac{\partial \left\{ \left( \pmb{y} - \pmb{X}\pmb{q} \right)^{T} \left( \pmb{y} - \pmb{X}\pmb{q} \right) \right\} }{\partial \pmb{q}} 
    + \lambda_{Ridge} \frac{\partial ||\pmb{q}||^{2}}{\partial \pmb{q}} \\
    &= 2 \left( \pmb{q}^{T} \pmb{X}^{T} \pmb{X} - \pmb{y}^{T} \pmb{X} + \lambda_{Ridge} \pmb{q}^{T} \right) = 0

.. math::

    \pmb{q}^{T} \pmb{X}^{T} \pmb{X} + \lambda_{Ridge} \pmb{q}^{T} = \pmb{y}^{T} \pmb{X}

    \pmb{X}^{T} \pmb{X} \pmb{q} + \lambda_{Ridge} \pmb{q} = \pmb{X}^{T} \pmb{y}

    \pmb{q}= (\pmb{X}^{T} \pmb{X} + \lambda_{Ridge} \pmb{I} )^{-1} \pmb{X}^{T} \pmb{y} 

Ridge回帰の解 :math:`\hat{\pmb{q}}_{Ridge}` はRidgeパラメータ :math:`\lambda_{Ridge}` に影響される。
Ridgeパラメータ :math:`\lambda_{Ridge}` は一意に決まらないので、
Ridge 回帰を用いる場合には、目的に適切なRidge パラメータ :math:`\lambda_{Ridge}` を決めることが重要である。


:math:`\ell_{1}` 制約付き最小2乗法
====================================

:math:`\ell_{１}` 制約付き最小2乗法(Lasso回帰) [ref:LASSO]_ は、
最小2乗法の目的関数 :math:`\pmb{J}_{LS} (\pmb{q})` に、
ベクトル :math:`\pmb{q}` の :math:`\ell_{1}` ノルム :math:`||\pmb{q}||_{1}` を正則化項として加えた、
目的関数 :math:`\pmb{J}_{Lasso}(\pmb{q})` を最小化する方法である。
Lasso 回帰を用いると係数の多くがスパースになる性質がある。

.. math::

    \pmb{J}_{Lasso}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) + \lambda_{Lasso} ||\pmb{q}||_{1}

    \hat{\pmb{q}}_{Lasso} = \mathrm{argmin}_{q} \left(\pmb{J}_{Lasso}(\pmb{q}) \right)

Lassoパラメータ :math:`\lambda_{Lasso}` もまた正則化項のバランスをとるパラメータである。
:math:`\ell_{1}` ノルムは原点で微分ができないので、解析的に解を求めることは難しい。
Lasso回帰の解を効率よく求めるアルゴリズムが開発されている。
:math:`\ell_{1}` ノルムを微分可能な2次関数で抑えてLasso回帰の解を求める。

.. math::

    \frac{q_{j}^{2}}{2 c_{j}} + \frac{c_{j}}{2} \geq |q_{j}| \qquad (c_{j} > 0)

.. math::

    \tilde{\pmb{J}}_{Lasso}(\pmb{q}) \geq \pmb{J}_{Lasso}(\pmb{q})

.. math::

    \tilde{\pmb{J}}_{Lasso}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) 
    + \lambda_{Lasso} \sum_{j}^{N}\left( \frac{q_{j}^{2}}{2 c_{j}} + \frac{c_{j}}{2} \right)

これを繰り返し解く。
ここで :math:`\pmb{q}^{(n)}` を :math:`n` 回目の解とする。
:math:`c_{j} = |{q}_{j}^{(n)}|` のとき :math:`\tilde{\pmb{J}}_{Lasso}(\pmb{q}) = \pmb{J}_{Lasso}(\pmb{q})` が成り立つ。
:math:`{q}^{(n)}_{j} = 0` のとき :math:`{q}^{(n+1)}_{j} = 0` とする。

一般逆 :math:`q_{j}^{\dagger}` 

.. math::

    q_{j}^{\dagger} = 
    \left\{
    \begin{array}{ll}
    \frac{1}{q_{j}} & (q_{j} \neq 0)\\
    0 & (q_{j} = 0)
    \end{array}
    \right.


を用いると :math:`\tilde{\pmb{J}}_{Lasso}(\pmb{q})` は

.. math::

    \tilde{\pmb{J}}_{Lasso}(\pmb{q}) = (\pmb{y} - \pmb{X}\pmb{q})^{T} (\pmb{y} - \pmb{X}\pmb{q}) 
    + \lambda_{Lasso} \sum_{j}^{N}\left( \frac{q_{j}^{2}}{2}|q_{j}^{\dagger}| + \frac{|q_{j}|}{2} \right)

とあらわすことができる。
これは微分可能なため、解析的に解を求めることができる。



参考文献
===========

.. [ref:LASSO] R. Tibshirani, "Regression Shrinkage and Selection via the Lasso", J. R. Stat. Soc. B, 58(1), 267-288 (1996); https://doi.org/10.1111/j.2517-6161.1996.tb02080.x
