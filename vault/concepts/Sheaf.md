---
type: concept
uk: "Пучок"
ru: "Пучок"
fr: "Faisceau"
nodes: [ca.09.11]
aliases: [пучок, sheaves, передпучок, presheaf, стебло, stalk, росток, germ, когомології Чеха, Čech cohomology, коцикл, cocycle, коланцюг, cochain, точна послідовність, exact sequence, проблема Кузена, Cousin problem]
---

# Sheaf — пучок

> [!def] Означення
> Простір $\mathscr S$ з локальним гомеоморфізмом $\sigma:\mathscr S\to X$ і груповою (кільцевою) структурою в кожному *стеблі* $\sigma^{-1}(P)$; дії неперервні. **Перерізи** — неперервні обернені до $\sigma$. **Когомології** $H^p=\ker\delta/\operatorname{im}\delta$ рахують перешкоди для склеювання.

## Що варто пам'ятати

- Локальні дані плюс звуження — передпучок; локалізація робить із нього пучок.
- $H^0$ — глобальні перерізи, $H^1$ — «злагоджено на перетинах, але не різниця».
- Коротка точна послідовність пучків дає довгу для когомологій.
- Пучок гладких функцій не має когомологій (розбиття одиниці), пучок $\mathbb Z$ рахує дірки.
- Збіг у точці не означає збігу всюди, якщо пучок не гаусдорфовий.

## Де зустрічається

- Шабат, [[ca.09.11 Methods of sheaf theory#^def-sheaf|§09.11]]; перша поява коциклу — [[ca.09.10 Meromorphic functions#^def-cousin|§09.10]].
- Задачі: [[ca.09.11 Methods of sheaf theory#^task-impossible|неможливий трикутник]], [[ca.09.11 Methods of sheaf theory#^task-phase|землетрус на радарі]], [[ca.09.11 Methods of sheaf theory#^task-hole|дірка в мережі]], [[ca.09.11 Methods of sheaf theory#^task-count|підрахунок без ідентифікаторів]], [[ca.09.10 Meromorphic functions#^task-clocks|годинник, що бреше]].
- Код: `mathkit.core.sheaves`, `mathkit.core.cousin`; Lean: `Atlas.Ca0911`.

## Пов'язане

- [[Homology]] · [[Partition of unity]] · [[Riemann surface]] · [[Topological space]] · [[Residue]]
