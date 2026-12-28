---
type: concept
uk: "Сфера Рімана; замкнена комплексна площина"
ru: "Сфера Римана; замкнутая комплексная плоскость"
fr: "Sphère de Riemann; plan complexe achevé"
nodes: [ca.01.01]
aliases: [сфера Рімана, Riemann sphere, замкнена площина, extended complex plane, точка нескінченність, point at infinity, стереографічна проєкція, stereographic projection, сферична метрика, chordal metric, сфера Блоха, Bloch sphere]
---

# Riemann sphere — сфера Рімана

> [!def] Означення
> $\overline{\mathbb C}=\mathbb C\cup\{\infty\}$ з топологією сфери: стереографічна проєкція з полюса $N$ ототожнює $\mathbb C$ зі сферою без $N$, а $\infty$ — із самим $N$.

## Що варто пам'ятати

- Сферична метрика: $\rho(z,w)=\dfrac{|z-w|}{\sqrt{1+|z|^2}\sqrt{1+|w|^2}}=\sin\frac\theta2$, $\rho(z,\infty)=\dfrac1{\sqrt{1+|z|^2}}$.
- $\overline{\mathbb C}$ компактна. Околи $\infty$ — зовнішності кругів.
- $z\mapsto\frac1z$ — поворот сфери на $180°$, він міняє $0$ і $\infty$.
- На обмежених множинах $\rho$ і $|z-w|$ дають ту саму топологію.

## Де зустрічається

- Шабат, [[ca.01.01 The complex plane#^def-sphere|§01.01]]: [[ca.01.01 The complex plane#^thm-chordal|метрика]], [[ca.01.01 The complex plane#^thm-compact|компактність]].
- Як многовид із двох карт: [[de.05.33 Differentiable manifolds#^ex-sphere|§05.33]]; поле на ній: [[de.05.36 The indices of the singular points of a vector field#^thm-sphere|§05.36]].
- Кубіт (сфера Блоха), поляризація світла, пошук на поверхні Землі.
- Код: `mathkit.core.riemann_sphere`; Lean: `Atlas.Ca0101`.

## Пов'язане

- [[Compact space]] · [[Differentiable manifold]] · [[Projective space]] · [[Domain]]
