# संच उपपत्ती
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: settheory-screen-mr.pdf settheory-print-mr.pdf settheory-print-cover-mr.pdf index.html

print: settheory-print-mr.pdf settheory-print-cover-mr.pdf

# the cover reads the number of pages of the print version
settheory-print-cover-mr.pdf: settheory-print-mr.pdf

%-mr.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html settheory-screen-mr.pdf
	convert settheory-screen-mr.pdf[0] settheory.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c settheory-screen.tex settheory-print.tex settheory-print-cover.tex
