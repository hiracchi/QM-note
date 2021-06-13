===================
QCLO法
===================

QCLO作成法
===================


.. math::

    { \left( {\bf{C}}^{AO}_{LO} \right) }^{\dagger} {\bf{F}}^{AO} {\bf{C}}^{AO}_{LO} = {\bf{F}}^{LO}

    {\bf{F}}^{LO}{\bf{C}}^{LO}_{QCLO} = {\bf{C}}^{LO}_{QCLO} {\bf{\epsilon}}_{QCLO}

    {\bf{C}}^{AO}_{LO} {\bf{C}}^{LO}_{QCLO} = {\bf{C}}^{AO}_{QCLO}


LO計算
===================

Pipek-Mezey法 [ref:Pipek_Mezey]_
--------------------------------

1つの分子軌道に1つの電子が入っていれば、その分子軌道について原子の電子の総和は1である。

.. math::

    \sum_{A}^{N_{atom}} Q_{Ai} = 1

:math:`Q_{Ai}` は :math:`i` 番目の分子軌道について原子 :math:`A` のMulliken電子数をあらわす。

.. math::

    Q_{Ai} = \frac{1}{2} \sum_{p}^{N_{bf}}{ \sum_{q \in A} { \{ C^{*}_{pi} S_{pq} C_{qi} + C^{*}_{qi} S_{qp} C_{pi} \} }}

ここで :math:`\pmb{S}` は重なり積分、 :math:`N_{bf}` は基底関数の総数をあらわす。

1つの分子軌道における原子ごとの電子数の平均(均一分布)は :math:`\frac{1}{N_{atom}}` であるので、
実際の電子分布と均一分布の電子数の差の2乗和 :math:`\pmb{L}` は

.. math::

    L &= \sum_{A}^{N_{atom}} \left( Q_{Ai} - \frac{1}{N_{atom}} \right)^{2} \\
    &= \sum_{A}^{N_{atom}} (Q_{Ai})^{2} - \frac{1}{N_{atom}}

第2項は定数であるので、第1項が最大になるように軌道の変換を行う。

全ての分子軌道について扱うので、第1項の和を局在化の指標とする。
すなわち、つぎの指標 :math:`G` が最大の時、全ての分子軌道がもっとも局在化しているとみなす。

.. math::
    :label: func_G

    G = \sum_{i}^{N_{occ.}} \sum_{A}^{N_{atom}} \left( Q_{Ai} \right)^{2}

ここで :math:`N_{occ.}` は占有軌道の数である。

:math:`G` を最大にするために :math:`2 \times 2` のユニタリ行列を使い、
2つの分子軌道に対し逐次、変換を行う。

任意の :math:`i, j` 番目の分子軌道の組 :math:`(\phi_{i}, \phi_{j})` から
:math:`(\phi^{'}_{i}, \phi^{'}_{j})` へのユニタリ変換は次のようにあらわすことができる。

.. math::
    :label: unitary-trans

    \begin{pmatrix}
    \phi^{'}_{i} \\
    \phi^{'}_{j} \\
    \end{pmatrix}
    = 
    \begin{pmatrix}
     \cos \gamma & \sin \gamma \\
    -\sin \gamma & \cos \gamma \\
    \end{pmatrix}
    \begin{pmatrix}
    \phi_{i} \\
    \phi_{j} \\
    \end{pmatrix}


:math:`(\phi_{i}, \phi_{j})` の代わりに :eq:`unitary-trans` の :math:`(\phi^{'}_{i}, \phi^{'}_{j})` を
:eq:`func_G` に代入すると、変換後の :math:`G` は次のようになる。


.. math::
    :label: G-value-2

    G(\phi^{'}_{i}, \phi^{'}_{j}) = G(\phi_{i}, \phi_{j}) + A_{ij} + (A_{ij^{2} + B_{ij}^{2}})^{1/2} \cos{4 (\gamma - \alpha)}

.. math::

    \left\{
    \begin{array}{l}
    \sin 4\alpha &=  B_{ij} / (A_{ij}^{2} + B_{ij}^{2})^{1/2} \\
    \cos 4\alpha &= -A_{ij} / (A_{ij}^{2} + B_{ij}^{2})^{1/2}
    \end{array}
    \right.


.. math::

    A_{ij} &= \sum_{A}^{N_{atom}} \left\{ Q_{Aij}^{2} - \frac{1}{4} \left( Q_{Ai} - Q_{Aj} \right)^{2} \right\}

    B_{ij} &= \sum_{A}^{N_{atom}} \left\{ Q_{Aij} \left(Q_{Ai} - Q_{Aj}\right) \right\}

    Q_{Aij} &= \frac{1}{2} \sum_{p}^{N_{bf}}{ \sum_{q \in A} { \{ C^{*}_{pi} S_{pq} C_{qj} + C^{*}_{qi} S_{qp} C_{pj} \} }}


Gが最大になる :math:`\gamma` を探し出す。
:eq:`G-value-2` の :math:`\cos4(\gamma - \alpha) = 1` になれば良いので、
最大となる :math:`\gamma` は次のようにあらわせる。

.. math::

    4 (\gamma - \alpha) &= 2 k \pi \qquad (k = 0, 1, 2, \cdots)

    \gamma - \alpha &= \frac{1}{2} k \pi

    \gamma &= \alpha + \frac{1}{2} k \pi

実際の計算では、 :math:`\gamma` の定義域を :math:`-\frac{\pi}{4} < \gamma < \frac{\pi}{4}` とすることで
無駄な逆戻りを防ぐことができる。
以上の操作をすべての :math:`i, j` の組み合わせについて行う。
すべての分子軌道の組み合わせを計算し、前回と今回の :math:`G` の差が一定値以下であれば収束したとみなす。

参考文献
===================

.. [ref:Pipek_Mezey] J. Pipek, P.G. Mezey, J. Chem. Phys., 90, 4916 (1989)
