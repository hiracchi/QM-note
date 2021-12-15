交換相関項
==========


概説
-----------------------------------------------------------------------
密度汎関数法における交換相関汎関数の真の形はいまだにわかっていない。
今のところ、電子密度やその勾配などをパラメータとした経験的な(heuristicsな)汎関数を利用している。
それでも、摂動法(MP2など)やCC法などと比べると計算コストが低く、
HF法にはない電子相関を取り込み、MP2法より少しシミュレーション精度の良い結果がえられるため、化学を理解するためには十分実用的であるというスタンスをとっている。

- 手法はヤコブのハシゴに例えられる([ref:Sousa2007]_)。
- 物理的に妥当かつ、パラメータの数が少数であればあるほど良いとされる。
  - Rung 1: 局所電子密度近似(Local Density Approximation; LDA)。計算コストが低い。一様電子ガス近似＋スレーター交換汎関数で、誤差が大きいです。
  - Rung 2: 一般化勾配近似(Generalized Gradient Approximation; GGA)。局所電子密度だけではなくその勾配もパラメータに入れる。B88LYPなどが有名。
  - Rung 3: meta GGA。さらに二次の勾配や運動エネルギー密度を使って補正する。
  - Rung 4: hybrid GGA/meta hybrid GGA。交換項として真の交換項(Hartree-Fock交換項)を混ぜる。B3LYPが有名。 wB97X-Vはhybrid GGA, wB97M-Vはmeta hybrid GGA。
  - Rung 5は double-hybrid GGA, double-hybrid meta GGA。double-hybridはMP2の電子相関項を混ぜる。計算コストは当然MP2並みに増える。
  - 一般にDFTは分散力(dispersion)やvan derr Waals力が弱いといわれる。これらはMP2で取り込まれる(過大評価?)と言われる。分散力は双極子-双極子相互作用などに起因する弱い力で、r^6で下がる。GrimmeのD3などが有名。


実装
-----------------------------------------------------------------------

交換相関エネルギー :math:`E^{XC(GGA)}` は以下のように与えられる。

.. math::

    E^{XC(GGA)}[\rho] = \int f\left[ \rho^{\alpha}(r), \rho^{\beta}(r), \gamma^{\alpha \alpha}(r), \gamma^{\alpha \beta}(r), \gamma^{\beta \beta}(r) \right] dr

.. math::

    \gamma^{\sigma, \sigma'}(r) = \nabla \rho^{\sigma}(\pmb{r}) \cdot \nabla \rho^{\sigma'}(\pmb{r})


文献によっては :math:`\gamma` の代わりに :math:`x` が使われることもある。

.. math::

    x^{\sigma} = \frac{\sqrt{\gamma^{\sigma \sigma}}}{\rho^{\sigma \frac{4}{3}}} 

この場合、

.. math::

    x^{\alpha}x^{\beta} 
    &= \frac{\sqrt{\gamma^{\alpha \alpha}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\beta \beta}}}{\rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\pmb{r}\right) \cdot \nabla \rho^{\alpha}\left(\pmb{r}\right)} 
    \sqrt{\nabla\rho^{\beta}\left(\pmb{r}\right) \cdot \nabla \rho^{\beta}\left(\pmb{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\pmb{r}\right) \cdot \nabla \rho^{\beta}\left(\pmb{r}\right)} 
    \sqrt{\nabla\rho^{\alpha}\left(\pmb{r}\right) \cdot \nabla \rho^{\beta}\left(\pmb{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\beta \frac{4}{3}}} 

であるので

.. math::

    \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} &= \sqrt{\gamma^{\alpha \beta}} \sqrt{\gamma^{\alpha \beta}} \\
    \sqrt{\gamma^{\alpha \beta}} &= \sqrt{\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta}} \\
    \gamma^{\alpha \beta} &= \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} \\

と読み替える。

Kohn-Sham-Roothaan方程式において、
局所密度近似(local density approximation; LDA)を含む密度勾配近似(generalized gradient approximation; GGA)の交換相関項は
以下のように求められる [ref:Johnson1993]_。


