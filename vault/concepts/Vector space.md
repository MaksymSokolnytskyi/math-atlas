---
type: def
uk: "Векторний простір"
ru: "Векторное (линейное) пространство"
fr: "Espace vectoriel"
nodes: [al.01.06, an.02.13, al.05.01, al.05.02, al.05.03, al.05.04]
aliases: [Векторний простір, лінійний простір, підпростір, базис, координати]
---

# Vector space — векторний простір

> [!def] Означення
> Абелева група $V$ з множенням на елементи поля $K$, для якого $\lambda(a+b)=\lambda a+\lambda b$, $(\lambda+\mu)a=\lambda a+\mu a$, $(\lambda\mu)a=\lambda(\mu a)$, $1a=a$.

## Головне

- Приклади: $K^n$, функції $F(X,K)$, поле над підполем ($\mathbb C$ над $\mathbb R$, $\mathbb R$ над $\mathbb Q$), многочлени, матриці.
- Підпростір — замкнений щодо додавання й множення на числа; обидві умови потрібні.
- Базис — система, через яку кожен вектор виражається однозначно; з базисом з $n$ векторів $V\cong K^n$ (координати).
- Комутативність додавання випливає з інших аксіом; аксіоми $(\lambda+\mu)a=\dots$, $(\lambda\mu)a=\dots$, $1a=a$ незалежні.
- Над кільцем замість поля — **модуль**.

## Де зустрічається

- Вінберг, [[al.01.06 Vector spaces#^def-vector-space|§01.06, означення 1]]; базис і розмірність — [[al.02.02 Basis and dimension of a vector space|al.02.02]]. Підпростори, сума, перетин, пряма сума, формула Грассмана — [[al.05.01 Subspaces|al.05.01]]. Лінійні відображення, ядро й образ, $\dim\ker+\operatorname{rk}=\dim V$ — [[al.05.02 Linear maps|al.05.02]]. Спряжений простір $V^*$, спряжений базис, $V\cong V^{**}$, анулятори — [[al.05.03 The dual space|al.05.03]]. Білінійні й квадратичні функції, ортогональне доповнення — [[al.05.04 Bilinear and quadratic functions|al.05.04]] (див. [[Quadratic form]]).
- Шварц: нормовані й банахові простори ([[an.02.13 Normed vector spaces and Banach spaces|an.02.13]]), фактопростір ([[an.01.03 Equivalence relations. Quotient set#^def-quotient-space|an.01.03]]), топологічні векторні простори ([[an.02.06 Product topology#^def-tvs|an.02.06]]).

## Пов'язане

- [[Abelian group]] · [[Field]] · [[Norm]] · [[Quotient vector space]] · [[Topological vector space]]
