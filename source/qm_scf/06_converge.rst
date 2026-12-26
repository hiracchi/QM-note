======
収束法
======

damping法
=========


.. math::
    
    X^{damped (n)} = (1−α) X^{(n)} + \alpha X^{(n−1)}
 


optimal damping algorithm (ODA) 法
===============================================================================

エネルギーの式をdamping factor :math:`\lambda` における3次関数 :math:`f(\lambda)` で近似(fitting)して、
 :math:`\lambda \in [0,1]` の範囲で :math:`f(\lambda)` が最小となる解をdamping factorとする方法。


[x] E.Cancès, "Self-consistent field algorithms for Kohn– Sham models with fractional occupation numbers", J. Chem. Phys. 114, 10616 (2001); https://doi.org/10.1063/1.1373430
- E.Cancés, C.L.Bris, Int. J. Quant. Chem., 79, 82–90 (2000)
- 10.1273/cbij.14.14


Anderson法
===============================================================================

- D. Anderson, J. Assoc. Comp. Machinery, 12, 547 (1965) 10.1145/321296.321305

.. math::

    \pmb{u}^{(n-1)} = \pmb{X}^{(n-1)} + \theta^{(n-1)} (\pmb{X}^{(n-2)} - \pmb{X}^{(n-1)})

    \pmb{v}^{(n-1)} = \pmb{Y}^{(n)} + \theta^{(n-1)} (\pmb{Y}^{(n-1)} - \pmb{Y}^{(n)})


.. math::

    R^{(n-1)} = \frac{1}{2} (v^{(n-1)} -u^{(n-1)}, v^{(n-1)} -u^{(n-1)}) 


ここでカッコは重み付き内積をあらわす。

.. math::
    
    (\pmb{u}, \pmb{v}) = \sum_{i} u_{i} v_{i} w_{i}


このとき :math:`R^{(n-1)}` を最小化する(:math:`\partial R^{(n-1)}/\partial \theta^{(n-1)} = 0`) パラメータ :math:`\theta^{(n-1)}` を用いて、最良の :math:`\pmb{X}^{(n)}` を求める。

.. math::

    \theta^{(n-1)} = \frac{ (r^{(n-1)}, r^{(n-1)} - r^{(n-2)}) }{ (r^{(n-1)} - r^{(n-2)}, r^{(n-1)} - r^{(n-2)}) }


    \pmb{r}^{(n-1)} = \pmb{Y}^{(n)} - \pmb{X}^{(n-1)}


よって更新される :math:`\pmb{X}^{(n)}` は

.. math::

    \pmb{X}^{(n)} = \pmb{u}^{(n-1)} + b^{(n-1)} (\pmb{v}^{(n-1)} - \pmb{u}^{(n-1)} )

ここで :math:`b^{(n-1)}` ( :math:`0 < b^{(n-1)} \leq 1` ) は、新旧の値を混合する割合をあらわすパラメータ(ダンピング係数)である。


DIIS法
===============================================================================

新しい :math:`X^{(n)}` は過去の :math:`X^{(n-i)}` の線型結合で得られると仮定する。

.. math::

    X^{(n)} = \sum_{i}^{M} c_{i}X^{(n-i)}

ここで

.. math::

    \sum_{i}^{M} c_{i} = 1

である。この条件のもと、残差ベクトル :math:`\pmb{r}^{(n-i)}` において

.. math::

    \left| \sum_{i}^{M} c_{i} r^{(n-i)} \right| 

が最小となるよう最小二乗法で :math:`c_{i}` を求める方法がDIIS法である。
すなわちノルム

.. math::

    || \pmb{r} ||^{2} = \sum_{ij}^{M} c_{i} c_{j} \left(\pmb{r}^{(n-i)}, \pmb{r}^{(n-j)} \right)

を最小にする。
具体的には

.. math::

    B_{ij} = \left( {r}^{(n-i)}, {r}^{(n-j)} \right)

としてLagrangeの未定乗数法を使い、

.. math::

    \pmb{F} = \pmb{c}^{\dagger} \pmb{B} \pmb{c} - \lambda \left( \sum_{i}^{M} c_{i} -1 \right)

の極小値を求める。これは以下の連立一次方程式を解くことと同義である。

.. math::

    \left(
    \begin{array}{ccccc}
    B_{m, m}   & B_{m, m+1}   & \ldots & B_{m, M}   & -1 \\
    B_{m+1, m} & B_{m+1, m+1} & \ldots & B_{m+1, M} & -1 \\
    \vdots     & \vdots       & \ddots & \vdots     & -1 \\
    B_{M, m}   & B_{M, m+1}   & \ldots & B_{M, M}   & -1 \\
    1          & 1            & \ldots & 1          & 0  \\
    \end{array}
    \right)
    \left(
    \begin{array}{c}
    c_{m}   \\
    c_{m+1} \\
    \vdots  \\
    c_{M}   \\
    \lambda \\
    \end{array}
    \right)
    = 
    \left(
    \begin{array}{c}
    0      \\
    0      \\
    \vdots \\
    0      \\
    1      \\
    \end{array}
    \right)


一般に残差ベクトルには以下を用いる。

.. math::

    \pmb{r}^{(n-i)} \equiv e^{(n-i)} = \pmb{F}^{(n-i)}\pmb{P}^{(n-i)}\pmb{S}-\pmb{S}\pmb{P}^{(n-i)}\pmb{F}^{(n-i)}


- energy-DIIS(EDIIS)[12]
- augmented Roothaan-Hall energy-DIIS(ADIIS) [13]

