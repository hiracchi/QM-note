(時間に依存しない; 定常状態の)Schrödinger方程式
===============================================

時間を含むSchrödinger方程式は以下のとおりである。

.. math::
    :label: timedependent-wavefunction

    i\hbar \frac{\partial}{\partial t} \Phi = \boldsymbol{H} \Phi

ここで :math:`\Psi(\boldsymbol{r}, \boldsymbol{R}; t)` は全波動関数をあらわしており、
電子の座標 :math:`\boldsymbol{r}`、原子核の座標 :math:`\boldsymbol{R}`、および時間 :math:`t` に依存する。
:math:`i` は虚数、:math:`\hbar` はDirac定数である。
:math:`\boldsymbol{H}` は全系のハミルトニアンで外場がない場合は以下のようになる。

.. math::
    :label: hamiltonian-all
    
    \boldsymbol{H} = - \sum_{A=1}^{N_{atom}}{\frac{\hbar^{2}}{2M_{A}} \Delta(R_{A})} - \sum_{i=1}^{N_{elec}}{\frac{\hbar^{2}}{2m} \Delta(r_{i})}
    - \sum_{i=1}^{N_{elec}}\sum_{A=1}^{N_{atom}}{\frac{Z_{A} e^{2}}{|r_{i} - R_{A}|}} \\
    + \sum_{i=1}^{N_{elec}}\sum_{j>i}^{N_{elec}}{\frac{e^{2}}{|r_{i} - r_{j}|}} 
    + \sum_{A=1}^{N_{atom}}\sum_{B>A}^{N_{atom}}{\frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}}

ここで :math:`N_{atom}`、 :math:`N_{elec}` はそれぞれ原子核、電子の総数である。
:math:`M_{A}`、:math:`Z_{A}`、および :math:`\boldsymbol{R}_{A}` はそれぞれ原子核 :math:`A` における質量、電荷、座標であり、
同様に :math:`m`、:math:`e`、および :math:`\boldsymbol{r}_{i}` は電子 :math:`i` の質量、電荷、座標である。

ハミルトニアンの第1項と第2項は、それぞれ全原子核の運動エネルギー、全電子の運動エネルギーである。
そして第3項から第5項はクーロン相互作用エネルギーであり、
順に原子核と電子の間に働くクーロン引力、電子間クーロン斥力、原子核間クーロン斥力である。

このハミルトニアンの各項は時間に依存しないため、全波動関数は次のように変数分離した関数として取り扱うことができる。

.. math::

    \Phi(\boldsymbol{r}, \boldsymbol{R}; t) = \Psi(\boldsymbol{r}, \boldsymbol{R}) f(t)

これを :eq:`timedependent-wavefunction` に代入する。

.. math::
    
    i\hbar \frac{\partial}{\partial t} (\Psi f) = \boldsymbol{H} \Psi f


左辺の :math:`\Psi` は時間 :math:`t` に依存せず、また右辺 :math:`f` は :math:`\boldsymbol{H}` (座標)に依存しないので

.. math::

    i\hbar \Psi \frac{\partial}{\partial t} (f) = f \boldsymbol{H} \Psi


それぞれを移項すると

.. math::

    i\hbar \frac{1}{f} \frac{\partial}{\partial t} (f) = \frac{1}{\Psi} \boldsymbol{H} \Psi


となり、座標と時間の変数分離が達成される。左辺と右辺、それぞれを定数 :math:`E` で書き表せば

.. math::
    :label: schrodinger-eq-t

    i \hbar \frac{\partial}{\partial t} f = E f


.. math::
    :label: schrodinger-eq-x

    H \Psi = E \Psi


が得られる。
これにより時間に依存しないSchrödinger方程式 :eq:`schrodinger-eq-x` が得られた。

なお、式 :eq:`schrodinger-eq-t` の解の一つは、定数 :math:`C` を用いて次のように求められる。

.. math::

    f(t) = C \exp(- i \frac{E}{\hbar} t)




Born−Oppenheimer近似 (断熱近似)
--------------------------------------

原子核の質量は、電子の質量よりも極めて重いため、
運動する電子に対して原子核の座標は静止して考える(原子核の動きに対し電子が即座に追随できる)近似が用いられる。
これをBorn−Oppenheimer近似(断熱近似)とよぶ。
この近似を用いれば、(時間に依存しない)全波動関数 :math:`\Psi(r, R)` は全電子波動関数 :math:`\Psi^{elec}(r, R)` と全原子核波動関数 :math:`X^{nuc}(R)` に分離できる。

