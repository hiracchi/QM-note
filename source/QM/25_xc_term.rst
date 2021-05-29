交換相関項
==========

交換相関エネルギー :math:`E^{XC(GGA)}` は以下のように与えられる。

.. math::

    E^{XC(GGA)}[\rho] = \int f\left[ \rho^{\alpha}(r), \rho^{\beta}(r), \gamma^{\alpha \alpha}(r), \gamma^{\alpha \beta}(r), \gamma^{\beta \beta}(r) \right] dr

.. math::

    \gamma^{\sigma, \sigma'}(r) = \nabla \rho^{\sigma}(\boldsymbol{r}) \cdot \nabla \rho^{\sigma'}(\boldsymbol{r})


文献によっては :math:`\gamma` の代わりに :math:`x` が使われることもある。

.. math::

    x^{\sigma} = \frac{\sqrt{\gamma^{\sigma \sigma}}}{\rho^{\sigma \frac{4}{3}}} 

この場合、

.. math::

    x^{\alpha}x^{\beta} 
    &= \frac{\sqrt{\gamma^{\alpha \alpha}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\beta \beta}}}{\rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\alpha}\left(\boldsymbol{r}\right)} 
    \sqrt{\nabla\rho^{\beta}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)} 
    \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\beta \frac{4}{3}}} 

であるので

.. math::

    \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} &= \sqrt{\gamma^{\alpha \beta}} \sqrt{\gamma^{\alpha \beta}} \\
    \sqrt{\gamma^{\alpha \beta}} &= \sqrt{\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta}} \\
    \gamma^{\alpha \beta} &= \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} \\

と読み替える。

Kohn-Sham-Rootaan方程式において、
局所密度近似(local density approximation; LDA)を含む密度勾配近似(generalized gradient approximation; GGA)の交換相関項は
以下のように求められる [ref:XC-GGA-calc]_。


.. math::
    :label: xc-gga-calc

    F^{XC, \alpha}_{pq} = \int \left[ \frac{\partial f}{\partial \rho^{\alpha}} \phi^{*}_{p}\phi_{q} 
    + \left\{ 2\frac{\partial f}{\partial\gamma^{\alpha\alpha}} \nabla\rho^{\alpha} + \frac{\partial f}{\partial\gamma^{\alpha\beta}} \nabla\rho^{\beta} \right\} \cdot \nabla\left( \phi^{*}_{p}\phi_{q} \right)  \right] d\boldsymbol{r}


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

    I = \int f(\boldsymbol{r}) d\boldsymbol{r}

多中心積分のままでは扱いにくいので、多中心積分を1中心積分に置き換える。

.. math::

    I &= \sum_{A}^{N_{atom}} \int w_{A}(\boldsymbol{r}) f(\boldsymbol{r}) d\boldsymbol{r} \\
    &\equiv \sum_{A}^{N_{atom}} I_{A}

ここで :math:`w_{A}(\boldsymbol{r})` は重み関数であり、
原子核座標 :math:`\boldsymbol{R}_{A}` から作られるVoronoi多面体 :math:`\Omega_{A}` で領域分割する [ref:Voronoi]_。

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

これにより、原子核座標 :math:`\boldsymbol{R}_{A}` 近傍の領域とそれ以外に分けられる。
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

そこでBeckeは :math:`s(\mu_{AB})` を滑らかな関数に変更した(ファジーセル法) [ref:fuzzy-cell]_ 。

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
球面積分にはLevedev求積法が用いられる。
これらの組み合わせから積分評価点 :math:`\{r_{Ai}\}` と重み係数 :math:`\{C_{i}\}` により求められる。

.. math::

    I_{A} \approx \sum_{i}^{N_{grid}} C_{i} f_{A}(\boldsymbol{r}_{Ai})

この1中心積分とファジーセル法を組み合わせて、積分値 :math:`I` が求められる。

.. math::

    I \approx \sum_{A=1}^{N_{atom}} \sum_{i=1}^{N_{grid}} C_{i} \omega_{A} (r_{Ai}) f_{A}(r_{Ai})



grid-free法
-----------


AZ法
^^^^

