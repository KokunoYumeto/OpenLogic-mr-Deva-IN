# content/normal-modal-logic/tableaux/more-rules.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3c037de6d172e7302749b4afa152e37bf50dfdbafeecafa983b95e06dbb6ee66.

## The S5 example uses a box in the first two lines and closes at 1.1 via the false diamond then true box. · line 167

~~~tex
  \begin{oltableau}
    [\pFmla{\False}{\Diamond\formula{A} \lif \Box\Diamond \formula{A}}{1},
      just = \TAss
      [\pFmla{\True}{\Diamond \formula{A}}{1}, just = {\TRule{\False}{\lif}[1]}
        [\pFmla{\False}{\Box\Diamond \formula{A}}{1},
          just = {\TRule{\False}{\lif}[1]}
          [\pFmla{\False}{\Diamond \formula{A}}{1.1},
            just = {\TRule{\False}{\Box}[3]}
            [\pFmla{\False}{\Diamond \formula{A}}{1},
              just = {4r$\Diamond$ 4}
              [\pFmla{\True}{\formula{A}}{1.2},
                just = {\TRule{\True}{\Diamond}[2]}
                [\pFmla{\False}{\formula{A}}{1.2},
                  just = {\TRule{\False}{\Diamond}[5]}, close]
              ]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~
