---
type: concept
uk: "Фазова крива; цикл; намотка тора"
ru: "Фазовая кривая; цикл; обмотка тора"
fr: "Courbe de phase; cycle; enroulement sur le tore"
nodes: [de.02.09]
aliases: [фазова крива, orbit of an autonomous system, trajectory, автономна система, autonomous system, цикл, closed orbit, періодичний розв'язок, намотка тора, irrational winding, quasi-periodic motion]
---

# Phase curve — фазова крива

> [!def] Означення (Арнольд, §9)
> Образ максимального розв'язку автономної системи $\dot x=v(x)$ у фазовому просторі.

## Що варто пам'ятати

- Через кожну точку проходить рівно одна.
- Вона або точка, або замкнена (дифеоморфна колу), або без самоперетинів.
- Періоди неперервної функції — замкнена підгрупа прямої: $\{0\}$, $a\mathbb Z$ або $\mathbb R$.
- Незамкнена крива може бути щільною: намотка тора з ірраціональним відношенням частот.
- Траєкторія виміряних величин перетнула себе — отже, виміряно не весь стан.

## Де зустрічається

- Арнольд, [[de.02.09 The phase curves of an autonomous system#^thm-trichotomy|§02.09]]: [[de.02.09 The phase curves of an autonomous system#^ex-torus|намотка]].
- Код: `mathkit.core.phase_curves`; Lean: `Atlas.De0209`.

## Пов'язане

- [[Phase flow]] · [[Rectification of a field]] · [[Group action]]
