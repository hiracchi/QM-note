# Minimal makefile for Sphinx documentation

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= $(CMD_PREFIX) sphinx-build
SPHINXAUTOBUILD   ?= $(CMD_PREFIX) sphinx-autobuild
SOURCEDIR     = source
BUILDDIR      = build
PORT          = 8001

# CMD_PREFIX = docker run -it --rm --volume "${PWD}:/work" -p ${PORT}:${PORT} ghcr.io/hiracchi/docker-doctools

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

livereload:
	@$(SPHINXAUTOBUILD) --port $(PORT) -b html $(ALLSPHINXOPTS) "$(SOURCEDIR)" $(BUILDDIR)/html
