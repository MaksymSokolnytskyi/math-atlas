---
type: def
uk: "Замикання і внутрішність"
ru: "Замыкание и внутренность"
fr: "Adhérence et intérieur"
nodes: [an.02.02]
aliases: [Замикання, внутрішність, межа, зовнішність, точка дотику]
---

# Closure and interior — замикання і внутрішність

> [!def] Означення
> **Внутрішність** $\mathring A$ — найбільша відкрита множина в $A$; **замикання** $\bar A$ — найменша замкнена множина, що містить $A$; **зовнішність** — $(\complement A)^\circ$; **межа** $\partial A=\bar A\setminus\mathring A$.

## Головне

- $E=\mathring A\sqcup\partial A\sqcup\operatorname{ext}A$; $\bar A=\mathring A\cup\partial A=\complement\operatorname{ext}A$.
- $x\in\bar A$ ⟺ кожен окіл $x$ перетинає $A$ ⟺ $d(x,A)=0$. $x\in\partial A$ ⟺ кожен окіл перетинає і $A$, і $\complement A$.
- $\partial A=\bar A\cap\overline{\complement A}$ замкнена; $\partial\partial A\subset\partial A$.
- Замикання дистрибутивне щодо скінченних об'єднань, внутрішність — щодо скінченних перетинів; в інший бік — ні ($\mathbb Q$ і ірраціональні).
- Задача Куратовського: замикання і доповнення дають з однієї множини не більше 14 різних.
- $\overline{B_0(a,R)}=B(a,R)$ — лише в нормованих просторах.

## Де зустрічається

- Шварц, [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure|§02.02, теореми 2–4]].
- DE-9IM у просторових СУБД, ерозія/нарощування в обробці зображень, носій розподілу, теорема Портманто, граничні умови PDE.

## Пов'язане

- [[Open and closed sets]] · [[Dense set]] · [[Metric space]]
