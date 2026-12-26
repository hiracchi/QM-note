=============================
計算機科学
=============================

Landauの記号
=============================

関数の振る舞いの目安を与える記法。
アルゴリズムや計算量の表記に用いられる。


.. _ieee754:

浮動小数点数と IEEE 754
========================================

浮動小数点数は、符号部、指数部、仮数部によって実数を近似する。
2進形式の正規化数は、符号ビット :math:`s`、格納された指数 :math:`e`、
指数のバイアス :math:`\mathrm{bias}`、仮数部のビット列 :math:`f` を用いて
次のように表される [ref:IEEE754-2019]_。

.. math::

    (-1)^s \times 1.f \times 2^{e-\mathrm{bias}}

先頭の :math:`1` は格納せず、暗黙に補われる。
指数部が最小の特別な値のときは、先頭が :math:`0` となる非正規化数を用いて、
正規化数よりも絶対値の小さな数を表す。
このほかに符号付きの :math:`+0` と :math:`-0`、無限大 :math:`\pm\infty`、
未定義の演算結果などを表す NaN がある。

次の表の仮数部のビット数は暗黙の :math:`1` を含まない。
最大値は有限な正の数の最大値の概数である。

.. csv-table::
    :header: "形式", "指数部", "仮数部", "単位丸め誤差 :math:`u`", "最大値"

    "binary64 (FP64)", "11", "52", ":math:`2^{-53}`", ":math:`1.80 \times 10^{308}`"
    "binary32 (FP32)", "8", "23", ":math:`2^{-24}`", ":math:`3.40 \times 10^{38}`"
    "binary16 (FP16)", "5", "10", ":math:`2^{-11}`", ":math:`6.55 \times 10^4`"
    "bfloat16", "8", "7", ":math:`2^{-8}`", ":math:`3.39 \times 10^{38}`"
    "TF32", "8", "10", ":math:`2^{-11}`", ":math:`3.40 \times 10^{38}`"

bfloat16 と TF32 は IEEE 754 が規定する形式ではない。

表現できない数を表現可能な数に変換することを丸めとよぶ。
最近接偶数丸めでは最も近い値に丸め、ちょうど中間の場合は仮数の最下位ビットが偶数となる値を選ぶ。
四則演算の厳密な結果を :math:`a\circ b` とすると、オーバーフローや非正規化数へのアンダーフローを
考慮しなくてよい範囲では、丸められた結果の標準モデルは次のようになる [ref:Higham2002]_。

.. math::

    \operatorname{fl}(a\circ b) = (a\circ b)(1+\delta), \qquad |\delta| \leq u

ここで :math:`u` は単位丸め誤差である。
マシンイプシロンを :math:`1` とその次に大きい浮動小数点数との差として定義すると、
:math:`\varepsilon = 2u` である。

長さ :math:`n` のベクトルの内積について、積と加算を同じ精度で計算し、
途中でオーバーフローや相対誤差モデルを破るアンダーフローが生じないとき、誤差は次のように評価できる。

.. math::

    |\operatorname{fl}(\pmb{x}^{\mathsf T}\pmb{y})-\pmb{x}^{\mathsf T}\pmb{y}|
    \leq \gamma_n |\pmb{x}|^{\mathsf T}|\pmb{y}|,\qquad
    \gamma_n = \frac{nu}{1-nu}\quad(nu<1)

絶対値は要素ごとにとる。行列積の各要素も内積であるため、同様の上界が成り立つ。
:math:`n` が大きいほど、また精度が低く :math:`u` が大きいほど、この誤差の上界は大きくなる。

浮動小数点数の加算は結合則を満たさない。
例えば binary64 の最近接偶数丸めでは、各加算の結果を binary64 に丸めると、
:math:`(1+2^{-53})+2^{-53}` は :math:`1` となるが、
:math:`1+(2^{-53}+2^{-53})` は :math:`1+2^{-52}` となる。
並列計算では加算の順序が変わることで結果がわずかに変わり、再現性の問題となる。
また、近い値どうしを引くと、共通する上位桁が消えて相対的な誤差が大きくなることがある。
これを桁落ちとよぶ。

