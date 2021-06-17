相互作用フロンティア軌道(Interaction Frontier Orbitals)
=======================================================

相互作用系の波動関数
--------------------

2つの分子A, Bからなる相互作用系において、その電子構造はAの電子配置とBの電子配置を用いて近似的に表現できる。

.. math::

    \Psi = C_{0}\Psi_{0} + \sum_{p}{C_{p}\Psi_{p}}


ここで :math:`\Psi_{0}` はAとBの間で電子の移動を起こしていない基底状態の電子は一関数であり、
次のようなスレーター行列式で表される。

.. math::

    \Psi_{0} = |\phi_{1 \alpha} \cdots \phi_{s \alpha} \phi_{1 \beta} \cdots \phi_{s \beta} 
                \psi_{1 \alpha} \cdots \psi_{i \alpha} \psi_{1 \beta} \cdots \psi_{i \beta} |

対象とするのは基底状態での分子同士の相互作用である。
したがって主な寄与をもつ電子配置 :math:`\Psi_{0}` はエネルギーの最も低い基底配置である(:math:`C_{0} >> C_{p}` )。
電子励起は電子が移動する軌道間のエネルギー差が小さいほど起こりやすいので、
:math:`\Psi_{0}` のつぎに大きな寄与をもつ :math:`\Psi_{p}` は電子励起のエネルギーの低い1電子励起配置である。
そこでpを1電子励起だけに限定する。

:math:`\Psi` はSlater行列の線型結合によって与えられ、係数:math:`C_{p}` は次の固有方程式から求めることができる。

.. math::
    :label: eq10

    (\pmb{H} - \pmb{\epsilon S})\pmb{C} = \pmb{0}


ここで

.. math::
    :label: eq11

    H_{p,q} = \int \Psi^{*}_{p} \pmb{H} \Psi_{q} d\pmb{r}


.. math::
    :label: eq12

    S_{p,q} = \int \Psi^{*}_{p} \Psi_{q} d\pmb{r}


:math:`\pmb{H}` は相互作用系のHamilton演算子である。

:eq:`eq11` 、:eq:`eq12` を :eq:`eq10` に代入して係数 :math:`C_{p}` が求まる。
係数 :math:`C_{0}` 、:math:`C_{p}` は摂動論により以下のように展開できる。

.. math::

    C_{0} \approx 1

.. math::
    :label: eq14

    C_{p} \approx \frac{H_{0,p} - S_{0,p}H_{0,0}}{H_{0,0} - H_{p,p}}

さらに :eq:`eq14` の分母は基底配置と1電子励起配置(p=i->l)のエネルギー差をあらわすため、
軌道エネルギーを用いて書き表すことができる。

.. math::

    H_{0,0} - H_{i \rightarrow l} \approx \epsilon_{i} - \epsilon_{l}


一方、 :eq:`eq14` の分子は次の近似を用いることができる。

.. math::

    H_{0,i \rightarrow l} - S_{0,i \rightarrow l} H_{0,0} \approx a \cdot s_{i,l}

ここで

.. math::
    :label: eq17

    s_{i,l} = \int \psi_{i} \psi_{l} d\pmb{r}


相互作用フロンティア軌道計算には、 :eq:`eq17` のように分子軌道間の重なり積分が必要になる。
しかし、実際には基底関数間の重なり積分しか利用できないことが多い。
そこで、分子軌道のLCAO係数を用いて分子軌道間の重なり積分を求める。

.. math::

    s_{i,l} = \sum_{p}^{N_bf} \sum_{q}^{N_bf'} C_{pi} C_{ql} \langle p q\rangle

以上より :eq:`eq14` は

.. math::

    C_{i \rightarrow l} \approx \frac{a s_{i,l}}{\epsilon_{i} - \epsilon_{l}}

相互作用の局在化
----------------

分子Aの被占軌道の数をs、分子Bの空軌道の数をtとすると、
AからBへの電子移動は :math:`s \times t` 個の軌道の組み合わせであらわされる。
このAからBへの電子の非局在化による安定化エネルギー :math:`E_{D}` はその総和であらわされる。

.. math::

    E_{D} = 2 \sum_{i}^{s} \sum_{j}^{t} D_{i,j}

1つの軌道に電子が2個入るため、係数2が必要となる。

.. math::

    D_{i,l} = C_{0} C_{i \rightarrow l} (H_{0,i \rightarrow l}) - S_{0, i \rightarrow l} H_{0, 0})

上式は次のように近似できる。

.. math::

    D_{i, l} \approx \frac{a (s_{i,l})^{2}}{\epsilon_{i} - \epsilon_{l}}


.. note::

    軌道間相互作用は以下の式であらわされる。

    .. math::

        \delta E_{i-j} = \frac{-2 \langle \sigma_{i}|F|\sigma_{j} \rangle^{2}}{(e_{j}-e_{i})}

    cf. 2012分子科学討論会 2-11
    
    結局、:math:`\langle \sigma_{i}|F|\sigma_{j} \rangle` を重なり積分で近似したということ。


関係式
------

軌道間相互作用エネルギーを見ると、分母のエネルギー差が小さいものほど寄与が大きいことがわかる。
したがって通常はHOMO-LUMO相互作用を見ればよい。
しかし、タンパク質のように疑似縮退しているような場合は、HOMO, LUMOだけを見れば良いとはかぎらない。
これはHOMO, LUMOだけをみる任意性を排除して、客観的にどの軌道が相互作用するのかを見る手法。

- 異なる分子の分子軌道の重なり積分


.. math::

    \phi_{ij} = \sum_{pq}{C_{pi} S_{pq} C_{qj}} 

    \mathbf{D^{\dagger} D V} = \mathbf{ V \Lambda }


ここで :math:`\mathbf{D}` は、
delocalization energy matrixとよばれる。

.. math::

    \phi^{'}_{i} &= \lambda^{-1/2}_{i} \sum_{j=1}^{s}\sum_{k=1}^{t}{D_{jk} V_{kl} \phi_{j}} \\
    \psi{'}_{l} &= \sum_{k=1}^{t}{V_{kl} \psi_{k}}


memo
----



参考文献
--------

- J. Am. Chem. Soc. 1981,103, 196-197
- 柏木研, 93, 岩井裕美
