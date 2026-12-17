---
type: def
uk: "Лінійний оператор"
ru: "Линейный оператор"
fr: "Opérateur linéaire (endomorphisme)"
nodes: [al.06.01, al.06.02, al.06.03, al.06.04, al.06.05]
aliases: [Лінійний оператор, лінійне перетворення, матриця оператора, інваріантний підпростір, подібні матриці, ендоморфізм]
---

# Linear operator — лінійний оператор

> [!def] Означення (Вінберг)
> Лінійне відображення $\mathcal A:V\to V$ простору в себе. Матриця в базисі $\{e_i\}$: $\mathcal Ae_j=\sum_ia_{ij}e_i$ — один базис для входу й виходу. При заміні базису $A'=C^{-1}AC$.

## Що варто пам'ятати

- Закон $C^{-1}AC$ (подібність) — не $C^\top AC$, як у білінійних функцій; вони збігаються лише для ортогональних $C$.
- Інваріантний підпростір ⇔ блочно-трикутна матриця; розклад у пряму суму інваріантних ⇔ блочно-діагональна.
- $\operatorname{rk}$, $\det$, $\operatorname{tr}$ — інваріанти подібності, але не повні ($\begin{pmatrix}1&1\\0&1\end{pmatrix}$ і $E$).
- $L(V)$ — асоціативна алгебра розмірності $n^2$; $GL(V)$ — група оборотних; у скінченній розмірності $\operatorname{Ker}=0$ ⇔ $\operatorname{Im}=V$.
- Вдалий базис спрощує все: $d/dx$ у $\{x^k/k!\}$ — жорданова клітка, зсув на $\langle\cos,\sin\rangle$ — поворот.

## Де зустрічається

- Вінберг, [[al.06.01 The matrix of a linear operator#^def-operator|§06.01]] (с. 234–240): [[al.06.01 The matrix of a linear operator#^thm-5|заміна базису (5)]], [[al.06.01 The matrix of a linear operator#^thm-blocks|інваріантні підпростори (6)–(8)]], [[al.06.01 The matrix of a linear operator#^thm-algebra|алгебра L(V)]].
- Вінберг, [[al.06.02 Eigenvectors#^def-eigen|§06.02]]: [[Eigenvector|власні вектори]], характеристичний многочлен, діагоналізовність.
- Вінберг, [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types|§06.03]]: спряжений оператор, симетричні, кососиметричні, ортогональні; канонічні вигляди ([[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-2|теореми 2–3]]), [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4|полярний розклад]].
- Вінберг, [[al.06.04 Jordan normal form#^thm-3|§06.04]]: кореневий розклад, нільпотентні оператори й циклічні підпростори, [[Jordan normal form|жорданова форма]].
- Вінберг, [[al.06.05 Functions of a linear operator#^thm-3|§06.05]]: многочлени й аналітичні функції від оператора, [[Minimal polynomial|мінімальний многочлен]], [[Matrix exponential|експонента]].
- Відображення між різними просторами: [[al.05.02 Linear maps#^def-matrix|§05.02]].
- Неперервні оператори в нормованих просторах (Шварц): [[Bounded linear operator]].

## Пов'язане

- [[Eigenvector]] · [[Vector space]] · [[Bounded linear operator]] · [[Quadratic form]] · [[Pullback and pushforward of functions]] · [[Group]] · [[Spectral theorem]]
