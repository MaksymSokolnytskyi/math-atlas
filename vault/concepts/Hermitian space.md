---
type: def
uk: "Ермітів простір"
ru: "Эрмитово пространство"
fr: "Espace hermitien"
nodes: [al.05.06, al.06.03]
aliases: [Ермітів простір, півторалінійна функція, ермітова форма, ермітова матриця, унітарна матриця, унітарний простір]
---

# Hermitian space — ермітів простір

> [!def] Означення (Вінберг)
> Комплексний векторний простір з фіксованою додатно визначеною ермітовою півторалінійною функцією $(\,,)$: $(\lambda x,y)=\bar\lambda(x,y)$, $(x,\lambda y)=\lambda(x,y)$, $(y,x)=\overline{(x,y)}$, $(x,x)>0$ при $x\ne0$. У Шварца — навпаки, лінійність за першим аргументом.

## Що варто пам'ятати

- Над $\mathbb C$ симетричні білінійні форми не бувають додатно визначеними: $q(ix)=-q(x)$. Тому спрягаємо один аргумент.
- Матриця змінюється як $A'=C^*AC$, ермітовість ⇔ $A^*=A$; $q(x)=(x,x)$ дійсна і визначає форму повністю (поляризація).
- Закон інерції, метод Якобі, критерій Сильвестра — як у дійсному випадку, бо $\det A^*=\overline{\det A}$.
- Ортонормовані базиси пов'язані унітарними матрицями $C^*C=E$, $|\det C|=1$.
- $\operatorname{pr}_Ux=\sum\frac{(e_i,x)}{(e_i,e_i)}e_i$ — порядок аргументів важливий.
- $\operatorname{Re}(x,y)$ — евклідова структура на $\mathbb R^{2n}$, $\operatorname{Im}(x,y)$ — симплектична.

## Де зустрічається

- Вінберг, [[al.05.06 Hermitian spaces#^def-hermitian-space|§05.06]] (с. 230–233): [[al.05.06 Hermitian spaces#^def-sesq|півторалінійні функції]], [[al.05.06 Hermitian spaces#^thm-normal-form|закон інерції]], [[al.05.06 Hermitian spaces#^def-unitary|унітарні матриці]], [[al.05.06 Hermitian spaces#^thm-projection|проєкція]].
- Вінберг, [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-hermitian-ops|§06.03]]: ермітові, косоермітові, унітарні оператори; канонічний вигляд (23), $U(V)$, $SU(V)$.
- Шварц, [[an.03.01 Affine spaces#^def-hermitian|§03.01]]: ермітові форми, предгільбертові простори.
- Дійсний аналог: [[Euclidean space]].

## Пов'язане

- [[Euclidean space]] · [[Quadratic form]] · [[Cauchy-Schwarz inequality]] · [[Lp space]] · [[Spectral theorem]]
