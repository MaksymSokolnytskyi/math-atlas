---
type: def
uk: "Симетрична алгебра; поляризація"
ru: "Симметрическая алгебра; поляризация"
fr: "Algèbre symétrique; polarisation"
nodes: [al.08.03]
aliases: [Симетрична алгебра, симетричний степінь, симетричний тензор, симетрування, поляризація, перманент]
---

# Symmetric algebra — симетрична алгебра

> [!def] Означення (Вінберг)
> $S(V)=\bigoplus_pS^p(V)$, де $S^p(V)$ має базис $e_{i_1}\vee\dots\vee e_{i_p}$, $i_1\le\dots\le i_p$. Це комутативна алгебра, ізоморфна $K[u_1,\dots,u_n]$. У mathlib — `SymmetricAlgebra K V`.

## Що варто пам'ятати

- $\dim S^p(V)=\binom{n+p-1}p$; $S(V^*)$ — многочлени на $V$.
- У характеристиці 0: $S^p(V)\cong ST^p(V)$ через $\operatorname{Sym}=\frac1{p!}\sum T^\sigma$.
- Поляризація: симетричні $p$-лінійні функції ↔ однорідні многочлени, $f(x)=\alpha(x,\dots,x)$.
- $\operatorname{tr}S^2\mathcal A=\frac12\big((\operatorname{tr}\mathcal A)^2+\operatorname{tr}\mathcal A^2\big)$.

## Де зустрічається

- Вінберг, [[al.08.03 The symmetric algebra#^def-symmetric-algebra|§08.03]]: [[al.08.03 The symmetric algebra#^prop-3|поляризація]], [[al.08.03 The symmetric algebra#^thm-50|перманент]].
- Шварц: [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization|лема про поляризацію]].
- Код: `mathkit.core.symmetric`; Lean: `Atlas.Al0803`.

## Пов'язане

- [[Tensor]] · [[Tensor product]] · [[Quadratic form]]
