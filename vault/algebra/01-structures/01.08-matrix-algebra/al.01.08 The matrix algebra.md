---
type: section
node: al.01.08
src: "vinberg с. 41–47"
created: 2026-12-16
tags: [section]
---

# §01.08 Алгебра матриць

*The matrix algebra* · 1. Алгебраїчні структури · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.01.07 Algebras|§01.07]] · паралельно в аналізі: [[an.02.14 Series in normed spaces#^def-invertible|оборотні елементи банахової алгебри]]

Джерело: Вінберг, «Курс алгебры», с. 41–47. Сторінки: `uv run mathkit section al.01.08 --render`.

> [!en] In a nutshell
> $m\times n$ matrices over $K$ form a vector space $K^{m\times n}\cong K^{mn}$. The product of an $m\times n$ and an $n\times p$ matrix is $c_{ik}=\sum_ja_{ij}b_{jk}$ ("row by column"). Vinberg motivates it by *substitution*: if $y=Ax$ and $x=Bz$, then $y=(AB)z$. The product is associative (9), has the identity $E$ (10), and is distributive and compatible with scalars (11)–(12). So square matrices form an associative algebra with unity $L_n(K)$. For $n\ge2$ it has "negative" properties: it is not commutative ($E_{11}E_{12}=E_{12}$, $E_{12}E_{11}=0$), has zero divisors and nilpotents ($E_{12}^2=0$), and has nonzero non-invertible elements. Problems: matrix units $E_{ij}E_{kl}=\delta_{jk}E_{il}$; the center is the scalars $\lambda E$; $\mathbb C$ and $\mathbb H$ as matrix subalgebras. Transpose: $(AB)^\top=B^\top A^\top$. Remark: everything works over a commutative ring ($\mathbb Z$, $\mathbb Z_n$). Beyond the book: matrices as linear maps of the plane, associativity as a cost optimisation (matrix chains, linear attention), Fibonacci via $F^n$.

## Навіщо цей розділ

Матриці з'являються в усій математиці: таблиці коефіцієнтів систем рівнянь, лінійні перетворення, графи, ланцюги Маркова, ваги нейромереж. Вінберг вводить їх як найважливіший приклад асоціативної алгебри з [[al.01.07 Algebras|§01.07]]. Головне питання параграфа: **чому добуток саме такий?** «Рядок на стовпчик» здається довільним, поки не побачиш, що це **підстановка однієї лінійної заміни змінних в іншу**, тобто композиція. З цієї інтерпретації одразу випливають асоціативність (композиція відображень асоціативна) і некомутативність (порядок дій важливий).

Друге, що варто винести: $L_n(K)$ — «погане» кільце. Воно некомутативне, має дільники нуля і нільпотенти, а ненульові елементи не обов'язково оборотні. Усе, що ми звикли робити з числами, з матрицями робити не можна, і контрприклади тут найпростіші: матричні одиниці $E_{ij}$. Нарешті, асоціативність — не лише тотожність, а **алгоритмічна свобода**: дужки можна розставити так, як дешевше. На цьому тримаються оптимізація ланцюжків матриць, зворотне поширення (кільцевий порядок множень у VJP) і «лінійна увага».

Що варто винести:
1. Добуток матриць = композиція лінійних підстановок; формула $c_{ik}=\sum_ja_{ij}b_{jk}$.
2. $L_n(K)$ — асоціативна алгебра з одиницею, але для $n\ge2$ некомутативна і з дільниками нуля.
3. $(AB)^\top=B^\top A^\top$; порядок дужок не змінює результату, але змінює вартість.

## Розбір

### Матриці та їх добуток (с. 41–43) · *Matrices and their product*

Матриця $m\times n$ над $K$ — прямокутна таблиця $A=(a_{ij})$ з $m$ рядків і $n$ стовпчиків. Додавання й множення на число — поелементні. Тому $K^{m\times n}$ — векторний простір, ізоморфний $K^{mn}$ ([[al.01.06 Vector spaces#^def-vector-space|§01.06]]).

> [!def] Добуток матриць · с. 42 · *Matrix product*
> Добуток матриці $A=(a_{ij})$ розміру $m\times n$ на матрицю $B=(b_{jk})$ розміру $n\times p$ — матриця $C=AB$ розміру $m\times p$ з
> $$c_{ik}=\sum_{j=1}^na_{ij}b_{jk}.$$
> Добуток означений лише тоді, коли кількість стовпчиків $A$ дорівнює кількості рядків $B$.
>
> *Спирається на:* [[al.01.06 Vector spaces#^def-vector-space|векторний простір]]

^def-matrix-product

Елемент $c_{ik}$ — «скалярний добуток» $i$-го рядка $A$ на $k$-й стовпчик $B$.

![[al.01.08-row-column.svg]]

**Звідки така формула.** Нехай змінні $y_1,\dots,y_m$ лінійно виражаються через $x_1,\dots,x_n$, а ті — через $z_1,\dots,z_p$:
$$y_i=\sum_ja_{ij}x_j,\qquad x_j=\sum_kb_{jk}z_k.$$
Підставимо: $y_i=\sum_ja_{ij}\sum_kb_{jk}z_k=\sum_k\bigl(\sum_ja_{ij}b_{jk}\bigr)z_k=\sum_kc_{ik}z_k$. Матриця коефіцієнтів результату — саме $AB$. Отже, **добуток матриць відповідає композиції лінійних підстановок**. Тест: `test_substitution_motivation`.

^motivation-substitution

**Приклад 1.** $\begin{pmatrix}1&0&2\\0&-1&3\end{pmatrix}\begin{pmatrix}2&-1\\0&5\\1&1\end{pmatrix}=\begin{pmatrix}4&1\\3&-2\end{pmatrix}$. Lean: `Atlas.Al0108.example1`.

**Приклад 2.** Матриця повороту площини на кут $\alpha$ — $R_\alpha=\begin{pmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{pmatrix}$. Тоді $R_\alpha R_\beta=R_{\alpha+\beta}$: перемноження матриць дає формули косинуса й синуса суми. Lean: `Atlas.Al0108.rotation_mul`; тест `test_example2_rotations`.

![[al.01.08-transformations.svg]]

Рисунок показує ту саму ідею геометрично. Матриця $2\times2$ — лінійне перетворення площини, її стовпці — образи $e_1$ і $e_2$. Добуток $AB$ діє як «спочатку $B$, потім $A$», тож $AB\ne BA$ — це звичайна некомутативність композиції.

![[al.01.08-composition-anim.webp]]

> [!verify] с. 41–43, означення добутку, приклади 1–2
> Звір: формулу $c_{ik}=\sum_ja_{ij}b_{jk}$ і умову на розміри; підстановку $y_i=\sum a_{ij}x_j$, $x_j=\sum b_{jk}z_k$; числа прикладу 1 (результат $\begin{smallmatrix}4&1\\3&-2\end{smallmatrix}$); прикладу 2 — що добуток поворотів на $\alpha$ і $\beta$ є поворотом на $\alpha+\beta$.

^verify-p42-product

### Властивості множення (с. 43–45) · *Properties (9)–(12)*

> [!thm] Асоціативність (9) · с. 43 · *Associativity of the matrix product*
> Якщо добутки означені, то $(AB)C=A(BC)$.
>
> *Спирається на:* [[#^def-matrix-product|добуток матриць]]

^thm-associativity

> [!proof]- Доведення
> 1. **Ліва частина.** $u_{il}=\sum_k(AB)_{ik}c_{kl}=\sum_k\bigl(\sum_ja_{ij}b_{jk}\bigr)c_{kl}=\sum_{j,k}a_{ij}b_{jk}c_{kl}$ — *означення добутку двічі; дистрибутивність у $K$*.
> 2. **Права частина.** $v_{il}=\sum_ja_{ij}(BC)_{jl}=\sum_ja_{ij}\sum_kb_{jk}c_{kl}=\sum_{j,k}a_{ij}b_{jk}c_{kl}$ — *так само*.
> 3. Подвійні суми однакові (скінченні суми можна переставляти) — $u_{il}=v_{il}$.
>
> Інше пояснення — через [[#^motivation-substitution|підстановки]]: композиція відображень асоціативна. Тест: `test_associativity_9`; Lean: `Atlas.Al0108.mul_assoc'`.

Квадратна матриця порядку $n$ має **головну діагональ** $a_{11},\dots,a_{nn}$ і побічну. **Діагональна** матриця $\operatorname{diag}(a_1,\dots,a_n)$ має нулі поза головною діагоналлю. Множення зліва на $\operatorname{diag}(a_i)$ множить $i$-й рядок на $a_i$, а справа — $j$-й стовпчик на $a_j$ (тест `test_diagonal_scaling`). Зокрема, **одинична матриця** $E=\operatorname{diag}(1,\dots,1)$ задовольняє

$$AE=A,\qquad EA=A \tag{10}$$

(розміри $E$ у двох формулах різні, якщо $A$ не квадратна). Множення дистрибутивне і узгоджене з множенням на числа:

$$A(B+C)=AB+AC,\quad(A+B)C=AC+BC, \tag{11}$$
$$(\lambda A)B=A(\lambda B)=\lambda(AB). \tag{12}$$

Обидві властивості випливають з дистрибутивності й комутативності в $K$, рядок за рядком. Lean: `Atlas.Al0108.mul_one'`, `Atlas.Al0108.mul_add'`, `Atlas.Al0108.smul_mul'`.

> [!thm] Алгебра $L_n(K)$ · с. 45 · *The full matrix algebra*
> Квадратні матриці порядку $n$ над полем $K$ утворюють асоціативну алгебру з одиницею $E$. Позначення — $L_n(K)$ (у багатьох книгах $M_n(K)$).
>
> *Спирається на:* [[al.01.07 Algebras#^def-algebra|алгебра]] · [[#^thm-associativity|асоціативність (9)]]

^thm-matrix-algebra

> [!counterex] «Негативні» властивості $L_n(K)$ при $n\ge2$ · с. 45 · *Non-commutativity, zero divisors, non-invertibility*
> Позначимо через $E_{ij}$ **матричну одиницю**: 1 на місці $(i,j)$, нулі деінде.
> 1. **Некомутативність:** $E_{11}E_{12}=E_{12}$, а $E_{12}E_{11}=0$.
> 2. **Дільники нуля**: та сама рівність $E_{12}E_{11}=0$; більше того, $E_{12}^2=0$ — **нільпотент**.
> 3. **Не всі ненульові оборотні:** $E_{11}$ і $E_{12}$ не мають обернених.
>
> *Спирається на:* [[#^thm-matrix-algebra|$L_n(K)$]] · [[al.01.03 Rings and fields#^def-zero-divisor|дільник нуля]]

^counterex-negative

> [!proof]- Чому $E_{11}$ і $E_{12}$ не оборотні
> 1. Нехай $XE_{12}=E$ для деякого $X$. Тоді $E_{12}=EE_{12}=XE_{12}E_{12}=X\cdot0=0$ — *асоціативність (9) і $E_{12}^2=0$*. Суперечність.
> 2. **$E_{11}$.** Маємо $E_{11}E_{22}=0$ при $E_{22}\ne0$. Якби існувала $E_{11}^{-1}$, домноживши зліва, отримали б $E_{22}=E_{11}^{-1}E_{11}E_{22}=0$ — *асоціативність (9)*. Суперечність.
> 3. Загальне правило: **дільник нуля в кільці з одиницею не оборотний**, бо з $ab=0$, $b\ne0$ і $a^{-1}a=1$ виходить $b=0$.
>
> Тест: `test_negative_properties`; Lean: `Atlas.Al0108.not_comm`, `Atlas.Al0108.nilpotent`.

![[al.01.08-negative.svg]]

> [!verify] с. 43–45, (9)–(12) і «негативні» властивості
> Звір: доведення (9) через $u_{il}$ і $v_{il}$; дію діагональних матриць зліва (рядки) і справа (стовпчики); (10)–(12); виноску про позначення $L_n(K)$; три «негативні» властивості й приклади $E_{11}E_{12}=E_{12}$, $E_{12}E_{11}=0$, $E_{12}^2=0$.

^verify-p43-properties

### Задачі Вінберга й транспонування (с. 45–47) · *Matrix units, center, transpose*

> [!prop] Задачі 1–2 Вінберга: матричні одиниці і центр · с. 45–46 · *Matrix units and the center of $L_n(K)$*
> 1. Матриці $E_{ij}$ утворюють базис $L_n(K)$, а таблиця множення — $E_{ij}E_{kl}=\delta_{jk}E_{il}$.
> 2. Матриця, що комутує з усіма матрицями, скалярна: $A=\lambda E$.
>
> *Спирається на:* [[al.01.07 Algebras#^thm-structure-constants|таблиця базису]] · [[#^def-matrix-product|добуток]]

^prop-matrix-units

> [!proof]- Доведення
> 1. **Базис.** $A=\sum_{i,j}a_{ij}E_{ij}$, і розклад єдиний (коефіцієнти — це елементи матриці).
> 2. **Таблиця.** $(E_{ij}E_{kl})_{pq}=\sum_r(E_{ij})_{pr}(E_{kl})_{rq}$. Ненульовий доданок можливий лише при $p=i$, $r=j=k$, $q=l$ — *означення $E_{ij}$*. Тож $E_{ij}E_{kl}=\delta_{jk}E_{il}$.
> 3. **Центр.** Нехай $A$ комутує з усіма $E_{kl}$. $E_{kl}A$ має єдиний ненульовий рядок $k$, рівний рядку $l$ матриці $A$. $AE_{kl}$ має єдиний ненульовий стовпчик $l$, рівний стовпчику $k$ матриці $A$. Рівність $E_{kl}A=AE_{kl}$ дає: $a_{lj}=0$ при $j\ne l$, $a_{ik}=0$ при $i\ne k$, і $a_{ll}=a_{kk}$. Отже, $A$ діагональна з однаковими елементами.
> 4. Досить комутування з базисом $\{E_{kl}\}$: умова $AX=XA$ лінійна за $X$ — *[[al.01.07 Algebras#^gap-multilinear-check|полілінійна перевірка на базисі]]*.
>
> Тести: `test_problem1_matrix_units`, `test_problem2_center_is_scalar` (розмірність комутанта — 1). Lean: `Atlas.Al0108.units_mul_same`, `Atlas.Al0108.scalar_of_commute`.

> [!prop] Задачі 3–4 Вінберга: $\mathbb C$ і $\mathbb H$ як алгебри матриць · с. 46 · *Matrix models of $\mathbb C$ and $\mathbb H$*
> 1. Матриці $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, $a,b\in\mathbb R$, утворюють підалгебру $L_2(\mathbb R)$, ізоморфну $\mathbb C$.
> 2. Матриці $\begin{pmatrix}a&-\bar b\\b&\bar a\end{pmatrix}$, $a,b\in\mathbb C$, утворюють підалгебру $L_2(\mathbb C)$ (як алгебри над $\mathbb R$), ізоморфну $\mathbb H$.
>
> *Спирається на:* [[al.01.07 Algebras#^def-quaternions|кватерніони]] · [[al.01.04 The field of complex numbers|комплексні числа]] · [[al.01.07 Algebras#^def-subalgebra|підалгебра]]

^prop-matrix-models

> [!proof]- Доведення
> 1. **$\mathbb C$.** Відповідність $a+bi\mapsto aE+bJ$, $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. $J^2=-E$ — *пряме множення*. Тож таблиця базису $\{E,J\}$ збігається з таблицею $\{1,i\}$, і за [[al.01.07 Algebras#^thm-structure-constants|теоремою про таблицю]] це ізоморфізм.
> 2. **$\mathbb H$.** Базис над $\mathbb R$: $\mathbf 1=E$, $\mathbf i=\begin{pmatrix}i&0\\0&-i\end{pmatrix}$, $\mathbf j=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $\mathbf k=\mathbf{ij}$. Перевіряємо $\mathbf i^2=\mathbf j^2=-E$, $\mathbf{ij}=-\mathbf{ji}$, а $\mathbf k^2=\mathbf{ijij}=-\mathbf{iijj}=-E$. Решта таблиці — наслідок.
> 3. **Замкненість** під множенням: добуток двох матриць вигляду $\begin{smallmatrix}a&-\bar b\\b&\bar a\end{smallmatrix}$ — того самого вигляду (пряме обчислення). До того ж $\det=|a|^2+|b|^2=|q|^2$.
>
> Тести: `test_problem3_complex_matrices`, `test_problem4_quaternion_matrices` (у коді $b$ — це $y-zi$, щоб узгодити знаки з $ij=k$).

**Транспонування.** $A^\top=(a_{ji})$: рядки стають стовпчиками. Очевидні властивості: $(A^\top)^\top=A$, $(A+B)^\top=A^\top+B^\top$, $(\lambda A)^\top=\lambda A^\top$. Нетривіальна:

> [!thm] Транспонування добутку · с. 47 · *Transpose of a product*
> $(AB)^\top=B^\top A^\top$.
>
> *Спирається на:* [[#^def-matrix-product|добуток]]

^thm-transpose

> [!proof]- Доведення
> 1. $(AB)^\top_{ki}=(AB)_{ik}=\sum_ja_{ij}b_{jk}$ — *означення транспонування і добутку*.
> 2. $=\sum_jb^\top_{kj}a^\top_{ji}=(B^\top A^\top)_{ki}$ — *комутативність множення в $K$*.
>
> Порядок змінюється — як для обернення композиції: щоб «відмотати» дії, їх скасовують у зворотному порядку. Тест: `test_transpose_of_product`; Lean: `Atlas.Al0108.transpose_mul'`.

**Зауваження 1 (с. 47).** Усе в §6–8 переноситься на випадок, коли $K$ — довільне асоціативне комутативне кільце з одиницею, наприклад $\mathbb Z$ чи $\mathbb Z_n$. Аналог векторного простору тоді називають **модулем** (§9.3). Для асоціативності (9) потрібні лише асоціативність і дистрибутивність $K$. Для $(AB)^\top=B^\top A^\top$ потрібна комутативність. Тест: `test_matrices_over_zn`.

^remark-rings

> [!verify] с. 45–47, задачі 1–4, транспонування, зауваження 1
> Звір: формулювання задач 1–4 (особливо вигляд $\begin{smallmatrix}a&-\bar b\\b&\bar a\end{smallmatrix}$ і що $L_2(\mathbb C)$ розглядається як алгебра над $\mathbb R$); доведення $(AB)^\top=B^\top A^\top$ через $c^\top_{ki}$; приклади кілець у зауваженні 1 і посилання на §9.

^verify-p45-transpose

## Приклади й контрприклади

- **$AB=0$, хоча $A,B\ne0$:** $E_{12}E_{11}=0$. Тому з $AX=AY$ не можна скоротити $A$.
- **$(A+B)^2\ne A^2+2AB+B^2$:** правильно $A^2+AB+BA+B^2$. Біном Ньютона для матриць працює лише для комутуючих $A,B$.
- **$AB=E$, але $BA\ne E$** для неквадратних: $A=(1\;0)$, $B=\binom10$, $AB=(1)$, $BA=E_{11}\ne E$. Для квадратних такого не буває, і це доводиться в главі 2 (ранг).
- **$A^2=E$, але $A\ne\pm E$:** $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ (перестановка координат). У полі $x^2=1$ має лише два корені, а в $L_2$ — нескінченно багато (усі відбиття).

## Застосування

### ML/DL

> [!ml] Асоціативність як оптимізація: лінійна увага
> У трансформері увага — це $\operatorname{softmax}(QK^\top)V$ з $Q,K,V\in\mathbb R^{n\times d}$. Обчислювати $QK^\top$ доводиться явно, бо softmax стоїть між множеннями: $n^2$ пам'яті та $2n^2d$ операцій. Якщо softmax замінити ядром-ознакою $\phi(Q)\phi(K)^\top$ («лінійна увага», Katharopoulos et al., 2020), асоціативність (9) дозволяє переставити дужки: $\phi(Q)\bigl(\phi(K)^\top V\bigr)$ — це $2nd^2$ операцій і $d\times d$ пам'яті. Для $n=4096$, $d=64$ різниця — у 64 рази.

![[al.01.08-attention.svg]]

> [!ml] Зворотне поширення — це вибір дужок
> Якобіан композиції $f_L\circ\dots\circ f_1$ — добуток $J_L\cdots J_1$. Для скалярної втрати лівий множник — рядок ($1\times m$). Множити зліва направо («вектор на якобіан», VJP, reverse mode) — це $O(m^2)$ на кожен крок. Справа наліво (forward mode) — матриця на матрицю, $O(m^3)$. Тобто backprop — правильна розстановка дужок у ланцюжку матриць. Тема про похідну (Шварц гл. 3) розкриє це детальніше.

### Графіка, робототехніка

Однорідні координати: поворот, масштаб і **зсув** точки в $\mathbb R^3$ записують матрицями $4\times4$. Ланцюжок «модель → світ → камера → екран» — це добуток матриць, порахований один раз для всіх вершин. Некомутативність тут відчутна: «повернути, потім зсунути» ≠ «зсунути, потім повернути». Кінематика маніпулятора (Денавіт–Гартенберг) — добуток по одній матриці на суглоб.

### Ймовірність і графи

Матриця переходів ланцюга Маркова $P$: $(P^k)_{ij}$ — імовірність потрапити з $i$ в $j$ за $k$ кроків. Для графа з матрицею суміжності $A$: $(A^k)_{ij}$ — кількість шляхів довжини $k$. Обидва факти — та сама [[#^motivation-substitution|формула підстановки]]: сума за проміжними станами $j$.

### Обчислення

Степінь $A^n$ — за $O(\log n)$ множень двійковим піднесенням, як $2^{100}\bmod125$ у [[al.01.05 Residue rings|§01.05]]. Без асоціативності метод не працював би. Приклад — числа Фібоначчі (задача 1 нижче).

![[al.01.08-fibonacci.svg]]

### Фізика

Матриці Паулі $\sigma_x,\sigma_y,\sigma_z$ разом з $E$ — базис $L_2(\mathbb C)$; $i\sigma$ — це кватерніони з задачі 4. Оптика: проходження променя через систему лінз — добуток $2\times2$ матриць ABCD (параксіальна оптика), по матриці на кожну лінзу й проміжок.

## Термінологія

| Українською | English | Русский (Вінберг) | Français |
|---|---|---|---|
| матриця $m\times n$ | $m\times n$ matrix | матрица размера $m\times n$ | matrice $m\times n$ |
| добуток матриць | matrix product | произведение матриц | produit matriciel |
| квадратна матриця порядку $n$ | square matrix of order $n$ | квадратная матрица порядка $n$ | matrice carrée d'ordre $n$ |
| головна діагональ | main diagonal | главная диагональ | diagonale principale |
| діагональна матриця | diagonal matrix | диагональная матрица | matrice diagonale |
| одинична матриця | identity matrix | единичная матрица | matrice identité |
| матрична одиниця $E_{ij}$ | matrix unit | матричная единица | matrice élémentaire |
| скалярна матриця | scalar matrix | скалярная матрица | matrice scalaire |
| транспонована матриця | transpose | транспонированная матрица | transposée |
| нільпотент | nilpotent | нильпотент | nilpotent |
| модуль (над кільцем) | module | модуль | module |

> [!verify] Терміни
> Російські — зі скану: «произведение», «квадратная матрица порядка», «главная/побочная диагональ», «диагональная», «единичная матрица», «матричные единицы» (задача 1), «скалярные матрицы» (задача 2), «транспонированная», «модулем». «Нільпотент» на с. 45 — перевірити, чи вжито саме слово.

^verify-terms-matrices

## Код і тести

- Математика: `src/mathkit/core/linear.py`:
  - матриці: `matmul` (точно, `mod` для $\mathbb Z_n$), `transpose`, `identity`, `unit`, `diag`;
  - мотивація й задачі: `substitution`, `commutant_dim`, `complex_as_matrix`, `quat_as_matrix`, `rotation`;
  - вартість: `matmul_flops`, `chain_cost`.
- Тести: `tests/theorems/test_al_01_08_matrix_algebra.py`:
  - приклади 1–2, мотивація підстановкою, невідповідність розмірів;
  - (9)–(12), діагональні матриці, транспонування, кільце $\mathbb Z_6$;
  - «негативні» властивості, задачі 1–4;
  - задачі нотатки (Фібоначчі, нільпотент, ланцюжок, обернена $2\times2$).
- Рисунки: `src/mathkit/figures/algebra/al_01_matrix_algebra.py` — 5 статичних і анімація композиції.

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch01/MatrixAlgebra.lean`
> - приклади: `Atlas.Al0108.example1`, `Atlas.Al0108.rotation_mul`;
> - (9)–(12): `Atlas.Al0108.mul_assoc'`, `Atlas.Al0108.mul_one'`, `Atlas.Al0108.mul_add'`, `Atlas.Al0108.smul_mul'`;
> - транспонування: `Atlas.Al0108.transpose_mul'`;
> - «негативні» властивості: `Atlas.Al0108.not_comm`, `Atlas.Al0108.nilpotent`;
> - задачі 1–2: `Atlas.Al0108.units_mul_same`, `Atlas.Al0108.scalar_of_commute`.
>
> Матрична одиниця в mathlib — `Matrix.single i j 1`. Задача 2 там уже доведена: `Matrix.mem_range_scalar_of_commute_single`.

## Вправи

**1.** Доведіть, що діагональні матриці утворюють комутативну підалгебру $L_n(K)$, ізоморфну $K^n$ з поточковим множенням.

> [!solution]-
> 1. $\operatorname{diag}(a)\operatorname{diag}(b)=\operatorname{diag}(a_1b_1,\dots,a_nb_n)$ — *множення зліва на діагональну масштабує рядки*.
> 2. Отже, підмножина замкнена і множення поточкове — комутативне. Ізоморфізм $\operatorname{diag}(a)\mapsto a$ — це $F(\{1..n\},K)$ з [[al.01.07 Algebras#^ex-algebras|прикладу 3 §7]].

**2.** Знайдіть усі матриці $2\times2$, що комутують з $E_{12}$.

> [!solution]-
> 1. $AE_{12}=\begin{pmatrix}0&a_{11}\\0&a_{21}\end{pmatrix}$, $E_{12}A=\begin{pmatrix}a_{21}&a_{22}\\0&0\end{pmatrix}$.
> 2. Рівність: $a_{21}=0$, $a_{11}=a_{22}$.
>
> **Відповідь:** $\begin{pmatrix}a&b\\0&a\end{pmatrix}=aE+bE_{12}$ — двовимірна підалгебра, ізоморфна дуальним числам ($E_{12}^2=0$, [[al.01.07 Algebras|§7]]).

**3.** Доведіть: якщо $A$ оборотна, то $A^\top$ оборотна і $(A^\top)^{-1}=(A^{-1})^\top$.

> [!solution]-
> 1. $A^\top(A^{-1})^\top=(A^{-1}A)^\top=E^\top=E$ — *[[#^thm-transpose|$(AB)^\top=B^\top A^\top$]]*.
> 2. Так само з іншого боку.

**4.** Слід $\operatorname{tr}A=\sum a_{ii}$. Доведіть $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ і виведіть, що $AB-BA\ne E$ над $\mathbb R$.

> [!solution]-
> 1. $\operatorname{tr}(AB)=\sum_i\sum_ja_{ij}b_{ji}=\sum_j\sum_ib_{ji}a_{ij}=\operatorname{tr}(BA)$.
> 2. $\operatorname{tr}(AB-BA)=0\ne n=\operatorname{tr}E$. (Над $\mathbb Z_p$ при $p\mid n$ аргумент не працює, і рівність $AB-BA=E$ можлива! Звідси й неможливість «канонічного комутаційного співвідношення» Гейзенберга $[x,p]=i\hbar$ у скінченних матрицях.)

**5.** Скільки множень у полі потрібно для $AB$, де $A$ — $m\times n$, $B$ — $n\times p$?

> [!solution]-
> $mnp$: кожен із $mp$ елементів — сума $n$ добутків. Функція `matmul_flops`.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Фібоначчі матрицями

Доведіть, що $F^n=\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}$ для $F=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, і знайдіть $F^{30}$.

> [!solution]- Розв'язок
> 1. **База.** $F^1=\begin{pmatrix}F_2&F_1\\F_1&F_0\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}$.
> 2. **Крок.** $F^{n+1}=F^nF=\begin{pmatrix}F_{n+1}+F_n&F_{n+1}\\F_n+F_{n-1}&F_n\end{pmatrix}=\begin{pmatrix}F_{n+2}&F_{n+1}\\F_{n+1}&F_n\end{pmatrix}$ — *рекурентність Фібоначчі*.
> 3. Двійково: $30=16+8+4+2$, тобто 4 піднесення до квадрату і 3 множення замість 29.
>
> **Відповідь:** $F^{30}=\begin{pmatrix}1346269&832040\\832040&514229\end{pmatrix}$. Тест: `test_problem_fibonacci_power`.
>
> ![[al.01.08-fibonacci.svg]]

### Задача 2. Нільпотентна верхньотрикутна

Доведіть, що для строго верхньотрикутної $N$ порядку $n$ маємо $N^n=0$. Перевірте на $N=\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. $N$ переводить $e_j$ у комбінацію $e_1,\dots,e_{j-1}$ (стовпчик $j$ має нулі з $j$-го рядка вниз).
> 2. Тож $N^k$ переводить $e_j$ у комбінацію $e_1,\dots,e_{j-k}$; при $k\ge j$ — нуль. Отже, $N^n=0$.
> 3. Для прикладу: $N^2=\begin{pmatrix}0&0&3\\0&0&0\\0&0&0\end{pmatrix}$, $N^3=0$.
>
> **Відповідь:** $N^3=0$ при $N^2\ne0$. Тест: `test_problem_nilpotent_upper`.

### Задача 3. Порядок множення в ланцюжку

$A$: $10\times1000$, $B$: $1000\times10$, $C$: $10\times1000$. Порівняйте вартість $(AB)C$ і $A(BC)$.

> [!solution]- Розв'язок
> 1. $(AB)C$: $AB$ коштує $10\cdot1000\cdot10=10^5$ і дає $10\times10$; множення на $C$ — $10\cdot10\cdot1000=10^5$. Разом $2\cdot10^5$.
> 2. $A(BC)$: $BC$ — $1000\cdot10\cdot1000=10^7$ і дає $1000\times1000$; $A(BC)$ — ще $10\cdot1000\cdot1000=10^7$. Разом $2\cdot10^7$.
>
> **Відповідь:** у 100 разів дешевше $(AB)C$. Задача про оптимальну розстановку дужок для $k$ матриць розв'язується динамічним програмуванням за $O(k^3)$. Тест: `test_problem_chain_order`.
>
> ![[al.01.08-attention.svg]]

### Задача 4. Обернена $2\times2$

Доведіть, що $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ при $ad-bc\ne0$ має обернену $\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, і знайдіть обернену до $\begin{pmatrix}2&1\\5&3\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. $\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}=(ad-bc)E$ — пряме множення; з іншого боку так само.
> 2. Ділимо на $ad-bc\ne0$ — *[[#^thm-matrix-algebra|(12)]]*.
> 3. Для прикладу $ad-bc=6-5=1$.
>
> **Відповідь:** $\begin{pmatrix}3&-1\\-5&2\end{pmatrix}$ — цілочисельна, бо визначник $\pm1$. Тест: `test_problem_inverse_2x2`. Загальна формула через визначники — у гл. 2.

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p42-product|добуток, приклади]], [[#^verify-p43-properties|(9)–(12) і негативні властивості]], [[#^verify-p45-transpose|задачі 1–4, транспонування]], [[#^verify-terms-matrices|терміни]].
- [ ] Доведення [[#^counterex-negative|необоротності]] і [[#^prop-matrix-units|центру]].

## Відкриті питання

- #q Для квадратних матриць $AB=E\Rightarrow BA=E$ — де саме Вінберг це доводить (гл. 2, ранг)? Посилання вперед.
- #q Варто зробити концепт «Matrix» на обидві книги (Шварц використовує матриці в гл. 3 для похідних)?