binary64 は絶対値が :math:`2^{53}` 以下の整数をすべて誤差なく表現できる。
この性質は、尾崎の方法(:ref:`ozaki`)の基礎となる。


.. _strassen:

行列積の計算量と Strassen のアルゴリズム
============================================================

:math:`n\times n` 行列 :math:`\pmb{A}` と :math:`\pmb{B}` の積を定義どおりに計算すると、
乗算は :math:`n^3` 回、加算は :math:`n^2(n-1)` 回必要であり、計算量は :math:`O(n^3)` である。

Strassen のアルゴリズム [ref:Strassen1969]_ では、行列を :math:`2\times2` のブロックに分け、
ブロックの積を通常の 8 回ではなく 7 回で求める。
:math:`\pmb{A}_{ij}`、:math:`\pmb{B}_{ij}` をそれぞれのブロックとし、次の積を計算する。

.. math::

    \pmb{M}_1 &= (\pmb{A}_{11}+\pmb{A}_{22})(\pmb{B}_{11}+\pmb{B}_{22}),\\
    \pmb{M}_2 &= (\pmb{A}_{21}+\pmb{A}_{22})\pmb{B}_{11},\\
    \pmb{M}_3 &= \pmb{A}_{11}(\pmb{B}_{12}-\pmb{B}_{22}),\\
    \pmb{M}_4 &= \pmb{A}_{22}(\pmb{B}_{21}-\pmb{B}_{11}),\\
    \pmb{M}_5 &= (\pmb{A}_{11}+\pmb{A}_{12})\pmb{B}_{22},\\
    \pmb{M}_6 &= (\pmb{A}_{21}-\pmb{A}_{11})(\pmb{B}_{11}+\pmb{B}_{12}),\\
    \pmb{M}_7 &= (\pmb{A}_{12}-\pmb{A}_{22})(\pmb{B}_{21}+\pmb{B}_{22}).

積 :math:`\pmb{C}=\pmb{A}\pmb{B}` の各ブロックは、これらの和と差から得られる。

.. math::

    \pmb{C}_{11} &= \pmb{M}_1+\pmb{M}_4-\pmb{M}_5+\pmb{M}_7,\\
    \pmb{C}_{12} &= \pmb{M}_3+\pmb{M}_5,\\
    \pmb{C}_{21} &= \pmb{M}_2+\pmb{M}_4,\\
    \pmb{C}_{22} &= \pmb{M}_1-\pmb{M}_2+\pmb{M}_3+\pmb{M}_6.

ブロックの加減算は 18 回必要である。加減算を 15 回に減らした Winograd の変形もある。
この方法を再帰的に適用すると、計算量は
:math:`T(n)=7T(n/2)+O(n^2)` より :math:`O(n^{\log_2 7})\approx O(n^{2.807})` となる。
指数をさらに下げるアルゴリズムも研究されているが、定数係数が非常に大きく、
実用的な大きさの行列では使われない。

小さな行列では、加減算の増加やメモリの読み書きのため、かえって遅くなる。
実装では、ある大きさ以下のブロックを通常の行列積である BLAS の GEMM に切り替える。

数値的な安定性にも注意が必要である。通常の行列積の計算結果を :math:`\widehat{\pmb{C}}` とすると、
その誤差は、オーバーフローなどを考慮しなくてよい範囲で、要素ごとに次の上界で抑えられる(:ref:`ieee754`)。

.. math::

    |\pmb{C}-\widehat{\pmb{C}}| \leq \gamma_n |\pmb{A}||\pmb{B}|

一方、Strassen のアルゴリズムでは、一般に次のようなノルムによる上界となる [ref:Higham2002]_。

.. math::

    \|\pmb{C}-\widehat{\pmb{C}}\| \leq
    c_n u \|\pmb{A}\| \|\pmb{B}\| + O(u^2)

:math:`u` は単位丸め誤差、:math:`c_n` は :math:`n` とともに増える定数である。
そのため、値の大きさが大きく異なる要素を含む行列では、小さな要素の相対誤差が大きくなることがある。
このため、標準的な BLAS の GEMM は Strassen のアルゴリズムを使わないのが一般的である。


