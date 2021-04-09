Glossary
========

.. glossary::

   Standard orientation (標準配向)
      Gaussianなどで、対称性を考慮したときに使われる座標。
      ということは、対称性がほぼ無いタンパク質はあまり関係ないか。

   unitary matrix (ユニタリ行列）
      :math:`U^{*}U = UU^{*} = I` を満たす複素正方行列 :math:`U` として定義される。
      ここで、:math:`I` は単位行列、 :math:`U^{*}` は行列 :math:`U` の随伴行列 ( :math:`U^{*} = \overline{U}^{T}` )。
      なお、実数で構成される行列の随伴は単に転置であるため、実ユニタリ行列は直交行列に等しく、直交行列を複素数体へ拡張したものがユニタリ行列とも言える。


   adjoint matrix (随伴行列)
      複素数を成分にとる :math:`m \times n` 行列 :math:`A` に対して、 :math:`A` の転置および
      その成分の複素共役(実部はそのままで虚部の符号を反転する)をとって得られる :math:`n \times m` 行列 :math:`A^{∗}` を言う。


   orthogonal matrix(直交行列)
      転置行列と逆行列が等しくなる正方行列。
      つまり :math:`n \times n` の行列 :math:`M` の転置行列を :math:`M^{T}` と表すときに、 :math:`M^{T}M = M M^{T} = I` を満たすような :math:`M` のこと。
      ただし、 :math:`I` は :math:`n` 次の単位行列であり、 :math:`E` 自身も直交行列である。

