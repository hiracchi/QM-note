分子積分
========

Gauss型関数
-----------

.. math::

    \psi = (x-A_{x})^{a_{x}} (y-A_{y})^{a_{y}} (z-A_{z})^{a_{z}} \exp \left[ -\zeta_{a} (r-A)^{2} \right]


規格化定数は

.. math::

    N = \left( \frac{2 \zeta_{a}}{\pi} \right)^{3/4} (4 \zeta_{a})^{(a_{x} + a_{y} + a_{z})/2} 
    \left[ (2a_{x} -1)!! (2a_{y} -1)!! (2a_{z} -1)!! \right]^{-1/2}



Gauss型関数の性質
-----------------

2つのGauss型関数どうしの積は、以下のような新しいGauss型関数となる。

.. math::

     \exp{\left[ -\alpha (\boldsymbol{r} - \boldsymbol{A})^{2} \right]} \times \exp{\left[ -\beta (\boldsymbol{r} - \boldsymbol{B})^{2} \right]} 
    = \kappa_{AB} \exp{ \left[ -\zeta (\boldsymbol{r} - \boldsymbol{P})^{2} \right]}


.. math::

    \zeta = \alpha + \beta


.. math::

    \boldsymbol{P} = \frac{\alpha \boldsymbol{A} + \beta \boldsymbol{B}}{\zeta} 

.. math::

    \kappa_{AB} = \exp{\left[ -\frac{\alpha \beta}{\zeta} (\boldsymbol{A} - \boldsymbol{B})^{2} \right]}


積分の種類
----------

# 重なり積分

.. math::

    S_{pq} = \int \psi^{*}_{p}(r_{1}) \psi_{q}(r_{1}) dr_{1}


# 運動エネルギー積分

.. math::

    T_{pq} = \int \psi^{*}_{p}(r_{1}) \left[ -\frac{1}{2} \Delta \right] \psi_{q}(r_{1}) dr_{1}


# 核引力積分

.. math::

    V^{C}_{pq} = \int \psi^{*}_{p}(r_{1}) \frac{1}{|r_{1} - C|} \psi_{q}(r_{1}) dr_{1}


# 2電子4中心反発積分

.. math::

    \langle pq | rs \rangle = \int \psi^{*}_{p}(r_{1}) \psi^{*}_{q}(r_{1}) \frac{1}{|r_{1}-r_{2}|} \psi_{r}(r_{1}) \psi_{s}(r_{1}) dr_{1} dr_{2}



Obara-Saika法
-------------

Gauss型関数を微分すると、軌道角運動量の量子数が1つ大きいGauss型関数が得られる。

.. math::

    \frac{\partial}{\partial R_{x}} \exp{\left[ -\alpha (\boldsymbol{r} - \boldsymbol{R})^{2} \right]}
    = -2 \alpha (x-R_{x}) \exp{\left[ - \alpha (\boldsymbol{r} - \boldsymbol{R})\right]}


この性質を用いることにより、 :math:`s` 軌道から  :math:`p` 軌道、  :math:`d` 軌道、…と
分子積分を計算する漸化式が導かれる。


.. math::

    \langle \boldsymbol{0} \boldsymbol{0}|\boldsymbol{0} \boldsymbol{0} \rangle^{(m)} = (\zeta_{a} + \zeta_{b} + \zeta_{c} + \zeta_{d})^{\frac{1}{2}} K_{AB} K_{CD} F_{m}(T)

.. math::

    K_{AB} = \sqrt{2} \pi^{\frac{5}{4}} \frac{1}{\zeta_{a} + \zeta_{b}} \exp{ \left[ - \frac{\zeta_{a} \zeta_{b}}{\zeta_{a} + \zeta_{b}} (\boldsymbol{A} - \boldsymbol{B})^{2} \right]}

.. math::

    K_{CD} = \sqrt{2} \pi^{\frac{5}{4}} \frac{1}{\zeta_{c} + \zeta_{d}} \exp{ \left[ - \frac{\zeta_{c} \zeta_{d}}{\zeta_{c} + \zeta_{d}} (\boldsymbol{C} - \boldsymbol{D})^{2} \right]}

