---
type: concept
uk: "Замикання контуру"
ru: "Вычисление интегралов с помощью вычетов"
fr: "Calcul d'intégrales par résidus"
nodes: [an.07.05]
aliases: [Замикання контуру, contour closing, інтеграли лишками, лема Жордана, Jordan's lemma, keyhole contour, замкова щілина, формула доповнення, поворот Віка, Wick rotation, функція Гріна й полюси]
---

# Contour integration — замикання контуру

> [!def] Ідея (Шварц, VII, §5)
> Дійсний інтеграл доповнюють до замкненого контуру там, де функція мала. Лишається сума лишків.

## Що варто пам'ятати

- $\int\frac PQe^{i\alpha x}dx$: при $\alpha>0$ — полюси вгорі, при $\alpha<0$ — внизу зі знаком мінус. Дійсний простий полюс — половина.
- Полюс $a+ib$ дає $e^{ia x}e^{-b|x|}$: хвиля й згасання.
- $\int_0^\infty Rx^\alpha$: обхід розрізу, множник $1-e^{2\pi i\alpha}$; з логарифмом — для цілих $\alpha$.
- $\Gamma(z)\Gamma(1-z)=\pi/\sin\pi z$.
- Промінь можна повертати, поки функція мала на нескінченності.

## Де зустрічається

- Шварц, [[an.07.05 Definite integrals by residues#^thm-34|§07.05]]: [[an.07.05 Definite integrals by residues#^task-train|поїзд на рейці]], [[an.07.05 Definite integrals by residues#^task-hill|гірка Абеля]], [[an.07.05 Definite integrals by residues#^task-yukawa|потенціал Юкави]], [[an.07.05 Definite integrals by residues#^task-fireflies|модель Курамото]].
- Код: `mathkit.core.contours`; Lean: `Atlas.An0705`.

## Пов'язане

- [[Residue]] · [[Cauchy integral formula]]
