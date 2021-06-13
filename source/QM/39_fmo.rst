===================================
Fragment Molecular Orbital (FMO)法
===================================

.. math::

    \pmb{F}^{\lambda} \pmb{C}^{\lambda} = \pmb{S}^{\lambda} \pmb{C}^{\lambda} \pmb{\epsilon}^{\lambda}

    \pmb{F}^{\lambda} = \pmb{H}^{\lambda} + \pmb{G}^{\lambda}

    H^{\lambda}_{kl} = H^{core, \lambda}_{kl} + V^{\lambda}_{kl} + \sum_{i} B_{i} \langle k | \theta_{i} \rangle \langle \theta_{i} | l \rangle

    V^{\lambda}_{kl} = \sum_{K \ne \lambda}(\mu^{K}_{kl} + \nu^{K}_{kl})

    \mu^{K}_{kl} = \sum_{A \in K} \langle k |\frac{-Z_{A}}{|\pmb{r}-\pmb{R}_{A}|}| l \rangle

    \nu^{K}_{kl} = \sum_{m,n \in K} P^{K}_{mn} \langle km|ln \rangle

    P^{\lambda}_{kl} = 2\sum_{j}^{N_{occ.}} C^{\lambda *}_{kj} C^{\lambda}_{lj} 

    G^{\lambda}_{kl} = \sum_{m,n \in \lambda} P^{\lambda}_{mn} \left\{ \langle kl|mn\rangle -\frac{1}{2} \langle km|ln \rangle \right\}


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

esp-aoc近似
-----------------------------

フラグメント :math:`\lambda` から比較的近い距離 :math:`R_{min}(\lambda, K)` にある
フラグメントKの電子からの静電ポテンシャルを以下のように近似する。

.. math::

    \nu^{K}_{kl} \approx \sum_{m \in K} (\pmb{P}^{K} \pmb{S}^{K})_{mn} \langle km|lm \rangle \quad (R_{min}(\lambda, K) \geq L_{aoc})

閾値となる距離 :math:`L_{aoc}` を適切に設定する必要がある。


esp-ptc近似
-----------------------------

フラグメント :math:`\lambda` とK の距離 :math:`R_{min}(\lambda, K)` がさらに遠い場合には、
フラグメントK 内の原子A に対するMulliken電荷を用いて静電ポテンシャルを以下のように近似する。

.. math::

    Q_{A} = \sum_{m \in A} (\pmb{P}^{K} \pmb{S}^{K})_{mm}

    \nu^{K}_{kl} \approx \sum_{A \in K} \langle k | \frac{Q_{A}}{|\pmb{r}-\pmb{R}_{A}|}| l\rangle \quad (R_{min}(\lambda, K) \geq L_{ptc})

閾値となる距離 :math:`L_{ptc}` を適切に設定する必要がある。


dimer-es近似
-----------------------------

離れたフラグメントペア間のエネルギーを静電相互作用により近似する。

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
