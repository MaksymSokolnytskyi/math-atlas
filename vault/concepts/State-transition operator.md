---
type: concept
uk: "Резольвента лінійного диференціального рівняння"
ru: "Резольвента линейного дифференциального уравнения"
fr: "Résolvante d'une équation différentielle linéaire"
nodes: [an.05.03]
aliases: [Резольвента, оператор еволюції, пропагатор, propagator, варіація сталих, variation of constants, принцип Дюамеля, Duhamel's formula, вронскіан, Wronskian, рівняння у варіаціях, variational equation, спряжене рівняння, adjoint method, монодромія]
---

# State-transition operator — резольвента лінійного рівняння

> [!def] Означення (Шварц, гл. V §3)
> Для $y'=A(x)y$ з неперервним $A$ резольвента $R(x,\xi)$ переводить значення кожного розв'язку в точці $\xi$ у його значення в точці $x$.

## Що варто пам'ятати

- $\partial_xR=A(x)R$, $\partial_\xi R=-RA(\xi)$, $R(\xi,\xi)=I$, $R(z,y)R(y,x)=R(z,x)$.
- Варіація сталих: $f(x)=R(x,x_0)y_0+\int_{x_0}^xR(x,\xi)B(\xi)d\xi$.
- $\det R(x,\xi)=\exp\int_\xi^x\operatorname{tr}A$. Але $R\ne\exp\int A$, якщо $A(x)$ не комутують.
- Похідна розв'язку нелінійного рівняння за параметром: $g'=L_yg+L_\lambda$. Назад у часі: $a'=-L_y^\top a$.
- Не плутати з резольвентою оператора $(A-\lambda I)^{-1}$ і з резольвентами Лагранжа.

## Де зустрічається

- Шварц, [[an.05.03 Linear differential equations#^def-resolvent|§05.03]]: [[an.05.03 Linear differential equations#^thm-15|варіація сталих]], [[an.05.03 Linear differential equations#^thm-15-2|залежність від параметра]], [[an.05.03 Linear differential equations#^prop-adjoint|спряжений метод]].
- Код: `mathkit.core.linear_ode`; Lean: `Atlas.An0503`.

## Пов'язане

- [[Picard-Lindelof theorem]] · [[Matrix exponential]] · [[Implicit function theorem]] · [[Ordinary differential equation]]