.. math::

    T = \frac{(\alpha + \beta)(\gamma + \delta)}{\alpha + \beta + \gamma + \delta} (\boldsymbol{P} - \boldsymbol{Q})^{2}

.. math::

    \boldsymbol{P} = \frac{\zeta_{a} \boldsymbol{A} + \zeta_{b} \boldsymbol{B}}{\alpha + \beta} \\
    \boldsymbol{Q} = \frac{\zeta_{c} \boldsymbol{C} + \zeta_{d} \boldsymbol{D}}{\gamma + \delta}

.. math::

    \boldsymbol{1}_{i} = (\delta_{ix}, \delta_{iy}, \delta_{iz})


漸化式は

.. math::

    \left[ (\boldsymbol{a} + \boldsymbol{1})_{i} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    &= (P_{i} - A_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    - (W_{i} - P_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \\
    &+ \frac{a_{i}}{2 \zeta} \left\{ \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\zeta} \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+ \frac{b_{i}}{2 \zeta} \left\{ \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\zeta} \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+\frac{1}{2(\zeta+\eta)} \left\{ c_{i} \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m+1)} + d_{i} \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m+1)} \right\}

.. math::

    \left[ \boldsymbol{a} (\boldsymbol{b} + \boldsymbol{1})_{i}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    &= (P_{i} - B_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    - (W_{i} - P_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \\
    &+ \frac{a_{i}}{2 \zeta} \left\{ \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\zeta} \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+ \frac{b_{i}}{2 \zeta} \left\{ \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\zeta} \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+\frac{1}{2(\zeta+\eta)} \left\{ c_{i} \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m+1)} + d_{i} \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m+1)} \right\}

.. math::

    \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} + \boldsymbol{1})_{i} \boldsymbol{d} \right]^{(m)} 
    &= (Q_{i} - C_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    - (W_{i} - Q_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \\
    &+ \frac{c_{i}}{2 \eta } \left\{ \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\eta } \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+ \frac{d_{i}}{2 \eta } \left\{ \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m)} -\frac{\rho}{\eta } \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m+1)} \right\} \\
    &+\frac{1}{2(\zeta+\eta)} \left\{ a_{i} \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} + b_{i} \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\}

.. math::

    \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} + \boldsymbol{1})_{i} \right]^{(m)} 
    &= (Q_{i} - D_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m)} 
    - (W_{i} - Q_{i}) \left[ (\boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \\
    &+ \frac{c_{i}}{2 \eta } \left\{ \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m)} -\frac{\rho}{\eta } \left[ \boldsymbol{a} \boldsymbol{b}, (\boldsymbol{c} -\boldsymbol{1}_{i}) \boldsymbol{d} \right]^{(m+1)} \right\} \\
    &+ \frac{d_{i}}{2 \eta } \left\{ \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m)} -\frac{\rho}{\eta } \left[ \boldsymbol{a} \boldsymbol{b}, \boldsymbol{c} (\boldsymbol{d} -\boldsymbol{1}_{i}) \right]^{(m+1)} \right\} \\
    &+\frac{1}{2(\zeta+\eta)} \left\{ a_{i} \left[ (\boldsymbol{a} -\boldsymbol{1}_{i}) \boldsymbol{b}, \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} + b_{i} \left[ \boldsymbol{a} (\boldsymbol{b} -\boldsymbol{1}_{i}), \boldsymbol{c} \boldsymbol{d} \right]^{(m+1)} \right\}

.. math::

    \boldsymbol{W} = \frac{\zeta \boldsymbol{P} + \eta \boldsymbol{Q}}{\zeta + \eta}


:math:`F_{m}(T)` は補助積分とよばれる。
補助積分は多数回よばれる(2電子積分の場合、形式上 :math:`N_{bf}^{4}` 回)ため、
計算精度を保ちつつ高速に演算しなくてはならない。
ここでは、 :math:`0 \leq T \leq T_{f}` の領域では4項のTaylor展開を、 :math:`T_{f} < T` の領域では漸近展開を用いて計算する方法を示す。
:math:`T_{f}` の値には、 :math:`T_{f} = 2m+36` がよく用いられる [Ref:6]_ 。

