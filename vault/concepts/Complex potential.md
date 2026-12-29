---
type: def
uk: "Комплексний потенціал"
ru: "Комплексный потенциал"
fr: "potentiel complexe"
nodes: [ca.01.02, an.07.01]
aliases: [Комплексний потенціал, комплексний потенціал, complex potential, функція течії, stream function]
---

# Complex potential — комплексний потенціал

> [!def] Означення (Шабат, §2)
> Плоске поле $V$ без вихорів і джерел має голоморфну $f=\varphi+i\psi$ з $V=\operatorname{grad}\varphi=\overline{f'}$. $\varphi$ — потенціал, $\psi$ — функція течії.

## Що варто пам'ятати

- Рідина тече вздовж $\psi=\mathrm{const}$; межа перешкоди — теж така лінія.
- Точки застою — нулі $f'$.
- Локально потенціал є завжди. Навколо дірки він може бути многозначним: $\frac{i\Gamma}{2\pi}\log z$ — вихор, $\frac Q{2\pi}\log z$ — джерело.
- Конформна заміна змінних переносить течію в іншу область.

## Де зустрічається

- Шабат, [[ca.01.02 Functions of a complex variable#^thm-potential|§01.02]]: [[ca.01.02 Functions of a complex variable#^ex-wall|стінка]], [[ca.01.02 Functions of a complex variable#^task-seepage|фільтрація]], [[ca.01.02 Functions of a complex variable#^task-magnet|магніт]].
- Шварц, [[an.07.01 Real vs complex differentiability#^task-wing|§07.01, крило]].
- Код: `mathkit.core.conformal`, `mathkit.core.complex_diff.Wing`.

## Пов'язане

- [[Conformal map]] · [[Wirtinger derivatives]] · [[Differential form]]
