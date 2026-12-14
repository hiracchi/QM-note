===================
QCLO法
===================

擬カノニカル局在化軌道(quasi-canonical localized orbital; QCLO)
================================================================

擬カノニカル局在化軌道(QCLO) [ref:Kashiwagi1]_ は分子内の任意の軌道空間(フラグメント)内に局在化しつつ、
フラグメント内ではカノニカルな性質を持つ局在化軌道である。

QCLO法は、このQCLOを利用して大規模分子の初期値を作成する方法である [ref:Nishino]_ [ref:Inaba1]_ [ref:Inaba2]_。
QCLO法による大規模分子の初期波動関数を作成は以下の手順でおこなう。
まず、サブユニット分子(QCLO法ではフレーム分子とよぶ)の正準分子軌道計算を行う。
サブユニットの正準分子軌道が得られたら、局在化軌道を求める。
続いて、大規模分子の構成要素(フラグメントとよぶ)の局在化軌道からQCLOを求め、
フラグメントのQCLOを集めて大規模分子の初期波動関数とする。
フレーム分子の初期波動関数を得るために、さらに小さなフレーム分子から初期波動関数を組み立てることもできる。
大規模分子系を階層的なフレーム分子に分割し、大規模分子系の初期波動関数を計算する手順を計算シナリオとよぶ。

.. figure:: QCLO/senario.drawio.*
   :align: center
   :width: 85%

   一般的なポリペプチド鎖におけるQCLO計算シナリオの模式図。各ステップでフレーム分子の末端をACE・NMEで保護し、段階的に大きなフレーム分子へ組み上げる。

.. figure:: QCLO/senario_1npo.drawio.*
   :align: center
   :width: 85%

   9残基ペプチド(1NPO、1番目と6番目の残基間にジスルフィド結合を含む例)に対するQCLO計算シナリオの例。


QCLO作成法
===================

あるフラグメントにおけるQCLOを求めるには、まずそのフラグメントに属する局在化軌道 :math:`{\bf{C}}^{AO}_{LO}` を選び出す。
局在化軌道の計算には以下に示す電子数局在化法などが用いられる。
この局在化軌道を用いてフレーム分子全体のKohn-Sham(Fock)行列を線形変換すると、
フラグメントのKohn-Sham(Fock)行列 :math:`{\bf{F}}^{LO}` が得られる。

.. math::

    { \left( {\bf{C}}^{AO}_{LO} \right) }^{\dagger} {\bf{F}}^{AO} {\bf{C}}^{AO}_{LO} = {\bf{F}}^{LO}

この行列の次元は、フラグメントの局在化軌道の数になるはずである。
これを対角化するとQCLOが得られる。
このように、QCLOはフラグメントの局在化軌道のみで展開している局在化軌道であり、
またカノニカルな解であるため、そのフラグメントのカノニカル軌道としての性格を兼ね備えている。

.. math::

    {\bf{F}}^{LO}{\bf{C}}^{LO}_{QCLO} = {\bf{C}}^{LO}_{QCLO} {\bf{\epsilon}}_{QCLO}

なお、このQCLOをもとの基底関数に戻すには以下の変換を行えば良い。

.. math::

    {\bf{C}}^{AO}_{LO} {\bf{C}}^{LO}_{QCLO} = {\bf{C}}^{AO}_{QCLO}


LO計算
===================

電子数局在化(Pipek-Mezey)法 [ref:Pipek]_
----------------------------------------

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

    G(\phi^{'}_{i}, \phi^{'}_{j}) = G(\phi_{i}, \phi_{j}) + A_{ij} + (A_{ij}^{2} + B_{ij}^{2})^{1/2} \cos{4 (\gamma - \alpha)}

.. math::

    \left\{
    \begin{aligned}
    \sin 4\alpha &=  B_{ij} / (A_{ij}^{2} + B_{ij}^{2})^{1/2} \\
    \cos 4\alpha &= -A_{ij} / (A_{ij}^{2} + B_{ij}^{2})^{1/2}
    \end{aligned}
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

.. [ref:Kashiwagi1] H. Kashiwagi, H. Iwai, K. Tokieda, M. Era, T. Sumita, T. Yoshihiro F. Sato, "Convergence process with quasi-canonical localized orbital in all-electron SCF calculation on proteins", Mol. Phys., 101(1-2), 81-86, (2003); https://doi.org/10.1080/0026897021000026854
.. [ref:Pipek] J. Pipek, P.G. Mezey, "A fast intrinsic localization procedure applicable for ab initio and semiempirical linear combination of atomic orbital wave functions", J. Chem. Phys., 90(9), 4916-4926 (1989); https://doi.org/10.1063/1.456588
.. [ref:Nishino] N. Nishino-Uemura, T. Hirano, F. Sato, "Study of the quasicanonical localized orbital method based on protein structures", J. Chem. Phys. 127(18), 184106 (2007); https://doi.org/10.1063/1.2786998
.. [ref:Inaba1] T. Inaba, S. Tahara, N. Nisikawa, H. Kashiwagi, F. Sato, "All-electron density functional calculation on insulin with quasi-canonical localized orbitals", J. Comput. Chem., 26(10), 987-993 (2005); https://doi.org/10.1002/jcc.20239
.. [ref:Inaba2] T. Inaba, N. Tsunekawa, T. Hirano, T. Yoshihiro, H. Kashiwagi, F. Sato, "Density functional calculation of the electronic structure on insulin hexamer", Chem. Phys. Lett., 434(4-6), 331-335 (2007); https://doi.org/10.1016/j.cplett.2006.12.024


