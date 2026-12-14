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

.. 部ごとに目次を分ける。章番号は部ごとに 1 から振る。
   PDF の部見出しは unix/10_introduction.rst、QM/01_notation.rst、QC/10_basic.rst の先頭の raw latex で出す。

.. toctree::
   :maxdepth: 2
   :caption: UNIX/Linux入門
   :glob:
   :numbered:

   unix/*

.. toctree::
   :maxdepth: 2
   :caption: 量子化学
   :glob:
   :numbered:

   QM/*

.. toctree::
   :maxdepth: 2
   :caption: 量子コンピュータ
   :glob:
   :numbered:

   QC/*


.. only:: html

   Indices and tables
   ==================

   * :ref:`genindex`
   * :ref:`search`
