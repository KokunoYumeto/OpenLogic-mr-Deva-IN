# Suggested readings outside Sets, Logic, Computation

These alternatives came from the earlier course edition. They are kept here for comparison with the authors’ text. Each reason records the rationale for the suggestion. No recommendation to adopt it is implied.

The translations follow KokunoYumeto/OpenLogic-mr-Deva-IN at bdd5b1d1c6e96ee65befc1ef926c7de5c57978b4. The English reference is 6a18673f6b91851f9e3b41088736cd8e44c5c215.

## content/first-order-logic/beyond/higher-order-logic.tex

### Proposal near line 85

The argument in a term of type tau to sigma belongs to tau.

~~~tex
$\tau$
~~~

## content/first-order-logic/beyond/second-order-logic.tex

### Proposal near line 133

Use the same successor notation in all of the second-order arithmetic axioms.

~~~tex
x' = y'
~~~

## content/first-order-logic/completeness/construction-of-model.tex

### Proposal near line 255

The completeness argument here generalizes B(t).

~~~tex
$\lforall[x][!B(x)] \in \Gamma^*$
~~~

## content/first-order-logic/completeness/henkin-expansions.tex

### Proposal near line 141

Show the variable argument of the indexed formula before taking its universal closure.

~~~tex
$\lforall[x_n][\lnot !A_n(x_n)]$
~~~

## content/first-order-logic/natural-deduction/provability-consistency.tex

### Proposal

The discharge macro already supplies the classical rule name. One inference has one label and one discharge.

~~~tex
\DischargeRule{\FalseCl}{1}
~~~

## content/first-order-logic/natural-deduction/proving-things-quant.tex

### Proposal near line 35

The eigenvariable condition applies to the existential premise with a negated matrix.

~~~tex
$\lexists[x][\lnot !A(x)]$
~~~

## content/first-order-logic/natural-deduction/quantifier-rules.tex

### Proposal

The displayed forbidden derivation discharges assumption 1 at existential elimination. The marked universal introduction above it still violates the eigenvariable condition.

~~~tex
\DischargeRule{\Elim{\lexists}}{1}
  \BinaryInfC{$\lforall[x][!A(x)]$}
~~~

## content/first-order-logic/proof-systems/sequent-calculus.tex

### Proposal

Antecedent and succedent have independent lengths m and n, as in the rules and proofs section.

~~~tex
!A_m \Sequent !B_1, \dots, !B_n,
~~~

## content/first-order-logic/proof-systems/tableaux.tex

### Proposal

The two last formulas are the conjuncts of the true conjunction on line 2. The false-conjunction rule takes the connective as its name.

~~~tex
\TRule{\True}{\land}[2]
~~~

### Proposal

The two last formulas are the conjuncts of the true conjunction on line 2. The false-conjunction rule takes the connective as its name.

~~~tex
\TRule{\False}{\land}
~~~

## content/first-order-logic/sequent-calculus/provability-propositional.tex

### Proposal near line 50

The right conjunction rule requires a common antecedent. Explicitly weaken the two identity sequents as the earlier Bengali course did.

~~~tex
\Axiom$!A \fCenter !A$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !A$
      \Axiom$!B \fCenter !B$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !B$
      \RightLabel{\RightR{\land}}
~~~

## content/first-order-logic/sequent-calculus/proving-things.tex

### Proposal

The exchange swaps two antecedents. Keep both of the genuine succedent exchanges as right exchanges.

~~~tex
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$ !A, \lnot !A \lor !B \fCenter !B $
~~~

## content/first-order-logic/sequent-calculus/soundness.tex

### Proposal near line 217

Universal-left soundness uses substitution for a free x. When x does not occur free, the instance is the same sentence and the domain is nonempty.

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

## content/first-order-logic/syntax-and-semantics/assignments.tex

### Proposal near line 187

The two x-variants extend the corresponding two assignments separately.

~~~tex
$s_2' =
      \Subst{s_2}{m}{x}$
~~~

### Proposal near line 187

The two x-variants extend the corresponding two assignments separately.

~~~tex
$s_1' = \Subst{s_1}{m}{x}$
~~~

### Proposal near line 91

The first entry of the ordered k-tuple is the value of term 1.

~~~tex
$\langle \Value{t_1}{M}[s_2], \ldots, \Value{t_k}{M}[s_2] \rangle
    \in \Assign{R}{M}$
~~~

## content/first-order-logic/syntax-and-semantics/formation-sequences.tex

### Proposal near line 47

A k-place function needs k inputs, here indexed 1 to k.

~~~tex
$t_i \ident f(t_{m_1},\dotsc,t_{m_k})$
~~~

