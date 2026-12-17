---
type: def
uk: "Широка збіжність мір"
ru: "Широкая сходимость мер"
fr: "Convergence vague"
nodes: [an.04.07]
aliases: [Широка збіжність мір, широка збіжність, vague convergence, weak convergence of measures, слабка збіжність мір]
---

# Vague convergence of measures — широка збіжність мір

> [!def] Означення (Шварц)
> Міри Радона $\vec\mu_n$ на локально компактному $X$ **широко збігаються** до $\vec\mu$, якщо $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ для кожної неперервної $\varphi$ з компактним носієм — проста збіжність мір як функцій на $\mathscr C(X)$.

## Що варто пам'ятати

- Слабша за збіжність за нормою: $\delta_{(1/n)}\to\delta_{(0)}$ широко, але $\|\delta_{(1/n)}-\delta_{(0)}\|=2$.
- Передається на розривні функції, інтегровні за Ріманом відносно **граничної** міри (теореми 62–63): $\mu(\partial A)=0\Rightarrow\mu_n(A)\to\mu(A)$ (портманто).
- За Банахом — Штейнгаузом локальні норми $\|\mu_n\|_K$ обмежені, а збіжність рівномірна на компактах $\mathscr C_K(X)$.
- Для ймовірнісних мір на $\mathbb R^d$ — збіжність за розподілом (з обмеженими неперервними тестовими функціями — «вузька»).

## Де зустрічається

- Шварц, [[an.04.07 Narrow convergence of Radon measures#^def-narrow|§04.07]] (с. 630–645): [[an.04.07 Narrow convergence of Radon measures#^ex-1-4|приклади 1°–4°]], [[an.04.07 Narrow convergence of Radon measures#^thm-62|теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-63|критерій Лебега]], [[an.04.07 Narrow convergence of Radon measures#^cor-65|наслідки теореми Банаха — Штейнгауза]].
- Застосування: ЦГТ, емпіричні міри і $W_1$, квадратури (теорема Пойа), апроксимація одиниці, середнє поле.
- Код: `mathkit.core.narrow_convergence`.
- mathlib: `MeasureTheory.ProbabilityMeasure` (топологія слабкої збіжності), `ProbabilityMeasure.tendsto_iff_forall_integral_tendsto`, `ProbabilityMeasure.tendsto_measure_of_null_frontier_of_tendsto`.

## Пов'язане

- [[Radon measure]] · [[Banach-Steinhaus theorem]] · [[Pushforward measure]] · [[Riemann integral]] · [[Lebesgue integral]]
