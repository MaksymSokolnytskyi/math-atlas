---
type: section
node: al.06.01
src: "vinberg с. 234–240"
created: 2026-12-17
tags: [section]
---

# §06.01 Матриця лінійного оператора

*The matrix of a linear operator* · 6. Лінійні оператори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.05.06 Hermitian spaces|§05.06]]

Джерело: Вінберг, «Курс алгебры», с. 234–240. Сторінки: `uv run mathkit section al.06.01 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> A **linear operator** is a linear map $V\to V$. Unlike a general linear map, its matrix uses **one** basis: $\mathcal Ae_j=\sum_ia_{ij}e_i$ (1), $(\mathcal Ae_1,\dots,\mathcal Ae_n)=(e_1,\dots,e_n)A$ (2), $Y=AX$ (4).
> - **Change of basis:** $A'=C^{-1}AC$ (5) — *similar* matrices, not $C^\top AC$ as for bilinear functions. Rank, determinant (and trace) do not depend on the basis.
> - A subspace $U$ is **invariant** if $\mathcal AU\subset U$; then in a basis extending one of $U$ the matrix is block upper-triangular (6). $V=U\oplus W$ with both invariant gives a block-diagonal matrix (7), and $V=V_1\oplus\dots\oplus V_k$ gives $\operatorname{diag}(A_1,\dots,A_k)$ (8).
> - **Examples:** rotation $\Pi(\alpha)$ in two bases (Fig. 1); rotation about an axis $\operatorname{diag}(\Pi(\alpha),1)$; projection $\operatorname{diag}(1,1,0)$; differentiation — superdiagonal $1,\dots,n$ in $\{x^k\}$ and all ones in $\{x^k/k!\}$ (12); the shift $f(x)\mapsto f(x-a)$ acts on $\langle\cos x,\sin x\rangle$ by $\Pi(a)$; left multiplication $L_{a+bi}$ on $\mathbb C$ is $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$.
> - Operators form an associative algebra $L(V)$, $\dim L(V)=n^2$, with unit $\mathcal E$; invertible ⇔ $\operatorname{Ker}\mathcal A=0$ ⇔ $\operatorname{Im}\mathcal A=V$ ⇔ $\det A\ne0$; invertible operators form the group $GL(V)$.

## Навіщо цей розділ

Глава 6 — «ядро лінійної алгебри», за словами Вінберга. Оператор у скінченновимірному просторі, як і білінійна функція, задається квадратною матрицею. Але закон зміни матриці інший: $C^{-1}AC$ замість $C^\top AC$. Тому й класифікація інша, і значно складніша. Над $\mathbb C$ білінійні симетричні функції класифікуються одним числом (рангом), а оператори — жордановою формою з неперервними параметрами (власними числами). Весь подальший розділ присвячено одній задачі: вибрати базис, у якому матриця оператора якомога простіша.

Цей параграф дає мову для цієї задачі. Головний інструмент — інваріантні підпростори. Кожен інваріантний підпростір «з'їдає» блок нулів у матриці, а розклад у пряму суму інваріантних — робить її блочно-діагональною. Наступні параграфи шукатимуть найменші інваріантні підпростори: одновимірні (власні вектори, §06.02), потім кореневі (жорданова форма, §06.04).

Прикладний сенс: усе, що «діє на стан і повертає стан того самого типу», — оператор. Крок інтегратора ОДУ, шар лінійної RNN, матриця переходу марковського ланцюга, гамільтоніан, оператор зсуву в обробці сигналів. Вибір базису, в якому оператор простий (діагоналізація, Фур'є, POD/DMD), — центральна ідея чисельних методів і фізики.

Що варто винести:
1. Матриця оператора — в одному базисі; стовпці — координати образів базисних векторів.
2. $A'=C^{-1}AC$; не плутати з $C^\top AC$ для білінійних функцій.
3. Інваріантний підпростір ⇔ блочно-трикутна матриця; інваріантний розклад ⇔ блочно-діагональна.
4. Один оператор у різних базисах має різні матриці; вдалий базис — половина розв'язку (диференціювання в $\{x^k/k!\}$).
5. $\operatorname{rk}$, $\det$ і слід — інваріанти подібності, але не повні.

## Розбір

### Означення і матриця оператора (с. 234–235)

> [!def] Означення 1 · с. 234 · *Linear operator (linear transformation)*
> **Лінійним оператором** (лінійним перетворенням) у векторному просторі $V$ називається лінійне відображення $\mathcal A:V\to V$: $\mathcal A(x+y)=\mathcal Ax+\mathcal Ay$, $\mathcal A(\lambda x)=\lambda\mathcal Ax$.
>
> *Спирається на:* [[al.05.02 Linear maps#^def-linear|лінійне відображення]]

^def-operator

> [!def] Означення 2 · с. 234 · *Matrix of a linear operator*
> **Матрицею оператора** $\mathcal A$ у базисі $\{e_1,\dots,e_n\}$ називається матриця $A=(a_{ij})$, означена рівностями
> $$\mathcal Ae_j=\sum_ia_{ij}e_i,\qquad(1)\qquad\text{тобто}\qquad(\mathcal Ae_1,\dots,\mathcal Ae_n)=(e_1,\dots,e_n)A.\qquad(2)$$
> У $j$-му стовпці стоять координати $\mathcal Ae_j$. На відміну від матриці лінійного відображення, тут лише **один** базис.
>
> *Спирається на:* [[#^def-operator|означення 1]] · [[al.05.02 Linear maps#^def-matrix|матриця відображення]] · [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates|матриця переходу (8) §02.02]]

^def-matrix

> [!thm] Оператор визначається матрицею; координати образу · с. 235 · *An operator is determined by its matrix*
> Для будь-яких $f_1,\dots,f_n\in V$ існує єдиний оператор з $\mathcal Ae_i=f_i$. Тому оператор однозначно визначається матрицею, і будь-яка квадратна матриця порядку $n$ — матриця деякого оператора. Для $y=\mathcal Ax$:
> $$y_i=\sum_ja_{ij}x_j,\qquad(3)\qquad Y=AX.\qquad(4)$$
> Лінійні перетворення $K^n$ з [[al.04.01 Definition and examples|прикладу 4.1.3]] — це те саме, що оператори в сенсі означення 1, а їхня матриця — матриця в базисі одиничних рядків.
>
> *Спирається на:* [[al.05.02 Linear maps#^prop-basis|відображення задається образами базису]]

^thm-matrix-determines

> [!proof]- Чому (3)
> 1. **Розклад:** $x=\sum_jx_je_j$ ⇒ $\mathcal Ax=\sum_jx_j\mathcal Ae_j$ — *лінійність*.
> 2. **Підстановка (1):** $=\sum_{i,j}a_{ij}x_je_i$, і коефіцієнт при $e_i$ — це $y_i=\sum_ja_{ij}x_j$ — *єдиність координат ([[al.02.02 Basis and dimension of a vector space#^lem-3|лема 3 §02.02]])*. ∎ Тест `test_5_change_of_basis`.

^proof-matrix-determines

### Заміна базису (с. 235–236)

> [!thm] Формула (5) · с. 235–236 · *Change of basis: similarity*
> Якщо $(e_1',\dots,e_n')=(e_1,\dots,e_n)C$, то матриця $\mathcal A$ у новому базисі
> $$A'=C^{-1}AC.\qquad(5)$$
>
> *Спирається на:* [[#^def-matrix|(2)]] · [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates|матриця переходу]]

^thm-5

> [!proof]- Доведення
> 1. **Лінійність у рядковому записі:** $(\mathcal Ae_1',\dots,\mathcal Ae_n')=(\mathcal Ae_1,\dots,\mathcal Ae_n)C$ — *$e_j'=\sum_ic_{ij}e_i$, $\mathcal A$ лінійний*.
> 2. **(2):** $=(e_1,\dots,e_n)AC$.
> 3. **Назад до нового базису:** $(e_1,\dots,e_n)=(e_1',\dots,e_n')C^{-1}$ ⇒ $=(e_1',\dots,e_n')C^{-1}AC$; за (2) для нового базису це $A'$ — *єдиність координат*. ∎ Тест `test_5_change_of_basis`.

^proof-5

Порівняйте з білінійними функціями: там $A'=C^\top AC$ ([[al.05.04 Bilinear and quadratic functions#^prop-matrix|§05.04]]). Різниця принципова: білінійна функція «їсть» два вектори, і обидва перераховуються матрицею $C$; оператор «їсть» вектор і повертає вектор, тож на виході координати перераховуються оберненою. Найпростіша перевірка — $C=2E$ (розтяг базису вдвічі). Оператор від цього не змінюється, і $C^{-1}AC=A$; а $C^\top AC=4A$ (тест `test_bilinear_rule_is_wrong_for_operators`). Для ортогональних $C$ ($C^\top=C^{-1}$) обидві формули збігаються — тому в евклідовому просторі оператори й білінійні функції можна ототожнити (§06.03).

![[al.06.01-basis-change.svg]]

**Приклад 1** (с. 237, рис. 1). Поворот на $\frac\pi2$ в ортонормованому базисі має матрицю $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Візьмемо базис $e_1'=2e_2$, $e_2'=e_1-e_2$ (10). З рисунка $\mathcal Ae_1'=-e_1'-2e_2'$, $\mathcal Ae_2'=e_1'+e_2'$, тож $A'=\begin{pmatrix}-1&1\\-2&1\end{pmatrix}$. Те саме дає (5): $C=\begin{pmatrix}0&1\\2&-1\end{pmatrix}$, $C^{-1}=\begin{pmatrix}1/2&1/2\\1&0\end{pmatrix}$, $C^{-1}AC=\begin{pmatrix}-1&1\\-2&1\end{pmatrix}$ (тест `test_example1_rotation_new_basis`, Lean `Atlas.Al0601.example1`). Матриця $A'$ «не схожа» на поворот, але її слід $0$ і визначник $1$ — ті самі, що в $\Pi(\pi/2)$.

### Інваріантні підпростори (с. 236–237)

> [!def] Означення 3 · с. 236 · *Invariant subspace*
> Підпростір $U\subset V$ **інваріантний** відносно $\mathcal A$, якщо $\mathcal AU\subset U$. Тоді обмеження $\mathcal A|_U$ — лінійний оператор в $U$.
>
> *Спирається на:* [[#^def-operator|означення 1]] · [[al.05.01 Subspaces#^def-compatible|узгоджений базис]]

^def-invariant

> [!thm] Блочний вигляд (6)–(8) · с. 236–237 · *Block triangular and block diagonal matrices*
> 1. Якщо $U=\langle e_1,\dots,e_k\rangle$ (базис $V$ доповнює базис $U$), то $U$ інваріантний ⇔
> $$A=\begin{pmatrix}B&D\\0&C\end{pmatrix},\qquad(6)$$
> де $B$ — матриця $\mathcal A|_U$ у базисі $\{e_1,\dots,e_k\}$, $C$ — квадратна порядку $n-k$, $D$ — розміру $k\times(n-k)$.
> 2. Якщо $V=U\oplus W$, обидва інваріантні, і базис складено з базисів $U$, $W$, то $A=\begin{pmatrix}B&0\\0&C\end{pmatrix}$ (7), $C$ — матриця $\mathcal A|_W$.
> 3. Для $V=V_1\oplus\dots\oplus V_k$ з інваріантними $V_i$: $A=\operatorname{diag}(A_1,\dots,A_k)$, $A_i$ — матриця $\mathcal A|_{V_i}$ (8).
>
> *Спирається на:* [[#^def-invariant|означення 3]] · [[al.02.02 Basis and dimension of a vector space#^thm-extend|доповнення до базису]] · [[al.05.01 Subspaces#^def-direct-sum|пряма сума]]

^thm-blocks

> [!proof]- Доведення
> 1. **(6), «⇒»:** для $j\le k$ $\mathcal Ae_j\in U=\langle e_1,\dots,e_k\rangle$, тож $a_{ij}=0$ при $i>k$ — *(1), єдиність координат*. Перші $k$ координат $\mathcal Ae_j$ — це координати $\mathcal A|_Ue_j$ у базисі $U$ — стовпці $B$.
> 2. **(6), «⇐»:** нулі під $B$ означають $\mathcal Ae_j\in U$ для $j\le k$, а тоді $\mathcal AU\subset U$ — *лінійність*.
> 3. **(7)–(8):** застосовуємо крок 1 до кожного $V_i$ і до суми решти — *кожне $\mathcal Ae_j$ лежить у тому $V_i$, якому належить $e_j$*. ∎ Тести `test_6_invariant_block_triangular`, `test_7_8_direct_sum_block_diagonal`.

^proof-blocks

![[al.06.01-blocks.svg]]

Варто розрізняти (6) і (7). Інваріантний $U$ дає лише трикутну форму: доповнення $W=\langle e_{k+1},\dots,e_n\rangle$ може не бути інваріантним, і блок $D$ показує, наскільки $\mathcal A$ «виносить» $W$ в $U$. Чи має інваріантний $U$ інваріантне доповнення — питання глибоке. Для $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ інваріантна лише пряма $\langle e_1\rangle$, і доповнення немає — це зародок жорданової клітки (§06.04).

### Приклади 1–6 (с. 237–239)

![[al.06.01-axis-rotation.webp]]

**Приклад 2.** Поворот навколо осі на кут $\alpha$ в $E^3$. В ортонормованому базисі з $e_3$ уздовж осі $A=\begin{pmatrix}\Pi(\alpha)&0\\0&1\end{pmatrix}$, що відповідає розкладу $E^3=\langle e_1,e_2\rangle\oplus\langle e_3\rangle$ (11) в суму інваріантних підпросторів (тест `test_example2_rotation_about_axis`). У довільному базисі матрицю дає формула Родріга $E+\sin\alpha\,K+(1-\cos\alpha)K^2$, і інваріантні підпростори з неї вже не видно.

**Приклад 3.** Ортогональна проєкція на площину в [[al.05.02 Linear maps#^ex-4-5|прикладі 5.2.2]] була відображенням $E^3\to$ площина. Як оператор в $E^3$ вона має матрицю $\operatorname{diag}(1,1,0)$ в ортонормованому базисі з $e_1,e_2$ у площині; розклад (11) знову інваріантний.

![[al.06.01-derivative.svg]]

**Приклад 4.** Диференціювання — оператор у нескінченновимірному просторі многочленів. Цей простір — об'єднання скінченновимірних інваріантних підпросторів $K[x]_n$ (многочлени степеня $\le n$). У базисі $\{1,x,\dots,x^n\}$ над діагоналлю стоять $1,2,\dots,n$, а в базисі $\{1,\frac x{1!},\dots,\frac{x^n}{n!}\}$ — самі одиниці (12): $\frac d{dx}\frac{x^k}{k!}=\frac{x^{k-1}}{(k-1)!}$. Це перша поява **жорданової клітки** — нільпотентного оператора, що «зсуває» базис (тест `test_example4_derivative_bases`).

![[al.06.01-shift.svg]]

**Приклад 5.** Для бієкції $\varphi$ множини $X$ відображення $(\varphi_*f)(x)=f(\varphi^{-1}(x))$ (13) — лінійний оператор у просторі функцій $F(X,K)$ ([[Pullback and pushforward of functions|перенесення функцій]]). Вінберг бере $\varphi^{-1}$, а не $\varphi$, щоб $(\varphi\psi)_*=\varphi_*\psi_*$ (пояснення — у гл. 10). Для $\varphi(x)=x+a$ на $\mathbb R$ отримуємо зсув графіка вправо, $(\varphi_*f)(x)=f(x-a)$. З формул $\cos(x-a)=\cos a\cos x+\sin a\sin x$, $\sin(x-a)=-\sin a\cos x+\cos a\sin x$ підпростір $\langle\cos x,\sin x\rangle$ інваріантний, а матриця обмеження в базисі $\{\cos x,\sin x\}$ — $\Pi(a)$ (тест `test_example5_shift_on_trig`). Зсув — поворот у просторі гармонік: на цьому стоїть увесь Фур'є-аналіз.

![[al.06.01-left-mult.svg]]

**Приклад 6.** У будь-якій алгебрі $A$ **ліве множення** $L_a:x\mapsto ax$ — лінійний оператор ([[al.01.07 Algebras#^def-algebra|алгебра]]). Для $\mathbb C$ як алгебри над $\mathbb R$: $(a+bi)\cdot1=a+bi$, $(a+bi)\cdot i=-b+ai$, тож у базисі $\{1,i\}$ матриця $L_{a+bi}$ — $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. Це поворот на $\arg z$ з розтягом у $|z|$ разів; $\det=|z|^2$ (тест `test_example6_left_mult_complex`, Lean `Atlas.Al0601.example6`). Відображення $z\mapsto L_z$ зберігає множення — це матрична модель $\mathbb C$ з [[al.01.08 The matrix algebra#^prop-matrix-models|§01.08]].

### Алгебра операторів $L(V)$ (с. 240)

> [!thm] Алгебра $L(V)$, група $GL(V)$, ранг і визначник оператора · с. 240 · *The algebra L(V)*
> 1. Оператори в $V$ можна додавати, множити між собою і на числа; матриця добутку — добуток матриць у тому самому базисі. $L(V)$ — асоціативна алгебра з одиницею $\mathcal E$ (матриця $E$ у будь-якому базисі); $\dim L(V)=\dim L_n(K)=n^2$.
> 2. $\mathcal A$ оборотний ⇔ $\operatorname{Ker}\mathcal A=0$ і $\operatorname{Im}\mathcal A=V$; у скінченновимірному випадку кожна з умов тягне іншу. $\mathcal A$ оборотний ⇔ його матриця невироджена. Невироджені оператори утворюють **повну лінійну групу** $GL(V)$.
> 3. **Ранг** оператора $\operatorname{rk}\mathcal A=\dim\operatorname{Im}\mathcal A$ дорівнює рангу його матриці в будь-якому базисі. **Визначник** матриці не залежить від базису — це $\det\mathcal A$.
>
> *Спирається на:* [[al.05.02 Linear maps#^prop-operations|операції над відображеннями]] · [[al.05.02 Linear maps#^thm-product|матриця добутку]] · [[al.05.02 Linear maps#^thm-1|теорема 5.2.1]] · [[al.05.02 Linear maps#^thm-2|теорема 5.2.2]] · [[al.02.04 Determinants#^thm-product|det добутку]] · [[#^thm-5|(5)]]

^thm-algebra

> [!proof]- Доведення пункту 3 і «Ker = 0 ⇔ Im = V»
> 1. **Визначник:** $\det(C^{-1}AC)=\det C^{-1}\det A\det C=\det A$ — *(5), [[al.02.04 Determinants#^thm-product|мультиплікативність]]*. Аналогічно $\operatorname{tr}(C^{-1}AC)=\operatorname{tr}(ACC^{-1})=\operatorname{tr}A$ — *$\operatorname{tr}(XY)=\operatorname{tr}(YX)$*.
> 2. **Ранг:** $\operatorname{rk}\mathcal A=\dim\operatorname{Im}\mathcal A$ — інваріант оператора, а за [[al.05.02 Linear maps#^thm-1|теоремою 5.2.1]] він дорівнює рангу матриці в будь-якому базисі.
> 3. **Ker ⇔ Im:** $\dim\operatorname{Ker}\mathcal A+\dim\operatorname{Im}\mathcal A=n$ — *[[al.05.02 Linear maps#^thm-2|теорема 5.2.2]]*; отже $\operatorname{Ker}\mathcal A=0$ ⇔ $\dim\operatorname{Im}\mathcal A=n$ ⇔ $\operatorname{Im}\mathcal A=V$. ∎ Тест `test_similarity_invariants`; Lean `Atlas.Al0601.det_independent`, `Atlas.Al0601.injective_iff_surjective`.

^proof-algebra

У нескінченновимірному просторі пункт 2 хибний. Диференціювання многочленів сюр'єктивне (кожен многочлен має первісну), але не ін'єктивне: $\operatorname{Ker}=$ константи. Інтегрування $\int_0^x$ — навпаки: ін'єктивне, але не сюр'єктивне (образ — многочлени з нульовим вільним членом). Тут $\frac d{dx}\circ\int_0^x=\mathcal E$, а $\int_0^x\circ\frac d{dx}\ne\mathcal E$ — односторонні обернені, неможливі в скінченній розмірності.

> [!verify] с. 234–240
> Звірте: вступ до глави; означення 1, 2, (1), (2) і зауваження про один базис; посилання на (8) §2.2; існування оператора з $\mathcal Ae_i=f_i$; (3), (4), посилання на (9) §2.2; зауваження про приклад 4.1.3; виведення (5); означення 3; (6) і розміри блоків $B$, $C$, $D$; (7), (8); приклад 1: $\Pi(\alpha)$ (9), (10), рис. 1, $A'$, $C$, $C^{-1}$ і добуток; приклад 2 і (11); приклад 3; приклад 4 — обидві матриці, (12); приклад 5 — (13), зауваження про $\varphi^{-1}$, формули для $\cos(x-a)$, $\sin(x-a)$; приклад 6; задачу 1; абзаци про $L(V)$, $\mathcal E$, $GL(V)$, $\operatorname{rk}\mathcal A$, $\det\mathcal A$.

^verify-p234-operators

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| (5) | матриця **оператора** | для білінійної функції $C^\top AC$; при $C=2E$: $C^{-1}AC=A$, $C^\top AC=4A$ |
| (6) ⇒ $U$ інваріантний | нулі саме під блоком $B$ | нулі над діагоналлю, $\begin{pmatrix}1&0\\1&1\end{pmatrix}$: $\langle e_1\rangle$ не інваріантна (інваріантна $\langle e_2\rangle$) |
| (7) | **обидва** доданки інваріантні | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$: $\langle e_1\rangle$ інваріантна, інваріантного доповнення немає |
| $\operatorname{Ker}=0$ ⇔ $\operatorname{Im}=V$ | $\dim V<\infty$ | $\frac d{dx}$ на $K[x]$: сюр'єктивне, $\operatorname{Ker}\ne0$; $\int_0^x$: ін'єктивне, не сюр'єктивне |
| подібні ⇒ однакові $\operatorname{rk}$, $\det$, $\operatorname{tr}$ | — (обернене хибне) | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ і $E$: інваріанти однакові, але клас подібності $E$ — лише $\{E\}$ |
| $\det L_z=|z|^2$ | $\mathbb C$ над $\mathbb R$ | над $\mathbb C$ (базис $\{1\}$) $L_z$ — матриця $1\times1$ $(z)$, $\det=z$ |

## Застосування

### Machine learning і Scientific ML

> [!ml] Шари, лінійні RNN, Koopman/DMD
> Лінійний шар без зсуву $\mathbb R^n\to\mathbb R^n$ — оператор; при заміні базису ознак (PCA-відбілювання, нормалізації) ваги змінюються як $C^{-1}WC$. **Лінійні RNN і state-space моделі** (S4, Mamba): $h_{t+1}=Ah_t+Bx_t$; S4 параметризує $A$ у базисі, де вона діагональна плюс низький ранг (HiPPO) — саме «вдалий базис» цього параграфа, бо $A^t$ у ньому рахується дешево. **Koopman-оператор** і **DMD** шукають лінійний оператор, що просуває спостережувані нелінійної системи, і його інваріантні підпростори — моди. Нейронні оператори (FNO) працюють у базисі Фур'є, бо зсув там — діагональний (приклад 5: на кожній гармоніці — поворот).

### Фізика

> [!app] Симетрії й спостережувані
> Поворот навколо осі (приклад 2) і розклад $E^3=\langle e_1,e_2\rangle\oplus\langle e_3\rangle$ — найпростіший приклад того, як симетрія розщеплює простір станів на інваріантні підпростори (теорія представлень, гл. 10 Вінберга). Оператор зсуву $f(x)\mapsto f(x-a)$ — $e^{-a\,d/dx}$ (задача 2); у квантовій механіці це $e^{-ia\hat p/\hbar}$, і імпульс — генератор трансляцій. Матриця $L_z$ — комплексне число як «поворот-розтяг», основа векторних діаграм в електротехніці.

### Сигнали і CS

> [!app] Зсуви, згортки, графіка
> Циклічний зсув на $\mathbb C^n$ — оператор, інваріантні підпростори якого — гармоніки ДПФ; усі згортки комутують зі зсувом і тому діагоналізуються FFT. У комп'ютерній графіці перетворення сцени — оператори, а зміна системи координат камери — це (5): $A'=C^{-1}AC$. Матриця $L_A$ на матрицях (задача 1) — тензорний добуток $A\otimes E$; «векторизація» матричних рівнянь (Сильвестра, Ляпунова) у теорії керування спирається саме на це.

### Аналіз

> [!app] Оператори у функціональних просторах
> Диференціювання на многочленах — нільпотентний оператор, і формула Тейлора $f(x+a)=\sum\frac{a^k}{k!}f^{(k)}(x)$ — це $e^{aD}$ (задача 2). У Шварца оператори в банахових просторах і їхні норми — [[an.02.13 Normed vector spaces and Banach spaces|§02.13]] ([[Bounded linear operator]]); у скінченній розмірності кожен оператор неперервний.

## Термінологія

| uk | en | ru (Вінберг) | fr |
|---|---|---|---|
| лінійний оператор, лінійне перетворення | linear operator, linear transformation, endomorphism | линейный оператор, линейное преобразование | opérateur linéaire, endomorphisme |
| матриця оператора | matrix of an operator | матрица линейного оператора | matrice d'un endomorphisme |
| подібні матриці | similar matrices ($A'=C^{-1}AC$) | (подобные матрицы) | matrices semblables |
| інваріантний підпростір | invariant subspace | инвариантное подпространство | sous-espace stable (invariant) |
| обмеження оператора | restriction | ограничение | restriction |
| ліве множення | left multiplication | левое умножение | multiplication à gauche |
| тотожний оператор | identity operator | тождественный оператор | identité |
| повна лінійна група | general linear group $GL(V)$ | полная линейная группа | groupe linéaire |
| ранг, визначник оператора | rank, determinant of an operator | ранг, определитель линейного оператора | rang, déterminant |

> [!verify] Термінологія
> Зі скану: «Линейным оператором (или линейным преобразованием)», «Матрицей линейного оператора», «инвариантным», «Ограничение», «левым умножением», «тождественный оператор», «полной линейной группой», «рангом линейного оператора», «определителем линейного оператора». Термін «подобные матрицы» у §1 не вживається — перевірити, де Вінберг його вводить.

^verify-terms

## Код і тести

- `src/mathkit/core/linear_operators.py` (нове поняття — оператори $V\to V$; не плутати з `operators.py` — неперервні оператори Шварца):
  - точна арифметика: `frac`, `mul`, `inverse`; означення 2 і (5): `matrix_of`, `change_basis`, `change_basis_np`, `wrong_change_basis`;
  - (6)–(8): `is_invariant`, `complete_basis`, `block_form`, `block_diag`;
  - приклади: `rotation`, `rotation_axis`, `projection_plane`, `derivative_monomial`, `derivative_factorial`, `shift_trig_matrix`, `left_mult_complex`;
  - задачі: `shift_poly_matrix`, `exp_nilpotent`, `matrix_units`, `operator_on_matrices`, `left_mult_matrix`, `transpose_matrix`, `commutator_matrix`; інваріанти: `similarity_invariants`, `is_similar_2x2_jordan_vs_identity`.
- Тести: `tests/theorems/test_al_06_01_operator_matrix.py` (24; hypothesis — випадкові оператори й базиси для (5), (6)–(8), інваріантів; контрприклади на кожну умову).
- Рисунки: `src/mathkit/figures/algebra/al_06_operator_matrix.py` (6; поворот навколо осі — обертова webp).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch06/OperatorMatrix.lean`
> - (4): `Atlas.Al0601.coords_image`; (5): `Atlas.Al0601.change_of_basis`, `Atlas.Al0601.transition_inverse`;
> - $L(V)$: `Atlas.Al0601.matrix_mul`; $\det\mathcal A$: `Atlas.Al0601.det_independent`; Ker ⇔ Im: `Atlas.Al0601.injective_iff_surjective`;
> - означення 3: `Atlas.Al0601.restrict_apply`; приклади: `Atlas.Al0601.example1`, `Atlas.Al0601.example1_inverse`, `Atlas.Al0601.example6`.

