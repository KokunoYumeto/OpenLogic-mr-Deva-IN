# संच, तर्कशास्त्र, संगणन

[![संच, तर्कशास्त्र, संगणन](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-mr.png)](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-screen-mr.pdf)

_संच, तर्कशास्त्र, संगणन_ हे अधितर्कशास्त्राचे प्राथमिक पाठ्यपुस्तक आहे. ते Richard Zach यांच्या
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ या पुस्तकाचे मराठी भाषांतर आहे.
त्यात अनौपचारिक संच उपपत्ती, प्रथम-क्रम तर्कशास्त्र, क्रमवर्ती कलन व नैसर्गिक निगमन,
संपूर्णता, संहतता व लोव्हेनहाइम–स्कोलेम प्रमेये, ट्यूरिंग यंत्रे, तसेच थांबण्याची समस्या
आणि प्रथम-क्रम तर्कशास्त्राची अनिर्णेयता हे विषय आहेत. आकारिक तर्कशास्त्राची थोडी
पूर्वओळख असलेल्या, उदाहरणार्थ _[forall x](https://forallx.openlogicproject.org)_ मध्ये
शिकवली जाते तेवढी, पदवीच्या विद्यार्थ्यांसाठी हे पुस्तक आहे.

- [पडद्यावर वाचण्यासाठी (PDF)](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-screen-mr.pdf)
- [छपाईसाठी (PDF)](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-print-mr.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-mr.epub)
- [मुखपृष्ठ (PDF)](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/releases/latest/download/slc-print-cover-mr.pdf)

हे भाषांतर कृत्रिम बुद्धिमत्तेने केले आहे; कोणत्याही माणसाने त्याचे परीक्षण केलेले नाही.
या पुस्तकाची प्रस्तावना, प्रकरणांचे सारांश आणि शब्दसूची यांचे भाषांतर आणि दुरुस्त्या
OpenAI Codex (GPT-6.1 Sol, reasoning effort ultra) यांनी केल्या; सामायिक मराठी विभाग मूळ
मजकुराशी जुळवण्याचे काम OpenAI Codex (GPT-6 Astra, reasoning effort ultra) यांनी केले;
इंग्रजी मजकुराच्या `0c87d6b9` आवृत्तीनुसार भाषांतर, संपादन, शब्दसूचीचे दुवे आणि पृष्ठमांडणी
OpenAI Codex (GPT-6.3 Astra, reasoning effort max) यांनी केली. Claude Opus 5.6 (Anthropic),
effort high, यांनी हे मजकूर सध्याच्या इंग्रजी मजकुराशी ताडून पाहिले आणि मूळ पुस्तकाच्या
फाइलींच्या मांडणीत आणले. प्रकरणे
[Open Logic Project च्या मराठी भाषांतरातून](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/blob/main/README.md)
(KokunoYumeto संग्रह) घेतली आहेत; ज्या मॉडेलांनी त्यांचे भाषांतर केले त्यांची नावे त्या README मध्ये
आहेत.

या निर्देशिकेत फक्त या पुस्तकाच्या स्वतःच्या LaTeX फाइली आणि चित्रे आहेत. उरलेला मजकूर
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ मध्ये आणि त्याच्या मराठी
भाषांतरात आहे.

पुस्तक संकलित करण्यासाठी:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) वरून _Open Logic Text_ डाउनलोड करा;
  [छायाचित्रे](https://github.com/OpenLogicProject/photos) `assets/photos` मध्ये आणि
  [रेखाटलेली व्यक्तिचित्रे](https://github.com/OpenLogicProject/portraits) `assets/portraits` मध्ये ठेवा.
- त्या प्रतीत मराठी भाषांतर `locale/mr` म्हणून क्लोन करा.
- `locale/mr/textbooks/sets-logic-computation/` मध्ये
  `latexmk -r ../../latexmkrc slc-screen.tex` किंवा फक्त `make` चालवा.

git वापरून:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN.git mr
cd mr/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` पासून पडद्यावर वाचण्याची रंगीत आवृत्ती (`slc-screen-mr.pdf`) तयार होते,
आणि `slc-print.tex` पासून छपाईची कृष्णधवल आवृत्ती (`slc-print-mr.pdf`). दोन्ही फाइली
`slc.tex` वाचतात, जिच्यात मुख्य पुस्तक आहे; ती भाषांतरित मजकूर `locale/mr/content/` मधून
घेते.

[![क्रिएटिव्ह कॉमन्स परवाना](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[Richard Zach](https://richardzach.org/) यांचे
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ हे पुस्तक
[क्रिएटिव्ह कॉमन्स अ‍ॅट्रिब्युशन 4.0 आंतरराष्ट्रीय
परवान्याखाली](https://creativecommons.org/licenses/by/4.0/) उपलब्ध आहे; भाषांतरही त्याच
परवान्याखाली आहे. मुखपृष्ठ आणि पुस्तकातील रेखाचित्रे मॅथ्यू लेडबीटर यांनी काढली असून ती
CC BY-NC 4.0 परवान्याखाली आहेत; छायाचित्रांच्या स्वतःच्या अटी आहेत, त्या छायाचित्रांच्या
श्रेयांत दिल्या आहेत.

---
title: 'संच, तर्कशास्त्र, संगणन: अधितर्कशास्त्राची मुक्त ओळख'
lang: mr
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach यांच्या अधितर्कशास्त्राच्या मुक्त पाठ्यपुस्तकाचे, Sets, Logic, Computation चे, कृत्रिम बुद्धिमत्तेने केलेले मराठी भाषांतर: प्रथम-क्रम तर्कशास्त्राची सिद्धता उपपत्ती आणि प्रतिमान सिद्धान्त, संपूर्णता प्रमेय, ट्यूरिंग यंत्रांवरील संगणनक्षमता आणि प्रथम-क्रम तर्कशास्त्राची अनिर्णेयता
---
