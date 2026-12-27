---
type: def
uk: "Звичайне диференціальне рівняння"
ru: "Обыкновенное дифференциальное уравнение"
fr: "Équation différentielle ordinaire"
nodes: [an.05.01, de.01.01]
aliases: [Диференціальне рівняння, звичайне диференціальне рівняння, умова Коші, задача Коші, ODE, фазовий простір, поле напрямів]
---

# Ordinary differential equation — звичайне диференціальне рівняння

> [!def] Означення (Шварц)
> $y'=\vec L(x,y)$, де $\vec L\colon|a,b|\times\Omega\to\vec F$ неперервне, $\Omega$ відкрита в афінному нормованому просторі $F$. Розв'язок — диференційовна $f\colon|a,b|\to\Omega$ з $f'(x)=\vec L(x,f(x))$. Умова Коші — $f(x_0)=y_0$.

## Що варто пам'ятати

- Розв'язок автоматично класу $C^1$; якщо $\vec L\in C^m$, то $C^{m+1}$.
- Порядок $p$ зводиться до порядку 1 для стану $(y,y',\dots,y^{(p-1)})$.
- Інтегральна форма: $f(x)=y_0+\int_{x_0}^x\vec L(\xi,f(\xi))\,d\xi$ — нерухома точка.
- Навіть для $y'=y^2$ розв'язок може вибухнути за скінченний час.

## Де зустрічається

- Шварц, [[an.05.01 Setting of the problem#^def-ode|§05.01]]: [[an.05.01 Setting of the problem#^thm-reduction|зведення порядку]], [[an.05.01 Setting of the problem#^def-cauchy-condition|умова Коші]].
- Арнольд, [[de.01.01 Phase spaces#^def-phase-space|§01.01]]: фазовий простір і [[de.01.01 Phase spaces#^thm-barrow|рівняння на прямій]].
- Код: `mathkit.core.ode`; Lean: `Atlas.An0501`.

## Пов'язане

- [[Contraction mapping]] · [[Matrix exponential]] · [[Euler-Lagrange equation]] · [[Poincare map]]
