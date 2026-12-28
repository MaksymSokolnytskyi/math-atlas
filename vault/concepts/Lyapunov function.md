---
type: concept
uk: "Функція Ляпунова"
ru: "Функция Ляпунова"
fr: "Fonction de Liapounov"
nodes: [de.03.22]
aliases: [функція Ляпунова, Lyapunov function, рівняння Ляпунова, Lyapunov equation]
---

# Lyapunov function — функція Ляпунова

> [!def] Означення
> Додатна біля рівноваги функція $r^2$, що монотонно змінюється вздовж траєкторій: $L_vr^2<0$ (стійкість) або $L_vr^2>0$ (відштовхування). Для лінійної системи — квадратична форма $x^TPx$ з $A^TP+PA=\mp Q$, $Q>0$.

## Що варто пам'ятати

- Для $\dot x=Ax$ з $\operatorname{Re}\lambda<0$ така форма завжди є; $P=\int_0^\infty e^{tA^T}Qe^{tA}dt$.
- Звичайна довжина $|x|^2$ годиться не завжди: еліпсоїд треба підібрати.
- Відношення осей еліпсоїда обмежує тимчасове підсилення збурень.
- Оператор $P\mapsto A^TP+PA$ має власні числа $\lambda_i+\lambda_j$.

## Де зустрічається

- Арнольд, [[de.03.22 The topological classification of singular points#^thm-lyapunov|§03.22]]: [[de.03.22 The topological classification of singular points#^thm-equation|рівняння Ляпунова]], [[de.03.22 The topological classification of singular points#^task-pipe|течія в трубі]].
- Енергія маятника з тертям — [[de.03.20 The complexification of a real linear equation#^ex-nonlinear|§03.20]].
- Код: `mathkit.core.topological_type`; Lean: `Atlas.De0322`.

## Пов'язане

- [[Quadratic form]] · [[Matrix exponential]] · [[First integral]] · [[Homeomorphism]]