.. math::

    \Psi(r, R) = \Psi^{elec}(r, R) X^{nuc}(R)


これにより式 :eq:`hamiltonian-all` において、原子核の座標に依存する第1項、第5項は分離することができる。

ここで Dirac定数 :math:`\hbar` 、電気素量 :math:`e` 、電子の質量 :math:`m` そしてBohr半径 :math:`a_{0}` を1とする原子単位(atomic units)を導入すると、
定常状態における全電子のSchrödinger方程式は以下のように記述できる。
 
.. math::
    :label: schrodinger-eq-elec

    H^{elec} \Psi^{elec} = E^{elec} \Psi^{elec} 


.. math::

    H^{elec} = - \sum_{i=1}^{N_{elec}}{\frac{1}{2} \nabla (i)} 
                - \sum_{i=1}^{N_{elec}}\sum_{A=1}^{N_{atom}}{\frac{Z_{a}}{| r_{i} - R_{A}|}}
                + \sum_{i=1}^{N_{elec}}\sum_{j>i}^{N_{elec}}{\frac{1}{|r_{i} - r_{j}|}}


ここで右辺は順に、全電子の運動エネルギー、核-電子間のクーロン相互作用、電子間のクーロン相互作用をあらわす。

したがってBorn−Oppenheimer近似における全エネルギーは、原子核の運動エネルギーは0であるため

.. math::

    E = E^{elec} + \sum_{A=1}^{N_{atom}}\sum_{B>A}^{N_{atom}}{\frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}}

として得られる。


Slater行列式の線形結合
----------------------

電子は半整数のスピンを持つフェルミ粒子である。
したがって :math:`i` 番目の電子の座標(空間スピン座標) :math:`\boldsymbol{x}_{i}` は
空間座標 :math:`\boldsymbol{r}_{i}` とスピン座標 :math:`\omega_{i}` であらわされる(区別される)。

.. math::

    \boldsymbol{x}_{i} \equiv \left\{\boldsymbol{r}_{i}, \omega_{i} \right\}


全電子波動関数 :math:`\Psi(\boldsymbol{x}_{1}, \boldsymbol{x}_{2}, \cdots, \boldsymbol{x}_{N_{elec}})` は
任意の :math:`\boldsymbol{x}_{i}` と :math:`\boldsymbol{x}_{j}` (ただし :math:`i \ne j` )の交換に対して反対称である。

.. math::

    \Psi(\cdots, \boldsymbol{x}_{i}, \cdots, \boldsymbol{x}_{j}, \cdots, \boldsymbol{x}_{N_{elec}}) 
    = - \Psi(\cdots, \boldsymbol{x}_{j}, \cdots, \boldsymbol{x}_{i}, \cdots, \boldsymbol{x}_{N_{elec}})


ここで、全電子のSchrödinger方程式 :eq:`schrodinger-eq-elec` は線形演算子のみで表される線型方程式である。
線型方程式は、その解の線形結合も同じ方程式を満たす(重ね合わせの原理)。
したがって、式 :eq:`schrodinger-eq-elec` の解はSlater行列式の線型結合であらわされる。

.. math::

    \Psi = \sum_{k}{c_{k} \Psi_{k}(x_{1}, x_{2}, \dots, x_{N})}


Slaterは多電子系の波動関数を次のような行列式で表現した(Slater行列式)。

.. math::

    \Psi_{k}(x_{1}, x_{2}, \dots, x_{N}) = \frac{1}{\sqrt{N!}}
    \begin{vmatrix}
    \psi_{k1}(x_{1}) & \psi_{k2}(x_{1}) & \cdots & \psi_{kN}(x_{1}) \\
    \psi_{k1}(x_{2}) & \psi_{k2}(x_{2}) & \cdots & \psi_{kN}(x_{2}) \\
    \vdots           & \vdots           & \ddots & \vdots           \\
    \psi_{k1}(x_{N}) & \psi_{k2}(x_{N}) & \cdots & \psi_{kN}(x_{N}) 
    \end{vmatrix}


ここで :math:`\psi_{ki}` はスピン軌道をあらわす。
このSlater行列式は、行列式の性質から電子(フェルミ粒子)の反対称性の要請(およびパウリの排他原理)を満たす。

ハミルトン演算子はスピンに関する演算子を含んでいないため、
電子の空間スピン軌道は空間軌道とスピン軌道の単純積として表現できる。

.. math::

    \psi_{ki}(x) = 
    \begin{cases}
    \phi^{\alpha}_{ki}(r) \alpha(\omega) \\
    \phi^{\beta }_{ki}(r) \beta(\omega)
    \end{cases}

