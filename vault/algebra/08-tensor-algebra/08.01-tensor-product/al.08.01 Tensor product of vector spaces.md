---
type: section
node: al.08.01
src: "vinberg с. 338–346"
created: 2026-12-26
tags: [section]
---

# §08.01 Тензорний добуток векторних просторів

*Tensor product of vector spaces* · 8. Тензорна алгебра · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.07.06 Projective spaces|§07.06]]

Джерело: Вінберг, «Курс алгебры», гл. 8 §1, с. 338–346. Сторінки: `uv run mathkit pages vinberg 338 346`.

> [!en] In a nutshell
> The **tensor product** $V\otimes W$ is a vector space with a bilinear map $(x,y)\mapsto x\otimes y$ such that the products $e_i\otimes f_j$ of basis vectors form a basis (Definition 1). It does not matter which bases are used, and $\dim(V\otimes W)=\dim V\cdot\dim W$.
> - **Universal property** (Proposition 2): every bilinear $\varphi\colon V\times W\to U$ equals $\psi(x\otimes y)$ for a unique **linear** $\psi$. Tensor products turn multilinear algebra into linear algebra.
> - In coordinates an element is a matrix $(z_{ij})$. **Decomposable** elements $x\otimes y$ are the matrices of rank $\le1$; the least number of decomposable summands is the rank.
> - Natural identifications for finite-dimensional spaces: $\operatorname{Hom}(V,W)=V^*\otimes W$, bilinear functions $=V^*\otimes W^*$, $(V\otimes W)^*=V^*\otimes W^*$. Extension of scalars is $V(L)=L\otimes V$.
> - Operators: $(\mathcal A\otimes\mathcal B)(x\otimes y)=\mathcal Ax\otimes\mathcal By$. The matrix is the **Kronecker product** $(a_{ij}B)$, with $\operatorname{tr}=\operatorname{tr}\cdot\operatorname{tr}$, $\det=(\det A)^m(\det B)^n$ and eigenvalues $\lambda_i\mu_j$.

## Навіщо цей розділ

Лінійні відображення ми вміємо все: є ядро, образ, матриця, ранг. Але багато корисного **білінійне**: скалярний добуток, множення многочленів і матриць, композиція операторів, значення функції на векторі. Для білінійного відображення образ — навіть не підпростір, і апарат лінійної алгебри ламається.

Тензорний добуток дозволяє не будувати другу теорію. Є одне «найзагальніше» білінійне відображення $\otimes\colon V\times W\to V\otimes W$. Усі інші білінійні відображення отримуються з нього лінійними. Ціна — більший простір: розмірності **множаться**, а не додаються, як у $V\oplus W$.

Вінберг називає тензорну алгебру радше мовою, ніж теорією. Мова справді незамінна: у ній матриця оператора, білінійна функція, вектор і скаляр — об'єкти одного роду. У §08.02 це дасть тензори типу $(p,q)$, а в §08.04 — алгебру Грассмана, на якій стоять диференціальні форми в т. 2 Шварца.

Що варто винести:
1. $V\otimes W$ — це простір таблиць $(z_{ij})$, але **без** вибору базисів.
2. Щоб задати лінійне відображення на $V\otimes W$, досить задати його на $x\otimes y$ і перевірити білінійність.
3. Не кожен елемент має вигляд $x\otimes y$. Мінімальна кількість доданків — ранг таблиці.
4. $\operatorname{Hom}(V,W)=V^*\otimes W$: оператор — це сума «виміряй $\alpha$, поверни $y$».

## Розбір

### Полілінійні відображення (с. 338)

