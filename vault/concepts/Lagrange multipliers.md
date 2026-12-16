---
type: thm
uk: "Множники Лагранжа"
ru: "Множители Лагранжа"
fr: "Multiplicateurs de Lagrange"
nodes: [an.03.10]
aliases: [Множники Лагранжа, умовний екстремум, метод Лагранжа, лагранжиан]
---

# Lagrange multipliers — множники Лагранжа

> [!thm] Формулювання
> $f,g_1,\dots,g_m\in C^1(\Omega)$, $a$ — умовний екстремум $f$ на $\{g_i=0\}$, форми $g_i'(a)$ лінійно незалежні. Тоді існують єдині $\lambda_i$ з
> $$f'(a)=\sum_i\lambda_ig_i'(a).$$
> Безкоординатно: $f'(a)=\lambda\circ g'(a)$, $\lambda\in\vec G'$.

## Головне

- Геометрія: $f'(a)$ зникає на дотичному просторі $\bigcap\ker g_i'(a)$ многовиду в'язей; лінія рівня $f$ дотикається до в'язі.
- Незалежність $g_i'(a)$ суттєва (вістря $y^2=x^3$, в'язь з $g'=0$). Без неї — лише форма Фрітца Джона $\lambda_0f'=\sum\lambda_ig_i'$.
- Лише необхідна умова; межа (нерівності) — умови ККТ.
- Сенс: $\lambda_i=\partial f^*/\partial c_i$ — чутливість оптимуму до в'язі (тіньова ціна, $\beta=1/kT$).

## Де зустрічається

- Шварц, [[an.03.10 Constrained extrema|§03.10]] (теорема 34); застосування — нерівності Гельдера й Мінковського, найближча точка поверхні.
- Регуляризація (lasso/ridge), SVM і двоїстість, max-entropy і softmax, відношення Релея й PCA, механіка з в'язями, augmented Lagrangian у PINN.

## Пов'язане

- [[Differentiable manifold]] · [[Implicit function theorem]] · [[Cauchy-Schwarz inequality]]