## Вправи

**1.** Доведіть, що оператор $\mathcal A$ комутує з усіма операторами з $L(V)$ тоді й лише тоді, коли $\mathcal A=\lambda\mathcal E$.

> [!solution]-
> 1. **Матричні одиниці:** досить комутування з $E_{ij}$ — *вони — базис $L_n(K)$ ([[al.01.08 The matrix algebra#^prop-matrix-units|§01.08]])*.
> 2. **Обчислення:** $(AE_{ij})_{kl}=a_{ki}\delta_{jl}$, $(E_{ij}A)_{kl}=\delta_{ik}a_{jl}$. Рівність при $l=j$, $k\ne i$ дає $a_{ki}=0$; при $k=i$, $l=j$ — $a_{ii}=a_{jj}$.
> 3. **Висновок:** $A$ діагональна зі сталими на діагоналі, тобто $\lambda E$; у будь-якому базисі $\lambda E$ — бо $C^{-1}(\lambda E)C=\lambda E$. ∎ Тест `test_invariants_not_complete` (клас подібності $\lambda E$ — одна точка).

**2.** Доведіть, що перетин і сума інваріантних підпросторів інваріантні, а $\operatorname{Ker}\mathcal A$ і $\operatorname{Im}\mathcal A$ — інваріантні.

> [!solution]-
> 1. **Перетин:** $u\in U\cap W$ ⇒ $\mathcal Au\in U$ і $\mathcal Au\in W$ — *означення 3 для обох*.
> 2. **Сума:** $\mathcal A(u+w)=\mathcal Au+\mathcal Aw\in U+W$ — *лінійність*.
> 3. **Ядро й образ:** $x\in\operatorname{Ker}$ ⇒ $\mathcal Ax=0\in\operatorname{Ker}$; $y=\mathcal Ax$ ⇒ $\mathcal Ay=\mathcal A(\mathcal Ax)\in\operatorname{Im}$. Загальніше, інваріантні ядро й образ будь-якого оператора, що комутує з $\mathcal A$ (наприклад, многочлена від $\mathcal A$). ∎

**3.** Покажіть, що $\operatorname{rk}$, $\det$ і $\operatorname{tr}$ не визначають клас подібності.

> [!solution]-
> 1. **Пара:** $J=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ і $E$: $\operatorname{rk}=2$, $\det=1$, $\operatorname{tr}=2$ в обох.
> 2. **Не подібні:** $C^{-1}EC=E\ne J$ для будь-якої $C$ — *(5)*. ∎ Тест `test_invariants_not_complete`. Повний інваріант — жорданова форма (§06.04).

## Задачі

### Задача 1. Ліве множення в $L_2(K)$ (задача 1 Вінберга)

Знайдіть матрицю лівого множення на $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ в алгебрі $L_2(K)$ у базисі з матричних одиниць. Доведіть інваріантність підпросторів $\langle E_{11},E_{21}\rangle$ і $\langle E_{12},E_{22}\rangle$.

> [!solution]- Розв'язок
> 1. **Образи:** $AE_{11}=aE_{11}+cE_{21}$, $AE_{21}=bE_{11}+dE_{21}$, $AE_{12}=aE_{12}+cE_{22}$, $AE_{22}=bE_{12}+dE_{22}$ — *$AE_{ij}$ — це $i$-й стовпець $A$, поставлений на $j$-те місце*.
> 2. **Інваріантність:** $\langle E_{11},E_{21}\rangle$ — матриці з нульовим другим стовпцем, і $AX$ теж має нульовий другий стовпець; аналогічно для першого — *$(AX)_{\cdot j}=AX_{\cdot j}$*.
> 3. **Матриця:** у базисі $E_{11},E_{21},E_{12},E_{22}$ — $\operatorname{diag}(A,A)$ (8); у базисі $E_{11},E_{12},E_{21},E_{22}$ — $\begin{pmatrix}aE&bE\\cE&dE\end{pmatrix}=A\otimes E$.
>
> **Відповідь:** $\begin{pmatrix}A&0\\0&A\end{pmatrix}$ (або $A\otimes E$); $\det L_A=(\det A)^2$. Тест `test_task1_left_multiplication`, рисунок «ліве множення».

### Задача 2. Зсув многочленів як експонента диференціювання

Знайдіть матрицю оператора $f(x)\mapsto f(x-a)$ на многочленах степеня $\le n$ у базисі $\{x^k/k!\}$ і доведіть, що вона дорівнює $e^{-aN}$, де $N$ — матриця (12).

> [!solution]- Розв'язок
> 1. **Образ базисного вектора:** $\frac{(x-a)^j}{j!}=\sum_{i\le j}\frac{(-a)^{j-i}}{(j-i)!}\frac{x^i}{i!}$ — *біном Ньютона*. Тож $s_{ij}=\frac{(-a)^{j-i}}{(j-i)!}$ при $j\ge i$.
> 2. **Степені $N$:** $N$ зсуває базис на один крок, $N^k$ — на $k$: $(N^k)_{ij}=1$ при $j-i=k$ — *(12)*; $N^{n+1}=0$.
> 3. **Експонента:** $e^{-aN}=\sum_{k=0}^n\frac{(-a)^k}{k!}N^k$ має на $k$-й наддіагоналі $\frac{(-a)^k}{k!}$ — збігається з кроком 1. Це формула Тейлора: $f(x-a)=\sum\frac{(-a)^k}{k!}f^{(k)}(x)$.
>
> **Відповідь:** $s_{ij}=(-a)^{j-i}/(j-i)!$, $S=e^{-aD}$. Тест `test_task_shift_is_exp_of_derivative`, рисунок «диференціювання» (праворуч).

### Задача 3. Транспонування як оператор

Знайдіть матрицю оператора $\mathcal T:X\mapsto X^\top$ на $L_n(K)$ у базисі матричних одиниць, його інваріантні підпростори, слід і визначник.

> [!solution]- Розв'язок
> 1. **Матриця:** $\mathcal TE_{ij}=E_{ji}$ — матриця-перестановка; $\mathcal T^2=\mathcal E$.
> 2. **Інваріантні підпростори:** симетричні ($\dim\frac{n(n+1)}2$, $\mathcal T=\mathcal E$ на них) і кососиметричні ($\dim\frac{n(n-1)}2$, $\mathcal T=-\mathcal E$) матриці; $L_n=\mathrm{Sym}\oplus\mathrm{Skew}$ при $\operatorname{char}K\ne2$. У базисі з базисів цих підпросторів $\mathcal T=\operatorname{diag}(E,-E)$ — *(7)*.
> 3. **Інваріанти:** $\operatorname{tr}\mathcal T=\frac{n(n+1)}2-\frac{n(n-1)}2=n$, $\det\mathcal T=(-1)^{n(n-1)/2}$.
>
> **Відповідь:** $\operatorname{tr}=n$, $\det=(-1)^{n(n-1)/2}$, $\operatorname{rk}(\mathcal T-\mathcal E)=\frac{n(n-1)}2$. Тест `test_task3_transpose_operator`.

### Задача 4. Оператор комутатора

Для $A\in L_2(K)$ знайдіть матрицю оператора $\operatorname{ad}_A:X\mapsto AX-XA$ на $L_2(K)$ і його ранг.

> [!solution]- Розв'язок
> 1. **Матриця:** у базисі $E_{11},E_{12},E_{21},E_{22}$ ліве множення — $A\otimes E$, праве $X\mapsto XA$ — $E\otimes A^\top$, тож $\operatorname{ad}_A=A\otimes E-E\otimes A^\top$ — *задача 1 і аналог для правого множення*.
> 2. **Ядро:** $\operatorname{Ker}\operatorname{ad}_A$ — матриці, що комутують з $A$; для нескалярної $A$ це $\langle E,A\rangle$, розмірність 2 (для $2\times2$) — *вправа 1 і пряме обчислення*.
> 3. **Ранг:** $4-2=2$ — *[[al.05.02 Linear maps#^thm-2|теорема 5.2.2]]*; для скалярної $A$ $\operatorname{ad}_A=0$. Образ лежить у $\{\operatorname{tr}=0\}$, бо $\operatorname{tr}(AX)=\operatorname{tr}(XA)$; тому $\operatorname{tr}\operatorname{ad}_A=0$.
>
> **Відповідь:** $\operatorname{ad}_A=A\otimes E-E\otimes A^\top$, $\operatorname{rk}=2$ для нескалярної $A$, $0$ — для скалярної. Тест `test_task4_commutator_operator`.

## Перевірка

- [ ] Звірка: [[#^verify-p234-operators|с. 234–240]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-matrix-determines|(3)]], [[#^proof-5|(5)]], [[#^proof-blocks|(6)–(8)]], [[#^proof-algebra|алгебра L(V)]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–3, задачі 2–4, застосування.

## Відкриті питання

- #q Вінберг відкладає пояснення, чому в (13) стоїть $\varphi^{-1}$, до гл. 10. Чи варто вже тут показати, що $(\varphi\psi)_*=\varphi_*\psi_*$, а з $f\circ\varphi$ вийшло б $(\varphi\psi)^*=\psi^*\varphi^*$ — антигомоморфізм?
- #q Задача 2 — «матрична формула Тейлора». Чи пов'язати її з [[an.03.07 Taylor's formula. Maxima and minima|формулою Тейлора у Шварца]] вже зараз, чи після §06.05 (функції від оператора)?
