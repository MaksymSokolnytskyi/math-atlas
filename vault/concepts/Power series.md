---
type: concept
uk: "Степеневий ряд"
ru: "Степенной ряд"
fr: "Série entière"
nodes: [an.07.03, ca.02.05, ca.06.03]
aliases: [степеневий ряд, ряд Тейлора, Taylor series, радіус збіжності, radius of convergence, формула Коші — Адамара]
---

# Power series — степеневий ряд

> [!def] Означення
> $\sum c_n(z-a)^n$. Ряд збігається в крузі $|z-a|<R$ і розбігається поза ним, $\frac1R=\varlimsup\sqrt[n]{|c_n|}$ (*Cauchy–Hadamard*). Сума голоморфна, диференціювати можна почленно.

## Що варто пам'ятати

- Радіус — відстань до найближчої особливості, хоча б і комплексної.
- $c_n=\frac{f^{(n)}(a)}{n!}$; $|c_n|\le\frac{\max|f|}{r^n}$ на колі радіуса $r$.
- Збіжність у точці межі нічого не каже про голоморфність у ній.
- Тип особливості видно з поправки: $(1-\mu z)^{-\gamma}$ дає $c_n\sim\mu^nn^{\gamma-1}$.

## Де зустрічається

- Шварц, [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11|§07.03]]; Шабат, [[ca.02.05 Taylor series#^thm-hadamard|§02.05]].
- Задачі: [[ca.02.05 Taylor series#^task-comet|крок для комети]], [[ca.02.05 Taylor series#^task-polymer|полімер]], [[ca.02.05 Taylor series#^task-disc|запис на диск]].
- Код: `mathkit.core.power_series`; Lean: `Atlas.Ca0205`.

## Пов'язане

- [[Cauchy integral formula]] · [[Runge theorem]]
