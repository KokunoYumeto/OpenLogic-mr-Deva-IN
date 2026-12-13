# Open Logic — मराठी / Marathi (`complete-v2.0.0-olp-a699128f`)

<!-- olp-26.12-build:begin -->
## Open Logic 26.12 (`a699128f`) — संकलन / Build

ही रिपॉझिटरी अपस्ट्रीम OpenLogic (`a699128f`) मध्ये `locale/mr` म्हणून ठेवा आणि खालील आदेश `locale/mr` मध्ये चालवा. Place this repository inside upstream OpenLogic (commit `a699128f`) as `OpenLogic/locale/mr` and run these commands in `locale/mr`:

```sh
latexmk open-logic-complete          # open-logic-complete-mr.pdf (01-open-logic-mr-complete-a699128f.pdf)
latexmk open-logic-debug             # open-logic-debug-mr.pdf
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Requirements:
- Full TeX Live installation (`xelatex`, `latexmk`, `bibtex`, `memoir`, `babel`, `fontspec`, `subfiles`, `amsmath`, `amssymb`, `cleveref`, `ntheorem`, `thmtools`, `tikz`, `bussproofs`, `prooftrees`, `natbib`, `needspace`, `newtx` / `mathpazo`, TeX Gyre Pagella/Heros/Cursor).
- Devanagari fonts bundled in `fonts/` (`OLMarathiSerif-Regular.ttf`, `OLMarathiSerif-Bold.ttf`; loaded by `open-logic-layout-preamble.tex`).
- Python 3.11 or later runs the unit-coverage check in the root `latexmkrc`. Set `PYTHON` if the interpreter is called something other than `python3`.

The commands above build the TeX PDFs. The release process also audits and adjusts the clickable areas with `olp-links`. This separate check does not change printed content.

मूळ संचिकेतील सर्व एकके समाविष्ट झाली आहेत का हे तपासण्यासाठी Python 3.11 किंवा त्यापुढील आवृत्ती वापरा. प्रकाशनापूर्वी PDF मधील दुव्यांची स्वतंत्र तपासणी होते.
<!-- olp-26.12-build:end -->

## Revision information

The edition identifies the accepted English revision in the running text. Archives omit the Git hook output read by `gitinfo2`. To reproduce that information, use a disposable, unversioned build tree. In each of the two directories where the commands above run, place the following metadata in `.git/gitHeadInfo.gin` before compiling. Leave the metadata of live checkouts intact.

```tex
\def\gitAbbrevHash{a699128f}
\def\gitHash{a699128f273f258ed289b7219c29db3a037c4877}
\def\gitAuthorDate{2026-12-04}
\def\gitDescribe{a699128f}
```
