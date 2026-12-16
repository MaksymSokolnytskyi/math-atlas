---
type: def
uk: "Циклічна група"
ru: "Циклическая группа"
fr: "Groupe cyclique"
nodes: [al.04.03, al.01.02]
aliases: [Циклічна група, циклічна група, порядок елемента]
---

# Cyclic group — циклічна група

> [!def] Означення
> Група $G$ **циклічна**, якщо $G=\langle g\rangle=\{g^k:k\in\mathbb Z\}$ для деякого $g$ (породжувального). **Порядок** елемента $\operatorname{ord}g$ — найменше $m\ge1$ з $g^m=e$ (або $\infty$); $|\langle g\rangle|=\operatorname{ord}g$.

## Що варто пам'ятати

- $g^m=e\iff\operatorname{ord}g\mid m$; $\operatorname{ord}g^k=n/(n,k)$.
- Циклічна група — це $\mathbb Z$ або $\mathbb Z_n$ (з точністю до ізоморфізму); породжувальних у $\mathbb Z_n$ рівно $\varphi(n)$.
- Підгрупи циклічної групи циклічні; у $\mathbb Z_n$ — рівно одна підгрупа кожного порядку $q\mid n$. Звідси $\sum_{d\mid n}\varphi(d)=n$.
- Порядок підстановки — НСК довжин незалежних циклів.
- $\mathbb Z_m\times\mathbb Z_n$ циклічна ⇔ $(m,n)=1$; $(\mathbb Z/n)^*$ циклічна ⇔ $n\in\{1,2,4,p^k,2p^k\}$ (Гаусс).
- Цілі матриці $2\times2$ скінченного порядку мають порядки лише 1, 2, 3, 4, 6 (кристалографічне обмеження).

## Де зустрічається

- Вінберг, [[al.04.03 Cyclic groups#^def-cyclic|§04.03]] (с. 166–173): порядки, теореми 1–2.
- Вінберг, [[al.01.02 Abelian groups#^thm-subgroups-of-z|§01.02]]: підгрупи $\mathbb Z$ і $\mathbb Z_n$, циклічність $(\mathbb Z/n)^*$.
- Вінберг, [[al.01.04 The field of complex numbers#^thm-roots|§01.04]]: корені з одиниці — група $C_n$.

## Пов'язане

- [[Group]] · [[Subgroup]] · [[Abelian group]]
