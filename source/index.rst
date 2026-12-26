.. QM Documents documentation master file, created by
   sphinx-quickstart on Sat Oct 24 15:28:57 2020.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

.. セクションルール
   =====================
   セクション(レベル１)
   =====================

   レベル２
   ========

   レベル３
   --------

   レベル４
   ^^^^^^^^


##############
量子化学ノート
##############

.. only:: html

   `PDF版 <QM-note.pdf>`_

.. 部ごとにディレクトリを分け、ファイル名の番号は部の中の章番号と一致させる。
   PDF の部見出しは各ディレクトリの 01_ のファイルの先頭の raw latex で出す。
   draft_ で始まるファイルは非公開の下書きである。

.. toctree::
   :maxdepth: 2
   :caption: UNIX/Linux入門
   :glob:
   :numbered:

   unix/*

.. toctree::
   :maxdepth: 2
   :caption: 量子化学の基礎
   :glob:
   :numbered:

   qm_basics/*

.. toctree::
   :maxdepth: 2
   :caption: SCF計算の数値計算法
   :glob:
   :numbered:

   qm_scf/*

.. toctree::
   :maxdepth: 2
   :caption: 解析
   :glob:
   :numbered:

   qm_analysis/*

.. toctree::
   :maxdepth: 2
   :caption: さまざまな計算手法
   :glob:
   :numbered:

   qm_methods/*

.. toctree::
   :maxdepth: 2
   :caption: 生命科学とデータ科学
   :glob:
   :numbered:

   bio_data/*

.. toctree::
   :maxdepth: 2
   :caption: 量子コンピュータ
   :glob:
   :numbered:

   QC/*

.. toctree::
   :maxdepth: 2
   :caption: 付録
   :glob:
   :numbered:

   appendix/*


.. only:: html

   Indices and tables
   ==================

   * :ref:`genindex`
   * :ref:`search`
