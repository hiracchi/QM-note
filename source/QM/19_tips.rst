=============================
SCF解の性質
=============================

the orthonormality of the MOs
=============================

.. math::

    \pmb{C}^{\dagger} \pmb{S} \pmb{C} = \pmb{I}


- 導出

.. math::

    \pmb{S} = \langle p q \rangle \\
    \pmb{C} = | p \rangle 

より

.. math::

    \pmb{C}^{\dagger} \pmb{S} \pmb{C} &= | q \rangle \langle pq \rangle \langle p| \\
    &= \delta_{qp} \delta_{pq} = \pmb{I} 

Hermiticity
=============================

.. math::

    \pmb{P}^{\dagger} = \pmb{P}

- 導出

.. math::

    P_{pq} &= \sum_{i}^{N_{occ.}} C^{\dagger}_{ip} C_{qi} \\
    &= \sum_{i}^{N_{occ.}} C_{qi} C^{\dagger}_{ip} \\
    &= \sum_{i}^{N_{occ.}} C^{\dagger}_{iq} C_{pi} \\
    &= P_{qp}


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

    \pmb{P} = \pmb{C}^{occ. \dagger} \pmb{C}^{occ.}

よって

.. math::

    \pmb{P} \pmb{S} \pmb{P} = \pmb{C}^{occ. \dagger} \pmb{C}^{occ.} \pmb{S} \pmb{C}^{occ. \dagger} \pmb{C}^{occ.}


:math:`\pmb{C} \pmb{S} \pmb{C}^{\dagger} = 1` より

.. math::

    \pmb{P} \pmb{S} \pmb{P} &= \pmb{C}^{occ. \dagger} (\pmb{C}^{occ.} \pmb{S} \pmb{C}^{occ. \dagger}) \pmb{C}^{occ.} \\
    &= \pmb{C}^{occ. \dagger} \pmb{C}^{occ.} \\
    & = \pmb{P}



Dirac commutator/SCF condition Commutator 
=============================================================

.. math::

    \pmb{F} \pmb{P} \pmb{S} - \pmb{S} \pmb{P} \pmb{F} = \pmb{0}


- 導出 [ref:commutator]_

Hartree-Fock-Roothaan(Kohn-Sham-Roothaan)方程式とその共役を考える。
:math:`C^{occ.}` はLCAO係数行列のうち、占有軌道のみのLCAO係数行列である。

.. math::

    \pmb{F} \pmb{C}^{occ.} = \pmb{S} \pmb{C}^{occ.} \pmb{\epsilon} \\
    \pmb{C}^{occ. \dagger} \pmb{F} = \pmb{C}^{occ. \dagger} \pmb{S} \pmb{\epsilon}

密度行列は以下のようであった。

.. math::

    \pmb{P} = \pmb{C}^{occ. \dagger} \pmb{C}^{occ.}

したがって、両辺にそれぞれ :math:`C^{occ. \dagger}S` 、 :math:`SC^{occ.}` をかけると

.. math::

    \pmb{F} \pmb{C}^{occ.} (\pmb{C}^{occ. \dagger} \pmb{S}) = \pmb{S} \pmb{C}^{occ.} \pmb{\epsilon} (\pmb{C}^{occ. \dagger} \pmb{S}) \\
    (\pmb{S} \pmb{C}^{occ.}) \pmb{C}^{occ. \dagger} \pmb{F} = (\pmb{S} \pmb{C}^{occ.}) \pmb{\epsilon} \pmb{C}^{occ. \dagger} \pmb{S}

よって、2つの等式を引き算すると

.. math::

    \pmb{F} \pmb{C}^{occ.} (\pmb{C}^{occ. \dagger} \pmb{S}) - (\pmb{S} \pmb{C}^{occ.}) \pmb{C}^{occ. \dagger} \pmb{F} = \pmb{0} \\
    \pmb{FPS} - \pmb{SPF} = \pmb{0}



参考文献
=============================

.. [ref:commutator] Dirac PAM. Note on the interpretation of the den- sity matrix in the many-electron problem. Math Proc Camb Philos Soc 1931, 27:240–243.
