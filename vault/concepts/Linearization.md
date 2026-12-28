---
type: concept
uk: "Лінеаризація"
ru: "Линеаризация"
fr: "Linéarisation"
nodes: [de.03.13]
aliases: [лінеаризація, linearization, лінеаризоване рівняння, linearized equation]
---

# Linearization — лінеаризація в особливій точці

> [!def] Означення
> Якщо $v(x_0)=0$, то лінеаризоване рівняння — $\dot\xi=A\xi$, $A=v'(x_0)\colon T_{x_0}U\to T_{x_0}U$.

## Що варто пам'ятати

- Оператор $A$ не залежить від координат: матриця переходить у $HAH^{-1}$. Якщо $v(x_0)\ne0$, це не так.
- $e^{tA}=(g^t)_{*x_0}$ — похідна потоку: на скінченному проміжку часу розв'язок із початком $\varepsilon\xi$ дорівнює $\varepsilon e^{tA}\xi+o(\varepsilon)$.
- На нескінченному проміжку лінеаризація може мовчати: $\dot r=\pm r^3$ при тій самій $A$.
- $\det A\ne0$ — рівновага при зміні параметра лише зсувається; $\det A=0$ — може зникнути.

## Де зустрічається

- Арнольд, [[de.03.13 Linear problems#^thm-invariance|§03.13]]: [[de.03.13 Linear problems#^thm-flow-derivative|похідна потоку]], [[de.03.13 Linear problems#^ex-hidden|що вона ховає]], [[de.03.13 Linear problems#^task-trawler|траулер]].
- Код: `mathkit.core.linearization`; Lean: `Atlas.De0313`.

## Пов'язане

- [[Matrix exponential]] · [[Phase curve]] · [[Limit cycle]]
