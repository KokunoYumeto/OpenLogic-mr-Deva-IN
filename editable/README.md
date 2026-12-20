# संच, तर्कशास्त्र, संगणन — HTML, EPUB आणि PDF तयार करणे

या स्रोतसंचात मराठी पाठ्यपुस्तकाचा संपादनयोग्य LaTeX मजकूर, आकृत्या, मुद्राक्षरे, संदर्भसूची आणि संकेतस्थळावर किंवा ई-पुस्तकात वाचण्यासाठी लागणारी साधने आहेत. सूत्रे मोठ्याने वाचण्यासाठी वापरलेला मराठी मजकूर आणि आकृत्यांची मराठी वर्णनेही यात आहेत. मूळ पुस्तक, छायाचित्रे, मुद्राक्षरे आणि भाषांतर यांचे श्रेय व परवाने पुस्तकाच्या सुरुवातीला आणि `source/` मधील संबंधित फायलींत दिले आहेत.

## HTML आणि EPUB

1. ZIP फाइल स्वतंत्र फोल्डरमध्ये उलगडा. संगणकावर Python 3.13, Pandoc 3.9.0.2, Poppler 24.04.0 मधील `pdftocairo` आणि Java 21 उपलब्ध असावेत. या आवृत्त्या वापरल्यास आकृत्यांचे रूपांतर आणि पुस्तकाची मांडणी पुनरुत्पादित करता येते. HTML आणि EPUB तयार करण्यासाठी TeX चालवावे लागत नाही.
2. EPUBCheck 5.3.0 चा संपूर्ण ZIP उलगडा. त्यातील `epubcheck.jar` आणि `lib` एकाच फोल्डरमध्ये ठेवा. [EPUBCheck 5.3.0](https://github.com/w3c/epubcheck/releases/tag/v5.3.0)
3. पुस्तकाच्या स्रोतसंचाच्या मूळ फोल्डरमध्ये पुढील आज्ञा द्या. दुसऱ्या आज्ञेत `epubcheck.jar` चा आपल्या संगणकावरील मार्ग द्या. तयार होणाऱ्या पुस्तकासाठी स्रोतसंचाबाहेर एका नव्या फोल्डरचे नाव द्या.

```sh
python -m pip install -r requirements.txt
python rebuild_web.py --epubcheck-jar ../epubcheck-5.3.0/epubcheck.jar --out ../marathi-readers
```

`marathi-readers/reader.html` ब्राउझरमध्ये उघडा. चित्रे आणि मुद्राक्षरे दिसण्यासाठी त्याच्या शेजारील `assets/` फोल्डर ठेवा. वाचकांना हे सर्व एकत्र देण्यासाठी `reader-html.zip` वापरा. ई-पुस्तक वाचण्यासाठी `reader.epub` उघडा. साधन EPUBCheck चालवते आणि तिन्ही फायलींचे SHA-256 मूल्य या आवृत्तीच्या नोंदीशी जुळते का ते तपासते.

## PDF आणि संपादनयोग्य स्रोत

XeLaTeX, xdvipdfmx, BibTeX, MakeIndex, makeglossaries, Perl आणि TeX Gyre Pagella यांसह पूर्ण TeX व्यवस्था हवी. स्रोतसंचाच्या मुख्य फोल्डरमध्ये पुढील आज्ञा द्या. निकालासाठी स्रोतांच्या बाहेर एक नवीन फोल्डर निवडा.

    python rebuild_pdf.py --out ../pdf-mr

पडद्यावर वाचण्यासाठी slc-screen-mr.pdf, छपाईसाठी slc-print-mr.pdf आणि त्याच्या मुखपृष्ठासाठी slc-print-cover-mr.pdf वापरा. छापील पुस्तकाच्या पृष्ठसंख्येवरून कण्याची रुंदी ठरते. प्रकरणांचा मजकूर `source/locale/mr/content` मध्ये आहे. पुस्तकाची रचना आणि सारांश `source/locale/mr/textbooks/sets-logic-computation` मध्ये आहेत. मजकूर बदलल्यावर सूत्रांचे वाचन, आकृत्यांचे वर्णन, अंतर्गत संदर्भ आणि पृष्ठक्रमांक पुन्हा तपासा. HTML आणि EPUB तयार करण्याची आज्ञा याच आवृत्तीच्या स्रोतांसाठी आहे.

## मूळ लेखन आणि भाषांतर

मूळ ग्रंथाचे श्रेय Open Logic Project च्या लेखकांना व योगदानकर्त्यांना आणि संच, तर्कशास्त्र, संगणनचे श्रेय Richard Zach यांना. मराठी यंत्रानुवाद OpenAI Codex ने GPT-5.6 Sol आणि GPT-6 Sol वापरून केला. पाठ्यपुस्तकाच्या स्वतंत्र मजकुराचा यंत्रानुवाद, दुरुस्ती-पुनरावलोकन आणि अक्षरजुळणीसाठी GPT-6.1 Sol वापरले. सामायिक मराठी विभाग मूळ मजकुराशी जुळवण्याचे काम GPT-6 Astra याने केले. सर्व मॉडेलांसाठी Ultra तर्कप्रयत्न वापरला. पुनर्बांधणीचे मूळ साधन OpenAI Codex (GPT-6 Astra, Ultra) यांनी तयार केले आहे. या पाठ्यपुस्तकाचे संपादन, शब्दसूचीचे दुवे, पृष्ठमांडणी आणि बांधणीच्या साधनांचे रूपांतर OpenAI Codex (GPT-6.3 Astra) यांनी केले आहे.

सूत्रांचे मराठी वाचन. मूळ आवृत्तीच्या वाचनांची आणि संदर्भांची जुळणी OpenAI Codex (GPT-6 Astra, Ultra) ने केली. या पाठाशी जुळवणी, नवीन वाचने आणि संपादन OpenAI Codex (GPT-6.3 Astra) ने केले.

## Sources and permissions

*Sets, Logic, Computation* by [Richard Zach](https://github.com/rzach/sets-logic-computation/tree/6178f32f61645f3b62ef621b4c5a88f8e67778ad) draws on [The Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) by the Open Logic Project authors and contributors named in the front matter. The [translation](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/bdd5b1d1c6e96ee65befc1ef926c7de5c57978b4) and [course materials](https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN/tree/f44ad98896a725ecf2157cadc86bb6943f93807d) are AI-translated. The text is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The print and web editions share the same 176 source sections.

[Matthew Leadbeater’s portraits](https://github.com/OpenLogicProject/portraits/tree/1a92d54a0bf964d35b5300f45f1830749c462544) are © 2016 Matthew Leadbeater, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Consult the photograph credits in the book and the individual notices under `source/assets/photos` for the [biographical photographs](https://github.com/OpenLogicProject/photos/tree/81c1990df896568410b452fea68b81cbb6ce46fa). Image, font, software and institutional mark terms apply separately. For teaching, use the illustrated book noncommercially and observe each image’s terms.

The HTML and EPUB include MathML, formula readings and diagram descriptions. These are AI-produced readings. They have not been tested with a live screen reader. The PDF build works on a copy of the sources. The web build uses the enclosed edition’s numbers, figures and formula readings. It checks the input files before use, so keep an unedited copy for that command.
