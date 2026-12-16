---
type: section
node: al.02.03
src: "vinberg с. 68–74"
created: 2026-12-16
tags: [section]
---

# §02.03 Ранг матриці

*Rank of a matrix* · 2. Начала лінійної алгебри · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.02.02 Basis and dimension of a vector space|§02.02]] · паралельно в аналізі: [[an.03.09 Differentiable manifolds#^thm-constant-rank|теорема про сталий ранг]]

Джерело: Вінберг, «Курс алгебры», с. 68–74. Сторінки: `uv run mathkit section al.02.03 --render`.

> [!en] In a nutshell
> The **rank** of a system of vectors is the dimension of its span. The rank of a matrix, $\operatorname{rk}A$, is the rank of its rows. Elementary row operations preserve the row span, so $\operatorname{rk}A$ equals the number of nonzero rows of *any* echelon form (Proposition 1). This answers the question left open in §1: the number of free unknowns is well defined. The results of §1 become rank statements:
> - **Kronecker–Capelli**: $AX=B$ is consistent iff $\operatorname{rk}A=\operatorname{rk}\tilde A$;
> - a consistent system is determinate iff $\operatorname{rk}A=n$;
> - solutions of the homogeneous system form a space of dimension $n-\operatorname{rk}A$ (a *fundamental system of solutions*).
>
> Row operations preserve linear relations among *columns* (Proposition 2), and the pivot columns of an echelon matrix are independent (Proposition 3). Hence **row rank = column rank** (Theorem 4), and the pivot columns of the original $A$ form a maximal independent set of columns. Further:
> - $\operatorname{rk}AB\le\min(\operatorname{rk}A,\operatorname{rk}B)$ (Theorem 5);
> - a square matrix is nondegenerate ($\operatorname{rk}=n$) iff the system is determinate (Theorem 6), iff the matrix is invertible (Theorem 7); the inverse is computed by Gauss–Jordan on $[A\mid E]$;
> - if $A$ is degenerate, neither $AX=E$ nor $YA=E$ is solvable.
>
> Beyond the book: Sylvester's inequality, numerical rank and the SVD (Eckart–Young), and rank-$k$ structure in ML (LoRA, matrix completion).

## Навіщо цей розділ

Ранг — головна числова характеристика матриці. Він каже, скільки незалежної інформації в даних, скільки рівнянь системи справді різні, яка розмірність образу й ядра лінійного відображення. У §1 ми бачили, що метод Гаусса дає кількість сходинок $r$, але чи не залежить вона від способу зведення — лишалося відкритим. Тепер, з розмірністю ([[al.02.02 Basis and dimension of a vector space|§02.02]]), відповідь проста: $r=\dim\langle\text{рядки}\rangle$ — інваріант.

Головний «дивний» факт параграфа — **ранг рядків дорівнює рангу стовпців** (теорема 4). Рядки й стовпці живуть у різних просторах ($K^n$ і $K^m$), їхні оболонки зазвичай різні, а розмірності однакові. З цього випливає вся двоїстість лінійної алгебри: транспонування, спряжені відображення, «$\dim\ker+\operatorname{rk}=n$».

Прикладний бік — **низький ранг**. Майже вся сучасна обробка даних спирається на те, що великі матриці добре наближаються матрицями малого рангу:
- рекомендаційні системи (matrix completion);
- стиснення зображень і моделей;
- LoRA;
- POD/DMD у Scientific ML;
- латентні фактори в статистиці.

Але точний ранг у плаваючій комі — нестійка величина, тому на практиці працюють із **чисельним рангом** через сингулярні числа.

Що варто винести:
1. $\operatorname{rk}A$ = кількість сходинок будь-якого ступінчастого вигляду = ранг рядків = ранг стовпців.
2. Кронекер — Капеллі: $\operatorname{rk}A=\operatorname{rk}\tilde A$ ⇔ сумісність. Розмірність розв'язків однорідної системи дорівнює $n-\operatorname{rk}A$.
3. Квадратна $A$: невироджена ⇔ система визначена ⇔ $A$ оборотна. $A^{-1}$ — Гаусс — Жордан на $[A\mid E]$.

## Розбір

### Ранг і ступінчастий вигляд (с. 68–69)

> [!def] Означення 1 · с. 68 · *Rank*
> **Ранг системи векторів** — розмірність її лінійної оболонки. **Ранг матриці** $\operatorname{rk}A$ — ранг системи її рядків.
>
> *Спирається на:* [[al.02.02 Basis and dimension of a vector space#^thm-dimension|розмірність]]

^def-rank

Системи $\{a_i\}$ і $\{b_j\}$ **еквівалентні**, якщо кожен вектор однієї виражається через іншу, тобто $\langle a_i\rangle=\langle b_j\rangle$. Ранги еквівалентних систем рівні. Рядки матриці після елементарного перетворення виражаються через рядки до нього, і навпаки, бо перетворення оборотне ([[al.02.01 Systems of linear equations#^prop-equivalent|§1]]). Отже **елементарні перетворення рядків не змінюють рангу**.

> [!thm] Пропозиція 1 · с. 69 · *Rank via echelon form*
> Ранг матриці дорівнює кількості ненульових рядків будь-якої ступінчастої матриці, до якої вона зводиться елементарними перетвореннями рядків.
>
> *Спирається на:* [[#^def-rank|означення 1]] · [[al.02.01 Systems of linear equations#^thm-echelon|теорема 1 §1]] · [[al.02.01 Systems of linear equations#^def-echelon|ступінчаста матриця]]

^prop-rank-echelon

> [!proof]- Доведення
> 1. Ранг не змінюється при елементарних перетвореннях — *абзац вище*. Отже досить довести, що ненульові рядки ступінчастої матриці незалежні.
> 2. Нехай $\sum_{i\le r}\lambda_i\cdot(\text{рядок }i)=0$. Координата $j_1$: у цьому стовпці ненульовий лише $a_{1j_1}$ — *ступінчастість: нижче ведучого нулі*. Тож $\lambda_1a_{1j_1}=0$, і $\lambda_1=0$.
> 3. Координата $j_2$ з урахуванням $\lambda_1=0$: $\lambda_2a_{2j_2}=0$, тож $\lambda_2=0$. І так далі — *індукція по сходинках*.

**Наслідок.** Кількість сходинок не залежить від способу зведення. Тест `test_prop1_rank_invariant` застосовує випадкові перетворення і порівнює з `numpy.linalg.matrix_rank`.

### Системи рівнянь мовою рангу (с. 69–70)

> [!thm] Теорема 1 (Кронекер — Капеллі) · с. 69 · *Rouché–Capelli theorem*
> Система лінійних рівнянь сумісна ⇔ ранг матриці коефіцієнтів дорівнює рангу розширеної матриці.
>
> *Спирається на:* [[#^prop-rank-echelon|пропозиція 1]] · [[al.02.01 Systems of linear equations#^thm-three-cases|три випадки §1]]

^thm-kronecker-capelli

> [!thm] Теорема 2 · с. 69 · *Determinate systems*
> Сумісна система визначена ⇔ $\operatorname{rk}A=n$ (кількість невідомих).
>
> *Спирається на:* [[#^prop-rank-echelon|пропозиція 1]] · [[al.02.01 Systems of linear equations#^thm-three-cases|три випадки §1]]

^thm-determinate

Обидві — переклад «трьох випадків» §1: $r=\operatorname{rk}A$, $\tilde r=\operatorname{rk}\tilde A$ за пропозицією 1. Геометричний сенс теореми 1: $AX=B$ сумісна ⇔ $B\in\langle\text{стовпці }A\rangle$ ⇔ додавання стовпця $B$ не збільшує розмірності оболонки стовпців. Що ранг стовпців дорівнює рангу рядків, буде доведено в теоремі 4. Тест `test_theorems1_2_kronecker_capelli` перевіряє обидві теореми перебором над $\mathbb F_p$.

![[al.02.03-kronecker-capelli.svg]]

> [!thm] Теорема 3 · с. 69 · *Dimension of the solution space*
> Розмірність простору розв'язків однорідної системи з $n$ невідомими і матрицею $A$ дорівнює $n-\operatorname{rk}A$.
>
> *Спирається на:* [[#^prop-rank-echelon|пропозиція 1]] · [[al.02.01 Systems of linear equations#^thm-structure|теорема 3 §1]] · [[al.02.02 Basis and dimension of a vector space#^def-basis|базис]]

^thm-nullity

> [!proof]- Доведення (с. 69–70)
> 1. Зводимо до ступінчастого вигляду: ненульових рівнянь $r=\operatorname{rk}A$ — *[[#^prop-rank-echelon|пропозиція 1]]*. Загальний розв'язок (з точністю до нумерації) $x_i=\sum_kc_{ik}x_{r+k}$, $i\le r$ (11).
> 2. Даємо по черзі одній вільній невідомій значення 1, іншим 0: розв'язки $u_1,\dots,u_{n-r}$, $u_k=(c_{1k},\dots,c_{rk},0,\dots,1,\dots,0)$.
> 3. **Породжують**: $u=\sum\lambda_ku_k$ — розв'язок зі значеннями вільних $\lambda_k$. Головні однозначно визначаються вільними (11), тож **кожен** розв'язок має такий вигляд.
> 4. **Незалежні**: якщо $\sum\lambda_ku_k=0$, то координати вільних невідомих — це $\lambda_k$, тож усі $\lambda_k=0$.
> 5. Отже $u_1,\dots,u_{n-r}$ — базис, і $\dim=n-r$ — *[[al.02.02 Basis and dimension of a vector space#^def-basis|означення базису]]*.

Будь-який базис простору розв'язків однорідної системи — **фундаментальна система розв'язків** (*fundamental system of solutions*). Доведення дає спосіб її побудови: так працює `G.null_space`. Lean: `Atlas.Al0203.rank_nullity` — у формі $\operatorname{rk}A+\dim\ker A=n$ (теорема про ранг і дефект, *rank–nullity*).

![[al.02.03-rank-nullity.svg]]

### Ранг рядків = ранг стовпців (с. 70–72)

Лінійна залежність $\sum\lambda_j\cdot(\text{стовпець }j)=0$ — це розв'язок $(\lambda_1,\dots,\lambda_n)$ однорідної системи з матрицею $A$. Елементарні перетворення рядків не змінюють розв'язків ([[al.02.01 Systems of linear equations#^prop-equivalent|§1]]). Звідси:

> [!thm] Пропозиція 2 і наслідок · с. 71 · *Row operations preserve column relations*
> Лінійні залежності між стовпцями матриці не змінюються при елементарних перетвореннях рядків. Отже не змінюється й ранг системи стовпців. Більше того, якщо стовпці з номерами $J$ утворюють максимальну незалежну систему стовпців до перетворення, то ті самі номери утворюють її і після.
>
> *Спирається на:* [[al.02.01 Systems of linear equations#^prop-equivalent|еквівалентність систем]] · [[al.02.02 Basis and dimension of a vector space#^prop-maximal|максимальна незалежна система]]

^prop-columns

> [!thm] Пропозиція 3 · с. 71 · *Column rank of an echelon matrix*
> Ранг системи стовпців ступінчастої матриці дорівнює кількості її ненульових рядків.
>
> *Спирається на:* [[al.02.02 Basis and dimension of a vector space#^thm-monotone|теорема 4 §2]] · [[al.02.01 Systems of linear equations#^thm-three-cases|три випадки §1]]

^prop-echelon-columns

> [!proof]- Доведення
> 1. Нульові рядки можна викинути — *вони не впливають на залежності між стовпцями*. Тоді стовпці лежать у $K^r$, і їхній ранг $\le r$ — *[[al.02.02 Basis and dimension of a vector space#^thm-monotone|теорема 4 §2]]*.
> 2. **Ведучі стовпці $j_1,\dots,j_r$ незалежні.** Їхня нетривіальна залежність — це ненульовий розв'язок однорідної системи з матрицею $A$, у якому всі вільні невідомі дорівнюють нулю. Але вільні однозначно визначають головні, тож такий розв'язок нульовий — *випадок 3 §1*.
> 3. Отже ранг стовпців дорівнює $r$.

> [!thm] Теорема 4 · с. 72 · *Row rank = column rank*
> Ранг системи рядків будь-якої матриці дорівнює рангу системи її стовпців: $\operatorname{rk}A=\operatorname{rk}A^\top$.
>
> *Спирається на:* [[#^prop-rank-echelon|пропозиція 1]] · [[#^prop-columns|пропозиція 2]] · [[#^prop-echelon-columns|пропозиція 3]]

^thm-row-column

> [!proof]- Доведення
> Зведемо $A$ до ступінчастого $R$. Ранг рядків $A$ = кількість ненульових рядків $R$ — *[[#^prop-rank-echelon|пропозиція 1]]*. Ранг стовпців $A$ = ранг стовпців $R$ — *[[#^prop-columns|пропозиція 2]]* — = кількість ненульових рядків $R$ — *[[#^prop-echelon-columns|пропозиція 3]]*.

**Практичний рецепт** (с. 72): якщо ведучі елементи ступінчастого вигляду стоять у стовпцях $j_1,\dots,j_r$, то стовпці **вихідної** матриці $A$ з цими номерами утворюють максимальну незалежну систему стовпців. Код: `G.column_basis`. Для **рядків** такого рецепта немає: залежності між рядками перетворення рядків **не** зберігають. Наприклад, після перестановки $2\leftrightarrow3$ у $\left(\begin{smallmatrix}1&0\\2&0\\0&1\end{smallmatrix}\right)$ пропорційні вже інші рядки (тест `test_row_dependencies_do_not_survive`).

Lean: `Atlas.Al0203.rank_transpose'`. У mathlib `Matrix.rank` означений як ранг **стовпців** (розмірність образу $x\mapsto Ax$), тож теорема 4 там — `Matrix.rank_transpose`.

![[al.02.03-row-column.svg]]

> [!gap] Чому теорема 4 неочевидна
> Оболонки рядків ($\subset K^n$) і стовпців ($\subset K^m$) — підпростори **різних** просторів, і для $m\ne n$ між ними немає природного ізоморфізму. Вінберг доводить рівність розмірностей «обчислювально», через ступінчастий вигляд. Концептуальне пояснення — двоїстість: $\operatorname{rk}A=\dim\operatorname{im}A$, а простір рядків — це $(\ker A)^\perp$ у спряженому просторі. Тоді $\dim(\ker A)^\perp=n-\dim\ker A=\dim\operatorname{im}A$ за теоремою 3. На рисунку ядро справді ортогональне до рядків (над $\mathbb R$ зі стандартним скалярним добутком).

^gap-duality

**Зауваження 1.** Елементарні перетворення **стовпців** — множення справа на елементарні матриці. За теоремою 4 вони теж не змінюють рангу. Поєднуючи перетворення рядків і стовпців, будь-яку матрицю рангу $r$ можна звести до $\left(\begin{smallmatrix}E_r&0\\0&0\end{smallmatrix}\right)$ — **нормальна форма** за еквівалентністю. Отже ранг — єдиний інваріант матриці відносно $A\mapsto UAV$ з оборотними $U,V$.

### Ранг добутку (с. 72–73)

> [!thm] Теорема 5 · с. 72 · *Rank of a product*
> $\operatorname{rk}(AB)\le\min(\operatorname{rk}A,\operatorname{rk}B)$.
>
> *Спирається на:* [[al.01.08 The matrix algebra#^def-matrix-product|добуток матриць]] · [[#^thm-row-column|теорема 4]] · [[al.02.02 Basis and dimension of a vector space#^thm-monotone|монотонність розмірності]]

^thm-product

> [!proof]- Доведення
> 1. $c_{ik}=\sum_ja_{ij}b_{jk}$. При фіксованому $i$: $i$-й рядок $C$ — комбінація рядків $B$ з коефіцієнтами з $i$-го рядка $A$. Отже $\langle\text{рядки }C\rangle\subset\langle\text{рядки }B\rangle$, і $\operatorname{rk}C\le\operatorname{rk}B$ — *[[al.02.02 Basis and dimension of a vector space#^thm-monotone|монотонність]]*.
> 2. При фіксованому $k$: $k$-й стовпець $C$ — комбінація стовпців $A$. Тож $\operatorname{rk}C\le$ ранг стовпців $A$ $=\operatorname{rk}A$ — *[[#^thm-row-column|теорема 4]]*.

Lean: `Atlas.Al0203.rank_mul_le`. Знизу ранг добутку оцінює **нерівність Сильвестра** $\operatorname{rk}AB\ge\operatorname{rk}A+\operatorname{rk}B-n$, де $n$ — «внутрішній» розмір (тест `test_theorem5_rank_of_product`). Вона випливає з теореми 3: $\dim\ker(AB)\le\dim\ker A+\dim\ker B$.

### Квадратні матриці: невиродженість і оборотність (с. 73–74)

> [!def] Означення 2 · с. 73 · *Nondegenerate matrix*
> Квадратна матриця $A$ порядку $n$ **невироджена**, якщо $\operatorname{rk}A=n$, тобто її рядки (рівносильно — стовпці) лінійно незалежні.
>
> *Спирається на:* [[#^def-rank|ранг]] · [[#^thm-row-column|теорема 4]]

^def-nondegenerate

> [!thm] Теорема 6 · с. 73 · *Square systems*
> Квадратна система визначена (має єдиний розв'язок) ⇔ її матриця коефіцієнтів невироджена.
>
> *Спирається на:* [[#^thm-determinate|теорема 2]] · [[#^thm-kronecker-capelli|теорема 1]]

^thm-square-system

Зверніть увагу: при невиродженій $A$ система сумісна **для будь-якої** правої частини, бо $\operatorname{rk}\tilde A\le n=\operatorname{rk}A$.

> [!thm] Теорема 7 · с. 73 · *Invertible ⇔ nondegenerate*
> Квадратна матриця оборотна ⇔ вона невироджена.
>
> *Спирається на:* [[#^thm-product|теорема 5]] · [[#^thm-square-system|теорема 6]] · [[al.01.08 The matrix algebra#^thm-associativity|асоціативність]] · [[al.01.03 Rings and fields#^def-invertible|оборотний елемент кільця]]

^thm-invertible

> [!proof]- Доведення (с. 73–74)
> 1. **⇒**: $AA^{-1}=E$ і $\operatorname{rk}E=n$, тож $n\le\operatorname{rk}A$ — *[[#^thm-product|теорема 5]]*.
> 2. **⇐, права обернена**: $AX=E$ — це $n$ систем $AX_k=E_k$ (стовпці) з невиродженою матрицею. Кожна має єдиний розв'язок — *[[#^thm-square-system|теорема 6]]*. Отже є єдина $B$ з $AB=E$.
> 3. **Ліва обернена**: $YA=E\iff A^\top Y^\top=E$, і $A^\top$ невироджена — *[[#^thm-row-column|теорема 4]]*. Є єдина $C$ з $CA=E$.
> 4. **Збіг**: $B=(CA)B=C(AB)=C$ — *асоціативність*. Отже $B=C=A^{-1}$.

Lean: `Atlas.Al0203.rank_of_invertible`, `Atlas.Al0203.invertible_of_rank` — останнє через «$\det A=0\Rightarrow\exists v\ne0$, $Av=0$» і теорему 3.

**Практичний спосіб (метод Гаусса — Жордана).** Розв'язуємо $AX=E$ — $n$ систем зі спільною матрицею — одночасно: зводимо $[A\mid E]$ до $[E\mid A^{-1}]$. Права половина «накопичує» добуток елементарних матриць, що зводять $A$ до $E$, тобто $A^{-1}$ ([[al.02.01 Systems of linear equations#^thm-elementary-matrices|§1]]).

> [!example] Приклад 1 · с. 74
> $$\left(\begin{array}{cc|cc}1&2&1&0\\3&5&0&1\end{array}\right)\to\left(\begin{array}{cc|cc}1&2&1&0\\0&-1&-3&1\end{array}\right)\to\left(\begin{array}{cc|cc}1&0&-5&2\\0&1&3&-1\end{array}\right),\qquad A^{-1}=\begin{pmatrix}-5&2\\3&-1\end{pmatrix}.$$
>
> *Спирається на:* [[#^thm-invertible|теорема 7]]

^ex-inverse

Lean: `Atlas.Al0203.example1`; тест `test_example1_inverse`.

![[al.02.03-gauss-jordan.webp]]

> [!thm] Зауваження 2 · с. 74 · *One-sided inverses*
> Доведення теореми 7 дає більше: якщо $A$ вироджена, то **жодне** з рівнянь $AX=E$, $YA=E$ не має розв'язку. Якщо невироджена — кожне має єдиний розв'язок, і вони збігаються. Апріорі можна було б припустити, що одне розв'язне, а інше ні.
>
> *Спирається на:* [[#^thm-invertible|теорема 7]] · [[#^thm-product|теорема 5]]

^rem-one-sided

Для **неквадратних** матриць це не так: $\left(\begin{smallmatrix}1&0\end{smallmatrix}\right)$ має праву обернену $\left(\begin{smallmatrix}1\\0\end{smallmatrix}\right)$, але не ліву. А в нескінченновимірному світі оператор зсуву на $\ell^2$ має ліву обернену, але не праву ([[an.02.14 Series in normed spaces#^def-invertible|оборотність у банаховій алгебрі]]). Квадратність і скінченна розмірність тут суттєві.

**Контрприклад на умову «поле».** Над $\mathbb Z$ матриця $\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$ має повний ранг, але оберненої з **цілими** елементами немає ($\det=-2$ не оборотний у $\mathbb Z$). Над кільцем оборотність визначає оборотність визначника (§02.04), а не ранг. Lean `Atlas.Al0203.not_invertible_over_Z`.

## Приклади й контрприклади

| Твердження | Умова | Що буде без неї |
|---|---|---|
| пропозиція 2 | перетворення **рядків** | залежності між **рядками** не зберігаються |
| рецепт «ведучі стовпці» | стовпці **вихідної** $A$ | стовпці ступінчастої $R$ мають ту саму структуру залежностей, але інші вектори: $\langle\text{стовпці }R\rangle\ne\langle\text{стовпці }A\rangle$ |
| теорема 7 | квадратна матриця | $(1\ 0)$: права обернена є, лівої немає |
| теорема 7 | поле | над $\mathbb Z$: $\operatorname{rk}=n$, але оберненої немає |
| теорема 5, рівність | — | $E_{11}E_{22}=0$: ранги 1 і 1, добуток 0 |
| задача 1, рівність | — | $A+(-A)=0$: $0<\operatorname{rk}A+\operatorname{rk}A$ |
| ранг як функція елементів | точна арифметика | у float збурення $10^{-12}$ робить ранг повним (тест `test_numerical_rank_is_unstable`) |

## Застосування

> [!ml] ML/DL: низький ранг усюди
> **LoRA**: оновлення ваг $\Delta W=BA$ з $B\in\mathbb R^{d\times r}$, $A\in\mathbb R^{r\times k}$ має $\operatorname{rk}\le r$ за теоремою 5. Параметрів $r(d+k)$ замість $dk$. **Увага** в трансформерах: $QK^\top$ має ранг $\le d_{head}$, що обмежує виразність голови («low-rank bottleneck»). **Matrix completion** (рекомендації, Netflix prize): серед матриць, що збігаються з відомими елементами, шукаємо матрицю найменшого рангу. Опуклою релаксацією є ядерна норма $\sum\sigma_i$. **Стиснення моделей**: обрізаний SVD шарів.

> [!ml] Scientific ML: редуковані моделі
> Матриця знімків розв'язку PDE ($n_{space}\times n_{time}$) зазвичай має швидко спадні сингулярні числа. POD-базис — перші $k$ лівих сингулярних векторів, а Галеркін-проєкція на нього дає модель розміру $k\ll n$. DMD шукає оператор низького рангу, що переводить знімок у наступний. Теорема Еккарта — Янга (тест `test_eckart_young`) гарантує оптимальність обрізаного SVD. Чисельний ранг з порогом шуму визначає, скільки мод взяти.

> [!ml] Статистика й обробка сигналів
> Ранг матриці плану в регресії: $\operatorname{rk}X<p$ означає мультиколінеарність, і коефіцієнти не визначені однозначно (теорема 2). Ступені свободи залишків — $n-\operatorname{rk}X$ (теорема 3). Ранг ганкелевої матриці сигналу дорівнює кількості експонент у ньому (задача 3). На цьому стоять методи Проні, ESPRIT, MUSIC (оцінювання частот) і singular spectrum analysis.

> [!ml] Керування й робототехніка
> Критерій керованості Калмана: система $\dot x=Ax+Bu$ керована ⇔ $\operatorname{rk}[B,AB,\dots,A^{n-1}B]=n$. Спостережуваність — двоїсто, через транспоновані матриці (теорема 4!). Ранг якобіана маніпулятора падає в **сингулярних конфігураціях**, де робот втрачає ступінь свободи руху. Це та сама «напівнеперервність рангу», що на рисунку задачі 2.

> [!ml] Бази даних і CS
> Ранг над $\mathbb F_2$ — у мережевому кодуванні (отримувач декодує, коли ранг отриманих пакетів $=k$) і в обчисленні розмірності циклів графа. **Комунікаційна складність**: логарифм рангу матриці комунікації — нижня оцінка детермінованої складності (гіпотеза log-rank). Ранг тензора, на відміну від матриці, NP-складний, і через це складна задача швидкого множення матриць ($\omega$).

## Термінологія

| Українською | English | Русский (Винберг) | Français |
|---|---|---|---|
| ранг системи векторів / матриці | rank of a family / matrix | ранг системы векторов / матрицы | rang |
| еквівалентні системи векторів | equivalent families | эквивалентные системы векторов | familles équivalentes |
| теорема Кронекера — Капеллі | Rouché–Capelli (Kronecker–Capelli) theorem | теорема Кронекера — Капелли | théorème de Rouché–Fontené |
| фундаментальна система розв'язків | fundamental system of solutions (null-space basis) | фундаментальная система решений | système fondamental de solutions |
| ранг рядків / стовпців | row / column rank | ранг системы строк / столбцов | rang des lignes / colonnes |
| невироджена матриця | nonsingular (nondegenerate) matrix | невырожденная матрица | matrice inversible (non singulière) |
| обернена матриця | inverse matrix | обратная матрица | matrice inverse |
| метод Гаусса — Жордана | Gauss–Jordan elimination | (метод Гаусса для $[A\mid E]$) | méthode de Gauss–Jordan |
| теорема про ранг і дефект | rank–nullity theorem | (теорема 3) | théorème du rang |

> [!verify] Терміни
> Зі скану: «Рангом системы векторов», «эквивалентными», «теорема Кронекера––Капелли», «фундаментальной системой решений», «невырожденной», «обратной матрице». Назва «Гаусса — Жордана» у Вінберга відсутня, це наш термін.

^verify-terms-rank

> [!verify] с. 74, приклад 1
> Перевірте проміжну матрицю: після віднімання від 2-го рядка 1-го × 3 права частина — $(-3,1)$. Тоді, віднявши від 1-го рядка 2-й × 2 і помноживши 2-й на $-1$, отримуємо $(-5,2;\ 3,-1)$. Lean `Atlas.Al0203.example1` підтверджує відповідь.

^verify-p74-example

## Код і тести

- Математика: `src/mathkit/core/gauss.py`, розділ «Ранг і обернена матриця».
  - Точні обчислення: `rank`, `transpose`, `column_basis`, `inverse` (Гаусс — Жордан), `is_nondegenerate`.
  - Плаваюча кома: `numerical_rank` (поріг на сингулярні числа), `best_rank_k` (Еккарт — Янг).
  - Залежність систем векторів — у `core/bases.py`.
- Тести: `tests/theorems/test_al_02_03_rank.py` — 22 тести.
- Рисунки: `src/mathkit/figures/algebra/al_02_rank.py`.

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch02/Rank.lean`
> - теорема 3 (ранг + дефект = $n$): `Atlas.Al0203.rank_nullity`;
> - теорема 4: `Atlas.Al0203.rank_transpose'`;
> - теорема 5: `Atlas.Al0203.rank_mul_le`;
> - теорема 7: `Atlas.Al0203.rank_of_invertible`, `Atlas.Al0203.invertible_of_rank`;
> - приклад 1: `Atlas.Al0203.example1`;
> - контрприклад над $\mathbb Z$: `Atlas.Al0203.not_invertible_over_Z`.

## Вправи

**1.** Доведіть, що $\operatorname{rk}A=1$ ⇔ $A=uv^\top$ для ненульових стовпця $u$ і рядка $v^\top$.

> [!solution]-
> Якщо $\operatorname{rk}A=1$, усі рядки пропорційні одному ненульовому $v^\top$: рядок $i$ дорівнює $u_iv^\top$, тобто $A=uv^\top$ — *[[#^def-rank|означення рангу]]*. Навпаки, рядки $uv^\top$ — кратні $v^\top$, і хоча б один ненульовий. Тест `test_rank_one_is_outer_product`.

**2.** Знайдіть фундаментальну систему розв'язків $x_1+x_2+x_3+x_4=0$.

> [!solution]-
> $\operatorname{rk}=1$, $n=4$, тож $\dim=3$ — *[[#^thm-nullity|теорема 3]]*. Головна $x_1$, вільні $x_2,x_3,x_4$: $u_1=(-1,1,0,0)$, $u_2=(-1,0,1,0)$, $u_3=(-1,0,0,1)$.

**3.** Доведіть: якщо $AB=0$ ($A$ — $m\times n$, $B$ — $n\times p$), то $\operatorname{rk}A+\operatorname{rk}B\le n$.

> [!solution]-
> Стовпці $B$ лежать у $\ker A$, тож $\operatorname{rk}B\le\dim\ker A=n-\operatorname{rk}A$ — *[[#^thm-nullity|теорема 3]]*, *[[#^thm-row-column|теорема 4]]*. Це mathlib `Matrix.rank_add_rank_le_card_of_mul_eq_zero`.

**4.** Чому не можна знаходити максимальну незалежну систему **рядків** за ведучими елементами ступінчастого вигляду?

> [!solution]-
> Перестановки рядків змінюють їхні номери, а перетворення типу 1 підміняють рядки їхніми комбінаціями. Ненульові рядки $R$ — базис оболонки рядків $A$, але це не рядки $A$. Правильний спосіб — застосувати рецепт до $A^\top$ — *[[#^thm-row-column|теорема 4]]*.

**5.** Доведіть, що для квадратних $A,B$ з $AB=E$ автоматично $BA=E$.

> [!solution]-
> $n=\operatorname{rk}E\le\operatorname{rk}A$ — *[[#^thm-product|теорема 5]]*, тож $A$ невироджена й оборотна — *[[#^thm-invertible|теорема 7]]*. Тоді $B=A^{-1}AB=A^{-1}$ і $BA=E$. Для неквадратних і в нескінченній розмірності це хибно (зсув на $\ell^2$).

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Ранг суми (задача 1 Вінберга)

Доведіть, що $\operatorname{rk}(A+B)\le\operatorname{rk}A+\operatorname{rk}B$. Наведіть приклад рівності.

> [!solution]- Розв'язок
> 1. Кожен рядок $A+B$ — сума рядка $A$ і рядка $B$. Тож $\langle\text{рядки }A+B\rangle\subset\langle\text{рядки }A\rangle+\langle\text{рядки }B\rangle$.
> 2. Сума підпросторів $U+W$ породжується об'єднанням базисів $U$ і $W$, тож $\dim(U+W)\le\dim U+\dim W$ — *[[al.02.02 Basis and dimension of a vector space#^thm-basis-exists|теорема 1 §2]]*, з базису породжувальної множини.
> 3. Звідси $\operatorname{rk}(A+B)\le\operatorname{rk}A+\operatorname{rk}B$ — *[[al.02.02 Basis and dimension of a vector space#^thm-monotone|монотонність]]*.
> 4. Рівність: $E_{11}+E_{22}=E$ (ранги $1+1=2$). Строга: $A+(-A)=0$.
>
> **Відповідь:** нерівність доведено; рівність досягається, коли оболонки рядків (і стовпців) перетинаються лише по нулю. Тести `test_problem1_rank_of_sum`, `test_problem1_equality_and_strict`.

### Задача 2. Ранг з параметром

Знайдіть ранг $A_\lambda=\left(\begin{smallmatrix}1&1&\lambda\\1&\lambda&1\\\lambda&1&1\end{smallmatrix}\right)$ залежно від $\lambda$.

> [!solution]- Розв'язок
> 1. Віднімаємо 1-й рядок від 2-го і $\lambda\times$1-й від 3-го: $\left(\begin{smallmatrix}1&1&\lambda\\0&\lambda-1&1-\lambda\\0&1-\lambda&1-\lambda^2\end{smallmatrix}\right)$.
> 2. Додаємо 2-й рядок до 3-го: третій рядок стає $(0,0,(1-\lambda)+(1-\lambda^2))=(0,0,(1-\lambda)(2+\lambda))$.
> 3. Ступінчастий вигляд: при $\lambda\ne1,-2$ — три сходинки, ранг 3. При $\lambda=-2$ третій рядок нульовий, а другий — ні: ранг 2. При $\lambda=1$ нульові і 2-й, і 3-й: ранг 1 — *[[#^prop-rank-echelon|пропозиція 1]]*.
> 4. Неперервна картина: $A_\lambda$ симетрична, власний вектор $(1,1,1)$ дає власне значення $\lambda+2$, а два інші в сумі дають $\operatorname{tr}A_\lambda-(\lambda+2)=0$ і в добутку з ним — $\det A_\lambda=-(\lambda-1)^2(\lambda+2)$. Отже це $\pm(\lambda-1)$, і сингулярні числа — $|\lambda+2|,|\lambda-1|,|\lambda-1|$. Ранг «падає» там, де вони нульові.
>
> **Відповідь:** $\operatorname{rk}A_\lambda=3$ при $\lambda\ne1,-2$; $2$ при $\lambda=-2$; $1$ при $\lambda=1$. Тест `test_problem2_rank_with_parameter`.
>
> ![[al.02.03-parameter.svg]]

### Задача 3. Ранг ганкелевих матриць

Нехай $f$ — многочлен степеня $d$, $n\ge d+1$, і $H=(f(i+j))_{i,j=0}^{n-1}$. Доведіть, що $\operatorname{rk}H=d+1$.

> [!solution]- Розв'язок
> 1. $f(i+j)=\sum_kc_k(i+j)^k=\sum_k c_k\sum_{s}\binom ks i^sj^{k-s}$. Отже $H=\sum_{s,t\le d}m_{st}\,(i^s)_i\,(j^t)_j^\top$, тобто $H=V_iMV_j^\top$, де $V$ — матриця Вандермонда $n\times(d+1)$ зі стовпцями $(i^s)$, а $M$ — $(d+1)\times(d+1)$.
> 2. $\operatorname{rk}H\le\operatorname{rk}M\le d+1$ — *[[#^thm-product|теорема 5]]*.
> 3. $M$ «антитрикутна»: $m_{st}=0$ при $s+t>d$ і $m_{s,d-s}=c_d\binom ds\ne0$, тож невироджена. $V$ ($n\times(d+1)$, вузли $0,\dots,n-1$ різні, $n\ge d+1$) має ранг $d+1$ — Вандермонд.
> 4. $\operatorname{rk}(VM)=d+1$, бо $V=(VM)M^{-1}$ і *теорема 5* працює в обидва боки. Нерівність Сильвестра для $(VM)\cdot V^\top$ дає $\operatorname{rk}H\ge(d+1)+(d+1)-(d+1)=d+1$.
>
> **Відповідь:** $\operatorname{rk}H=d+1$ (при $n<d+1$ лише $\operatorname{rk}H\le n$). Так методи Проні / SSA визначають «кількість компонент» сигналу. Тест `test_problem3_hankel_rank`.
>
> ![[al.02.03-low-rank.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p74-example|приклад 1]], [[#^verify-terms-rank|терміни]].
- [ ] Доведення: [[#^prop-rank-echelon|пропозиція 1]], [[#^thm-nullity|теорема 3]], [[#^prop-echelon-columns|пропозиція 3]], [[#^thm-invertible|теорема 7]].
- [ ] Наші доповнення: [[#^gap-duality|двоїстість і теорема 4]], нерівність Сильвестра, нормальна форма $UAV$.

## Відкриті питання

- #q Ранг як інваріант відносно $A\mapsto UAV$ (нормальна форма) — чи з'явиться він у Вінберга явно (еквівалентність матриць, лінійні відображення в гл. 5)?
- #q Ранг тензора і зв'язок з $\omega$ множення матриць — чи є в книзі тензорні добутки?
