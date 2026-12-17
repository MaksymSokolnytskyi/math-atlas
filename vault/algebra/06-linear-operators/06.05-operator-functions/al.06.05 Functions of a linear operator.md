---
type: section
node: al.06.05
src: "vinberg с. 265–276"
created: 2026-12-17
tags: [section]
---

# §06.05 Функції від лінійного оператора

*Functions of a linear operator* · 6. Лінійні оператори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.06.04 Jordan normal form|§06.04]]

Джерело: Вінберг, «Курс алгебры», с. 265–276. Сторінки: `uv run mathkit section al.06.05 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> Polynomials can be evaluated at an operator: $f(\mathcal A)=a_0\mathcal A^m+\dots+a_m\mathcal E$, and $f\mapsto f(\mathcal A)$ is a ring homomorphism (24).
> - **Minimal polynomial.** Since $\dim L(V)<\infty$, some nonzero $f$ annihilates $\mathcal A$. The monic annihilating polynomial of least degree is $m_{\mathcal A}$, and every annihilating polynomial is divisible by it. **Lemma 1:** for a Jordan block $J_m(\lambda)$ it is $(t-\lambda)^m$. **Theorem 1:** $m_{\mathcal A}=\prod(t-\lambda_i)^{m_i}$, $m_i$ the largest block for $\lambda_i$. **Corollary 1:** $\mathcal A$ is diagonalizable ⇔ $m_{\mathcal A}$ has simple roots (e.g. $\mathcal A^m=\mathcal E$ over $\mathbb C$). **Corollary 2:** restrictions of diagonalizable operators to invariant subspaces are diagonalizable. **Corollary 3 (Cayley–Hamilton):** $f_{\mathcal A}(\mathcal A)=0$.
> - **Computing $f(\mathcal A)$.** Reduce modulo $f_{\mathcal A}$: $f(\mathcal A)=p(\mathcal A)$, $\deg p<n$, where $p$ is fixed by the values $p^{(j)}(\lambda_i)=f^{(j)}(\lambda_i)$, $j<k_i$ (27). **Proposition 1:** Hermite interpolation with multiple nodes is uniquely solvable. **Example 3:** a closed form of $A^m$.
> - **Analytic functions.** All norms on a finite-dimensional space are equivalent (**Proposition 2**; false in infinite dimension). Absolutely convergent series converge (**Propositions 3–4**). The operator norm is submultiplicative (**Proposition 5**). **Theorem 2:** if $\sum a_mt^m$ converges for $|t|<R$, then $\sum a_m\mathcal A^m$ converges absolutely when $\|\mathcal A\|<R$. **Theorem 3:** then still $f(\mathcal A)=p(\mathcal A)$ with the same interpolation.
> - **Exponential.** $e^{\mathcal A}=\sum\mathcal A^k/k!$; **Theorem 4:** $e^{\mathcal A+\mathcal B}=e^{\mathcal A}e^{\mathcal B}$ when $\mathcal A\mathcal B=\mathcal B\mathcal A$; $\mathcal G(t)=e^{t\mathcal A}$ is a one-parameter group; **Theorem 5:** $\mathcal G'(t)=\mathcal G(t)\mathcal A$, so $x(t)=e^{tA}x_0$ solves $x'=Ax$ (36). Examples: $e^{t\mathcal D}f(x)=f(x+t)$ (Taylor), $e^{t\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)}$ is a rotation, and an explicit $e^{tA}$ via interpolation (Example 9).

## Навіщо цей розділ

Жорданова форма ([[al.06.04 Jordan normal form|§06.04]]) класифікує оператори. Цей параграф *використовує* класифікацію для обчислень: як порахувати $A^{100}$, $e^{tA}$, $\sqrt A$, $(E-A)^{-1}$, не зводячи матрицю до жорданової форми явно. Ключова ідея — $f(A)$ залежить лише від значень $f$ і кількох її похідних на спектрі $A$. Тому будь-яку функцію можна замінити многочленом степеня $<n$, що має на спектрі ті самі «струми» (значення й похідні до кратності).

Застосування повсюдні. $e^{tA}$ — розв'язок кожної лінійної системи ОДР зі сталими коефіцієнтами, від електричних кіл до лінеаризованої механіки. Степені $A^m$ — це ланцюги Маркова, рекурентності, ітераційні методи. Ряд Неймана $(E-A)^{-1}=\sum A^m$ — модель Леонтьєва, PageRank, борнівське наближення. У ML ті самі об'єкти — лінійні шари state-space моделей ($e^{\Delta A}$ при дискретизації S4/Mamba), нейронні ОДР, матрична експонента в групах Лі для обертань (SO(3) у робототехніці й 3D-зорі).

Що варто винести:
1. $f\mapsto f(\mathcal A)$ — гомоморфізм кілець; його ядро — многочлени, кратні мінімальному $m_{\mathcal A}$.
2. $m_{\mathcal A}=\prod(t-\lambda_i)^{m_i}$ (найбільші клітини), $f_{\mathcal A}=\prod(t-\lambda_i)^{k_i}$ (кратності). Діагоналізовність ⇔ $m_{\mathcal A}$ без кратних коренів. $f_{\mathcal A}(\mathcal A)=0$.
3. $f(\mathcal A)=p(\mathcal A)$, де $p$ інтерполює $f$ з похідними на спектрі. Це працює для многочленів і для збіжних степеневих рядів.
4. $e^{t\mathcal A}$ — група, похідна $\mathcal Ae^{t\mathcal A}$; $e^{\mathcal A+\mathcal B}=e^{\mathcal A}e^{\mathcal B}$ лише для комутуючих.

## Розбір

### Многочлени від оператора й мінімальний многочлен (с. 265–268)

Нехай $\mathcal A$ — лінійний оператор в $n$-вимірному просторі $V$ над $K$. Для $f(t)=a_0t^m+\dots+a_m\in K[t]$ покладемо
$$f(\mathcal A)=a_0\mathcal A^m+a_1\mathcal A^{m-1}+\dots+a_{m-1}\mathcal A+a_m\mathcal E.$$
Ясно, що
$$(f+g)(\mathcal A)=f(\mathcal A)+g(\mathcal A),\qquad(fg)(\mathcal A)=f(\mathcal A)g(\mathcal A).\qquad(24)$$
Так само означується многочлен від матриці. Якщо $A$ — матриця $\mathcal A$ у базисі, то $f(A)$ — матриця $f(\mathcal A)$ у тому самому базисі. Тому $f(C^{-1}AC)=C^{-1}f(A)C$ (тести `test_24_homomorphism`, `test_24_basis_independent`). Друга рівність (24) спирається на те, що степені одного оператора комутують. Для двох різних операторів $(fg)(\mathcal A,\mathcal B)$ уже не має сенсу.

> [!def] Анулюючий і мінімальний многочлени · с. 266 · *Annihilating polynomial, minimal polynomial*
> Многочлен $f\ne0$ з $f(\mathcal A)=0$ — **анулюючий** для $\mathcal A$. Анулюючий многочлен найменшого степеня зі старшим коефіцієнтом 1 — **мінімальний многочлен** $m_{\mathcal A}$. Анулюючі многочлени існують, бо простір $L(V)$ скінченновимірний ($\dim=n^2$): серед $\mathcal E,\mathcal A,\dots,\mathcal A^{n^2}$ є лінійна залежність. Кожен анулюючий многочлен ділиться на $m_{\mathcal A}$; тому $m_{\mathcal A}$ визначений однозначно.
>
> *Спирається на:* [[al.06.01 The matrix of a linear operator#^thm-algebra|алгебра $L(V)$]] · [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division|ділення з остачею]]

^def-minpoly

Подільність доводиться діленням з остачею. Якщо $f=qm_{\mathcal A}+r$ і $f(\mathcal A)=0$, то $r(\mathcal A)=f(\mathcal A)-q(\mathcal A)m_{\mathcal A}(\mathcal A)=0$ за (24). Отже $r$ — анулюючий многочлен меншого степеня, ніж $m_{\mathcal A}$, і тому $r=0$. Мовою алгебри: ядро гомоморфізму $K[t]\to L(V)$, $f\mapsto f(\mathcal A)$, — ідеал, і $m_{\mathcal A}$ — його породжувальний (Lean `Atlas.Al0605.annihilating_dvd`). Мінімальний многочлен оператора дорівнює мінімальному многочлену його матриці в будь-якому базисі.

**Задача 1** (с. 266). $m_0=t$, $m_{\mathcal E}=t-1$ (тест `test_problem1_zero_identity`). Узагалі $m_{\mathcal A}$ має степінь 1 ⇔ $\mathcal A$ скалярний.

Якщо $V$ — пряма сума інваріантних підпросторів, то $m_{\mathcal A}$ — найменше спільне кратне мінімальних многочленів звужень. Справді, $f(\mathcal A)=0$ ⇔ $f(\mathcal A|_{V_i})=0$ для всіх $i$. Тому мінімальний многочлен знаходиться за жордановою формою, і спершу треба знайти його для однієї клітки.

> [!thm] Лема 1 · с. 266 · *Minimal polynomial of a Jordan block*
> Мінімальний многочлен жорданової клітки порядку $m$ з власним значенням $\lambda$ дорівнює $(t-\lambda)^m$.
>
> *Спирається на:* [[al.06.04 Jordan normal form#^def-cyclic|$J(0)$ — нільпотентна висоти $m$]] · [[#^def-minpoly|мінімальний многочлен]]

^lemma-1

> [!proof]- Доведення
> 1. **Нільпотентна частина:** $\mathcal N=\mathcal A-\lambda\mathcal E$ нільпотентний висоти $m$: $(\mathcal A-\lambda\mathcal E)^m=0$, $(\mathcal A-\lambda\mathcal E)^{m-1}\ne0$ — *[[al.06.04 Jordan normal form#^def-cyclic|означення 3 §06.04]]*.
> 2. **Анулює:** $(t-\lambda)^m$ — анулюючий многочлен.
> 3. **Мінімальний:** $m_{\mathcal A}$ ділить $(t-\lambda)^m$ — *[[#^def-minpoly|подільність]]*, тож $m_{\mathcal A}=(t-\lambda)^k$, $k\le m$. Але $(t-\lambda)^{m-1}$ не анулює, а отже й жоден власний дільник. Тому $k=m$. ∎ Тест `test_lemma1_jordan_block`.

^proof-lemma-1

> [!thm] Теорема 1 і наслідки 1–3 · с. 267–268 · *Minimal polynomial via the Jordan form; Cayley–Hamilton*
> Нехай $f_{\mathcal A}$ розкладається на лінійні множники, $\lambda_1,\dots,\lambda_s$ — усі різні корені. Тоді
> $$m_{\mathcal A}(t)=\prod_{i=1}^s(t-\lambda_i)^{m_i},$$
> де $m_i$ — найбільший порядок жорданових клітин з власним значенням $\lambda_i$.
> 1. Жорданова форма $\mathcal A$ діагональна ⇔ $m_{\mathcal A}$ не має кратних коренів.
> 2. Якщо жорданова форма $\mathcal A$ діагональна, то й жорданова форма звуження $\mathcal A|_U$ на будь-який інваріантний $U\subset V$ діагональна.
> 3. **(Гамільтон — Келі)** $f_{\mathcal A}(\mathcal A)=0$.
>
> *Спирається на:* [[#^lemma-1|лема 1]] · [[al.06.04 Jordan normal form#^thm-3|теорема 3 §06.04]] · [[#^def-minpoly|НСК для прямої суми]]

^thm-1

> [!proof]- Доведення
> 1. **Теорема 1:** у жордановому базисі $\mathcal A$ — пряма сума клітин $J_{m}(\lambda_i)$ — *[[al.06.04 Jordan normal form#^thm-3|теорема 3 §06.04]]*. $m_{\mathcal A}$ — НСК їхніх мінімальних многочленів $(t-\lambda_i)^m$ — *[[#^lemma-1|лема 1]]*. НСК степенів одного двочлена — найбільший степінь, а різні $\lambda_i$ дають взаємно прості множники.
> 2. **Наслідок 1:** діагональна форма ⇔ усі $m_i=1$ ⇔ $m_{\mathcal A}$ без кратних коренів.
> 3. **Наслідок 2:** $m_{\mathcal A}$ анулює і $\mathcal A|_U$, тож $m_{\mathcal A|_U}$ ділить $m_{\mathcal A}$ — *[[#^def-minpoly|подільність]]*. Дільник многочлена без кратних коренів сам їх не має; $f_{\mathcal A|_U}$ ділить $f_{\mathcal A}$ і розкладається — *[[al.06.02 Eigenvectors#^prop-2|пропозиція 2 §06.02]]*. Далі наслідок 1.
> 4. **Наслідок 3:** $m_i\le k_i$ — *сума порядків клітин з $\lambda_i$ дорівнює кратності $k_i$*. Тож $m_{\mathcal A}$ ділить $f_{\mathcal A}=\prod(t-\lambda_i)^{k_i}$, і $f_{\mathcal A}(\mathcal A)=0$. ∎ Тести `test_thm1_minimal_from_jordan`, `test_cor1_diagonalizable_iff_simple_roots`, `test_cor2_restriction_diagonalizable`, `test_cor3_cayley_hamilton`; Lean `Atlas.Al0605.cayley_hamilton`, `Atlas.Al0605.minpoly_dvd_charpoly`.

^proof-1

Наслідок 1 потребує саме *мінімального* многочлена. У $\mathcal E$ характеристичний многочлен $(t-1)^n$ має кратний корінь, а оператор діагональний (тест `test_cor1_char_poly_not_enough`). Перевіряти кратні корені можна без розкладу: $m_{\mathcal A}$ має кратний корінь ⇔ $\gcd(m_{\mathcal A},m'_{\mathcal A})\ne1$ (функція `has_multiple_roots`).

**Приклад 1.** $\mathcal A^m=\mathcal E$ у комплексному просторі ⇒ $t^m-1$ анулює $\mathcal A$. Він не має кратних коренів, тож $m_{\mathcal A}$ теж. Отже, $\mathcal A$ діагоналізовний, а його власні значення — корені $m$-го степеня з 1. Над $\mathbb R$ це хибне: поворот на $120°$ має $A^3=E$, але не має власних векторів (тест `test_example1_finite_order_diagonalizable`). Звідси, наприклад, кожне скінченне представлення скінченної групи над $\mathbb C$ складається з діагоналізовних операторів.

**Приклад 2.** $\mathcal A^3=\mathcal A^2$ ⇔ $m_{\mathcal A}$ ділить $t^2(t-1)$ ⇔ жорданова форма складається лише з клітин $\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$, $(0)$, $(1)$ у будь-якій кількості з сумою порядків $n$. При $n=3$ таких форм 6 (тести `test_example2_a3_eq_a2`, `test_example2_fails_with_bigger_blocks`).

Для $n=2$ теорема Гамільтона — Келі — це $\mathcal A^2-(\operatorname{tr}\mathcal A)\mathcal A+(\det\mathcal A)\mathcal E=0$, і її легко перевірити прямо (Lean `Atlas.Al0605.cayley_hamilton_two`, тест `test_cayley_hamilton_2x2`).

> [!gap] Зауваження 1: Гамільтон — Келі без розкладу $f_{\mathcal A}$
> Вінберг доводить наслідок 3 за умови, що $f_{\mathcal A}$ розкладається. Загальний випадок — через розширення поля $L\supset K$, де $f_{\mathcal A}$ розкладається (§9.5). Матриця $A$ з елементами з $K$ є й матрицею над $L$. Її характеристичний многочлен той самий (визначник не залежить від того, де лежать елементи), і над $L$ він анулює $A$. Вінберг також зауважує, що тим самим доведено: якщо над $K$ розкладається $m_{\mathcal A}$, то розкладається й $f_{\mathcal A}$. Для матриць над будь-яким комутативним кільцем Гамільтон — Келі доводиться і без розширень, через приєднану матрицю: $(tE-A)\operatorname{adj}(tE-A)=f_A(t)E$ (так у mathlib: `Matrix.aeval_self_charpoly`).

^gap-cayley-hamilton

### Інтерполяція з кратними вузлами (с. 268–270)

Гамільтон — Келі зводить обчислення будь-якого многочлена від $\mathcal A$ до многочлена степеня $<n$. Поділимо $f$ на $f_{\mathcal A}$:
$$f=qf_{\mathcal A}+p,\quad\deg p<n.\qquad(25)$$
Тоді $f(\mathcal A)=p(\mathcal A)$ (тест `test_25_reduce_mod_char_poly`). Нехай $K=\mathbb R$ або $\mathbb C$ і $f_{\mathcal A}$ розкладається, $\lambda_1,\dots,\lambda_s$ — різні корені кратностей $k_1,\dots,k_s$:
$$k_1+\dots+k_s=n.\qquad(26)$$
$\lambda_i$ — корінь $f_{\mathcal A}$ кратності $k_i$, тож $qf_{\mathcal A}$ і його похідні до порядку $k_i-1$ дорівнюють нулю в $\lambda_i$. З (25)
$$f^{(j)}(\lambda_i)=p^{(j)}(\lambda_i)\quad\text{при }i=1,\dots,s;\ j=0,1,\dots,k_i-1.\qquad(27)$$
(Тут $f^{(0)}=f$.)

> [!thm] Пропозиція 1 · с. 269 · *Hermite interpolation with multiple nodes*
> Нехай $\lambda_1,\dots,\lambda_s\in K$ — різні числа, $k_1,\dots,k_s$ — натуральні з (26), $P_n$ — простір многочленів степеня $<n$. Відображення
> $$\varphi\colon P_n\to K^n,\qquad p\mapsto\big(p^{(j)}(\lambda_i):i=1,\dots,s;\ j=0,\dots,k_i-1\big)$$
> — ізоморфізм векторних просторів.
>
> *Спирається на:* [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count|кількість коренів з кратностями]] · [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative|кратність і похідні]] · [[al.05.02 Linear maps#^thm-2|ранг і ядро]]

^prop-1

> [!proof]- Доведення
> 1. **Лінійність:** очевидна.
> 2. **Розмірності:** $\dim P_n=\dim K^n=n$, тож досить $\operatorname{Ker}\varphi=0$ — *ін'єктивне лінійне відображення між просторами однакової розмірності — ізоморфізм*.
> 3. **Ядро:** $p\in\operatorname{Ker}\varphi$ ⇔ кожне $\lambda_i$ — корінь $p$ кратності $\ge k_i$ — *$p^{(j)}(\lambda_i)=0$ при $j<k_i$*. Разом це $\ge n$ коренів з урахуванням кратності, а ненульовий многочлен степеня $<n$ стільки не має. ∎ Тести `test_prop1_interpolation_isomorphism`, `test_prop1_needs_distinct_nodes`.

^proof-prop-1

Матриця $\varphi$ у базисі $1,t,\dots,t^{n-1}$ — **конфлюентна матриця Вандермонда** (функція `confluent_vandermonde`). Задача знайти $p$ за значеннями $p^{(j)}(\lambda_i)$ — це **інтерполяція з кратними вузлами** (Ерміта). При $k_1=\dots=k_s=1$ відповідь дає формула Лагранжа. Умова «різні $\lambda_i$» суттєва: два однакові вузли дають два однакові рядки, і визначник нульовий.

**Приклад 3** (с. 269–270). Обчислимо $A^m$ для
$$A=\begin{pmatrix}1&0&-3\\1&-1&-6\\-1&2&5\end{pmatrix},\qquad f_A(t)=t^3-5t^2+8t-4=(t-1)(t-2)^2.$$
Інтерполяційний многочлен $p(t)=at^2+bt+c$ визначається умовами $p(1)=a+b+c=1$, $p(2)=4a+2b+c=2^m$, $p'(2)=4a+b=m\cdot2^{m-1}$. Звідки $a=(m-2)2^{m-1}+1$, $b=-(3m-8)2^{m-1}-4$, $c=(2m-6)2^{m-1}+4$ і
$$A^m=2^{m-1}\big[(m-2)A^2-(3m-8)A+(2m-6)E\big]+A^2-4A+4E=2^{m-1}\begin{pmatrix}3m-6&-6m+12&-9m+12\\3m-4&-6m+8&-9m+6\\-m&2m&3m+2\end{pmatrix}+\begin{pmatrix}4&-6&-6\\2&-3&-3\\0&0&0\end{pmatrix}.$$
Множник $m$ при $2^{m-1}$ — слід жорданової клітини $J_2(2)$: $m_A=(t-1)(t-2)^2=f_A$ (тести `test_example3_power`, `test_thm1_minimal_from_jordan`).

> [!verify] с. 265–270
> Звірте: (24); означення анулюючого й мінімального многочленів, «аннулирующими многочленами», «минимальным (аннулирующим) многочленом»; доведення подільності; задачу 1; НСК для прямої суми; лему 1 і доведення; теорему 1, наслідки 1–3 і доведення наслідку 2; приклади 1–2 і клітини $\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$, $(0)$, $(1)$; $\mathcal A^2-(\operatorname{tr}\mathcal A)\mathcal A+(\det\mathcal A)\mathcal E=0$; зауваження 1 (розширення $L$, §9.5); (25)–(27); пропозицію 1 і доведення; «задачей интерполяции (с кратными узлами)», формулу Лагранжа; приклад 3: матрицю $A$, $f_A$, умови на $a,b,c$, їхні значення і обидві форми $A^m$.

^verify-p265-minpoly

![[al.06.05-interpolation.svg]]

### Норми й степеневі ряди від оператора (с. 270–273)

Щоб підставляти в оператор аналітичні функції, потрібна збіжність, тобто топологія на $L(V)$. Нехай $K=\mathbb R$ або $\mathbb C$.

> [!def] Означення 1–2 · с. 270 · *Norm; convergence in norm*
> **Норма** на $V$ — функція $\|\cdot\|\colon V\to\mathbb R$ з властивостями: 1) $\|x\|>0$ при $x\ne0$; 2) $\|\lambda x\|=|\lambda|\|x\|$; 3) $\|x+y\|\le\|x\|+\|y\|$. Приклади в $K^n$: $\|x\|=\max_i|x_i|$ (приклад 4), евклідова (ермітова) $\sqrt{\sum|x_i|^2}$ (приклад 5), $\sum|x_i|$ (приклад 6). Послідовність $x_m$ **збігається за нормою** до $x$, якщо $\|x_m-x\|\to0$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|нормовані простори (Шварц)]]

^def-norm

> [!thm] Пропозиція 2 · с. 270–271 · *All norms on a finite-dimensional space are equivalent*
> Для будь-яких двох норм $\|\cdot\|_1$, $\|\cdot\|_2$ у скінченновимірному $V$ існують $a,b>0$ з
> $$a\le\frac{\|x\|_2}{\|x\|_1}\le b\quad\text{при всіх }x\ne0.$$
>
> *Спирається на:* [[#^def-norm|норма]] · [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|неперервна функція на компакті досягає мінімуму]] · [[Equivalent norms]]

^prop-2

> [!proof]- Доведення
> 1. **Досить порівняти з однією:** $\|x\|_1=\sum|x_i|$ у базисі $\{e_1,\dots,e_n\}$ — *еквівалентність транзитивна*.
> 2. **Верхня оцінка:** $\|x\|_2\le\sum|x_i|\|e_i\|_2\le b\|x\|_1$, $b=\max_i\|e_i\|_2$ — *трикутник і однорідність*.
> 3. **Неперервність:** $\big|\|x+\Delta x\|_2-\|x\|_2\big|\le\|\Delta x\|_2\le b\|\Delta x\|_1$ — отже $\|\cdot\|_2$ неперервна в топології покоординатної збіжності.
> 4. **Нижня оцінка:** «одинична сфера» $\{\|x\|_1=1\}$ компактна, і неперервна $\|\cdot\|_2$ досягає на ній мінімуму $a>0$ — *аксіома 1 норми*. Тоді $\|x\|_2\ge a\|x\|_1$ за однорідністю. ∎ Тести `test_prop2_equivalence_constants`, `test_prop2_constants_sharp`.

^proof-prop-2

Збіжність за будь-якою нормою в скінченній розмірності — це покоординатна збіжність. Константи залежать від $n$: $\|x\|_\infty\le\|x\|_2\le\|x\|_1\le\sqrt n\|x\|_2\le n\|x\|_\infty$, і вони точні (функція `norm_ratio_bounds`).

**Зауваження 2** (с. 271). У нескінченновимірному просторі різні норми, загалом, дають різні топології. У $C[0,1]$ норми $\|f\|_1=\int_0^1|f|$ і $\|f\|_2=\max|f|$ нееквівалентні. «Зубці» $f_k=\max(0,1-kx)$ мають $\|f_k\|_1=\frac1{2k}\to0$ при $\|f_k\|_\infty=1$ (тест `test_remark2_infinite_dim`). Крок 4 доведення ламається саме тут: одинична сфера нескінченновимірного простору не компактна.

![[al.06.05-norms.svg]]

![[al.06.05-infinite-dim.svg]]

> [!thm] Означення 3, пропозиції 3–4 · с. 271 · *Absolutely convergent series*
> Ряд $\sum x_m$ у $V$ **абсолютно збіжний**, якщо збігається числовий ряд $\sum\|x_m\|$. Абсолютно збіжний ряд збігається, причому $\big\|\sum x_m\big\|\le\sum\|x_m\|$ (пропозиція 3), і його сума не змінюється від перестановки членів (пропозиція 4).
>
> *Спирається на:* [[an.02.14 Series in normed spaces#^thm-absolute|абсолютна збіжність у банаховому просторі]] · [[an.02.14 Series in normed spaces#^thm-rearrangement|перестановки]] · [[#^prop-2|повнота: покоординатна збіжність]]

^prop-3-4

Доводяться ці твердження так само, як для числових рядів. Повноту $V$ дає пропозиція 2: збіжність за нормою — це покоординатна збіжність, а $K$ повне (Lean `Atlas.Al0605.prop3`).

> [!def] Означення 4 і пропозиція 5 · с. 272 · *Operator norm*
> **Нормою** лінійного оператора $\mathcal A$ називається число
> $$\|\mathcal A\|=\max_{\|x\|=1}\|\mathcal Ax\|=\max_{x\ne0}\frac{\|\mathcal Ax\|}{\|x\|}.$$
> Це норма на просторі операторів, і вона субмультиплікативна: $\|\mathcal A\mathcal B\|\le\|\mathcal A\|\|\mathcal B\|$.
>
> *Спирається на:* [[#^prop-2|компактність сфери (максимум досягається)]] · [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|норма оператора (Шварц)]]

^prop-5

> [!proof]- Доведення
> 1. **Трикутник:** $\|\mathcal A+\mathcal B\|=\max_{\|x\|=1}\|\mathcal Ax+\mathcal Bx\|\le\max(\|\mathcal Ax\|+\|\mathcal Bx\|)\le\|\mathcal A\|+\|\mathcal B\|$. Інші аксіоми очевидні.
> 2. **Субмультиплікативність:** при $\mathcal Bx\ne0$
> $$\frac{\|\mathcal A\mathcal Bx\|}{\|x\|}=\frac{\|\mathcal A\mathcal Bx\|}{\|\mathcal Bx\|}\cdot\frac{\|\mathcal Bx\|}{\|x\|}\le\max_{y\ne0}\frac{\|\mathcal Ay\|}{\|y\|}\cdot\max_{x\ne0}\frac{\|\mathcal Bx\|}{\|x\|}=\|\mathcal A\|\|\mathcal B\|;$$
> при $\mathcal Bx=0$ ліва частина нульова. ∎ Тест `test_prop5_submultiplicative_and_problem2`; Lean `Atlas.Al0605.prop5`.

^proof-prop-5

**Задача 2** (с. 272). Для трьох норм прикладів 4–6 у $K^n$: $\|A\|_\infty=\max_i\sum_j|a_{ij}|$ (рядки), $\|A\|_1=\max_j\sum_i|a_{ij}|$ (стовпці), $\|A\|_2=\sigma_{\max}(A)=\sqrt{\lambda_{\max}(A^*A)}$. Максимум для $\infty$ досягається на $x=(\operatorname{sign}a_{i_0j})_j$, для 1 — на $e_{j_0}$ (тест `test_problem2_explicit_maximizers`; функція `matrix_norm` з `core/operators.py`, §02.13). Очевидно також, що $\|\mathcal A\|\ge|\lambda|$ для кожного власного значення: $\|\mathcal Ax\|=|\lambda|\|x\|$ для власного $x$ (Lean `Atlas.Al0605.norm_ge_eigenvalue`).

> [!thm] Теорема 2 · с. 272 · *Power series of an operator*
> Нехай ряд $f(t)=\sum_{m=0}^\infty a_mt^m$ ($a_m\in K$) збігається при $|t|<R$. Тоді ряд
> $$f(\mathcal A)=\sum_{m=0}^\infty a_m\mathcal A^m\qquad(28)$$
> абсолютно збігається для кожного $\mathcal A$ з $\|\mathcal A\|<R$.
>
> *Спирається на:* [[#^prop-5|пропозиція 5]] · [[#^prop-3-4|пропозиція 3]] · [[an.02.14 Series in normed spaces#^thm-absolute|абсолютна збіжність степеневого ряду всередині круга]]

^thm-2

> [!proof]- Доведення
> 1. **Абсолютна збіжність числового ряду:** степеневий ряд, збіжний при $|t|<R$, збігається там абсолютно — *теорема Абеля*.
> 2. **Мажоранта:** $\|a_m\mathcal A^m\|\le|a_m|\|\mathcal A\|^m$ — *[[#^prop-5|субмультиплікативність]]*.
> 3. **Висновок:** $\sum|a_m|\|\mathcal A\|^m<\infty$ при $\|\mathcal A\|<R$. ∎ Тест `test_thm2_series_converges_below_radius`.

^proof-2

Рівність (28) — означення $f(\mathcal A)$; властивості (24) зберігаються. Умова $\|\mathcal A\|<R$ лише достатня. Для нільпотентного $A=\left(\begin{smallmatrix}0&10\\0&0\end{smallmatrix}\right)$ маємо $\|A\|=10$, а ряд Неймана $\sum A^m=E+A$ обривається. Точний критерій — **спектральний радіус** $\rho(\mathcal A)=\max|\lambda_i|<R$: $\|\mathcal A^m\|^{1/m}\to\rho(\mathcal A)$ (формула Гельфанда). Це видно з жорданової форми і [[#^thm-3|теореми 3]] (тест `test_thm2_norm_condition_sufficient_not_necessary`).

> [!thm] Теорема 3 · с. 273 · *Analytic functions via interpolation*
> Нехай $f_{\mathcal A}$ має корені $\lambda_1,\dots,\lambda_s$ кратностей $k_1,\dots,k_s$ з (26), $\|\mathcal A\|<R$ (тоді $|\lambda_i|<R$). Нехай $p$ — многочлен степеня $<n$, що задовольняє (27). Тоді $f(\mathcal A)=p(\mathcal A)$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[#^thm-2|теорема 2]] · [[#^thm-1|Гамільтон — Келі (25)]]

^thm-3

> [!proof]- Доведення
> 1. **Часткові суми:** $f_m(t)=\sum_{k=0}^ma_kt^k$, $p_m$ — многочлен степеня $<n$, що задовольняє (27) для $f_m$. За (25)–(27) $f_m(\mathcal A)=p_m(\mathcal A)$.
> 2. **Збіжність інтерполянтів:** $f_m^{(j)}(\lambda_i)\to f^{(j)}(\lambda_i)$ — *похідні степеневого ряду всередині круга збіжності*. $\varphi^{-1}$ — лінійний ізоморфізм скінченновимірних просторів, отже неперервний. Тому $p_m=\varphi^{-1}(\dots)\to p$ — *[[#^prop-1|пропозиція 1]]*.
> 3. **Границя:** $f(\mathcal A)=\lim f_m(\mathcal A)=\lim p_m(\mathcal A)=p(\mathcal A)$ — *[[#^thm-2|теорема 2]]; $p\mapsto p(\mathcal A)$ на $P_n$ неперервне*. ∎ Тест `test_thm3_exp_via_interpolation`.

^proof-3

> [!verify] с. 270–273
> Звірте: «топологические свойства алгебры линейных операторов»; означення 1 (властивості 1–3); приклади 4–6; означення 2 «сходящейся по норме»; пропозицію 2 і доведення ($b=\max_i\|e_i\|_2$, «единичной сфере»); зауваження 2 ($\|f\|_1=\int_0^1|f(x)|dx$, $\|f\|_2=\max|f(x)|$); означення 3 «абсолютно сходящимся»; пропозиції 3–4; означення 4; пропозицію 5 і доведення; задачу 2; «норма линейного оператора не меньше, чем модуль любого его собственного значения»; теорему 2 і (28); теорему 3 і доведення ($f_m$, $p_m$, $\lim p_m=p$).

^verify-p270-norms

![[al.06.05-exp-series.svg]]

### Експонента оператора (с. 273–276)

За загальним принципом для кожного $\mathcal A$ можна означити **експоненту** $e^{\mathcal A}=\exp\mathcal A$:
$$e^{\mathcal A}=\mathcal E+\frac{\mathcal A}{1!}+\frac{\mathcal A^2}{2!}+\frac{\mathcal A^3}{3!}+\dots\qquad(29)$$
Ряд експоненти має $R=\infty$, тож збігається для всіх $\mathcal A$.

> [!thm] Теорема 4 і група $\mathcal G(t)$ · с. 273 · *Exponential of commuting operators; one-parameter group*
> $e^{\mathcal A+\mathcal B}=e^{\mathcal A}e^{\mathcal B}$, якщо $\mathcal A\mathcal B=\mathcal B\mathcal A$. При фіксованому $\mathcal A$ оператори
> $$\mathcal G(t)=e^{t\mathcal A}\quad(t\in K)\qquad(30)$$
> утворюють групу: $\mathcal G(0)=\mathcal E$, $\mathcal G(t+s)=\mathcal G(t)\mathcal G(s)$, $\mathcal G(-t)=\mathcal G(t)^{-1}$ — **однопараметричну групу**, породжену $\mathcal A$.
>
> *Спирається на:* [[#^prop-3-4|пропозиція 4 (перемноження абсолютно збіжних рядів)]] · [[#^thm-2|теорема 2]]

^thm-4

Доведення — як для чисел: перемножуємо ряди (абсолютна збіжність дозволяє переставляти члени) і групуємо за степенями. Біном $(\mathcal A+\mathcal B)^k=\sum\binom kj\mathcal A^j\mathcal B^{k-j}$ працює лише для комутуючих. За Вінбергом, при $\mathcal A\mathcal B\ne\mathcal B\mathcal A$ ця властивість, як правило, не виконується, «і можна сказати, що лише завдяки цій обставині існує теорія груп Лі». Кількісно: $e^{t\mathcal A}e^{t\mathcal B}=e^{t(\mathcal A+\mathcal B)+\frac{t^2}2[\mathcal A,\mathcal B]+O(t^3)}$ (формула Бейкера — Кемпбелла — Гаусдорфа). Дефект має порядок $t^2\|[\mathcal A,\mathcal B]\|/2$ (тести `test_thm4_commuting`, `test_thm4_needs_commuting`; Lean `Atlas.Al0605.thm4`, `Atlas.Al0605.group_law`, `Atlas.Al0605.group_inv`).

![[al.06.05-noncommuting.svg]]

**Приклад 7.** Для диференціювання $\mathcal D$ у просторі многочленів степеня $\le n$
$$(e^{t\mathcal D}f)(x)=f(x)+\frac{f'(x)}{1!}t+\frac{f''(x)}{2!}t^2+\dots=f(x+t)$$
— формула Тейлора: експонента диференціювання — зсув (тест `test_example7_exp_derivative_is_shift`). Генератор зсувів — похідна. У квантовій механіці це оператор імпульсу.

**Приклад 8.** $e^{t\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)}=\left(\begin{smallmatrix}\cos t&-\sin t\\\sin t&\cos t\end{smallmatrix}\right)$. Перевірка: $J^2=-E$, тож ряд розпадається на парні й непарні члени — ряди $\cos t$ і $\sin t$ (тест `test_example8_rotation`). Це матрична форма $e^{it}=\cos t+i\sin t$.

Для операторної функції дійсної чи комплексної змінної похідна означується звичайним чином. Диференціювання зводиться до диференціювання матричних елементів (пропозиція 2: збіжність за нормою — покоординатна).

> [!thm] Теорема 5 · с. 274 · *Derivative of the exponential*
> $\mathcal G'(t)=\mathcal G(t)\mathcal A=\mathcal A\mathcal G(t)$.
>
> *Спирається на:* [[#^thm-4|теорема 4]] · [[#^prop-5|пропозиція 5]] · [[#^prop-3-4|пропозиція 3]]

^thm-5

> [!proof]- Доведення
> 1. **Групова властивість:** $\mathcal G(t+\Delta t)=\mathcal G(t)\mathcal G(\Delta t)=\mathcal G(\Delta t)\mathcal G(t)$ — *[[#^thm-4|теорема 4]], $t\mathcal A$ і $\Delta t\mathcal A$ комутують*.
> 2. **Зведення до нуля:** $\mathcal G'(t)=\mathcal G(t)\lim_{\Delta t\to0}\frac{\mathcal G(\Delta t)-\mathcal E}{\Delta t}=\big(\lim\frac{\mathcal G(\Delta t)-\mathcal E}{\Delta t}\big)\mathcal G(t)$ — *множення на фіксований оператор неперервне*.
> 3. **«Чудова границя»:**
> $$\lim_{t\to0}\frac{e^{t\mathcal A}-\mathcal E}{t}=\mathcal A.\qquad(31)$$
> Маємо $\frac{e^{t\mathcal A}-\mathcal E}t=\mathcal A\big[\mathcal E+t\big(\frac{\mathcal A}{2!}+t\frac{\mathcal A^2}{3!}+\dots\big)\big]$.
> 4. **Оцінка дужки:** при $|t|<1$ ряд у круглих дужках мажорується збіжним числовим рядом $\frac{\|\mathcal A\|}{2!}+\frac{\|\mathcal A\|^2}{3!}+\frac{\|\mathcal A\|^3}{4!}+\dots$. Отже, він абсолютно збігається, і його норма обмежена сумою цього ряду — *[[#^prop-3-4|пропозиція 3]]*. Тоді $t\cdot(\dots)\to0$, звідки (31). ∎ Тести `test_thm5_derivative`, `test_31_remarkable_limit`; Lean `Atlas.Al0605.thm5`.

^proof-5

**Лінійні системи ОДР** (с. 274–276). Теорема 5 дає загальний розв'язок однорідної системи зі сталими коефіцієнтами
$$x_i'(t)=\sum_{j=1}^na_{ij}x_j(t)\quad(i=1,\dots,n),\qquad(32)$$
з початковими умовами $x_i(0)=x_{i0}$ (33). У векторній формі $x'(t)=Ax(t)$ (34), $x(0)=x_0$ (35), і розв'язок
$$x(t)=e^{tA}x_0.\qquad(36)$$
Перевірка — теорема 5: $\frac{d}{dt}e^{tA}x_0=Ae^{tA}x_0$, $e^{0A}x_0=x_0$. Єдиність Вінберг бере з «загальної теорії». Пряме доведення: для будь-якого розв'язку $y$ маємо $\frac d{dt}(e^{-tA}y(t))=e^{-tA}(y'-Ay)=0$.

**Приклад 9.** Розв'яжемо систему $x_1'=x_1-3x_3$, $x_2'=x_1-x_2-6x_3$, $x_3'=-x_1+2x_2+5x_3$ з $x(0)=(1,1,0)$. Матриця — та сама, що в прикладі 3. Обчислюємо $f(A)$ для $f(u)=e^{tu}$ ($t$ — стала). Інтерполяційний $p(u)=au^2+bu+c$ задовольняє $p(1)=e^t$, $p(2)=e^{2t}$, $p'(2)=te^{2t}$. Звідси $a=(t-1)e^{2t}+e^t$, $b=-(3t-4)e^{2t}-4e^t$, $c=(2t-3)e^{2t}+4e^t$ і
$$e^{tA}=e^{2t}\big[(t-1)A^2-(3t-4)A+(2t-3)E\big]+e^t(A^2-4A+4E)=e^{2t}\begin{pmatrix}3t-3&-6t+6&-9t+6\\3t-2&-6t+4&-9t+3\\-t&2t&3t+1\end{pmatrix}+e^t\begin{pmatrix}4&-6&-6\\2&-3&-3\\0&0&0\end{pmatrix}.$$
Помноживши на $(1,1,0)^\top$: $x_1=(-3t+3)e^{2t}-2e^t$, $x_2=(-3t+2)e^{2t}-e^t$, $x_3=te^{2t}$ (тест `test_example9_ode`).

![[al.06.05-task-example9.svg]]

> [!verify] с. 273–276
> Звірте: (29), «экспоненту»; теорему 4 і зауваження про групи Лі; (30), «однопараметрической группой»; приклади 7–8; означення похідної операторної функції; теорему 5 і доведення ((31), «замечательного предела», мажоранта $\frac{\|\mathcal A\|}{2!}+\frac{\|\mathcal A\|^2}{3!}+\dots$); (32)–(36); приклад 9: систему, початкові умови, умови на $a,b,c$ і їхні значення, $e^{tA}$ в обох формах, відповідь $x_1,x_2,x_3$.

^verify-p273-exp

![[al.06.05-phase-portraits.svg]]

![[al.06.05-exp-orbits.webp]]

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| наслідок 1 | **мінімальний** многочлен без кратних коренів | $\mathcal E$: $f=(t-1)^2$ з кратним коренем, але діагональний |
| приклад 1 | простір комплексний | поворот на $120°$ над $\mathbb R$: $A^3=E$, власних векторів немає |
| приклад 2 | клітини лише $J_2(0)$, $J_1(0)$, $J_1(1)$ | $J_3(0)$, $J_2(1)$: $A^3\ne A^2$ |
| пропозиція 1 | вузли $\lambda_i$ різні | два однакові вузли: конфлюентна матриця вироджена |
| пропозиція 2 | $\dim V<\infty$ | $C[0,1]$: $\|f_k\|_1=\frac1{2k}\to0$, $\|f_k\|_\infty=1$ |
| теорема 2 | $\|\mathcal A\|<R$ (достатня) | $A=\left(\begin{smallmatrix}0&10\\0&0\end{smallmatrix}\right)$: $\|A\|=10$, але $\sum A^m=E+A$; критерій — $\rho(A)<R$ |
| теорема 4 | $\mathcal A\mathcal B=\mathcal B\mathcal A$ | $E_{12}$, $E_{21}$: $e^{A+B}\ne e^Ae^B$, дефект $\approx t^2\|[A,B]\|/2$ |
| квадратний корінь через інтерполяцію | $\lambda_i\ne0$ | $J_2(0)$ не має кореня: $X^2=J_2(0)$ ⇒ $X$ нільпотентна ⇒ $X^2=0$ |

## Застосування

### Диференціальні рівняння, динаміка, керування

> [!app] $e^{tA}$ як розв'язувальний оператор
> Розв'язок (36) — фундамент теорії лінійних систем. Стійкість: $e^{tA}\to0$ ⇔ усі $\operatorname{Re}\lambda_i<0$ (за теоремою 3 $e^{tA}$ — комбінація $t^je^{\lambda_it}$). Фазові портрети 2×2 класифікуються жордановою формою: вузол, сідло, фокус, центр, вироджений вузол. Неоднорідна система $x'=Ax+Bu(t)$ розв'язується формулою Коші $x(t)=e^{tA}x_0+\int_0^te^{(t-s)A}Bu(s)\,ds$. Дискретизація з кроком $\Delta$ дає $x_{k+1}=e^{\Delta A}x_k$ — так будують цифрові регулятори й фільтр Калмана.

### Машинне навчання і Scientific ML

> [!ml] State-space моделі, нейронні ОДР, групи Лі
> - Лінійний шар S4/Mamba — неперервна система $x'=Ax+Bu$, дискретизована через $\bar A=e^{\Delta A}$ (zero-order hold). Діагональна (або діагоналізовна) параметризація $A$ робить $e^{\Delta A}$ і $\bar A^k$ дешевими — за теоремою 3 це скалярні функції на спектрі. Жорданові клітини дали б поліноміальні множники $k^j\lambda^k$ і нестійкість (§06.04).
> - Нейронні ОДР і flow matching інтегрують $x'=f_\theta(x)$. Для лінійної частини розщеплення Лі — Троттера/Странга (задача 8) — стандартна схема: точно експоненціюємо лінійний оператор, нелінійність — кроком.
> - Обертання в робототехніці, SLAM і 3D-зорі параметризують через $\exp\colon\mathfrak{so}(3)\to SO(3)$ (формула Родріга — це теорема 3 для $\hat\omega$ зі спектром $\{0,\pm i|\omega|\}$). Оптимізація на многовиді йде в алгебрі Лі, а некомутативність (теорема 4) — причина, чому композиція обертань не є сумою кутів.
> - Матрична експонента графа $e^{tL}$ — дифузія на графі (heat kernel GNN). $(E-\alpha A)^{-1}=\sum\alpha^mA^m$ — Katz centrality і персоналізований PageRank: це ряд Неймана (задача 7).

### Ймовірність і ланцюги Маркова

> [!app] Степені й експоненти стохастичних матриць
> Розподіл ланцюга Маркова після $m$ кроків — $\pi_0P^m$. Інтерполяція (приклад 3) дає замкнені формули, а збіжність до стаціонарного розподілу визначає друге за модулем власне значення. Неперервний ланцюг має перехідні ймовірності $P(t)=e^{tQ}$ ($Q$ — генератор); рівняння Колмогорова $P'=PQ=QP$ — це теорема 5.

### Фізика

> [!app] Еволюція в квантовій механіці
> $\psi(t)=e^{-iHt/\hbar}\psi_0$ — однопараметрична унітарна група (теорема 4 з $\mathcal A=-iH/\hbar$). Приклад 7 — генератор зсувів: $e^{a\,d/dx}$ зсуває хвильову функцію, тобто імпульс генерує трансляції. Розщеплення $e^{-i(T+V)t}\approx(e^{-iTt/n}e^{-iVt/n})^n$ — основа split-operator методу і квантового моделювання (Trotterization) на квантових комп'ютерах.

### Економіка

> [!app] Модель Леонтьєва
> Якщо $a_{ij}$ — витрата продукції галузі $i$ на одиницю продукції галузі $j$, то для кінцевого попиту $d$ повний випуск $x=Ax+d$, тобто $x=(E-A)^{-1}d=d+Ad+A^2d+\dots$. Кожен доданок — «раунд» проміжних закупівель. Ряд збігається при $\rho(A)<1$ (продуктивна економіка); достатньо, щоб суми стовпців були $<1$, тобто $\|A\|_1<1$ (задача 7).

## Термінологія

| uk | en | ru (Вінберг) | fr |
|---|---|---|---|
| многочлен від оператора | polynomial in an operator | многочлен от линейного оператора | polynôme d'endomorphisme |
| анулюючий многочлен | annihilating polynomial | аннулирующий многочлен | polynôme annulateur |
| мінімальний многочлен | minimal polynomial | минимальный (аннулирующий) многочлен | polynôme minimal |
| теорема Гамільтона — Келі | Cayley–Hamilton theorem | теорема Гамильтона — Кэли | théorème de Cayley-Hamilton |
| інтерполяція з кратними вузлами | Hermite interpolation | задача интерполяции (с кратными узлами) | interpolation d'Hermite |
| норма | norm | норма | norme |
| збіжність за нормою | convergence in norm | сходимость по норме | convergence en norme |
| абсолютно збіжний ряд | absolutely convergent series | абсолютно сходящийся ряд | série absolument convergente |
| норма оператора | operator norm | норма линейного оператора | norme d'opérateur |
| експонента оператора | matrix exponential | экспонента оператора | exponentielle d'endomorphisme |
| однопараметрична група | one-parameter group | однопараметрическая группа | groupe à un paramètre |
| спектральний радіус | spectral radius | спектральный радиус | rayon spectral |

> [!verify] Термінологія
> Зі скану: «аннулирующими многочленами», «минимальным (аннулирующим) многочленом», «теорема Гамильтона — Кэли», «задачей интерполяции (с кратными узлами)», «Нормой», «сходящейся по норме», «абсолютно сходящимся», «Нормой линейного оператора», «экспоненту», «однопараметрической группой». «Спектральний радіус» — наш термін (у Вінберга його немає). Французькі — наші.

^verify-terms

## Код і тести

- `src/mathkit/core/matrix_functions.py` (новий модуль; точно над $\mathbb Q$ там, де можна):
  - многочлени від матриці й мінімальний многочлен: `poly_of_matrix`, `minimal_polynomial`, `min_poly_jordan`, `poly_divmod`, `poly_gcd`, `has_multiple_roots`, `cayley_hamilton_residual`;
  - інтерполяція: `confluent_vandermonde`, `hermite_interpolation`, `matrix_function` (теорема 3), `EXAMPLE3`, `example3_power`, `example9_solution`;
  - норми й ряди: `norm_ratio_bounds`, `tent_norms`, `operator_norm_sampled`, `exp_partial_sums`, `power_series`, `neumann_partial`, `spectral_radius`;
  - експонента: `ROT_GEN`, `rotation`, `commutator`, `exp_defect`, `lie_trotter`, `strang`, `sqrt_via_interpolation`, `count_jordan_types_a3_eq_a2`.
- Повторно використано: `linear_operators` (`char_poly`, `jordan_matrix`, `exp_nilpotent`, `shift_poly_matrix`) і `operators.matrix_norm` (§02.13).
- Тести: `tests/theorems/test_al_06_05_operator_functions.py` (65; hypothesis генерує жорданові структури й цілі матриці, перевірки точні).
- Рисунки: `src/mathkit/figures/algebra/al_06_operator_functions.py` (9; обертова webp — орбіти $e^{tA}x_0$ у $\mathbb R^3$).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch06/OperatorFunctions.lean`
> - мінімальний многочлен і Гамільтон — Келі: `Atlas.Al0605.annihilating_dvd`, `Atlas.Al0605.cayley_hamilton`, `Atlas.Al0605.cayley_hamilton_two`, `Atlas.Al0605.minpoly_dvd_charpoly`;
> - норми: `Atlas.Al0605.prop5`, `Atlas.Al0605.norm_ge_eigenvalue`, `Atlas.Al0605.prop3`;
> - експонента: `Atlas.Al0605.thm4`, `Atlas.Al0605.group_law`, `Atlas.Al0605.group_inv`, `Atlas.Al0605.thm5`.

