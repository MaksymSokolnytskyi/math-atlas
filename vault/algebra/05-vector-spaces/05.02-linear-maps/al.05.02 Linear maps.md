---
type: section
node: al.05.02
src: "vinberg с. 197–205"
created: 2026-12-17
tags: [section]
---

# §05.02 Лінійні відображення

*Linear maps* · 5. Векторні простори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.05.01 Subspaces|§05.01]]

Джерело: Вінберг, «Курс алгебры», с. 197–205. Сторінки: `uv run mathkit section al.05.02 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> Linear maps are the homomorphisms of vector spaces: $\varphi(a+b)=\varphi(a)+\varphi(b)$, $\varphi(\lambda a)=\lambda\varphi(a)$, with no bijectivity required.
> - A linear map is **determined by the images of a basis**, and these images can be prescribed arbitrarily. In bases $\{e_j\}$, $\{f_i\}$ it has a **matrix** $A$: the $j$-th column holds the coordinates of $\varphi(e_j)$, and $Y=AX$.
> - **Image** $\operatorname{Im}\varphi\subset U$ and **kernel** $\operatorname{Ker}\varphi\subset V$ are subspaces. $\varphi$ is injective iff $\operatorname{Ker}\varphi=0$; the full preimage of $b=\varphi(a)$ is the coset $a+\operatorname{Ker}\varphi$.
> - **Theorem 1:** $\dim\operatorname{Im}\varphi=\operatorname{rk}A$. **Theorem 2 (rank–nullity):** $\dim\operatorname{Im}\varphi+\dim\operatorname{Ker}\varphi=\dim V$. Together they reprove the dimension of the solution space of a homogeneous system.
> - Linear maps $V\to U$ form a vector space; composition is linear and **matrix of a composition = product of matrices**. That explains *why* matrix multiplication is defined the way it is, and turns "rotation by $\alpha$ then by $\beta$" into the addition formulas for sine and cosine.
> - The inverse of a bijective linear map is linear; its matrix is the inverse matrix.
> - Tetrahedron example: edges → faces, $g(\text{face})=\sum f(\text{edges})$; surjective with 2-dimensional kernel if $\operatorname{char}K\ne2$, but kernel of dimension 3 over $\mathbb F_2$ (it is then the simplicial coboundary).

## Навіщо цей розділ

У гл. 2 матриці з'явилися як таблиці коефіцієнтів систем, а добуток матриць — як формула, яку довелося прийняти на віру. Тут Вінберг пояснює, звідки все це береться. Матриця — це **запис лінійного відображення в базисах**, а добуток матриць — запис композиції. Звідси асоціативність, дистрибутивність, роль одиничної матриці — без обчислень.

Друге, що з'являється, — ядро й образ. Це ті самі поняття, що в групах (§04.06), але тепер вони мають розмірність, і розмірності пов'язані: $\dim\operatorname{Im}+\dim\operatorname{Ker}=\dim V$. Скільки розмірностей «втрачає» відображення, стільки має ядро. Для однорідних систем це теорема про розмірність простору розв'язків, для графів — формула для кількості компонент, для нейромереж — межа на ранг лінійного «вузького горла».

Що варто винести:
1. Лінійне відображення = образи базисних векторів = матриця (стовпці — образи).
2. $\operatorname{Ker}\varphi$ і $\operatorname{Im}\varphi$ — підпростори; прообрази — суміжні класи за ядром.
3. $\dim\operatorname{Im}\varphi=\operatorname{rk}A$ і $\dim\operatorname{Im}+\dim\operatorname{Ker}=\dim V$.
4. Композиція ↔ добуток матриць; обернене ↔ обернена матриця.

## Розбір

### Означення і приклади (с. 197–198)

> [!def] Означення 1 · с. 197 · *Linear map*
> $V$, $U$ — векторні простори над полем $K$. Відображення $\varphi:V\to U$ **лінійне**, якщо
> 1. $\varphi(a+b)=\varphi(a)+\varphi(b)$ для всіх $a,b\in V$;
> 2. $\varphi(\lambda a)=\lambda\varphi(a)$ для всіх $\lambda\in K$, $a\in V$.
>
> Від [[al.01.06 Vector spaces#^def-isomorphism-vs|ізоморфізму]] відрізняється тим, що бієктивність не вимагається. Умова 1 означає, що $\varphi$ — гомоморфізм адитивних груп. Тому $\varphi(0)=0$, $\varphi(-a)=-\varphi(a)$, $\varphi(a-b)=\varphi(a)-\varphi(b)$ — *[[al.04.06 Homomorphisms#^prop-hom|властивості гомоморфізмів]]*.
>
> *Спирається на:* [[al.01.06 Vector spaces#^def-vector-space|векторний простір]] · [[al.04.06 Homomorphisms#^def-hom|гомоморфізм]]

^def-linear

![[al.05.02-linearity.svg]]

> [!example] Приклади 1–3 · с. 198 · *Rotation, projection, differentiation*
> 1. Поворот площини $E^2$ — лінійне відображення (навіть ізоморфізм) $E^2\to E^2$ (рис. 3).
> 2. Ортогональна проєкція $E^3$ на площину — лінійне відображення (але не ізоморфізм) у простір геометричних векторів цієї площини.
> 3. Диференціювання — лінійне відображення простору неперервно диференційовних функцій на проміжку в простір неперервних функцій на ньому.
>
> *Спирається на:* [[#^def-linear|означення 1]]

^ex-1-3

> [!thm] Лінійне відображення задається образами базису · с. 198 · *A linear map is determined by a basis*
> Нехай $\{e_i:i\in I\}$ — базис $V$. Для $x=\sum x_ie_i$
> $$\varphi(x)=\sum_ix_i\varphi(e_i),$$
> тож $\varphi$ однозначно визначене векторами $\varphi(e_i)$. Навпаки, для довільних $u_i\in U$ формула $\varphi(x)=\sum_ix_iu_i$ задає лінійне відображення з $\varphi(e_i)=u_i$.
>
> *Спирається на:* [[#^def-linear|означення 1]] · [[al.01.06 Vector spaces#^def-basis|базис]] · [[al.01.06 Vector spaces#^thm-coordinates-iso|координати]]

^prop-basis

> [!proof]- Доведення
> 1. **Єдиність:** $\varphi(\sum x_ie_i)=\sum x_i\varphi(e_i)$ — *умови 1, 2 і індукція по кількості ненульових $x_i$ (сума скінченна)*.
> 2. **Існування.** Координати $x_i$ визначені однозначно — *$\{e_i\}$ — базис*. Тому $\varphi(x)=\sum x_iu_i$ — коректно задане відображення.
> 3. **Лінійність:** координати $x+y$ — це $x_i+y_i$, координати $\lambda x$ — це $\lambda x_i$; підставляємо. ∎

^proof-basis

### Матриця лінійного відображення (с. 198–200)

> [!def] Матриця відображення · с. 198–199 · *Matrix of a linear map*
> $\dim V=n$, $\dim U=m$, базиси $\{e_1,\dots,e_n\}$ і $\{f_1,\dots,f_m\}$. Розкладемо
> $$\varphi(e_j)=a_{1j}f_1+\dots+a_{mj}f_m=\sum_ia_{ij}f_i.$$
> Матриця $A=(a_{ij})$ розміру $m\times n$ — **матриця $\varphi$** у вибраних базисах: у $j$-му стовпці стоять координати $\varphi(e_j)$. Матрично: $(\varphi(e_1),\dots,\varphi(e_n))=(f_1,\dots,f_m)A$ — пор. з формулою (8) §2.2 для [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates|матриці переходу]].
>
> **Координати образу.** Для $y=\varphi(x)$
> $$y_i=\sum_{j=1}^na_{ij}x_j\quad(i=1,\dots,m),\qquad(2)$$
> $$Y=AX,\qquad(3)$$
> де $X$, $Y$ — стовпці координат $x$, $y$.
>
> *Спирається на:* [[#^prop-basis|задання базисом]] · [[al.01.08 The matrix algebra#^def-matrix-product|добуток матриць]]

^def-matrix

> [!proof]- Виведення (2)
> $y=\varphi\bigl(\sum_jx_je_j\bigr)=\sum_jx_j\varphi(e_j)=\sum_{i,j}a_{ij}x_jf_i$ — *лінійність, потім означення $a_{ij}$*. Коефіцієнт при $f_i$ — це $y_i$ — *координати в базисі єдині*. ∎

^proof-matrix

![[al.05.02-matrix-columns.svg]]

> [!example] Приклади 4–5 · с. 199–200 · *Matrices of a rotation and a projection*
> 4. Ортонормований базис $\{e_1,e_2\}$ площини $E^2$, $\varphi$ — поворот на кут $\alpha$ (рис. 4). $\varphi(e_1)=e_1\cos\alpha+e_2\sin\alpha$, $\varphi(e_2)=-e_1\sin\alpha+e_2\cos\alpha$, тож
> $$A=\begin{pmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{pmatrix}.\qquad(4)$$
> Тут $V=U$, і той самий базис узято у двох ролях, хоча означення цього не вимагає.
> 5. Проєкція з прикладу 2. Базис $\{e_1,e_2\}$ площини доповнюємо ортогональним $e_3$. $e_1,e_2$ переходять у себе, $e_3$ — у нуль, тож матриця $\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$.
>
> *Спирається на:* [[#^def-matrix|матриця відображення]]

^ex-4-5

> [!verify] с. 197–200: означення 1, приклади 1–5, матриця
> Звірте: означення 1 (умови 1, 2); наслідки $\varphi(0)=0$, $\varphi(-a)=-\varphi(a)$; приклади 1–3 (рис. 3); формули $\varphi(x)=\sum x_i\varphi(e_i)$, $\varphi(e_j)=\sum_ia_{ij}f_i$, $(\varphi(e_1),\dots)=(f_1,\dots)A$, (2), (3); приклад 4 і матрицю (4); матрицю прикладу 5.

^verify-p197-matrix

### Образ і ядро (с. 200–201)

> [!def] Образ і ядро · с. 200 · *Image and kernel*
> $$\operatorname{Im}\varphi=\{\varphi(a):a\in V\}\subset U,\qquad\operatorname{Ker}\varphi=\{a\in V:\varphi(a)=0\}\subset V.$$
> Вони не лише підгрупи, а й **підпростори**. Наприклад, для $a\in\operatorname{Ker}\varphi$ і $\lambda\in K$: $\varphi(\lambda a)=\lambda\varphi(a)=\lambda0=0$.
>
> З [[al.04.06 Homomorphisms#^prop-hom|властивостей гомоморфізмів груп]] (§4.6): $\varphi$ ін'єктивне ⇔ $\operatorname{Ker}\varphi=0$, і повний прообраз вектора $b=\varphi(a)\in\operatorname{Im}\varphi$ — суміжний клас $a+\operatorname{Ker}\varphi$.
>
> *Спирається на:* [[#^def-linear|означення 1]] · [[al.01.06 Vector spaces#^def-subspace|підпростір]] · [[al.04.06 Homomorphisms#^prop-hom|ядро гомоморфізму]]

^def-ker-im

Останні два твердження — «безкоординатна» форма [[al.02.01 Systems of linear equations#^thm-structure|теореми 2.1.3]]. Розв'язки однорідної системи $AX=0$ — це $\operatorname{Ker}\varphi$, тобто підпростір. Розв'язки неоднорідної $AX=B$ — частковий розв'язок плюс ядро.

> [!example] Приклади 6–7 · с. 200 · *Kernels of a projection and of $d/dx$*
> 6. Ядро проєкції з прикладу 2 — вектори, ортогональні до площини проєкції.
> 7. Ядро диференціювання (приклад 3) — сталі функції, образ — усі неперервні функції. Останнє — існування первісної неперервної функції, яке доводять в аналізі.
>
> *Спирається на:* [[#^def-ker-im|образ і ядро]]

^ex-6-7

![[al.05.02-kernel-fibers-3d.webp]]

> [!thm] Теорема 1 · с. 201 · *$\dim\operatorname{Im}\varphi=\operatorname{rk}A$*
> Якщо в якихось базисах $V$ і $U$ відображення $\varphi$ має матрицю $A$, то $\dim\operatorname{Im}\varphi=\operatorname{rk}A$.
>
> *Спирається на:* [[#^def-matrix|матриця відображення]] · [[al.02.03 Rank of a matrix#^def-rank|ранг]] · [[al.02.03 Rank of a matrix#^thm-row-column|ранг за стовпцями]]

^thm-1

> [!proof]- Доведення (с. 201)
> 1. **$\operatorname{Im}\varphi=\langle\varphi(e_1),\dots,\varphi(e_n)\rangle$** — *$\varphi(\sum x_je_j)=\sum x_j\varphi(e_j)$*.
> 2. **Отже**, $\dim\operatorname{Im}\varphi$ — ранг системи $\varphi(e_1),\dots,\varphi(e_n)$.
> 3. **У стовпцях $A$** — координати саме цих векторів у базисі $U$. Ізоморфізм координат зберігає лінійні залежності — *[[al.01.06 Vector spaces#^thm-coordinates-iso|координатний ізоморфізм]]*. Тому ранг системи = ранг системи стовпців = $\operatorname{rk}A$ — *[[al.02.03 Rank of a matrix#^thm-row-column|теорема про ранг]]*. ∎

^proof-1

> [!thm] Теорема 2 · с. 201 · *Rank–nullity theorem*
> $$\dim\operatorname{Im}\varphi+\dim\operatorname{Ker}\varphi=\dim V.$$
>
> *Спирається на:* [[al.02.02 Basis and dimension of a vector space#^thm-extend|доповнення до базису]] · [[#^def-ker-im|ядро]]

^thm-2

> [!proof]- Доведення (с. 201)
> 1. **Спеціальний базис.** Базис $e_1,\dots,e_k$ підпростору $\operatorname{Ker}\varphi$ доповнюємо векторами $e_{k+1},\dots,e_n$ до базису $V$ — *[[al.02.02 Basis and dimension of a vector space#^thm-extend|теорема про доповнення]]*.
> 2. **Образ.** $\varphi(e_1)=\dots=\varphi(e_k)=0$ ⇒ $\operatorname{Im}\varphi=\langle\varphi(e_{k+1}),\dots,\varphi(e_n)\rangle$ — *крок 1 доведення теореми 1*.
> 3. **Незалежність.** Нехай $\lambda_1\varphi(e_{k+1})+\dots+\lambda_{n-k}\varphi(e_n)=0$. Покладемо $a=\lambda_1e_{k+1}+\dots+\lambda_{n-k}e_n$. Тоді $\varphi(a)=0$ — *лінійність* — тобто $a\in\operatorname{Ker}\varphi=\langle e_1,\dots,e_k\rangle$.
> 4. **Отже**, $a$ — водночас комбінація $e_{k+1},\dots,e_n$ і $e_1,\dots,e_k$. Їх різниця — нульова комбінація всіх $e_1,\dots,e_n$, а вони незалежні ⇒ $\lambda_1=\dots=\lambda_{n-k}=0$.
> 5. **Розмірності:** $\dim\operatorname{Im}\varphi=n-k=\dim V-\dim\operatorname{Ker}\varphi$. ∎

^proof-2

Запишемо $\varphi$ у координатах. Простір розв'язків системи $AX=0$ — це $\operatorname{Ker}\varphi$. За теоремами 1 і 2 його розмірність $n-\operatorname{rk}A$. Це [[al.02.03 Rank of a matrix#^thm-nullity|теорема 2.3.3]], і доведення вийшло коротшим, ніж у гл. 2.

![[al.05.02-derivative.svg]]

> [!example] Приклад 8 · с. 202 · *Tetrahedron: edges → faces*
> $X$ — множина ребер тетраедра, $Y$ — його граней. Функції $f$ на $X$ зі значеннями в $K$ зіставимо функцію на $Y$
> $$g(y)=\sum_{x\subset y}f(x)$$
> — значення на грані дорівнює сумі значень на її сторонах. Це лінійне відображення $\varphi:F(X,K)\to F(Y,K)$ (приклад 1.6.2).
>
> **Якщо $\operatorname{char}K\ne2$, $\varphi$ сюр'єктивне.** Досить, щоб образ містив δ-функції всіх граней ([[al.02.02 Basis and dimension of a vector space|приклад 2.2.7]]). Прообраз δ-функції нижньої грані зображено на рис. 5, а. Оскільки $\dim F(X,K)=6$, $\dim F(Y,K)=4$, за теоремою 2 $\dim\operatorname{Ker}\varphi=6-4=2$. Базис ядра — рис. 5, б.
>
> *Спирається на:* [[#^thm-2|теорема 2]] · [[al.01.06 Vector spaces|простір функцій $F(X,K)$]]

^ex-8

![[al.05.02-tetrahedron.webp]]

> [!proof]- Перевірка картинок рис. 5
> **Рис. 5, а.** Нижня грань $BCD$, вершина $B$ на ній, апекс $A$. Покладемо $f=\frac12$ на $BC$ і $BD$, $f=-\frac12$ на $AB$, $0$ на решті. Тоді:
> - $g(BCD)=\frac12+\frac12+0=1$;
> - $g(ABC)=-\frac12+0+\frac12=0$, $g(ABD)=-\frac12+0+\frac12=0$;
> - $g(ACD)=0$.
>
> Ділення на 2 — ось де потрібне $\operatorname{char}K\ne2$. За симетрією так само отримуємо δ-функції інших граней.
>
> **Рис. 5, б.** Візьмемо 4-цикл ребер $A\!-\!B\!-\!C\!-\!D\!-\!A$ (він оминає два протилежні ребра $AC$, $BD$) і поставимо на ньому по черзі $+1,-1,+1,-1$. Кожна грань містить рівно два ребра циклу, і вони сусідні в циклі, тож сума $0$. Таких циклів три, їх знакозмінні функції в сумі дають $0$ (з точністю до знаків), тож вони натягують двовимірний простір. Він збігається з $\operatorname{Ker}\varphi$ за розмірністю. ∎

^proof-ex-8

> [!verify] с. 200–202: образ і ядро, теореми 1, 2, приклад 8
> Звірте: означення $\operatorname{Im}$, $\operatorname{Ker}$; приклади 6, 7; «безкоординатну» форму теореми 2.1.3; формулювання і доведення теорем 1, 2; формулу $g(y)=\sum_{x\subset y}f(x)$, $\dim F(X,K)=6$, $\dim F(Y,K)=4$; значення на рис. 5, а (у нас — через вершину $B$ замість вершини на рисунку; перевірте, яку вершину взято у Вінберга) і на рис. 5, б; задачу 1.

^verify-p200-thm12

### Операції над лінійними відображеннями (с. 202–205)

> [!thm] Операції · с. 202–203 · *Linear maps form a vector space; composition*
> Лінійні відображення $V\to U$ додаються й множаться на числа поточково: $(\varphi+\psi)(a)=\varphi(a)+\psi(a)$, $(\lambda\varphi)(a)=\lambda\varphi(a)$. Вони утворюють векторний простір.
>
> Для $\varphi:V\to U$, $\psi:W\to V$ **добуток (композиція)** $\varphi\psi:W\to U$ лінійний, і
> $$\varphi(\psi+\omega)=\varphi\psi+\varphi\omega,\quad(\varphi+\psi)\omega=\varphi\omega+\psi\omega,\quad(\lambda\varphi)\psi=\varphi(\lambda\psi)=\lambda(\varphi\psi).$$
> Множення асоціативне: $(\varphi\psi)\omega=\varphi(\psi\omega)$ — як для будь-яких відображень множин.
>
> *Спирається на:* [[#^def-linear|означення 1]]

^prop-operations

> [!proof]- Доведення (с. 203)
> 1. **Композиція лінійна:** $(\varphi\psi)(a+b)=\varphi(\psi(a)+\psi(b))=(\varphi\psi)(a)+(\varphi\psi)(b)$ і $(\varphi\psi)(\lambda a)=\varphi(\lambda\psi(a))=\lambda(\varphi\psi)(a)$ — *лінійність $\psi$, потім $\varphi$*.
> 2. **Дистрибутивність** (перша): $(\varphi(\psi+\omega))(a)=\varphi(\psi(a)+\omega(a))=\varphi\psi(a)+\varphi\omega(a)$ — *лінійність $\varphi$*. Друга — за означенням суми, без лінійності.
> 3. **Асоціативність:** обидві частини переводять $a$ в $\varphi(\psi(\omega(a)))$. ∎

^proof-operations

> [!thm] Матриця добутку · с. 204 · *Matrix of a composition*
> Якщо $\varphi:V\to U$, $\psi:W\to V$ мають матриці $A=(a_{ij})$, $B=(b_{jk})$ у базисах $\{e_j\}$, $\{f_i\}$, $\{g_k\}$ просторів $V$, $U$, $W$, то матриця $\varphi\psi$ — це $C=AB$:
> $$(\varphi\psi)(g_k)=\varphi\Bigl(\sum_jb_{jk}e_j\Bigr)=\sum_jb_{jk}\varphi(e_j)=\sum_{i,j}a_{ij}b_{jk}f_i,\qquad c_{ik}=\sum_ja_{ij}b_{jk}.$$
> Сума й добуток на число відповідають сумі й добутку на число матриць (очевидно).
>
> *Спирається на:* [[#^def-matrix|матриця відображення]] · [[al.01.08 The matrix algebra#^def-matrix-product|добуток матриць]]

^thm-product

Тепер властивості матричних операцій з [[al.01.08 The matrix algebra#^thm-associativity|§1.8]] (асоціативність, дистрибутивність), які там перевірялися прямим обчисленням, випливають з відповідних властивостей відображень. Тотожне відображення $\operatorname{id}:V\to V$ лінійне, а його матриця в однакових базисах — одинична $E$. Рівності $AE=A$, $EA=A$ — переклад очевидних $\varphi\cdot\operatorname{id}=\varphi$, $\operatorname{id}\cdot\varphi=\varphi$.

> [!example] Приклад 9 · с. 204 · *Addition formulas*
> Рівність прикладу 1.8.2 мовою відображень: добуток поворотів на кути $\alpha$ і $\beta$ — поворот на $\alpha+\beta$. Це геометрично очевидно, тож з рівності матриць $R(\alpha)R(\beta)=R(\alpha+\beta)$ випливають формули косинуса й синуса суми.
>
> *Спирається на:* [[#^thm-product|матриця добутку]] · [[#^ex-4-5|матриця повороту (4)]]

^ex-9

![[al.05.02-rotation-composition.svg]]

> [!thm] Обернене відображення · с. 204–205 · *Inverse of a bijective linear map*
> Якщо $\varphi:V\to U$ лінійне й бієктивне, то $\varphi^{-1}:U\to V$ лінійне. $\varphi$ бієктивне ⇔ $\operatorname{Im}\varphi=U$ і $\operatorname{Ker}\varphi=0$. Тоді $\varphi$ — ізоморфізм, і матриця $\varphi^{-1}$ (у тих самих базисах) — обернена до матриці $\varphi$.
>
> *Спирається на:* [[#^def-ker-im|ядро й ін'єктивність]] · [[#^thm-product|матриця добутку]] · [[al.02.03 Rank of a matrix#^thm-invertible|обернена матриця]]

^prop-inverse

> [!proof]- Доведення (с. 205)
> 1. **Адитивність $\varphi^{-1}$.** Для $a,b\in U$ нехай $\varphi(c)=a$, $\varphi(d)=b$. Тоді $\varphi(c+d)=a+b$, тобто $\varphi^{-1}(a+b)=c+d=\varphi^{-1}(a)+\varphi^{-1}(b)$. Однорідність — так само.
> 2. **Бієктивність:** сюр'єктивність — це $\operatorname{Im}\varphi=U$, ін'єктивність — $\operatorname{Ker}\varphi=0$ (§4.6).
> 3. **Матриця.** $\varphi\varphi^{-1}=\operatorname{id}_U$, $\varphi^{-1}\varphi=\operatorname{id}_V$ ⇒ добутки матриць — одиничні — *[[#^thm-product|матриця добутку]]*. ∎

^proof-inverse

> [!verify] с. 202–205: операції, матриця добутку, обернене
> Звірте: формули операцій і трьох властивостей дистрибутивності; доведення асоціативності; обчислення $(\varphi\psi)(g_k)$ і $c_{ik}=\sum_ja_{ij}b_{jk}$; приклад 9; формулювання про $\operatorname{id}$ і (10) §1.8; доведення лінійності $\varphi^{-1}$; задачу 2.

^verify-p202-ops

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| $\varphi(0)=0$ | лінійність | зсув $x\mapsto x+b$, $b\ne0$ (афінне, не лінійне) |
| умова 2) з умови 1) | поле $\mathbb Q$ або неперервність над $\mathbb R$ | $\mathbb C\to\mathbb C$, $z\mapsto\bar z$ адитивне, але не $\mathbb C$-лінійне |
| $\dim\operatorname{Im}+\dim\operatorname{Ker}=\dim V$ | $\dim V<\infty$ | $d/dx$ на $K[x]$: $\operatorname{Ker}$ — сталі, $\operatorname{Im}=K[x]$ при $\operatorname{char}K=0$ — сюр'єкція з ненульовим ядром |
| ін'єктивне ⇔ сюр'єктивне для $V\to V$ | $\dim V<\infty$ | зсув $(x_1,x_2,\dots)\mapsto(0,x_1,x_2,\dots)$ |
| тетраедр: $\varphi$ сюр'єктивне | $\operatorname{char}K\ne2$ | $\mathbb F_2$: ранг 3, $\dim\operatorname{Ker}=3$ (задача 1) |
| $\operatorname{rk}AB=\operatorname{rk}B$ | $A$ невироджена | $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$, $B=E$ |

## Застосування

### Machine learning і Scientific ML

> [!ml] Шари, ранги й адаптери
> Повнозв'язний шар без активації — лінійне відображення, і композиція таких шарів — одне лінійне відображення: глибина без нелінійностей нічого не дає (задача 4). Ранг добутку $\le$ мінімальної ширини — «вузьке горло» лінійного автокодувальника, і він вчить те саме, що PCA. LoRA навмисно параметризує оновлення ваг як $\Delta W=BA$ ранґу $r$. Теорема 2 тоді каже: ядро $\Delta W$ має розмірність $\ge n-r$, тож адаптер змінює поведінку лише на $r$-вимірному образі $A^\top$. У нейрооператорах (FNO, DeepONet) лінійна частина — відображення між функційними просторами. Диференціювання, як у прикладі 3 і задачі 5, — їх найпростіший приклад, і його матриця в базисі Фур'є діагональна.

### Фізика і геометрія

> [!app] Повороти, проєкції, симетрії
> Приклад 9 — найкоротше доведення формул додавання. Матриця композиції — основа кінематичних ланцюгів у робототехніці й комп'ютерній графіці (модель → світ → камера). Ортогональні проєкції — тіні й виміри в квантовій механіці (проєктор на власний підпростір). Ядро проєкції — те, що вимір «не бачить». Похідна на $\langle e^{ax}\cos bx,e^{ax}\sin bx\rangle$ — затухаючі коливання (задача 5): лінійне ОДР стає множенням на матрицю $r\cdot R(\theta)$.

### CS: графи й топологія

> [!app] Матриці інцидентності
> Матриця інцидентності графа — лінійне відображення «функції на вершинах → функції на ребрах». Теорема 2 дає кількість компонент зв'язності як $|V|-\operatorname{rk}$ (задача 3). На цьому побудовані закони Кірхгофа, PageRank і спектральна кластеризація (лапласіан $L=\delta^\top\delta$). Приклад 8 над $\mathbb F_2$ — кограничний оператор симплекса. Ядро, більше за образ попереднього оператора, вимірює «дірки». Так рахує гомологію топологічний аналіз даних (persistent homology).

### Обробка сигналів

> [!app] Лінійні фільтри
> Згортка з ядром $h$ — лінійне відображення сигналів. Її ядро — сигнали, які фільтр знищує (наприклад, гармоніки, що потрапляють у нулі частотної характеристики), образ — те, що фільтр може видати. Теорема 2 для скінченних сигналів пояснює, чому розгортка (deconvolution) некоректна: якщо ядро ненульове, частину сигналу відновити неможливо.

## Термінологія

| Українська | English | Русский (Винберг) | Français |
|---|---|---|---|
| лінійне відображення | linear map | линейное отображение | application linéaire |
| матриця лінійного відображення | matrix of a linear map | матрица линейного отображения | matrice d'une application linéaire |
| образ | image | образ | image |
| ядро | kernel, null space | ядро | noyau |
| теорема про ранг і дефект | rank–nullity theorem | (теорема 2) | théorème du rang |
| добуток (композиція) | composition | произведение (композиция) | composée |
| тотожне відображення | identity map | тождественное отображение | application identique |
| обернене відображення | inverse map | обратное отображение | application réciproque |
| матриця інцидентності | incidence matrix | матрица инцидентности | matrice d'incidence |

> [!verify] Термінологія
> Зі скану: «линейным», «матрицей линейного отображения», «образ», «ядро», «произведение (композиция)», «тождественное отображение», «обратное отображение». «Теорема про ранг і дефект» — наша назва: у Вінберга це просто теорема 2.

^verify-terms

## Код і тести

- `src/mathkit/core/linear_maps.py` (поняття «лінійне відображення»; точна арифметика над ℚ і $\mathbb F_p$ через `gauss`, `bases`):
  - матриця: `matrix_of`, `apply`, `from_images`, `is_linear_on`;
  - образ і ядро: `kernel_basis`, `image_basis`, `rank_nullity`, `adapted_kernel_basis` (доведення теореми 2), `preimage`;
  - приклади: `rotation`, `projection_e3_matrix`, `derivative_matrix`, `exp_trig_derivative`;
  - тетраедр: `TETRA_EDGES`, `TETRA_FACES`, `tetra_matrix`, `tetra_delta_preimage`, `tetra_delta_explicit`, `tetra_cycle_functions`;
  - задачі: `incidence_matrix`, `components`, `product_rank_bounds`, `bottleneck_rank`.
- Тести: `tests/theorems/test_al_05_02_linear_maps.py` (23; hypothesis — теореми 1, 2 над ℚ і $\mathbb F_p$, композиція поворотів, ранг добутку; контрприклади: нелінійне відображення, тетраедр над $\mathbb F_2$).
- Рисунки: `src/mathkit/figures/algebra/al_05_linear_maps.py` (9; ядро й шари і тетраедр — обертові 3D-анімації).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch05/LinearMaps.lean`
> - задання базисом: `Atlas.Al0502.ext_basis`, `Atlas.Al0502.exists_of_basis`;
> - ядро: `Atlas.Al0502.injective_iff_ker`;
> - теореми 1, 2: `Atlas.Al0502.rank_toLin`, `Atlas.Al0502.rank_nullity`;
> - матриця добутку і приклад 9: `Atlas.Al0502.toMatrix_comp`, `Atlas.Al0502.rotation_mul`;
> - обернене: `Atlas.Al0502.inverse_linear`;
> - задача 2: `Atlas.Al0502.rank_mul_le_left'`, `Atlas.Al0502.rank_mul_le_right'`, `Atlas.Al0502.rank_mul_invertible`.

