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

# sample.ipynb は書き方の見本、draft_ で始まるファイルは執筆中の下書きなので公開しない
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "**.ipynb_checkpoints",
    "sample.ipynb",
    "**/draft_*",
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
graphviz_dot_args = [
    "-Gfontname=sans-serif",
    "-Gbgcolor=transparent",
    "-Gpad=0.2",
    "-Gnodesep=0.4",
    "-Granksep=0.45",
    "-Nfontname=sans-serif",
    "-Nfontsize=12",
    "-Nshape=box",
    "-Nstyle=rounded,filled",
    "-Nfillcolor=#eef3fb",
    "-Ncolor=#4a6fa5",
    "-Npenwidth=1.2",
    "-Nmargin=0.2,0.1",
    "-Efontname=sans-serif",
    "-Efontsize=10",
    "-Ecolor=#6b7a90",
    "-Earrowsize=0.8",
]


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
