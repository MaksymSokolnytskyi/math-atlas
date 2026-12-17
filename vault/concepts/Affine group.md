---
type: def
uk: "Афінна група"
ru: "Аффинная группа"
fr: "Groupe affine"
nodes: [al.04.02, an.03.01, al.07.02]
aliases: [Афінна група, афінна група, повна афінна група]
---

# Affine group — афінна група

> [!def] Означення
> **Повна афінна група** $\mathrm{GA}_n(K)=\operatorname{Trans}(K^n)\cdot\mathrm{GL}_n(K)$ — усі перетворення $x\mapsto\varphi x+a$, $\varphi\in\mathrm{GL}_n(K)$, $a\in K^n$. Множення: $(t_a\varphi)(t_b\psi)=t_{a+\varphi(b)}\varphi\psi$; обернений: $t_{-\varphi^{-1}(a)}\varphi^{-1}$. Для будь-якої підгрупи $G\subset\mathrm{GL}_n$ підмножина $\operatorname{Trans}\cdot G$ — транзитивна підгрупа.

## Що варто пам'ятати

- Ключ — формула спряження $\varphi t_a\varphi^{-1}=t_{\varphi(a)}$: лінійні перетворення нормалізують перенесення (напівпрямий добуток $K^n\rtimes\mathrm{GL}_n$).
- Однорідні координати: $t_a\varphi\leftrightarrow\begin{pmatrix}\varphi&a\\0&1\end{pmatrix}$, тож $\mathrm{GA}_n\subset\mathrm{GL}_{n+1}$.
- Розклад $f=t_a\varphi$ єдиний: $a=f(0)$, $\varphi$ — лінійна частина.
- Інваріанти: прямі, паралельність, відношення поділу відрізка, барицентри, відношення площ (об'ємів). Не інваріанти: довжини, кути.
- $\mathrm{GA}_n$ діє вільно й транзитивно на впорядкованих невироджених симплексах: усі трикутники афінно рівні.
- Підгрупи: рухи $\operatorname{Trans}\cdot\mathrm O_n$, $\mathrm{SE}(n)=\operatorname{Trans}\cdot\mathrm{SO}_n$, група $ax+b$ ($n=1$).

## Де зустрічається

- Вінберг, [[al.04.02 Groups in geometry and physics#^def-affine-group|§04.02]] (с. 163–165): пропозиції 1–2, Ерлангенська програма, задачі про трикутники й відношення поділу.
- Шварц, [[an.03.01 Affine spaces#^def-affine-map|§03.01]]: афінні відображення без координат, лінійна частина $\vec u$.
- Вінберг, [[al.07.02 Affine maps#^prop-5|§07.02]] (с. 286–289): $\mathrm{GA}(S)$ без координат, $d\colon\mathrm{GA}(S)\to\mathrm{GL}(V)$ з ядром $\operatorname{Trans}(S)$, гомотетії, [[al.07.02 Affine maps#^thm-1|теорема 1]] про симплекси.

## Пов'язане

- [[Affine space]] · [[Affine map]] · [[Group]] · [[Subgroup]] · [[Equivalence relation]] · [[Isometry]]
