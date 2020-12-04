grid-free法
===========


AZ法
----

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
--------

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


GGA
---

変数・記号
^^^^^^^^^^

- :math:`\gamma`

.. math::

    \gamma^{\sigma\sigma'} = \nabla\rho^{\sigma}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\sigma'}\left(\boldsymbol{r}\right) 

- :math:`x`

.. math::

    x^{\sigma} = \frac{\sqrt{\gamma^{\sigma \sigma}}}{\rho^{\sigma \frac{4}{3}}} 

- :math:`\gamma` と :math:`x` の関係

.. math::

    \gamma^{\alpha \beta} = \nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right) 

一方、

.. math::

    \begin{aligned}
    x^{\alpha}x^{\beta} 
    &= \frac{\sqrt{\gamma^{\alpha \alpha}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\beta \beta}}}{\rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\alpha}\left(\boldsymbol{r}\right)} 
    \sqrt{\nabla\rho^{\beta}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{ \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)} 
    \sqrt{\nabla\rho^{\alpha}\left(\boldsymbol{r}\right) \cdot \nabla \rho^{\beta}\left(\boldsymbol{r}\right)}}
    {\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}}} \\
    &= \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\alpha \frac{4}{3}}} \frac{\sqrt{\gamma^{\alpha \beta}}}{\rho^{\beta \frac{4}{3}}} 
    \end{aligned}

したがって

.. math::

    \begin{aligned}
    \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} &=& \sqrt{\gamma^{\alpha \beta}} \sqrt{\gamma^{\alpha \beta}} \\
    \sqrt{\gamma^{\alpha \beta}} &=& \sqrt{\rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta}} \\
    \gamma^{\alpha \beta} &=& \rho^{\alpha \frac{4}{3}} \rho^{\beta \frac{4}{3}} x^{\alpha}x^{\beta} \\
    \end{aligned} 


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

.. math::

    F_{\mu \nu}^{XC_{\alpha}} = \int \left\{ \frac{\partial f}{\partial \rho_{\alpha}} \phi_{\mu}\phi_{\mu} + \left[ 2\frac{\partial f}{\partial\gamma_{\alpha\alpha}} \nabla\rho_{\alpha} + \frac{\partial f}{\partial\gamma_{\alpha\beta}} \nabla\rho_{\beta} \right] \cdot \nabla\left( \phi_{\mu}\phi_{\mu} \right)  \right\} d\boldsymbol{r}

- 実装
  - LDA部
```
const double coef1_A = weight * roundF_roundRhoA;

double v = coef1_A * aoi * aoj;
```

  - GGA部

```
double roundF_roundGammaAA2 = 2.0 * roundF_roundGammaAA;
double coef2_AX = weight * (roundF_roundGammaAA2 * gradRhoAX +
roundF_roundGammaAB * gradRhoAX);

v += aoi * (coef2_AX * dxj + coef2_AY * dyj + coef2_AZ * dzj);
v += aoj * (coef2_AX * dxi + coef2_AY * dyi + coef2_AZ * dzi);
```

  - 加算

```
pF_A->add(i, j, v);
```


grid法でのエネルギー微分
^^^^^^^^^^^^^^^^^^^^^^^^^

.. math::

    \nabla_A E^{XC_{\alpha}} = -2 \sum_{\mu}{}'\sum_{\nu}{P^{\alpha}_{\mu \nu} \int \left\{  \frac{\partial f}{\partial \rho_{\alpha}}\phi_{\mu}\nabla\phi{\nu} + X_{\mu \nu}\left\{ 2\frac{\partial f}{\partial \gamma_{\alpha \alpha}} \nabla\rho_{\alpha} + \frac{\partial f}{\partial \gamma_{\alpha \beta}}\nabla\rho_{\beta} \right\} \right\} d \boldsymbol{r} }


.. math::

    X_{\mu \nu} = \phi_{\mu} \nabla \left( \nabla \phi_{\nu} \right)^{T} 
    + \left( \nabla \phi_{\mu} \right) \left( \nabla \phi_{\nu} \right)^{T}


- 実装
  - LDA部
```
double gradx = dF_dRhoA * dx * rao;
gradx *= -2.0 * w;

pFxc_f->add(atomIndexB, 0, gradx);
pFxc_f->add(atomIndexA, 0, -gradx);
```

  - GGA部
```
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

```


参考文献
--------

.. [ref:1] Y. C. Zheng and J. Almlöf, J. Mol. Struct.: THEOCHEM 288, 277 1996
.. [ref:2] K. R. Glaesemann, M. S. Gordon, J. Chem. Phys. 110, 6580 (1999); doi: 10.1063/1.478559
.. [ref:3] K. R. Glaesemann, M. S. Gordon, J. Chem. Phys. 112, 10738 (2000); doi: 10.1063/1.481763
