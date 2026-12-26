constrained DFT法
=================

constrained DFT法では、電子密度に次の制約条件を課して計算を行う [ref:Wu2006]_ 。


.. math::
    :label: eq1

    \sum_{\sigma}{\int w^{\sigma}_{k}(\mathbf{r}) \rho_{\sigma}(\boldsymbol{r})} - N_{k} = 0


ここで :math:`\sigma` は :math:`\alpha` または :math:`\beta` スピンをあらわす。
また、 :math:`w_{k}` は制限属性によって定義される重み関数であり、 :math:`N_{k}` は定数である。

:math:`\rho_{\sigma}` はKohn-Shamスキーム中で以下の式により計算される。

.. math::

    \rho_{\sigma} = \sum_{i}^{N_{\sigma}}{|\phi_{i \sigma}(\boldsymbol{r})|^{2}}


なお、 :math:`\phi_{i \sigma}` は :math:`i` 番目の分子軌道、 :math:`N_{\sigma}` は :math:`\sigma` 電子数をあらわす。
また :math:`\rho_{\alpha}` と :math:`\rho_{\beta}` の和は 全電子密度 :math:`\rho` をあらわす。


複数の制限項目を満たしつつエネルギーを最小化するためには、
Lagrangeの未定乗数法により、以下の関数の停留点を求めれば良い
(電子密度 :math:`\rho` については最小化し、未定乗数 :math:`V_{k}` については最大化する)。

.. math::

    W[\rho, \{ V_{k} \} ] = E[\rho] + \sum_{k}^{m}{V_{k}[ \sum_{\sigma}{\int w_{k}^{\sigma}(\boldsymbol{r}) \rho_{\sigma}(\boldsymbol{r}) d \boldsymbol{r} - N_{k} }]}


Kohn-Shamスキームでは、 :math:`E[\rho]` は以下のように求められる。

.. math::

    E[\rho] = \sum_{\sigma} \sum_{i}^{N_{\sigma}} \langle \phi_{i \sigma} | - \frac{1}{2} {\nabla}^{2} | \phi_{i \sigma} \rangle + \int d\boldsymbol{r} \nu_{n}(\boldsymbol{r}) \rho(\boldsymbol{r}) + J[\rho] + E_{XC}[\rho_{\alpha}, \rho_{\beta}]


ここで :math:`J` はクーロンエネルギー、 :math:`E_{XC}` は交換相関エネルギー、 :math:`\nu_{n}` は外場(ポテンシャル)をあらわす。


正規化された軌道に関する定常方程式 :math:`W` は以下のようになる。

.. math::
    :label: eq4

    [-\frac{1}{2} \nabla^{2} + \nu_{n}(\boldsymbol{r}) + \int{\frac{\rho(\boldsymbol{r}')}{|\boldsymbol{r}-\boldsymbol{r}'|}}d\boldsymbol{r}' + \nu_{XC \sigma}(\boldsymbol{r}) + \sum_{k}^{m}{V_{k} w_{k}^{\sigma}(\boldsymbol{r})} ] \phi_{i \sigma} = \epsilon_{i \sigma} \phi_{i \sigma}


式 は :eq:`eq4` は 式 :eq:`eq1` とともに解くことにより、 :math:`V_{k}` および :math:`\phi_{i}` が得られる。


参考文献
--------

.. [ref:Wu2006] Q. Wu and T. Van Voorhis, JCTC, 2, 765-774, (2006).

