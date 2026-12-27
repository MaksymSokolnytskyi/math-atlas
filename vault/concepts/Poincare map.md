---
type: concept
uk: "Відображення Пуанкаре"
ru: "Функция последования, отображение Пуанкаре"
fr: "Application de Poincaré"
nodes: [de.01.01]
aliases: [відображення Пуанкаре, функція послідовності, first-return map, Poincaré map, діаграма Ламерея, сходи Ламерея, Lamerey diagram, cobweb diagram, граничний цикл, limit cycle, автоколивання, self-sustained oscillation, монодромія]
---

# Poincare map — відображення Пуанкаре

> [!def] Означення (Арнольд, §1)
> Фазова крива виходить із точки $A$ відрізка й уперше повертається на нього в точці $\Phi(A)$.

## Що варто пам'ятати

- $\Phi(A)=A$ — замкнена фазова крива (цикл).
- $|\Phi'(A)|<1$ — цикл притягує, $|\Phi'(A)|>1$ — відштовхує.
- Неперервний час замінено дискретним, а розмірність зменшилася на одиницю.
- Граничний цикл можливий лише в нелінійній системі: у лінійній цикли йдуть сім'ями.

## Де зустрічається

- Арнольд, [[de.01.01 Phase spaces#^def-successor|§01.01]]: [[de.01.01 Phase spaces#^prop-successor|як читати діаграму]], [[de.01.01 Phase spaces#^task-clock|годинник]].
- Код: `mathkit.core.phase_space`; Lean: `Atlas.De0101`.

## Пов'язане

- [[Ordinary differential equation]] · [[Contraction mapping]]
