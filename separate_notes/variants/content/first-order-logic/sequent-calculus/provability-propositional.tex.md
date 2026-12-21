# content/first-order-logic/sequent-calculus/provability-propositional.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e3965814509a9c7861719ec5abfa2e9c29a2db164899dea6de511705e0873a91.

## Earlier suggestion for fol/seq/ppr · line 50

~~~tex
\Axiom$!A \fCenter !A$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !A$
      \Axiom$!B \fCenter !B$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !B$
      \RightLabel{\RightR{\land}}
~~~
