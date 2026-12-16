---
type: thm
uk: "рівняння Ейлера — Лагранжа"
ru: "уравнение Эйлера"
fr: "équation d'Euler-Lagrange"
nodes: [an.03.11]
aliases: [рівняння Ейлера — Лагранжа, рівняння Ейлера, Euler equation]
---

# Euler–Lagrange equation

> [!thm] Формулювання
> Якщо $f_0\in C^2$ — стаціонарна точка функціонала $J(f)=\int_a^bL(x,f,f')\,dx$ ($L\in C^2$) серед функцій із закріпленими кінцями, то
> $$\frac{\partial L}{\partial y}(x,f_0,f_0')-\frac{d}{dx}\frac{\partial L}{\partial y'}(x,f_0,f_0')=0.$$
> Для кратних інтегралів $\int L(x,f,\nabla f)$: $\partial_zL-\sum_i\frac{d}{dx_i}\partial_{p_i}L=0$.

## Де зустрічається

- Шварц, [[an.03.11 Calculus of variations#^thm-euler|теорема 40]] (с. 378) — для $f$ зі значеннями в довільному нормованому просторі $F$, $J$ на відкритій множині банахового простору $C^1$. Доведення: Ферма ([[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat|теорема 23]]) + інтегрування частинами + [[an.03.11 Calculus of variations#^lem-haar|лема Хаара]]. Кратні інтеграли — [[an.03.11 Calculus of variations#^thm-multiple|теорема 46]].

## Ідея доведення

$J'(f_0)\cdot\eta=\int(\partial_yL\,\eta+\partial_{y'}L\,\eta')=\int(\partial_yL-\frac{d}{dx}\partial_{y'}L)\eta=0$ для всіх $\eta$ з $\eta(a)=\eta(b)=0$; основна лема варіаційного числення (Хаара / дю Буа-Реймона) робить підінтегральний множник нулем.

## Наслідки

- перші інтеграли: $\partial_{y'}L=$ const ($L$ без $y$), $L-y'\partial_{y'}L=$ const ($L$ без $x$, тотожність Бельтрамі) — частковий випадок теореми Нетер;
- канонічні рівняння Гамільтона (перетворення Лежандра по $y'$);
- рівняння Лагранжа механіки, рівняння геодезичних, Лапласа (з інтеграла Діріхле), мінімальних поверхонь.

## Пов'язане

- [[Lagrange multipliers]] — ізопериметричні задачі (в'язі-інтеграли)
- [[Differentiable manifold]] — геодезичні
- [[Banach space]] — $C^1([a,b];F)$
