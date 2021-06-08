===================================
Fragment Molecular Orbital (FMO)法
===================================

FMO2法
=============================

フラグメント・モノマー(I)、フラグメント・ダイマー(IJ)のハミルトニアン演算子を以下のようにあらわす。

.. math::

    \hat{H}_{I} = \sum_{i \in I} \left\{ -\frac{1}{2}\delta_{i} -\sum_{A}\frac{Z_{A}}{|\pmb{r}_{i} - \pmb{R}_{A}|} + \sum_{J \ne I}^{N_{f}} d\pmb{r}'\frac{\rho_{J}(\pmb{r})}{|\pmb{r}_{i}-\pmb{r}'|} \right\} 
    + \sum_{i \in I} \sum_{i > j \in I}\frac{1}{|\pmb{r}_{i}-\pmb{r}_{j}|}

.. math::

    \hat{H}_{IJ} = \sum_{i \in I,J} \left\{ -\frac{1}{2}\delta_{i} -\sum_{A}\frac{Z_{A}}{|\pmb{r}_{i} - \pmb{R}_{A}|} + \sum_{K \ne I,J}^{N_{f}} d\pmb{r}'\frac{\rho_{K}(\pmb{r})}{|\pmb{r}_{i}-\pmb{r}'|} \right\} 
    + \sum_{i \in I,J} \sum_{i > j \in I,J}\frac{1}{|\pmb{r}_{i}-\pmb{r}_{j}|}

ここで :math:`I, J, K` はフラグメントをあらわし、 :math:`\rho_{J}(\pmb{r})` はフラグメント :math:`J` に含まれる電子の座標 :math:`\pmb{r}'` 上での電子密度をあらわす。

各フラグメント・モノマー、ダイマーのエネルギーと波動関数は以下のようにして求める。

.. math::

    \hat{H}_{I} \Psi_{I} = E_{I} \Psi_{I}

    \hat{H}_{IJ} \Psi_{IJ} = E_{IJ} \Psi_{IJ}

FMO2法では、全体の電子のエネルギーと電子密度は以下のようにして近似して求められる。

.. math::

    E \approx \sum_{I>J}E_{IJ} - (N_{f} - 2)\sum_{I}E_{I}

    \rho_{\pmb{r}} \approx \sum_{I>J}\rho_{IJ}(\pmb{r}) - (N_{f} - 2)\sum_{I}\rho(\pmb{r})


IFIE
=============================

FMO2法における全体の電子のエネルギーを以下のように書き換える。

.. math::

    E^{\mathrm{FMO2}} &= \sum_{I>J}E_{IJ} - (N_{f}-2)\sum_{I}E_{I} \\
    &= \sum_{I>J}(E_{IJ} - E_{I} - E_{J}) + \sum_{I}E_{I} \\
    &= \sum_{I>J}(E^{'}_{IJ} - E^{'}_{I} - E^{'}_{J}) + \sum_{I>J}(V_{IJ} - V_{I} - V_{J}) + \sum_{I}E^{'}_{I} + \sum_{I}V_{I} \\
    &= \sum_{I}E^{'}_{I} + \sum_{I>J}\left\{ \Delta E^{'}_{IJ} + tr(\Delta \pmb{P}^{IJ} \pmb{V}^{IJ}) \right\}

ここで

.. math::

    E^{'}_{\lambda} &= E_{\lambda} - V_{\lambda} 

    V_{\lambda} &= tr(\pmb{P}^{\lambda} \pmb{V}^{\lambda})

    \Delta E^{'}_{IJ} &= E^{'}_{IJ} - E^{'}_{I} - E^{'}_{J}

    \Delta P^{IJ}_{kl} &= P^{IJ}_{kl} - (P^{I}_{kl} \oplus P^{J}_{kl})

.. math::

    P^{I}_{kl} \oplus P^{J}_{kl} = \left\{
    \begin{array}{ll}
    P^{I}_{kl} + P^{J}_{kl} & (k,l \in I,J) \\
    P^{I}_{kl} & (k,l \in I \quad \mathrm{and} \quad k,l \notin J) \\
    P^{J}_{kl} & (k,l \notin I \quad \mathrm{and} \quad k,l \in J) \\
    0 & (k,l \notin I,J) 
    \end{array}
    \right.

と定義する。

.. math::

    \Delta \tilde{E}_{IJ} = \Delta E^{'}_{IJ} + tr(\Delta \pmb{P}^{IJ} \pmb{V}^{IJ} )

はフラグメント :math:`I, J` 間の相互作用エネルギーをあらわしている。
これをフラグメント間相互作用エネルギー (Inter-Fragment Interaction Energy; IFIE) とよぶ。


FMO計算の高速化
=============================

dimer-es近似
-----------------------------

.. math::

    E^{'}_{IJ} \approx E^{'}_{I} + E^{'}_{J} + tr(\pmb{P}^{I} \pmb{u}^{J}) + tr(\pmb{P}^{J} \pmb{u}^{I})
    + \sum_{k,l \in I} \sum_{m,n \in J} P^{I}_{kl} P^{J}_{mn} \langle km|ln\rangle



参考文献
=============================

.. [ref:FMO_1] K. Kitaura, T. Sawai, T. Asada, T. Nakano, M. Uebayasi, Chem. Phys. Lett., 312, 319 (1999).
.. [ref:FMO_2] K. Kitaura, E. Ikeo, T. Asada, T. Nakano, M. Uebayasi, Chem. Phys. Lett., 313, 701 (1999).
.. [ref:FMO_3] T. Nakano, T. Kaminuma, T. Sato, Y. Akiyama, M. Uebayasi, K. Kitaura, Chem. Phys. Lett., 318, 614 (2000).
.. [ref:FMO_4] D.G. Fedrov, T. Nagata, K. Kitaura, Phys. Chem. Chem. Phys., 14, 7562 (2012).
.. [ref:FMO2] S. Tanaka, Y. Mochizuki, Y. Komeiji, Y. Okiyama, K. Fukuzawa, Phys. Chem. Chem. Phys., 16, 10310 (2014).
