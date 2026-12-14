相互作用フロンティア軌道(Interaction Frontier Orbitals)
=======================================================

2つの分子の相互作用を軌道の言葉で理解するとき、通常は一方のHOMOと他方のLUMOの相互作用(フロンティア軌道論)に注目する。
しかし、タンパク質のように大きな系では軌道エネルギーが密集しているため(擬縮退)、HOMOとLUMOだけで相互作用を代表させてよいとは限らない。
相互作用フロンティア軌道(interaction frontier orbitals; IFO) [ref:Fukui1981]_ は、
多くの軌道が関わる分子間の相互作用を、少数の軌道の組に集約してあらわす方法である。

.. todo::

    原論文 (Fukui, Koga, Fujimoto, J. Am. Chem. Soc. 103, 196 (1981); https://doi.org/10.1021/ja00391a039) と照合する。
    本章は考え方を2次摂動の範囲で説明したもので、分解する行列(相互作用の行列要素をエネルギー差の平方根で割ったもの)、
    軌道の作り方、IFO とよぶ範囲などが原論文の定式化と異なる可能性がある。


非局在化エネルギー
--------------------

電子供与体Aの被占軌道 :math:`\phi_{i}` ( :math:`i = 1, \cdots, s` 、軌道エネルギー :math:`\epsilon_{i}` )と、
電子受容体Bの空軌道 :math:`\psi_{l}` ( :math:`l = 1, \cdots, t` 、軌道エネルギー :math:`\epsilon_{l}` )の相互作用を考える。
Aの被占軌道からBの空軌道へ電子が非局在化する(電荷移動配置が混ざる)ことによる安定化エネルギーは、2次摂動により

.. math::

    E_{D} = -2 \sum_{i=1}^{s} \sum_{l=1}^{t} \frac{H_{il}^{2}}{\epsilon_{l} - \epsilon_{i}}

と見積もられる。ここで :math:`H_{il}` は軌道 :math:`\phi_{i}` と :math:`\psi_{l}` の間の相互作用(Fock演算子の行列要素)であり、
係数2は被占軌道に電子が2個ずつ入っていることによる。
:math:`H_{il}` は軌道間の重なり積分 :math:`s_{il}` におおよそ比例する( :math:`H_{il} \approx k s_{il}` )ので、
重なり積分から見積もることが多い。

.. math::

    s_{il} = \int \phi_{i}^{*}(\pmb{r}) \psi_{l}(\pmb{r}) d\pmb{r} = \sum_{p \in A} \sum_{q \in B} C^{A *}_{pi} S_{pq} C^{B}_{ql}

ここで :math:`C^{A}` 、 :math:`C^{B}` はA、BのLCAO係数、 :math:`S_{pq}` はAの基底関数とBの基底関数の重なり積分である。


軌道の組への集約
--------------------

:math:`s \times t` 行列 :math:`\pmb{d}` を

.. math::

    d_{il} = \frac{H_{il}}{\sqrt{\epsilon_{l} - \epsilon_{i}}}

で定義すると、非局在化エネルギーは :math:`E_{D} = -2 \sum_{i,l} d_{il}^{2} = -2 \, \mathrm{Tr}(\pmb{d}^{\dagger} \pmb{d})` と書ける。
:math:`\pmb{d}` を特異値分解する。

.. math::

    \pmb{d} = \pmb{U} \pmb{\Lambda}^{1/2} \pmb{V}^{\dagger}, \qquad \pmb{d}^{\dagger} \pmb{d} \pmb{V} = \pmb{V} \pmb{\Lambda}

ここで :math:`\pmb{\Lambda}` は固有値 :math:`\lambda_{1} \geq \lambda_{2} \geq \cdots \geq 0` を対角要素にもつ対角行列、
:math:`\pmb{U}` と :math:`\pmb{V}` はユニタリ行列である。
これを用いて、Aの被占軌道とBの空軌道をそれぞれ次のように変換する。

.. math::

    \phi'_{k} = \sum_{i=1}^{s} U_{ik} \phi_{i} = \lambda_{k}^{-1/2} \sum_{i=1}^{s} \sum_{l=1}^{t} d_{il} V_{lk} \phi_{i}, \qquad
    \psi'_{k} = \sum_{l=1}^{t} V_{lk} \psi_{l}

変換後の行列 :math:`\pmb{U}^{\dagger} \pmb{d} \pmb{V} = \pmb{\Lambda}^{1/2}` は対角なので、
軌道の組 :math:`(\phi'_{k}, \psi'_{k})` はそれぞれ独立に相互作用し、非局在化エネルギーは各組の寄与の和になる。

.. math::

    E_{D} = -2 \sum_{k} \lambda_{k}

多くの場合、 :math:`\lambda_{1}` が他よりずっと大きく、最初の1組(または少数の組)が相互作用の大部分を担う。
この軌道の組が相互作用フロンティア軌道であり、HOMOやLUMOを任意に選ぶことなく、実際に相互作用している軌道を客観的に取り出すことができる。


参考文献
--------

.. [ref:Fukui1981] K. Fukui, N. Koga, H. Fujimoto, "Interaction frontier orbitals", J. Am. Chem. Soc., 103(1), 196-197 (1981); https://doi.org/10.1021/ja00391a039
