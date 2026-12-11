=============================
密度汎関数法
=============================

関数を変数に取る関数を汎関数とよぶ。

密度汎関数法の理論
=============================

密度汎関数法は、
Hohenberg-Kohnの定理
(1. 基底状態の物理量は基底状態の電子密度の汎関数としてあらわすことができる、
2. 電子密度を試行関数とする変分原理を満足する)
に基づく電子状態計算法である。

密度汎関数法では全エネルギーを密度 :math:`\rho(r)` の汎関数として
以下のように書きあらわすことができる。

.. math::
    
    E[\rho] &= T[\rho] + V_{ee}[\rho] + \int V_{ne}(r) \rho(r) dr \\
    &\equiv F[\rho] + \int V_{ne}(r) \rho(r) dr

変分原理によれば、基底状態の密度分布関数 :math:`\rho(r)` は最小の :math:`E[\rho]` を与える。

拘束条件

.. math::

    \int \rho(r) dr = N_{elec}

において、全エネルギー :math:`E[\rho]` を最小化すればよい。
:math:`\mu` を未定乗数としてLagrangeの未定乗数法を用いると

.. math::

    \Omega[\rho] = E[\rho] - \mu \left( \int \rho(r) dr - N_{elec} \right)

の変分

.. math::

    \frac{\delta \Omega[\rho]}{\delta \rho} = 0

を考えればよい。以上より変分のEuler方程式

.. math::
    :label: euler-eq

    \mu &= \frac{\delta E[\rho]}{\delta \rho} \\
    &= \frac{\delta F[\rho]}{\delta \rho} + V_{ne}

が得られる。


Kohn-Sham理論
=============================

Kohn-Sham理論は密度汎関数理論に基づく計算法として広く用いられている。
密度分布関数による運動エネルギー汎関数の表式をあきらめ、
密度を表現するKohn-Sham軌道(Hartree-Fock法に類似した単一のSlater行列式)を用いて運動エネルギーを求めた。

ここで、
真の運動エネルギー :math:`T[\rho]` とKohn-Sham軌道を用いた運動エネルギー :math:`T_{s}[\rho]` 、
核-電子間クーロンエネルギー :math:`V_{ne}[\rho]` 、
真の電子-電子間クーロンエネルギー :math:`V_{ee}[\rho]` 、および古典的(電磁気学的)な電子間クーロンエネルギー :math:`J[\rho]` を定義する。

.. math::

    & T[\rho] = \sum_{i=1}^{N_{elec}} \langle \Psi[\rho] | -\frac{1}{2}\Delta(i) | \Psi[\rho] \rangle \\
    & T_{s}[\rho] = \sum_{i=1}^{N_{elec}} \langle \phi[\rho] | -\frac{1}{2}\Delta(i) | \phi[\rho] \rangle \\
    & E_{ne}[\rho] = \sum_{A=1}^{N_{atom}} \int \frac{\rho(r) Z_{A}}{|r - R_{A}|} dr 
    \equiv \int V_{ne}(r) \rho(r) dr \\
    & V_{ee}[\rho] = \sum_{i=1}^{N_{elec}} \sum_{j>i}^{N_{elec}} \langle \Psi[\rho] |\frac{1}{|r_{i} - r_{j}|}| \Psi[\rho] \rangle \\
    & J[\rho] = \frac{1}{2} \int \rho(r) |\frac{1}{|r - r'|}| \rho(r') drdr'

これらを用いて核間クーロン反発エネルギーを除く全エネルギーは以下のようにあらわすことができる。

.. math::

    E[\rho] &= T[\rho] + E_{ne}[\rho] + V_{ee}[\rho] \\
    &= T_{s}[\rho] + E_{ne}[\rho] + J[\rho] + E_{XC}[\rho]

ここで :math:`E_{XC}[\rho]` は以下のように定義される。

.. math::

    E_{XC}[\rho] \equiv T[\rho] - T_{s}[\rho] + V_{ee}[\rho] - J[\rho]

:math:`E_{XC}[\rho]` は交換相関エネルギーとよばれる。
上式からわかるように、
真の電子間クーロンエネルギーと古典的なクーロンエネルギーの差の他に、
真の運動エネルギーと運動エネルギー汎関数の誤差も含む。

これより Euler方程式(:eq:`euler-eq` )は以下のようになる。

