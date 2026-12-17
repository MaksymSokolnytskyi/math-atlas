---
type: section
node: al.06.04
src: "vinberg с. 258–265"
created: 2026-12-17
tags: [section]
---

# §06.04 Жорданова форма

*Jordan normal form* · 6. Лінійні оператори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.06.03 Linear operators and bilinear functions in Euclidean space|§06.03]]

Джерело: Вінберг, «Курс алгебры», с. 258–265. Сторінки: `uv run mathkit section al.06.04 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> Two obstacles to diagonalization ([[al.06.02 Eigenvectors#^thm-4|Theorem 6.2.4]]): the characteristic polynomial may not split (cured over $\mathbb C$, or by complexification), and an eigenspace may be smaller than the multiplicity. For the second, replace eigenvectors by **root vectors**: $(\mathcal A-\lambda\mathcal E)^me=0$ for some $m$; the least such $m$ is the **height**.
> - **Root subspace** $V^\lambda(\mathcal A)=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^m$ (the kernel chain stabilizes). It is invariant, $\mathcal A$ is triangular on it with $\lambda$ on the diagonal, and $\mathcal A-\mu\mathcal E$ is invertible on it for $\mu\ne\lambda$.
> - **Proposition 1:** $\dim V^\lambda$ = multiplicity of $\lambda$. **Proposition 2:** root subspaces for distinct roots are independent. **Theorem 1:** if $f_{\mathcal A}$ splits, $V=\bigoplus_iV^{\lambda_i}$.
> - On $V^\lambda$, $\mathcal N=\mathcal A-\lambda\mathcal E$ is **nilpotent**. **Proposition 3:** for $e$ of height $m$, the vectors $e,\mathcal Ne,\dots,\mathcal N^{m-1}e$ are independent; they span a **cyclic subspace**, where $\mathcal N$ is the nilpotent Jordan block $J(0)$. **Proposition 4:** the cyclic subspace of a vector of *maximal* height has an invariant complement. **Theorem 2:** $V$ is a direct sum of cyclic subspaces, and their number is $\dim\operatorname{Ker}\mathcal N$.
> - **Theorem 3:** if $f_{\mathcal A}$ splits, there is a basis where the matrix is a **Jordan matrix** $\operatorname{diag}(J_1,\dots,J_k)$, $J_i=J(\lambda_i)=\lambda_iE+J(0)$. **Corollary:** every complex matrix is similar to a Jordan matrix. The form is unique up to the order of blocks (proved in §9.3). The block sizes for $\lambda$ add up to the multiplicity, and their number is $\dim V_\lambda$.
> - Problems: height $\le\dim V^\lambda$; the largest block equals the height of $\mathcal N$; every complex matrix is similar to its transpose.

## Навіщо цей розділ

У [[al.06.02 Eigenvectors|§06.02]] з'ясувалося, коли оператор діагоналізовний. Якщо ні, то що найкраще можна сказати? Відповідь — [[Jordan normal form|жорданова форма]]. Це повна класифікація операторів над $\mathbb C$ (і над будь-яким полем, де $f_{\mathcal A}$ розкладається) з точністю до подібності. Будь-яка матриця — це майже діагональна матриця: власні значення на діагоналі й одиниці над нею, у кількох місцях. Діагоналізовні оператори — рівно ті, де всі клітини мають розмір 1.

Практичне значення не в тому, що жорданову форму рахують: у плаваючій арифметиці її *не* рахують, бо вона нестійка (див. рисунок нижче). Значення в тому, що вона пояснює якісну поведінку лінійних систем. Розв'язки $x'=Ax$ і $x_{k+1}=Ax_k$ складаються з $t^je^{\lambda t}$ і $k^j\lambda^k$, де степінь $j$ — розмір клітини мінус один. Звідси критичне згасання осцилятора, вироджені вузли на фазових портретах, «секулярні» члени в теорії збурень. Нільпотентна частина відповідає за поліноміальне зростання, а саме воно ламає стійкість систем із кратними коренями на уявній осі.

Що варто винести:
1. Власних векторів може не вистачити — тоді беремо кореневі: $V^\lambda=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^n$, $\dim V^\lambda$ = кратність.
2. $V=\bigoplus V^{\lambda_i}$, тож задача зводиться до нільпотентного $\mathcal N$ на кожному $V^\lambda$.
3. Нільпотентний $\mathcal N$ — пряма сума циклічних підпросторів, на кожному $J(0)$; кількість клітин $=\dim\operatorname{Ker}\mathcal N$.
4. Структуру клітин повністю визначають числа $d_k=\dim\operatorname{Ker}\mathcal N^k$: клітин розміру $\ge k$ рівно $d_k-d_{k-1}$.

## Розбір

### Кореневі вектори й кореневі підпростори (с. 258–260)

Діагоналізації заважають дві перешкоди ([[al.06.02 Eigenvectors#^thm-4|теорема 6.2.4]]). Перша: $f_{\mathcal A}$ може не розкладатися на лінійні множники. Над $\mathbb C$ її немає, а над $\mathbb R$ допомагає [[al.06.02 Eigenvectors#^def-complexification|комплексифікація]] (§9.5 обіцяє загальне розширення поля). Друга: власний підпростір може бути меншим за кратність кореня. Тоді доводиться розлучитися з мрією про діагональну матрицю, але можна отримати жорданову, мінімально відмінну від діагональної.

> [!def] Означення 1 · с. 258–259 · *Root vector; height*
> Вектор $e\in V$ — **кореневий вектор** оператора $\mathcal A$, що відповідає числу $\lambda\in K$, якщо $(\mathcal A-\lambda\mathcal E)^me=0$ для деякого $m\in\mathbb Z_+$. Найменше таке $m$ — **висота** кореневого вектора. Власні вектори — це кореневі вектори висоти 1. Нульовий вектор зручно вважати кореневим висоти 0 (для будь-якого $\lambda$).
>
> *Спирається на:* [[al.06.02 Eigenvectors#^def-eigen|власний вектор]] · [[al.06.01 The matrix of a linear operator#^thm-algebra|алгебра $L(V)$, степені оператора]]

^def-root

**Приклад 1.** Для диференціювання в $C^\infty(\mathbb R)$ власні вектори з числом $\lambda$ — функції $ce^{\lambda x}$, а кореневі — $p(x)e^{\lambda x}$ з многочленом $p$; висота дорівнює $\deg p+1$. Кореневі вектори з числом 0 — многочлени. У базисі $\frac{x^k}{k!}e^{\lambda x}$ ($k<m$) диференціювання має матрицю $J(\lambda)$ порядку $m$: $D\big(\frac{x^k}{k!}e^{\lambda x}\big)=\frac{x^{k-1}}{(k-1)!}e^{\lambda x}+\lambda\frac{x^k}{k!}e^{\lambda x}$ (тест `test_example1_quasi_polynomials`).

Якщо $e$ — кореневий висоти $m>0$, то $f=(\mathcal A-\lambda\mathcal E)^{m-1}e$ — власний з власним значенням $\lambda$: $f\ne0$ і $(\mathcal A-\lambda\mathcal E)f=0$. Отже, $\lambda$ — корінь $f_{\mathcal A}$ (Lean `Atlas.Al0604.eigen_of_height`).

> [!def] Кореневий підпростір · с. 259 · *Root subspace (generalized eigenspace)*
> Кореневі вектори з числом $\lambda$ утворюють підпростір — **кореневий підпростір** $V^\lambda(\mathcal A)\supset V_\lambda(\mathcal A)$. Він є об'єднанням зростаючого ланцюжка
> $$\operatorname{Ker}(\mathcal A-\lambda\mathcal E)\subset\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^2\subset\dots,$$
> який у скінченній розмірності стабілізується: $V^\lambda(\mathcal A)=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^m$ для деякого $m$. $V^\lambda$ інваріантний відносно $\mathcal A-\lambda\mathcal E$, а отже й відносно $\mathcal A$.
>
> *Спирається на:* [[#^def-root|означення 1]] · [[al.06.01 The matrix of a linear operator#^def-invariant|інваріантний підпростір]]

^def-root-subspace

Чому інваріантний: якщо $e$ кореневий висоти $m>0$, то $(\mathcal A-\lambda\mathcal E)e$ кореневий висоти $m-1$. Чому ланцюжок стабілізується: розмірності $d_k=\dim\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^k$ не спадають і обмежені $n$. Більше того, щойно $d_k=d_{k+1}$, ланцюжок стоїть далі: $\mathcal N^{k+2}x=0\Rightarrow\mathcal N^{k+1}(\mathcal Nx)=0\Rightarrow\mathcal N^k(\mathcal Nx)=0$ (тест `test_root_subspace_chain_stabilizes`).

У базисі $V^\lambda$, узгодженому з ланцюжком ядер, оператор $\mathcal A-\lambda\mathcal E$ має нільтрикутну матрицю (трикутну з нулями на діагоналі), а $\mathcal A$ — трикутну з $\lambda$ на діагоналі. Звідси два наслідки:
1. характеристичний многочлен $\mathcal A|_{V^\lambda}$ дорівнює $(t-\lambda)^k$, $k=\dim V^\lambda$;
2. при $\mu\ne\lambda$ оператор $\mathcal A-\mu\mathcal E$ невироджений на $V^\lambda$ (діагональ $\lambda-\mu\ne0$).

> [!thm] Задача 1 Вінберга · с. 260 · *Height ≤ dim of the root subspace*
> Висота кореневого вектора з числом $\lambda$ не перевищує $\dim V^\lambda(\mathcal A)$.
>
> *Спирається на:* [[#^def-root-subspace|кореневий підпростір]]

^thm-problem-1

> [!proof]- Розв'язок
> 1. **Строге зростання:** до стабілізації $d_0<d_1<\dots<d_h=\dim V^\lambda$ — *щойно $d_k=d_{k+1}$, ланцюжок стоїть далі (див. вище)*.
> 2. **Підрахунок:** кожен крок додає щонайменше 1, тож $h\le d_h=\dim V^\lambda$. Вектор висоти $m$ лежить у $\operatorname{Ker}\mathcal N^m\setminus\operatorname{Ker}\mathcal N^{m-1}$, тож $m\le h$. ∎ Тест `test_problem1_problem2_heights`.

^proof-problem-1

> [!thm] Пропозиція 1 · с. 260 · *dim of the root subspace = multiplicity*
> Розмірність кореневого підпростору дорівнює кратності відповідного кореня характеристичного многочлена.
>
> *Спирається на:* [[#^def-root-subspace|кореневий підпростір]] · [[al.06.01 The matrix of a linear operator#^thm-blocks|блочний вигляд (6)]] · [[al.06.02 Eigenvectors#^prop-2|характеристичний многочлен звуження]]

^prop-1

> [!proof]- Доведення
> 1. **Блочна матриця:** у базисі $\{e_1,\dots,e_n\}$, де перші $k$ векторів — базис $V^\lambda$, матриця $\mathcal A$ має вигляд $\begin{pmatrix}B&*\\0&C\end{pmatrix}$ (6), $B$ — матриця $\mathcal B=\mathcal A|_{V^\lambda}$ — *[[al.06.01 The matrix of a linear operator#^thm-blocks|(6)]]*.
> 2. **Многочлен:** $f_{\mathcal A}(t)=f_{\mathcal B}(t)\det(tE-C)=(t-\lambda)^k\det(tE-C)$ — *наслідок 1 вище*.
> 3. **Що лишилося:** довести, що $\lambda$ — не корінь $\det(tE-C)$, тобто не власне значення оператора $\mathcal C$ на $W=\langle e_{k+1},\dots,e_n\rangle$ з матрицею $C$.
> 4. **Від супротивного:** $\mathcal Ce=\lambda e$ для ненульового $e\in W$ означає $\mathcal Ae=\lambda e+u$, $u\in V^\lambda$ — *вигляд блочної матриці: $C$ — «частина» $\mathcal Ae$ по модулю $V^\lambda$*.
> 5. **Суперечність:** $(\mathcal A-\lambda\mathcal E)e=u$ — кореневий, тож і $e$ кореневий, $e\in V^\lambda$. Але $e\in W$, $W\cap V^\lambda=0$, $e\ne0$. ∎ Тест `test_prop1_dim_equals_multiplicity`.

^proof-prop-1

> [!thm] Пропозиція 2 · с. 260–261 · *Root subspaces are independent*
> Кореневі підпростори, що відповідають різним кореням $\lambda_1,\dots,\lambda_k$, лінійно незалежні.
>
> *Спирається на:* [[al.06.02 Eigenvectors#^thm-3|теорема 6.2.3]] · [[#^def-root-subspace|невиродженість $\mathcal A-\mu\mathcal E$ на $V^\lambda$]]

^prop-2

> [!proof]- Доведення
> 1. **Рівність:** нехай $e_1+\dots+e_{k-1}+e_k=0$, $e_i\in V^{\lambda_i}$; індукція за $k$ — *як у [[al.06.02 Eigenvectors#^thm-3|теоремі 6.2.3]]*.
> 2. **Знищуємо останній доданок:** застосуємо $(\mathcal A-\lambda_k\mathcal E)^m$, $m$ — висота $e_k$: $(\mathcal A-\lambda_k\mathcal E)^me_1+\dots+(\mathcal A-\lambda_k\mathcal E)^me_{k-1}=0$, і доданки лежать у тих самих $V^{\lambda_i}$ — *інваріантність*.
> 3. **Індукція:** кожен доданок нульовий.
> 4. **Невиродженість:** $\mathcal A-\lambda_k\mathcal E$ невироджений на $V^{\lambda_i}$, $i<k$, тож $e_1=\dots=e_{k-1}=0$, а тоді й $e_k=0$. ∎ Тест `test_prop2_thm1_direct_sum`; Lean `Atlas.Al0604.prop2`.

^proof-prop-2

> [!thm] Теорема 1 · с. 261 · *Root decomposition*
> Якщо характеристичний многочлен $f_{\mathcal A}(t)$ розкладається на лінійні множники, то
> $$V=\bigoplus_{i=1}^sV^{\lambda_i}(\mathcal A),$$
> де $\lambda_1,\dots,\lambda_s$ — різні корені $f_{\mathcal A}$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[#^prop-2|пропозиція 2]]

^thm-1

Доведення — два рядки: сума незалежна (пропозиція 2), а її розмірність — сума кратностей (пропозиція 1), тобто $\deg f_{\mathcal A}=n$. Без умови розкладу теорема хибна: поворот площини на $90°$ має $f=t^2+1$ і жодного кореневого підпростору над $\mathbb R$ (тести `test_prop2_thm1_direct_sum`, `test_thm1_needs_split_polynomial`; Lean `Atlas.Al0604.thm1` над алгебраїчно замкненим полем).

![[al.06.04-root-subspaces.webp]]

### Нільпотентні оператори (с. 261–264)

> [!def] Означення 2 · с. 261 · *Nilpotent operator; height*
> Оператор $\mathcal N$ **нільпотентний**, якщо $\mathcal N^m=0$ для деякого $m\in\mathbb Z_+$; найменше таке $m$ — **висота** $\mathcal N$. **Висота вектора** $e$ відносно $\mathcal N$ ($\operatorname{ht}e$) — найменше $m$ з $\mathcal N^me=0$, тобто висота $e$ як кореневого вектора $\mathcal N$ з коренем 0. Вона не перевищує висоти $\mathcal N$, і є вектори висоти, рівної висоті $\mathcal N$.
>
> *Спирається на:* [[#^def-root|означення 1]]

^def-nilpotent

**Приклад 2.** Диференціювання многочленів степеня $\le n$ нільпотентне висоти $n+1$ (тест `test_example2_derivative_nilpotent`). Оскільки $V^\lambda=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^m$, оператор $\mathcal N=(\mathcal A-\lambda\mathcal E)|_{V^\lambda}$ нільпотентний, і задача зводиться до нільпотентних операторів.

> [!thm] Пропозиція 3 · с. 261–262 · *A vector of height m generates m independent vectors*
> Якщо $\operatorname{ht}e=m$, то $e,\mathcal Ne,\mathcal N^2e,\dots,\mathcal N^{m-1}e$ лінійно незалежні. Точніше, кожна нетривіальна комбінація $u=\lambda_0e+\lambda_1\mathcal Ne+\dots+\lambda_{m-1}\mathcal N^{m-1}e$ — ненульовий вектор висоти $m-k$, де $k$ — номер першого ненульового коефіцієнта. Зокрема, якщо $\lambda_0\ne0$, то $\operatorname{ht}u=m$.
>
> *Спирається на:* [[#^def-nilpotent|означення 2]]

^prop-3

> [!proof]- Доведення
> 1. **Застосуємо $\mathcal N^{m-k-1}$:** доданки з $\mathcal N^je$, $j>k$, переходять у $\mathcal N^{\ge m}e=0$ — *$\operatorname{ht}e=m$*. Лишається $\mathcal N^{m-k-1}u=\lambda_k\mathcal N^{m-1}e\ne0$ — *$\lambda_k\ne0$, $\mathcal N^{m-1}e\ne0$*.
> 2. **Застосуємо $\mathcal N^{m-k}$:** усі доданки нульові, $\mathcal N^{m-k}u=0$.
> 3. **Висновок:** $\operatorname{ht}u=m-k$, зокрема $u\ne0$ — це й лінійна незалежність. ∎ Тест `test_prop3_cyclic_independent`; Lean `Atlas.Al0604.prop3`.

^proof-prop-3

> [!def] Означення 3 · с. 262 · *Cyclic subspace; nilpotent Jordan block*
> Підпростір $\langle e,\mathcal Ne,\dots,\mathcal N^{m-1}e\rangle$, $m=\operatorname{ht}e$, — **циклічний підпростір** оператора $\mathcal N$, породжений вектором $e$. Він інваріантний. Звуження $\mathcal N$ на нього має висоту $m$, і в базисі $\{\mathcal N^{m-1}e,\mathcal N^{m-2}e,\dots,\mathcal Ne,e\}$ має матрицю
> $$J(0)=\begin{pmatrix}0&1&0&\dots&0&0\\0&0&1&\dots&0&0\\&&\dots&&&\\0&0&0&\dots&0&1\\0&0&0&\dots&0&0\end{pmatrix}$$
> — **нільпотентну жорданову клітку** (порядку $m$); пор. приклад 6.1.4.
>
> *Спирається на:* [[#^prop-3|пропозиція 3]] · [[al.06.01 The matrix of a linear operator#^def-matrix|матриця оператора]]

^def-cyclic

> [!thm] Пропозиція 4 · с. 262–263 · *The cyclic subspace of a vector of maximal height has an invariant complement*
> Нехай $e\in V$ — вектор максимальної висоти $m$ (рівної висоті $\mathcal N$), $U=\langle e,\mathcal Ne,\dots,\mathcal N^{m-1}e\rangle$ — його циклічний підпростір. Тоді існує інваріантний $W\subset V$ з $V=U\oplus W$.
>
> *Спирається на:* [[#^prop-3|пропозиція 3]] · [[#^def-cyclic|циклічний підпростір]]

^prop-4

> [!proof]- Доведення
> 1. **Вибір $W$:** інваріантні підпростори з $U\cap W=0$ існують (наприклад, $0$). Візьмемо максимальний з них (той, що не можна збільшити зі збереженням цих властивостей) — *скінченна розмірність*. Треба довести $U+W=V$.
> 2. **Від супротивного:** $v\notin U+W$. Оскільки $\mathcal N^mv=0\in U+W$, є $k$ з $\mathcal N^{k-1}v\notin U+W$, $\mathcal N^kv\in U+W$. Замінивши $v$ на $\mathcal N^{k-1}v$, вважаємо $\mathcal Nv\in U+W$.
> 3. **Розклад $\mathcal Nv$:** $\mathcal Nv=u+w$, $u\in U$, $w\in W$. З $\mathcal N^mv=0$ маємо $\mathcal N^{m-1}u+\mathcal N^{m-1}w=0$. Отже $\mathcal N^{m-1}u=0$ — *$U$, $W$ інваріантні й незалежні*. Тобто $\operatorname{ht}u<m$.
> 4. **$u\in\mathcal NU$:** за [[#^prop-3|пропозицією 3]] вектор з $U$ висоти $<m$ має $\lambda_0=0$, тобто $u\in\mathcal NU=\langle\mathcal Ne,\dots,\mathcal N^{m-1}e\rangle$. Нехай $u=\mathcal Nu'$, $u'\in U$.
> 5. **Підправляємо $v$:** $\mathcal N(v-u')=w\in W$. Заміна $v\mapsto v-u'$ (усе ще $\notin U+W$) дає $\mathcal Nv\in W$.
> 6. **Більший $W$:** $W'=W+\langle v\rangle$ інваріантний — *$\mathcal Nv\in W$*.
> 7. **$U\cap W'=0$:** якщо $0\ne y\in U\cap W'$, то $y=z+\lambda v$, $z\in W$, $\lambda\ne0$ — *$U\cap W=0$*. Поділивши на $\lambda$, маємо $y=z+v$, тож $v=y-z\in U+W$ — суперечність.
> 8. **Висновок:** $W'\supsetneq W$ суперечить максимальності, отже $U+W=V$. ∎ Тест `test_prop4_needs_maximal_height`.

^proof-prop-4

Умова «максимальної висоти» суттєва, і це видно на найменшому прикладі. Для $\mathcal N=J(0)_2\oplus J(0)_1$ ($\mathcal Ne_2=e_1$, $\mathcal Ne_1=\mathcal Ne_3=0$) циклічний підпростір $\langle e_1\rangle$ вектора висоти 1 не має інваріантного доповнення. Інваріантна площина, що містить вектор з ненульовою $e_2$-компонентою, містить і його образ $\propto e_1$. Решта площин лежить у $\langle e_1,e_3\rangle\ni e_1$.

> [!thm] Теорема 2 · с. 263–264 · *Cyclic decomposition of a nilpotent operator*
> Простір $V$ можна розкласти в пряму суму циклічних підпросторів нільпотентного оператора $\mathcal N$. Кількість доданків у такому розкладі дорівнює $\dim\operatorname{Ker}\mathcal N$.
>
> *Спирається на:* [[#^prop-4|пропозиція 4]] · [[#^def-cyclic|циклічний підпростір]]

^thm-2

> [!proof]- Доведення
> 1. **Індукція за $n=\dim V$:** для $n=1$ очевидно.
> 2. **Крок:** $U$ — циклічний підпростір вектора максимальної висоти, $V=U\oplus W$ з інваріантним $W$ — *[[#^prop-4|пропозиція 4]]*. За припущенням індукції $W$ — пряма сума циклічних; разом з $U$ — розклад $V$.
> 3. **Кількість:** для $V=V_1\oplus\dots\oplus V_k$ (циклічні) маємо $\operatorname{Ker}\mathcal N=\operatorname{Ker}\mathcal N|_{V_1}\oplus\dots\oplus\operatorname{Ker}\mathcal N|_{V_k}$ — *інваріантність доданків*.
> 4. **У циклічному:** $\dim\operatorname{Ker}\mathcal N|_{V_i}=1$ — ядро $J(0)$ одновимірне. Отже $\dim\operatorname{Ker}\mathcal N=k$. ∎ Тест `test_thm2_number_of_cyclic_summands`.

^proof-2

Доведення Вінберга не каже, *як* знайти циклічний розклад. Конструктивна версія — «ланцюжки зверху вниз». Для $k=h,h-1,\dots,1$ доповнюємо $\operatorname{Ker}\mathcal N^{k-1}+\langle\text{вже знайдені вектори висоти }k\rangle$ до $\operatorname{Ker}\mathcal N^k$. Нові вектори — вершини ланцюжків довжини $k$ (функція `jordan_chains`). Числа $d_k=\dim\operatorname{Ker}\mathcal N^k$ визначають усе: на висоті $k$ живуть $d_k-d_{k-1}$ векторів, тобто стільки ланцюжків мають довжину $\ge k$. Ланцюжки — стовпці діаграми Юнга.

![[al.06.04-young-diagram.svg]]

### Жорданова форма (с. 264–265)

Повернімося до довільного $\mathcal A$. На циклічному підпросторі нільпотентного $\mathcal N=(\mathcal A-\lambda\mathcal E)|_{V^\lambda}$ оператор $\mathcal A$ має матрицю
$$J(\lambda)=J(0)+\lambda E=\begin{pmatrix}\lambda&1&0&\dots&0&0\\0&\lambda&1&\dots&0&0\\&&\dots&&&\\0&0&0&\dots&\lambda&1\\0&0&0&\dots&0&\lambda\end{pmatrix}$$
— **жорданову клітку** з власним значенням $\lambda$.

> [!def] Означення 4 · с. 264 · *Jordan matrix*
> **Жорданова матриця** — клітинно-діагональна матриця $J=\operatorname{diag}(J_1,J_2,\dots,J_k)$, де $J_1,\dots,J_k$ — жорданові клітки (з будь-якими власними значеннями й порядками).
>
> *Спирається на:* [[#^def-cyclic|$J(0)$]]

^def-jordan

> [!thm] Теорема 3 і наслідок · с. 264 · *Jordan normal form*
> Якщо $f_{\mathcal A}(t)$ розкладається на лінійні множники, то існує базис, у якому матриця $\mathcal A$ жорданова. **Наслідок:** матриця будь-якого лінійного оператора над $\mathbb C$ зводиться до жорданової форми. Такий базис — **жордановий**. Його вибір дуже неоднозначний, але сама жорданова форма визначена однозначно з точністю до перестановки клітин (доведення — у §9.3).
>
> *Спирається на:* [[#^thm-1|теорема 1]] · [[#^thm-2|теорема 2]]

^thm-3

> [!proof]- Доведення
> 1. **Кореневий розклад:** $V=\bigoplus V^{\lambda_i}$ з інваріантними доданками — *[[#^thm-1|теорема 1]]*; матриця $\mathcal A$ клітинно-діагональна з клітинами $\mathcal A|_{V^{\lambda_i}}$ — *[[al.06.01 The matrix of a linear operator#^thm-blocks|(8)]]*.
> 2. **Кожен доданок:** $\mathcal N_i=(\mathcal A-\lambda_i\mathcal E)|_{V^{\lambda_i}}$ нільпотентний, $V^{\lambda_i}$ — пряма сума циклічних підпросторів $\mathcal N_i$ — *[[#^thm-2|теорема 2]]*.
> 3. **Клітина:** на кожному циклічному підпросторі в базисі $\{\mathcal N_i^{m-1}e,\dots,e\}$ маємо $\mathcal A=\lambda_i\mathcal E+\mathcal N_i$ з матрицею $J(\lambda_i)$.
> 4. **Наслідок:** над $\mathbb C$ кожен многочлен розкладається на лінійні множники — *основна теорема алгебри*. ∎ Тести `test_thm3_jordan_basis`, `test_block_counts`.

^proof-3

![[al.06.04-jordan-basis.svg]]

Очевидно, сума порядків клітин з власним значенням $\lambda$ дорівнює $\dim V^\lambda$, тобто кратності $\lambda$ як кореня $f_{\mathcal A}$. З другої частини теореми 2 випливає, що кількість клітин з власним значенням $\lambda$ дорівнює $\dim V_\lambda(\mathcal A)$.

Матриці $A$ і $B$ **подібні**, якщо $B=C^{-1}AC$ для деякої невиродженої $C$ ([[al.06.01 The matrix of a linear operator#^thm-5|формула (5)]]). Подібні матриці — це матриці одного оператора в різних базисах. Наслідок теореми 3 переформулюється так: кожна комплексна матриця подібна жордановій.

> [!thm] Задачі 2–3 Вінберга · с. 265 · *Largest block = height of N; A is similar to Aᵀ*
> 2. Найбільший порядок жорданових клітин з власним значенням $\lambda$ дорівнює висоті нільпотентного оператора $\mathcal N=(\mathcal A-\lambda\mathcal E)|_{V^\lambda}$.
> 3. Кожна комплексна матриця подібна своїй транспонованій.
>
> *Спирається на:* [[#^thm-3|теорема 3]] · [[#^def-nilpotent|висота нільпотентного]]

^thm-problems-2-3

> [!proof]- Розв'язок
> 1. **Задача 2:** у жордановому базисі $\mathcal N=\bigoplus J(0)_{m_i}$, а $J(0)_m^k=0\iff k\ge m$ — *одиниці зсуваються на $k$ діагоналей вгору*. Тож $\mathcal N^k=0\iff k\ge\max m_i$.
> 2. **Задача 3, одна клітка:** нехай $P$ — матриця оборотного порядку базису ($Pe_i=e_{m+1-i}$, $P=P^{-1}$). Тоді $PJ(\lambda)P=J(\lambda)^\top$ — *перестановка базису в зворотному порядку переносить одиниці з наддіагоналі на піддіагональ*.
> 3. **Задача 3, загалом:** $A=CJC^{-1}$, $P$ — блочна оборотна перестановка, $J^\top=PJP$. Тоді $A^\top=C^{-\top}J^\top C^\top=C^{-\top}PJPC^\top=S^{-1}AS$ з $S=CPC^\top$. ∎ Тести `test_problem1_problem2_heights`, `test_problem3_similar_to_transpose`; Lean `Atlas.Al0604.transpose_similar2`, `Atlas.Al0604.nilpotent_block3`.

^proof-problems-2-3

> [!gap] Однозначність жорданової форми
> Вінберг відкладає доведення до §9.3. Але воно вже випливає зі сказаного. Числа $d_k(\lambda)=\dim\operatorname{Ker}(\mathcal A-\lambda\mathcal E)^k=n-\operatorname{rk}(A-\lambda E)^k$ не залежать від базису (ранг — інваріант подібності, [[al.06.01 The matrix of a linear operator#^thm-algebra|§06.01]]). Для жорданової матриці кількість клітин з $\lambda$ розміру $\ge k$ дорівнює $d_k-d_{k-1}$: кожна клітина розміру $\ge k$ додає рівно 1 до $\dim\operatorname{Ker}$ на кроці $k$. Отже, набір розмірів клітин — інваріант (функція `block_sizes_from_chain`, тест `test_thm3_jordan_basis`).

^gap-uniqueness

> [!verify] с. 258–265
> Звірте: вступ про дві перешкоди і §9.5; означення 1, «высотой», нульовий вектор висоти 0; приклад 1 ($p(x)e^{\lambda x}$, висота $\deg p+1$); $f=(\mathcal A-\lambda\mathcal E)^{m-1}e$; «корневым подпространством», $V^\lambda(\mathcal A)\supset V_\lambda(\mathcal A)$; ланцюжок ядер; нільтрикутна матриця, наслідки 1)–2); задачу 1; пропозицію 1 і доведення ($f_{\mathcal A}(t)=f_{\mathcal B}(t)\det(tE-C)$, $\mathcal Ae=\lambda e+u$); пропозицію 2 і доведення; теорему 1; означення 2, приклад 2; означення висоти вектора, $\operatorname{ht}e$; пропозицію 3 і доведення ($\mathcal N^{m-k-1}u=\lambda_k\mathcal N^{m-1}e$); означення 3, матрицю $J(0)$ і базис $\{\mathcal N^{m-1}e,\dots,e\}$, «ср. пример 1.4»; пропозицію 4 і доведення ($W'=W+\langle v\rangle$); теорему 2 і доведення; $J(\lambda)=J(0)+\lambda E$; означення 4; теорему 3, наслідок, «жордановым», §9.3; суми порядків і кількість клітин; задачі 2–3; означення подібності.

^verify-p258-jordan

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| теорема 1, теорема 3 | $f_{\mathcal A}$ розкладається на лінійні множники | поворот на $90°$ над $\mathbb R$: $f=t^2+1$, кореневих підпросторів немає |
| пропозиція 4 | $e$ максимальної висоти | $J(0)_2\oplus J(0)_1$, $e=e_1$: $\langle e_1\rangle$ не має інваріантного доповнення |
| пропозиція 3 | $\operatorname{ht}e=m$ (саме висота) | $e$ висоти 2 у $J(0)_3$: $e,\mathcal Ne,\mathcal N^2e=e,\mathcal Ne,0$ — залежні |
| діагоналізовність | усі клітини розміру 1 | $J(0)_2$: $f=t^2$, як у $0$, але $\operatorname{rk}=1\ne0$ — не подібні |
| $f_{\mathcal A}$ і $\dim\operatorname{Ker}$ визначають форму | — (не визначають) | $J(0)_2\oplus J(0)_2$ і $J(0)_3\oplus J(0)_1$: $f=t^4$, $\dim\operatorname{Ker}=2$, висоти 2 і 3 |
| неперервність форми | — (розривна) | $J_n(0)+\varepsilon E_{n1}$ діагоналізовна з власними значеннями на колі $\varepsilon^{1/n}$ |

![[al.06.04-instability.svg]]

## Застосування

### Диференціальні рівняння і динаміка

> [!app] Звідки береться $te^{\lambda t}$
> Розв'язок $x'=Ax$ — $x(t)=e^{tA}x_0=Ce^{tJ}C^{-1}x_0$, а $e^{tJ(\lambda)}=e^{\lambda t}\sum_{k<m}\frac{t^k}{k!}J(0)^k$. Жорданова клітина розміру $m$ дає множники $t^ke^{\lambda t}$, $k<m$. Тому кратний корінь з одним власним вектором — це критичне згасання ([[#^task-damping|задача 5]]), вироджений вузол на фазовому портреті, резонанс при кратному корені на уявній осі. Стійкість за Ляпуновим на межі ($\operatorname{Re}\lambda=0$) визначає саме розмір клітин: $J(i\omega)_1$ — обмежений рух, $J(i\omega)_2$ — лінійне зростання $t$.

![[al.06.04-phase-portraits.svg]]

### Машинне навчання і Scientific ML

> [!ml] Лінійні RNN, SSM і нестійкість
> Стани лінійних рекурентних шарів і state-space models (S4, Mamba, LRU) еволюціонують як $x_{k+1}=Ax_k$. Їх параметризують діагональними (або діагональ + малий ранг) матрицями. Справа не лише в швидкості: жорданові клітини дають поліноміальне зростання $k^j\lambda^k$ і погано обумовлені. Koopman/DMD-аналіз динамічних систем шукає власні значення оператора переходу; кратні власні значення з дефектом — патологічний випадок, де DMD дає артефакти. Нестійкість жорданової форми ($\varepsilon^{1/n}$) — причина, чому для несиметричних матриць дивляться на псевдоспектр і розклад Шура, а не на Жордана.

### Теорія керування і сигнали

> [!app] Керованість і кратні полюси
> Передавальна функція з кратним полюсом $(s-\lambda)^{-m}$ — це жорданова клітина розміру $m$ у мінімальній реалізації. Канонічні форми керованості й спостережуваності (супровідна матриця) мають рівно одну клітину на кожне власне значення: циклічний вектор = вхід, що «збуджує» весь простір. Рекурентності з кратним коренем ([[#^task-recurrence|задача 6]]) — дискретний аналог: $a_k=(c_1+c_2k)r^k$.

### Чисельна лінійна алгебра

> [!app] Чому Жордана не обчислюють
> Жорданова форма — розривна функція матриці: як завгодно мале збурення робить будь-яку матрицю діагоналізовною. Тому бібліотеки (LAPACK, `numpy.linalg`) повертають розклад Шура або власні вектори, які в майже-дефектному випадку майже паралельні (велике число обумовленості $C$). Точний Жордан рахують лише символьно або над $\mathbb Q$ — як `jordan_basis` у нашому коді.

## Термінологія

| uk | en | ru (Вінберг) | fr |
|---|---|---|---|
| кореневий вектор | root (generalized eigen-) vector | корневой вектор | vecteur propre généralisé |
| висота | height | высота | hauteur |
| кореневий підпростір | root subspace, generalized eigenspace | корневое подпространство | sous-espace caractéristique |
| нільпотентний оператор | nilpotent operator | нильпотентный оператор | opérateur nilpotent |
| циклічний підпростір | cyclic subspace | циклическое подпространство | sous-espace cyclique |
| (нільпотентна) жорданова клітка | (nilpotent) Jordan block | (нильпотентная) жорданова клетка | bloc de Jordan |
| жорданова матриця | Jordan matrix | жорданова матрица | matrice de Jordan |
| жорданів базис | Jordan basis | жорданов базис | base de Jordan |
| жорданова (нормальна) форма | Jordan normal form | жорданова форма | forme normale de Jordan (réduite de Jordan) |
| подібні матриці | similar matrices | подобные матрицы | matrices semblables |
| нільтрикутна матриця | strictly triangular matrix | нильтреугольная матрица | matrice strictement triangulaire |

> [!verify] Термінологія
> Зі скану: «корневым вектором», «высотой», «корневым подпространством», «нильпотентным», «циклическим подпространством», «нильпотентной жордановой клеткой», «жордановой клеткой», «Жордановой матрицей», «жордановым» (базис), «подобными», «нильтреугольной». Французькі терміни — наші.

^verify-terms

## Код і тести

- `src/mathkit/core/linear_operators.py`, розділ §06.04 (точна арифметика над $\mathbb Q$):
  - кореневі вектори й підпростори: `sub_scalar`, `mat_pow`, `apply`, `kernel_basis`, `root_height`, `kernel_chain`, `root_subspace_dim`;
  - нільпотентні: `nilpotent_height`, `cyclic_vectors`, `block_sizes_from_chain`;
  - жорданова форма: `jordan_block`, `jordan_matrix`, `jordan_chains` (ланцюжки зверху вниз), `jordan_basis`, `jordan_structure`, `transpose_similarity` (задача 3);
  - приклад 1 і задачі: `quasi_poly_derivative`, `exp_jordan_block`, `perturbed_block_eigs`, `damped_solution`, `recurrence_double_root`.
- Тести: `tests/theorems/test_al_06_04_jordan_form.py` (27; hypothesis генерує жорданову структуру й випадкову цілу $C$, а тести відновлюють її з $A=CJC^{-1}$ точно).
- Рисунки: `src/mathkit/figures/algebra/al_06_jordan_form.py` (7; обертова webp з кореневими підпросторами в $\mathbb R^3$).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch06/JordanForm.lean`
> - означення 1: `Atlas.Al0604.root_iff`, `Atlas.Al0604.eigen_le_root`, `Atlas.Al0604.eigen_of_height`;
> - пропозиція 2: `Atlas.Al0604.prop2`; теорема 1: `Atlas.Al0604.thm1`;
> - пропозиція 3: `Atlas.Al0604.prop3` (повне доведення з мінімальним ненульовим коефіцієнтом), `Atlas.Al0604.pow_pow_apply`;
> - клітки: `Atlas.Al0604.nilpotent_block3`, `Atlas.Al0604.transpose_similar2`.

