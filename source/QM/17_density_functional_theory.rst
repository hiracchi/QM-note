密度汎関数法
============

関数を変数に取る関数を汎関数とよぶ。

密度汎関数法の理論
------------------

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

変分原理によれば、基底状態の密度分布関数 :math:`\rho(r)` は :math:`E[\rho]` を最小にする。

拘束条件

.. math::

    \int \rho(r) dr = N_{elec}

において、全エネルギー :math:`E[\rho]` を最小化すればよい。
:math:`\mu` を未定乗数としてラグランジュの未定乗数法を用いると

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
-------------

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


Kohn-Sham-Rootaan方程式
-----------------------

Kohn-Sham-Rootaan方程式はHartree-Fock-Rootaan方程式と同様に得られる。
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
Kohn-Sham-Rootaan方程式は、Hartree-Fock-Rootaan方程式に交換相関項が含まれた、類似の行列方程式になっている。
Kohn-Sham-Rootaan法における全エネルギーは以下のようにして得られる。

.. math::

    E = \sum_{pq}P_{pq}h_{pq} + \sum_{pqrs}P_{pq}P_{rs} \langle pq|rs \rangle + E_{XC} + \sum_{A=1}^{N_{atom}}\sum_{B>A}^{N_{atom}}\frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}


交換相関汎関数
--------------

Kohn-Sham理論のシミュレーション精度は、交換相関汎関数の品質にかかっている。
交換汎関数、相関汎関数についてさまざまな汎関数が提案されている。

局所密度近似(local density approximation; LDA)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

交換相関エネルギー汎関数 :math:`E^{XC(LDA)}` は以下のように与えられる。

.. math::

    E^{XC(LDA)}[\rho] = \int f\left[ \rho^{\alpha}(r), \rho^{\beta}(r) \right] dr

つまり、交換相関エネルギー汎関数は局所的な電子密度のみで与えられる。
交換エネルギー汎関数としては、Dirac-Slater交換エネルギー汎関数(S交換汎関数)が有名である。

.. math::

    E^{X(S) P}(\rho) = -\frac{3}{4} \left( \frac{3}{\pi} \right)^{\frac{1}{3}} \rho^{\frac{4}{3}}

    E^{X(S) F}(\rho) = {2}^{\frac{1}{3}} E^{X(S) P}(\rho)

ここで :math:`E^{P}(\rho)` 、 :math:`E^{F}(\rho)` はそれぞれ常磁性、強磁性の(交換相関)エネルギー汎関数をあらわす。


一方、相関エネルギー汎関数としては Vosko-Wilk-Nausair 相関エネルギー汎関数(VWN相関汎関数)が有名である。

.. math::

    E^{C(VWN) P,F}(\rho) = A_{P, F} \left\{ ln{\frac{x^{2}}{X_{P, F}(x)}} + \frac{2b_{P, F}}{Q_{P, F}} \tan^{-1}{\frac{Q_{P,F}}{2x + b_{P,F}}} \\
    - \frac{b_{P,F} a_{P, F}}{X_{P, F}(a_{P,F})} \left[ ln\frac{(x - a_{P,F})^{2}}{X_{P,F}(x)} + \frac{2(b_{P,F} + 2a_{P,F})}{Q_{P,F}} \tan^{-1}{\frac{Q_{P,F}}{2x + b_{P,F}}} \right] \right\}

.. math::

    \frac{4 \pi}{3} r_{S}^{3} = \frac{1}{\rho}

    x = \sqrt{r_{S}}

    X_{P,F}(x) = x^{2} + b_{P,F} x + C_{P,F}

    Q_{P, F} = \sqrt{4C_{P,F} - b_{P,F}^{2}}


ここで :math:`A_{P,F}` 、 :math:`a_{P,F}` 、 :math:`b_{P,F}` 、 :math:`C_{P,F}` はパラメータである。


一般化勾配近似(generalized gradient approximation; GGA)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

汎関数の表現として、密度だけでなくその1階微分(勾配)の情報も加味して
シミュレーション精度を上げよう(補正しよう)とする試みである。


交換相関エネルギー汎関数 :math:`E^{XC(GGA)}` は一般的に以下のように与えられる。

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

GGAの交換エネルギー汎関数としては、Beckeの交換汎関数(B88交換汎関数)がよく用いられている。


また、GGAの交換エネルギー汎関数としては、Lee-Yang-Parrの相関エネルギー汎関数(LYP相関汎関数)が広く用いられている。



ハイブリッド汎関数
^^^^^^^^^^^^^^^^^^

LDAやGGAの交換相関エネルギー汎関数は、金属などの物性物理では比較的良い結果を与え、成功している。
しかし、最高被占分子軌道(highest occupied molecular orbital; HOMO)と
最低空分子軌道(lowest unoccupied molecular orbital; LUMO)の軌道エネルギー差(HOMO-LUMOギャップ)が過小評価される問題があった。
そこで、HOMO-LUMOギャップが過大評価されるHartree-Fock法の交換エネルギーをほどよく混ぜ合わせるアプローチ、
すなわち交換エネルギーにKohn-Sham軌道を使って計算したHF交換エネルギーを混ぜるハイブリッド汎関数が開発された。

B3LYPは :math:`A` 、 :math:`B` 、:math:`C` の3つのパラメータを含むハイブリッド汎関数である。

.. math::

    E^{XC(B3LYP)}[\rho] = A E^{X(S)} + (1-A) E^{X(HF)} + B E^{X(B88)} + C E^{C(LYP)} + (1-C) E^{C(VWN)}


meta-GGA
--------


.. math::

    E^{XC(meta-GGA)}[\rho] = \int f\left[
    \rho^{\alpha}(\pmb{r}), \rho^{\beta}(\pmb{r}), 
    \nabla \rho^{\alpha}(\pmb{r}), \nabla \rho^{\beta}(\pmb{r}),
    \tau^{\alpha}(\pmb{r}), \tau^{\beta}(\pmb{r}),
    \nabla^{2} \rho^{\alpha}(\pmb{r}), \nabla^{2} \rho^{\beta}(\pmb{r})
    \right] d\pmb{r}

:math:`\tau(\pmb{r})` はkinetic energy density、 :math:`\nabla^{2} \rho(\pmb{r})` はLaplacian of the densityをあらわす。