### Proposal near line 46

A k-place function needs k inputs, here indexed 1 to k.

~~~tex
$m_1,\dotsc,m_k < i$
~~~

### Proposal near line 198

Apply induction for the fixed language L of the proposition.

~~~tex
\Frm[L]
~~~

### Proposal near line 198

The formation argument requires syntactic identity.

~~~tex
!A \ident (!A_j \land !A_k)
~~~

## content/first-order-logic/syntax-and-semantics/main-operator.tex

### Proposal near line 90

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \land !B)$
~~~

### Proposal near line 91

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \lor !B)$
~~~

### Proposal near line 92

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \lif !B)$
~~~

## content/methods/induction/induction-on-N.tex

### Proposal near line 18

The variable bound by the induction step is k.

~~~tex
$k$
~~~

## content/methods/induction/strong-induction.tex

### Proposal near line 17

The vacuous premise at k equal to zero ranges over P(l) for l below zero.

~~~tex
$P(l)$
~~~

## content/methods/proofs/inference-patterns.tex

### Proposal near line 119

The set A is nonempty iff it has an element x.

~~~tex
$A \neq \emptyset$
~~~

## content/methods/proofs/proof-by-contradiction.tex

### Proposal near line 62

The witness to failure of inclusion is outside the union of A and B.

~~~tex
$\notin A \cup B$
~~~

### Proposal

Name the witness of the failed inclusion explicitly in the display as well as in the two cases.

~~~tex
$x \notin B$
~~~

## content/sets-functions-relations/size-of-sets/comparing-size.tex

### Proposal near line 91

Compare the diagonal set with the image of each x in the entire domain A.

~~~tex
$x \in A$
~~~

## content/sets-functions-relations/size-of-sets/enumerability.tex

### Proposal near line 150

The displayed f(7) equals minus the ceiling of 6 divided by 2.

~~~tex
0 & 1 & -1 & 2 & -2 & 3 & -3 & \dots
~~~

## content/sets-functions-relations/size-of-sets/equinumerous-sets.tex

### Proposal near line 95

The function f sends x in A to y in B. The enumeration g has domain the positive integers.

~~~tex
$f(x) = y$
~~~

### Proposal near line 82

The function f sends x in A to y in B. The enumeration g has domain the positive integers.

~~~tex
$f(x) = y$
~~~

## content/sets-functions-relations/size-of-sets/pairing.tex

### Proposal near line 34

The kth triangular number sums through k inclusively.

~~~tex
$\le k$
~~~

## content/sets-functions-relations/size-of-sets/reduction.tex

### Proposal near line 98

After n zeroes the image must have an infinite tail, here of ones, to be in the given codomain.

~~~tex
\[
h(n) = \underbrace{000\dots0}_{\text{$n$ वेळा $0$}}111\dots
\]
~~~

## content/turing-machines/machines-computations/combining-machines.tex

### Proposal near line 78

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The defined-transition case and the case passing to the second machine must be disjoint.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 101

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The defined-transition case and the case passing to the second machine must be disjoint.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 133

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The defined-transition case and the case passing to the second machine must be disjoint.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 39

The defined-transition case and the case passing to the second machine must be disjoint.

~~~tex
\[\delta''(q,\sigma) =
    \begin{cases}
      \delta(q,\sigma) & \OLMarathiTMCondition{$q \in Q$ आणि}%
        {$\delta(q,\sigma)$ परिभाषित असेल तर}\\
      \delta'(q,\sigma) & \text{$q \in Q'$ असेल तर}\\
      \tuple{q_0', \sigma, \TMstay} & \OLMarathiTMCondition{$q \in Q$ असेल आणि}%
        {$\delta(q,\sigma)$ अपरिभाषित असेल तर}
    \end{cases}\]
~~~

## content/turing-machines/machines-computations/configuration.tex

### Proposal near line 57

The head starts at position 1 even when the input string is empty. Expose one blank past the left marker.

~~~tex
\tuple{\TMendtape \frown I, 1, q_0}.
\]
आदान रिक्त चिन्हमाला असेल, तर प्रारंभिक स्थितिवर्णन पुढीलप्रमाणे आहे.
\[
  \tuple{\TMendtape \frown \TMblank, 1, q_0}.
\]
~~~

## content/turing-machines/machines-computations/disciplined-machines.tex

### Proposal near line 68

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact.

~~~tex
           edge [loop below] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

## content/turing-machines/machines-computations/representing-tms.tex

### Proposal near line 187

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_1}{\TMstroke}{\TMright}}
~~~

### Proposal near line 189

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_1}{\TMblank}{\TMright}}
~~~

