==========
ROKS方程式
==========

制限開殻Kohn-Sham(Restricted Open-Shell Kohn-Sham; ROKS)法は、
ラジカルや遷移金属錯体などの開殻系に対して、
:math:`\alpha` スピンと :math:`\beta` スピンで共通の空間軌道を用いるDFT手法である。
非制限Kohn-Sham(UKS)法ではスピン汚染(spin contamination)が生じうるのに対し、
ROKS法では単一のスピン固有状態を保ったまま計算できる利点がある。


電子密度の関係
==============

二重占有軌道(閉殻軌道)の寄与による電子密度を :math:`\rho_{c}` 、
単一占有軌道(開殻軌道、ここでは :math:`\alpha` スピンとする)の寄与による電子密度を :math:`\rho_{o}` とすると、
全電子密度 :math:`\rho` および各スピン密度 :math:`\rho_{\uparrow}, \rho_{\downarrow}` は次式で表される。

.. math::

    \rho = \rho_{c} + \rho_{o} = \rho_{\uparrow} + \rho_{\downarrow}

.. math::

    \rho_{\uparrow} &= \frac{1}{2} \rho_{c} + \rho_{o} \\
    \rho_{\downarrow} &= \frac{1}{2} \rho_{c}


統一されたROKS方程式
====================

ROKS法では閉殻軌道と開殻軌道で異なる有効ハミルトニアンが作用するため、
これらを単一の有効Kohn-Sham行列 :math:`\pmb{F}` にまとめた統一結合演算子(unified coupling operator)を構成し、
通常の一般化固有値問題 :math:`\pmb{F}\pmb{C} = \pmb{S}\pmb{C}\pmb{\epsilon}` として解く。

.. math::

    \pmb{F} &= (\pmb{I} - \pmb{S}\pmb{P}_{o})\pmb{F}_{c}(\pmb{I} - \pmb{P}_{o}\pmb{S}) + (\pmb{I} - \pmb{S}\pmb{P}_{c})\pmb{F}_{o}(\pmb{I} - \pmb{P}_{c}\pmb{S}) \\
            &\quad + \pmb{S}\left\{ \pmb{P}_{c} (\pmb{F}_{c} - \pmb{F}_{o}) \pmb{P}_{o} + \pmb{P}_{o} (\pmb{F}_{c} - \pmb{F}_{o})\pmb{P}_{c} \right\}\pmb{S}

ここで各行列は以下をあらわす。

- :math:`\pmb{I}` : 単位行列
- :math:`\pmb{S}` : 基底関数の重なり行列
- :math:`\pmb{P}_{c}, \pmb{P}_{o}` : それぞれ閉殻軌道・開殻軌道に対応する密度行列
- :math:`\pmb{F}_{c}, \pmb{F}_{o}` : それぞれ閉殻軌道・開殻軌道に対するKohn-Sham行列

