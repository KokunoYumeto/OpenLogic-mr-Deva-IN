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
- Devanagari fonts bundled in `fonts/` (`OLMarathiSerif-Regular.ttf`, `OLMarathiSerif-Bold.ttf`; loaded by `open-logic-layout-preamble.tex` and `open-logic-config.sty`).
- Python 3.11+ with `python3 -m pip install -r requirements-native-links.txt` (if native link post-processing is enabled; see `README.md`).
<!-- olp-26.12-build:end -->