.. math::

    F_{m}(T) = \int_{0}^{1}{ t^{2m} e^{-Tt^{2}}} dt


.. math::

    F_{m+1}(T) = -\frac{d}{dT} F_{m}(T)

補助積分の4項のTaylor展開は次のように求められる。

.. math::

    F_{m}(T) \approx \sum_{k=0}^{3}{ \frac{1}{k!} F_{m+k}(T^{*})(T^{*} - T)^{k} } 

:math:`F_{m+k}(T^{*})` はあらかじめ計算しておく。
:math:`F_{m}(0)` は、簡単に求められる。

.. math::

    F_{m}(0) = \frac{1}{2m+1}

:math:`T > 0` の場合は、

.. math::

    F_{m}(T) = e^{-T} \sum_{i}^{\infty}{\frac{(2T)^{i}}{(2m+1) \cdots (2m+1+2i)}}

を用いて計算する [Ref:2]_ 。

:math:`T_{f} < T` の場合は、 :math:`F_{0}(T)` の漸近展開の第1項を用いて

.. math::

    F_{0}(T) \approx \frac{1}{2} \frac{\pi^{1/2}}{T^{1/2}}

と近似する [Ref:3]_ 。
:math:`F_{m}(T)` に部分積分を行うと、漸化式

.. math::

    F_{m}(T) = \frac{1}{2m+1}(e^{-T} + 2T F_{m+1}(T))

が得られる。これを変形して昇方向の漸化式が得られる。

.. math::

    F_{m+1}(T) = \frac{1}{2T}((2m+1)F_{m}(T) - e^{-T})

この式は :math:`T_{f} < T` の領域では

.. math::

    F_{m+1}(T) \approx \frac{1}{2T}(2m+1)F_{m}(T)

と近似できる [Ref:3]_ 。


----

.. math::

    \zeta = \zeta_{a} + \zeta_{b} \\
    \eta  = \zeta_{c} + \zeta_{d} 

.. math::

    \xi = \frac{\zeta_{a} \zeta_{b}}{\zeta_{a} + \zeta_{b}} \\
    \rho = \frac{\zeta \eta}{\zeta + \eta}


カットオフ法
-------------

Schwarzの不等式で数学的に上限値を抑えられる。

.. math::

    \langle pq|rs \rangle \leq \sqrt{\langle pq|pq \rangle} \sqrt{\langle rs|rs \rangle} \\
    \langle pq|\alpha \rangle \leq \sqrt{\langle pq|pq \rangle} \sqrt{\langle \alpha|\alpha \rangle} = \sqrt{\langle pq|pq \rangle}


.. math::

    \langle pq | rs \rangle \leqq \sqrt{\langle pq | pq \rangle}\sqrt{\langle rs | rs \rangle}




参考文献
--------

.. [Ref:1] S. F. Boys, Proc. R. Soc. London Ser. A 200, 542 (1950).
.. [Ref:2] V. R. Saunders, in Computational Techniques in Quantum Chemistry and Molecular Physics, edited by G. H. F. Diercksen, B. T. Sutcliffe, and A. Veillard (D. Reidel, Dordrecht, 1975), p. 347.
.. [Ref:3] L. E. McMurchie and E. R. Davidson, J. Comput. Phys. 26, 218 (1978).
.. [Ref:4] H. F. King and M. Dupuis, J. Comput. Phys. 21, 144 (1976).
.. [Ref:5] M. Dupuis, J. Rys, and H. F. King, J. Chem. Phys. 65, 111(1976).
.. [Ref:6] M. Head-Gordon and J. A. Pople, J. Chem. Phys. 89, 5777 (1988).
.. [Ref:7] P. M. W. Gill, M. Head-Gordon, and J. A. Pople, J. Phys. Chem. 94, 5564 (1990).
