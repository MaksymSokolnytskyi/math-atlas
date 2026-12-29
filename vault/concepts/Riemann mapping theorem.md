---
type: concept
uk: "Теорема Рімана про відображення"
ru: "Теорема Римана об отображении"
fr: "Théorème de l'application conforme"
nodes: [ca.04.11]
aliases: [теорема Рімана, conformal radius, конформний радіус, Schwarz–Pick lemma, лема Шварца — Піка, circle packing, пакування кіл]
---

# Riemann mapping theorem — теорема Рімана

> [!def] Твердження
> Кожна однозв'язна область, межа якої містить більше ніж одну точку, конформно ізоморфна кругу. Відображення єдине, якщо задати образ однієї точки й напрям у ній.

## Що варто пам'ятати

- Доведення варіаційне: шукана функція найбільше розтягує вибрану точку.
- Свободи — три дійсні параметри, група автоморфізмів круга.
- Конформний радіус $\frac1{|f'(a)|}$ лежить між радіусами вписаного й описаного кругів.
- Голоморфні відображення круга в себе стискають гіперболічну відстань (Шварц — Пік).
- Площина — виняток: теорема Ліувілля.

## Де зустрічається

- Шабат, [[ca.04.11 The Riemann mapping theorem#^thm-riemann|§04.11]].
- Задачі: [[ca.04.11 The Riemann mapping theorem#^task-line|лінія $50$ Ом]], [[ca.04.11 The Riemann mapping theorem#^task-bicycle|задньокермовий велосипед]], [[ca.04.11 The Riemann mapping theorem#^task-coins|карта з монет]], [[ca.04.11 The Riemann mapping theorem#^task-maps|дві карти кори]].
- Код: `mathkit.core.riemann_map`; Lean: `Atlas.Ca0411`.

## Пов'язане

- [[Maximum principle]] · [[Monodromy]] · [[Riemann surface]] · [[Runge theorem]]
