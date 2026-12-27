---
type: concept
uk: "Комутант"
ru: "Коммутант"
nodes: [al.10.02]
aliases: [Комутант, комутатор, commutator, commutator subgroup, derived subgroup, похідний ряд, derived series, розв'язна група, solvable group]
---

# Commutator subgroup — комутант

> [!def] Означення (Вінберг, гл. 10 §2)
> $(x,y)=xyx^{-1}y^{-1}$; комутант $G'$ — підгрупа, породжена всіма комутаторами. $G$ **розв'язна**, якщо ряд $G\supset G'\supset G''\supset\dots$ доходить до $\{e\}$.

## Що варто пам'ятати

- $G'$ — найменша нормальна підгрупа з абелевою факторгрупою. Кожен гомоморфізм в абелеву групу на $G'$ тривіальний.
- $S_n'=A_n$, $A_4'=V_4$, $A_n'=A_n$ ($n\ge5$); $\mathrm{SL}_n(K)'=\mathrm{SL}_n(K)$, якщо $|K|>3$.
- Розв'язні: $S_n$ при $n\le4$, трикутні матриці; підгрупи, фактори й розширення розв'язних. Нерозв'язні: $S_n$, $A_n$ при $n\ge5$.
- Якщо носії $x$ і $y$ мають одну спільну точку, $(x,y)$ — потрійний цикл.

## Де зустрічається

- Вінберг, [[al.10.02 The commutator subgroup#^def-commutator|§10.02]]: [[al.10.02 The commutator subgroup#^task-nails|картина на цвяхах]], [[al.10.02 The commutator subgroup#^task-quintic|п'ятий степінь]], [[al.10.02 The commutator subgroup#^task-butterfly|метелик Гофштадтера]].
- Код: `mathkit.core.commutator`; Lean: `Atlas.Al1002`; mathlib: `commutator`, `derivedSeries`, `Group.IsSolvable`.

## Пов'язане

- [[Semidirect product]] · [[Subgroup]] · [[Group homomorphism]] · [[Abelian group]]
