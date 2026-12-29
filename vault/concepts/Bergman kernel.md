---
type: concept
uk: "Кернфункція (ядро Бергмана)"
ru: "Кернфункция"
fr: "Noyau de Bergman"
nodes: [ca.11.17]
aliases: [кернфункція, ядро Бергмана, відтворювальне ядро, reproducing kernel, RKHS, метрика Бергмана, Bergman metric, екстремальна функція]
---

# Bergman kernel — кернфункція

> [!def] Означення
> $K(z,\zeta)=\sum\varphi_\mu(z)\overline{\varphi_\mu(\zeta)}$ для повної ортонормальної системи квадратично інтегровних голоморфних функцій; від вибору системи не залежить. Те саме означення працює в будь-якому гільбертовому просторі функцій, де значення в точці неперервне.

## Що варто пам'ятати

- $1/K(a)$ — найменша $\|f\|^2$ за умови $f(a)=1$; $|f(a)|^2\le K(a)\|f\|^2$, і це точно.
- $f(z)=(f,K(\cdot,z))$: значення в точці — скалярний добуток.
- $\int K(z)\,dV$ — вимірність простору.
- $\partial\bar\partial\ln K$ — метрика, інваріантна при ізоморфізмах; у крузі — геометрія Лобачевського.
- Біля строго псевдоопуклої межі $K\sim d^{-(n+1)}$.

## Де зустрічається

- Шабат, [[ca.11.17 The invariant metric#^def-kernel|§11.17]].
- Задачі: [[ca.11.17 The invariant metric#^task-chip|чип на платі]], [[ca.11.17 The invariant metric#^task-plan|де вимірювати]], [[ca.11.17 The invariant metric#^task-recover|відновлення з гарантією]], [[ca.11.17 The invariant metric#^task-barrier|шлях усередині]]; детектор викидів — [[ca.08.07 Domains of holomorphy|§08.07]].
- Код: `mathkit.core.bergman_kernel`; Lean: `Atlas.Ca1117`.

## Пов'язане

- [[Hilbert space]] · [[Poincare disk]] · [[Metric space]]
