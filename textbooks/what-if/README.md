# असे असते तर?

_असे असते तर?_ हे ऑड्री यॅप आणि रिचर्ड झॅक यांच्या
_[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ या पाठ्यपुस्तकाचे मराठी भाषांतर आहे. अभिजातेतर
तर्कशास्त्रांवरील हे पाठ्यपुस्तक ओपन लॉजिक प्रकल्पावर (Open Logic Project) आधारित आहे. मूळ पुस्तकाचे काम सुरू आहे, आणि ते
अजून पूर्ण झालेले नाही!

हे भाषांतर कृत्रिम बुद्धिमत्तेने (AI) केले आहे; कोणत्याही माणसाने त्याचे परीक्षण केलेले नाही. या पुस्तकाच्या स्वतःच्या
मजकुराचे (प्रस्तावना, परिचय, व्याघातसहिष्णु तर्कशास्त्रावरील प्रकरणाची सुरुवात, आणि भागांची व प्रकरणांची शीर्षके) भाषांतर
Claude Opus 5.6 (Anthropic) या मॉडेलने कमाल प्रयत्नपातळीवर (effort max) केले आहे. प्रकरणे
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
- `locale/mr/textbooks/what-if/` मध्ये
  `latexmk -r ../../latexmkrc wi-screen.tex`, किंवा फक्त `make` चालवा.

git वापरून:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN.git mr
cd mr/textbooks/what-if
latexmk -r ../../latexmkrc wi-screen.tex
```

`wi-screen.tex` पडद्यावर वाचण्यासाठीची रंगीत आवृत्ती (`wi-screen-mr.pdf`) तयार करते, आणि
`wi-print.tex` छपाईसाठीची कृष्णधवल आवृत्ती (`wi-print-mr.pdf`, मुखपृष्ठाशिवाय) तयार करते. दोन्ही `wi.tex` ही फाइल लोड
करतात, जिच्यात पुस्तकाची प्रत्यक्ष सामग्री आहे; ती फाइल पुढे `locale/mr/content/` मधून भाषांतरित मजकूर समाविष्ट करते.

[![क्रिएटिव्ह कॉमन्स परवाना](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[ऑड्री यॅप](https://audreysh.wordpress.com/) आणि [रिचर्ड झॅक](https://richardzach.org/) यांचे
_[What If?](https://builds.openlogicproject.org/textbooks/what-if/)_ हे पुस्तक
[क्रिएटिव्ह कॉमन्स अट्रिब्यूशन 4.0 आंतरराष्ट्रीय परवान्याखाली](https://creativecommons.org/licenses/by/4.0/)
प्रकाशित झाले आहे; हे भाषांतरही त्याच परवान्याखाली आहे.

---
title: 'असे असते तर?: अभिजातेतर तर्कशास्त्रांचा मुक्त परिचय'
lang: mr-Deva-IN
author:
- Audrey Yap
- Richard Zach
- Open Logic Project
description: |
  अभिजातेतर तर्कशास्त्रांवरील What If? या पाठ्यपुस्तकाचे कृत्रिम बुद्धिमत्तेने केलेले मराठी भाषांतर
---
