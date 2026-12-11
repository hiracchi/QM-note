=============================
溶媒効果
=============================

基礎方程式
=============================

Poisson方程式
-----------------------------

与えられた電荷分布 :math:`\rho` のとき、
静電ポテンシャル :math:`\phi` は次のPoisson方程式を満たす。

.. math::

    \Delta \phi = - \frac{\rho}{\epsilon_{0}}


手法
=============================

Polarizable Continuum Model (PCM) [ref:PCM_review]_
---------------------------------------------------

The Polarizable Continuum Model (PCM) using the integral equation formalism variant (IEFPCM) is the default SCRF method. 
This method creates the solute cavity via a set of overlapping spheres. 

It was initially devised by Tomasi and coworkers and Pascual-Ahuir and coworkers [Miertus81, Miertus82, Pascual-Ahuir94], 
and it has been further developed in Gaussian by the Tomasi, Barone and Mennucci groups as well as Gaussian, Inc. researchers and collaborators [Cossi96, Barone97, Cances97, Mennucci97, Mennucci97a, Barone98, Cossi98, Barone98a, Cammi99, Cossi99, Tomasi99, Cammi00, Cossi00, Cossi01, Cossi01a, Cossi02, Cossi03, Cammi09, Cammi10, Scalmani10, Lipparini10, Caricato12b].

The model of Chipman [Chipman00] is closely related to this method [Cances01].


SMD [ref:SMD]_
-----------------------------

Gaussian also offers the SMD variation of IEFPCM of Truhlar and workers [Marenich09] via the SMD option. 
This is the recommended choice for computing ΔG of solvation.



参考文献
===================

.. [ref:PCM_review] J. Tomasi, B. Mennucci, and R. Cammi, “Quantum mechanical continuum solvation models,” Chem. Rev., 105 (2005) 2999-3093. DOI: 10.1021/cr9904009
.. [ref:SMD] A.V. Marenich, C.J. Cramer, D.G. Truhlar, "Universal Solvation Model Based on Solute Electron Density and on a Continuum Model of the Solvent Defined by the Bulk Dielectric Constant and Atomic Surface Tensions", J. Phys. Chem. B, 113(18), 6378-6396 (2009); https://doi.org/10.1021/jp810292n
