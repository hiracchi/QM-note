=============================
Density of states
=============================

[ref:Rochefort]_ [ref:Gómez-Jeria]_

Gaussian function
=============================

.. math::

    DOS(\epsilon) = \sum_{i} \left\{ \frac{n_{i}}{\omega (\pi / 2)^{1/2}} \exp{\left( \frac{-2 (\epsilon - \epsilon_{i})^{2}}{\omega^{2}}\right)} \right\}


Lorentzian function
=============================

.. math::

    DOS(\epsilon) = \sum_{i} \left\{ \frac{2 n_{i} \omega}{\pi (\omega^{2} + 4(\epsilon - \epsilon_{i})^{2}) } \right\}

:math:`\epsilon_{i}` は :math:`i` 番目の分子軌道のエネルギーをあらわす。
:math:`\omega` は分解能(論文では 0.2 eV や 0.05 eV),  :math:`n_{i}` は :math:`i` 番目の分子軌道の電子占有数。


参考文献
=============================

.. [ref:Rochefort] A. Rochefort, D.R. Salahub, P. Avouris, "Effects of Finite Length on the Electronic Structure of Carbon Nanotubes", J. Phys. Chem. B, 103, 641–646 (1999); https://doi.org/10.1021/jp983725m
.. [ref:Gómez-Jeria] J.S. Gómez-Jeria, "ON THE USE OF THE WHOLE EIGENVALUE SPECTRUM TO OBTAIN SINGLE MOLECULE BAND STRUCTURES AND SOLID BAND GAPS FOR MOLECULAR ELECTRONICS STUDIES", J. Chil. Chem. Soc., 51, 905-912 (2006); https://doi.org/10.4067/S0717-97072006000200014
