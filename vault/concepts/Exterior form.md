---
type: concept
uk: "Зовнішня форма"
ru: "Внешняя форма"
fr: "Forme extérieure"
nodes: [an.06.01]
aliases: [Зовнішня форма, exterior form, p-форма, ковектор, covector, альтернуюче відображення, alternating map, антисиметризація, antisymmetrisation, симплектична форма, symplectic form, 2-форма поля, форма об'єму, volume form]
---

# Exterior form — зовнішня форма

> [!def] Означення (Шварц, гл. VI §1)
> $p$-лінійне антисиметричне відображення $u:\vec E^p\to\vec F$. Для $\vec F=\mathbb K$ — елемент $\Lambda^p\vec E'$, $p$-ковектор.

## Що варто пам'ятати

- Для мультилінійних: антисиметричне ⇔ альтернуюче (нуль при однакових аргументах).
- $(u_1\wedge\dots\wedge u_p)(X_1,\dots,X_p)=\det u_i(X_j)$ — нормування Шварца; $\xi_1\wedge\xi_2$ — площа.
- $\dim\Lambda^p=\binom Np$; $N$-форма одна з точністю до множника.
- $u\wedge v=(-1)^{pq}v\wedge u$; $u\wedge u=0$ лише для непарного степеня.
- Уявляти: 1-форма — стос площин, 2-форма — жмут трубок.
- Поле: $F=E\wedge dt+B$, $F\wedge F=-2(E\cdot B)\,\mathrm{vol}$. Механіка: $\omega=\sum dq_i\wedge dp_i$, $\omega^n=n!\,\mathrm{vol}$.
- На площині $\big(\frac{\partial a}{\partial b}\big)_c=\frac{da\wedge dc}{db\wedge dc}$ — термодинаміка.

## Де зустрічається

- Шварц, [[an.06.01 Alternating multilinear maps#^thm-5|§06.01]]: [[an.06.01 Alternating multilinear maps#^def-wedge|зовнішній добуток]], [[an.06.01 Alternating multilinear maps#^thm-7-8|правило знаків]].
- Вінберг, [[al.08.04 The Grassmann algebra#^thm-60|§08.04]] — інше нормування.
- Код: `mathkit.core.exterior_forms`; Lean: `Atlas.An0601`; mathlib: `AlternatingMap`.

## Пов'язане

- [[Exterior algebra]] · [[Tensor]] · [[al.02.04 Determinants|визначник]]
