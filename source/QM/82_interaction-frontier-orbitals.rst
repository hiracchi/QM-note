Interaction Frontier Orbitals
=============================


2つの分子A, Bからなる相互作用系において、その電子構造はAの電子配置とBの電子配置を用いて近似的に表現できる。

.. math::

    \Psi = C_{0}\Psi_{0} + \sum_{p}{C_{p}\Psi_{p}}


ここで :math:`\Psi_{0}` はAとBの間で電子の移動を起こしていない基底状態の電子は一関数であり、
次のようなスレーター行列式で表される。

.. math::

    \Psi_{0} = |\phi_{1 \alpha} \cdots \phi_{s \sigma} \phi_{1 \beta} \cdots \phi_{s \beta} 
                \psi_{1 \alpha} \cdots \psi_{s \sigma} \psi_{1 \beta} \cdots \psi_{s \beta} |


関係式
------

- 異なる分子の分子軌道の重なり積分


.. math::

    \phi_{ij} = \sum_{pq}{C_{pi} S_{pq} C_{qj}} 

    \mathbf{D^{\dagger} D V} = \mathbf{ V \Lambda }


ここで :math:`\mathbf{D}` は、
delocalization energy matrixとよばれる。

.. math::

    \phi^{'}_{i} &= \lambda^{-1/2}_{i} \sum_{j=1}^{s}\sum_{k=1}^{t}{D_{jk} V_{kl} \phi_{j}} \\
    \psi{'}_{l} &= \sum_{k=1}^{t}{V_{kl} \psi_{k}}


参考文献
--------

- J. Am. Chem. Soc. 1981,103, 196-197
- 柏木研, 93, 岩井裕美