## Вправи

**1.** (Задача 2 Вінберга.) Доведіть мовою лінійних відображень, що $\operatorname{rk}(AB)\le\min(\operatorname{rk}A,\operatorname{rk}B)$, а якщо одна з матриць невироджена, то ранг добутку дорівнює рангу іншої.

> [!solution]-
> Нехай $A$, $B$ — матриці $\varphi:V\to U$, $\psi:W\to V$; $AB$ — матриця $\varphi\psi$ — *[[#^thm-product|матриця добутку]]*.
> 1. **$\le\operatorname{rk}A$:** $\operatorname{Im}\varphi\psi=\varphi(\operatorname{Im}\psi)\subset\operatorname{Im}\varphi$ ⇒ $\dim\le$ — *теорема 1*.
> 2. **$\le\operatorname{rk}B$:** $\varphi$ обмежене на $\operatorname{Im}\psi$ — лінійне відображення $\operatorname{Im}\psi\to U$ з образом $\operatorname{Im}\varphi\psi$. За теоремою 2 $\dim\operatorname{Im}\varphi\psi\le\dim\operatorname{Im}\psi$.
> 3. **$A$ невироджена:** $\varphi$ — ізоморфізм, тож $\varphi|_{\operatorname{Im}\psi}$ ін'єктивне і $\dim\varphi(\operatorname{Im}\psi)=\dim\operatorname{Im}\psi$. **$B$ невироджена:** $\psi$ сюр'єктивне, $\operatorname{Im}\varphi\psi=\varphi(V)=\operatorname{Im}\varphi$.
>
> Тести `test_task2_rank_of_product`, `test_task2_nondegenerate_factor_preserves_rank`.

**2.** Доведіть, що для лінійного $\varphi:V\to V$, $\dim V<\infty$, ін'єктивність, сюр'єктивність і бієктивність рівносильні. Чому це хибно для $\dim V=\infty$?

> [!solution]-
> 1. **Ін'єктивне ⇔ $\dim\operatorname{Ker}=0$ ⇔ $\dim\operatorname{Im}=\dim V$** — *теорема 2* — ⇔ $\operatorname{Im}=V$, бо підпростір повної розмірності збігається з простором — *[[al.02.02 Basis and dimension of a vector space#^thm-monotone|монотонність розмірності]]*.
> 2. **$\dim=\infty$:** зсув $(x_1,x_2,\dots)\mapsto(0,x_1,x_2,\dots)$ ін'єктивний, але не сюр'єктивний; $d/dx$ на $K[x]$ ($\operatorname{char}K=0$) — сюр'єктивне, але не ін'єктивне.

**3.** Знайдіть матрицю повороту на кут $\alpha$ у базисі $e'_1=e_1$, $e'_2=e_1+e_2$.

> [!solution]-
> 1. **Образи:** $\varphi(e'_1)=\cos\alpha\,e_1+\sin\alpha\,e_2$, $\varphi(e'_2)=(\cos\alpha-\sin\alpha)e_1+(\sin\alpha+\cos\alpha)e_2$.
> 2. **Координати в $\{e'_1,e'_2\}$:** $e_1=e'_1$, $e_2=e'_2-e'_1$. Тоді $xe_1+ye_2=(x-y)e'_1+ye'_2$.
> 3. **Матриця:** $\begin{pmatrix}\cos\alpha-\sin\alpha&-2\sin\alpha\\\sin\alpha&\sin\alpha+\cos\alpha\end{pmatrix}$. Її слід $2\cos\alpha$ і визначник $1$ — як у (4): вони не залежать від базису (§5.3 і далі).
>
> Тести `test_exercise3_rotation_in_other_basis`, `test_matrix_in_other_bases`.

## Задачі

### Задача 1. Тетраедр над $\mathbb F_2$

(Задача 1 Вінберга.) Знайдіть $\dim\operatorname{Ker}\varphi$ для відображення прикладу 8, якщо $\operatorname{char}K=2$.

> [!solution]- Розв'язок
> 1. **Образ лежить у гіперплощині.** Кожне ребро належить рівно двом граням, тож $\sum_yg(y)=2\sum_xf(x)=0$. Отже, $\operatorname{Im}\varphi\subset\{g:\sum g(y)=0\}$, а це підпростір розмірності 3.
> 2. **Ранг рівно 3.** $\varphi(\mathbf 1_{AB})=\delta_{ABC}+\delta_{ABD}$; так само для інших ребер. Суми пар δ-функцій граней натягують усю гіперплощину $\{\sum g=0\}$ (три з них незалежні).
> 3. **Теорема 2:** $\dim\operatorname{Ker}\varphi=6-3=3$.
> 4. **Сенс.** Над $\mathbb F_2$ $\varphi$ — кограничний оператор $\delta^1$ тетраедра. Ядро — 1-коцикли, і їх розмірність $3=\dim\operatorname{Im}\delta^0$ (4 вершини − 1 компонента). Тобто $H^1=0$: у тетраедра немає «одновимірних дірок».
>
> **Відповідь:** 3 (проти 2 при $\operatorname{char}K\ne2$). Тест `test_task1_tetrahedron_char_p`.

### Задача 2. Похідна многочленів

$D=d/dx$ на $K[x]_{\le4}$ ($\operatorname{char}K=0$). Знайдіть матрицю $D$ у базисі $1,x,\dots,x^4$, її ранг, ядро, образ і $D^5$.

> [!solution]- Розв'язок
> 1. **Стовпці:** $D(x^j)=jx^{j-1}$, тож у стовпці $j$ число $j$ стоїть у рядку $j-1$ — числа $1,2,3,4$ над діагоналлю.
> 2. **Ядро** — сталі ($\dim1$), **образ** — $K[x]_{\le3}$ ($\dim4$); $1+4=5$ — *теорема 2*.
> 3. **$D^5=0$** — кожне застосування знижує степінь; матриця нільпотентна.
>
> **Відповідь:** $\operatorname{rk}D=4$, $\operatorname{Ker}D=K$, $D^5=0$. Тест `test_example7_derivative_kernel_constants_image_lower_degree`.

### Задача 3. Компоненти графа

Для графа з вершинами $V$ і орієнтованими ребрами $E$ розгляньте $\delta:F(V,\mathbb R)\to F(E,\mathbb R)$, $(\delta f)(u\to v)=f(v)-f(u)$. Доведіть, що $\operatorname{rk}\delta=|V|-c$, де $c$ — кількість компонент зв'язності.

> [!solution]- Розв'язок
> 1. **Ядро:** $\delta f=0$ ⇔ $f(u)=f(v)$ для кожного ребра ⇔ $f$ стала вздовж кожного шляху ⇔ стала на кожній компоненті.
> 2. **$\dim\operatorname{Ker}\delta=c$** — базис: індикатори компонент.
> 3. **Теорема 2:** $\operatorname{rk}\delta=|V|-c$. Для графа на рисунку $|V|=9$, $c=4$, $\operatorname{rk}\delta=5$.
>
> **Відповідь:** $\operatorname{rk}\delta=|V|-c$. Тест `test_task_incidence_rank_components`.
>
> ![[al.05.02-task-incidence.svg]]

### Задача 4. Лінійне «вузьке горло»

Лінійна мережа $\mathbb R^{10}\xrightarrow{W_1}\mathbb R^3\xrightarrow{W_2}\mathbb R^{10}$. Яким може бути ранг $W_2W_1$? Що зміниться для $8\to16\to2\to16\to8$?

> [!solution]- Розв'язок
> 1. **Композиція — одне лінійне відображення**, матриця $W_2W_1$ — *[[#^thm-product|матриця добутку]]*.
> 2. **Ранг $\le3$:** $\operatorname{Im}W_2W_1\subset\operatorname{Im}W_2$, а $\dim\operatorname{Im}W_2\le3$ — *вправа 1*. Для матриць загального положення досягається 3.
> 3. **Для $8\to16\to2\to16\to8$** ранг $\le2$ — найвужчий шар.
>
> **Відповідь:** $\le3$ (типово $=3$); $\le2$. Тест `test_task_linear_bottleneck`.
>
> ![[al.05.02-task-bottleneck.svg]]

### Задача 5. Похідна затухаючого коливання

Знайдіть матрицю $D=d/dx$ на $\langle e^{ax}\cos bx,\ e^{ax}\sin bx\rangle$ ($b\ne0$) і з її допомогою — первісну $e^{ax}\cos bx$.

> [!solution]- Розв'язок
> 1. **Образи:** $(e^{ax}\cos bx)'=a\,e^{ax}\cos bx-b\,e^{ax}\sin bx$, $(e^{ax}\sin bx)'=b\,e^{ax}\cos bx+a\,e^{ax}\sin bx$.
> 2. **Матриця:** $D=\begin{pmatrix}a&b\\-b&a\end{pmatrix}=r\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, $r=\sqrt{a^2+b^2}$, $\theta=\operatorname{atan2}(-b,a)$.
> 3. **Оборотна** ($\det=a^2+b^2\ne0$): $D^{-1}=\frac1{a^2+b^2}\begin{pmatrix}a&-b\\b&a\end{pmatrix}$.
> 4. **Первісна** $e^{ax}\cos bx$ (координати $(1,0)$): $D^{-1}(1,0)^\top=\frac1{a^2+b^2}(a,b)^\top$, тобто $\int e^{ax}\cos bx\,dx=\frac{e^{ax}(a\cos bx+b\sin bx)}{a^2+b^2}+C$.
>
> **Відповідь:** вище. Тест `test_task_exp_trig_derivative_rotation_scaling`.
>
> ![[al.05.02-task-exp-trig.svg]]

## Перевірка

- [ ] Звірка: [[#^verify-p197-matrix|с. 197–200]], [[#^verify-p200-thm12|с. 200–202]], [[#^verify-p202-ops|с. 202–205]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-basis|задання базисом]], [[#^proof-matrix|формула (2)]], [[#^proof-1|теорема 1]], [[#^proof-2|теорема 2]], [[#^proof-ex-8|рис. 5]], [[#^proof-operations|операції]], [[#^proof-inverse|обернене]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 2–3, задачі 2–5, застосування.

## Відкриті питання

- #q Як змінюється матриця $\varphi$ при заміні базисів ($A'=D^{-1}AC$)? Вінберг відкладає це до лінійних операторів (гл. 6?). Варто зв'язати з [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates|матрицею переходу]].
- #q Приклад 8 для інших многогранників (куб, октаедр) над $\mathbb F_2$ — гомологія сфери. Варто зробити задачею після §5.3 (спряжений простір = коланцюги).
