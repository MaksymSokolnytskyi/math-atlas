---
type: concept
uk: "Проста група"
ru: "Простая группа"
nodes: [al.10.05]
aliases: [Проста група, simple group, композиційний ряд, composition series, теорема Жордана — Гьольдера, Jordan–Hölder, спорадична група, M12]
---

# Simple group — проста група

> [!def] Означення (Вінберг, гл. 10 §5)
> Нетривіальна група без нормальних підгруп, крім $\{e\}$ і самої себе.

## Що варто пам'ятати

- Кожен гомоморфізм із простої групи або вкладення, або сталий.
- Скінченна група розпадається на прості фактори; набір однозначний (Жордан — Гьольдер), але групи не визначає.
- Розв'язна ⇔ усі фактори — $\mathbb Z_p$. Найменша неабелева проста — $A_5$, порядок $60$; далі $168$, $360$.
- $A_n$ проста при $n\ge5$; $\mathrm{SO}_3$ проста; $\mathrm{SO}_n$ з парним $n$ містить $-E$.
- Прийом: $\sigma\in N$ ⇒ $g\sigma g^{-1}\sigma^{-1}\in N$, і майже все скорочується.
- Швидка перевірка: сума розмірів класів з одиницею має ділити $|G|$.

## Де зустрічається

- Вінберг, [[al.10.05 Simple groups#^def-simple|§10.05]]: [[al.10.05 Simple groups#^task-shuffles|тасування і $M_{12}$]], [[al.10.05 Simple groups#^task-hamming|код Геммінга]], [[al.10.05 Simple groups#^task-gates|вентилі]], [[al.10.05 Simple groups#^task-echo|спінова луна]].
- Код: `mathkit.core.simple_groups`; Lean: `Atlas.Al1005`; mathlib: `IsSimpleGroup`.

## Пов'язане

- [[Commutator subgroup]] · [[Sylow subgroup]] · [[Group action]] · [[Group homomorphism]]