GPU と演算精度
========================================

GPU は多数の演算器を用いて行列積を高速に計算する。
近年の GPU には、FP16、bfloat16、TF32、INT8 などの低精度の行列積を専用に行う演算器
(NVIDIA の Tensor Core など)があり、FP64 に比べて低精度の演算器が桁違いに速い製品が多い。
一方、科学技術計算では FP64 の精度を前提とすることが多く、低精度のまま計算すると誤差が大きくなりうる。
浮動小数点数と内積の誤差の上界 :math:`\gamma_n` については :ref:`ieee754` を参照されたい。
低精度の演算器を使いながら FP64 と同等の精度を得る方法として、尾崎の方法がある(:ref:`ozaki`)。


.. _ozaki:

尾崎の方法
========================================

尾崎・荻田・大石・Rump は、行列積の誤差なし変換
(error-free transformation)を提案した [ref:Ozaki2012]_。
その考え方は、行列 :math:`\pmb{A}` と :math:`\pmb{B}` を、
それぞれ仮数のビット数が少ない行列(スライス)の和に分割することである。

.. math::

    \pmb{A} = \sum_{i=1}^{s}\pmb{A}^{(i)},\qquad
    \pmb{B} = \sum_{j=1}^{t}\pmb{B}^{(j)},\qquad
    \pmb{A}\pmb{B} = \sum_{i=1}^{s}\sum_{j=1}^{t}
    \pmb{A}^{(i)}\pmb{B}^{(j)}

各スライスのビット数を、スライスどうしの積を内積の長さ :math:`n` だけ足しても
累積型で丸め誤差が生じないように選ぶ。
スケーリングや途中の演算でもオーバーフローやアンダーフローが生じなければ、
各 :math:`\pmb{A}^{(i)}\pmb{B}^{(j)}` は厳密に計算できる。
これらを最後に FP64 で足し合わせるときには丸め誤差が生じうるため、
結果が常に厳密になるわけではない。

具体的には、:math:`\pmb{A}` の各行の最大絶対値の指数 :math:`\mu_i` に基づく
2 のべき乗でスケーリングし、少ないビット数の整数または浮動小数点数のスライスに分ける。
:math:`\pmb{B}` は列ごとに分ける。
例えば各スライスの整数の絶対値が :math:`2^k` 未満なら、内積の絶対値は
:math:`n\,2^{2k}` 未満である。符号付き INT32 に累積する場合、
次の条件を満たせば途中の和も厳密に表せる。

.. math::

    n\,2^{2k} < 2^{31}

各行または列で表したい最上位から最下位までのビットの幅を :math:`p` とすると、
上位から :math:`k` ビットずつ取り出す分割では、境界の扱いを除き、
打ち切りなく表すのに :math:`s \geq \lceil p/k\rceil` 枚必要である。
行内または列内の値の指数の幅が広いほど、必要なスライス数は増える。

例として、次の :math:`2\times2` 行列を :math:`k=2` の整数スライスに分ける。
両行と両列のスケールはいずれも :math:`1/2` である。

.. math::

    \pmb{A} &=
    \begin{pmatrix}1.25&0.75\\-0.5&1.75\end{pmatrix}
    = \frac{1}{2}\left[
    \begin{pmatrix}2&1\\-1&3\end{pmatrix}
    + \frac{1}{4}\begin{pmatrix}2&2\\0&2\end{pmatrix}\right],\\
    \pmb{B} &=
    \begin{pmatrix}1.5&-0.25\\0.5&1.25\end{pmatrix}
    = \frac{1}{2}\left[
    \begin{pmatrix}3&0\\1&2\end{pmatrix}
    + \frac{1}{4}\begin{pmatrix}0&-2\\0&2\end{pmatrix}\right].

各角括弧内の整数行列を順に :math:`\pmb{A}_1,\pmb{A}_2`、
:math:`\pmb{B}_1,\pmb{B}_2` とすると、4 個の整数行列積は厳密に求まる。

