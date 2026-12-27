---
type: concept
uk: "Функція Гріна"
ru: "Функция влияния, функция Грина"
fr: "Fonction de Green"
nodes: [de.01.03, an.05.03]
aliases: [функція Гріна, функція впливу, influence function, impulse response, імпульсна характеристика, принцип суперпозиції, superposition principle, дельта-функція, Dirac delta, δ-подібна послідовність]
---

# Green function — функція Гріна

> [!def] Означення (Арнольд, §3)
> $G_\xi(x)$ — відповідь лінійного рівняння в момент $x$ на одиничний миттєвий поштовх у момент $\xi$. Для $y'=f(x)y+g(x)$: $G_\xi(x)=\exp\int_\xi^xf$ при $x>\xi$ і $0$ при $x<\xi$.

## Що варто пам'ятати

- Довільне збурення — сума поштовхів, відповідь — сума відповідей: $y(x)=\int G_\xi(x)g(\xi)\,d\xi$.
- Нуль при $x<\xi$ — причинність: наслідок не випереджає причини.
- Якщо коефіцієнти сталі, $G$ залежить лише від $x-\xi$, і формула стає згорткою.
- Незалежні випадкові поштовхи: додаються дисперсії.

## Де зустрічається

- Арнольд, [[de.01.03 Linear equations#^thm-influence|§01.03]]: [[de.01.03 Linear equations#^prop-delta|δ-подібні послідовності]], [[de.01.03 Linear equations#^task-brownian|броунівський рух]].
- Шварц, [[an.05.03 Linear differential equations#^thm-green|§05.03]]: рівняння порядку $p$.
- Код: `mathkit.core.linear_first_order.influence`, `mathkit.core.linear_ode.green`; Lean: `Atlas.De0103`.

## Пов'язане

- [[State-transition operator]] · [[Ordinary differential equation]]
