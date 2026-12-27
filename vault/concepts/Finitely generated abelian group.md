---
type: concept
uk: "Скінченнопороджена абелева група; форма Сміта"
ru: "Конечно порожденная абелева группа"
fr: "Groupe abélien de type fini"
nodes: [al.09.01]
aliases: [Скінченнопороджена абелева група, вільна абелева група, решітка в просторі, форма Сміта, Smith normal form, інваріантні множники, invariant factors, підгрупа кручення, torsion, китайська теорема про остачі, Chinese remainder theorem, експонента групи]
---

# Finitely generated abelian group — скінченнопороджена абелева група

> [!thm] Структурна теорема (Вінберг, теорема 6 гл. 9)
> $A\cong\mathbb Z^t\oplus\mathbb Z_{u_1}\oplus\dots\oplus\mathbb Z_{u_m}$, де $u_1\mid u_2\mid\dots\mid u_m$, $u_1>1$; числа $t$ і $u_i$ однозначні. Інакше: $\mathbb Z^t$ і примарні циклічні доданки.

## Що варто пам'ятати

- Базиси $\mathbb Z^n$ пов'язані цілими матрицями з $\det=\pm1$. Індекс підгрупи — $|\det C|$.
- Форма Сміта: $UCV=\operatorname{diag}(u_i)$; $u_1\cdots u_i$ — НСД мінорів порядку $i$.
- $\mathbb Z_{mn}\cong\mathbb Z_m\oplus\mathbb Z_n$ лише для взаємно простих $m,n$.
- Експонента абелевої групи дорівнює $u_m$; група циклічна ⇔ експонента дорівнює порядку.
- Скінченна підгрупа $K^*$ циклічна.
- Дискретна підгрупа $\mathbb R^n$ — решітка в підпросторі; повороти кристала — лише порядків 2, 3, 4, 6.

## Де зустрічається

- Вінберг, [[al.09.01 Finitely generated abelian groups#^thm-6|§09.01]]: [[al.09.01 Finitely generated abelian groups#^prop-1|форма Сміта]], [[al.09.01 Finitely generated abelian groups#^thm-4|решітки]], [[al.09.01 Finitely generated abelian groups#^prop-2|китайська теорема]].
- Код: `mathkit.core.abelian`; Lean: `Atlas.Al0901`.

## Пов'язане

- [[Cyclic group]] · [[Group homomorphism]] · [[Isomorphism]]
