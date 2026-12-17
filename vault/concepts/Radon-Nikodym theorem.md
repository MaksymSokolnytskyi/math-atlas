---
type: thm
uk: "Теорема Радона — Нікодима"
ru: "Теорема Лебега — Никодима"
fr: "Théorème de Lebesgue–Nikodym"
nodes: [an.04.05]
aliases: [Теорема Радона — Нікодима, теорема Лебега — Нікодима, щільність міри, похідна Радона — Нікодима, міра з базою, абсолютна неперервність мір, розклад Лебега]
---

# Radon–Nikodym theorem — теорема Радона — Нікодима

> [!thm] Формулювання (Шварц, теореми 52–54, 1°)
> $\mu,\nu\ge0$ — міри Радона на локально компактному, зліченному на нескінченності $X$. $\nu=p\mu$ для локально $\mu$-інтегровної $p\ge0$ (Шварц: «$\nu$ має базу $\mu$») ⇔ кожна борелівська $\mu$-нульова множина з компактним замиканням $\nu$-нульова ($\nu\ll\mu$). Щільність $p=d\nu/d\mu$ єдина $\mu$-м. с.

## Що варто пам'ятати

- **Ланцюгове правило** (теорема 51): $\int f\,d(p\mu)=\int fp\,d\mu$, $p(q\mu)=(pq)\mu$ — звідси запис $d(p\mu)=p\,d\mu$.
- **Розклад Лебега:** $\nu=\nu_1+\nu_2$, $\nu_1=\sup_n\inf(\nu,n\mu)\ll\mu$, $\nu_2\perp\mu$; сингулярна частина буває без атомів (міра Кантора).
- **ε–δ:** $\nu\ll\mu$ ⇔ на компактах $\mu(A)\le\delta\Rightarrow\|\nu(A)\|\le\varepsilon$.
- **Векторні щільності:** найменша абсолютна мажоранта $\vec p\mu$ — це $\|\vec p\|\mu$; $\|\vec p\mu\|$ як функціонал може бути строго менше за $\int\|\vec p\|d\mu$.
- $\delta\not\ll dx$: «$\delta(x)\,dx$» — не міра з щільністю.
- **Застосування в самій теорії:** незалежність $\int B(d\vec\mu,\vec f)$ від бази (54₂), $\int f\,d(\mu+\nu)=\int f\,d\mu+\int f\,d\nu$ (54₃) і опис $(L^p)'=L^{p'}$ (54₄) — усі через перехід до спільної бази і щільність.

## Де зустрічається

- Шварц, [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54|§04.05]] (с. 594–609): [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue|розклад Лебега]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-eps-delta|ε–δ]].
- Там само, частина 2 (с. 610–617): [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2|теорема 54₂]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-3|54₃]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4|54₄ — двоїстість $L^p$]].
- Побудова щільності спирається на [[Hahn decomposition]] мір $\nu-\frac k{2^n}\mu$.
- Застосування: вибірка за значущістю, KL-дивергенція, відношення правдоподібності, умовне сподівання, нормалізаційні потоки.
- mathlib: `Measure.withDensity`, `Measure.rnDeriv`, `withDensity_rnDeriv_eq`, `Measure.singularPart`, `lintegral_withDensity_eq_lintegral_mul`.

## Ідея доведення (Шварц)

Для кожного рівня $k/2^n$ розклад Гана міри $\nu-\frac k{2^n}\mu$ дає множину $X^+_{k,n}$, де $\nu\ge\frac k{2^n}\mu$. Сходинка $p_n=k/2^n$ на $X^+_{k,n}\setminus X^+_{k+1,n}$ задовольняє $p_n\mu\le\nu\le(p_n+2^{-n})\mu$, рівні узгоджені при $n\to n+1$, і $p=\lim p_n$. Умова $\nu\ll\mu$ потрібна лише для того, щоб викинути $\mu$-нульову множину, яка лежить в усіх $X^+_{k,n}$.

## Пов'язане

- [[Radon measure]] · [[Hahn decomposition]] · [[Lebesgue integral]] · [[Lp space]]
