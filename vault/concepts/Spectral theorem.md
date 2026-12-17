---
type: thm
uk: "Спектральна теорема"
ru: "Теорема о приведении к главным осям"
fr: "Théorème spectral"
nodes: [al.06.03]
aliases: [Спектральна теорема, приведення до головних осей, головні осі, polar decomposition, полярний розклад]
---

# Spectral theorem — спектральна теорема

> [!thm] Формулювання
> Симетричний (самоспряжений) оператор у скінченновимірному евклідовому просторі має ортонормований базис з власних векторів. Рівносильно: для кожної симетричної матриці $A$ є ортогональна $Q$ з $Q^\top AQ=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$. Ермітів аналог: ермітові, косоермітові й унітарні оператори мають ортонормований власний базис з дійсними, уявними, одиничними за модулем власними значеннями.

## Де зустрічається

- Вінберг, [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1|§06.03, теорема 1]] (с. 249) — індукцією через [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1|$U^\perp$ інваріантний]] і дискримінант $(a-c)^2+4b^2\ge0$; [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-2|головні осі]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-2|відношення Релея]], наслідок — [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4|полярний розклад]] і SVD.
- Застосування: PCA, тензор інерції, гессіан, нормальні моди, квантові спостережувані.
- Код: `mathkit.core.linear_operators` (`jacobi_eigen`, `principal_axes`, `polar`, `svd_from_polar`).
- mathlib: `LinearMap.IsSymmetric.eigenvectorBasis`, `Matrix.IsHermitian.spectral_theorem`.

## Ідея доведення

Досить одного власного вектора: його ортогональне доповнення інваріантне, і далі індукція. Власний вектор дає або інваріантна площина (де $2\times2$ симетрична матриця має дійсні корені), або максимум $(\mathcal Ax,x)$ на одиничній сфері, або комплексифікація (ермітів оператор має дійсні власні значення).

## Пов'язане

- [[Eigenvector]] · [[Linear operator]] · [[Quadratic form]] · [[Euclidean space]] · [[Hermitian space]]