## Вправи

**1.** Знайдіть жорданову форму $A=\begin{pmatrix}3&1&0\\-1&1&0\\0&0&2\end{pmatrix}$ і жорданів базис.

> [!solution]-
> 1. **Многочлен:** $f=\big((t-3)(t-1)+1\big)(t-2)=(t-2)^3$.
> 2. **Ядра:** $A-2E=\begin{pmatrix}1&1&0\\-1&-1&0\\0&0&0\end{pmatrix}$, ранг 1, $d_1=2$; $(A-2E)^2=0$, $d_2=3$.
> 3. **Структура:** клітин розміру $\ge1$ — 2, розміру $\ge2$ — 1: $J=J(2)_2\oplus J(2)_1$.
> 4. **Базис:** вершина ланцюжка $e=(1,0,0)\notin\operatorname{Ker}(A-2E)$, $(A-2E)e=(1,-1,0)$; доповнення ядра — $(0,0,1)$. $C=\begin{pmatrix}1&1&0\\-1&0&0\\0&0&1\end{pmatrix}$. ∎

**2.** Доведіть, що нільпотентний оператор має $f_{\mathcal N}(t)=t^n$ і що $\mathcal N^n=0$.

> [!solution]-
> Єдине власне значення — 0: $\mathcal Ne=\mu e$, $e\ne0$ ⇒ $0=\mathcal N^me=\mu^me$ ⇒ $\mu=0$. Над $\overline K$ $f_{\mathcal N}$ розкладається, усі корені нульові ⇒ $f=t^n$. Висота $\le\dim V^0=n$ — *[[#^thm-problem-1|задача 1]]* ⇒ $\mathcal N^n=0$. ∎

**3.** Скільки існує класів подібності нільпотентних матриць $4\times4$? Опишіть їх ланцюжками $(d_1,d_2,d_3)$.

> [!solution]-
> Стільки, скільки розбиттів числа 4: $4$, $3+1$, $2+2$, $2+1+1$, $1+1+1+1$ — п'ять. Ланцюжки $(d_1,d_2,d_3)$: $(1,2,3)$, $(2,3,4)$, $(2,4,4)$, $(3,4,4)$, $(4,4,4)$ — усі різні, тож ланцюжок ядер повністю розрізняє класи ([[#^gap-uniqueness|однозначність]]). ∎

**4.** Доведіть, що оператор діагоналізовний тоді й лише тоді, коли $V^\lambda=V_\lambda$ для кожного $\lambda$ (і $f_{\mathcal A}$ розкладається).

> [!solution]-
> $V^\lambda=V_\lambda$ ⇔ $\mathcal N=(\mathcal A-\lambda\mathcal E)|_{V^\lambda}=0$ ⇔ усі клітини з $\lambda$ розміру 1 — *[[#^thm-problems-2-3|задача 2]]*. Усі клітини розміру 1 ⇔ $J$ діагональна. ∎

## Задачі

### Задача 4. Експонента жорданової клітки

Доведіть, що $e^{tJ(\lambda)}=e^{\lambda t}\sum_{k=0}^{m-1}\frac{t^k}{k!}J(0)^k$, і запишіть $e^{tJ(\lambda)}$ для $m=3$.

> [!solution]- Розв'язок
> 1. **Комутування:** $J(\lambda)=\lambda E+J(0)$, $\lambda E$ комутує з усім ⇒ $e^{tJ(\lambda)}=e^{\lambda t}e^{tJ(0)}$.
> 2. **Ряд обривається:** $J(0)^m=0$ — *[[#^thm-problems-2-3|задача 2]]*.
> 3. **$m=3$:** $e^{\lambda t}\begin{pmatrix}1&t&t^2/2\\0&1&t\\0&0&1\end{pmatrix}$.
>
> **Відповідь:** як вище. Тест `test_task_exp_jordan` (звірка з `scipy.linalg.expm`).

^task-exp

### Задача 5. Критичне згасання

Розв'яжіть $x''+2\zeta x'+x=0$, $x(0)=1$, $x'(0)=0$ при $\zeta=1$ через жорданову форму матриці системи.

> [!solution]- Розв'язок
> 1. **Система:** $X=(x,x')$, $X'=AX$, $A=\begin{pmatrix}0&1\\-1&-2\end{pmatrix}$, $f=(t+1)^2$.
> 2. **Форма:** $A+E=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}\ne0$, $d_1=1$ ⇒ $J=J(-1)_2$ — *[[#^thm-2|теорема 2]]*: одна клітина.
> 3. **Розв'язок:** $x(t)=(c_1+c_2t)e^{-t}$ — *[[#^task-exp|задача 4]]*; з початкових умов $c_1=1$, $c_2=1$.
>
> ![[al.06.04-task-damping.svg]]
>
> **Відповідь:** $x(t)=(1+t)e^{-t}$. Тест `test_task_critical_damping`.

^task-damping

### Задача 6. Рекурентність з кратним коренем

Знайдіть загальний член $a_k=2r\,a_{k-1}-r^2a_{k-2}$.

> [!solution]- Розв'язок
> 1. **Супровідна матриця:** $\begin{pmatrix}a_{k-1}\\a_k\end{pmatrix}=M\begin{pmatrix}a_{k-2}\\a_{k-1}\end{pmatrix}$, $M=\begin{pmatrix}0&1\\-r^2&2r\end{pmatrix}$, $f=(t-r)^2$, $M-rE\ne0$ ⇒ $M\sim J(r)_2$.
> 2. **Степені:** $J(r)^k=\begin{pmatrix}r^k&kr^{k-1}\\0&r^k\end{pmatrix}$ — *біном для комутуючих $rE$ і $J(0)$, $J(0)^2=0$*.
> 3. **Підстановка:** $a_k=(c_1+c_2k)r^k$; з $a_0,a_1$: $c_1=a_0$, $c_2=a_1/r-a_0$.
>
> ![[al.06.04-task-recurrence.svg]]
>
> **Відповідь:** $a_k=\big(a_0+(a_1/r-a_0)k\big)r^k$. Тест `test_task_recurrence_double_root`.

^task-recurrence

### Задача 7. Нільпотентні 3×3

Класифікуйте нільпотентні матриці $3\times3$ з точністю до подібності і визначте клас для $\begin{pmatrix}2&-4&0\\1&-2&0\\3&-6&0\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. **Класи:** розбиття 3: $(3)$, $(2,1)$, $(1,1,1)$ — ланцюжки $(d_1,d_2)=(1,2),(2,3),(3,3)$.
> 2. **Матриця:** ранг 1 ⇒ $d_1=2$; квадрат нульовий ⇒ $d_2=3$. Клас $(2,1)$: $J(0)_2\oplus J(0)_1$.
>
> **Відповідь:** три класи; дана матриця подібна $J(0)_2\oplus J(0)_1$. Тест `test_task_nilpotent_3x3_classes`.

## Перевірка

- [ ] Звірка: [[#^verify-p258-jordan|с. 258–265]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-problem-1|задача 1]], [[#^proof-prop-1|пропозиція 1]], [[#^proof-prop-2|пропозиція 2]], [[#^proof-prop-3|пропозиція 3]], [[#^proof-prop-4|пропозиція 4]], [[#^proof-2|теорема 2]], [[#^proof-3|теорема 3]], [[#^proof-problems-2-3|задачі 2–3]].
- [ ] Прогалина: [[#^gap-uniqueness|однозначність форми]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–4, задачі 4–7, застосування, алгоритм `jordan_chains`.

## Відкриті питання

- #q Пропозиція 4 доводиться вибором *максимального* $W$ — неконструктивно. Наш алгоритм «зверху вниз» конструктивний. Чи можна перетворити доведення Вінберга на алгоритм напряму (і якої складності)?
- #q Над $\mathbb R$ без комплексифікації: «дійсна жорданова форма» з клітинами $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ на діагоналі й $E_2$ над нею. Чекаємо §9.5.