## Вправи

**1.** Знайдіть мінімальний многочлен $A=\begin{pmatrix}2&1&0&0\\0&2&0&0\\0&0&2&0\\0&0&0&3\end{pmatrix}$ і визначте, чи діагоналізовна $A$ та її звуження на $\langle e_1,e_3\rangle$.

> [!solution]-
> Жорданові клітини $J_2(2)$, $J_1(2)$, $J_1(3)$ ⇒ $m_A=(t-2)^2(t-3)$ — *[[#^thm-1|теорема 1]]*; кратний корінь ⇒ $A$ не діагоналізовна. $\langle e_1,e_3\rangle$ інваріантний ($Ae_1=2e_1$, $Ae_3=2e_3$), звуження — $2E$, діагональне. Наслідок 2 тут не застосовний (сама $A$ не діагоналізовна), але й не заперечується. ∎

**2.** Доведіть, що оператор проєкції ($\mathcal P^2=\mathcal P$) і оператор відбиття ($\mathcal R^2=\mathcal E$, char $K\ne2$) діагоналізовні.

> [!solution]-
> $t^2-t=t(t-1)$ і $t^2-1=(t-1)(t+1)$ анулюють і не мають кратних коренів ⇒ $m$ теж ⇒ [[#^thm-1|наслідок 1]]. ∎ Пор. [[al.06.01 The matrix of a linear operator|§06.01]], задачі про проєктори.

**3.** Обчисліть $e^{tN}$ для $N=J_3(0)$ і $e^{tJ_3(\lambda)}$ через інтерполяцію.

> [!solution]-
> Один вузол $\lambda$ кратності 3: $p(u)=e^{\lambda t}\big(1+t(u-\lambda)+\frac{t^2}2(u-\lambda)^2\big)$ (Тейлор $e^{tu}$ у $\lambda$). Тоді $e^{tJ}=p(J)=e^{\lambda t}(E+tN+\frac{t^2}2N^2)$ — *[[#^thm-3|теорема 3]]*. Пор. [[al.06.04 Jordan normal form#^task-exp|задача 4 §06.04]]. ∎

**4.** Доведіть, що $\det e^{\mathcal A}=e^{\operatorname{tr}\mathcal A}$.

> [!solution]-
> Над $\mathbb C$ у жордановому (трикутному) базисі $e^{A}$ трикутна з $e^{\lambda_i}$ на діагоналі — *[[#^thm-3|теорема 3]] або прямо з ряду (29)*. Тоді $\det e^A=\prod e^{\lambda_i}=e^{\sum\lambda_i}=e^{\operatorname{tr}A}$. Наслідок: $e^{\mathcal A}$ завжди оборотна, а $e^{t\mathcal A}$ зберігає об'єм ⇔ $\operatorname{tr}\mathcal A=0$ (теорема Ліувілля для лінійних систем). ∎

## Задачі

### Задача 5. Квадратний корінь з жорданової клітки

Знайдіть $\sqrt{J_3(4)}$ (з додатними власними значеннями) через інтерполяцію і поясніть, чому $J_2(0)$ кореня не має.

> [!solution]- Розв'язок
> 1. **Інтерполяція:** вузол 4 кратності 3, $f(u)=\sqrt u$: $f(4)=2$, $f'(4)=\frac14$, $f''(4)=-\frac1{32}$. $p(u)=2+\frac14(u-4)-\frac1{64}(u-4)^2$.
> 2. **Корінь:** $\sqrt J=p(J)=2E+\frac14N-\frac1{64}N^2$. Перевірка: $(2E+\frac14N-\frac1{64}N^2)^2=4E+N+(\frac1{16}-\frac1{16})N^2=J$ — *$N^3=0$*.
> 3. **$J_2(0)$:** якщо $X^2=J_2(0)$, то $X^4=0$, $X$ нільпотентна порядку 2, тож $X^2=0\ne J_2(0)$ — *висота $\le\dim$ ([[al.06.04 Jordan normal form#^thm-problem-1|задача 1 §06.04]])*. Інтерполяція ламається, бо $\sqrt u$ не диференційовна в 0.
>
> **Відповідь:** $\sqrt{J_3(4)}=\begin{pmatrix}2&\frac14&-\frac1{64}\\0&2&\frac14\\0&0&2\end{pmatrix}$; у $J_2(0)$ кореня немає. Тести `test_task_sqrt_jordan`, `test_task_sqrt_needs_invertible`.

### Задача 6. $A^{100}$ без жорданової форми

Для $A$ з прикладу 3 знайдіть суму елементів першого рядка $A^{10}$ за формулою прикладу 3 і перевірте точним множенням.

> [!solution]- Розв'язок
> 1. **Формула:** $m=10$, $2^{m-1}=512$: перший рядок $512\cdot(24,-48,-78)+(4,-6,-6)=(12292,-24582,-39942)$.
> 2. **Сума:** $12292-24582-39942=-52232$.
>
> **Відповідь:** $(12292,-24582,-39942)$, сума $-52232$. Тест `test_example3_power` (точно, `Fraction`, $m=10$).

^task-power

### Задача 7. Ряд Неймана і модель Леонтьєва

$A=\begin{pmatrix}0.2&0.3&0.1\\0.1&0.1&0.3\\0.3&0.2&0.2\end{pmatrix}$, попит $d=(10,5,8)$. Знайдіть повний випуск $x=(E-A)^{-1}d$ як суму ряду і оцініть швидкість збіжності.

> [!solution]- Розв'язок
> 1. **Збіжність:** суми стовпців $0.6,0.6,0.6$ ⇒ $\|A\|_1=0.6<1$ — *задача 2*; ряд $\sum A^m$ збігається абсолютно до $(E-A)^{-1}$ — *[[#^thm-2|теорема 2]] з $f=\frac1{1-t}$, $R=1$*.
> 2. **Тотожність:** $(E-A)\sum_{m<M}A^m=E-A^M\to E$.
> 3. **Похибка:** $\|\sum_{m\ge M}A^md\|_1\le\frac{0.6^M}{0.4}\|d\|_1$; для точності $10^{-6}$ досить $M\approx33$.
> 4. **Зміст:** $x\ge d$ покомпонентно — проміжне споживання тільки додає.
>
> ![[al.06.05-task-neumann.svg]]
>
> **Відповідь:** $x\approx(20.8,\,15.1,\,21.6)$. Тест `test_task_leontief`.

^task-neumann

### Задача 8. Розщеплення Лі — Троттера

Доведіть, що $(e^{t\mathcal A/n}e^{t\mathcal B/n})^n\to e^{t(\mathcal A+\mathcal B)}$ з похибкою $O(1/n)$, а симетричне розщеплення Странга — з $O(1/n^2)$.

> [!solution]- Розв'язок
> 1. **Один крок:** $e^{h\mathcal A}e^{h\mathcal B}=e^{h(\mathcal A+\mathcal B)}+\frac{h^2}2[\mathcal A,\mathcal B]+O(h^3)$ — *розклад рядів (29)*.
> 2. **Телескоп:** $X^n-Y^n=\sum_kX^{n-1-k}(X-Y)Y^k$, $\|X\|,\|Y\|\le e^{h(\|\mathcal A\|+\|\mathcal B\|)}$, тож похибка $\le n\cdot Ch^2e^{t(\|\mathcal A\|+\|\mathcal B\|)}=O(t^2/n)$, $h=t/n$.
> 3. **Странг:** $e^{h\mathcal A/2}e^{h\mathcal B}e^{h\mathcal A/2}$ симетричний за $h\mapsto-h$, тож член $h^2$ зникає. Локальна похибка $O(h^3)$, глобальна $O(1/n^2)$.
>
> **Відповідь:** порядки 1 і 2 (рисунок [[#^thm-4|після теореми 4]]). Тести `test_task_lie_trotter`, `test_task_strang_second_order`.

## Перевірка

- [ ] Звірка: [[#^verify-p265-minpoly|с. 265–270]], [[#^verify-p270-norms|с. 270–273]], [[#^verify-p273-exp|с. 273–276]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-lemma-1|лема 1]], [[#^proof-1|теорема 1 і наслідки]], [[#^proof-prop-1|пропозиція 1]], [[#^proof-prop-2|пропозиція 2]], [[#^proof-prop-5|пропозиція 5]], [[#^proof-2|теорема 2]], [[#^proof-3|теорема 3]], [[#^proof-5|теорема 5]].
- [ ] Прогалина: [[#^gap-cayley-hamilton|Гамільтон — Келі без розкладу]].
- [ ] Наші доповнення: таблиця контрприкладів, спектральний радіус, БКГ-оцінка, вправи 1–4, задачі 5–8.

## Відкриті питання

- #q Теорема 3 вимагає $\|\mathcal A\|<R$, хоча відповідь $p(\mathcal A)$ залежить лише від значень $f$ на спектрі. Чи можна послабити умову до $\rho(\mathcal A)<R$ одразу в доведенні, взявши норму, «підлаштовану» під $\mathcal A$ (для кожного $\varepsilon$ є норма з $\|\mathcal A\|\le\rho(\mathcal A)+\varepsilon$)?
- #q Для неаналітичних $f$ (наприклад, $|t|$ на дійсному спектрі симетричного оператора) інтерполяційне означення $f(\mathcal A)=p(\mathcal A)$ все одно має сенс, якщо $f$ досить гладка на спектрі. Це функціональне числення — як воно узгоджується з [[Spectral theorem|спектральною теоремою]] (§06.03) для симетричних операторів?
