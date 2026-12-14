# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = "QM note"
copyright = "2020-2026, Toshiyuki Hirano"
author = "Toshiyuki Hirano"
release = "2026"


# -- General configuration ---------------------------------------------------

root_doc = "index"

extensions = [
    "myst_parser",
    "nbsphinx",
    "sphinx.ext.mathjax",
    "sphinx.ext.todo",
    "sphinx.ext.graphviz",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

language = "ja"

# sample.ipynb は書き方の見本、QC/91_qiskit-test1.ipynb は QC/20_qiskit_env.ipynb の下書き、
# QM/44_interaction_analysis.rst は執筆中のメモなので公開しない
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "**.ipynb_checkpoints",
    "sample.ipynb",
    "QC/91_qiskit-test1.ipynb",
    "QM/44_interaction_analysis.rst",
]


# -- MyST (Markdown) ---------------------------------------------------------

# $...$ / $$...$$ と \begin{align} などの数式記法を有効にする
myst_enable_extensions = [
    "amsmath",
    "dollarmath",
    "colon_fence",
    "deflist",
]
myst_heading_anchors = 3


# -- nbsphinx ----------------------------------------------------------------

# ノートブックはビルド時に実行せず、保存済みの出力をそのまま使う
nbsphinx_execute = "never"


# -- graphviz ----------------------------------------------------------------

graphviz_output_format = "svg"


# -- Options for HTML output -------------------------------------------------

html_theme = "bizstyle"
html_title = "量子化学ノート"


# -- Options for LaTeX (PDF) output ------------------------------------------

# 日本語は Sphinx が標準で対応している uplatex + jsbook を使う
latex_engine = "uplatex"
latex_documents = [
    (root_doc, "QM-note.tex", "量子化学ノート", author, "manual"),
]
latex_elements = {
    "papersize": "a4paper",
    "pointsize": "10pt",
    "preamble": r"""
\usepackage{bm}
\usepackage[version=4]{mhchem}
""",
}
