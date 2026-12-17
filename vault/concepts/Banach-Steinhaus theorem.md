---
type: thm
uk: "Теорема Банаха — Штейнгауза"
ru: "Теорема Банаха — Штейнгауза"
fr: "Théorème de Banach-Steinhaus"
nodes: [an.04.07]
aliases: [Теорема Банаха — Штейнгауза, принцип рівномірної обмеженості, uniform boundedness principle, теорема Бера, лема Бера, Baire category theorem]
---

# Banach-Steinhaus theorem — теорема Банаха — Штейнгауза

> [!thm] Формулювання
> Якщо неперервні лінійні $u_n\colon\vec E\to\vec F$ з **банахового** $\vec E$ збігаються просто до $u$, то $\sup_n\|u_n\|<\infty$, $u$ лінійна й неперервна, і $u_n\to u$ рівномірно на компактах $\vec E$. Ключ — **лема Бера**: у повному метричному просторі зліченний перетин відкритих щільних множин щільний.

## Де зустрічається

- Шварц, [[an.04.07 Narrow convergence of Radon measures#^thm-65|§04.07, теорема 65]] (с. 641–644), [[an.04.07 Narrow convergence of Radon measures#^lemma-baire|лема Бера]]; для мір — [[an.04.07 Narrow convergence of Radon measures#^cor-65|наслідки 1–2]].
- Застосування: теорема Пойа про квадратури, розбіжність рядів Фур'є неперервних функцій, неперервність границь операторів.
- mathlib: `banach_steinhaus`, `continuousLinearMapOfTendsto`, `dense_iInter_of_isOpen_nat`.

## Ідея доведення

$E=\bigcup_kF_k$, $F_k=\{x:\sup_n\|u_n(x)\|\le k\}$ замкнені. За Бером одна з них містить кулю $B(a,\rho)$, звідки $\|u_n\|\le2k/\rho$. Рівномірність на компакті — скінченна $\varepsilon/3M$-сітка.

## Пов'язане

- [[Banach space]] · [[Bounded linear operator]] · [[Vague convergence of measures]]
