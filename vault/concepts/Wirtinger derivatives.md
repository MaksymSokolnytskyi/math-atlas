---
type: concept
uk: "Похідні за z і z̄"
ru: "Производные по z и z̄"
nodes: [an.07.01, ca.01.02]
aliases: [Похідні Віртінгера, Wirtinger derivatives, Cauchy–Riemann equations, умови Коші — Рімана, комплексна диференційовність, complex differentiability, спряжена гармонічна функція, harmonic conjugate]
---

# Wirtinger derivatives — похідні за $z$ і $\bar z$; умови Коші — Рімана

> [!def] Означення (Шварц, гл. VII §1)
> $\dfrac{\partial f}{\partial z}=\dfrac12(f_x-if_y)$, $\dfrac{\partial f}{\partial\bar z}=\dfrac12(f_x+if_y)$; $df=\dfrac{\partial f}{\partial z}dz+\dfrac{\partial f}{\partial\bar z}d\bar z$. Умови Коші — Рімана: $\dfrac{\partial f}{\partial\bar z}=0$.

## Що варто пам'ятати

- $\mathbb C$-диференційовна = $\mathbb R$-диференційовна + похідна $\mathbb C$-лінійна. Геометрично: кружечок у кружечок.
- $\mathbb R$-лінійне відображення площини: $\alpha z+\beta\bar z$, півосі $|\alpha|\pm|\beta|$, $\det=|\alpha|^2-|\beta|^2$.
- $\Delta=4\,\partial_z\partial_{\bar z}$, тому голоморфні функції гармонічні.
- Спряжена гармонічна існує на однозв'язній області; $\ln|z|\leftrightarrow\arg z$ — чому ця умова потрібна.
- Дійсну функцію втрат від комплексних параметрів спускають уздовж $\partial L/\partial\bar z$.

## Де зустрічається

- Шварц, [[an.07.01 Real vs complex differentiability#^def-wirtinger|§07.01]]: [[an.07.01 Real vs complex differentiability#^task-wing|крило]], [[an.07.01 Real vs complex differentiability#^task-landau|рівень Ландау]], [[an.07.01 Real vs complex differentiability#^task-retrieval|відновлення фази]], [[an.07.01 Real vs complex differentiability#^task-maps|карти]].
- Шабат, [[ca.01.02 Functions of a complex variable#^def-differentiable|§01.02]]: [[ca.01.02 Functions of a complex variable#^thm-hodograph|коло похідних за напрямком]].
- Код: `mathkit.core.complex_diff`; Lean: `Atlas.An0701`.

## Пов'язане

- [[Conformal map]] · [[Complex potential]] · [[Exterior derivative]] · [[Differential form]] · [[Index and topological degree]]
