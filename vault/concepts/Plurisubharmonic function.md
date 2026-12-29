---
type: concept
uk: "Плюрисубгармонічна функція"
ru: "Плюрисубгармоническая функция"
fr: "Fonction plurisousharmonique"
nodes: [ca.08.08]
aliases: [плюрисубгармонічна функція, plurisubharmonic functions, psh, форма Леві, Levi form, псевдоопуклість, pseudoconvexity, псевдоопукла область, pseudoconvex domain, принцип неперервності, continuity principle]
---

# Plurisubharmonic function — плюрисубгармонічна функція

> [!def] Означення
> Напівнеперервна зверху, на кожній комплексній прямій субгармонічна. Для гладкої: *форма Леві* $\sum\frac{\partial^2\varphi}{\partial z_\mu\partial\bar z_\nu}\omega_\mu\bar\omega_\nu\ge0$. Область **псевдоопукла**, якщо $-\ln(\text{відстань до межі})$ така.

## Що варто пам'ятати

- Комплексний двійник опуклості: відрізок ↔ коло, лінійна ↔ гармонічна, гессіан ↔ форма Леві.
- $\ln|f|$ для голоморфної $f$; сума, максимум, спадна границя — теж.
- Максимум на межі, а в полікрузі — на торі: з $2n$ вимірів лишається $n$.
- Не залежить від вибору голоморфних координат, на відміну від опуклості.
- Псевдоопукла = область голоморфності (Ока).
- У критичній точці щонайменше половина напрямків веде вгору.

## Де зустрічається

- Шабат, [[ca.08.08 Pseudoconvexity#^def-psh|§08.08]]; прообраз — [[ca.05.14 Harmonic and subharmonic functions#^def-subharmonic|§05.14]].
- Задачі: [[ca.08.08 Pseudoconvexity#^task-delays|усі затримки відразу]], [[ca.08.08 Pseudoconvexity#^task-speed|найкоротша квантова операція]], [[ca.08.08 Pseudoconvexity#^task-forecast|межа прогнозу]], [[ca.08.08 Pseudoconvexity#^task-saddles|сідла]].
- Код: `mathkit.core.pseudoconvexity`; Lean: `Atlas.Ca0808`.

## Пов'язане

- [[Harmonic function]] · [[Convex set]] · [[Maximum principle]] · [[Hartogs theorem]] · [[Projective space]]
