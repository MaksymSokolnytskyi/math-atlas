---
type: concept
uk: "Зовнішній диференціал"
ru: "Внешний дифференциал (кограница)"
fr: "Différentielle extérieure"
nodes: [an.06.04]
aliases: [Зовнішній диференціал, Exterior derivative, кограниця, coboundary, замкнена форма, closed form, точна форма, exact form, лема Пуанкаре, Poincaré lemma, ротор, curl, дивергенція, divergence, градієнт як форма, лапласіан в ортогональних координатах, векторний потенціал, калібрування, gauge]
---

# Exterior derivative — зовнішній диференціал

> [!def] Означення (Шварц, т. 2, гл. VI §4)
> $d\big(\sum\omega_J\,dx_J\big)=\sum d\omega_J\wedge dx_J$. Єдина лінійна операція з $d(u\wedge v)=du\wedge v+(-1)^pu\wedge dv$, $dd=0$ і звичайним $df$ на функціях.

## Що варто пам'ятати

- $dd=0$; $dH^*=H^*d$; від координат не залежить.
- $\operatorname{grad}$, $\operatorname{rot}$, $\operatorname{div}$ — $d$ на 0-, 1- і 2-формах у $\mathbb R^3$.
- $\operatorname{div}\vec v$ — відносна швидкість зміни об'єму; $\frac12\operatorname{rot}\vec v$ — кутова швидкість поплавця.
- $\Delta f=\frac1H\sum\partial_i\big(\frac H{h_i^2}\partial_if\big)$.
- Замкнена ⇒ точна — локально завжди, глобально — лише без дірок.
- $\omega=g\,df$ ⇒ $\omega\wedge d\omega=0$.
- Максвелл: $dF=0$, $F=dA$.

## Де зустрічається

- Шварц, [[an.06.04 Coboundary (exterior derivative)#^def-d|§06.04]]: [[an.06.04 Coboundary (exterior derivative)#^thm-19|лема Пуанкаре]], [[an.06.04 Coboundary (exterior derivative)#^task-maxwell|Максвелл]].
- Код: `mathkit.core.exterior_derivative`; Lean: `Atlas.An0604`; mathlib: `extDeriv`.

## Пов'язане

- [[Differential form]] · [[Exterior form]] · [[Orientation]]
