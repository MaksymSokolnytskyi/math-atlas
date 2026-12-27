---
type: concept
uk: "Перший інтеграл; похідна Лі"
ru: "Первый интеграл; производная Ли"
fr: "Intégrale première; dérivée de Lie"
nodes: [de.02.10]
aliases: [перший інтеграл, conserved quantity, закон збереження, conservation law, похідна вздовж поля, похідна Лі, Lie derivative, directional derivative, збереження енергії, момент імпульсу]
---

# First integral — перший інтеграл

> [!def] Означення (Арнольд, §10)
> Функція $f$ з $L_vf=\sum v_i\frac{\partial f}{\partial x_i}\equiv0$: стала вздовж кожного розв'язку $\dot x=v(x)$.

## Що варто пам'ятати

- $L_vf=\frac d{dt}f(\varphi(t))=df(v)$ не залежить від координат, на відміну від $\frac{\partial f}{\partial x}$.
- Глобального інтеграла може не бути (вузол, граничний цикл). Біля неособливої точки їх $n-1$ незалежних; залежних від часу — $n$.
- Гамільтонова система зберігає $H$; якщо $H$ не залежить від $q_i$, зберігається $p_i$.
- Чисельна схема добра на довгому часі, коли має власний перший інтеграл.

## Де зустрічається

- Арнольд, [[de.02.10 The derivative along a vector field and first integrals#^def-first-integral|§02.10]]; Шварц, [[an.05.02 Existence and uniqueness theorems#^def-first-integral|§05.02]] і [[an.03.11 Calculus of variations#^thm-first-integrals|варіаційне числення]].
- Код: `mathkit.core.first_integrals`; Lean: `Atlas.De0210`.

## Пов'язане

- [[Phase curve]] · [[Rectification of a field]] · [[Lie algebra]]
