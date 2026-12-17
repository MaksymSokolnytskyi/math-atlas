---
type: def
uk: "Широка збіжність мір"
ru: "Широкая сходимость мер"
fr: "Convergence vague"
nodes: [an.04.07]
aliases: [Широка збіжність мір, широка збіжність, vague convergence, weak convergence of measures, слабка збіжність мір, вузька збіжність, narrow convergence]
---

# Vague convergence of measures — широка збіжність мір

> [!def] Означення (Шварц)
> Міри Радона $\vec\mu_n$ на локально компактному $X$ **широко збігаються** до $\vec\mu$, якщо $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ для кожної неперервної $\varphi$ з компактним носієм — проста збіжність мір як функцій на $\mathscr C(X)$.

## Що варто пам'ятати

- Слабша за збіжність за нормою: $\delta_{(1/n)}\to\delta_{(0)}$ широко, але $\|\delta_{(1/n)}-\delta_{(0)}\|=2$.
- Передається на розривні функції, інтегровні за Ріманом відносно **граничної** міри (теореми 62–63): $\mu(\partial A)=0\Rightarrow\mu_n(A)\to\mu(A)$ (портманто).
- За Банахом — Штейнгаузом локальні норми $\|\mu_n\|_K$ обмежені, а збіжність рівномірна на компактах $\mathscr C_K(X)$.
- **Вузька збіжність** (Шварц: «узкая», *étroite*, *narrow*): для мір скінченної норми — з обмеженими неперервними тестовими функціями; для мір $\ge0$ це широка збіжність плюс $\|\mu_n\|\to\|\mu\|$ (теорема 71) — маса не тікає на нескінченність ($\delta_{(n)}\to0$ широко, але не вузько). Для ймовірнісних мір — збіжність за розподілом.
- Найважливіший приклад — наближення одиниці: $|k|^nf(kx)\,dx\to\delta$ (теорема 67), а за нормою $\|\mu_k-\delta\|_K\to2$.

## Де зустрічається

- Шварц, [[an.04.07 Narrow convergence of Radon measures#^def-narrow|§04.07]] (с. 630–645): [[an.04.07 Narrow convergence of Radon measures#^ex-1-4|приклади 1°–4°]], [[an.04.07 Narrow convergence of Radon measures#^thm-62|теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-63|критерій Лебега]], [[an.04.07 Narrow convergence of Radon measures#^cor-65|наслідки теореми Банаха — Штейнгауза]].
- Шварц, [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite|§04.07, частина 2]] (с. 645–657): [[an.04.07 Narrow convergence of Radon measures#^thm-66|рівномірність по компактному параметру]], [[an.04.07 Narrow convergence of Radon measures#^thm-67|збіжність до δ]], [[an.04.07 Narrow convergence of Radon measures#^thm-68|многочлени Ландау]], [[an.04.07 Narrow convergence of Radon measures#^thm-69|обмеженість норм]], [[an.04.07 Narrow convergence of Radon measures#^thm-71|вузька = широка + маси]], [[an.04.07 Narrow convergence of Radon measures#^thm-72|характеристичні функції]].
- Застосування: ЦГТ, емпіричні міри і $W_1$, квадратури (теорема Пойа), апроксимація одиниці, середнє поле.
- Код: `mathkit.core.narrow_convergence`.
- mathlib: `MeasureTheory.ProbabilityMeasure` (топологія слабкої збіжності), `ProbabilityMeasure.tendsto_iff_forall_integral_tendsto`, `ProbabilityMeasure.tendsto_measure_of_null_frontier_of_tendsto`.

## Пов'язане

- [[Radon measure]] · [[Banach-Steinhaus theorem]] · [[Pushforward measure]] · [[Riemann integral]] · [[Lebesgue integral]]