### Proposal near line 190

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_0}{\TMstroke}{\TMright}}
~~~

## content/turing-machines/machines-computations/unary-numbers.tex

### Proposal near line 58

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact.

~~~tex
           edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

## content/turing-machines/undecidability/representing-tms.tex

### Proposal near line 202

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
\begin{align*}
& \lforall[x][\lforall[y][
    ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\
& \qquad   (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land
!A(x', y))) \land {}\\
& \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0},
  y') \land !A(\num{0}, y)))
\end{align*}
~~~

## content/turing-machines/undecidability/trakhtenbrot.tex

### Proposal near line 347

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
$!T'(M,w) \land !E(M, w)$
~~~

### Proposal near line 324

The exercise asks for satisfaction of the strengthened theory together with the halting sentence.

~~~tex
$\Sat{M'}{!T'(M,w) \land !E(M,w)}$
~~~

### Proposal near line 225

A left move preserves cells other than the original one and must also establish the fresh-time condition on both branches.

~~~tex
\begin{align*}
& \lforall[x][\lforall[y][
    ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\
& \qquad   (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land
!A(x', y) \land !B(y'))) \land {}\\
& \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0},
  y') \land !A(\num{0}, y) \land !B(y')))
\end{align*}
~~~

### Proposal near line 152

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
$\Assign{\prime}{M''}(0) =
    \Assign{\prime}{M''}(1) = 1$
~~~

### Proposal near line 147

The only state of this machine is q0.

~~~tex
$\delta(q_0,\TMblank) = \tuple{q_0,\TMblank,\TMstay}$
~~~

### Proposal near line 71

The endpoint of the finite model must be later than the last step.

~~~tex
$k+1$ आणि~$w$ ची लांबी
~~~

### Proposal near line 310

The modified theory forbids self-predecessors at times up to and including the last step. n exceeds k and contains the whole finite input.

~~~tex
\max(k+1,\len{w})
~~~

## content/turing-machines/undecidability/verification.tex

### Proposal near line 222

The induction step from time n to n plus one must include n equal to zero.

~~~tex
$n \ge 0$
~~~

### Proposal near line 98

M denotes the machine in this configuration.

~~~tex
$M$
~~~

### Proposal near line 175

The halting witness is the stated pair q and sigma. Use distinct bound symbols in the disjunction and the object-language symbol predicate in both places.

~~~tex
$\tuple{q,\sigma} \in X$
~~~

### Proposal near line 176

The halting witness is the stated pair q and sigma. Use distinct bound symbols in the disjunction and the object-language symbol predicate in both places.

~~~tex
\OLMarathiVerificationEntailment{%
  \Obj Q_{q}(\num{m}, \num{n}) \land \Obj S_{\sigma}(\num{m}, \num{n})
  \Entails \bigvee_{\tuple{q', \sigma'} \in X}
  (\Obj Q_{q'}(\num{m}, \num{n}) \land
  \Obj S_{\sigma'}(\num{m}, \num{n}))
}{.}
~~~

### Proposal near line 359

On a left move the head ends at l. The written cell is m, the successor of l when m is positive. Other symbols are unchanged.

~~~tex
!A(x', y)
~~~

### Proposal near line 375

On a left move the head ends at l. The written cell is m, the successor of l when m is positive. Other symbols are unchanged.

~~~tex
!A(\num{l}', \num{n})
~~~

### Proposal near line 360

Use the selected transition q to q prime also in the boundary case.

~~~tex
\Obj Q_{q}
~~~

### Proposal near line 362

Use the selected transition q to q prime also in the boundary case.

~~~tex
\Obj Q_{q'}
~~~

### Proposal near line 419

The exercise instantiates the formula with the numerals for m and n.

~~~tex
$!A(\num{m}, \num{n})$
~~~

### Proposal near line 280

The preceding conjunct supplies the written symbol. The explanatory paragraph explicitly omits m from the list of old symbols at the next time.

~~~tex
\bigwedge_{0\le i\le k,\,i\ne m}\Obj S_{\sigma_i}(\num{i}, \num{n}')
~~~

### Proposal near line 385

The preceding conjunct supplies the written symbol. The explanatory paragraph explicitly omits m from the list of old symbols at the next time.

~~~tex
\bigwedge_{0\le i\le k,\,i\ne m}\Obj S_{\sigma_i}(\num{i}, \num{n}')
~~~

### Proposal near line 199

The lemma must cover the last reached configuration, including a run that halts at time zero. Only nonhalting configurations need a next step.

~~~tex
$M$ हे $n$-व्या पायरीपूर्वी
थांबलेले नसेल, तर
~~~
