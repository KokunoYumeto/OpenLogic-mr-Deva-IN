# content/first-order-logic/sequent-calculus/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 2bb2827ef1fc47f367d1428f2bafc2e85e1f09ce70e4136ff6b6c7a889ed9a5c.

## Earlier suggestion for fol/seq/sou · line 217

~~~tex
(a) प्रकरणात,
  जर $!A(x)$ मध्ये $x$ मुक्त असेल, तर
  \olref[syn][sem]{prop:quant-terms} नुसार
  $\Sat{M}{\lforall[x][!A(x)]}$ असल्यास $\Sat{M}{!A(t)}$.
  जर $x$ मुक्त नसेल, तर $!A(t)$ आणि $!A(x)$ हे एकच वाक्य आहे.
  त्या वाक्याची सत्यता चर-मूल्यांकनावर अवलंबून नसल्याने आणि
  रचनेचे परिभाषाक्षेत्र अरिक्त असल्याने, या प्रकरणातही
  $\Sat{M}{\lforall[x][!A(x)]}$ असल्यास $\Sat{M}{!A(t)}$.
  म्हणून $\Sat/{M}{!A(t)}$ असल्याने $\Sat/{M}{\lforall[x][!A(x)]}$ आणि
  त्यामुळे निष्कर्ष-क्रमवर्ती पूर्ण होते. 
~~~

## Keep the word Again which returns to the preceding argument for validity · line 311

~~~tex
  \iftag{FOL}{!!a{structure}~$\Struct{M}$}{!!a{valuation}~$\pAssign{v}$}
~~~
