---
type: def
uk: "Експонента оператора (матриці)"
ru: "Экспонента оператора"
fr: "Exponentielle de matrice"
nodes: [al.06.05, an.05.04, de.03.14, de.03.15]
aliases: [Експонента оператора, матрична експонента, exp матриці, однопараметрична група, matrix exponential]
---

# Matrix exponential — експонента оператора

> [!def] Означення
> $e^{\mathcal A}=\sum_{k\ge0}\mathcal A^k/k!$ — ряд абсолютно збігається для будь-якого оператора скінченновимірного (і взагалі банахового) простору. $\mathcal G(t)=e^{t\mathcal A}$ — однопараметрична група з $\mathcal G'(t)=\mathcal A\mathcal G(t)$, тож $x(t)=e^{tA}x_0$ розв'язує $x'=Ax$, $x(0)=x_0$.

## Що варто пам'ятати

- $e^{\mathcal A+\mathcal B}=e^{\mathcal A}e^{\mathcal B}$ лише для комутуючих; інакше дефект $\approx\frac{t^2}2[\mathcal A,\mathcal B]$ (Бейкер — Кемпбелл — Гаусдорф).
- Обчислення: $e^{tA}=p(A)$, де $p$ інтерполює $e^{tu}$ з похідними на спектрі; жорданова клітина дає множники $t^je^{\lambda t}$. Чисельно — масштабування і квадратування (ряд має «горб» при великій нормі).
- $\det e^A=e^{\operatorname{tr}A}$; $e^{t\mathcal D}$ — зсув (Тейлор); $e^{t\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)}$ — поворот.

## Де зустрічається

- Вінберг, [[al.06.05 Functions of a linear operator#^thm-4|§06.05]] (с. 273–276): [[al.06.05 Functions of a linear operator#^thm-4|теорема 4]], [[al.06.05 Functions of a linear operator#^thm-5|теорема 5]], приклади 7–9.
- Вінберг, [[al.06.04 Jordan normal form#^task-exp|§06.04, задача 4]]: $e^{tJ(\lambda)}$.
- Шварц, [[an.05.04 Linear equations with constant coefficients#^thm-16|§05.04, теорема 16]] (т. 2, с. 58–61): банахів випадок і резольвента $R(x,\xi)=e^{(x-\xi)A}$.
- Арнольд, [[de.03.14 The exponential function#^def-exp|§03.14]] (с. 160–166): ряд, [[de.03.14 The exponential function#^thm-norm|норма]], експонента похідної як зсув.
- Арнольд, [[de.03.15 Properties of the exponential#^thm-second|§03.15]] (с. 167–172): $e^A=\lim\left(E+\frac Am\right)^m$, [[de.03.15 Properties of the exponential#^thm-one-parameter|усі однопараметричні групи]], [[de.03.15 Properties of the exponential#^thm-chernoff|будь-який крок першого порядку]].
- Застосування: лінійні ОДР і керування, ланцюги Маркова з неперервним часом, квантова еволюція, групи Лі ($SO(3)$), дискретизація state-space моделей (S4/Mamba).
- Код: `mathkit.core.matrix_functions`.
- mathlib: `NormedSpace.exp`, `NormedSpace.exp_add_of_commute`, `hasDerivAt_exp_smul_const`, `Matrix.exp_diagonal`, `Matrix.exp_conj`. Формули $\det e^A=e^{\operatorname{tr}A}$ там поки немає.

## Пов'язане

- [[Jordan normal form]] · [[Minimal polynomial]] · [[Linear operator]] · [[Norm]]
