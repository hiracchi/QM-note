=======================================================================
分子積分
=======================================================================

レビューは [ref:Reine]_ を参照。


Gauss型関数と性質
=======================================================================

.. math::

    \psi = (x-A_{x})^{a_{x}} (y-A_{y})^{a_{y}} (z-A_{z})^{a_{z}} \exp \left[ -\zeta_{a} (r-A)^{2} \right]


規格化定数は

.. math::

    N = \left( \frac{2 \zeta_{a}}{\pi} \right)^{3/4} (4 \zeta_{a})^{(a_{x} + a_{y} + a_{z})/2} 
    \left[ (2a_{x} -1)!! (2a_{y} -1)!! (2a_{z} -1)!! \right]^{-1/2}



Gauss型関数の性質
-----------------------------------------------------------------------

2つのGauss型関数どうしの積は、以下のような新しいGauss型関数となる。

.. math::

     \exp{\left[ -\alpha (\pmb{r} - \pmb{A})^{2} \right]} \times \exp{\left[ -\beta (\pmb{r} - \pmb{B})^{2} \right]} 
    = \kappa_{AB} \exp{ \left[ -\zeta (\pmb{r} - \pmb{P})^{2} \right]}


.. math::

    \zeta = \alpha + \beta


.. math::

    \pmb{P} = \frac{\alpha \pmb{A} + \beta \pmb{B}}{\zeta} 

.. math::

    \kappa_{AB} = \exp{\left[ -\frac{\alpha \beta}{\zeta} (\pmb{A} - \pmb{B})^{2} \right]}


積分の種類
=======================================================================

重なり積分
-----------------------------------------------------------------------

.. math::

    S_{pq} = \int \psi^{*}_{p}(r_{1}) \psi_{q}(r_{1}) dr_{1}


運動エネルギー積分
-----------------------------------------------------------------------

.. math::

    T_{pq} = \int \psi^{*}_{p}(r_{1}) \left[ -\frac{1}{2} \Delta \right] \psi_{q}(r_{1}) dr_{1}


核引力積分
-----------------------------------------------------------------------

.. math::

    V^{C}_{pq} = \int \psi^{*}_{p}(r_{1}) \frac{1}{|r_{1} - C|} \psi_{q}(r_{1}) dr_{1}


2電子4中心反発積分
-----------------------------------------------------------------------

.. math::

    \langle pq | rs \rangle = \int \psi^{*}_{p}(r_{1}) \psi^{*}_{q}(r_{1}) \frac{1}{|r_{1}-r_{2}|} \psi_{r}(r_{1}) \psi_{s}(r_{1}) dr_{1} dr_{2}


積分計算方法
=======================================================================

Obara-Saika法
-----------------------------------------------------------------------

分子積分の計算方法として様々な方法が知られているが、
よく利用されている計算方法の一つはObara-Saika法 [ref:Obara1]_ [ref:Obara2]_ であり、
その改良版も多数開発されている [ref:Gill1]_ [ref:Gill2]_ [ref:Gill3]_。
積分が漸化式で書かれているため、
方位量子数の大きな基底関数の積分でも、再帰的に計算することが可能であることが
よく実装されている要因の一つである。

Gauss型関数を微分すると、軌道角運動量の量子数が1つ大きいGauss型関数が得られる。

.. math::

    \frac{\partial}{\partial R_{x}} \exp{\left[ -\alpha (\pmb{r} - \pmb{R})^{2} \right]}
    = -2 \alpha (x-R_{x}) \exp{\left[ - \alpha (\pmb{r} - \pmb{R})^{2} \right]}


この性質を用いることにより、 :math:`s` 軌道から  :math:`p` 軌道、  :math:`d` 軌道、…と
分子積分を計算する漸化式が導かれる。

ここではまず最もシンプルなs軌道のGauss関数の積分 :math:`\langle p_{s} q_{s}|r_{s} s_{s}\rangle` を
:math:`\langle \pmb{0} \pmb{0}|\pmb{0} \pmb{0} \rangle^{(0)}` とあらわすことから始める。

.. math::

    \langle \pmb{0} \pmb{0}|\pmb{0} \pmb{0} \rangle^{(m)} = (\alpha + \beta + \gamma + \delta)^{\frac{1}{2}} K_{AB} K_{CD} F_{m}(T)

ここで

.. math::

    K_{AB} = \sqrt{2} \pi^{\frac{5}{4}} \frac{1}{\alpha + \beta} \exp{ \left[ - \frac{\alpha \beta}{\alpha + \beta} (\pmb{A} - \pmb{B})^{2} \right]}