.. math::
    :label: xc-gga-calc

    F^{XC, \alpha}_{pq} = \int \left[ \frac{\partial f}{\partial \rho^{\alpha}} \phi^{*}_{p}\phi_{q} 
    + \left\{ 2\frac{\partial f}{\partial\gamma^{\alpha\alpha}} \nabla\rho^{\alpha} + \frac{\partial f}{\partial\gamma^{\alpha\beta}} \nabla\rho^{\beta} \right\} \cdot \nabla\left( \phi^{*}_{p}\phi_{q} \right)  \right] d\pmb{r}


grid法
------

式 :eq:`xc-gga-calc` を簡便に書くと以下のようになる。

.. math::

    \mu^{XC, \alpha}_{pq} = \int f^{XC, \alpha}_{pq}(r) dr

すなわち、交換相関項は被積分関数 :math:`f^{XC, \alpha}(r)` の全空間積分である。
この被積分関数 :math:`f^{XC, \alpha}(r)` が非常に複雑で積分が困難なため、
数値積分により交換相関項を求める方法がgrid法である。

被積分関数は3次元空間に配置された原子核近傍で大きな値を持つ特徴があるため、
3次元多中心積分を行う。一般的な多中心積分として、以下の積分を扱う。

.. math::

    I = \int f(\pmb{r}) d\pmb{r}

多中心積分のままでは扱いにくいので、多中心積分を1中心積分に置き換える。

.. math::

    I &= \sum_{A}^{N_{atom}} \int w_{A}(\pmb{r}) f(\pmb{r}) d\pmb{r} \\
    &\equiv \sum_{A}^{N_{atom}} I_{A}

ここで :math:`w_{A}(\pmb{r})` は重み関数であり、
原子核座標 :math:`\pmb{R}_{A}` から作られるVoronoi多面体 :math:`\Omega_{A}` で領域分割する [ref:Satoko1984]_。

