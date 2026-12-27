---
type: concept
uk: "Афінний алгебраїчний многовид"
ru: "Аффинное алгебраическое многообразие"
nodes: [al.09.06]
aliases: [Афінний алгебраїчний многовид, Affine algebraic variety, афінний многовид, координатне кільце, coordinate ring, теорема Гільберта про нулі, Nullstellensatz, ступінь трансцендентності, transcendence degree, лема Нетер про нормалізацію, Noether normalization, топологія Зариського, Zariski topology, незвідна компонента, irreducible component, вектор Лапласа — Рунге — Ленца]
---

# Affine variety — афінний алгебраїчний многовид

> [!def] Означення (Вінберг, гл. 9 §6)
> Множина розв'язків системи $f_1=\dots=f_m=0$ у $K^n$. Її алгебра функцій — $K[M]=K[x_1,\dots,x_n]/I(M)$.

## Що варто пам'ятати

| геометрія | алгебра |
|---|---|
| точка | гомоморфізм $A\to K$ |
| розв'язків немає ($K$ замкнене) | $1=\sum f_ig_i$ |
| $f=0$ на $M$ | $f^k\in I$ |
| $M$ незвідний | немає дільників нуля |
| $\dim M$ | $\operatorname{tr.deg}K[M]$ = ранг матриці Якобі (хар. 0) |
| загальна проєкція скінченна | лема Нетер |
| подвійна точка | нільпотент в $A$ |

## Де зустрічається

- Вінберг, [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5|§09.06]]: [[al.09.06 Finitely generated algebras and affine algebraic varieties#^task-kepler|орбіти Кеплера]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^task-hidden|прихований клас]].
- Код: `mathkit.core.affine_varieties`; Lean: `Atlas.Al0906`; mathlib: `MvPolynomial.zeroLocus`.

## Пов'язане

- [[Noetherian ring]] · [[Algebraic extension]] · [[Zero divisor]]