.. math::

    K_{CD} = \sqrt{2} \pi^{\frac{5}{4}} \frac{1}{\gamma + \delta} \exp{ \left[ - \frac{\gamma \delta}{\gamma + \delta} (\pmb{C} - \pmb{D})^{2} \right]}

.. math::

    T = \frac{(\alpha + \beta)(\gamma + \delta)}{\alpha + \beta + \gamma + \delta} (\pmb{P} - \pmb{Q})^{2}

.. math::

    \pmb{P} = \frac{\alpha \pmb{A} + \beta \pmb{B}}{\alpha + \beta} 

    \pmb{Q} = \frac{\gamma \pmb{C} + \delta \pmb{D}}{\gamma + \delta}

.. math::

    \pmb{1}_{i} = (\delta_{ix}, \delta_{iy}, \delta_{iz})


漸化式は

.. math::

    \langle (\pmb{a} + \pmb{1})_{i} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} 
    &= (P_{i} - A_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} 
    - (W_{i} - P_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \\
    &+ \frac{a_{i}}{2 (\alpha+\beta)} \left\{ \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} -\frac{\gamma \delta}{\alpha+\beta+\gamma+\delta} \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\} \\
    &+ \frac{b_{i}}{2 (\alpha+\beta)} \left\{ \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m)} -\frac{\gamma \delta}{\alpha+\beta+\gamma+\delta} \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\} \\
    &+\frac{1}{2(\alpha+\beta+\gamma+\delta)} \left\{ c_{i} \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m+1)} + d_{i} \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m+1)} \right\}

.. math::

    \langle \pmb{a} (\pmb{b} + \pmb{1})_{i}| \pmb{c} \pmb{d} \rangle^{(m)} 
    &= (P_{i} - B_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} 
    - (W_{i} - P_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \\
    &+ \frac{a_{i}}{2 (\alpha+\beta)} \left\{ \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} -\frac{\gamma \delta}{\alpha+\beta+\gamma+\delta} \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\} \\
    &+ \frac{b_{i}}{2 (\alpha+\beta)} \left\{ \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m)} -\frac{\gamma \delta}{\alpha+\beta+\gamma+\delta} \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\} \\
    &+\frac{1}{2(\alpha+\beta+\gamma+\delta)} \left\{ c_{i} \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m+1)} + d_{i} \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m+1)} \right\}

.. math::

    \langle \pmb{a} \pmb{b}| (\pmb{c} + \pmb{1})_{i} \pmb{d} \rangle^{(m)} 
    &= (Q_{i} - C_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} 
    - (W_{i} - Q_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \\
    &+ \frac{c_{i}}{2 (\gamma+\delta) } \left\{ \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m)} -\frac{\alpha \beta}{\alpha+\beta+\gamma+\delta } \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m+1)} \right\} \\
    &+ \frac{d_{i}}{2 (\gamma+\delta) } \left\{ \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m)} -\frac{\alpha \beta}{\alpha+\beta+\gamma+\delta } \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m+1)} \right\} \\
    &+\frac{1}{2(\alpha+\beta+\gamma+\delta)} \left\{ a_{i} \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} + b_{i} \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\}

.. math::

    \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} + \pmb{1})_{i} \rangle^{(m)} 
    &= (Q_{i} - D_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m)} 
    - (W_{i} - Q_{i}) \langle \pmb{a} \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} \\
    &+ \frac{c_{i}}{2 (\gamma+\delta) } \left\{ \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m)} -\frac{\alpha \beta}{\alpha+\beta+\gamma+\delta } \langle \pmb{a} \pmb{b}| (\pmb{c} -\pmb{1}_{i}) \pmb{d} \rangle^{(m+1)} \right\} \\
    &+ \frac{d_{i}}{2 (\gamma+\delta) } \left\{ \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m)} -\frac{\alpha \beta}{\alpha+\beta+\gamma+\delta } \langle \pmb{a} \pmb{b}| \pmb{c} (\pmb{d} -\pmb{1}_{i}) \rangle^{(m+1)} \right\} \\
    &+\frac{1}{2(\alpha+\beta+\gamma+\delta)} \left\{ a_{i} \langle (\pmb{a} -\pmb{1}_{i}) \pmb{b}| \pmb{c} \pmb{d} \rangle^{(m+1)} + b_{i} \langle \pmb{a} (\pmb{b} -\pmb{1}_{i})| \pmb{c} \pmb{d} \rangle^{(m+1)} \right\}

.. math::

    \pmb{W} = \frac{(\alpha+\beta) \pmb{P} + (\gamma+\delta) \pmb{Q}}{\alpha+\beta +\gamma+\delta}


