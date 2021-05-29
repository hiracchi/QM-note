密度汎関数法
============

関数を変数に取る関数を汎関数とよぶ。

密度汎関数法の原理
------------------

全エネルギーを密度 :math:`\rho(r)` の汎関数として以下のようにかきあらわすことができる。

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

Kohn-Sham理論は現在広く用いられている。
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

Kohn-Sham方程式は、正準Hartree-Fock方程式と類似した1電子方程式として得られる(制限付きKohn-Sham方程式; restricted KS)。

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