.. math::

    M_{pq} \left[ \rho \right] = \sum_{rs}P_{rs} \langle pq|rs \rangle \\
    \langle pq|rs \rangle = \int 
        \mathrm{g}^{*}_{p}\left(\boldsymbol{r}\right) 
        \mathrm{g}^{*}_{q}\left(\boldsymbol{r}\right) 
        \mathrm{g}_{r}\left(\boldsymbol{r}\right) 
        \mathrm{g}_{s}\left(\boldsymbol{r}\right) 
        d\boldsymbol{r} \\
    \tilde{\boldsymbol{M}} \left[ \rho \right] = \boldsymbol{V^{\dagger}} \boldsymbol{M} \left[ \rho \right] \boldsymbol{V} \\
    \tilde{\boldsymbol{M}} \left[ \rho \right] = \boldsymbol{U} \boldsymbol{\lambda} \boldsymbol{U^{\dagger}} \\
    \tilde{\boldsymbol{M}} \left[ f\left(\rho\right) \right] = \boldsymbol{U} f \left(\lambda\right) \ \boldsymbol{U^{\dagger}} \\
    \boldsymbol{M} \left[ f\left(\rho\right) \right] = \boldsymbol{SVU} f \left(\lambda\right) \left(\boldsymbol{SVU}\right)^{\dagger} 


高精度化
^^^^^^^^

.. math::

    M^{'}_{pq} \left[ \rho \right] = \sum_{rs}P_{rs} \langle p'q'|rs \rangle \\
    \langle p'q'|rs \rangle = \int 
        \mathrm{g}^{*}_{p'}\left(\boldsymbol{r}\right) 
        \mathrm{g}^{*}_{q'}\left(\boldsymbol{r}\right) 
        \mathrm{g}_{r}\left(\boldsymbol{r}\right) 
        \mathrm{g}_{s}\left(\boldsymbol{r}\right) 
        d\boldsymbol{r} \\
    \tilde{\boldsymbol{M'}} \left[ \rho \right] = \boldsymbol{{V'}^{\dagger}} \boldsymbol{M'} \left[ \rho \right] \boldsymbol{V'} \\
    \tilde{\boldsymbol{M'}} \left[ \rho \right] = \boldsymbol{U'} \boldsymbol{\lambda'} \boldsymbol{{U'}^{\dagger}} \\
    \tilde{\boldsymbol{M'}} \left[ f\left(\rho\right) \right] = \boldsymbol{U'} f' \left(\lambda \right) \ \boldsymbol{{U'}^{\dagger}} \\
    \boldsymbol{M} \left[ f\left(\rho\right) \right] = \boldsymbol{S'V'U'} f \left(\lambda'\right) \left(\boldsymbol{S'V'U'}\right)^{\dagger} \\
    {S'}_{pq'} = \int \mathrm{g}_{p}\left( \boldsymbol{r} \right) \mathrm{g}_{q'}\left( \boldsymbol{r} \right) d\boldsymbol{r} 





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

    \int \psi_{p} \left(\frac{\nabla \rho}{\rho^{4/3}} \right) \psi_{q} d\boldsymbol{r} = 3 \left[\int \psi_{p} \rho^{1/3} \nabla \psi_{q} d\boldsymbol{r} - \int \psi_{p} \nabla(\rho^{1/3}  \psi_{q}) d\boldsymbol{r} \right]


force
-----

grid法でのFock行列要素
^^^^^^^^^^^^^^^^^^^^^^

- LDA部

.. code-block:: c++

    const double coef1_A = weight * roundF_roundRhoA;

    double v = coef1_A * aoi * aoj;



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

    \nabla_A E^{XC_{\alpha}} = -2 \sum_{\mu}{}'\sum_{\nu}{P^{\alpha}_{\mu \nu} \int \left\{  \frac{\partial f}{\partial \rho_{\alpha}}\phi_{\mu}\nabla\phi{\nu} + X_{\mu \nu}\left\{ 2\frac{\partial f}{\partial \gamma_{\alpha \alpha}} \nabla\rho_{\alpha} + \frac{\partial f}{\partial \gamma_{\alpha \beta}}\nabla\rho_{\beta} \right\} \right\} d \boldsymbol{r} }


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




参考文献
--------

.. [ref:XC-GGA-calc] B.G. Johnson, P.M.W. Gill, J.A. Pople, "The preformance of a family of density functional methods", J. Chem. Phys., 98, p.5612 (1993).
.. [ref:Voronoi] C. Satoko, Phys. Rev. B, 30, p.1754 (1984)
.. [ref:fuzzy-cell] A.D. Becke, J. Chem. Phys., 88, p.2547 (1988)
.. [ref:1] Y. C. Zheng and J. Almlöf, J. Mol. Struct.: THEOCHEM 288, 277 1996
.. [ref:2] K. R. Glaesemann, M. S. Gordon, J. Chem. Phys. 110, 6580 (1999); doi: 10.1063/1.478559
.. [ref:3] K. R. Glaesemann, M. S. Gordon, J. Chem. Phys. 112, 10738 (2000); doi: 10.1063/1.481763
