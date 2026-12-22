# क्रमवर्ती, सिद्धता, प्रकार
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: spt-screen-mr.pdf spt-print-mr.pdf spt-print-cover-mr.pdf index.html

print: spt-print-mr.pdf spt-print-cover-mr.pdf

# the cover reads the number of pages of the print version
spt-print-cover-mr.pdf: spt-print-mr.pdf

%-mr.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html spt-screen-mr.pdf
	convert spt-screen-mr.pdf[0] spt.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c spt-screen.tex spt-print.tex spt-print-cover.tex