.. math::

    \pmb{A}_1\pmb{B}_1 &= \begin{pmatrix}7&2\\0&6\end{pmatrix},\\
    \pmb{A}_1\pmb{B}_2 &= \begin{pmatrix}0&-2\\0&8\end{pmatrix},\\
    \pmb{A}_2\pmb{B}_1 &= \begin{pmatrix}8&4\\2&4\end{pmatrix},\\
    \pmb{A}_2\pmb{B}_2 &= \begin{pmatrix}0&0\\0&4\end{pmatrix}.

したがって、4 個すべてを対応するスケールで足すと次の結果を得る。

.. math::

    \pmb{A}\pmb{B} =
    \frac{1}{4}\left(\pmb{A}_1\pmb{B}_1
    +\frac{\pmb{A}_1\pmb{B}_2+\pmb{A}_2\pmb{B}_1}{4}
    +\frac{\pmb{A}_2\pmb{B}_2}{16}\right)
    = \begin{pmatrix}2.25&0.625\\0.125&2.3125\end{pmatrix}

低精度の演算器への応用として、FP16 入力・FP32 累積の Tensor Core を用いて
倍精度行列積 DGEMM をエミュレートする方法 [ref:Mukunoki2020]_ や、
INT8 入力・INT32 累積の整数演算器を用いる方法 [ref:Uchino2025]_ がある。
さらに、中国剰余定理を利用して必要なスライス数を減らす
Ozaki scheme II [ref:Ozaki2025]_ も提案されている。
スライス数を増やすと一般に打ち切り誤差は小さくなるが、積の数は最大 :math:`s t` 個となり、
計算量も増える。寄与の小さいスライスの組を省く工夫もある。


NumPy による尾崎の方法の再現
----------------------------------------

以下は整数スライスによる考え方を示す例である。
各行の最大絶対値を :math:`m_i` とし、非ゼロ行では
:math:`\mu_i=\lceil\log_2 m_i\rceil`、ゼロ行では :math:`\mu_i=0` とする。
:math:`2^{k-\mu_i}` 倍して上位から :math:`k` ビットずつ取り出し、残りを捨てる。
最大値がちょうど 2 のべき乗の場合、先頭の整数は :math:`2^k` となるため、
各桁を :math:`2^k-1` に制限して、表現可能な値に向かって打ち切る。
この境界では有限枚のスライスで元の値を厳密に表せない。
入力は有限な二次元配列であり、行や列のスケールが float64 で非ゼロかつ有限に表せ、
スケールを戻す途中でもオーバーフローやアンダーフローが起きない範囲を想定する。
整数積は NumPy の int64 で計算するが、INT32 の累積範囲に収まる条件を確認する。
例のコードでは上位の組 :math:`i+j\leq s+1` のみを加算するため、
上の数値例と異なり下位の積を省く。

.. code-block:: python

    import numpy as np


    def split_int(A, k, s):
        A = np.asarray(A, dtype=np.float64)
        assert A.ndim == 2 and A.shape[1] > 0 and np.isfinite(A).all()
        assert k > 0 and s > 0
        maxima = np.max(np.abs(A), axis=1)
        mantissa, exponent = np.frexp(maxima)
        mu = np.where(maxima == 0, 0, exponent - (mantissa == 0.5))
        scale = np.ldexp(np.ones_like(maxima), mu - k)
        assert np.isfinite(scale).all() and np.all(scale > 0)

        residual = np.ldexp(A, (k - mu)[:, None])
        slices = []
        limit = 2**k - 1
        for _ in range(s):
            digits = np.clip(np.trunc(residual), -limit, limit).astype(np.int64)
            slices.append(digits)
            residual = np.ldexp(residual - digits, k)
        return slices, scale


    def ozaki_matmul(A, B, k, s):
        A = np.asarray(A, dtype=np.float64)
        B = np.asarray(B, dtype=np.float64)
        assert A.ndim == B.ndim == 2 and A.shape[1] == B.shape[0]
        n = A.shape[1]
        assert k > 0 and s > 0 and n * 2**(2 * k) < 2**31

        a_slices, a_scale = split_int(A, k, s)
        bt_slices, b_scale = split_int(B.T, k, s)
        b_slices = [part.T for part in bt_slices]
        C = np.zeros((A.shape[0], B.shape[1]), dtype=np.float64)
        for i, a_part in enumerate(a_slices):
            for j, b_part in enumerate(b_slices):
                if i + j < s:
                    product = (a_part @ b_part).astype(np.float64)
                    C += np.ldexp(product, -k * (i + j)) * (
                        a_scale[:, None] * b_scale[None, :]
                    )
        return C


    rng = np.random.default_rng(0)
    n = 256
    A = rng.standard_normal((n, n)) * 10**rng.uniform(-3, 3, (n, n))
    B = rng.standard_normal((n, n)) * 10**rng.uniform(-3, 3, (n, n))
    C_ref = A @ B
    denominator = np.max(np.abs(C_ref))
    C32 = A.astype(np.float32) @ B.astype(np.float32)
    print("FP32:", np.max(np.abs(C32.astype(np.float64) - C_ref)) / denominator)
    for s in (2, 4, 6, 8):
        C = ozaki_matmul(A, B, k=7, s=s)
        print(f"s={s}:", np.max(np.abs(C - C_ref)) / denominator)

