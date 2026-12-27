---
type: concept
uk: "Фазовий потік"
ru: "Фазовый поток, однопараметрическая группа диффеоморфизмов"
fr: "Flot"
nodes: [de.01.04]
aliases: [фазовий потік, phase flow, однопараметрична група дифеоморфізмів, one-parameter group of diffeomorphisms, flow of a vector field, потік векторного поля, повне векторне поле, complete vector field]
---

# Phase flow — фазовий потік

> [!def] Означення (Арнольд, §4)
> Дія групи $\mathbb R$ на фазовому просторі: $g^{s+t}=g^sg^t$, $g^t$ — дифеоморфізми, гладко залежні від $t$.

## Що варто пам'ятати

- Детермінований процес = дія групи часу.
- Поле $v(x)=\frac d{dt}|_0g^tx$ визначає потік; рух точки — розв'язок $\dot x=v(x)$.
- Не кожне поле має потік: $\dot x=x^2$ тікає в нескінченність. Досить лінійного росту або компактного простору.
- Лінійний потік — $e^{tA}$.

## Де зустрічається

- Арнольд, [[de.01.04 Phase flows#^def-flow|§01.04]]: [[de.01.04 Phase flows#^ex-cats|кіт]], [[de.01.04 Phase flows#^prop-projective|проєктивна пряма]].
- Вінберг, [[al.12.02 The exponential map#^def-exp|§12.02]]: лінійні однопараметричні групи.
- Код: `mathkit.core.phase_flows`; Lean: `Atlas.De0104`.

## Пов'язане

- [[Group action]] · [[Exponential map]] · [[Ordinary differential equation]] · [[Poincare map]]
