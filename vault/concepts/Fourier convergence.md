---
type: concept
uk: "Збіжність ряду Фур'є"
ru: "Сходимость ряда Фурье"
fr: "Convergence des séries de Fourier"
nodes: [an.08.01]
aliases: ["Збіжність ряду Фур'є", ядро Діріхле, Dirichlet kernel, теорема Рімана — Лебега, Riemann–Lebesgue lemma, принцип локалізації, стала Лебега, Lebesgue constant, витік спектра, spectral leakage]
---

# Fourier convergence — збіжність ряду Фур'є

> [!thm] Головне (Шварц, додаток)
> У точці, де функція гельдерова або має обмежену варіацію, симетричні часткові суми збігаються до середнього лівої та правої границь.

## Що варто пам'ятати

- $S_N$ — інтеграл проти ядра Діріхле $\frac{\sin(N+\frac12)\omega t}{\sin\frac{\omega t}2}$.
- $c_k\to0$ завжди; $m$ похідних дають $|k|^{-m}$, стрибок — $\frac1k$, кут — $\frac1{k^2}$.
- Збіжність у точці залежить лише від функції поблизу.
- Неперервності замало: норми ядер ростуть як $\frac4{\pi^2}\ln N$.
- $\int_0^\infty\frac{\sin x}xdx=\frac\pi2$.

## Де зустрічається

- Шварц, [[an.08.01 Pointwise and uniform convergence of Fourier series and integrals#^thm-3|додаток]]: [[an.08.01 Pointwise and uniform convergence of Fourier series and integrals#^task-spikes|промені зірок]], [[an.08.01 Pointwise and uniform convergence of Fourier series and integrals#^task-string|струна]], [[an.08.01 Pointwise and uniform convergence of Fourier series and integrals#^task-tone|тихий тон]], [[an.08.01 Pointwise and uniform convergence of Fourier series and integrals#^task-lebesgue|сталі Лебега]].
- Код: `mathkit.core.fourier_convergence`; Lean: `Atlas.An0801`.

## Пов'язане

- [[Equicontinuity]] · [[Banach-Steinhaus theorem]]
