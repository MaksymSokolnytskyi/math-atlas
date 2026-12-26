---
type: def
uk: "Тензор; тензорна алгебра"
ru: "Тензор; тензорная алгебра"
fr: "Tenseur; algèbre tensorielle"
nodes: [al.08.02]
aliases: [Тензор, тензор типу (p, q), тензорна алгебра, згортка, метричний тензор, спуск індексу, підйом індексу, символіка Ейнштейна]
---

# Tensor — тензор

> [!def] Означення (Вінберг)
> Тензор типу $(p,q)$ на $V$ — елемент $T^p_q(V)=V^{\otimes p}\otimes(V^*)^{\otimes q}$. Тензорна алгебра — $T(V)=\bigoplus_{p\ge0}V^{\otimes p}$ з тензорним множенням. У mathlib — `TensorAlgebra K V`.

## Що варто пам'ятати

- Вектор $(1,0)$, функція $(0,1)$, оператор $(1,1)$, білінійна функція $(0,2)$, структура алгебри $(1,2)$.
- Згортка $x\otimes\alpha\mapsto\alpha(x)$: слід, $\mathcal Ax$, $\mathcal{AB}$. Лише верхній індекс з нижнім.
- Заміна базису: верхні індекси — $C^{-1}$, нижні — $C$.
- Метрика $g_{jk}$ спускає індекси, $g^{jk}$ піднімає.
- $T(V)$ — многочлени від змінних, що не комутують; кожне лінійне $V\to A$ єдиним чином продовжується до гомоморфізму $T(V)\to A$.

## Де зустрічається

- Вінберг, [[al.08.02 The tensor algebra of a vector space#^def-tensor|§08.02]]: [[al.08.02 The tensor algebra of a vector space#^def-contraction|згортка]], [[al.08.02 The tensor algebra of a vector space#^def-metric|метричний тензор]], [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra|тензорна алгебра]].
- Код: `mathkit.core.tensors`; Lean: `Atlas.Al0802`.

## Пов'язане

- [[Tensor product]] · [[Vector space]] · [[Quadratic form]]
