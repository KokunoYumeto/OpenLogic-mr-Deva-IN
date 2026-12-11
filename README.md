# Open Logic — मराठी

<!-- olp-release:begin -->
## वर्तमान आवृत्ती / Current release: [`complete-v2.0.0-olp-a699128f`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/complete-v2.0.0-olp-a699128f)

- `01-open-logic-mr-complete-a699128f.pdf` — संपूर्ण मराठी मजकूर / complete text (`latexmk open-logic-complete` → `open-logic-complete-mr.pdf`)
- `02-open-logic-mr-source-a699128f.zip` — या आवृत्तीची संपूर्ण रिपॉझिटरी / this release's complete repository
- `SHA256SUMS.txt` — SHA-256

पूर्वीच्या [`complete-2026-11-17`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/complete-2026-11-17) आवृत्तीतील फायली (संचयी LaTeX, ऑफलाइन HTML आणि EPUB सह) त्या आवृत्तीत उपलब्ध राहतात. The files of the earlier release [`complete-2026-11-17`](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/tag/complete-2026-11-17), including its cumulative LaTeX, offline HTML, and EPUB, remain available in that release.
<!-- olp-release:end -->


## संकलन आणि दुरुस्ती

ही मराठी आवृत्ती अपस्ट्रीम Open Logic Project च्या इंग्रजी मजकुरातून (`a699128f`, `722/722` एकके) कृत्रिम बुद्धिमत्तेने (AI) भाषांतरित केली आहे; स्वतंत्र मानवी किंवा मातृभाषिक पुनरावलोकनाचा दावा नाही. या आवृत्तीत इंग्रजी मजकुरातील 370 प्रस्तावित दुरुस्त्या समाविष्ट आहेत ज्या अजून अपस्ट्रीम पुनरावलोकनाच्या प्रतीक्षेत असून `PROPOSED_CORRECTIONS_CARRIED.tsv` मध्ये नोंदवलेल्या आहेत.

ही रिपॉझिटरी OpenLogic मध्ये locale/mr म्हणून क्लोन करा. खालील आदेश संपूर्ण मजकूर, डीबग आवृत्ती आणि एक प्रकरण तयार करतात. content/ मधील फायलींच्या दुरुस्तीसाठी पुल विनंती पाठवा. संज्ञांसाठी TERMS.tsv पाहा आणि “X या संज्ञेचे भाषांतर Y असावे” अशी सूचना नोंदवा.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Marathi

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/mr`. Start the following commands in `locale/mr`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This edition is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units). This edition carries 370 proposed corrections to the English text that are still pending upstream review, listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The original credits and licenses remain in this repository. This Marathi edition is AI-translated by GPT-5.6 Sol, GPT-6 Sol, GPT-6.1 Sol, and GPT-6 Astra (OpenAI Codex), at reasoning effort ultra, from the upstream Open Logic Project English text, synchronized to commit `a699128f`; V2 revision, layout migration, and documentation by GPT-6 Astra (ChatGPT Pro mode); `a699128f` synchronization, typography fixes, and release packaging by Gemini 4 Neon (Google) at extra high effort; coordination and review by Claude Opus 5.5 (Anthropic) at effort max. No independent human or native-speaker review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## निर्गम फायली / Output filenames (26.12)

- `open-logic-complete-mr.pdf`
- `open-logic-debug-mr.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-mr.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