> [!def] Полілінійне відображення · с. 338, (1) · *Multilinear map*
> Нехай $V_1,\dots,V_p$ і $U$ — векторні простори над полем $K$. Відображення $\varphi\colon V_1\times\dots\times V_p\to U$ називається **полілінійним** ($p$-лінійним), якщо воно лінійне за кожним аргументом при фіксованих інших. Простір таких відображень позначається $\operatorname{Hom}(V_1,\dots,V_p;U)$.
>
> *Спирається на:* [[al.05.02 Linear maps#^def-linear|лінійне відображення]] · [[al.05.04 Bilinear and quadratic functions#^def-bilinear|білінійна функція]]

^def-multilinear

Полілінійне відображення визначається своїми значеннями на наборах базисних векторів, і ці значення можна задати довільно. Тому для скінченновимірних просторів
$$\dim\operatorname{Hom}(V_1,\dots,V_p;U)=\dim V_1\cdots\dim V_p\cdot\dim U.$$
При $U=K$ маємо полілінійні **функції**, а $\operatorname{Hom}(V;K)=V^*$ — [[al.05.03 The dual space#^def-dual|спряжений простір]].

### Означення тензорного добутку (с. 339–340)

Яке білінійне відображення варто назвати найзагальнішим? Те, що не накладає жодних зайвих співвідношень: значення на парах базисних векторів мають бути незалежними й вичерпувати весь простір.

> [!thm] Пропозиція 1 · с. 339 · *Three equivalent conditions*
> Нехай $\{e_i\}$ і $\{f_j\}$ — базиси $V$ і $W$, $\varphi\colon V\times W\to U$ — білінійне відображення. Рівносильні умови:
> 1. вектори $\varphi(e_i,f_j)$ утворюють базис $U$;
> 2. кожен $z\in U$ єдиним чином записується як $z=\sum_i\varphi(e_i,y_i)$, $y_i\in W$;
> 3. кожен $z\in U$ єдиним чином записується як $z=\sum_j\varphi(x_j,f_j)$, $x_j\in V$.
>
> (У нескінченновимірному випадку ненульових доданків скінченна кількість.) **Наслідок:** умова 1 не залежить від вибору базисів.
>
> *Спирається на:* [[#^def-multilinear|полілінійне відображення]] · [[al.01.06 Vector spaces#^def-basis|базис]]

^prop-1

> [!proof]- Доведення
> 1. **1 ⇔ 2:** рівність $z=\sum_{i,j}z_{ij}\varphi(e_i,f_j)$ — це $z=\sum_i\varphi(e_i,y_i)$ з $y_i=\sum_jz_{ij}f_j$ — *лінійність за другим аргументом*. Набори чисел $(z_{ij})_j$ і вектори $y_i$ взаємно однозначно відповідають одні одним — *$\{f_j\}$ — базис*. Тож єдиність одного запису рівносильна єдиності іншого.
> 2. **1 ⇔ 3:** так само за першим аргументом.
> 3. **Наслідок:** умова 2 не згадує базису $W$, тому в умові 1 його можна замінити будь-яким іншим (1 ⇔ 2 для нового базису). Умова 3 не згадує базису $V$, і його теж можна замінити. ∎ Тест `test_prop1_basis_condition_independent`.

^proof-prop-1

> [!def] Означення 1 · с. 339 · *Tensor product*
> **Тензорним добутком** просторів $V$ і $W$ називається векторний простір $T$ разом з білінійним відображенням $\otimes\colon V\times W\to T$, $(x,y)\mapsto x\otimes y$, для якого $\{e_i\otimes f_j\}$ — базис $T$, якщо $\{e_i\}$, $\{f_j\}$ — базиси $V$ і $W$. Позначення: $V\otimes W$ або $V\otimes_KW$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]]

^def-1

**Існування.** Беремо простір з базисом із символів $t_{ij}$ і покладаємо $e_i\otimes f_j=t_{ij}$, продовживши білінійно. **Єдиність:** для двох тензорних добутків $(T_1,\otimes_1)$ і $(T_2,\otimes_2)$ є єдиний ізоморфізм $\psi\colon T_1\to T_2$ з
$$\psi(x\otimes_1y)=x\otimes_2y\qquad\text{(2)}$$
для всіх $x,y$: його задають на базисі, $e_i\otimes_1f_j\mapsto e_i\otimes_2f_j$, а далі працює білінійність. Для скінченновимірних просторів
$$\dim(V\otimes W)=\dim V\cdot\dim W.\qquad\text{(3)}$$

![[al.08.01-outer.svg]]

> [!gap] «Простір разом з відображенням»
> Як простір, $T$ нічим не особливий: він ізоморфний будь-якому простору розмірності $nm$. Уся суть — у відображенні $\otimes$. Наприклад, $K^4$ зі звичайним скалярним добутком на $K^2\times K^2$ тензорним добутком не стане: чотири значення $(e_i|e_j)$ лінійно залежні (тест `test_prop1_fails_if_not_basis`).
>
> Означення Вінберга спирається на базиси, тож для **модулів** над кільцем воно не працює — базису може не бути. Там за означення беруть універсальність (пропозиція 2). Приклад: $\mathbb Z_2\otimes_{\mathbb Z}\mathbb Z_3=0$, бо $x\otimes y=3x\otimes y-2x\otimes y=x\otimes3y-2x\otimes y=0$.

^gap-definition

### Три приклади (с. 340–341)

**Многочлени.** Відображення $(f\otimes g)(x,y)=f(x)g(y)$ — тензорний добуток, бо одночлени $x^iy^j$ утворюють [[al.03.07 Polynomials in several variables#^def-mv-algebra|базис $K[x,y]$]]. Отже, $K[x,y]=K[x]\otimes K[y]$, і загальніше $K[x_1,\dots,x_m,y_1,\dots,y_n]=K[x_1,\dots,x_m]\otimes K[y_1,\dots,y_n]$ (4). Тест `test_example1_polynomials`.

> [!thm] Приклади 2–3 · с. 340–341, (6), (8) · *Hom and bilinear functions as tensor products*
> Для скінченновимірних $V$, $W$:
> $$\operatorname{Hom}(V;W)=V^*\otimes W,\quad(\alpha\otimes y)(x)=\alpha(x)\,y;\qquad\operatorname{Hom}(V,W;K)=V^*\otimes W^*,\quad(\alpha\otimes\beta)(x,y)=\alpha(x)\beta(y).$$
>
> *Спирається на:* [[#^def-1|означення 1]] · [[al.05.03 The dual space#^def-dual-basis|спряжений базис]] · [[al.05.02 Linear maps#^def-matrix|матриця відображення]]

^thm-hom

> [!proof]- Доведення
> 1. **Оператори:** $(\varepsilon_i\otimes f_j)(e_k)=\varepsilon_i(e_k)f_j=\delta_{ik}f_j$. Матриця цього відображення — $E_{ji}$, а матричні одиниці утворюють базис простору $m\times n$-матриць. Умову означення 1 перевірено для однієї пари базисів — *цього досить за [[#^prop-1|наслідком]]*.
> 2. **Білінійні функції:** $(\varepsilon_i\otimes\theta_j)(x,y)=x_iy_j$. Кожна білінійна функція єдиним чином записується як $\sum c_{ij}x_iy_j$ — *[[al.05.04 Bilinear and quadratic functions#^prop-matrix|матриця білінійної функції]]*. ∎ Тест `test_example2_hom`.

^proof-hom

Оператор $\alpha\otimes y$ має ранг 1: «виміряй $\alpha(x)$ і поверни стільки ж вектора $y$». У фізиків це $|y\rangle\langle\alpha|$. Формула (6) каже, що кожен оператор — сума таких.

> [!counterex] Нескінченновимірний простір
> Без скінченновимірності (6) хибна. Сума скінченної кількості $\alpha_k\otimes y_k$ має скінченновимірний образ, тож тотожний оператор на $K[x]$ у $V^*\otimes V$ не лежить. Зображуються рівно оператори **скінченного рангу**. Так само функція $e^{xy}$ не є скінченною сумою $\sum f_k(x)g_k(y)$: матриці $(e^{x_iy_j})$ мають як завгодно великий ранг. Тест `test_infinite_dimensional_counterexample`.

^ex-infinite

### Універсальність (с. 341)

> [!thm] Пропозиція 2 · с. 341, (9) · *Universal property*
> Для довільного білінійного відображення $\varphi\colon V\times W\to U$ існує єдине **лінійне** відображення $\psi\colon V\otimes W\to U$, для якого
> $$\varphi(x,y)=\psi(x\otimes y)\qquad(x\in V,\ y\in W).\qquad\text{(9)}$$
>
> *Спирається на:* [[#^def-1|означення 1]] · [[al.05.02 Linear maps#^prop-basis|лінійне відображення задають на базисі]]

^prop-2

> [!proof]- Доведення
> 1. **Єдиність:** $\psi(e_i\otimes f_j)=\varphi(e_i,f_j)$ вимушено, а $\{e_i\otimes f_j\}$ — базис — *означення 1*.
> 2. **Існування:** задамо $\psi$ на базисі цією формулою — *[[al.05.02 Linear maps#^prop-basis|це завжди можливо]]*. Обидві частини (9) білінійні за $(x,y)$ і збігаються на базисних парах, тож збігаються скрізь. ∎ Тест `test_prop2_universal_property`.

^proof-prop-2

![[al.08.01-universal.svg]]

Так само для $p$ просторів. Це **основний принцип тензорної алгебри** (с. 344): для кожного $p$-лінійного $\varphi$ є єдине лінійне $\psi\colon V_1\otimes\dots\otimes V_p\to U$ з
$$\varphi(x_1,\dots,x_p)=\psi(x_1\otimes\dots\otimes x_p).\qquad\text{(20)}$$
На практиці це читають так: лінійне відображення тензорного добутку можна задавати на розкладних елементах, якщо формула полілінійна. Приклад: визначник порядку 3 — лінійна функція на 27-вимірному $V\otimes V\otimes V$ із шістьма ненульовими коефіцієнтами $\pm1$. Тест `test_eq20_multilinear`.

> [!counterex] Перевірка білінійності обов'язкова
> Формула «$x\otimes y\mapsto x+y$» відображення не задає. Адже $x\otimes y=2x\otimes\tfrac12y$, а $x+y\ne2x+\tfrac12y$: один елемент отримав би два значення. Причина — $x+y$ не білінійне.

^ex-not-bilinear

### Розкладні елементи й ранг (с. 341–342)

Кожен елемент має координати: $z=\sum_{i,j}z_{ij}\,e_i\otimes f_j$ (10). Якщо $x=\sum x_ie_i$, $y=\sum y_jf_j$, то координати $x\otimes y$ — це $z_{ij}=x_iy_j$.

> [!def] Розкладний елемент · с. 342, (11) · *Decomposable (pure) tensor*
> Елемент $z\in V\otimes W$ називається **розкладним**, якщо $z=x\otimes y$ для якихось $x\in V$, $y\in W$. У скінченновимірному випадку це означає $\operatorname{rk}(z_{ij})\le1$.
>
> *Спирається на:* [[#^def-1|означення 1]] · [[al.02.03 Rank of a matrix#^def-rank|ранг матриці]]

^def-decomposable

Розкладні елементи породжують $V\otimes W$, але самі становлять «малу» його частину, якщо $\dim V,\dim W\ge2$: розмірність множини таблиць рангу $\le1$ дорівнює $n+m-1$, а не $nm$. У найменшому випадку $2\times2$ її задає одне рівняння $z_{11}z_{22}=z_{12}z_{21}$. На карті $z_{11}=1$ це сідло — [[al.07.06 Projective spaces#^thm-4|проєктивна квадрика з двома родинами прямих]].

![[al.08.01-segre.webp]]

> [!thm] Задача 1 Вінберга · с. 342 · *Factors are unique up to scaling*
> Якщо $x\otimes y=x'\otimes y'\ne0$, то $x'=\lambda x$, $y'=\lambda^{-1}y$ для якогось $\lambda\in K^*$.
>
> *Спирається на:* [[#^prop-2|пропозиція 2]] · [[al.05.03 The dual space#^def-dual|спряжений простір]]

^thm-problem-1

> [!proof]- Доведення
> 1. **Функціонали:** $x,y\ne0$, тож є $\alpha\in V^*$, $\beta\in W^*$ з $\alpha(x)=\beta(y)=1$ — *доповнюємо $x$ і $y$ до базисів*.
> 2. **Лінійні відображення на $V\otimes W$:** за універсальністю існують $u\otimes v\mapsto\alpha(u)v$, $u\otimes v\mapsto\beta(v)u$ і $u\otimes v\mapsto\alpha(u)\beta(v)$ — *формули білінійні*.
> 3. **Застосовуємо до рівності $x\otimes y=x'\otimes y'$:** $y=\alpha(x')y'$, $x=\beta(y')x'$, $1=\alpha(x')\beta(y')$. Покладемо $\lambda=\alpha(x')$. ∎ Тест `test_problem1_factorization_unique`; у Lean — `Atlas.Al0801.problem1`.

^proof-problem-1

> [!thm] Задача 2 Вінберга · с. 342, (14) · *Minimal decomposition; tensor rank = matrix rank*
> Кожен $z\in V\otimes W$ записується як $z=\sum_{k=1}^rv_k\otimes w_k$ з лінійно незалежними $v_1,\dots,v_r$ і лінійно незалежними $w_1,\dots,w_r$. Число $r$ — ранг матриці координат $z$. Запис єдиний з точністю до замін $v_k\mapsto\sum_la_{kl}v_l$, $w_k\mapsto\sum_lb_{kl}w_l$, де $A^\top B=E$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[al.02.03 Rank of a matrix#^thm-row-column|рядковий ранг = стовпцевий]]

^thm-problem-2

> [!proof]- Доведення
> 1. **Існування:** серед усіх записів $z=\sum v_k\otimes w_k$ виберемо найкоротший. Якби $v_r=\sum_{k<r}c_kv_k$, то $z=\sum_{k<r}v_k\otimes(w_k+c_kw_r)$ — коротший запис. Для $w_k$ так само. *(Базиси й скінченновимірність не потрібні.)*
> 2. **Матриці:** нехай стовпці $P$ і $Q$ — координати $v_k$ і $w_k$. Тоді $Z=PQ^\top$, де $P$ і $Q$ мають лінійно незалежні стовпці. Отже, $Q^\top$ сюр'єктивна, $P$ ін'єктивна, і $\operatorname{rk}Z=r$.
> 3. **Єдиність:** нехай $Z=P'Q'^\top$ — інший такий запис. Лінійні оболонки стовпців $P$ і $P'$ збігаються з оболонкою стовпців $Z$, тому $P'=PA^\top$ з невиродженою $A$. Так само $Q'=QB^\top$. Звідси $P(A^\top B-E)Q^\top=0$, і $A^\top B=E$ — *$P$ ін'єктивна, $Q^\top$ сюр'єктивна*. Обернене перевіряється підстановкою. ∎ Тест `test_problem2_minimal_decomposition`.

^proof-problem-2

Для дійсних матриць особливо зручний вибір дає [[an.04.08 Product of measures. Multiple integrals#^task-svd|сингулярний розклад]]: $z=\sum\sigma_ku_k\otimes v_k$ з ортонормованими $u_k$ і $v_k$. Відкинувши малі $\sigma_k$, отримуємо найкраще наближення рангу $r$.

![[al.08.01-lowrank.svg]]

> [!gap] Три множники — інша історія
> Для $V_1\otimes V_2\otimes V_3$ ранг теж означують як найменшу кількість розкладних доданків, але жодного аналога методу Гаусса для нього немає.
> - **Він залежить від поля.** Множення комплексних чисел — елемент $(\mathbb R^2)^*\otimes(\mathbb R^2)^*\otimes\mathbb R^2$. Його ранг над $\mathbb R$ дорівнює 3, а над $\mathbb C$ — 2. Тест `test_three_factors_complex_multiplication`.
> - **Обчислювати його важко** (NP-складна задача), і навіть для множення матриць $3\times3$ точного рангу не знають: доведено лише, що він між 19 і 23.

^gap-three

> [!verify] с. 338–342, (1)–(14)
> Звірте: формулювання пропозиції 1 і умову про скінченну кількість доданків; (2), (5), (7); матрицю $E_{ji}$ у прикладі 2; умову $A^\top B=E$ у задачі 2. На с. 341 розмір матриці $(z_{ij})$ — «$m\times n$, где $m=\dim V$, $n=\dim W$», хоча в прикладах 2–3 і в (27) навпаки: $n=\dim V$, $m=\dim W$. Це зміна позначень, а не помилка.

^verify-p338

### Розширення основного поля (с. 342–343)

> [!def] Розширення поля · с. 343 · *Extension of scalars*
> Нехай $L\supset K$ — розширення поля, $V$ — векторний простір над $K$. На $V(L)=L\otimes V$ вводять множення на $\lambda\in L$: $\lambda(\mu\otimes v)=\lambda\mu\otimes v$. Так $V(L)$ стає векторним простором над $L$, а $V$ вкладається в нього як $v\mapsto1\otimes v$.
>
> *Спирається на:* [[#^def-1|означення 1]] · [[#^prop-2|пропозиція 2]]

^def-extension

Множення коректне за універсальністю: при фіксованому $\lambda$ вираз $\lambda\mu\otimes v$ білінійний за $\mu$ і $v$. За умовою 3 пропозиції 1 кожен елемент єдиним чином дорівнює $\sum\lambda_j\otimes e_j=\sum\lambda_je_j$, тож **базис $V$ над $K$ є базисом $V(L)$ над $L$**. Розмірність не змінилася, але з'явилися нові базиси. За умовою 2, якщо $\{\theta_i\}$ — базис $L$ над $K$, то кожен вектор — єдина сума $\sum\theta_iv_i$, $v_i\in V$. Для $L=\mathbb C$, $K=\mathbb R$ це $x+iy$ — [[al.06.02 Eigenvectors#^def-complexification|комплексифікація з §06.02]].

Заради нових базисів усе й робиться: поворот площини не має дійсних власних векторів, а в $\mathbb C\otimes\mathbb R^2$ має базис з них. Тест `test_field_extension_rotation`.

### Природні ізоморфізми (с. 343–345)

> [!thm] Комутативність, асоціативність, спряження · с. 343–345, (15)–(25) · *Canonical isomorphisms*
> Існують єдині ізоморфізми, що діють на розкладних елементах так:
> - $V\otimes W\to W\otimes V$, $x\otimes y\mapsto y\otimes x$ (15); $(U\otimes V)\otimes W\to U\otimes(V\otimes W)$, $(x\otimes y)\otimes z\mapsto x\otimes(y\otimes z)$ (16);
> - $\operatorname{Hom}(V_1\otimes\dots\otimes V_p;U)\cong\operatorname{Hom}(V_1,\dots,V_p;U)$ (19).
>
> Для скінченновимірних просторів ще й
> $$V_1^*\otimes\dots\otimes V_p^*\cong(V_1\otimes\dots\otimes V_p)^*\ \text{(24)},\qquad V_1^*\otimes\dots\otimes V_p^*\otimes U\cong\operatorname{Hom}(V_1,\dots,V_p;U)\ \text{(25)}.$$
>
> *Спирається на:* [[#^prop-2|пропозиція 2]] · [[#^thm-hom|приклади 2–3]]

^thm-canonical

> [!proof]- Доведення
> 1. **(15), (16):** праві частини полілінійні, тож лінійні відображення існують — *основний принцип*. Вони переводять базис у базис.
> 2. **(19):** це і є основний принцип: $\psi\mapsto\varphi$, $\varphi(x_1,\dots,x_p)=\psi(x_1\otimes\dots\otimes x_p)$ — бієкція, лінійна за $\psi$.
> 3. **(24):** функції $(\alpha_1\otimes\dots\otimes\alpha_p)(x_1,\dots,x_p)=\alpha_1(x_1)\cdots\alpha_p(x_p)$ (22) на базисах дають добутки координат, а вони утворюють базис $\operatorname{Hom}(V_1,\dots,V_p;K)$ (23). Далі (19) з $U=K$.
> 4. **(25):** $\operatorname{Hom}(V_1,\dots,V_p;U)\cong\operatorname{Hom}(V_1\otimes\dots\otimes V_p;U)=(V_1\otimes\dots\otimes V_p)^*\otimes U$ — *(19) і (6)*. Застосовуємо (24). ∎

^proof-canonical

> [!gap] Комутативність не означає $x\otimes y=y\otimes x$
> При $V=W$ обидва елементи лежать в одному просторі $V\otimes V$ і взагалі різні: у координатах (15) — це **транспонування** таблиці. Ототожнювати $V\otimes W$ з $W\otimes V$ можна, лише пам'ятаючи, який множник звідки. Тест `test_eq15_commutativity_is_transpose`.

^gap-commutativity

**Згортка.** Білінійне відображення $V^*\times V\to K$, $(\alpha,x)\mapsto\alpha(x)$, дає лінійну функцію на $V^*\otimes V=\operatorname{L}(V)$. На $\varepsilon_i\otimes e_j=E_{ji}$ вона дорівнює $\delta_{ij}$, отже, це **слід**. Ось безкоординатне означення сліду і причина, чому він не залежить від базису. Тест `test_contraction_is_trace`.

### Тензорний добуток операторів (с. 345–346)

> [!def] Добуток операторів · с. 345–346, (26)–(27) · *Tensor product of operators; Kronecker product*
> Для $\mathcal A\in\operatorname L(V)$ і $\mathcal B\in\operatorname L(W)$ оператор $\mathcal A\otimes\mathcal B\in\operatorname L(V\otimes W)$ визначається умовою
> $$(\mathcal A\otimes\mathcal B)(x\otimes y)=\mathcal Ax\otimes\mathcal By.\qquad\text{(26)}$$
> У базисі $e_1\otimes f_1,e_1\otimes f_2,\dots,e_n\otimes f_m$ його матриця — **тензорний добуток матриць** (добуток Кронекера)
> $$A\otimes B=\begin{pmatrix}a_{11}B&\dots&a_{1n}B\\\vdots&&\vdots\\a_{n1}B&\dots&a_{nn}B\end{pmatrix}.\qquad\text{(27)}$$
>
> *Спирається на:* [[#^prop-2|пропозиція 2]] · [[al.05.02 Linear maps#^def-matrix|матриця відображення]]

^def-operators

Коректність — знову універсальність. З (26) одразу випливає $(\mathcal A\otimes\mathcal B)(\mathcal A'\otimes\mathcal B')=\mathcal A\mathcal A'\otimes\mathcal B\mathcal B'$: обидві частини збігаються на розкладних елементах. Якщо записати елемент таблицею $Z$, то $\mathcal A\otimes\mathcal B$ діє як $Z\mapsto AZB^\top$. Це дає велику економію: замість матриці $nm\times nm$ множимо на дві малі.

![[al.08.01-kronecker.svg]]

> [!thm] Слід, визначник, власні значення · с. 346, (28)–(29), задачі 3–4 · *Trace, determinant, eigenvalues*
> Нехай $n=\dim V$, $m=\dim W$. Тоді
> $$\operatorname{tr}(\mathcal A\otimes\mathcal B)=\operatorname{tr}\mathcal A\cdot\operatorname{tr}\mathcal B\ \text{(28)},\qquad\det(\mathcal A\otimes\mathcal B)=(\det\mathcal A)^m(\det\mathcal B)^n\ \text{(29)}.$$
> Якщо характеристичні многочлени $\mathcal A$ і $\mathcal B$ мають корені $\lambda_1,\dots,\lambda_n$ і $\mu_1,\dots,\mu_m$ (з кратностями), то характеристичний многочлен $\mathcal A\otimes\mathcal B$ має корені $\lambda_i\mu_j$.
>
> *Спирається на:* [[#^def-operators|добуток операторів]] · [[al.02.04 Determinants#^thm-block|визначник блочно-трикутної матриці]] · [[al.02.04 Determinants#^thm-product|визначник добутку]] · [[al.06.04 Jordan normal form#^thm-3|жорданова форма]]

^thm-trace-det

> [!proof]- Доведення
> 1. **Слід:** діагональні блоки в (27) — $a_{ii}B$, тож $\operatorname{tr}=\sum_ia_{ii}\operatorname{tr}B$.
> 2. **Визначник:** $A\otimes B=(A\otimes E)(E\otimes B)$. Матриця $E\otimes B$ блочно-діагональна з $n$ блоками $B$, її визначник $(\det B)^n$ — *[[al.02.04 Determinants#^thm-block|теорема 4 §02.04]]*. Перестановка множників (15) переводить $A\otimes E$ у $E\otimes A$ з $m$ блоками $A$; визначник оператора від базису не залежить, тому він $(\det A)^m$. Множимо — *[[al.02.04 Determinants#^thm-product|теорема 6 §02.04]]*. Корені характеристичного многочлена тут не потрібні.
> 3. **Власні значення:** якщо корені лежать у $K$, є базиси, у яких $A$ і $B$ верхні трикутні — *[[al.06.04 Jordan normal form#^thm-3|жорданова форма]]*. Тоді й (27) верхня трикутна: під діагоналлю стоять або нульові блоки ($a_{ij}=0$ при $i>j$), або піддіагональні елементи $a_{ii}B$. На діагоналі — $\lambda_i\mu_j$.
> 4. **Інший вивід (28)–(29):** $\sum_{i,j}\lambda_i\mu_j=\sum\lambda_i\sum\mu_j$, $\prod_{i,j}\lambda_i\mu_j=\big(\prod\lambda_i\big)^m\big(\prod\mu_j\big)^n$. ∎ Тести `test_eq26_29_operators`, `test_problem4_eigenvalues`, `test_eq29_exponents_not_swapped`.

^proof-trace-det

> [!thm] Задача 5 Вінберга · с. 346 · *Operators on a tensor product*
> Для скінченновимірних $V$ і $W$ простір $\operatorname L(V\otimes W)$ є тензорним добутком $\operatorname L(V)$ і $\operatorname L(W)$ відносно добутку операторів (26).
>
> *Спирається на:* [[#^def-operators|добуток операторів]] · [[#^def-1|означення 1]]

^thm-problem-5

> [!proof]- Доведення
> 1. **Базис:** для матричних одиниць $(E_{ij}\otimes E_{kl})(e_j\otimes f_l)=e_i\otimes f_k$, а решту базисних векторів цей оператор обнуляє. Отже, $E_{ij}\otimes E_{kl}$ — матрична одиниця в $V\otimes W$, що переводить $(j,l)$ в $(i,k)$. Коли індекси пробігають усі значення, виходять усі матричні одиниці по одному разу.
> 2. **Висновок:** добутки базисів утворюють базис — *означення 1*. ∎ Тест `test_problem5_operators_span`.

^proof-problem-5

Знову: добутки породжують увесь простір, але не кожен оператор є добутком. Перестановка $x\otimes y\mapsto y\otimes x$ на $K^2\otimes K^2$ — сума щонайменше чотирьох добутків.

> [!verify] с. 343–346, (15)–(29)
> Звірте: (17)–(21), (24), (25); порядок базису перед (27); степені в (29) — $(\det\mathcal A)^m(\det\mathcal B)^n$; умови задачі 4.

^verify-p343

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| означення 1 | $\varphi(e_i,f_j)$ незалежні | скалярний добуток $K^2\times K^2\to K$: 4 значення в одновимірному просторі |
| пропозиція 2 | $\varphi$ білінійне | $\varphi(x,y)=x_1^2y_1$: жодне лінійне $\psi$ не дає (9) |
| кожен елемент розкладний? | $\dim V=1$ або $\dim W=1$ | $e_1\otimes f_1+e_2\otimes f_2$ має ранг 2 |
| задача 1 | $x\otimes y\ne0$ | $0\otimes y=x\otimes0=0$ для будь-яких $x,y$ |
| (6) | скінченновимірність | $\mathrm{id}$ на $K[x]$ не скінченного рангу |
| $x\otimes y=y\otimes x$ | $x$ і $y$ пропорційні | $e_1\otimes e_2\ne e_2\otimes e_1$ |
| ранг не залежить від поля | два множники | множення в $\mathbb C$: ранг 3 над $\mathbb R$, 2 над $\mathbb C$ |
| (29) | степені «навхрест» | $\operatorname{diag}(2,1)\otimes E_3$: визначник $2^3$, а не $2^2$ |

## Застосування

### ML і глибоке навчання

> [!app] LoRA й низькоранговий розклад
> Донавчання великої моделі методом LoRA шукає поправку до матриці ваг $W\in\mathbb R^{m\times n}$ у вигляді $\sum_{k\le r}y_k\otimes\alpha_k$. За задачею 2 це рівно всі матриці рангу $\le r$. Параметрів $r(m+n)$ замість $mn$. Неоднозначність $A^\top B=E$ з тієї ж задачі — реальна: множники можна змінювати, не змінюючи моделі, тому самі по собі вони змісту не мають.

> [!app] Кронекерова факторизація кривини
> Метод K-FAC наближає блок матриці Фішера для шару добутком $A\otimes G$ (коваріації входів і градієнтів). Обернути матрицю $nm\times nm$ неможливо, але $(A\otimes G)^{-1}=A^{-1}\otimes G^{-1}$, а дія на градієнт — це $A^{-1}\,(\cdot)\,G^{-1}$.

### Scientific ML і чисельні методи

> [!app] Лапласіан на сітці
> Дискретний лапласіан на прямокутнику — $A\otimes E+E\otimes B$. Якщо $Au=\lambda u$, $Bv=\mu v$, то $(A\otimes E+E\otimes B)(u\otimes v)=(\lambda+\mu)\,u\otimes v$. Це розділення змінних, записане алгебраїчно. Замість однієї задачі розміру $n^2$ розв'язуємо дві розміру $n$; на цьому стоять швидкі розв'язувачі рівняння Пуассона.

![[al.08.01-membrane.webp]]

> [!app] Наближення функцій багатьох змінних
> Сітка з $n$ вузлами за кожною з $d$ змінних має $n^d$ значень — елемент $(\mathbb R^n)^{\otimes d}$. Формат *tensor train* і сепарабельні PINN шукають розв'язок сумою небагатьох розкладних $u_1(x_1)\cdots u_d(x_d)$. Чи вдасться це, залежить від того, наскільки швидко спадають сингулярні числа.

### Фізика

> [!app] Складені квантові системи
> Стани системи з двох частин — елементи $V\otimes W$. Розкладний $x\otimes y$ означає, що кожна частина має власний стан. Нерозкладний називають **заплутаним** (*entangled*); кількість доданків у (14) — ранг Шмідта. Для $n$ кубітів розмірність $2^n$ — звідси і складність симуляції, і надія на квантові обчислення. Вентилі на окремих кубітах — це оператори $\mathcal A\otimes\mathcal B$; вони рангу Шмідта не збільшують.

### Computer science

> [!app] Швидке множення
> Алгоритм множення, що використовує $r$ множень, — це запис тензора множення сумою $r$ розкладних. Для комплексних чисел вистачає трьох (Гаусс), для матриць $2\times2$ — семи (Штрассен). Рекурсія на блоках дає для матриць $n^{\log_27}\approx n^{2{,}81}$ операцій. Програма AlphaTensor шукала такі розклади навчанням з підкріпленням. Тест `test_strassen`.

### Сигнали й зображення

> [!app] Сепарабельні фільтри
> Двовимірний фільтр $k\times k$ потребує $k^2$ множень на піксель. Якщо його ядро розкладне, $x\otimes y$, досить двох одновимірних проходів і $2k$ множень. Гауссове розмиття розкладне, бо $e^{-(s^2+t^2)}=e^{-s^2}e^{-t^2}$.

## Термінологія

| uk | en | ru (Вінберг) |
|---|---|---|
| тензорний добуток просторів | tensor product of vector spaces | тензорное произведение векторных пространств |
| полілінійне відображення | multilinear map | полилинейное отображение |
| полілінійна функція | multilinear function (form) | полилинейная функция |
| універсальність | universal property | свойство универсальности |
| розкладний елемент | decomposable (pure, simple) tensor | разложимый элемент |
| розширення основного поля | extension of scalars, base change | расширение основного поля |
| комплексифікація | complexification | комплексификация |
| основний принцип тензорної алгебри | basic principle of tensor algebra | основной принцип тензорной алгебры |
| тензорний добуток операторів | tensor product of operators | тензорное произведение операторов |
| добуток Кронекера | Kronecker product | тензорное произведение матриц |
| згортка | contraction | (у §1 немає) |

> [!verify] Термінологія
> Зі скану: «полилинейным (или, точнее, $p$-линейным)», «разложимым», «расширения основного поля», «основному принципу тензорной алгебры», «тензорным произведением матриц». Назви «добуток Кронекера», «ранг тензора», «згортка» в цьому параграфі — наші.

^verify-terms

## Код і тести

- `src/mathkit/core/tensor_product.py`:
  - елементи: `tensor`, `rank`, `is_decomposable`, `factor` (задача 1), `minimal_decomposition` і `assemble` (задача 2), `change_bases`;
  - універсальність: `linearize` (9), (20); оператори як тензори: `as_map` (5), `contraction`;
  - добуток операторів: `kronecker` (27), `apply_product`, `kronecker_sum`, `laplacian_1d`;
  - три множники: `complex_mult_tensor`, `gauss_three_products`, `matmul_tensor`, `strassen`, `sum_of_tensors`.
- Тести: `tests/theorems/test_al_08_01_tensor_product.py` (31).
- Рисунки: `src/mathkit/figures/algebra/al_08_tensor_product.py` (6, з них 2 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch08/TensorProduct.lean`
> - означення 1 і (3): `Atlas.Al0801.basis_tmul`, `Atlas.Al0801.dim_tensor`; пропозиція 2: `Atlas.Al0801.prop2`;
> - (5)–(6): `Atlas.Al0801.hom_apply`, `Atlas.Al0801.hom_bijective`; (15), (16): `Atlas.Al0801.comm_apply`, `Atlas.Al0801.assoc_apply`;
> - (26), (28), (29): `Atlas.Al0801.map_apply`, `Atlas.Al0801.trace_map`, `Atlas.Al0801.det_kron`;
> - задача 1: `Atlas.Al0801.problem1` — доведено тут, тим самим способом, що в нотатці.
>
> У mathlib тензорний добуток означено для модулів, через універсальність; базис з означення 1 Вінберга там — теорема.

## Вправи

**1.** Чи розкладний елемент $e_1\otimes(f_1+2f_2)+e_2\otimes(2f_1+4f_2)$?

> [!solution]-
> 1. **Матриця координат** $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ має ранг 1.
> 2. **Множники:** другий доданок — $2e_2\otimes(f_1+2f_2)$, тож елемент дорівнює $(e_1+2e_2)\otimes(f_1+2f_2)$. ∎ Тест `test_exercise1_rank_of_given`.

**2.** Доведіть, що $x\otimes y=0$ лише тоді, коли $x=0$ або $y=0$.

> [!solution]-
> Якщо $x,y\ne0$, доповнимо їх до базисів. Тоді $x\otimes y$ — елемент базису $V\otimes W$ — *[[#^def-1|означення 1]]*, отже, ненульовий. ∎

**3.** Нехай $V=V_1\oplus V_2$. Доведіть, що $V\otimes W=(V_1\otimes W)\oplus(V_2\otimes W)$.

> [!solution]-
> Візьмемо базис $V$, складений з базисів $V_1$ і $V_2$. Базис $\{e_i\otimes f_j\}$ розпадається на дві частини, що є базисами $V_1\otimes W$ і $V_2\otimes W$. ∎ Тут видно, чому $\otimes$ — «множення», а $\oplus$ — «додавання»: діє розподільний закон.

## Задачі

### Задача 1. Найкоротший розклад многочлена

Запишіть $1+x+y+3xy+x^2y^2$ сумою якнайменшої кількості добутків $f(x)g(y)$.

> [!solution]- Розв'язок
> 1. **Матриця** в базисах $1,x,x^2$ і $1,y,y^2$: $\begin{pmatrix}1&1&0\\1&3&0\\0&0&1\end{pmatrix}$. Визначник $2\ne0$, ранг 3 — менше трьох доданків не вийде — *[[#^thm-problem-2|задача 2 Вінберга]]*.
> 2. **Розклад:** віднімаємо $(1+x)(1+y)=1+x+y+xy$. Лишається $2xy+x^2y^2$.
>
> **Відповідь:** $(1+x)(1+y)+2x\cdot y+x^2\cdot y^2$. Тест `test_task_polynomial`.

^task-polynomial

### Задача 2. Рівняння Сильвестра

Для яких $A$ ($n\times n$) і $B$ ($m\times m$) рівняння $AX+XB=C$ має єдиний розв'язок при кожному $C$? Перевірте для $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$, $B=\begin{pmatrix}2&0\\1&-4\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. **Тензорна форма:** $X\in V\otimes W$, а $X\mapsto AX+XB$ — це оператор $A\otimes E+E\otimes B^\top$ — *дія $Z\mapsto AZB^\top$*.
> 2. **Власні значення:** над алгебраїчно замкненим полем зведемо $A$ і $B^\top$ до трикутного вигляду. Тоді оператор трикутний з діагоналлю $\lambda_i+\mu_j$ — *як у [[#^proof-trace-det|доведенні задачі 4]]*.
> 3. **Умова:** оператор невироджений ⇔ усі $\lambda_i+\mu_j\ne0$, тобто $A$ і $-B$ не мають спільних власних значень.
> 4. **Приклад:** $\lambda\in\{1,3\}$, $\mu\in\{2,-4\}$, суми $3,-3,5,-1$.
>
> **Відповідь:** коли $A$ і $-B$ не мають спільних власних значень (у замиканні поля); у прикладі розв'язок єдиний. Тест `test_task_sylvester`.

^task-sylvester

### Задача 3. Заплутаність

Нехай $|0\rangle,|1\rangle$ — базис $\mathbb C^2$, $|ab\rangle=|a\rangle\otimes|b\rangle$. Які зі станів розкладні: а) $|00\rangle+|01\rangle+|10\rangle-|11\rangle$; б) $|00\rangle+|01\rangle-|10\rangle-|11\rangle$?

> [!solution]- Розв'язок
> 1. **Критерій:** $z_{00}z_{11}=z_{01}z_{10}$ — *[[#^def-decomposable|ранг $\le1$]]*.
> 2. **а)** $1\cdot(-1)\ne1\cdot1$ — заплутаний.
> 3. **б)** $1\cdot(-1)=1\cdot(-1)$ — розкладний: $(|0\rangle-|1\rangle)\otimes(|0\rangle+|1\rangle)$.
>
> **Відповідь:** а) ні; б) так. Знак одного доданка змінює все. Тест `test_task_entangled`.

^task-entangled

### Задача 4. Які фільтри сепарабельні?

Чи можна замінити двома одновимірними проходами фільтр Собеля $\begin{pmatrix}1&0&-1\\2&0&-2\\1&0&-1\end{pmatrix}$ і лапласіан $\begin{pmatrix}0&1&0\\1&-4&1\\0&1&0\end{pmatrix}$?

> [!solution]- Розв'язок
> 1. **Собель:** рядки пропорційні $(1,0,-1)$ з коефіцієнтами $1,2,1$. Отже, $S=(1,2,1)\otimes(1,0,-1)$: згладжування вздовж краю і різниця впоперек.
> 2. **Лапласіан:** перший і другий рядки непропорційні, перший і третій рівні, тож ранг 2. Один добуток неможливий, а два — так: $(1,-2,1)\otimes(0,1,0)+(0,1,0)\otimes(1,-2,1)$. Це $A\otimes E+E\otimes A$ для одновимірної другої різниці.
>
> **Відповідь:** Собель — так, лапласіан — ні (потрібна сума двох). Тест `test_task_separable_filter`.

^task-filters

### Задача 5. Тензорний степінь

Знайдіть власні значення, слід і визначник $A^{\otimes p}=A\otimes\dots\otimes A$ для $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. **Власні значення $A$:** $1$ і $3$. За [[#^thm-trace-det|задачею 4 Вінберга]] і індукцією власні значення $A^{\otimes p}$ — добутки $p$ чисел з $\{1,3\}$, тобто $3^k$ з кратністю $\binom pk$.
> 2. **Слід:** $4^p$; перевірка: $\sum\binom pk3^k=4^p$.
> 3. **Визначник:** $\prod_k3^{k\binom pk}=3^{\sum k\binom pk}=3^{p\,2^{p-1}}$.
>
> **Відповідь:** $3^k$ з кратністю $\binom pk$; слід $4^p$; визначник $3^{p2^{p-1}}$. Тест `test_task_kronecker_power`.

^task-power

## Перевірка

- [ ] Формули й формулювання зі скану: [[#^verify-p338|с. 338–342]], [[#^verify-p343|с. 343–346]], [[#^verify-terms|термінологія]].
- [ ] Доведення з книги: [[#^proof-prop-1|пропозиція 1]], [[#^proof-hom|приклади 2–3]], [[#^proof-prop-2|пропозиція 2]], [[#^proof-canonical|природні ізоморфізми]].
- [ ] Наші розв'язки задач Вінберга: [[#^proof-problem-1|1]], [[#^proof-problem-2|2]], [[#^proof-trace-det|3–4]], [[#^proof-problem-5|5]].
- [ ] Наші доповнення: [[#^gap-definition|модулі]], [[#^ex-infinite|нескінченна розмірність]], [[#^gap-three|три множники]], згортка як слід.
- [ ] Вправи 1–3, задачі 1–5 (наші).

## Відкриті питання

- #q Для гільбертових просторів $L^2(X)\otimes L^2(Y)$ не повний: потрібне поповнення, і тоді виходить $L^2(X\times Y)$. Як це пов'язано з теоремою Фубіні з [[an.04.08 Product of measures. Multiple integrals#^thm-77|§04.08]] і чому для $L^\infty$ це вже не так?
- #q Для трьох множників межа тензорів рангу 2 може мати ранг 3 (*border rank*). Як це заважає алгоритмам, що шукають найкраще низькорангове наближення?
