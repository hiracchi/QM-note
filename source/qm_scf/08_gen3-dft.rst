================================
第3世代密度汎関数計算法(3G DFT)
================================

RI法は補助基底関数セットを用意することで、計算量のサイズ依存性を落とすことができた。
しかし、補助基底関数に依存する計算誤差をあらかじめ見積もることができないため、信頼性に欠ける部分がある。
Cholesky分解は正定値エルミート行列を下三角行列 :math:`\pmb{L}` とその共役転置 :math:`\pmb{L}^\dagger` との積に分解する行列演算である。
Cholesky分解は数学的に厳密に計算することが可能であるが、行または列を適切に入れ替える(pivot)ことで、
計算精度を制御しながら行列のrankを減らし、行列 :math:`\pmb{L}` のサイズを減らすことができる(low-rank Cholesky分解)。
第3世代密度汎関数法 [ref:Hirano]_ は、low-rank Cholesky分解を用いて分子積分を保持し、
SCF計算中は行列演算のみで解を求めるアルゴリズムである。
あらかじめユーザーが設定した計算精度に応じて行列 :math:`\pmb{L}` のサイズを変えることができる。
また、計算機に最適化された行列演算ライブラリを用いることで高速にSCF計算を実行することができることが利点である。
grid-free法を用いることでHartree-Fock-Roothaan法だけでなく、Kohn-Sham-Roothaan法でも利用可能である。


SCF繰り返し計算のフローチャート
==================================

第1世代は、いわゆるFILE法といわれるもので、
分子積分をSCF繰り返し計算前にファイルなどに保存し、
SCF繰り返し計算中は保存された値を読み込んで積分値を利用するものである。

.. graphviz::

    digraph scf_gen1 {
        node [width = 4];

        "start" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "converged?" [shape = diamond, fillcolor = "#fff4d6", color = "#c9a227"];
        "end" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "calculate and store ERIs to files" [fillcolor = "#ffe3cf", color = "#e07b39", penwidth = 1.8];

        "start" -> "calculate core Hamiltonian" 
        -> "calculate and store ERIs to files" 
        -> "setup density matrix"
        -> "use stored ERIs to calculate J and K" -> "calculate XC by grid-based integration" -> "construct the Kohn-Sham matrix" -> "solve FC=SCe"
        -> "converged?";
        "converged?" -> "end" [label = "yes", color = "#3c8d5a", fontcolor = "#3c8d5a"];
        "converged?" -> "setup density matrix" [label = "no", color = "#b5453a", fontcolor = "#b5453a"];
    }


第2世代は一般にはDirect法とよばれ、現在主流として使われている。
SCF繰り返し計算中にオンデマンドに分子積分を計算し、Fock行列を作成するものである。

.. graphviz::

    digraph scf_gen2 {
        node [width = 4];

        "start" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "converged?" [shape = diamond, fillcolor = "#fff4d6", color = "#c9a227"];
        "end" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "calculate ERIs and build J and K" [fillcolor = "#ffe3cf", color = "#e07b39", penwidth = 1.8];

        "start" -> "calculate core Hamiltonian" 
        -> "setup density matrix"
        -> "calculate ERIs and build J and K" 
        -> "calculate XC by grid-based integration" 
        -> "construct the Kohn-Sham matrix" 
        -> "solve FC=SCe"
        -> "converged?";
        "converged?" -> "end" [label = "yes", color = "#3c8d5a", fontcolor = "#3c8d5a"];
        "converged?" -> "setup density matrix" [label = "no", color = "#b5453a", fontcolor = "#b5453a"];
    }


以下のフローチャートが第3世代密度汎関数計算法である。
SCF繰り返し計算前に、4中心積分をCholeskyベクトルの形で保存し、
SCF繰り返し計算中はCholeskyベクトルから行列演算のみでRoothaan方程式を解くものである。

