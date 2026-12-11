# AI-produced locale build interface; MIT.
LATEXMK ?= latexmk
ENGINE = -xelatex
ALLTEXFILES = open-logic-complete.tex open-logic-debug.tex $(shell find content -name '*.tex' -exec grep -l '^\\documentclass' {} +)
.PHONY: all everything clean clean-all
all: open-logic-complete.pdf
everything:
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode -cd $(ALLTEXFILES)
%.pdf: %.tex
	$(LATEXMK) $(ENGINE) -interaction=nonstopmode -cd $<
clean:
	$(LATEXMK) -c -cd $(ALLTEXFILES)
clean-all:
	$(LATEXMK) -C -cd $(ALLTEXFILES)
