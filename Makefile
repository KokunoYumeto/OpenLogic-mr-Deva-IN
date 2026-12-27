# Open Logic Project, Marathi localization (clone it as locale/mr of an OpenLogic checkout)
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk on whichever tex file you want to compile
# The job of this makefile is to compile *everything*

# Requires latexmk https://www.ctan.org/pkg/latexmk/ and XeLaTeX.
# The file latexmkrc chooses XeLaTeX and adds -mr to the names of the PDFs.
# The index page also requires pandoc http://pandoc.org/

.PHONY : FORCE_MAKE all everything textbooks clean clean-all

ALLTEXFILES = open-logic-debug.tex open-logic-complete.tex \
	$(shell grep 'INPUT content/.*/.*\.tex' open-logic-debug-mr.fls | uniq | sed 's/INPUT //g' )

ALLPDFFILES = $(ALLTEXFILES:.tex=-mr.pdf)

all: open-logic-debug-mr.pdf open-logic-complete-mr.pdf index.html

everything: $(ALLPDFFILES) index.html

TEXTBOOKS = sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types

textbooks: FORCE_MAKE
	for text in $(TEXTBOOKS) ; do \
		$(MAKE) -C textbooks/$$text all ;\
	done

%-mr.pdf : %.tex FORCE_MAKE
	latexmk -r latexmkrc -cd $<

clean:
	latexmk -r latexmkrc -cd -c $(ALLTEXFILES)

clean-all:
	latexmk -r latexmkrc -cd -C $(ALLTEXFILES)

index.html: FORCE_MAKE
	cp INDEX.md index-mr.md
# The list of every part, chapter and section is left out: its links need a PDF of every section (make everything).
# To print it again, take the # off the next two lines.
#	echo "<h2>भाग, प्रकरण, विभाग</h2>" >> index-mr.md
#	../../misc/htmltoc content content | sed -e "1d" -e 's/\.pdf>/-mr.pdf>/g' >> index-mr.md
	echo "<p>Git आवृत्ती <code>" >> index-mr.md
	grep shash .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/\1/' >>index-mr.md
	grep authsdate .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/(\1)/' >> index-mr.md
	echo "</code></p>" >> index-mr.md
	pandoc index-mr.md --template ../../misc/index-template.html -o index.html
