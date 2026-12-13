
## संकलन आणि दुरुस्ती

ही मराठी आवृत्ती अपस्ट्रीम Open Logic Project च्या इंग्रजी मजकुरातून (`a699128f`, `722/722` एकके) कृत्रिम बुद्धिमत्तेने (AI) भाषांतरित केली आहे; स्वतंत्र मानवी किंवा मातृभाषिक पुनरावलोकनाचा दावा नाही.

मराठी यंत्रानुवाद आणि तपासणी OpenAI Codex मधील GPT-5.6 Sol (reasoning effort ultra) आणि GPT-6 Sol (reasoning effort ultra) यांनी केली. OpenAI Codex मधील GPT-6.1 Sol (reasoning effort ultra) यांनी दुरुस्त्यांचे पुनरावलोकन आणि HTML व EPUB आवृत्त्यांची अक्षरजुळणी केली. OpenAI Codex मधील GPT-6 Astra (reasoning effort ultra) यांनी बदललेल्या इंग्रजी मजकुराशी मराठी उतारे जुळवले आणि अक्षरजुळणीचे काम केले. GPT-6 Astra (ChatGPT Pro mode) यांनी मराठी मजकुराचे पुनरावलोकन, मांडणीचे स्थलांतर आणि दस्तऐवजीकरण केले. Claude Opus 5.5 (Anthropic) at effort max यांनी आधीचे संकलन तपासले आणि प्रकाशनाचा समन्वय केला. Gemini 4 Neon (Google) at extra high effort यांनी a699128f आवृत्तीशी जुळवणी, अक्षरजुळणीतील दुरुस्त्या आणि प्रकाशनाची प्राथमिक तयारी केली. GPT-6 Astra (ChatGPT Pro mode) यांनी या आवृत्तीशी तुलना करून गाळलेले उतारे समाविष्ट केले आणि प्रकाशनासाठी संच तयार केला.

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

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This edition is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units).

The original credits and licenses remain in this repository. OpenAI Codex translated and checked the Marathi text using GPT-5.6 Sol at reasoning effort ultra and GPT-6 Sol at reasoning effort ultra. In OpenAI Codex, GPT-6.1 Sol at reasoning effort ultra reviewed corrections and typeset the HTML and EPUB editions. GPT-6 Astra in OpenAI Codex at reasoning effort ultra aligned changed passages with the English and worked on typesetting. GPT-6 Astra (ChatGPT Pro mode) revised the Marathi text, migrated the layout and added documentation. Claude Opus 5.5 (Anthropic) at effort max checked the earlier build and coordinated its release. Gemini 4 Neon (Google) at extra high effort prepared the update to a699128f, typography fixes and initial packaging. GPT-6 Astra (ChatGPT Pro mode) compared the text against that revision, restored omitted passages and prepared the local release package. No independent human or native-speaker review is claimed.


## निर्गम फायली / Output filenames (26.12)

- `open-logic-complete-mr.pdf`
- `open-logic-debug-mr.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-mr.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
