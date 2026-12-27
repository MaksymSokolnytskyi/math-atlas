---
type: concept
uk: "Перетворення Лежандра"
ru: "Преобразование Лежандра"
fr: "Transformation de Legendre"
nodes: [de.02.08]
aliases: [перетворення Лежандра, Legendre–Fenchel transform, convex conjugate, двоїста крива, dual curve, рівняння Клеро, Clairaut equation, обвідна, envelope]
---

# Legendre transform — перетворення Лежандра

> [!def] Означення (Арнольд, §8)
> $g(t)=pt-f(p)$, де $t=f'(p)$. Для опуклої $f$: $g(t)=\max_p(pt-f(p))$.

## Що варто пам'ятати

- $g'=(f')^{-1}$; двічі застосоване, повертає $f$.
- $pt\le f(p)+g(t)$; для степенів це нерівність Юнга.
- Геометрія: пряма $x=at-b$ ↔ точка $(a,b)$; крива ↔ множина своїх дотичних.
- Кут на одному графіку — прямий відрізок на другому.
- Графік $g$ — обвідна прямих $x=Ct-f(C)$, розв'язків рівняння Клеро.

## Де зустрічається

- Арнольд, [[de.02.08 Applications to equations of higher order#^thm-legendre|§02.08]]: [[de.02.08 Applications to equations of higher order#^thm-clairaut|рівняння Клеро]].
- Лагранж → Гамільтон; термодинамічні потенціали; двоїсті задачі оптимізації.
- Код: `mathkit.core.higher_order.legendre`; Lean: `Atlas.De0208.young`.

## Пов'язане

- [[Euler-Lagrange equation]] · [[Rectification of a field]]