.. math::

    \omega_{A}(r) = \left\{
    \begin{array}{ll}
    1 & (r \in \Omega_{A}) \\
    0 & (r \notin \Omega_{A})
    \end{array}
    \right.

.. math::
    :label: voronoi-normalized-factor

    \sum_{A}{\omega_{A} (r)} = 1

これにより、原子核座標 :math:`\pmb{R}_{A}` 近傍の領域とそれ以外に分けられる。
Voronoi多面体は以下のようにして作ることができる。


.. math::

    \mu_{AB} = \frac{r_{A} - r_{B}}{R_{AB}} \\
    r_{A} = | r - R_{A} | \\
    R_{AB} = | R_{A} - R_{B} |


.. math::

    s(\mu_{AB}) = \left\{
    \begin{array}{ll}
    1 & (-1 \leq \mu_{AB} \leq 0) \\
    0 & ( 0 <    \mu_{AB} \leq 1)
    \end{array}
    \right.

.. math::

    P_{A}(r) = \prod_{B \ne A}{s(\mu_{AB})} \\

このままでは、領域境界の重みが階段状になってしまうため
連続性が失われ、計算精度に問題がある。

そこでBeckeは :math:`s(\mu_{AB})` を滑らかな関数に変更した(ファジーセル法) [ref:Becke1988]_ 。

.. math::

    p(\mu_{AB}) = \frac{3}{2} \mu_{AB} - \frac{1}{2} \mu_{AB}^{3} \\
    g_{k}(\mu_{AB}) = p(p(p(\cdots p(\mu_{AB})))) \\
    s(\mu_{AB}) = \frac{1}{2} \left[ 1 - g_{k}(\mu_{AB}) \right]

この場合、式 :eq:`voronoi-normalized-factor` を満たすために、重み関数は以下のようになる。

.. math::

    \omega_{A}(r) = \frac{P_{A}(r)}{\sum_{A} P_{A}(r)}

これにより、多中心積分を1中心積分の和に置き換えることができた。

つぎに原子核座標 :math:`R_{A}` を中心とした球積分を求める。
1中心積分は動径積分と球面積分から構成される。
一般的には、動径方向にはGauss-Legendre型やEuler-Maclaurin型の求積法が、
球面積分にはLebedev求積法が用いられる。
これらの組み合わせから積分評価点 :math:`\{r_{Ai}\}` と重み係数 :math:`\{C_{i}\}` により求められる。

.. math::

    I_{A} \approx \sum_{i}^{N_{grid}} C_{i} f_{A}(\pmb{r}_{Ai})

この1中心積分とファジーセル法を組み合わせて、積分値 :math:`I` が求められる。

.. math::

    I \approx \sum_{A=1}^{N_{atom}} \sum_{i=1}^{N_{grid}} C_{i} \omega_{A} (r_{Ai}) f_{A}(r_{Ai})



grid-free法
-----------


AZ法
^^^^

grid-free法はZhengとAlmlöfによって開発された [ref:Zheng1993]_ [ref:Zheng1996]_ 。
その後、Glaesemannらにより、改良されている [ref:Glaesemann1998]_ [ref:Glaesemann1999]_ [ref:Glaesemann2000]_。
まず、密度の表現行列 :math:`\pmb{M} \left[ \rho \right]` を考える。

.. math::

    M_{pq} \left[ \rho \right] = \sum_{rs}P_{rs} \langle pqrs \rangle 

ここで :math:`\langle pqrs \rangle` は4中心重なり積分である。

.. math::

    \langle pqrs \rangle \equiv \int 
        \mathrm{g}^{*}_{p}\left(\pmb{r}\right) 
        \mathrm{g}^{*}_{q}\left(\pmb{r}\right) 
        \mathrm{g}_{r}\left(\pmb{r}\right) 
        \mathrm{g}_{s}\left(\pmb{r}\right) 
        d\pmb{r} 

この密度の表現行列 :math:`\pmb{M} \left[ \rho \right]` に対して
直交化行列 :math:`\pmb{V}` によって直交基底に変換する。

.. math::

    \tilde{\pmb{M}} \left[ \rho \right] = \pmb{V^{\dagger}} \pmb{M} \left[ \rho \right] \pmb{V} 

    \pmb{V^{\dagger}} \pmb{S} \pmb{V} = \pmb{I}

直交基底の密度の表現行列 :math:`\pmb{M}\left[\rho\right]` は、
エルミート行列になるのでユニタリ行列 :math:`\pmb{U}` で対角化が可能である。

.. math::

    \tilde{\pmb{M}} \left[ \rho \right] = \pmb{U} \pmb{\lambda} \pmb{U^{\dagger}} 

ここで :math:`\pmb{\lambda}` は固有値を対角要素とする対角行列である。
これにより密度の関数の行列表現が得られる。

.. math::

    \tilde{\pmb{M}} \left[ f\left(\rho\right) \right] = \pmb{U} \pmb{f} \left(\pmb{\lambda} \right) \ \pmb{U^{\dagger}} 

:math:`\pmb{f}\left(\pmb{\lambda}\right)` は関数値 :math:`f\left(\lambda_i\right)` を対角要素に持つ対角行列である。

.. math::

    \pmb{M} \left[ f\left(\rho\right) \right] = \pmb{SVU} f \left(\lambda\right) \left(\pmb{SVU}\right)^{\dagger} 


高精度化
^^^^^^^^

AZ法の基底関数には、Roothaan方程式で使う基底関数が用いられる。
しかし、そのままではシミュレーション精度が悪いことがわかっている。
そこで、密度の表現行列用に別の基底関数セットを用いることで
シミュレーション精度を向上させる。
2つの基底関数セットを利用する考え方は、dual-level DFT法 ([ref:Nakajima2006]_) の考え方である。

.. math::

    M^{'}_{pq} \left[ \rho \right] = \sum_{rs}P_{rs} \langle p'q'rs \rangle 

.. math::

    \langle p'q'rs \rangle = \int 
        \mathrm{g}^{*}_{p'}\left(\pmb{r}\right) 
        \mathrm{g}^{*}_{q'}\left(\pmb{r}\right) 
        \mathrm{g}_{r}\left(\pmb{r}\right) 
        \mathrm{g}_{s}\left(\pmb{r}\right) 
        d\pmb{r} 

.. math::

    \tilde{\pmb{M'}} \left[ \rho \right] = \pmb{{V'}^{\dagger}} \pmb{M'} \left[ \rho \right] \pmb{V'} \\
    \tilde{\pmb{M'}} \left[ \rho \right] = \pmb{U'} \pmb{\lambda'} \pmb{{U'}^{\dagger}} \\
    \tilde{\pmb{M'}} \left[ f\left(\rho\right) \right] = \pmb{U'} f' \left(\lambda \right) \ \pmb{{U'}^{\dagger}} \\
    \pmb{M} \left[ f\left(\rho\right) \right] = \pmb{S'V'U'} f \left(\lambda'\right) \left(\pmb{S'V'U'}\right)^{\dagger} \\
    {S'}_{pq'} = \int \mathrm{g}_{p}\left( \pmb{r} \right) \mathrm{g}_{q'}\left( \pmb{r} \right) d\pmb{r} 





交換子 [ref:1]_
^^^^^^^^^^^^^^^

:math:`x` は無次元の量で以下の式で与えられる。

.. math::

    x = \rho^{-4/3} |\nabla \rho|


:math:`|\nabla \rho|` は次式で与えられる。

.. math::

    |\nabla \rho| = [{(\nabla \rho)_{x}}^{2} + {(\nabla \rho)_{y}}^{2} + {(\nabla \rho)_{z}}^{2}]^{1/2}


.. math::

    (\nabla \rho)_{x} &= \nabla_{x} \rho - \rho \nabla_{x} \\
                      &= \left[\frac{\partial}{\partial x}, \rho \right]




.. math::

    \left( \frac{\nabla \rho}{\rho^{4/3}} \right) = 3 [ \rho^{-1/3}, \nabla]




.. math::

    \int \psi_{p} \left(\frac{\nabla \rho}{\rho^{4/3}} \right) \psi_{q} d\pmb{r} = 3 \left[\int \psi_{p} \rho^{1/3} \nabla \psi_{q} d\pmb{r} - \int \psi_{p} \nabla(\rho^{1/3}  \psi_{q}) d\pmb{r} \right]


force
-----

grid法でのFock行列要素
^^^^^^^^^^^^^^^^^^^^^^

- LDA部

.. code-block:: c++

    const double coef1_A = weight * roundF_roundRhoA;

    double v = coef1_A * aoi * aoj;


:math:`aoi` は あるgrid上における :math:`i` 番目の原子軌道(AO) の値。
係数行列は含まない(分子軌道(MO)ではない)。


- GGA部

.. code-block:: c++

    double roundF_roundGammaAA2 = 2.0 * roundF_roundGammaAA;
    double coef2_AX = weight * (roundF_roundGammaAA2 * gradRhoAX +
    roundF_roundGammaAB * gradRhoAX);

    v += aoi * (coef2_AX * dxj + coef2_AY * dyj + coef2_AZ * dzj);
    v += aoj * (coef2_AX * dxi + coef2_AY * dyi + coef2_AZ * dzi);

    pF_A->add(i, j, v);



grid法でのエネルギー微分
^^^^^^^^^^^^^^^^^^^^^^^^^

.. math::

    \nabla_A E^{XC_{\alpha}} = -2 \sum_{\mu}{}'\sum_{\nu}{P^{\alpha}_{\mu \nu} \int \left\{  \frac{\partial f}{\partial \rho_{\alpha}}\phi_{\mu}\nabla\phi{\nu} + X_{\mu \nu}\left\{ 2\frac{\partial f}{\partial \gamma_{\alpha \alpha}} \nabla\rho_{\alpha} + \frac{\partial f}{\partial \gamma_{\alpha \beta}}\nabla\rho_{\beta} \right\} \right\} d \pmb{r} }


.. math::

    X_{\mu \nu} = \phi_{\mu} \nabla \left( \nabla \phi_{\nu} \right)^{T} 
    + \left( \nabla \phi_{\mu} \right) \left( \nabla \phi_{\nu} \right)^{T}


- LDA部

.. code-block:: c++

    double gradx = dF_dRhoA * dx * rao;
    gradx *= -2.0 * w;

    pFxc_f->add(atomIndexB, 0, gradx);
    pFxc_f->add(atomIndexA, 0, -gradx);



- GGA部

.. code-block:: c++

    double coef_ax = 2.0 * dF_dGammaAA * gradRhoAX + dF_dGammaAB * gradRhoBX;

    double dx = dAO_dx_values[i];
    double dxdx = d2AO_dxdx_values[i];
    double rao = 0.0;
    double rdx = 0.0;
    for (int j = 0; j < numOfAOs; ++j) {
        const double Pij = P_A.get(i, j);
        rao += Pij * AO_values[j];
        rdx += Pij * dAO_dx_values[j];
    }

    gradx += 
    coef_ax * (dxdx * rao + dx * rdx) 
    + coef_ay * (dxdy * rao + dx * rdy) 
    + coef_az * (dxdz * rao + dx * rdz);


DeepMindによる交換相関項の作成 [ref:Kirkpatrick2021]_
-----------------------------------------------------------------------



参考文献
--------

.. [ref:Sousa2007] S.F. Sousa, P.A. Fernandes, M.J. Ramos, "General Performance of Density Functionals", J. Phys. Chem. A, 111, 42, 10439–10452 (2007); https://doi.org/10.1021/jp0734474
.. [ref:Johnson1993] B.G. Johnson, P.M.W. Gill, J.A. Pople, "The preformance of a family of density functional methods", J. Chem. Phys., 98(7), 5612-5626 (1993); https://doi.org/10.1063/1.464906
.. [ref:Satoko1984] C. Satoko, "Force and virial formula in the linear combination of atomic orbitals Xα method and its application to oxygen chemisorption on the Al(111) and Mg(0001) surfaces", Phys. Rev. B, 30(4), 1754-1764 (1984); https://doi.org/10.1103/PhysRevB.30.1754
.. [ref:Becke1988] A.D. Becke, "A multicenter numerical integration scheme for polyatomic molecules", J. Chem. Phys., 88(4), 2547-2553 (1988); https://doi.org/10.1063/1.454033
.. [ref:Zheng1993] Y.C. Zheng, J. Almlöf, "Density functionals without meshes and grids", Chem. Phys. Lett., 214(3-4), 397-401 (1993); https://doi.org/10.1016/0009-2614(93)85656-9
.. [ref:Zheng1996] Y.C. Zheng, J. Almlöf, "A grid-free DFT implementation of non-local functionals and analytical energy derivatives", J. Mol. Struct. (Theochem), 388, 277-284 (1996); https://doi.org/10.1016/S0166-1280(96)80040-6
.. [ref:Glaesemann1998] K.R. Glaesemann, M.S. Gordon, "Investigation of a grid-free density functional theory (DFT) approach", J. Chem. Phys., 108, 9959-9969 (1998); https://doi.org/10.1063/1.476494
.. [ref:Glaesemann1999] K.R. Glaesemann, M.S. Gordon, "Evaluation of gradient corrections in grid-free density functional theory", J. Chem. Phys. 110, 6580 (1999); https://doi.org/10.1063/1.478559
.. [ref:Glaesemann2000] K.R. Glaesemann, M.S. Gordon, "Auxiliary basis sets for grid-free density functional theory", J. Chem. Phys. 112, 10738 (2000); https://doi.org/10.1063/1.481763
.. [ref:Nakajima2006] T. Nakajima, K. Hirao, "A dual-level approach to density-functional theory", J. Chem. Phys., 124, 184108 (2006); https://doi.org/10.1063/1.2198529
.. [ref:Kirkpatrick2021] J. Kirkpatrick, B. McMorrow, D.H.P. Turban, A.L. Gaunt,J.S. Spencer, A.G.D.G. Matthews, A.Obika, L.Thiry, M.Fortunato, D.Pfau, L.R. Castellanos, S.Petersen, A.W.R. Nelson, P. Kohli, P. Mori-Sánchez, D. Hassabis, A.J. Cohen, "Pushing the frontiers of density functionals by solving the fractional electron problem", Science, 374(6573), 1385-1389 (2021), https://doi.org/10.1126/science.abj6511
