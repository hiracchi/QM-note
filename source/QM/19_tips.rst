=============================
SCF解の性質
=============================

the orthonormality of the MOs
=============================

.. math::

    \pmb{C}^{\dagger} \pmb{S} \pmb{C} = \pmb{I}


- 導出

分子軌道 :math:`\psi_{i} = \sum_{p} C_{pi} g_{p}` の正規直交性 :math:`\langle \psi_{i} | \psi_{j} \rangle = \delta_{ij}` より

.. math::

    \left( \pmb{C}^{\dagger} \pmb{S} \pmb{C} \right)_{ij} = \sum_{pq} C^{*}_{pi} S_{pq} C_{qj} = \langle \psi_{i} | \psi_{j} \rangle = \delta_{ij}

Hermiticity
=============================

.. math::

    \pmb{P}^{\dagger} = \pmb{P}

- 導出

.. math::

    P_{pq} &= \sum_{i}^{N_{occ.}} C_{pi} C^{*}_{qi} \\
    P^{*}_{qp} &= \left( \sum_{i}^{N_{occ.}} C_{qi} C^{*}_{pi} \right)^{*} = \sum_{i}^{N_{occ.}} C^{*}_{qi} C_{pi} = P_{pq}


N-representability
=============================

.. math::

    Tr [\pmb{P} \pmb{S}] = N_{elec}

- 導出

.. math::

    N_{elec} &= \int \rho(\pmb{r}) d\pmb{r} \\
    &= \sum_{pq} P_{pq} \int g_{p}(\pmb{r}) g_{q}(\pmb{r}) d\pmb{r} \\
    &= \sum_{pq} P_{pq} S_{pq} \\
    &= Tr(\pmb{P} \pmb{S})


Idempotency
=============================

.. math::

    \pmb{P} \pmb{S} \pmb{P} = \pmb{P}

- 導出

密度行列は以下のようであった。

.. math::

    \pmb{P} = \pmb{C}^{occ.} \pmb{C}^{occ. \dagger}

よって

.. math::

    \pmb{P} \pmb{S} \pmb{P} = \pmb{C}^{occ.} \pmb{C}^{occ. \dagger} \pmb{S} \pmb{C}^{occ.} \pmb{C}^{occ. \dagger}


:math:`\pmb{C}^{occ. \dagger} \pmb{S} \pmb{C}^{occ.} = \pmb{I}` より

.. math::

    \pmb{P} \pmb{S} \pmb{P} &= \pmb{C}^{occ.} (\pmb{C}^{occ. \dagger} \pmb{S} \pmb{C}^{occ.}) \pmb{C}^{occ. \dagger} \\
    &= \pmb{C}^{occ.} \pmb{C}^{occ. \dagger} \\
    & = \pmb{P}



Dirac commutator/SCF condition Commutator 
=============================================================

.. math::

    \pmb{F} \pmb{P} \pmb{S} - \pmb{S} \pmb{P} \pmb{F} = \pmb{0}


- 導出 [ref:commutator]_

Hartree-Fock-Roothaan(Kohn-Sham-Roothaan)方程式とその共役を考える。
:math:`C^{occ.}` はLCAO係数行列のうち、占有軌道のみのLCAO係数行列である。
:math:`\pmb{F}` と :math:`\pmb{S}` はエルミート行列、 :math:`\pmb{\epsilon}` は実数の対角行列であることに注意する。

.. math::

    \pmb{F} \pmb{C}^{occ.} = \pmb{S} \pmb{C}^{occ.} \pmb{\epsilon} \\
    \pmb{C}^{occ. \dagger} \pmb{F} = \pmb{\epsilon} \pmb{C}^{occ. \dagger} \pmb{S}

密度行列は以下のようであった。

.. math::

    \pmb{P} = \pmb{C}^{occ.} \pmb{C}^{occ. \dagger}

したがって、1つ目の式に右から :math:`C^{occ. \dagger}S` を、2つ目の式に左から :math:`SC^{occ.}` をかけると

.. math::

    \pmb{F} \pmb{C}^{occ.} (\pmb{C}^{occ. \dagger} \pmb{S}) = \pmb{S} \pmb{C}^{occ.} \pmb{\epsilon} \pmb{C}^{occ. \dagger} \pmb{S} \\
    (\pmb{S} \pmb{C}^{occ.}) \pmb{C}^{occ. \dagger} \pmb{F} = \pmb{S} \pmb{C}^{occ.} \pmb{\epsilon} \pmb{C}^{occ. \dagger} \pmb{S}

よって、2つの等式を引き算すると

.. math::

    \pmb{F} \pmb{C}^{occ.} \pmb{C}^{occ. \dagger} \pmb{S} - \pmb{S} \pmb{C}^{occ.} \pmb{C}^{occ. \dagger} \pmb{F} = \pmb{0} \\
    \pmb{FPS} - \pmb{SPF} = \pmb{0}



参考文献
=============================

.. [ref:commutator] Dirac PAM. Note on the interpretation of the den- sity matrix in the many-electron problem. Math Proc Camb Philos Soc 1931, 27:240–243.
