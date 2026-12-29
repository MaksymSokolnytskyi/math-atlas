---
type: concept
uk: "Формула Стокса"
ru: "Формула Стокса"
nodes: [an.06.07, ca.07.05]
aliases: [Формула Стокса, Stokes' theorem, теорема Стокса, формула Остроградського, divergence theorem, формула Гріна, Green's theorem, многовид із краєм, manifold with boundary]
---

# Stokes' theorem — формула Стокса

> [!def] Формула (Шварц, т. 2, гл. VI §7)
> $\displaystyle\int_{\vec V}d\omega=\int_{\partial\vec V}\omega$ для форми $\omega$ степеня $n-1$ класу $C^1$ на $n$-вимірному орієнтованому $V$ з краєм $\partial V$. Край орієнтовано правилом «спершу вектор назовні».

## Що варто пам'ятати

- $n=1$: Ньютон — Лейбніц. Доведення: Фубіні + Ньютон — Лейбніц у півпросторі, розбиття одиниці.
- Площина: $\iint(B_x-A_y)=\oint A\,dx+B\,dy$. Об'єм: $\int\operatorname{div}\vec X=\int\vec X\cdot\vec\nu\,dS$. Поверхня: $\int\operatorname{rot}\vec X\cdot\vec\nu\,dS=\oint\vec X\cdot d\vec s$.
- Формули Гріна — інтегрування частинами; звідси єдиність розв'язку рівняння Лапласа.
- Умови: форма гладка на всьому $V$ (форма кута на диску — ні), носій компактний, край узято весь.

## Де зустрічається

- Шварц, [[an.06.07 Stokes' formula#^thm-37|§06.07]]: [[an.06.07 Stokes' formula#^task-beam|Архімед]], [[an.06.07 Stokes' formula#^task-magnet|індукція]], [[an.06.07 Stokes' formula#^task-tunnel|тяжіння]], [[an.06.07 Stokes' formula#^task-film|мінімальні поверхні]].
- Код: `mathkit.core.stokes`; Lean: `Atlas.An0607`.

## Пов'язане

- [[Differential form]] · [[Exterior derivative]] · [[Integral of a differential form]] · [[Orientable manifold]] · [[Partition of unity]]
