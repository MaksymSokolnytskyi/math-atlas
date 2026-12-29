---
type: concept
uk: "Точка розгалуження"
ru: "Точка ветвления"
fr: "Point de branchement"
nodes: [ca.03.08, ca.10.14]
aliases: [точка розгалуження, ряд Пюізо, Puiseux series, вітка, branch cut, розріз]
---

# Branch point — точка розгалуження

> [!def] Означення
> Ізольована особлива точка аналітичної функції, обхід якої змінює вітку. Порядок $n$ — найменша кількість обходів, що повертає вітку; якщо такої немає, точка логарифмічна.

## Що варто пам'ятати

- Біля точки порядку $n$ функція — ряд за степенями $(z-a)^{1/n}$ (*Puiseux*).
- На різних вітках одна точка може мати різний характер.
- Парна функція від $\sqrt z$ розгалуження не має: $\cos\sqrt z$, $\frac{\sin\sqrt z}{\sqrt z}$.
- Розріз з'єднує точки, сумарний обхід яких нічого не міняє.

## Де зустрічається

- Шабат, [[ca.03.08 The concept of an analytic function#^def-branch|§03.08]].
- Задачі: [[ca.03.08 The concept of an analytic function#^task-radar|радарна фаза]], [[ca.03.08 The concept of an analytic function#^task-critical|критична точка]], [[ca.03.08 The concept of an analytic function#^task-gap|вибір кореня]].
- Код: `mathkit.core.multivalued`; Lean: `Atlas.Ca0308`.

## Пов'язане

- [[Monodromy]] · [[Analytic continuation]] · [[Laurent series]]