実行すると、次のような出力が得られる(NumPy の版や計算機によって、下位の桁は変わることがある)。

.. code-block:: text

    FP32: 5.566045336908727e-07
    s=2: 0.0009460646287849414
    s=4: 3.070328551564389e-07
    s=6: 3.468409278317611e-11
    s=8: 3.947303128687652e-15

7ビットの整数スライスを4枚使うと FP32 の行列積と同程度、8枚使うと FP64 の行列積とほぼ同じ精度( :math:`10^{-15}` 程度)になる。
スライスを2枚増やすごとに誤差がおよそ4桁小さくなっており、各スライスが7ビット(10進でおよそ2桁)の情報をもつことと対応している。


カハンの加算アルゴリズム (Kahan summation algorithm)
===============================================================================

浮動小数点数の加算において、誤差を抑えるためのアルゴリズム。


Kahan-Babuska
-------------
https://qiita.com/Nabetani/items/d64b39b6360c67a30e43


参考文献
=============================

.. [ref:IEEE754-2019] IEEE, "IEEE Standard for Floating-Point Arithmetic", IEEE Std 754-2019, 1-84 (2019); https://doi.org/10.1109/IEEESTD.2019.8766229
.. [ref:Higham2002] N. J. Higham, "Accuracy and Stability of Numerical Algorithms", 2nd ed., SIAM (2002); https://doi.org/10.1137/1.9780898718027
.. [ref:Strassen1969] V. Strassen, "Gaussian elimination is not optimal", Numer. Math., 13, 354-356 (1969); https://doi.org/10.1007/BF02165411
.. [ref:Ozaki2012] K. Ozaki, T. Ogita, S. Oishi, S. M. Rump, "Error-free transformations of matrix multiplication by using fast routines of matrix multiplication and its applications", Numer. Algorithms, 59, 95-118 (2012); https://doi.org/10.1007/s11075-011-9478-1
.. [ref:Mukunoki2020] D. Mukunoki, K. Ozaki, T. Ogita, T. Imamura, "DGEMM using Tensor Cores, and Its Accurate and Reproducible Versions", ISC High Performance 2020, Lecture Notes in Computer Science, 12151, 230-248 (2020); https://doi.org/10.1007/978-3-030-50743-5_12
.. [ref:Uchino2025] Y. Uchino, K. Ozaki, T. Imamura, "Performance enhancement of the Ozaki Scheme on integer matrix multiplication unit", Int. J. High Perform. Comput. Appl., 39(3), 462-476 (2025); https://doi.org/10.1177/10943420241313064
.. [ref:Ozaki2025] K. Ozaki, Y. Uchino, T. Imamura, "Ozaki Scheme II: A GEMM-oriented emulation of floating-point matrix multiplication using an integer modular technique", arXiv:2504.08009 (2025); https://arxiv.org/abs/2504.08009
