# संच उपपत्ती: एक मुक्त परिचय

_संच उपपत्ती: एक मुक्त परिचय_ हे टिम बटन यांच्या
_[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_ या पाठ्यपुस्तकाचे मराठी भाषांतर आहे. तो संच
उपपत्तीच्या तत्त्वज्ञानाचा एक संक्षिप्त परिचय आहे. ज्यांना तर्कशास्त्राची थोडी पार्श्वभूमी आणि माध्यमिक शाळेतील गणिताचे काही
ज्ञान आहे, अशा विद्यार्थ्यांसाठी तो लिहिला आहे. मजकुराची बहुतेक सामग्री [टिम बटन](http://www.nottub.com/) यांच्या
_Open Set Theory_ मधून आली आहे.

पुस्तकाच्या अखेरीस ते वाचणाऱ्या विद्यार्थ्यांना पुढील गोष्टींची काही जाण आलेली असू शकेल:

- संच उपपत्ती का उदयास आली;
- गणिताचे मोठमोठे भाग संच उपपत्ती + अंकगणित यांत कसे आणावेत;
- अंकगणित संच उपपत्तीत कसे अंतःस्थापित करावे;
- संचांची संचयी-क्रमिक संकल्पना म्हणजे नेमके काय;
- ZFC च्या स्वयंसिद्धकांचे समर्थन करण्याचा प्रयत्न कसा करता येईल.

हे भाषांतर कृत्रिम बुद्धिमत्तेने (AI) केले आहे; कोणत्याही माणसाने त्याचे परीक्षण केलेले नाही. या पुस्तकाच्या स्वतःच्या
मजकुराचे (प्रारंभीचे प्रकरण “या पुस्तकाविषयी”, भागांचे परिचय, आणि भागांची व प्रकरणांची शीर्षके) भाषांतर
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
- `locale/mr/textbooks/set-theory/` मध्ये
  `latexmk -r ../../latexmkrc settheory-screen.tex`, किंवा फक्त `make` चालवा.

git वापरून:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN.git mr
cd mr/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` पडद्यावर वाचण्यासाठीची रंगीत आवृत्ती (`settheory-screen-mr.pdf`) तयार करते. ती
`settheory.tex` ही फाइल लोड करते, जिच्यात पुस्तकाची प्रत्यक्ष सामग्री आहे; ती फाइल पुढे `locale/mr/content/` मधून भाषांतरित
मजकूर समाविष्ट करते.

[![क्रिएटिव्ह कॉमन्स परवाना](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[टिम बटन](http://nottub.com/) यांचे
_[Set Theory](https://st.openlogicproject.org/)_ हे पुस्तक
[क्रिएटिव्ह कॉमन्स अट्रिब्यूशन 4.0 आंतरराष्ट्रीय परवान्याखाली](https://creativecommons.org/licenses/by/4.0/)
प्रकाशित झाले आहे; हे भाषांतरही त्याच परवान्याखाली आहे.

---
title: 'संच उपपत्ती: एक मुक्त परिचय'
lang: mr-Deva-IN
author:
- Tim Button
- Open Logic Project
description: |
  संच उपपत्ती आणि तिचे तत्त्वज्ञान यांवरील Set Theory या मुक्त पाठ्यपुस्तकाचे कृत्रिम बुद्धिमत्तेने केलेले मराठी भाषांतर
---
