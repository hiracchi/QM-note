(時間に依存しない; 定常状態)Schrödinger方程式
=============================================


.. math::

    H \Psi = E \Psi


ボルン オッペンハイマー近似 (断熱近似)
--------------------------------------

.. math::

    \Psi(r, R) = \Psi^{elec}(r, R) X^{nuc}(R)


- 定常状態の電子のSchrödinger方程式:  (atomic unit)
 
.. math::

    H^{elec} \Psi^{elec} = E^{elec} \Psi^{elec} 


.. math::

    H^{elec} = - \sum_{i=1}^{N_{elec}}{\frac{1}{2} \nabla (i)} 
                - \sum_{i=1}^{N_{elec}}\sum_{A=1}^{N_{atom}}{\frac{Z_{a}}{| r_{i} - R_{A}|}}
                + \sum_{i=1}^{N_{elec}}\sum_{j>i}^{N_{elec}}{\frac{1}{|r_{i} - r_{j}|}}

ここで右辺は順に、全電子の運動エネルギー、核-電子間のクーロン相互作用、電子間のクーロン相互作用をあらわす。


Slater行列式の線形結合
----------------------

.. math::

    \Psi = \sum_{k}{c_{k} \Psi_{k}(x_{1}, x_{2}, \dots, x_{N})}


.. math::

    \Psi_{k}(x_{1}, x_{2}, \dots, x_{N}) = \frac{1}{\sqrt{N!}}
    \begin{vmatrix}
    \psi_{k1}(x_{1}) & \psi_{k2}(x_{1}) & \cdots & \psi_{kN}(x_{1}) \\
    \psi_{k1}(x_{2}) & \psi_{k2}(x_{2}) & \cdots & \psi_{kN}(x_{2}) \\
    \vdots           & \vdots           & \ddots & \vdots           \\
    \psi_{k1}(x_{N}) & \psi_{k2}(x_{N}) & \cdots & \psi_{kN}(x_{N}) 
    \end{vmatrix}


ここで :math:`\psi_{ki}` はスピン軌道をあらわす。


.. math::

    \psi_{ki}(x) = 
    \begin{cases}
    \phi^{\alpha}_{ki}(r) \alpha(\omega) \\
    \phi^{\beta }_{ki}(r) \beta(\omega)
    \end{cases}


.. math::

    \langle \Psi | \Psi \rangle \equiv \int \Psi^{*} \Psi dx_{1} dx_{2} \cdots dx_{N_{elec}} = 1

の条件のもと、エネルギーの期待値

.. math::

    E &= \frac{\langle \Psi | H | \Psi \rangle}{\langle \Psi | \Psi \rangle} \\
      &= \langle \Psi | \Psi \rangle \\
      &\equiv \int \Psi^{*} H \Psi dx_{1} dx_{2} \cdots dx_{N_{elec}}


が最小となる :math:`\Psi` と :math:`E\left[ \Psi \right]` を求める。


.. math::

    E = \sum_{i}^{N_{elec}}{\langle \Psi | h |\Psi \rangle} 
      +\frac{1}{2} \sum_{ij}^{N_{elec}}{\{ \langle ij|ij \rangle - \langle ij|ji \rangle \}} 

.. math::
    
    \sum_{i}^{N_{elec}} \langle \psi_{i} | h | \psi_{i} \rangle = \langle \Psi | \sum_{i}^{N_{elec}} h(i) | \Psi \rangle


.. math::

    \sum_{i}^{N_{elec}} = \sum_{i}^{N_{elec}} \{ -\frac{1}{2} \Delta(i) - \sum_{A}^{N_{atom}}\frac{Z_{A}}{| r_{i} - R_{A}|} \}


.. math::

    \langle ij|kl \rangle = \int \psi^{*}_{i}(x) \psi^{*}_{j}(x) \frac{1}{|r-r^{'}|} \psi_{k}(x^{'}) \psi_{l}(x^{'}) dxdx^{'}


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
