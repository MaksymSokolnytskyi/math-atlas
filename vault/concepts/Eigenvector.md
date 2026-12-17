---
type: def
uk: "Власний вектор"
ru: "Собственный вектор"
fr: "Vecteur propre"
nodes: [al.06.02]
aliases: [Власний вектор, власне значення, характеристичний многочлен, власний підпростір, діагоналізовність, eigenvalue]
---

# Eigenvector — власний вектор

> [!def] Означення (Вінберг)
> Ненульовий $e$ з $\mathcal Ae=\lambda e$; $\lambda$ — власне значення. Власні значення — корені характеристичного многочлена $f_{\mathcal A}(t)=\det(t\mathcal E-\mathcal A)$; власний підпростір $V_\lambda=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)$.

## Що варто пам'ятати

- Коефіцієнти $f_{\mathcal A}$ — суми головних мінорів зі знаками; $\operatorname{tr}A=\sum\lambda_i$, $\det A=\prod\lambda_i$.
- Над $\mathbb C$ власний вектор є завжди; над $\mathbb R$ пара $\lambda\pm i\mu$ дає інваріантну площину з матрицею $\begin{pmatrix}\lambda&\mu\\-\mu&\lambda\end{pmatrix}$.
- Власні підпростори для різних $\lambda$ незалежні; $\dim V_\lambda\le$ кратність кореня.
- Діагоналізовність ⇔ $f_{\mathcal A}$ розкладається на лінійні множники і $\dim V_\lambda=$ кратність для кожного $\lambda$.

## Де зустрічається

- Вінберг, [[al.06.02 Eigenvectors#^def-eigen|§06.02]] (с. 240–246): [[al.06.02 Eigenvectors#^thm-1|теорема 1]], [[al.06.02 Eigenvectors#^prop-1|комплексифікація]], [[al.06.02 Eigenvectors#^thm-4|критерій діагоналізовності]].
- Застосування: PCA, стійкість лінійних систем, ланцюги Маркова, моди коливань.
- Код: `mathkit.core.linear_operators` (`char_poly`, `diagonalizable_rational`).

## Пов'язане

- [[Linear operator]] · [[Quadratic form]] · [[Vector space]]
