# Open decisions — Marathi revision V2

## D001 — Supplied English snapshot

The prompt identifies 2e19d095 as the target. The supplied snapshot is the operative source, including its later identified errata. Options: fetch a moving public branch, or use the pinned attachment. Decision: use the supplied pin; fetching a moving branch would change the requested target.

## D002 — Model effort disclosure

The runtime identifies the model as GPT-6 Astra Pro but does not expose an effort setting. Decision: record “effort not exposed by runtime”; do not infer or fabricate “ultra”.

## D003 — Complete reviewed edition and unchanged wrapper units

The prompt requires every revised unit and also excludes unchanged copies of attached source material. Some wrapper units contain only correct translated headings and protected machinery. Decision: all 722 editorially reviewed target units belong in the complete revised edition, including a unit whose full review justifies no byte change. No gratuitous textual or comment changes will be made to manufacture a difference. Unchanged source inputs, fonts, historical documents and tools are excluded from output archives; newly generated build files are included.

## D004 — Parallel review order

To make the whole-edition review tractable, contiguous book-order ranges are assigned to independent editors: root 1–120, terminology editor 121–320, evidence editor 321–520, build editor 521–722. Each editor works in book order within the assigned range, uses the same glossary and preserves per-unit evidence. Global terminology and build checks follow integration.

## D005 — Scope of translation check events

A targeted translation check compares every statement and its reasoning sentence by sentence with the pinned English and the authorized corrections. It does not claim an independent re-proof. Mechanical inventories and checker runs alone do not count as semantic review; a unit is marked complete only by the editor after the actual review.

## D006 — Explicit synonym names and inflection

A source sometimes explicitly names synonyms (“elements or members”, “word” and “string”). Decision: preserve those names in the metalinguistic naming clause so no source content is lost; use the canonical concept term in ordinary exposition (घटक for members, चिन्हमाला for finite strings, क्रमिका for mathematical sequences). Grammatical inflections are forms of one term, not competing terms. Historical titles and literal quotations retain their wording.

## D007 — Contextual class-c adjudications

The mandatory errata are class b, but other classes contain useful decisions about prior false positives. Decision: consult all path-related adjudications before classifying a new defect. An initially proposed extensionality correction in OLP-0005 was withdrawn after class c and the succeeding Russell unit showed that the preliminary wording is deliberately qualified later. Keep the retraction in the run records and preserve the source’s pedagogical order.

## D008 — Residual lexical term tokens

Contrary to the prompt’s description, many received units retain `!!{...}` lexical tokens and grammatical variants. Decision: treat these as lexical markup whose canonical expansions are controlled by TERMS, and retain them or expand them as needed for correct Marathi grammar. Existing LaTeX `\printtoken` commands stay when their configured form is already correct; mathematical/editorial commands remain protected. In displayed mathematical material, Marathi text labels are prose, while symbolic formulas remain protected. Canonicalizing a text label must identify the exact lexical change and explain a checker difference; it never authorizes altering variables, quantifiers or operators.