.. graphviz::

    digraph scf_gen3 {
        node [width = 4];

        "start" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "converged?" [shape = diamond, fillcolor = "#fff4d6", color = "#c9a227"];
        "end" [shape = box, style = "rounded,filled", penwidth = 1.6, fillcolor = "#dff3e4", color = "#3c8d5a"];
        "calculate and store ERIs as Cholesky vectors" [fillcolor = "#ffe3cf", color = "#e07b39", penwidth = 1.8];
        "build J and K by using the Cholesky vectors" [fillcolor = "#ffe3cf", color = "#e07b39", penwidth = 1.8];
        "calculate XC by grid-free method" [fillcolor = "#ffe3cf", color = "#e07b39", penwidth = 1.8];

        "start" -> "calculate core Hamiltonian" 
        -> "calculate and store ERIs as Cholesky vectors" 
        -> "setup density matrix"
        -> "build J and K by using the Cholesky vectors" 
        -> "calculate XC by grid-free method" 
        -> "construct the Kohn-Sham matrix" 
        -> "solve FC=SCe"
        -> "converged?";
        "converged?" -> "end" [label = "yes", color = "#3c8d5a", fontcolor = "#3c8d5a"];
        "converged?" -> "setup density matrix" [label = "no", color = "#b5453a", fontcolor = "#b5453a"];
    }


クーロン項およびFock交換項の計算
================================


4中心積分 :math:`\langle pq | rs \rangle` を行列要素とするスーパーマトリックス :math:`\pmb{V}` を考える。
これは正定値対称行列なのでCholesky分解できる。

.. math::

    V^{ERI}_{pq,rs} = \langle pq | rs \rangle \approx \sum_{K=1}^{M}{L^{ERI}_{K,pq} L^{ERI}_{K,rs}}

得られたコレスキーベクトル :math:`\pmb{L}` を使うと
クーロン項、Fock交換項は以下のように求められる。


.. math::

    J_{pq} = \sum_{rs}{P_{rs} \langle pq | rs \rangle} \approx \sum_{rs}\sum_{I}{L_{I,pq} L_{I,rs} P_{rs}}


.. math::

    K_{pq} &= - \frac{1}{2} \sum_{rs}{P_{rs} \langle pr | qs \rangle} \approx - \frac{1}{2} \sum_{I}\sum_{i}{X_{I,pi} X_{I,qi}} 

    X_{I,pi} &= \sum_{r} {L^{ERI}_{I,pr} Q_{ri}}

    P_{rs} &= \sum_{i}{Q_{ri} Q_{si}}


Cholesky分解の計算精度 :math:`\delta` は以下のように求められる。
任意の計算精度で分解が可能であり、それに応じてrankを下げることができる。
すなわち、求める計算精度に応じてコレスキーベクトル :math:`\pmb{L}` のサイズを削減することができる。

.. math::

    \left| \langle pq | rs \rangle - \sum_{K=1}^{M}{L_{K,pq} L_{K,rs}} \right| \leq \delta


また、スーパーマトリックス :math:`\pmb{V}` の対角成分の値が閾値 :math:`\tau` よりも大きなものを選別しておくことで、
コレスキーベクトル :math:`\pmb{L}` のサイズを削減することもできる。
これはSchwarzの不等式によるカットオフ法と等価である。

.. math::

    \langle pq | pq \rangle \ge \tau


密度汎関数法における交換相関項の計算
====================================

gridfree法では、4中心重なり積分から求められる密度の表現行列 :math:`\pmb{M}[\rho]` の計算が必要であった。
第3世代密度汎関数計算法では、SCF繰り返し計算前に4中心重なり積分をCholesky分解する。

.. math::

    M_{\mu \nu}[\rho] = P_{pq} \langle \mu \nu pq \rangle

ここで :math:`\langle \mu \nu pq \rangle` は以下のような4中心重なり積分である。

.. math::

    \langle \mu \nu pq \rangle = \int g^{*}_{\mu}(\pmb{r}) g^{*}_{\nu}(\pmb{r}) g_{p}(\pmb{r}) g_{q}(\pmb{r}) d\pmb{r}

:math:`pq` と :math:`\mu \nu` は異なる基底関数セットをあらわしており、
前者は密度行列に使われる基底関数セット(AO)、
後者は密度の表現行列に使われる基底関数セット(matrix representation of density; MRD)である。

密度の表現行列は直交変換行列 :math:`\pmb{T}` により直交化基底に変換できる。

.. math::

    \tilde{\pmb{M}}[\rho] = \pmb{T}^{\dagger} \pmb{M}[\rho] \pmb{T}

直交基底の密度の表現行列 :math:`\tilde{\pmb{M}}[\rho]` はエルミート行列なので対角化可能である。

.. math::

    \tilde{\pmb{M}}[\rho] = \pmb{U} \pmb{\lambda} \pmb{U}^{\dagger}

