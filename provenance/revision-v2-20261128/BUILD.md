# Build record — work in progress

**The current PDF is an integration build, not yet the final revised edition.** The final reader will be regenerated after all unit reviews and terminology decisions are frozen. Historic baseline results are retained separately below.

## Latest integration verification

Command: `python work/scripts/build_revision.py --passes 2 --label integration-layout`.
This diagnostic compile used the assembled current text while unit reviews and
terminology migrations were still being completed; it does not claim a frozen
all-unit hash gate. The stabilized integration PDF has 926 pages, 3,822,460 bytes,
SHA-256 `c8f19c4b11cdcd8586aceb7397a2df5caaaee0437021d1cd389e01ce62b886cc`.
The log reports 0 errors, 0 undefined references, 0 missing characters, and
0 overfull boxes. The unchanged long formula that caused a 4.2356 pt overfull
box in the preceding integration build now occupies its own display.

Sixteen integration pages were rendered with Poppler and visually inspected:
505–514, 846–849, and 913–914. The many-valued truth tables and proof trees are
legible and complete. The restored standalone weakening tree is visible. The
corrected mG3i universal-right rule includes the full conclusion. The first
integration rendering showed its table before the supplemental heading and its
source footnote on the next page. A build-only nonfloating placement now keeps
each recovered rule table after its own heading. Seven pages from the corrected
integration build (521–525 and 914–915) were then rendered and inspected: the
large sideways proof fits, and the corrected mG3i table, heading, caption and
source footnote share the intended page. Exact observations and the corresponding
PDF hashes are in `records/build/visual-integration/inventory.json` and
`records/build/visual-integration-layout/inventory.json`. These diagnostic checks
do not replace the final inspection of all 79 chapter starts and selected
internal pages after the source freeze.

## Engine and environment

XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian)

The executable was installed, but the system TeX filename databases and prebuilt xelatex format were absent. A user-local format was generated from the installed TeX source tree. No text or formula was removed or changed to make the baseline compile. System package installation was attempted and failed because this environment is not root; public CTAN package archives were then installed locally.

Local format command, executed in `tex-runtime/`:

```sh
# The three original machine paths are represented here by the configured TeX search trees.
env TEXMF="$(kpsewhich -var-value=TEXMF)" xetex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=xelatex -progname=xelatex xelatex.ini
```

## Reproducible assembly and compilation

From the directory containing `work/` and the extracted `source/`:

```sh
python work/scripts/build_revision.py --prepare --passes 3 --label final
```

The Python runner updates current-English and translated-unit hashes in `mr/units.jsonl`, runs `tools/prepare_complete.py` and `tools/qa_complete_reader.py`, verifies retention of every editorial environment with `scripts/audit_editorial_coverage.py`, regenerates every `mr/chapter-sources/11-openlogic-mr-chapter-NNN.tex` excerpt, and invokes the following command from `mr/build/full/`:

```sh
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -recorder openlogic-mr-full.tex
```

The runner sets `SOURCE_DATE_EPOCH=1795824000`. On this host only, it adds the local `tex-runtime/texmf` tree and direct system-tree searches to TEXMF and the generated local format to TEXFORMATS. A complete conventional TeX Live installation does not require these local path overrides.

## Baseline verification

Baseline reader: 920 PDF pages; 79 chapters; 613 sections; 722 represented source units.

| Log measure | Stabilized baseline |
|---|---:|
| errors | 0 |
| undefined_references | 0 |
| missing_characters | 0 |
| overfull_boxes | 0 |
| overfull_boxes_over_2pt | 0 |
| largest_overfull_pt | 0 |

No baseline page has yet received the final visual inspection. Final front matter, one page from each chapter, proof trees, tables, and bibliography will be rendered and read after final compilation.

## Build projections and absent source assets

Complete-book conditional references are now selected against the label inventory
of all 722 source units, so a later chapter can satisfy an earlier forward
reference. Heading assertions use stable source identifiers; revised source
headings are projected without rewriting prose. Reviewed formula corrections in
the exchange rules, partial-isomorphism antecedent, and lambda fixed-point
definition are preserved as unit authority. The historical OLINC-126 lambda-scope
correction was retracted by the supplied contextual evidence and is no longer
reapplied by an old build projection.

The editorial-retention gate inventories all 67 source editorial environments
across the 722 units and compares their canonically projected text with the
assembled reader. It permits only whitespace, reference-destination and
metavariable-marker normalization; one inherited wrapper renders its complete
editorial caveat as a quote, which is also checked explicitly. The gate fails if
any block is missing or stale, and records its result in
`records/build/ALL_EDITORIAL_COVERAGE.json`.

The attachment ZIP contains none of the 11 referenced biography portraits, and
contains no `assets/photos/` or portrait directory entries. The exact expected
paths and names are recorded in `records/build/portrait_asset_inventory.json`.
The build preserves each original caption as an explicit Marathi note stating
that the photograph was not available in the supplied source collection. No
substitute portrait was invented or fetched. Biography prose is preserved.

## Fonts

The supplied OL Marathi Serif regular and bold fonts are static derivatives of the supplied Noto Serif Devanagari source font. These supplied font families were used. The reader explicitly uses the regular face for italics; requested slanted and small-cap shapes also resolve to the available regular face. The small-cap `ts` prefix remains legible in that face, as checked on the Tarski–Scott page. These shape fallbacks do not substitute a different font family or remove any character.