補助積分の計算
-----------------------------------------------------------------------


:math:`F_{m}(T)` は補助積分とよばれる。

.. math::

    F_{m}(T) = \int_{0}^{1}{ t^{2m} e^{-Tt^{2}}} dt


補助積分は多数回よばれる(2電子積分の場合、形式上 :math:`N_{bf}^{4}` 回)ため、
計算精度を保ちつつ高速に演算しなくてはならない。
ここでは、 :math:`0 \leq T \leq T_{f}` の領域では4項のTaylor展開を、 :math:`T_{f} < T` の領域では漸近展開を用いて計算する方法 [ref:McMurchie1]_ を示す。
:math:`T_{f}` の値には、 :math:`T_{f} = 2m+36` がよく用いられる [ref:Head-Gordon1]_ 。

:math:`F_{m}(T)` の微分は次のとおりである。

.. math::

    F_{m+1}(T) = -\frac{d}{dT} F_{m}(T)

これを用いて、補助積分の4項のTaylor展開は次のように求められる。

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



McMurchie−Davidson法
-----------------------------


Rys-quadrature法
-----------------------------


カットオフ法
=============================

分子が大きくなれば大きくなるほど中心距離が離れる積分ペアが多くなるため、分子積分の多くが0に近い値になる。
カットオフ法は、分子積分の上限値をあらかじめ簡単な式で見積もっておき、
十分小さいと見込まれる場合はその積分計算処理を省いて高速化する方法である。

カットオフ法でよく用いられる方法は、Schwarzの不等式によるカットオフである。
Schwarzの不等式によって、分子積分の値はで数学的に上限値を抑えられる。
4中心2電子積分の場合は以下のように上限値が見積もられる。

.. math::

    \langle pq|rs \rangle \leq \sqrt{\langle pq|pq \rangle} \sqrt{\langle rs|rs \rangle} 

3中心積分の場合は以下の通り。

.. math::

    \langle pq|\alpha \rangle \leq \sqrt{\langle pq|pq \rangle} \sqrt{\langle \alpha|\alpha \rangle} = \sqrt{\langle pq|pq \rangle}


Schwarzの不等式によるカットオフ法は、数学的に厳密であるので
(閾値を適切に設定していれば)計算精度を制御しつつ高速演算が可能である。
とはいえ、:math:`\langle pq|pq \rangle` の計算量はそれなりに大きく、大規模分子では無視できない。

そこで、4中心2電子積分の場合は前述の :math:`K` の値を使って、
明らかに0に近い :math:`K` を持つ積分をカットする方法も同時に行われる。
これは4つの軌道がs型であると想定することと同じである。
ただし、この場合はSchwarzの不等式ほど厳密ではないので、
(本当は大きな積分値をもつ分子積分を捨てない)安全のために閾値を十分小さく取る必要がある。

このようなカットオフ法を採用することによって、
4中心2電子積分の計算量は :math:`O(N_{bf}^{4})` から :math:`O(N_{bf}^{2})` 程度までには落とすことが可能である。 

一般に :math:`O(N_{bf})` 法とよばれているものは、さらに大胆なカットオフを採用している。
例えばLin-K法では、密度行列が距離に応じて指数関数的に減衰することを利用している  [ref:Schwegler]_ [ref:Ochsenfeld1]_ [ref:Ochsenfeld2]_ 。

.. math::

    \rho(r, r') \sim e^{-|r-r'|/\ell}

ここで :math:`\ell` は系に応じて決められる経験的パラメータであり、
HOMO-LUMOギャップと関係する(絶縁体であればあるほど電子構造の局所化が進み、電子密度の距離に応じた指数関数的減衰が大きくなる)。
このようなカットオフ法により :math:`O(N_{bf})` 法(リニアスケーリング)が達成される系もあるが、
カットオフにより計算結果が変わることもあり、使用には注意が必要である。


PARI-K法
-----------------------------

[ref:Manzer1]_
[ref:Merlot]_
[ref:Weigenda]_


occ-RI-K法
-----------------------------

[ref:Manzer2]_

参考文献
=============================

