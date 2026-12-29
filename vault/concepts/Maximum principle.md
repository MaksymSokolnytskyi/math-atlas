---
type: concept
uk: "Принцип максимуму"
ru: "Принцип максимума"
fr: "Principe du maximum"
nodes: [an.07.03, ca.04.10, ca.05.14]
aliases: [Принцип максимуму, maximum modulus principle, властивість середнього, mean value property, нерівності Коші, Cauchy inequalities, теорема Ліувілля, Liouville theorem, лема Шварца, Schwarz lemma]
---

# Maximum principle — принцип максимуму

> [!def] Твердження (Шварц, гл. VII §3)
> Голоморфна функція дорівнює своєму середньому на колі. Тому $|f|$ не має локального максимуму всередині області, якщо $f$ не стала, а на обмеженій області
> $$\sup_\Omega|f|=\sup_{\partial\Omega}|f| .$$
> Те саме справджується для гармонічних функцій, причому й для мінімуму.

## Що варто пам'ятати

- Мінімум $|f|$ усередині можливий лише в нулі функції. Звідси корені многочленів.
- Значення обмежують похідні: $|f^{(n)}(a)|\le n!\,M/\rho^n$. При $\rho\to\infty$ — теорема Ліувілля.
- Радіус збіжності ряду Тейлора — відстань до найближчої комплексної особливості.
- На необмеженій області потрібна умова на нескінченності: $e^z$ у півплощині.
- Локально рівномірна границя голоморфних голоморфна, похідні теж збігаються.

## Де зустрічається

- Шварц, [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary|§07.03]]: [[an.07.03 Consequences of Cauchy's second integral formula#^task-kepler|рівняння Кеплера]], [[an.07.03 Consequences of Cauchy's second integral formula#^task-derivatives|старші похідні]], [[an.07.03 Consequences of Cauchy's second integral formula#^task-stick|балансування]], [[an.07.03 Consequences of Cauchy's second integral formula#^task-powers|степені матриці]].
- Шабат, [[ca.04.10 Geometric principles#^thm-maximum|§04.10]]: лема Шварца й [[ca.04.10 Geometric principles#^task-rounding|похибка фільтра з округленими коефіцієнтами]], [[ca.04.10 Geometric principles#^task-forecast|прогноз за краєм даних]].
- Код: `mathkit.core.analytic`; Lean: `Atlas.An0703`.

## Пов'язане

- [[Harmonic function]] · [[Cauchy integral formula]] · [[Wirtinger derivatives]]
