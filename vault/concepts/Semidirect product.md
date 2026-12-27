---
type: concept
uk: "Напівпрямий добуток"
ru: "Полупрямое произведение"
nodes: [al.10.01]
aliases: [Напівпрямий добуток, Semidirect product, прямий добуток груп, direct product of groups, автоморфізм групи, group automorphism, внутрішній автоморфізм, inner automorphism, центр групи, розширення групи]
---

# Semidirect product — напівпрямий добуток

> [!def] Означення (Вінберг, гл. 10 §1)
> $G=N\leftthreetimes H$ (або $N\rtimes H$), якщо $N$ нормальна, $N\cap H=\{e\}$, $NH=G$. Зовні: пари з множенням $(n_1,h_1)(n_2,h_2)=(n_1\,\alpha(h_1)n_2,\ h_1h_2)$, де $\alpha:H\to\operatorname{Aut}N$.

## Що варто пам'ятати

- Обидві підгрупи нормальні ⇒ прямий добуток, $\alpha$ тривіальний.
- $G/N\simeq H$, але не кожна нормальна підгрупа має доповнення: $2\mathbb Z\subset\mathbb Z$, ковзне відбиття.
- $\operatorname{Aut}\mathbb Z_n\simeq\mathbb Z_n^*$; $\langle a\rangle_n\leftthreetimes_k\langle b\rangle_m$ існує ⇔ $k^m\equiv1\pmod n$.
- Рухи $=\mathbb R^n\leftthreetimes\mathrm O(n)$; афінна група; $D_n=\mathbb Z_n\leftthreetimes_{-1}\mathbb Z_2$; група Пуанкаре.

## Де зустрічається

- Вінберг, [[al.10.01 Direct and semidirect products#^def-semidirect|§10.01]]: [[al.10.01 Direct and semidirect products#^task-wallpaper|орнаменти]], [[al.10.01 Direct and semidirect products#^task-robot|робот]], [[al.10.01 Direct and semidirect products#^task-network|симетрії ваг]].
- Код: `mathkit.core.semidirect`; Lean: `Atlas.Al1001`; mathlib: `SemidirectProduct`.

## Пов'язане

- [[Affine group]] · [[Isometry]] · [[Cyclic group]] · [[Group homomorphism]]
