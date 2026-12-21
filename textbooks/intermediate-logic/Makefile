.PHONY: all screen print cover FORCE
.NOTPARALLEL:
all: screen print cover

screen: il-screen-mr.pdf
il-screen-mr.pdf: il-screen.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

print: il-print-mr.pdf
il-print-mr.pdf: il-print.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

cover: il-print-cover-mr.pdf
il-print-cover-mr.pdf: il-print-cover.tex il-print-mr.pdf FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<
FORCE:

PANDOC ?= pandoc
INDEX_TEMPLATE ?= ../../../../misc/index-template.html
index.html: README.md $(wildcard $(INDEX_TEMPLATE)) FORCE
	$(PANDOC) $< -f markdown -t html --standalone $(if $(wildcard $(INDEX_TEMPLATE)),--template $(INDEX_TEMPLATE),) -o $@
