---
type: def
uk: "Евклідів простір"
ru: "Евклидово пространство"
fr: "Espace euclidien"
nodes: [al.05.05, al.06.03, al.07.04]
aliases: [Евклідів простір, скалярний добуток, матриця Грама, ортогональна проєкція, ортонормований базис, ортогональна матриця]
---

# Euclidean space — евклідів простір

> [!def] Означення (Вінберг)
> Дійсний векторний простір з фіксованою додатно визначеною симетричною білінійною функцією $(\,,)$ — скалярним добутком. $|x|=\sqrt{(x,x)}$, $\cos\widehat{xy}=\frac{(x,y)}{|x||y|}$, $\rho(x,y)=|x-y|$. Комплексний аналог — ермітів простір; у Шварца обидва — «предгільбертові».

## Що варто пам'ятати

- Уся метрична геометрія набору $a_1,\dots,a_k$ — у матриці Грама $G=((a_i,a_j))$: $\det G\ge0$, $=0$ ⇔ залежність; $\operatorname{vol}^2=\det G$; $\rho(x,U)^2=\det G(e,x)/\det G(e)$.
- $V=U\oplus U^\perp$; $\operatorname{pr}_Ux$ — єдина найближча точка $U$ (МНК); нормальні рівняння $G\lambda=((x,e_j))$.
- Ортонормовані базиси пов'язані ортогональними матрицями $C^\top C=E$; Грам — Шмідт стовпців — це QR.
- Однакова скінченна розмірність ⇒ ізометричний ізоморфізм; у нескінченній розмірності важлива повнота ($C_2[0,1]$ vs $L^2$).

## Де зустрічається

- Вінберг, [[al.05.05 Euclidean space#^def-euclidean|§05.05]] (с. 221–230): [[al.05.05 Euclidean space#^thm-1|теорема 1 (Грам)]], [[al.05.05 Euclidean space#^thm-2|найближча точка]], [[al.05.05 Euclidean space#^thm-4-5|об'єм]].
- Вінберг, [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-adjoint|§06.03]]: $V\cong V^*$, спряжений оператор, симетричні / кососиметричні / ортогональні оператори, [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4|полярний розклад]].
- Шварц, [[an.03.01 Affine spaces#^def-euclidean|§03.01]]: предгільбертові простори, Грам — Шмідт, Ріс.
- Вінберг, [[al.07.04 Euclidean affine spaces#^def-1|§07.04]]: евклідів афінний простір, відстань до площини, [[Isometry|рухи]].
- Форми, з яких він виростає: [[al.05.04 Bilinear and quadratic functions#^def-pd|§05.04]].

## Пов'язане

- [[Isometry]] · [[Hermitian space]] · [[Quadratic form]] · [[Cauchy-Schwarz inequality]] · [[Vector space]] · [[Norm]] · [[Lp space]] · [[Spectral theorem]]
