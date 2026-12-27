---
type: concept
uk: "Рівностепенева неперервність"
ru: "Равностепенная непрерывность"
fr: "Équicontinuité"
nodes: [an.07.06]
aliases: [Рівностепенева неперервність, теорема Асколі, теорема Арцела — Асколі, Arzelà–Ascoli theorem, теорема Монтеля, Montel's theorem, нормальна сім'я, normal family, ε-ентропія, metric entropy]
---

# Equicontinuity — рівностепенева неперервність

> [!def] Означення (Шварц, VII, §6)
> Сім'я функцій рівностепенево неперервна в точці, якщо один окіл годиться для всіх функцій одразу.

## Що варто пам'ятати

- Асколі: рівностепенева неперервність і обмеженість у кожній точці ⇔ відносна компактність (для рівномірної збіжності на компактах).
- На такій сім'ї збіжність на щільній множині вже рівномірна на компактах.
- Монтель: для голоморфних функцій досить обмеженості на компактах.
- Одна зайва похідна дає компактність.
- Без неї — $\sin nx$.

## Де зустрічається

- Шварц, [[an.07.06 Supplement Ascoli and Montel theorems#^thm-47|§07.06]]: [[an.07.06 Supplement Ascoli and Montel theorems#^task-bits|біти в кривій]], [[an.07.06 Supplement Ascoli and Montel theorems#^task-courant|стійкість схеми]], [[an.07.06 Supplement Ascoli and Montel theorems#^task-basins|метод Ньютона]], [[an.07.06 Supplement Ascoli and Montel theorems#^task-littlewood|корені з ±1]].
- Код: `mathkit.core.function_families`; Lean: `Atlas.An0706`.

## Пов'язане

- [[Uniform continuity]] · [[Compact space]] · [[Banach-Steinhaus theorem]]
