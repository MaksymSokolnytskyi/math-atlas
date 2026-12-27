---
type: concept
uk: "Характеристики; рівняння переносу"
ru: "Характеристики; уравнение переноса"
fr: "Méthode des caractéristiques"
nodes: [de.02.11]
aliases: [характеристика рівняння, characteristics, квазілінійне рівняння, quasi-linear equation, рівняння переносу, transport equation, Burgers' equation, рівняння Бюргерса, градієнтна катастрофа, ударна хвиля, shock wave, рівняння Гамільтона — Якобі, Hamilton–Jacobi equation, ейконал, eikonal equation]
---

# Method of characteristics — метод характеристик

> [!def] Означення (Арнольд, §11)
> Криві, вздовж яких рівняння з частинними похідними першого порядку стає звичайним. Для $L_au=b$ — фазові криві поля $a$; для квазілінійного — поля $(a(x,u),b(x,u))$; для $F(x,u_x,u)=0$ — системи $\dot x=F_p$, $\dot p=-F_x-pF_y$, $\dot y=pF_p$.

## Що варто пам'ятати

- Задача Коші розв'язна локально, якщо характеристика не дотикається до початкової поверхні.
- $u_t+uu_x=0$ ламається при $t^*=-1/\min u_0'$.
- $|\nabla u|=1$ — це «$u$ — відстань»; характеристики — прямі.
- Черга після паузи $T$ за навантаження $r$ зникає через $\frac{Tr}{1-r}$.

## Де зустрічається

- Арнольд, [[de.02.11 First-order linear and quasi-linear partial differential equations#^def-characteristics|§02.11]]: [[de.02.11 First-order linear and quasi-linear partial differential equations#^prop-breaking|злам]], [[de.02.11 First-order linear and quasi-linear partial differential equations#^thm-hamilton-jacobi|Гамільтон — Якобі]].
- Код: `mathkit.core.first_order_pde`; Lean: `Atlas.De0211`.

## Пов'язане

- [[First integral]] · [[Phase curve]] · [[Legendre transform]]
