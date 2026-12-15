---
type: def
uk: "Ін'єкція, сюр'єкція, бієкція"
ru: "Инъекция, сюръекция, биекция"
fr: "Injection, surjection, bijection"
nodes: [an.01.02]
aliases: [Ін'єкція, Сюр'єкція, Бієкція]
---

# Injection, surjection, bijection

> [!def] Означення
> Кількість прообразів кожного $y\in F$: **щонайбільше один** — ін'єкція; **щонайменше один** — сюр'єкція; **рівно один** — бієкція (тоді є $f^{-1}$).

## Характеризації (див. [[an.01.02 Maps. Functions|§01.02]])

| | через образ/прообраз | через обернені |
|---|---|---|
| ін'єкція | $f(A\cap B)=f(A)\cap f(B)$ ∀A,B; $f^{-1}(f(A))=A$ ∀A | є ліве обернене ($E\ne\emptyset$) |
| сюр'єкція | $f(f^{-1}(B))=B$ ∀B | є праве обернене (аксіома вибору) |
| бієкція | обидва | $g\circ f=I_E$, $f\circ g=I_F$ |

## Пов'язане

- [[Map]] · [[Left and right inverses]] · [[Image and preimage]] · ML: normalizing flows (бієкції), ReLU (не ін'єкція).
- Потужність: [[an.01.05 Cardinality. Countable sets#^def-equipotent|рівнопотужність]] — бієкція; дві ін'єкції дають бієкцію ([[Cantor-Bernstein theorem]]); сюр'єкція не збільшує потужність. Див. [[Cardinality]].