.. math::

    \mu = \frac{\delta T_{s}[\rho]}{\delta \rho} + V_{ne}(r) + \int \frac{\rho'}{|r-r'|}dr' + \frac{\delta E_{XC}[\rho]}{\delta \rho} 


ここで

.. math::

    \mu_{XC}(r) = \frac{\delta E_{XC}[\rho]}{\delta \rho}

は交換相関ポテンシャルとよばれる。

Kohn-Sham方程式は、Slater行列式の規格直交条件のもと、
正準Hartree-Fock方程式と類似した1電子方程式として得られる(制限付きKohn-Sham方程式; restricted KS)。

.. math::

    \left[ -\frac{1}{2} -\sum_{A}^{N_{atom}}\frac{Z_{A}}{|r-R_{A}|} + \int \frac{\rho(r)}{|r-r'|} dr + \mu_{XC} \right]\phi_{i}(r) = \epsilon_{i}\phi_{i}(r)

:math:`\alpha` スピン、 :math:`\beta` スピンの方程式を分離する場合は、

.. math::

    \left[ -\frac{1}{2} -\sum_{A}^{N_{atom}}\frac{Z_{A}}{|r-R_{A}|} + \int \frac{\rho(r)}{|r-r'|} dr + \mu_{XC}^{\sigma} \right]\phi_{i}^{\sigma}(r) = \epsilon_{i}^{\sigma}\phi_{i}^{\sigma}(r)

として得られる(非制限Kohn-Sham方程式; unrestricted KS)。
Kohn-Sham方程式は正準Hartree-Fock方程式と同様に解くことができる。


Kohn-Sham-Roothaan方程式
=============================

Kohn-Sham-Roothaan方程式はHartree-Fock-Roothaan方程式と同様に得られる。
行列表現は

.. math::

    F^{\sigma} C^{\sigma} = SC^{\sigma} \epsilon^{\sigma}

であり、その要素は

.. math::

    F_{pq}^{\sigma} = h_{pq} + \sum_{rs}P_{rs} \langle pq|rs \rangle + \mu^{XC, \sigma}_{pq}

ここで

.. math::

    \mu^{XC, \sigma}_{pq} = \int g^{*}_{p}(r) \mu_{XC}^{\sigma}(r) g_{q}(r) dr

である。
Kohn-Sham-Roothaan方程式は、Hartree-Fock-Roothaan方程式に交換相関項が含まれた、類似の行列方程式になっている。
Kohn-Sham-Roothaan法における全エネルギーは以下のようにして得られる。

.. math::

    E = \sum_{pq}P_{pq}h_{pq} + \sum_{pqrs}P_{pq}P_{rs} \langle pq|rs \rangle + E_{XC} + \sum_{A=1}^{N_{atom}}\sum_{B>A}^{N_{atom}}\frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}


交換相関汎関数
=============================

Kohn-Sham理論のシミュレーション精度は、交換相関汎関数の品質にかかっている。
交換汎関数、相関汎関数についてさまざまな汎関数が提案されている。

局所密度近似(local density approximation; LDA)
----------------------------------------------

交換相関エネルギー汎関数 :math:`E^{XC(LDA)}` は以下のように与えられる。

.. math::

    E^{XC(LDA)}[\rho] = \int f\left[ \rho^{\alpha}(r), \rho^{\beta}(r) \right] dr

つまり、交換相関エネルギー汎関数は局所的な電子密度のみで与えられる。
交換エネルギー汎関数としては、Dirac-Slater交換エネルギー汎関数(S交換汎関数) [ref:Dirac1930]_ [ref:Slater1951]_ が有名である。

.. math::

    E^{X(S) P}(\rho) = -\frac{3}{4} \left( \frac{3}{\pi} \right)^{\frac{1}{3}} \rho^{\frac{4}{3}}

    E^{X(S) F}(\rho) = {2}^{\frac{1}{3}} E^{X(S) P}(\rho)

ここで :math:`E^{P}(\rho)` 、 :math:`E^{F}(\rho)` はそれぞれ常磁性、強磁性の(交換相関)エネルギー汎関数をあらわす。


一方、相関エネルギー汎関数としては Vosko-Wilk-Nusair 相関エネルギー汎関数(VWN相関汎関数) [ref:Vosko1980]_ が有名である。

.. math::

    E^{C(VWN) P,F}(\rho) = A_{P, F} \left\{ ln{\frac{x^{2}}{X_{P, F}(x)}} + \frac{2b_{P, F}}{Q_{P, F}} \tan^{-1}{\frac{Q_{P,F}}{2x + b_{P,F}}} \right. \\
    \left. - \frac{b_{P,F} a_{P, F}}{X_{P, F}(a_{P,F})} \left[ ln\frac{(x - a_{P,F})^{2}}{X_{P,F}(x)} + \frac{2(b_{P,F} + 2a_{P,F})}{Q_{P,F}} \tan^{-1}{\frac{Q_{P,F}}{2x + b_{P,F}}} \right] \right\}

.. math::

    \frac{4 \pi}{3} r_{S}^{3} = \frac{1}{\rho}

    x = \sqrt{r_{S}}

    X_{P,F}(x) = x^{2} + b_{P,F} x + C_{P,F}

    Q_{P, F} = \sqrt{4C_{P,F} - b_{P,F}^{2}}


ここで :math:`A_{P,F}` 、 :math:`a_{P,F}` 、 :math:`b_{P,F}` 、 :math:`C_{P,F}` はパラメータである。


一般化勾配近似(generalized gradient approximation; GGA)
--------------------------------------------------------

汎関数の表現として、密度だけでなくその1階微分(勾配)の情報も加味して
シミュレーション精度を上げよう(補正しよう)とする試みである。


交換相関エネルギー汎関数 :math:`E^{XC(GGA)}` は一般的に以下のように与えられる [ref:Johnson1993]_ 。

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

GGAの交換エネルギー汎関数としては、Beckeの交換汎関数(B88交換汎関数)がよく用いられている [ref:Becke1988]_ 。

.. math::

    f^{B88} = \rho^{\alpha \frac{4}{3}} g^{B88}(x^{\alpha}) + \rho^{\beta \frac{4}{3}} g^{B88}(x^{\beta})

.. math::

    \frac{\partial f^{B88}}{\partial \rho^{\alpha}} = \frac{4}{3} \rho^{\sigma \frac{1}{3}} \left\{ g^{B88}(x^{\sigma}) - x^{\sigma} g'^{B88}(x^{\sigma}) \right\}

.. math::

    \frac{\partial f^{B88}}{\partial \gamma^{\alpha \alpha}} = \frac{1}{2} \frac{g'^{B88}(x^{\sigma})}{\sqrt{\gamma^{\sigma \sigma} }}

.. math::

    g^{B88}(x) = -\frac{3}{2} \left( \frac{3}{4 \pi} \right)^{\frac{1}{3}} - \frac{b x^{2}}{1 + 6bx \sinh^{-1} x}

.. math::

    g'^{B88}(x) = \frac{6b^{2}x^{2} \left\{  \frac{x}{\sqrt{x^{2}+1}} + \sinh^{-1} x \right\} -2bx\left( 1+6bx \sinh^{-1}x \right) } {\left( 1+6bx \sinh^{-1} x \right)^{2}}

また、GGAの交換エネルギー汎関数としては、Lee-Yang-Parrの相関エネルギー汎関数(LYP相関汎関数) [ref:Lee1988]_ が広く用いられている。

.. math::

    f^{LYP} = - \frac{4a}{1+d\rho^{-1/3}} \frac{\rho^{\alpha} \rho^{\beta}}{\rho} 
    -2^{11/3} \frac{3}{10} \left( 3 \pi^{2} \right)^{2/3} ab\omega(\rho) \rho^{\alpha} \rho^{\beta} \left( \rho^{\alpha \frac{8}{3}} + \rho^{\beta \frac{8}{3}} \right)
    +\frac{\partial f^{LYP}}{\partial \gamma^{\alpha \alpha}} \gamma^{\alpha \alpha}
    +\frac{\partial f^{LYP}}{\partial \gamma^{\alpha \beta }} \gamma^{\alpha \beta }
    +\frac{\partial f^{LYP}}{\partial \gamma^{\beta  \beta }} \gamma^{\beta \beta  }

.. math::

    \frac{\partial f^{LYP}}{\partial \gamma^{\alpha \alpha}} = -ab\omega(\rho) \left[ \frac{1}{9} \rho^{\alpha} \rho^{\beta} \left\{ 1-3\delta(\rho) -\left\{ \delta(\rho) - 11 \right\}\frac{\rho^{\alpha}}{\rho} \right\} - \rho^{\beta^{2}} \right]

.. math::

    \frac{\partial f^{LYP}}{\partial \gamma^{\beta  \beta }} = -ab\omega(\rho) \left[ \frac{1}{9} \rho^{\alpha} \rho^{\beta} \left\{ 1-3\delta(\rho) -\left\{ \delta(\rho) - 11 \right\}\frac{\rho^{\beta }}{\rho}  \right\} - \rho^{\alpha^{2}} \right]

.. math::

    \frac{\partial f^{LYP}}{\partial \gamma^{\alpha \beta }} = -ab\omega(\rho) \left[ \frac{1}{9} \left\{ 47 - 7\delta(\rho) \right\} -\frac{4}{3}\rho^{2} \right]

.. math::

    \omega(\rho) = \frac{e^{-c \rho^{-1/3}}}{1+d\rho^{-1/3}} \rho^{-11/3}

.. math::

    \delta(\rho) = c\rho^{-1/3} + \frac{d\rho^{-1/3}}{1+d\rho^{-1/3}}


微分形は以下の通り。

.. math::

    \frac{\partial f^{LYP}}{\partial \rho^{\alpha}} = -\frac{4a}{1+d\rho^{-1/3}} \frac{\rho^{\alpha} \rho^{\beta}}{\rho} 
    \left( \frac{1}{3} \frac{d\rho^{-4/3}}{1+d\rho^{-1/3}} +\frac{1}{\rho^{\alpha}} -\frac{1}{\rho} \right) \\
    -2^{11/3} \frac{3}{10}\left(3\pi^{2}\right)^{2/3} ab \left\{ \omega'(\rho) \rho^{\alpha} \rho^{\beta} \right( \rho^{\alpha \frac{8}{3}} + \rho^{\beta \frac{8}{3}} \left) +\omega(\rho) \rho^{\beta}\left( \frac{11}{3}\rho^{\alpha \frac{8}{3}} + \rho^{\beta \frac{8}{3}} \right) \right\} \\
    +\frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial\gamma^{\alpha \alpha}}\gamma^{\alpha \alpha}
    +\frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial\gamma^{\alpha \beta }}\gamma^{\alpha \beta }
    +\frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial\gamma^{\beta  \beta }}\gamma^{\beta  \beta }

.. math::

    \frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial \gamma^{\alpha \alpha}} =
    \frac{\omega'(\rho)}{\omega(\rho)} \frac{\partial f^{LYP}}{\partial \gamma^{\alpha \alpha}}
    -ab\omega(\rho) \left[ \frac{1}{9}\rho^{\beta} \left\{ 1-3\delta(\rho) - \left\{ \delta(\rho) -11 \right\} \frac{\rho^{\alpha}}{\rho} \right\} \right]
    -\frac{1}{9}\rho^{\alpha}\rho^{\beta} \left\{ \left( 3+\frac{\rho^{\alpha}}{\rho} \right) \delta'(\rho) + \left\{ \delta(\rho) -11 \right\} \frac{\rho^{\beta}}{\rho^{2}} \right\}

.. math::

    \frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial \gamma^{\alpha \alpha}} =
    \frac{\omega'(\rho)}{\omega(\rho)} \frac{\partial f^{LYP}}{\partial \gamma^{\alpha \alpha}}
    -ab\omega(\rho) \left[ \frac{1}{9}\rho^{\beta} \left\{ 1-3\delta(\rho) - \left\{ \delta(\rho) -11 \right\} \frac{\rho^{\alpha}}{\rho} \right\} \right]
    -\frac{1}{9}\rho^{\alpha}\rho^{\beta} \left\{ \left( 3+\frac{\rho^{\alpha}}{\rho} \right) \delta'(\rho) + \left\{ \delta(\rho) -11 \right\} \frac{\rho^{\beta}}{\rho^{2}} \right\}

.. math::

    \frac{\partial^{2} f^{LYP}}{\partial \rho^{\alpha} \partial \gamma^{\alpha \beta}} =
    \frac{\omega'(\rho)}{\omega(\rho)} \frac{\partial f^{LYP}}{\partial \gamma^{\alpha \beta}}
    -ab\omega(\rho) \left[ \frac{1}{9}\rho^{\beta}\left\{ 47-7\delta(\rho)\right\} -\frac{7}{9}\rho^{\alpha}\rho^{\beta}\delta'(\rho) -\frac{8}{3}\rho \right]

.. math::

    \omega'(\rho) = -\frac{1}{3} \rho^{-4/3} \omega(\rho) \left( 11\rho^{1/3} -c -\frac{d}{1+d\rho^{-1/3}} \right)

.. math::

    \delta'(\rho) = \frac{1}{3} \left\{ \frac{d^{2} \rho^{-5/3}}{(1+d\rho^{-1/3})^{2}} -\frac{\delta(\rho)}{\rho} \right\}


ハイブリッド汎関数
-----------------------------

LDAやGGAの交換相関エネルギー汎関数は、金属などの物性物理では比較的良い結果を与え、成功している。
しかし、最高被占分子軌道(highest occupied molecular orbital; HOMO)と
最低空分子軌道(lowest unoccupied molecular orbital; LUMO)の軌道エネルギー差(HOMO-LUMOギャップ)が過小評価される問題があった。
そこで、HOMO-LUMOギャップが過大評価されるHartree-Fock法の交換エネルギーをほどよく混ぜ合わせるアプローチ、
すなわち交換エネルギーにKohn-Sham軌道を使って計算したHF交換エネルギーを混ぜるハイブリッド汎関数が開発された。

B3LYPは :math:`A` 、 :math:`B` 、:math:`C` の3つの経験的パラメータを含むハイブリッド汎関数である [ref:Becke1993]_ [ref:Stephens1994]_ 。
具体的には :math:`A=0.8, B=0.72, C=0.81` である。

.. math::

    E^{XC(B3LYP)}[\rho] = A E^{X(S)} + (1-A) E^{X(HF)} + B E^{X(B88)} + C E^{C(LYP)} + (1-C) E^{C(VWN)}




meta-GGA
-----------------------------


.. math::

    E^{XC(meta-GGA)}[\rho] = \int f\left[
    \rho^{\alpha}(\pmb{r}), \rho^{\beta}(\pmb{r}), 
    \nabla \rho^{\alpha}(\pmb{r}), \nabla \rho^{\beta}(\pmb{r}),
    \tau^{\alpha}(\pmb{r}), \tau^{\beta}(\pmb{r}),
    \nabla^{2} \rho^{\alpha}(\pmb{r}), \nabla^{2} \rho^{\beta}(\pmb{r})
    \right] d\pmb{r}

:math:`\tau(\pmb{r})` はkinetic energy density、 :math:`\nabla^{2} \rho(\pmb{r})` はLaplacian of the densityをあらわす。



参考文献
=============================
.. [ref:Dirac1930] P.A.M. Dirac, "Note on Exchange Phenomena in the Thomas Atom", Math. Proc. Camb. Phil. Soc., 26(3), 376-385 (1930); https://doi.org/10.1017/S0305004100016108
.. [ref:Slater1951] J.C. Slater, "A Simplification of the Hartree-Fock Method", Phys. Rev., 81(3), 385-390 (1951); https://doi.org/10.1103/PhysRev.81.385
.. [ref:Vosko1980] S.H. Vosko, L. Wilk, M. Nusair, "Accurate spin-dependent electron liquid correlation energies for local spin density calculations: a critical analysis", Can. J. Phys., 58(8), 1200-1211 (1980); https://doi.org/10.1139/p80-159
.. [ref:Johnson1993] B.G. Johnson, P.M.W. Gill, J.A. Pople, "The performance of a family of density functional methods", J. Chem. Phys., 98, 5612 (1993); https://doi.org/10.1063/1.464906
.. [ref:Becke1988] A.D. Becke, "Density-functional exchange-energy approximation with correct asymptotic behavior", Phys. Rev. A, 38(6), 3098-3100 (1988); https://doi.org/10.1103/PhysRevA.38.3098
.. [ref:Lee1988] C. Lee, W. Yang, R.G. Parr, "Development of the Colle-Salvetti correlation-energy formula into a functional of the electron density", Phys. Rev. B, 37(2), 785-789 (1988); https://doi.org/10.1103/PhysRevB.37.785
.. [ref:Becke1993] A.D. Becke, "Density‐functional thermochemistry. III. The role of exact exchange", J. Chem. Phys., 98(7), 5648-5652 (1993); https://doi.org/10.1063/1.464913
.. [ref:Stephens1994] P.J. Stephens, F.J. Devlin, C.F. Chabalowski, M.J. Frisch, "Ab Initio Calculation of Vibrational Absorption and Circular Dichroism Spectra Using Density Functional Force Fields", J. Phys. Chem., 98(45), 11623-11627 (1994); https://doi.org/10.1021/j100096a001