| File | Bytes | SHA-256 |
|---|---:|---|
| NotoSerifDevanagari.ttf | 757692 | `1191e07bfeb062d80e252eb85b0eafdfbda1e350707a2a60628668e8f677dbbb` |
| OLMarathiSerif-Regular.ttf | 257144 | `3dd8a67190d899ce79faa97703113f81c636117126dd2577c30deca8ec791453` |
| OLMarathiSerif-Bold.ttf | 257776 | `513598ac8428fb679f24ad0c2d0140eac1376474975908e1a349aeb7ea1e6d44` |

## Additional package archives

Each archive below was fetched and opened for installation; the archives and installed third-party package contents are not included in the deliverable ZIP. Package URLs and SHA-256 hashes are retained for reproduction. Exact loaded `.sty` versions will also be printed in the final `.log` through `\listfiles`.

| Package | Source | SHA-256 |
|---|---|---|
| stmaryrd | https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/stmaryrd.tar.xz | `3dcd9aeeeb8c502cc0ee908838a5154f0ea03c810cbf5d4e5088c1eee44a4079` |
| bussproofs | https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/bussproofs.tar.xz | `c030d4f1fcf769dd2362d1578353a6a232327a3a5e7cefa07a41cfe77aad94dc` |
| prooftrees | https://mirror.lyrahosting.com/CTAN/systems/texlive/tlnet/archive/prooftrees.tar.xz | `e548a723378b445b79f12d4649c2fabf7ed39515145f12ddc7809cbbd66331fd` |
| newtx | https://mirror.lyrahosting.com/CTAN/systems/texlive/tlnet/archive/newtx.tar.xz | `9db54b6d82b5bef37886ac526201088f58bc5910b9e068f14d7c918ff7a637d7` |
| forest | https://ftp.snt.utwente.nl/pub/software/tex/systems/texlive/tlnet/archive/forest.tar.xz | `a2bd3681d8aaae888f9f276011ea11c948e208f8dd399283b43e82590c4d3a01` |
| etoolbox | https://ftp.snt.utwente.nl/pub/software/tex/systems/texlive/tlnet/archive/etoolbox.tar.xz | `ffb21fc7073f9cb89dbc0bd999a98b1e9b7285fc1a46056254d4a167707f0658` |
| mathdots | https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/mathdots.tar.xz | `0f8eb874b0bd68e286ecd593524bec06ff6b01c621da7b8054dbb4a23219a9d7` |
| tikz-qtree | https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/tikz-qtree.tar.xz | `9126513993d5f61e8cf2b97b58dc39c14d1b0452386bf504b529b6e2d41bd6ae` |
| forest-ext | https://mirror.koetsier.org/ctan/systems/texlive/tlnet/archive/forest-ext.tar.xz | `a01364781f6de57cd5564ad9c0dadbb8d126b1afcdc38ce448a604dda2093c26` |

The integration log's complete loaded-file version list is retained in
`records/build/integration-loaded-file-versions.txt`. In particular:
`stmaryrd` 1994/03/03; `mathdots` 2014/06/11 v0.9; `bussproofs` 1.1
(June 2011, read from its own header because it has no `ProvidesPackage`
version entry); `prooftrees` 2026/02/21 v0.9.3 SVN 11666; `forest`
2017/07/14 v2.1.5; `forest-ext` libraries v0.1; and `etoolbox`
2025/10/02 v2.5m. Installed `newtx` has version 1.755, 2025/01/06;
the reader uses its symbol font files, rather than loading `newtx.sty` as
the text-font package. The supplied `bussproofs-extra` is 2019/05/31 v0.4.
For the recovered tables, the system's `float` package 2001/11/08 v1.3d
has been added and its loaded version is present in the corrected integration
log.

## Revised edition source pin and structural headings

The revised edition is pinned to `2e19d0957dca5effe1e739efb13018573bbc41ce`. The English bytes are read directly from the extracted original attachment at `source/en-2e19d095/content/`; they are not copied into the overlay. The received `mr/upstream/` and historical provenance remain the received 3aacf4af evidence. `units.jsonl` preserves received source hashes and attribution while adding the current source pin, hashes, and per-unit review provenance. An unfinished or hash-stale review is marked `revision-in-progress`; final static QA requires all 722 entries to be current.

`tools/reader_headings.py` maps the assembled part/chapter headings to revised unit declarations by their stable IDs. Its development check found 92 source-backed headings; the two supplementary grouping headings are deliberately editorial. Two existing reader ID aliases (lambda definability and modal axioms) and the selected complete-set-theory / first-order-syntax drivers are explicit. Ordinary prose is not searched or substituted by this projection. Final `HEADING_SOURCE_QA.json` records every mapped heading and every change.

The final reader's metadata distinguishes the historical translation-model credits from the current GPT-6 Astra Pro revision. This run does not expose its effort setting; no historical Ultra claim is attributed to it.

### Canonical token-form verification (revision preparation)

`records/build/canonical_token_forms_check.json` compares all 67 configured
term tokens with the current `TERMS.tsv` headwords: zero singular mismatches.
The record includes plural and oblique forms for grammatical review. The reader
now joins Marathi postpositions after both `!!{...}` tokens and explicit
`\usetoken`/`\printtoken` commands. For example, plural derivation plus `ची`
realizes as `निष्पत्त्यांची`, and singular structure plus `ची` as `रचनेची`.
Five focused projection checks confirmed both these joins and unchanged bare
plurals; no unit prose was changed by this build-layer correction.