.. [ref:Reine] S. Reine, T. Helgaker, R. Lindh, "Multi-electron integrals", Comput. Mol. Sci., 2, 290-303 (2012); https://doi.org/10.1002/wcms.78
.. [Ref:1] S. F. Boys, Proc. R. Soc. London Ser. A 200, 542 (1950).
.. [Ref:2] V. R. Saunders, in Computational Techniques in Quantum Chemistry and Molecular Physics, edited by G. H. F. Diercksen, B. T. Sutcliffe, and A. Veillard (D. Reidel, Dordrecht, 1975), p. 347.
.. [Ref:3] L. E. McMurchie and E. R. Davidson, J. Comput. Phys. 26, 218 (1978).
.. [Ref:4] H. F. King and M. Dupuis, J. Comput. Phys. 21, 144 (1976).
.. [Ref:5] M. Dupuis, J. Rys, and H. F. King, J. Chem. Phys. 65, 111(1976).
.. [ref:McMurchie1] L.E. McMurchie, E.R. Davidson, "One- and two-electron integrals over cartesian gaussian functions", J. Comput. Phys., 26(2), 218-231 (1978); https://doi.org/10.1016/0021-9991(78)90092-X
.. [ref:Head-Gordon1] M. Head-Gordon. J. A. Pople, "A method for two‐electron Gaussian integral and integral derivative evaluation using recurrence relations", J. Chem. Phys. 89(9), 5777-5786 (1988); https://doi.org/10.1063/1.455553
.. [ref:7] P. M. W. Gill, M. Head-Gordon, and J. A. Pople, J. Phys. Chem. 94, 5564 (1990).
.. [ref:Obara1] S. Obara, A. Saika, "Efficient recursive computation of molecular integrals over Cartesian Gaussian functions", J. Chem. Phys. 84(7), 3963-3974 (1986); https://doi.org/10.1063/1.450106
.. [ref:Obara2] S. Obara, A. Saika, "General recurrence formulas for molecular integrals over Cartesian Gaussian functions", J. Chem. Phys. 89(3), 1540-1559 (1988); https://doi.org/10.1063/1.455717
.. [ref:Gill1] P.M.W. Gill, M. Head-Gordon, J.A. Pople, "Efficient computation of two-electron - repulsion integrals and their nth-order derivatives using contracted Gaussian basis sets", J. Phys. Chem., 94, 14, 5564–5572 (1990); https://doi.org/10.1021/j100377a031
.. [ref:Gill2] P.M.W. Gill, J.A. Pople, "The prism algorithm for two-electron integrals", Int. J. Quant. Chem., 40, 753-772 (1991); https://doi.org/10.1002/qua.560400605
.. [ref:Gill3] P.M.W. Gill, A.T.B. Gilbert, T.R. Adams, "Rapid evaluation of two-center two-electron integrals", J. Comput. Chem., 21, 1505-1510 (2000); https://doi.org/10.1002/1096-987X(200012)21:16<1505::AID-JCC7>3.0.CO;2-4
.. [ref:Schwegler] E. Schwegler, M. Challacombe, M. Head-Gordon, "Linear scaling computation of the Fock matrix. II. Rigorous bounds on exchange integrals and incremental Fock build", J. Chem. Phys. 106(23), 9708-9717 (1997); https://doi.org/10.1063/1.473833
.. [ref:Ochsenfeld1] C. Ochsenfeld, C.A. White, M. Head-Gordon, "Linear and sublinear scaling formation of Hartree–Fock-type exchange matrices", J. Chem. Phys. 109(5), 1663-1669 (1998); https://doi.org/10.1063/1.476741
.. [ref:Ochsenfeld2] C. Ochsenfeld, "Linear scaling exchange gradients for Hartree–Fock and hybrid density functional theory", Chem. Phys. Lett., 327, 216-223 (2000); https://doi.org/10.1016/S0009-2614(00)00865-4
.. [ref:Manzer1] S.F. Manzer, E. Epifanovsky, M. Head-Gordon, "Efficient Implementation of the Pair Atomic Resolution of the Identity Approximation for Exact Exchange for Hybrid and Range-Separated Density Functionals", J. Chem. Theory Comput., 11, 518–527 (2015); https://doi.org/10.1021/ct5008586
.. [ref:Merlot] P. Merlot, T. Kjærgaard, T. Helgaker, R. Lindh, F. Aquilante, S. Reine, T.B. Pedersen, "Attractive electron–electron interactions within robust local fitting approximations", J. Comput. Chem., 34, 1486-1496 (2013); https://doi.org/10.1002/jcc.23284
.. [ref:Weigenda] F. Weigenda, "A fully direct RI-HF algorithm: Implementation, optimised auxiliary basis sets, demonstration of accuracy and efficiency", Phys. Chem. Chem. Phys., 4, 4285-4291 (2002); https://doi.org/10.1039/B204199P
.. [ref:Manzer2] S. Manzer, P.R. Horn, N. Mardirossian, M. Head-Gordon, "Fast, accurate evaluation of exact exchange: The occ-RI-K algorithm", J. Chem. Phys. 143, 024113 (2015); https://doi.org/10.1063/1.4923369

