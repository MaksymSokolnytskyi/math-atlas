---
type: concept
uk: "Ряд Лорана"
ru: "Ряд Лорана"
fr: "Série de Laurent"
nodes: [an.07.04, ca.02.06]
aliases: [ряд Лорана, головна частина, principal part, особлива точка, singular point, isolated singularity]
---

# Laurent series — ряд Лорана

> [!def] Означення
> Для $f$, голоморфної в кільці $r<|z-a|<R$: $f(z)=\sum_{-\infty}^\infty c_n(z-a)^n$, $c_n=\frac1{2\pi i}\oint\frac{f(\zeta)\,d\zeta}{(\zeta-a)^{n+1}}$.

## Що варто пам'ятати

- У кожному кільці свій ряд. Полюс усередині кола — від'ємні степені, зовні — додатні.
- На колі $|z|=1$ це ряд Фур'є; ширина кільця — швидкість спадання гармонік.
- Головна частина в точці: немає — усувна, скінченна — полюс, нескінченна — істотно особлива.
- Для фільтрів: додатні степені $z$ — майбутнє, від'ємні — минуле, стійкість — кільце з одиничним колом.

## Де зустрічається

- Шварц, [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-16|§07.04]]; Шабат, [[ca.02.06 Laurent series and singular points#^thm-laurent|§02.06]].
- Задачі: [[ca.02.06 Laurent series and singular points#^task-echo|відлуння]], [[ca.02.06 Laurent series and singular points#^task-impurity|пастка для електрона]], [[ca.02.06 Laurent series and singular points#^task-radio|FM-станція]].
- Код: `mathkit.core.laurent`, `mathkit.core.residues`; Lean: `Atlas.Ca0206`.

## Пов'язане

- [[Residue]] · [[Power series]] · [[Cauchy integral formula]]
