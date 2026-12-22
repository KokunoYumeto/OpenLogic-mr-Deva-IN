# मध्यम स्तरावरील तर्कशास्त्र

_मध्यम स्तरावरील तर्कशास्त्र_ हे मायकेल हॅलेट आणि रिचर्ड झॅक यांच्या
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ या पाठ्यपुस्तकाचे मराठी
भाषांतर आहे. प्राथमिक संच उपपत्ती, प्रथम-क्रम तर्कशास्त्र आणि गोडेल यांची अपूर्णता प्रमेये यांवरील हे पाठ्यपुस्तक मॅकगिल
विद्यापीठाच्या Intermediate Logic या अभ्यासक्रमासाठी तयार केले आहे, आणि ते ओपन लॉजिक प्रकल्पावर (Open Logic Project)
आधारित आहे.

हे भाषांतर कृत्रिम बुद्धिमत्तेने (AI) केले आहे; कोणत्याही माणसाने त्याचे परीक्षण केलेले नाही. या पुस्तकाच्या स्वतःच्या
मजकुराचे (प्रारंभीचे प्रकरण “या पुस्तकाविषयी”, सारांश 15 आणि 18, टार्स्की आणि लोब यांच्या प्रमेयांवरील विभाग, आणि
भागांची व प्रकरणांची शीर्षके) भाषांतर Claude Opus 5.6 (Anthropic) या मॉडेलने कमाल प्रयत्नपातळीवर (effort max)
सध्याच्या इंग्रजी पाठावरून नव्याने केले आहे. या पुस्तकाचे आधीचे मराठी भाषांतर त्यासाठी मसुदा म्हणून वापरले; ते OpenAI Codex ने
GPT-6.1 Sol वापरून (reasoning effort ultra) केले होते, आणि GPT-6.3 Astra (reasoning effort max) याने त्याचे संपादन केले होते.
प्रकरणांचे सारांश 1, 2, 3, 4, 6, 7, 8, 10, 11 आणि 12 हे _संच, तर्कशास्त्र, संगणन_ (Sets, Logic, Computation) या पुस्तकाचे
सारांश आहेत; त्यांचे भाषांतर OpenAI Codex ने GPT-6.1 Sol वापरून (reasoning effort ultra) केले, आणि GPT-6.3 Astra (reasoning
effort max) याने त्याचे संपादन केले. सारांश 14, 16, 17 आणि 19, आणि अंकगणितीय उपपत्तींमधील निष्पत्तींवरील परिशिष्ट,
_अपूर्णता आणि संगणनक्षमता_ (Incompleteness and Computability) या पुस्तकातून घेतले आहेत; त्यांचे भाषांतर
Claude Opus 5.6 (Anthropic) या मॉडेलने कमाल प्रयत्नपातळीवर (effort max),
Gemini 4 Neon (Google) या मॉडेलने अतिशय उच्च प्रयत्नपातळीवर (extra high effort) केलेल्या मसुद्यावरून, केले आहे. प्रकरणे
[ओपन लॉजिक प्रकल्पाच्या मराठी भाषांतरातून](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN)
(KokunoYumeto संग्रह) घेतली आहेत; ज्या मॉडेलांनी त्यांचे भाषांतर केले, त्यांची नावे त्या भाषांतराच्या README मध्ये आहेत.

या फोल्डरमध्ये फक्त या पुस्तकाच्या स्वतःच्या LaTeX फाइल्स आहेत. उरलेली सामग्री
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ मध्ये आणि त्याच्या
[मराठी भाषांतरात](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN) आहे.

संकलित करण्यासाठी:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) वरून _Open Logic Text_ डाउनलोड करा, आणि त्याच्या
  `assets/photos` फोल्डरमध्ये [छायाचित्रे](https://github.com/OpenLogicProject/photos) व `assets/portraits`
  फोल्डरमध्ये [व्यक्तींची रेखाचित्रे](https://github.com/OpenLogicProject/portraits) ठेवा.
- मराठी भाषांतर त्या प्रतीत `locale/mr` म्हणून क्लोन करा.
- `locale/mr/textbooks/intermediate-logic/` मध्ये
  `latexmk -r ../../latexmkrc il-screen.tex`, किंवा फक्त `make` चालवा.

git वापरून:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN.git mr
cd mr/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` पडद्यावर वाचण्यासाठीची रंगीत आवृत्ती (`il-screen-mr.pdf`) तयार करते, आणि
`il-print.tex` छपाईसाठीची कृष्णधवल आवृत्ती (`il-print-mr.pdf`, मुखपृष्ठाशिवाय) तयार करते. दोन्ही `il.tex` ही फाइल लोड
करतात, जिच्यात पुस्तकाची प्रत्यक्ष सामग्री आहे; ती फाइल पुढे `locale/mr/content/` मधून भाषांतरित मजकूर समाविष्ट करते.

[![क्रिएटिव्ह कॉमन्स परवाना](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[मायकेल हॅलेट](https://www.mcgill.ca/philosophy/michael-frank-hallett) आणि
[रिचर्ड झॅक](https://richardzach.org/) यांचे
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ हे पुस्तक
[क्रिएटिव्ह कॉमन्स अट्रिब्यूशन 4.0 आंतरराष्ट्रीय परवान्याखाली](https://creativecommons.org/licenses/by/4.0/)
प्रकाशित झाले आहे; हे भाषांतरही त्याच परवान्याखाली आहे.

---
title: 'मध्यम स्तरावरील तर्कशास्त्र: एक मुक्त परिचय'
lang: mr-Deva-IN
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  प्राथमिक संच उपपत्ती, प्रथम-क्रम तर्कशास्त्र आणि गोडेल यांची अपूर्णता प्रमेये यांवरील Intermediate Logic या मुक्त पाठ्यपुस्तकाचे कृत्रिम बुद्धिमत्तेने केलेले मराठी भाषांतर
---
