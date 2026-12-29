---
type: concept
uk: "Аналітичне продовження"
ru: "Аналитическое продолжение"
fr: "Prolongement analytique"
nodes: [ca.03.07]
aliases: [аналітичне продовження, елемент, analytic element, область голоморфності, domain of holomorphy, багатозначна функція, multivalued function]
---

# Analytic continuation — аналітичне продовження

> [!def] Означення
> Голоморфна функція на ширшій області, що збігається з даною на початковій. Вздовж шляху — рухомий круг збіжності; елемент — пара (область, функція).

## Що варто пам'ятати

- Продовження єдине, доки область не налягає на себе; потім можливі інші значення.
- Радіус круга — відстань до найближчої особливої точки, $|R_a-R_b|\le|a-b|$.
- Гомотопія не міняє результату, якщо продовжувати можна вздовж *усіх* проміжних шляхів.
- Числами продовжувати не можна: похибка росте експоненційно. Продовжують структуру — формулу, дріб, рівняння.
- Метод Коші: відняти від підінтегральної функції перші члени, проінтегрувати їх явно.

## Де зустрічається

- Шабат, [[ca.03.07 The concept of analytic continuation#^thm-homotopy|§03.07]].
- Задачі: [[ca.03.07 The concept of analytic continuation#^task-cavity|порожнина під дорогою]], [[ca.03.07 The concept of analytic continuation#^task-composite|композит]], [[ca.03.07 The concept of analytic continuation#^task-heat|половина похідної]], [[ca.03.07 The concept of analytic continuation#^task-casimir|сила Казимира]].
- Код: `mathkit.core.continuation`; Lean: `Atlas.Ca0307`.

## Пов'язане

- [[Gamma function]] · [[Power series]] · [[Laurent series]]