この固有値 :math:`\pmb{\lambda}` に関数を適用することで、
直交基底の交換相関項 :math:`\tilde{\pmb{M}}[f(\rho)]` を求めることができる。

.. math::

    \tilde{\pmb{M}}[f(\rho)] = \pmb{U} f(\pmb{\lambda}) \pmb{U}^{\dagger}

直交基底の交換相関項 :math:`\tilde{\pmb{M}}[f(\rho)]` は
以下のように原子の基底関数セットの交換相関項に変換することができる。

.. math::

    \pmb{M}[f(\rho)] = \pmb{S}'\pmb{TU} f(\pmb{\lambda}) (\pmb{S}' \pmb{TU})^{\dagger}


ここで、 :math:`\pmb{S}'` は原子の基底関数セット(AO)と密度の表現行列用の基底関数セット(MRD)間の重なり積分である。

.. math::

    S'_{p \mu} = \int g_{p}(\pmb{r}) g_{\mu}(\pmb{r}) d\pmb{r}


計算律速となる4中心重なり積分において、
それを要素とするスーパーマトリックス :math:`\pmb{V}^{ovp}`  は正定値対称行列になるため、Cholesky分解可能である。

.. math::

    V^{ovp}_{\mu r, \nu s} = \langle \mu \nu r s \rangle \approx \sum_{I} L^{ovp}_{\mu r, I} L^{ovp}_{\nu s, I}


Choleskyベクトル :math:`\pmb{L}^{ovp}` を用いると
密度の表現行列 :math:`\pmb{M}[\rho]` は以下のようになる。

.. math::

    M_{\mu \nu}[\rho] = P_{pq} \langle \mu \nu pq \rangle \approx \sum_{I} \sum_{i} Y^{\dagger}_{I, \mu i} Y_{I, \nu i}

ここで行列 :math:`\pmb{Y}` は以下のようにして得られる。


.. math::

    Y_{I, \mu i} = \sum_{r} L^{ovp}_{I, \mu r} Q_{ri} 

行列 :math:`\pmb{Q}` は密度行列 :math:`\pmb{P}` をCholesky分解することによって得られる(または占有軌道のLCAO係数)。


3G DFT における行列積
========================================

クーロン項は、Choleskyベクトルと密度行列の要素をまとめると、行列・ベクトル積として書ける。

.. math::

    J_{pq} \approx \sum_I L^{ERI}_{I,pq}
    \left(\sum_{rs} L^{ERI}_{I,rs} P_{rs}\right)

基底関数の数を :math:`N_{\mathrm{bf}}`、占有軌道の数を :math:`N_{\mathrm{occ}}` とし、
各 :math:`I` について :math:`L^{ERI}_{I,pr}` を並べた
:math:`N_{\mathrm{bf}}\times N_{\mathrm{bf}}` 行列を :math:`\pmb{L}_I`、
:math:`Q_{ri}` を並べた :math:`N_{\mathrm{bf}}\times N_{\mathrm{occ}}` 行列を :math:`\pmb{Q}` とする。
Fock交換項は次の行列積で計算できる。

.. math::

    \pmb{X}_I = \pmb{L}_I\pmb{Q},\qquad
    \pmb{K} = -\frac{1}{2}\sum_I \pmb{X}_I\pmb{X}_I^{\mathsf T}

これらの積は計算時間の大半を占める主要な行列積であり、
:math:`M` 本のCholeskyベクトルに対する演算量は
:math:`O(MN_{\mathrm{bf}}^2N_{\mathrm{occ}})` 程度である。
:math:`\pmb{M}[\rho]` の計算に用いる :math:`\pmb{Y}_I` も、
重なり積分のCholeskyベクトルを行列に並べれば同じ形 :math:`\pmb{Y}_I=\pmb{L}^{ovp}_I\pmb{Q}` になる。
このように 3G DFT の計算では行列積が中心となる。
行列積は BLAS の GEMM として、CPU と GPU のいずれでも特に効率よく計算できる演算である。


参考文献
=============================

.. [ref:Hirano] T. Hirano, F. Sato, "A third-generation density-functional-theory-based method for calculating canonical molecular orbitals of large molecules", Phys. Chem. Chem. Phys., 16(28), 14496-14503 (2014); https://doi.org/10.1039/C3CP55514C
