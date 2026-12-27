---
type: concept
uk: "Диференціальна форма"
ru: "Дифференциальная форма"
fr: "Forme différentielle"
nodes: [an.06.03]
aliases: [Диференціальна форма, Differential form, прообраз форми, pullback, диференціал функції, форма кута, форма об'єму в координатах, поле ковекторів]
---

# Differential form — диференціальна форма

> [!def] Означення (Шварц, т. 2, гл. VI §3)
> Поле $p$-ковекторів: кожній точці $x\in\Omega$ відповідає антисиметричне $p$-лінійне відображення $\omega(x)$.

## Що варто пам'ятати

- $\omega=\sum\omega_J\,dx_J$; $dx_i$ — диференціал $i$-ї координати.
- Прообраз: $(H^*\omega)(x)(X,\dots)=\omega(H(x))(H'(x)X,\dots)$. На практиці — «підстав і перемнож».
- $H^*(u\wedge v)=H^*u\wedge H^*v$, $H^*df=d(f\circ H)$, $(K\circ H)^*=H^*K^*$.
- $dx\wedge dy=r\,dr\wedge d\varphi$; $dx\wedge dy\wedge dz=r^2\sin\theta\,dr\wedge d\theta\wedge d\varphi$.
- Робота — 1-форма, потік — 2-форма, густина — 3-форма.
- Не кожна 1-форма — диференціал: форма кута, $\delta Q$.

## Де зустрічається

- Шварц, [[an.06.03 Differential forms on an affine space#^def-differential-form|§06.03]]: [[an.06.03 Differential forms on an affine space#^thm-14|прообраз]], [[an.06.03 Differential forms on an affine space#^thm-fields|форми й поля]].
- Код: `mathkit.core.differential_forms`; Lean: `Atlas.An0603`; mathlib: `extDeriv`, `ContinuousAlternatingMap`.

## Пов'язане

- [[Exterior derivative]] · [[Exterior form]] · [[Orientation]]
