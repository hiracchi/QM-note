===================================
Fragment Molecular Orbital (FMO)法
===================================

FMO法は巨大系を小さなフラグメントに分割し、
並列計算することで全系のエネルギーおよびフラグメント間の相互作用を求める方法である [ref:Kitaura1]_ [ref:Kitaura2]_ [ref:Nakano1]_ [ref:Fedorov1]_ [ref:Tanaka1]_ 。
FMO2法では、46残基のcrambinの全エネルギーの精度が 1 kcal/mol 以下の精度で得られることが報告されている [ref:Nakano2]_ 。


FMO2法
=============================

FMO2法 [ref:Tanaka1]_ において、
フラグメント・モノマー(I)、フラグメント・ダイマー(IJ)のハミルトニアン演算子を以下のようにあらわす。

.. math::

    \hat{H}_{I} = \sum_{i \in I} \left\{ -\frac{1}{2}\Delta_{i} -\sum_{A}\frac{Z_{A}}{|\pmb{r}_{i} - \pmb{R}_{A}|} + \sum_{J \ne I}^{N_{f}} \int d\pmb{r}'\frac{\rho_{J}(\pmb{r}')}{|\pmb{r}_{i}-\pmb{r}'|} \right\} 
    + \sum_{i \in I} \sum_{j > i \in I}\frac{1}{|\pmb{r}_{i}-\pmb{r}_{j}|}

.. math::

    \hat{H}_{IJ} = \sum_{i \in I,J} \left\{ -\frac{1}{2}\Delta_{i} -\sum_{A}\frac{Z_{A}}{|\pmb{r}_{i} - \pmb{R}_{A}|} + \sum_{K \ne I,J}^{N_{f}} \int d\pmb{r}'\frac{\rho_{K}(\pmb{r}')}{|\pmb{r}_{i}-\pmb{r}'|} \right\} 
    + \sum_{i \in I,J} \sum_{j > i \in I,J}\frac{1}{|\pmb{r}_{i}-\pmb{r}_{j}|}

ここで :math:`I, J, K` はフラグメントをあらわし、 :math:`\rho_{J}(\pmb{r})` はフラグメント :math:`J` に含まれる電子の座標 :math:`\pmb{r}'` 上での電子密度をあらわす。

各フラグメント・モノマー、ダイマーのエネルギーと波動関数は以下のようにして求める。

.. math::

    \hat{H}_{I} \Psi_{I} = E_{I} \Psi_{I}

    \hat{H}_{IJ} \Psi_{IJ} = E_{IJ} \Psi_{IJ}

FMO2法では、全体の電子のエネルギーと電子密度は以下のようにして近似して求められる。

.. math::

    E \approx \sum_{I>J}E_{IJ} - (N_{f} - 2)\sum_{I}E_{I}

    \rho(\pmb{r}) \approx \sum_{I>J}\rho_{IJ}(\pmb{r}) - (N_{f} - 2)\sum_{I}\rho_{I}(\pmb{r})


閉殻系のHartree-Fock-Roothaan方程式は以下のようになる。

.. math::

    \pmb{F}^{\lambda} \pmb{C}^{\lambda} = \pmb{S}^{\lambda} \pmb{C}^{\lambda} \pmb{\epsilon}^{\lambda}

ここで :math:`\lambda` は計算領域( :math:`\lambda=I, IJ` )をあらわす。
Fock行列は以下のようにあらわされる。

.. math::

    \pmb{F}^{\lambda} = \pmb{H}^{\lambda} + \pmb{G}^{\lambda}

行列要素は以下の通りである。

.. math::

    H^{\lambda}_{pq} = H^{core, \lambda}_{pq} + V^{\lambda}_{pq} + \sum_{i} B_{i} \langle p | \theta_{i} \rangle \langle \theta_{i} | q \rangle

    H^{core, \lambda}_{pq} = \int \phi^{*}_{p}(\pmb{r}) \hat{h} \phi_{q}(\pmb{r}) d\pmb{r} = \langle p|\pmb{h}|q\rangle

    V^{\lambda}_{pq} = \sum_{K \ne \lambda}(\mu^{K}_{pq} + \nu^{K}_{pq})

    \mu^{K}_{pq} = \sum_{A \in K} \langle p |\frac{-Z_{A}}{|\pmb{r}-\pmb{R}_{A}|}| q \rangle

    \nu^{K}_{pq} = \sum_{r,s \in K} P^{K}_{rs} \langle pq|rs \rangle

    P^{\lambda}_{pq} = 2\sum_{i}^{N_{occ.}} C^{\lambda *}_{pi} C^{\lambda}_{qi} 

    G^{\lambda}_{pq} = \sum_{r,s \in \lambda} P^{\lambda}_{rs} \left\{ \langle pq|rs \rangle -\frac{1}{2} \langle pr|qs \rangle \right\}


:math:`\pmb{H}^{core, \lambda}` はフラグメント :math:`\lambda` 内の1電子項、
:math:`\pmb{G}^{\lambda}` はフラグメント :math:`\lambda` 内の2電子項である。
:math:`\pmb{V}^{\lambda}` はフラグメント :math:`\lambda` 外からの静電相互作用(場)をあらわし、
:math:`\mu^{K}` はフラグメント :math:`K` からの核-電子クーロン相互作用、
:math:`\nu^{K}` はフラグメント :math:`K` からの電子-電子クーロン相互作用をあらわす。
:math:`H^{\lambda}` の第3項における :math:`|\theta_{i} \rangle \langle \theta_{i}|` は
フラグメント分割処理に必要な軌道を抜き出す射影演算子である。

FMO2法をさらに発展させたFMO3法、FMO4法 [ref:Nakano3]_ も開発されている。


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

さらに、IFIEを静電相互作用、交換斥力、分散力、電荷移動相互作用などに分けて解析する
PIEDA (pair interaction energy decomposition analysis) [ref:Fedorov2]_ も開発されている。

FMO計算の高速化
=============================

esp-aoc近似
-----------------------------

フラグメント :math:`\lambda` から比較的近い距離 :math:`R_{min}(\lambda, K)` にある
フラグメントKの電子からの静電ポテンシャルを以下のように近似する。

.. math::

    \nu^{K}_{kl} \approx \sum_{m \in K} (\pmb{P}^{K} \pmb{S}^{K})_{mm} \langle kl|mm \rangle \quad (R_{min}(\lambda, K) \geq L_{aoc})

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
    + \sum_{k,l \in I} \sum_{m,n \in J} P^{I}_{kl} P^{J}_{mn} \langle kl|mn \rangle





参考文献
=============================

.. [ref:Kitaura1] K. Kitaura, T. Sawai, T. Asada, T. Nakano, M. Uebayasi, "Pair interaction molecular orbital method: an approximate computational method for molecular interactions", Chem. Phys. Lett., 312(2-4), 319-324 (1999); https://doi.org/10.1016/S0009-2614(99)00937-9
.. [ref:Kitaura2] K. Kitaura, E. Ikeo, T. Asada, T. Nakano, M. Uebayasi, "Fragment molecular orbital method: an approximate computational method for large molecules", Chem. Phys. Lett., 313(3-4), 701-706 (1999); https://doi.org/10.1016/S0009-2614(99)00874-X
.. [ref:Nakano1] T. Nakano, T. Kaminuma, T. Sato, Y. Akiyama, M. Uebayasi, K. Kitaura, "Fragment molecular orbital method: application to polypeptides", Chem. Phys. Lett., 318(6), 614-618 (2000); https://doi.org/10.1016/S0009-2614(00)00070-1
.. [ref:Fedorov1] D.G. Fedorov, T. Nagata, K. Kitaura, "Exploring chemistry with the fragment molecular orbital method", Phys. Chem. Chem. Phys., 14(21), 7562-7577 (2012); https://doi.org/10.1039/C2CP23784A
.. [ref:Tanaka1] S. Tanaka, Y. Mochizuki, Y. Komeiji, Y. Okiyama, K. Fukuzawa, "Electron-correlated fragment-molecular-orbital calculations for biomolecular and nano systems", Phys. Chem. Chem. Phys., 16(22), 10310-10344 (2014); https://doi.org/10.1039/C4CP00316K
.. [ref:Nakano2] T. Nakano, T. Kaminuma, T. Sato, K. Fukuzawa, Y. Akiyama, M. Uebayasi, K. Kitaura, "Fragment molecular orbital method: use of approximate electrostatic potential", Chem. Phys. Lett., 351(5-6), 475-480 (2002); https://doi.org/10.1016/S0009-2614(01)01416-6
.. [ref:Fedorov2] D.G. Fedorov, K. Kitaura, "Pair interaction energy decomposition analysis", J. Comput. Chem., 28, 222-237 (2007); https://doi.org/10.1002/jcc.20496
.. [ref:Nakano3] T. Nakano, Y. Mochizuki, K. Yamashita, C. Watanabe, K. Fukuzawa, K. Segawa, Y. Okiyama, T. Tsukamoto, S. Tanaka, "Development of the four-body corrected fragment molecular orbital (FMO4) method", Chem. Phys. Lett., 523, 128-133 (2012); https://doi.org/10.1016/j.cplett.2011.12.004

