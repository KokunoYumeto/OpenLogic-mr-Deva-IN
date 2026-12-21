# AI-produced locale build interface; MIT.
LATEXMK ?= latexmk
ENGINE = -xelatex
ALLTEXFILES = open-logic-complete.tex open-logic-debug.tex $(shell find content -name '*.tex' -exec grep -l '^\\documentclass' {} +)
.PHONY: all everything clean clean-all
all: open-logic-complete-mr.pdf
open-logic-complete-mr.pdf: open-logic-complete.tex FORCE
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode $<
.PHONY: FORCE
FORCE:
everything:
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode -cd $(ALLTEXFILES)
%.pdf: %.tex
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode -cd $<
clean:
	$(LATEXMK) -c -cd $(ALLTEXFILES)
clean-all:
	$(LATEXMK) -C -cd $(ALLTEXFILES)


.PHONY: debug textbooks indexes
debug: open-logic-debug-mr.pdf
open-logic-debug-mr.pdf: open-logic-debug.tex FORCE
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode $<
textbooks:
	$(MAKE) -C textbooks/sets-logic-computation all
	$(MAKE) -C textbooks/intermediate-logic all
indexes: index.html
	$(MAKE) -C textbooks/sets-logic-computation index.html
	$(MAKE) -C textbooks/intermediate-logic index.html

PANDOC ?= pandoc
INDEX_TEMPLATE ?= ../../misc/index-template.html
index.html: INDEX.md $(wildcard $(INDEX_TEMPLATE)) FORCE
	$(PANDOC) $< -f markdown -t html --standalone $(if $(wildcard $(INDEX_TEMPLATE)),--template $(INDEX_TEMPLATE),) -o $@
