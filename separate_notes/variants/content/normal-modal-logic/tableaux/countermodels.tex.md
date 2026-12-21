# content/normal-modal-logic/tableaux/countermodels.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7587c88ca6a961133008a9cc8864c64bd30db856b6a2a341a00cd8257658d7d4.

## Keep the intermediate implication in its original direction, as opposed to the next tableau. · line 236

~~~tex
  \begin{oltableau}
    [\pFmla{\False}{(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)}{1},
      just = \TAss, checked
      [\pFmla{\True}{\Diamond p \land \Diamond q}{1},
        just = {\TRule{\False}{\lif}[1]}, checked
        [\pFmla{\False}{\Diamond (p \land q)}{1},
          just = {\TRule{\False}{\lif}[1]}
          [\pFmla{\True}{\Diamond p}{1},
            just = {\TRule{\True}{\land}[2]}, checked
            [\pFmla{\True}{\Diamond q}{1},
              just = {\TRule{\True}{\land}[2]}, checked
              [\pFmla{\True}{p}{1.1},
                just = {\TRule{\True}{\Diamond}[4]}, checked
                [\pFmla{\True}{q}{1.2},
                  just = {\TRule{\True}{\Diamond}[5]}, checked
                  [\pFmla{\False}{p \land q}{1.1},
                    just = {\TRule{\False}{\Diamond}[3]}
                    [\pFmla{\False}{p \land q}{1.2},
                      just = {\TRule{\False}{\Diamond}[3]}
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~
