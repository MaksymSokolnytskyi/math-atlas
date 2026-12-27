---
type: concept
uk: "Експоненційне відображення"
ru: "Экспоненциальное отображение"
fr: "Application exponentielle"
nodes: [al.12.02]
aliases: [експоненційне відображення, однопараметрична підгрупа, one-parameter subgroup, логарифм матриці, matrix logarithm, матриця інтенсивностей, generator matrix, формула Родрігеса, Rodrigues formula]
---

# Exponential map — експоненційне відображення

> [!thm] Головне (Вінберг, §12.02)
> $\exp\colon T(G)\to G$ — дифеоморфізм біля нуля. Для гомоморфізму $f(\exp A)=\exp df(A)$.

## Що варто пам'ятати

- $\exp A=\lim g(\frac1n)^n$ для будь-якої кривої зі швидкістю $A$.
- $\det\exp A=e^{\operatorname{tr}A}$; кососиметрична ↦ ортогональна; ермітова ↦ $e^{-iHt}$ унітарна.
- Поворот: $E+\frac{\sin\theta}\theta X+\frac{1-\cos\theta}{\theta^2}X^2$.
- Не завжди на всю групу ($SL_2(\mathbb R)$, слід менший за $-2$); логарифм неоднозначний.

## Де зустрічається

- Вінберг, [[al.12.02 The exponential map#^thm-1|§12.02]]: [[al.12.02 The exponential map#^task-asteroid|астероїд]], [[al.12.02 The exponential map#^task-rating|рейтинги]], [[al.12.02 The exponential map#^task-tensors|тензори дифузії]], [[al.12.02 The exponential map#^task-blades|лопаті у відео]], [[al.12.02 The exponential map#^task-neutrino|нейтрино]].
- Код: `mathkit.core.exponential_map`; Lean: `Atlas.Al1202`.

## Пов'язане

- [[Matrix exponential]] · [[Lie group]]
