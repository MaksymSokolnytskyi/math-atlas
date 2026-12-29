---
type: concept
uk: "Модулярна функція"
ru: "Модулярная функция"
fr: "Fonction modulaire"
nodes: [ca.04.12]
aliases: [модулярна функція, modular lambda function, теорема Пікара, Picard theorem, мозаїка Фарея, Farey tessellation]
---

# Modular function — модулярна функція

> [!def] Означення
> Відображення гіперболічного трикутника з нульовими кутами на півплощину, продовжене відбиттями на весь круг (або півплощину). Голоморфна, не набуває значень $0,1,\infty$, інваріантна відносно парних добутків відбиттів.

## Що варто пам'ятати

- Круг накриває сферу без трьох точок. Звідси теорема Пікара: ціла функція пропускає щонайбільше одне значення.
- $\lambda\left(i\frac{K'}K\right)=k^2$; $\lambda(\tau+2)=\lambda(\tau)$, $\lambda(-\frac1\tau)=1-\lambda(\tau)$.
- За межі круга не продовжується.
- Вершини мозаїки на півплощині — раціональні числа; шлях крізь трикутники — ланцюговий дріб.

## Де зустрічається

- Шабат, [[ca.04.12 Boundary correspondence and the symmetry principle#^thm-modular|§04.12]].
- Задача: [[ca.04.12 Boundary correspondence and the symmetry principle#^task-gears|місяць у годиннику]].
- Код: `mathkit.core.boundary_maps.modular`; Lean: `Atlas.Ca0412`.

## Пов'язане

- [[Schwarz reflection principle]] · [[Riemann surface]] · [[Monodromy]]
