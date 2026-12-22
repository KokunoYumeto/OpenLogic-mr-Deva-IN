# अपूर्णता आणि संगणनक्षमता

_अपूर्णता आणि संगणनक्षमता_ हे रिचर्ड झॅक यांच्या
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ या पाठ्यपुस्तकाचे मराठी भाषांतर आहे. गोडेल यांची
अपूर्णता प्रमेये आणि संगणनक्षमता सिद्धान्त यांवरील हे पाठ्यपुस्तक कॅलगरी विद्यापीठाच्या तर्कशास्त्र III (Logic III) या
अभ्यासक्रमासाठी तयार केले आहे, आणि ते ओपन लॉजिक प्रकल्पावर (Open Logic Project) आधारित आहे. त्यात पुनरावर्ती फलनांचा
सिद्धान्त, विन्यासमीमांसेचे अंकगणितीकरण, पहिले आणि दुसरे अपूर्णता प्रमेय, अंकगणिताची प्रतिमाने, द्वितीय-क्रम
तर्कशास्त्र आणि लॅम्डा कलन यांचा समावेश आहे.

हे भाषांतर कृत्रिम बुद्धिमत्तेने (AI) केले आहे; कोणत्याही माणसाने त्याचे परीक्षण केलेले नाही. या पुस्तकाच्या स्वतःच्या
मजकुराचे (प्रस्तावना, प्रकरणांचे सारांश, आणि पुस्तकाचे स्वतःचे विभाग व प्रकरणे) भाषांतर Claude Opus 5.6 (Anthropic) या मॉडेलने कमाल प्रयत्नपातळीवर (effort max),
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
- `locale/mr/textbooks/incompleteness-computability/` मध्ये
  `latexmk -r ../../latexmkrc ic-screen.tex`, किंवा फक्त `make` चालवा.

git वापरून:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN.git mr
cd mr/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` पडद्यावर वाचण्यासाठीची रंगीत आवृत्ती (`ic-screen-mr.pdf`) तयार करते, आणि
`ic-print.tex` छपाईसाठीची कृष्णधवल आवृत्ती (`ic-print-mr.pdf`, मुखपृष्ठाशिवाय) तयार करते. दोन्ही `ic.tex` ही फाइल लोड
करतात, जिच्यात पुस्तकाची प्रत्यक्ष सामग्री आहे; ती फाइल पुढे `locale/mr/content/` मधून भाषांतरित मजकूर समाविष्ट करते.

[![क्रिएटिव्ह कॉमन्स परवाना](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[रिचर्ड झॅक](https://richardzach.org/) यांचे
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ हे पुस्तक
[क्रिएटिव्ह कॉमन्स अट्रिब्यूशन 4.0 आंतरराष्ट्रीय परवान्याखाली](https://creativecommons.org/licenses/by/4.0/)
प्रकाशित झाले आहे; हे भाषांतरही त्याच परवान्याखाली आहे.

---
title: 'अपूर्णता आणि संगणनक्षमता: गोडेल यांच्या अपूर्णता प्रमेयांचा मुक्त परिचय'
lang: mr-Deva-IN
author:
- Richard Zach
- Open Logic Project
description: |
  पुनरावर्ती फलनांचा सिद्धान्त, गोडेल यांचे अपूर्णता प्रमेय, अंकगणिताची प्रतिमाने, द्वितीय-क्रम तर्कशास्त्र आणि लॅम्डा कलन यांवरील Incompleteness and Computability या मुक्त पाठ्यपुस्तकाचे कृत्रिम बुद्धिमत्तेने केलेले मराठी भाषांतर
---
