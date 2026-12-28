---
type: concept
uk: "Слід оператора"
ru: "След оператора"
fr: "Trace"
nodes: [de.03.16, al.06.02]
aliases: [слід, trace, формула Ліувілля, Liouville's formula, дивергенція]
---

# Trace — слід оператора

> [!def] Означення
> $\operatorname{tr}A=\sum a_{ii}=\sum\lambda_i$. Не залежить від базису; $\operatorname{tr}(AB)=\operatorname{tr}(BA)$.

## Що варто пам'ятати

- Слід — лінійна частина визначника: $\det(E+\varepsilon A)=1+\varepsilon\operatorname{tr}A+O(\varepsilon^2)$; у довільній точці $d\ln\det M=\operatorname{tr}(M^{-1}dM)$.
- $\det e^{A}=e^{\operatorname{tr}A}$: потік $\dot x=Ax$ множить об'єми на $e^{t\operatorname{tr}A}$. Для нелінійного поля роль сліду грає $\operatorname{div}v$.
- Від'ємний слід — стиск об'єму, але не стійкість.
- $\operatorname{tr}A^k=\sum\lambda_i^k$; для матриці суміжності це кількість замкнених шляхів.

## Де зустрічається

- Арнольд, [[de.03.16 The determinant of an exponential#^thm-main|§03.16]]: [[de.03.16 The determinant of an exponential#^cor-liouville|формула Ліувілля]], [[de.03.16 The determinant of an exponential#^task-rain|дощ]], [[de.03.16 The determinant of an exponential#^task-lorenz|аркуш Лоренца]], [[de.03.16 The determinant of an exponential#^task-triangles|трикутники графа]].
- Вінберг, [[al.06.02 Eigenvectors#^thm-minors|§06.02]]; Шварц, [[an.05.03 Linear differential equations#^thm-liouville|§05.03]].
- Код: `mathkit.core.volume_flow`; Lean: `Atlas.De0316`.

## Пов'язане

- [[Matrix exponential]] · [[Linear operator]]
