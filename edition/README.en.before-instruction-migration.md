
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

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation's provenance.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra Pro in ChatGPT; the effort setting was not exposed. No human review is claimed.
