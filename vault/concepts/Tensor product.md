---
type: def
uk: "Тензорний добуток"
ru: "Тензорное произведение"
fr: "Produit tensoriel"
nodes: [al.08.01]
aliases: [Тензорний добуток, тензорний добуток просторів, тензорний добуток операторів, добуток Кронекера, розкладний елемент, універсальність тензорного добутку, розширення поля]
---

# Tensor product — тензорний добуток

> [!def] Означення (Вінберг)
> $V\otimes W$ — векторний простір з білінійним відображенням $(x,y)\mapsto x\otimes y$, для якого добутки $e_i\otimes f_j$ базисних векторів утворюють базис. Рівносильно: кожне білінійне $\varphi\colon V\times W\to U$ має вигляд $\psi(x\otimes y)$ з єдиним лінійним $\psi$. У mathlib — `TensorProduct K V W`.

## Що варто пам'ятати

- $\dim(V\otimes W)=\dim V\cdot\dim W$; елементи — таблиці $(z_{ij})$, розкладні $x\otimes y$ — таблиці рангу $\le1$.
- Найменша кількість розкладних доданків — ранг таблиці; для трьох множників ранг залежить від поля.
- $\operatorname{Hom}(V,W)=V^*\otimes W$ (скінченна розмірність); згортка $V^*\otimes V\to K$ — слід.
- $V(L)=L\otimes V$ — розширення поля; $\mathbb C\otimes V$ — комплексифікація.
- $(\mathcal A\otimes\mathcal B)(x\otimes y)=\mathcal Ax\otimes\mathcal By$; матриця $(a_{ij}B)$; власні значення $\lambda_i\mu_j$; $\det=(\det A)^m(\det B)^n$.

## Де зустрічається

- Вінберг, [[al.08.01 Tensor product of vector spaces#^def-1|§08.01]]: [[al.08.01 Tensor product of vector spaces#^prop-2|універсальність]], [[al.08.01 Tensor product of vector spaces#^thm-problem-2|ранг]], [[al.08.01 Tensor product of vector spaces#^def-operators|добуток операторів]].
- Для мір — [[Product measure|добуток мір]], [[an.04.08 Product of measures. Multiple integrals|§04.08]].
- Код: `mathkit.core.tensor_product`; Lean: `Atlas.Al0801`.

## Пов'язане

- [[Vector space]] · [[Product measure]] · [[Quadratic form]]