ここで :math:`\phi^{\alpha}_{ki}(r)` 、 :math:`\phi^{\beta}_{ki}(r)` は空間軌道、
:math:`\alpha(\omega)` 、   :math:`\beta(\omega)` はスピン軌道である。

このような波動関数を試行関数として

.. math::

    \langle \Psi | \Psi \rangle \equiv \int \Psi^{*} \Psi dx_{1} dx_{2} \cdots dx_{N_{elec}} = 1

の拘束条件のもと、エネルギーの期待値

.. math::

    E &= \frac{\langle \Psi | H | \Psi \rangle}{\langle \Psi | \Psi \rangle} \\
      &= \langle \Psi | H |\Psi \rangle \\
      &\equiv \int \Psi^{*} H \Psi dx_{1} dx_{2} \cdots dx_{N_{elec}}


が最小となる :math:`\Psi` と :math:`E\left[ \Psi \right]` を求める(これがSchrödinger方程式の解法となる)。



.. math::

    E = \sum_{i}^{N_{elec}}{\langle \psi | h |\psi \rangle} 
      +\frac{1}{2} \sum_{ij}^{N_{elec}}{\{ \langle ij|ij \rangle - \langle ij|ji \rangle \}} 

.. math::
    
    \sum_{i}^{N_{elec}} \langle \psi_{i} | h | \psi_{i} \rangle 
    = \langle \psi | \sum_{i}^{N_{elec}} h(i) | \psi \rangle


.. math::

    \sum_{i}^{N_{elec}} = \sum_{i}^{N_{elec}} \{ -\frac{1}{2} \Delta(i) - \sum_{A}^{N_{atom}}\frac{Z_{A}}{| r_{i} - R_{A}|} \}


.. math::

    \langle ij|kl \rangle = \int \psi^{*}_{i}(x_{1}) \psi^{*}_{j}(x_{2}) \frac{1}{|r_{1}-r_{2}|} \psi_{k}(x_{1}) \psi_{l}(x_{2}) dx_{1}dx_{2}


Hartree-Fock法(平均場近似)
--------------------------


.. math::

    F \psi_{i}(x) = \epsilon_{i} \psi_{i}(x)


.. math::

    F \psi_{i}(x) = \sum_{j} \psi_{j}(x) \epsilon_{ji}


