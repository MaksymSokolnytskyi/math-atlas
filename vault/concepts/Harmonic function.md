---
type: concept
uk: "Гармонічна функція"
ru: "Гармоническая функция"
fr: "Fonction harmonique"
nodes: [ca.05.14, ca.01.02, ca.06.02, ca.08.08]
aliases: [гармонічна функція, harmonic functions, задача Діріхле, Dirichlet problem, ядро Пуассона, Poisson kernel, субгармонічна функція, subharmonic function, гармонічна міра, harmonic measure]
---

# Harmonic function — гармонічна функція

> [!def] Означення
> $\Delta u=0$. Рівносильно (для неперервних): $u$ у кожній точці дорівнює своєму середньому за малими колами. **Субгармонічна** — не більша за своє середнє.

## Що варто пам'ятати

- На площині локально $u=\operatorname{Re}f$; перешкода в цілому — лише обходи навколо дірок.
- Крайові значення визначають усе; у крузі — інтеграл Пуассона, додатна вага з одиничною сумою.
- Ця вага — ймовірність, що випадкове блукання вийде саме тут.
- Немає ям і горбів: нерухоме поле не втримує заряду (Ерншоу).
- Дрібні деталі гаснуть як $e^{-2\pi h/d}$; відновити їх назад — нестійка задача.
- $\ln|f|$ субгармонічна; супремум субгармонічних субгармонічний.

## Де зустрічається

- Шабат, [[ca.05.14 Harmonic and subharmonic functions#^thm-dirichlet|§05.14]]; потенціал течії — [[ca.01.02 Functions of a complex variable#^thm-potential|§01.02]]; тепло й тяга біля країв — [[ca.04.12 Boundary correspondence and the symmetry principle#^task-corner|§04.12]].
- Задачі: [[ca.05.14 Harmonic and subharmonic functions#^task-dendrites|голки в акумуляторі]], [[ca.05.14 Harmonic and subharmonic functions#^task-paste|безшовна вставка]], [[ca.05.14 Harmonic and subharmonic functions#^task-scalp|електроди]], [[ca.05.14 Harmonic and subharmonic functions#^task-labels|мітки на графі]].
- Код: `mathkit.core.harmonic`; Lean: `Atlas.Ca0514`.

## Пов'язане

- [[Maximum principle]] · [[Conformal map]] · [[Green function]] · [[Entire functions]] · [[Convex set]]