[12]	K. N. Kudin, G. E. Scuseria, and E. Cances, “A  black-box self-consistent field convergence algorithm: One step closer”, J.Chem.Phys., 116, 8255(2002).
[13]	X. Hu and W. Yang, “Accelerating self-consistent field convergence with the augmented Roothaan-Hall energy function”, J.Chem.Phys., 132, 054109(2010).


射影法
======

.. math::

    | \phi^{(n-1)}_{k} \rangle = \sum_{p} C^{(n-1)}_{p,k} | g_{p} \rangle 

    | \phi^{(n)}_{k}   \rangle = \sum_{p} C^{(n  )}_{p,k} | g_{p} \rangle

:math:`\pmb{C}^{(n-1)}` 、 :math:`\pmb{C}^{(n)}` はそれぞれ :math:`n-1` 回、:math:`n` 回目のLCAO係数である。


閉殻軌道を射影する射影演算子 :math:`\pmb{p}_{c}` を次のように定義する。

.. math::

    \pmb{p}_{c} &\equiv \sum_{k} | \psi^{(n-1)}_{k} \rangle \langle \psi^{(n-1)}_{k} | \\
    &= \sum_{p} \sum_{q} \sum_{k} C^{(n-1)}_{pk} C^{(n-1)}_{qk} | g_{p} \rangle \langle g_{q} | \\
    &= \sum_{p} \sum_{q} P^{(n-1)}_{c, pq}| g_{p} \rangle \langle g_{q} |

ここで

.. math::

    P^{(n-1)}_{c, pq} = \sum_{k} C^{(n-1)}_{pk} C^{(n-1)}_{qk}

であり、つまりは閉殻の密度行列の半分である。

射影演算子 :math:`\pmb{p}_{c}` の左右から、これから分別したい :math:`n` 回目の分子軌道 :math:`\phi^{(n)}_{i}` をかける。

.. math::

    I_{c} &\equiv \langle \phi^{(n)} | \pmb{p}_{c} | \psi^{(n)}_{i} \rangle \\
    &= \sum_{r} \sum_{s} C^{(n)}_{ri} C^{(n)}_{si} \langle g_{r} |\pmb{p}_{c}| g_{s} \rangle \\
    &= \sum_{r} \sum_{s} C^{(n)}_{ri} C^{(n)}_{si} \sum_{p} \sum_{q} P^{(n-1)}_{c, pq} \langle g_{r} |g_{p} \rangle \langle g_{q} | g_{s} \rangle \\
    &= \sum_{r} \sum_{s} C^{(n)}_{ri} C^{(n)}_{si} \sum_{p} \sum_{q} P^{(n-1)}_{c, pq} S_{rp} S_{qs} \\
    &= \sum_{r} \sum_{s} C^{(n)}_{ri} C^{(n)}_{si} (\pmb{S} \pmb{P}^{(n-1)}_{c} \pmb{S})_{rs} 

ここで :math:`\pmb{S}` は重なり積分である。指標 :math:`I_{c}` は :math:`0 \leq I_{c} \leq 1` の値をとる。
:math:`\phi^{(n)}_{i}` が完全に :math:`\phi^{(n-1)}_{i}` の張る空間にあれば1、完全に外ならば 0となる。


軌道重なり法
============

.. math::

    M_{ij} &= \langle \phi^{(n)}_{i} | \phi^{(n-1)}_{j} \rangle \\
    &= \sum_{p} \sum_{q} C^{(n)}_{pi} C^{(n-1)}_{qj} \langle g_{p} | g_{q} \rangle \\
    &= \sum_{p} \sum_{q} C^{(n)}_{pi} C^{(n-1)}_{qj} S_{pq} \\
    &= \left( C^{(n)\dagger} S C^{(n-1)} \right)_{ij}

行列要素 :math:`M_{ij}` は :math:`0 \leq |M_{ij}| \leq 1` の値をとる。
:math:`|M_{ij}|` の値が1に近いほど :math:`\phi^{(n)}_{i}` と :math:`\phi^{(n-1)}_{j}` の形が近いことを示す。


level shift法
===============================================================================

つぎのようなHartree-Fock(Kohn-Sham)方程式を考える。

.. math::

    \pmb{F}|\phi_{i}\rangle = \epsilon_{i}|\phi_{i}\rangle

このとき、つぎのような射影演算子を定義する。

.. math::

    \pmb{L} = \sum_{j} \beta_{j} | \phi_{j} \rangle \langle \phi_{j} |

ここで :math:`\beta_{j}` は任意の実数である。
:math:`\pmb{F}` に :math:`\pmb{L}` を加えると

.. math::

    (\pmb{F} + \pmb{L})|\phi_{i}\rangle &= \epsilon_{i}|\phi_{i}\rangle + \sum_{j} \beta_{j} | \phi_{j} \rangle \langle \phi_{j} | \phi_{i}\rangle \\
    &= \epsilon_{i}|\phi_{i}\rangle + \sum_{j} \beta_{j} | \phi_{j} \rangle  \delta_{ij} \\
    &= (\epsilon_{i} + \beta_{i} )|\phi_{i}\rangle

となり、固有関数 :math:`|\phi_{i}\rangle` を変化させずにその軌道エネルギー :math:`\epsilon_{i}` を :math:`\beta_{i}` だけずらすことができる。
:math:`\pmb{L}` をレベルシフト演算子、 :math:`\beta_{i}` をレベルシフト値とよぶ。


R. Carbó, J.A. Hernández, F. Sanz, "Unconditional convergence in SCF theory: a general level shift technique", Chem. Phys. Lett., 47, 581-583 (1977); https://doi.org/10.1016/0009-2614(77)85046-X


Pseudo-Fractional Occupation Number Method (pFON)
=================================================


https://manual.q-chem.com/5.3/sect_pFNO.html