.. math::

    F = -\frac{1}{2}\Delta - \sum_{A}^{N_{atom}} \frac{Z_{A}}{|r-R_{A}|} 
    + \int \frac{\rho (x^{'}) }{|r-r^{'}|} + \mu_{x}

.. math::

    \mu_{x} = \int \frac{\rho(x, x^{'}) \psi_{i}(x^{'})}{|r-r^{'}|}dx^{'}


Rootaan法(LCAO)
---------------


.. math::

    \phi^{\sigma}_{i}(r) = \sum_{p}^{N_{bf}}C^{\sigma}_{pi} \mathrm{g}_{p}(r)


Kohn-Sham方程式
---------------

.. math::

    E = \sum_{pq}P_{pq}h_{pq} + \sum_{pqrs}P_{pq}P_{rs}\langle pq|rs \rangle + E^{XC} + V_{nn}


.. math::

    V_{nn} = \sum_{A}^{N_{atom}} \sum_{B}^{N_{atom}} \frac{Z_{A} Z_{B}}{|R_{A} - R_{B}|}


Kohn-Sham-Roothaan方程式
------------------------

.. math::

    FC = SC\epsilon


.. math::

    F_{pq} = H^{core}_{pq} + J_{pq} + \alpha K_{pq} + \beta \mu^{XC}_{pq}


.. math::

    H^{core}_{pq} &= T_{pq} + V^{nucl}_{pq}

    T_{pq} &= \int \phi^{*}_{p}(r_{1}) [ -\frac{1}{2} \Delta ] \phi_{q}(r_{1}) dr_{1}

    V^{nucl}_{pq} &= - \sum_{C}^{N_{atom}}Z_{C}V^{C}_{pq} 

    V^{C}_{pq} &= \int \phi^{*}_{p}(r_{1}) \frac{1}{|r_{1} - C|} \phi_{q}(r_{1}) dr_{1}

    J_{pq} &= \sum_{pq} P_{pq} \langle pq|rs \rangle

    K_{pq} &= -\frac{1}{2} \sum_{pq} P_{pq} \langle pr|qs \rangle

    S_{pq} &= \int \phi^{*}_{p}(r_{1}) \phi_{q}(r_{1})dr_{1}

    \mu^{XC}_{pq} &= \int \phi^{*}_{p}(r_{1}) \mu^{XC}(\rho) \phi_{q}(r_{1})dr_{1}


密度行列
--------

.. math::

    P^{\sigma}{pq} = 2 \sum_{i}{N_{elec} / 2} C^{\sigma}_{pi} C^{\sigma *}_{qi}


電荷密度行列
^^^^^^^^^^^^

.. math::

    P_{pq} = P^{\alpha}_{pq} + P^{\beta}_{pq}


スピン密度行列
^^^^^^^^^^^^^^

.. math::

    ^{s}P_{pq} = P^{\alpha}_{pq} - P^{\beta}_{pq}


4中心2電子反発積分
------------------


.. math::

    \langle pq|rs \rangle = \int \int \phi^{*}_{p}(r_{1}) \phi^{*}_{q}(r_{2}) \frac{1}{r_{12}} \phi_{r}(r_{2}) \phi_{s}(r_{2}) dr_{1}dr_{2}


基底関数
--------

Slater型
^^^^^^^^

.. math::

    \varphi(r; \zeta, n, R) = N (x-R_{x})^{n_{x}} (y-R_{y})^{n_{y}} (z-R_{z})^{n_{z}} exp[-\zeta (r - R)]


Gauss型
^^^^^^^

.. math::

    \varphi(r; \zeta, n, R) = N (x-R_{x})^{n_{x}} (y-R_{y})^{n_{y}} (z-R_{z})^{n_{z}} exp[-\zeta (r - R)^{2}]


縮約基底関数
^^^^^^^^^^^^

.. math::

    \phi(r) = \sum_{i=1}^{N}d_{i} exp(-\alpha_{i} r^{2})


Roothaan方程式の解法
--------------------

基底関数はふつう規格化されているが、直交化はしていないため、重なり積分 :math:`S` は単位行列ではない。
そこで :math:`S` の直交化行列 :math:`X` を求める。
直交化行列 :math:`X` は、 :math:`S` を対角化するユニタリ行列 :math:`U` を使って以下のように求められる。

.. math::

    U^{*} S U = s

    X = U s^{-\frac{1}{2}}


ここで :math:`s` は :math:`S` の固有値を対角要素にもつ対角行列である。
:math:`-\frac{1}{2}` 乗は対角要素の逆数の平方根をとることを意味する。
直交化行列 :math:`X` により :math:`X^{*}SX = I` となる。
この直交化行列 :math:`X` を用いてKohn-Sham-Roothaan方程式を変換する。

.. math::

    FC = SC\epsilon 

.. math::

    X^{*}F(XX^{-1})C = X^{*} S(XX^{-1})C\epsilon


ここで :math:`F^{'} = X^{*}FX` および :math:`C^{'} = X^{-1}C` とおくと

.. math::

    F^{'}C^{'} = C^{'}\epsilon

となり、通常の固有値問題に帰結する。
得られた直交化基底の係数行列 :math:`C^{'}` は :math:`C = XC^{'}` により原子軌道基底の係数行列 :math:`C` に変換できる。




第三世代密度汎関数計算法(3G DFT)
--------------------------------


.. math::

    V^{ERI}_{pq,rs} = \langle pq | rs \rangle \approx \sum_{K=1}^{M}{L^{ERI}_{K,pq} L^{ERI}_{K,rs}}

.. math::

    J_{pq} = \sum_{rs}{P_{rs} \langle pq | rs \rangle} \approx \sum_{rs}\sum_{I}{L_{I,pq} L_{I,rs} P_{rs}}


.. math::

    K_{pq} &= - \frac{1}{2} \sum_{rs}{P_{rs} \langle pr | qs \rangle} \approx - \frac{1}{2} \sum_{I}\sum_{i}{X_{I,pi} X_{I,qi}} 

    X_{I,pi} &= \sum_{r} {L^{ERI}_{I,pr} Q_{ri}}

    P_{rs} &= \sum_{i}{Q_{ri} Q_{si}}


.. math::

    \left| \langle pq | rs \rangle - \sum_{K=1}^{M}{L_{K,pq} L_{K,rs}} \right| \leq \delta


.. math::

    \langle pq | pq \rangle \ge \tau


Schwarzの不等式
---------------

.. math::

    \langle pq | rs \rangle \leqq \sqrt{\langle pq | pq \rangle}\sqrt{\langle rs | rs \rangle}



各MOごとのAOの割合
------------------

.. math::

    \frac{C_{1} S_{12} C_{2}}{{C_{1}}^{2} + 2 C_{1}C_{2} + {C_{2}}^{2}}
