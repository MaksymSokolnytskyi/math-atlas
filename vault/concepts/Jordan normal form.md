---
type: thm
uk: "Жорданова нормальна форма"
ru: "Жорданова форма"
fr: "Forme normale de Jordan"
nodes: [al.06.04, al.06.05]
aliases: [Жорданова форма, жорданова клітка, кореневий підпростір, кореневий вектор, нільпотентний оператор, generalized eigenspace]
---

# Jordan normal form — жорданова нормальна форма

> [!thm] Формулювання
> Якщо характеристичний многочлен оператора $\mathcal A$ розкладається на лінійні множники (зокрема, завжди над $\mathbb C$), то існує базис, у якому матриця $\mathcal A$ клітинно-діагональна з клітинами $J(\lambda)=\lambda E+J(0)$ ($\lambda$ на діагоналі, 1 над нею). Набір клітин однозначний з точністю до порядку.

## Де зустрічається

- Вінберг, [[al.06.04 Jordan normal form#^thm-3|§06.04]] (с. 258–265): [[al.06.04 Jordan normal form#^def-root|кореневі вектори]], [[al.06.04 Jordan normal form#^thm-1|кореневий розклад]], [[al.06.04 Jordan normal form#^thm-2|циклічний розклад нільпотентного]], [[al.06.04 Jordan normal form#^gap-uniqueness|однозначність через ланцюжок ядер]].
- Вінберг, [[al.06.05 Functions of a linear operator#^thm-1|§06.05]]: мінімальний многочлен через жорданову форму, функції $f(\mathcal A)=p(\mathcal A)$.
- Застосування: $e^{tA}$ і розв'язки ОДР з $t^ke^{\lambda t}$, рекурентності з кратними коренями, класифікація матриць з точністю до подібності.
- Код: `mathkit.core.linear_operators` (`jordan_basis`, `jordan_structure`, `kernel_chain`).
- mathlib: `Module.End.maxGenEigenspace`, `Module.End.iSup_maxGenEigenspace_eq_top`, `Module.End.exists_isNilpotent_isSemisimple` (розклад Жордана — Шевальє).

## Ідея доведення

$V=\bigoplus V^{\lambda}$, $\dim V^\lambda$ = кратність; на $V^\lambda$ оператор $\mathcal A-\lambda\mathcal E$ нільпотентний і розкладається в пряму суму циклічних підпросторів (циклічний підпростір вектора максимальної висоти має інваріантне доповнення). Розміри клітин визначаються числами $\dim\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^k$.

## Пов'язане

- [[Eigenvector]] · [[Linear operator]] · [[Spectral theorem]] · [[Vector space]] · [[Minimal polynomial]] · [[Matrix exponential]]
