---
type: section
node: al.08.03
src: "vinberg с. 353–360"
created: 2026-12-26
tags: [section]
---

# §08.03 Симетрична алгебра

*The symmetric algebra* · 8. Тензорна алгебра · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.08.02 The tensor algebra of a vector space|§08.02]]

Джерело: Вінберг, «Курс алгебры», гл. 8 §3, с. 353–360. Сторінки: `uv run mathkit pages vinberg 353 360`.

> [!en] In a nutshell
> Symmetric $p$-linear maps on $V$ factor through the **symmetric power** $S^p(V)$, whose basis is $e_{i_1}\vee\dots\vee e_{i_p}$ with $i_1\le\dots\le i_p$; $\dim S^p(V)=\binom{n+p-1}p$.
> - The **symmetric algebra** $S(V)=\bigoplus_pS^p(V)$ is graded, associative, commutative, and isomorphic to $K[u_1,\dots,u_n]$. Without a basis: $S(V^*)$ is the algebra of polynomials on $V$.
> - If $\operatorname{char}K=0$, then $S^p(V)$ is identified with the space $ST^p(V)\subset T^p(V)$ of symmetric tensors via $\operatorname{Sym}=\frac1{p!}\sum_\sigma T^\sigma$.
> - **Polarization**: symmetric $p$-linear functions $\alpha$ correspond one-to-one to homogeneous polynomials $f_\alpha(x)=\alpha(x,\dots,x)$. This fails in positive characteristic.
> - The product of linear functions gives the **permanent**: $(\alpha_1\vee\dots\vee\alpha_p)(x_1,\dots,x_p)=\frac1{p!}\operatorname{per}(\alpha_i(x_j))$.
> - For an operator, $\operatorname{tr}S^2\mathcal A=\frac12\big((\operatorname{tr}\mathcal A)^2+\operatorname{tr}\mathcal A^2\big)$.

## Навіщо цей розділ

У §05.04 квадратичну функцію $q(x)=\alpha(x,x)$ ототожнили з симетричною білінійною $\alpha$. Тут те саме зроблено для **всіх** степенів: однорідний многочлен степеня $p$ — це симетрична $p$-лінійна функція, у яку підставили той самий вектор $p$ разів.

Це означає, що многочлени — лінійна алгебра. Другий і третій члени формули Тейлора, моменти випадкового вектора, ознаки поліноміального ядра, стани системи бозонів — усе це елементи $S^p$ від деякого простору.

Сама побудова повторює §08.02, лише множники тепер можна переставляти. У §08.04 переставлятимуть зі зміною знака.

## Розбір

### Симетричний степінь (с. 353–355)

> [!def] Симетричне полілінійне відображення · с. 353, означення 1 · *Symmetric multilinear map*
> $p$-лінійне $\varphi\colon V\times\dots\times V\to U$ **симетричне**, якщо $\varphi(x_{i_1},\dots,x_{i_p})=\varphi(x_1,\dots,x_p)$ для кожної перестановки $(i_1,\dots,i_p)$. Досить перевірити перестановки двох аргументів, бо транспозиції породжують усю групу.
>
> *Спирається на:* [[al.08.01 Tensor product of vector spaces#^def-multilinear|полілінійне відображення]]

^def-symmetric-map

> [!def] Симетричний степінь · с. 354, означення 2, (39) · *Symmetric power*
> Нехай $\{e_1,\dots,e_n\}$ — базис $V$. Простір $S$ із симетричним $p$-лінійним відображенням $(x_1,\dots,x_p)\mapsto x_1\vee\dots\vee x_p$ називається **$p$-м симетричним степенем** $V$, якщо вектори
> $$e_{i_1}\vee\dots\vee e_{i_p},\qquad i_1\le\dots\le i_p,$$
> утворюють базис $S$. Позначення: $S^p(V)$.
>
> *Спирається на:* [[#^def-symmetric-map|симетричне відображення]]

^def-symmetric-power

> [!prop] Коректність і розмірність · с. 354 · *Independence of the basis, existence, uniqueness*
> Означення не залежить від базису $V$; симетричний степінь існує; будь-які два пов'язані єдиним ізоморфізмом $\psi(x_1\vee_1\dots\vee_1x_p)=x_1\vee_2\dots\vee_2x_p$. При цьому
> $$\dim S^p(V)=\binom{n+p-1}p.$$
>
> *Спирається на:* [[#^def-symmetric-power|симетричний степінь]]

^prop-correct

> [!proof]- Доведення
> 1. **Інший базис $\{e_j'\}$:** старі вектори $e_i$ виражаються через нові, тож $e_{i_1}\vee\dots\vee e_{i_p}$ — комбінація $e'_{j_1}\vee\dots\vee e'_{j_p}$ — *полілінійність*; множники можна впорядкувати — *симетричність*. Отже, нові вектори породжують $S$. Їх стільки ж, скільки старих, тобто $\dim S$, тому вони базис.
> 2. **Існування:** беремо простір з базисом $\{s_{i_1\dots i_p}\colon i_1\le\dots\le i_p\}$ і кладемо $e_{i_1}\vee\dots\vee e_{i_p}=s_{j_1\dots j_p}$, де $j$ — упорядкований набір $i$. Полілінійне відображення задається значеннями на базисних векторах; воно симетричне, бо симетричне на них.
> 3. **Єдиність:** $\psi$ задаємо на базисі; рівність на довільних $x$ — полілінійність.
> 4. **Розмірність (у Вінберга не виписана):** набір $i_1\le\dots\le i_p$ — це вибір $p$ предметів з $n$ типів з повтореннями. Заміна $k_r=i_r+r-1$ перетворює його на строго зростаючий набір з $\{1,\dots,n+p-1\}$. ∎ Тест `test_prop2_dimension`.

^proof-correct

> [!thm] Пропозиція 1 · с. 355, (40) · *Universal property*
> Для кожного симетричного $p$-лінійного $\varphi\colon V\times\dots\times V\to U$ існує єдине лінійне $\psi\colon S^p(V)\to U$ з $\varphi(x_1,\dots,x_p)=\psi(x_1\vee\dots\vee x_p)$.
>
> *Спирається на:* [[#^def-symmetric-power|симетричний степінь]]

^prop-1

> [!proof]- Доведення
> 1. **Єдиність і вибір:** на базисі мусить бути $\psi(e_{i_1}\vee\dots\vee e_{i_p})=\varphi(e_{i_1},\dots,e_{i_p})$ при $i_1\le\dots\le i_p$.
> 2. **Для довільних $i_1,\dots,i_p$** рівність лишається правильною — *обидві частини симетричні*.
> 3. **Для довільних $x$:** обидві частини $p$-лінійні й збігаються на базисних наборах. ∎

^proof-prop-1

### Симетрична алгебра — це многочлени (с. 355–356)

> [!def] Симетрична алгебра · с. 355, (41) · *Symmetric algebra*
> $$S(V)=\bigoplus_{p=0}^\infty S^p(V),\qquad(x_1\vee\dots\vee x_p)\vee(x_{p+1}\vee\dots\vee x_{p+q})=x_1\vee\dots\vee x_{p+q}.$$
> Множення коректне за пропозицією 1. Алгебра $S(V)$ градуйована, асоціативна, комутативна, з одиницею $1\in K=S^0(V)$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[al.08.02 The tensor algebra of a vector space#^def-external-sum|зовнішня пряма сума]]

^def-symmetric-algebra

> [!thm] $S(V)$ як алгебра многочленів · с. 356 · *$S(V)\cong K[u_1,\dots,u_n]$*
> Відображення $e_{i_1}\vee\dots\vee e_{i_p}\mapsto u_{i_1}\cdots u_{i_p}$ — ізоморфізм градуйованих алгебр $S(V)\cong K[u_1,\dots,u_n]$. Якщо розуміти $e_i$ як координатні функції на $V^*$, то $S(V)$ — алгебра многочленів на $V^*$, а $S(V^*)$ — алгебра многочленів на $V$.
>
> *Спирається на:* [[#^def-symmetric-algebra|симетрична алгебра]] · [[al.05.03 The dual space#^gap-natural|$V=V^{**}$]]

^thm-polynomials

> [!proof]- Доведення
> Базис переходить у базис — *одночлени $u_{i_1}\cdots u_{i_p}$, $i_1\le\dots\le i_p$, — базис однорідних многочленів степеня $p$*. Добуток базисних елементів в обох алгебрах — об'єднання наборів індексів. ∎ Lean: `Atlas.Al0803.equivPolynomials`.

^proof-polynomials

![[al.08.03-monomials.svg]]

> [!gap] Навіщо $S(V^*)$, якщо є $K[u_1,\dots,u_n]$
> $K[u_1,\dots,u_n]$ потребує вибору координат, а $S(V^*)$ — ні. Можна казати «многочлен на $V$», не вказуючи базису, і він сам правильно перетвориться при заміні координат. Застереження: над скінченним полем многочлен — не функція: $u^2-u$ над $\mathbb F_2$ скрізь нуль, але як елемент $S(V^*)$ ненульовий.

^gap-invariant

Універсальність є і для всієї алгебри: лінійне $f\colon V\to A$ в **комутативну** асоціативну алгебру з одиницею єдиним чином продовжується до гомоморфізму $S(V)\to A$. Тобто $S(V)$ — це $T(V)$, профакторизована за співвідношеннями $x\otimes y=y\otimes x$. Lean: `Atlas.Al0803.lift_apply`, `Atlas.Al0803.lift_unique`, `Atlas.Al0803.vee_comm`.

### Симетричні тензори (с. 356–357)

$S^p(V)$ побудовано окремо від $T^p(V)$. У характеристиці нуль його можна вкласти в $T^p(V)$.

> [!def] Симетричний тензор, симетрування · с. 356, (42)–(44) · *Symmetric tensor, symmetrization*
> Для $\sigma\in S_p$ лінійне перетворення $T\mapsto T^\sigma$ простору $T^p(V)$ задано формулою $(x_1\otimes\dots\otimes x_p)^\sigma=x_{\sigma(1)}\otimes\dots\otimes x_{\sigma(p)}$; при цьому $(T^\sigma)^\tau=T^{\sigma\tau}$. Тензор **симетричний**, якщо $T^\sigma=T$ для всіх $\sigma$; такі тензори утворюють підпростір $ST^p(V)$. При $\operatorname{char}K=0$ оператор **симетрування** —
> $$\operatorname{Sym}T=\frac1{p!}\sum_{\sigma\in S_p}T^\sigma.$$
>
> *Спирається на:* [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra|$T^p(V)$]]

^def-sym

> [!thm] $\operatorname{Sym}$ — проєктор на $ST^p(V)$ · с. 356 · *$\operatorname{Sym}$ is a projection*
> $\operatorname{Sym}T\in ST^p(V)$ для кожного $T$, і $\operatorname{Sym}T=T$ для $T\in ST^p(V)$.
>
> *Спирається на:* [[#^def-sym|симетрування]]

^thm-projector

> [!proof]- Доведення
> 1. **(43):** нехай $y_i=x_{\sigma(i)}$. Тоді $(y_1\otimes..\otimes y_p)^\tau=y_{\tau(1)}\otimes..=x_{\sigma(\tau(1))}\otimes..$ — це $(x_1\otimes..\otimes x_p)^{\sigma\tau}$. Отже, маємо **праву** дію групи.
> 2. **$(\operatorname{Sym}T)^\tau=\frac1{p!}\sum_\sigma T^{\sigma\tau}=\operatorname{Sym}T$** — *$\sigma\mapsto\sigma\tau$ — бієкція $S_p$*.
> 3. **На симетричному $T$** усі $p!$ доданків дорівнюють $T$. ∎ Тести `test_eq43_permutation_action`, `test_eq44_projector`.

^proof-projector

![[al.08.03-cube.webp]]

> [!thm] Пропозиція 2 · с. 357, (45) · *$S^p(V)\cong ST^p(V)$*
> Якщо $\operatorname{char}K=0$, то існує ізоморфізм $\mu\colon S^p(V)\to ST^p(V)$ з $\mu(x_1\vee\dots\vee x_p)=\operatorname{Sym}(x_1\otimes\dots\otimes x_p)$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[#^thm-projector|проєктор]]

^prop-2

> [!proof]- Доведення
> 1. **$\mu$ існує** — *права частина $p$-лінійна й симетрична, пропозиція 1*.
> 2. **Базис переходить у базис:** у симетричному тензорі коефіцієнти при $e_{i_1}\otimes..\otimes e_{i_p}$, що відрізняються порядком індексів, рівні. Тому $T$ — комбінація сум за орбітами перестановок. Сума за орбітою набору $i_1\le..\le i_p$ пропорційна $\operatorname{Sym}(e_{i_1}\otimes..\otimes e_{i_p})$ з ненульовим коефіцієнтом.
> 3. **Незалежність:** різні орбіти не перетинаються, тож ці тензори лінійно незалежні. ∎

^proof-prop-2

> [!counterex] $ST(V)$ — не підалгебра $T(V)$
> $e_1$ і $e_2$ симетричні (тензори степеня 1), а $e_1\otimes e_2$ — ні. Добуток, що відповідає множенню в $S(V)$, інший: $T\vee U=\operatorname{Sym}(T\otimes U)$ (46). Тести `test_symmetric_tensors_not_subalgebra`, `test_eq46_algebra`.

^ex-not-subalgebra

### Поляризація (с. 357–358)

Застосуємо все до $V^*$: $S_p(V)=S^p(V^*)$ — однорідні многочлени степеня $p$ на $V$, а $ST_p(V)=ST^p(V^*)$ — симетричні $p$-лінійні функції. Симетрування тут — усереднення за перестановками аргументів (47).

> [!thm] Пропозиція 3. Поляризація · с. 357–358, (48)–(49) · *Polarization*
> Якщо $\operatorname{char}K=0$, то відображення $ST_p(V)\to S_p(V)$, $\alpha\mapsto f_\alpha$,
> $$f_\alpha(x)=\alpha(x,\dots,x),$$
> — ізоморфізм векторних просторів, обернений до $\mu$. Функція $\alpha$ називається **поляризацією** многочлена $f_\alpha$.
>
> *Спирається на:* [[#^prop-2|пропозиція 2]] · [[#^thm-polynomials|многочлени на $V$]] · [[al.05.04 Bilinear and quadratic functions#^def-quadratic|випадок $p=2$]]

^prop-3

> [!proof]- Доведення
> 1. **Досить $\alpha=\operatorname{Sym}(\alpha_1\otimes\dots\otimes\alpha_p)=\mu(\alpha_1\vee\dots\vee\alpha_p)$** — *такі функції породжують $ST_p(V)$ за пропозицією 2, а відображення лінійне*.
> 2. **Підставляємо $x_1=\dots=x_p=x$:** усі $p!$ доданків симетрування дорівнюють $\alpha_1(x)\cdots\alpha_p(x)$.
> 3. Отже, $f_\alpha=\alpha_1\vee\dots\vee\alpha_p=\mu^{-1}(\alpha)$. ∎ Тест `test_prop3_polarization_is_inverse`.

^proof-prop-3

**Як рахувати.** Коефіцієнт $c$ при одночлені $x_1^{a_1}\cdots x_n^{a_n}$ ділимо порівну між $\frac{p!}{a_1!\cdots a_n!}$ наборами індексів — це числа з трикутника вище. **Приклад 1** (с. 358): для $f=x_1^3+x_2^2x_3$
$$\alpha(x,y,z)=x_1y_1z_1+\tfrac13(x_3y_2z_2+x_2y_3z_2+x_2y_2z_3).$$
Тест `test_example1`.

> [!gap] Поляризація без коефіцієнтів (наше доповнення)
> $\alpha$ можна знайти лише за **значеннями** $f$:
> $$\alpha(x_1,\dots,x_p)=\frac1{p!}\sum_{I\subset\{1,\dots,p\}}(-1)^{p-|I|}f\Big(\sum_{i\in I}x_i\Big).$$
> Розкриємо $f(\sum_{i\in I}x_i)$ за полілінійністю. Доданок $\alpha(x_{k_1},\dots,x_{k_p})$ входить з коефіцієнтом $\sum_{I\supset\{k\}}(-1)^{p-|I|}$. Він дорівнює $0$, якщо серед $k$ не всі номери, і $1$, якщо всі; останніх доданків $p!$. При $p=2$ це знайоме $\frac12\big(q(x+y)-q(x)-q(y)\big)$. Та сама формула потрібна була для диференціалів: [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization|лема в §03.07 аналізу]]. Тест `test_polarization_by_differences`; Lean: `Atlas.Al0803.polarization_two`, `Atlas.Al0803.polarization_three`.

^gap-differences

![[al.08.03-blossom.webp]]

> [!counterex] Характеристика 2 · с. 358, зауваження 1
> Над полем характеристики 2 симетричній $\alpha(x,y)=x_1y_2+x_2y_1$ відповідає $2x_1x_2=0$, а $x_1x_2$ не відповідає жодній симетричній функції. Відображення (49) не ін'єктивне й не сюр'єктивне. Тест `test_remark1_characteristic_two`; Lean: `Atlas.Al0803.no_polarization_char_two`.

^ex-char-two

> [!gap] Уточнення до зауваження 2 (с. 358)
> Формула (48) має сенс для кожної $p$-лінійної функції, не лише симетричної, але «при $p>1$ не буде ізоморфізмом». Для цього потрібно ще $n>1$: тоді кососиметрична $x_1y_2-x_2y_1$ переходить у нуль. При $n=1$ простори $T_p(V)$ і $S_p(V)$ одновимірні, і відображення є ізоморфізмом. Тест `test_remark2_dimension_one`.

^gap-remark-2

### Симетричний добуток функцій і перманент (с. 359)

> [!thm] Формули (50)–(51) · с. 359 · *Symmetric product; permanent*
> Для симетричних $\alpha\in ST_p(V)$, $\beta\in ST_q(V)$
> $$(\alpha\vee\beta)(x_1,\dots,x_{p+q})=\frac{p!\,q!}{(p+q)!}\sum\alpha(x_{i_1},\dots,x_{i_p})\,\beta(x_{i_{p+1}},\dots,x_{i_{p+q}}),$$
> де сума — за всіма розбиттями $\{1,\dots,p+q\}$ на групи з $p$ та $q$ елементів. Для лінійних функцій
> $$(\alpha_1\vee\dots\vee\alpha_p)(x_1,\dots,x_p)=\frac1{p!}\operatorname{per}\big(\alpha_i(x_j)\big),\qquad\operatorname{per}A=\sum_{\sigma\in S_p}a_{1\sigma(1)}\cdots a_{p\sigma(p)}.$$
>
> *Спирається на:* [[#^def-sym|симетрування]] · [[al.08.02 The tensor algebra of a vector space#^thm-34|формула (34)]]

^thm-50

> [!proof]- Доведення
> 1. $(\alpha\vee\beta)=\operatorname{Sym}(\alpha\otimes\beta)$ — *(46)*, тобто $\frac1{(p+q)!}\sum_\sigma\alpha(x_{\sigma(1)},..)\beta(x_{\sigma(p+1)},..)$.
> 2. **Групуємо $\sigma$ за розбиттям:** кожному відповідають $p!\,q!$ перестановок, що дають однакові доданки — *симетричність $\alpha$ і $\beta$*.
> 3. **Перманент:** $\operatorname{Sym}(\alpha_1\otimes..\otimes\alpha_p)(x_1,..,x_p)=\frac1{p!}\sum_\sigma\prod_i\alpha_i(x_{\sigma(i)})$. ∎ Тести `test_eq50_shuffle_formula`, `test_eq51_permanent`.

^proof-50

Перманент схожий на визначник, але без знаків, і це змінює все. Визначник мультиплікативний і рахується за $O(n^3)$. Перманент не має жодної з цих властивостей: його обчислення — #P-повна задача (Валіант).

> [!gap] Зауваження 3: характеристика $p>0$ · с. 359
> Коефіцієнт у (50) тоді може не мати змісту. Якщо його прибрати, добуток лишається асоціативним і комутативним, але алгебра виходить інша. Чому вона не ізоморфна $S_*(V)$: $p$-й степінь лінійної функції $\alpha$ стає рівним $p!\,\alpha(x_1)\cdots\alpha(x_p)=0$, а в алгебрі многочленів нільпотентів немає. Це *алгебра розділених степенів* (*divided powers*), у якій роль $x^p/p!$ відіграє окремий елемент. Тест `test_remark3_divided_powers`.

^gap-divided

### Симетричний степінь оператора (с. 359–360)

> [!def] $S^p\mathcal A$ · с. 359, (52) · *Symmetric power of an operator*
> $(S^p\mathcal A)(x_1\vee\dots\vee x_p)=\mathcal Ax_1\vee\dots\vee\mathcal Ax_p$. При $\operatorname{char}K=0$ це обмеження $\mathcal A^{\otimes p}$ на інваріантний підпростір $ST^p(V)$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[al.08.01 Tensor product of vector spaces#^def-operators|тензорний добуток операторів]]

^def-power-operator

З означення $S^p(\mathcal{AB})=S^p\mathcal A\cdot S^p\mathcal B$: обидві частини однаково діють на розкладні елементи.

![[al.08.03-cone.webp]]

> [!thm] Приклад 2 і задача 1 · с. 360, (53) · *Trace and eigenvalues of $S^2\mathcal A$*
> $$\operatorname{tr}S^2\mathcal A=\tfrac12\big((\operatorname{tr}\mathcal A)^2+\operatorname{tr}\mathcal A^2\big),\qquad\operatorname{char}K\ne2.$$
> Якщо характеристичний многочлен $\mathcal A$ має $n$ коренів $\lambda_1,\dots,\lambda_n$ з кратностями, то корені для $S^2\mathcal A$ — це $\lambda_i\lambda_j$, $i\le j$.
>
> *Спирається на:* [[#^def-power-operator|$S^p\mathcal A$]] · [[al.06.02 Eigenvectors|трикутна матриця]]

^thm-53

> [!proof]- Доведення (слід — за Вінбергом, задача 1 — наше)
> 1. **Слід.** $(S^2\mathcal A)(e_i\vee e_j)=\mathcal A^k_i\mathcal A^l_j\,e_k\vee e_l$. Коефіцієнт при самому $e_i\vee e_j$ дорівнює $\mathcal A^i_i\mathcal A^j_j+\mathcal A^j_i\mathcal A^i_j$ при $i<j$ (пари $(k,l)=(i,j)$ і $(j,i)$) та $(\mathcal A^i_i)^2$ при $i=j$ — *тут без підсумовування*.
> 2. **Сума за $i\le j$** — це половина суми $\mathcal A^i_i\mathcal A^j_j+\mathcal A^j_i\mathcal A^i_j$ за **всіма** $i,j$: пара $i<j$ трапляється двічі, а при $i=j$ доданок дорівнює $2(\mathcal A^i_i)^2$. Перший доданок дає $(\operatorname{tr}\mathcal A)^2$, другий — $\operatorname{tr}\mathcal A^2$.
> 3. **Власні числа.** Якщо всі корені лежать у $K$, то в деякому базисі матриця верхньотрикутна: $\mathcal Ae_i=\lambda_ie_i+\dots$ з векторами $e_k$, $k<i$. Тоді $\mathcal Ae_i\vee\mathcal Ae_j=\lambda_i\lambda_j\,e_i\vee e_j+\dots$, де в решті доданків сума індексів менша за $i+j$.
> 4. **Упорядкуємо $e_i\vee e_j$ за сумою $i+j$:** матриця $S^2\mathcal A$ верхньотрикутна з $\lambda_i\lambda_j$ на діагоналі.
> 5. **Знову (53):** $\sum_{i\le j}\lambda_i\lambda_j=\frac12\big((\sum\lambda_i)^2+\sum\lambda_i^2\big)$. ∎ Тести `test_eq52_53_symmetric_power`, `test_problem1_eigenvalues`; Lean: `Atlas.Al0803.trace_sym_square`.

^proof-53

> [!verify] с. 353–360, (39)–(53)
> Звірте означення 1–2, (40)–(41), порядок перестановок у (42)–(43), (44)–(49), приклад 1, коефіцієнт у (50), (51)–(53), задачу 1. Нагадування: $S_p$ позначає і групу перестановок, і простір $S_p(V)$; розрізняємо за аргументом.

^verify-p353

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $\alpha\leftrightarrow f_\alpha$ бієктивна | $\operatorname{char}K=0$ | $\operatorname{char}2$: $x_1y_2+x_2y_1\mapsto0$ |
| $\alpha\mapsto f_\alpha$ ін'єктивна | $\alpha$ симетрична | $x_1y_2-x_2y_1\mapsto0$ |
| добуток симетричних симетричний | добуток $\vee$, а не $\otimes$ | $e_1\otimes e_2$ |
| многочлен — функція | поле нескінченне | $u^2-u$ над $\mathbb F_2$ |
| $\operatorname{Sym}$ визначено | $p!\ne0$ в $K$ | $\operatorname{char}K\le p$ |
| $S(V)$ без нільпотентів | множення (41) | без коефіцієнта в (50): $\alpha^p=0$ у характеристиці $p$ |

## Застосування

### ML

> [!app] Поліноміальне ядро
> $(x,y)^p=\langle x^{\otimes p},y^{\otimes p}\rangle$, а $x^{\otimes p}\in ST^p(V)$. Отже, SVM з ядром $(x,y)^p$ — лінійний класифікатор у просторі розмірності $\binom{n+p-1}p$, а не $n^p$. Для $n=100$, $p=4$ це $4{,}4$ млн проти $100$ млн, і навіть цих ознак ядро явно не обчислює.

> [!app] Функції від множин
> Мережа, що приймає **множину** (хмара точок, набір частинок), мусить не залежати від порядку. *Deep Sets* бере $\rho\big(\sum_i\phi(x_i)\big)$. Поляризація — причина, чому сум досить: кожен симетричний многочлен від кількох векторів виражається через суми значень одночленів на окремих векторах (степеневі суми).

> [!app] Моменти вищих порядків
> $M_p=\mathbb E[X^{\otimes p}]$ — симетричний тензор; коваріація — $p=2$. За третім моментом можна відновити компоненти суміші: якщо $M_3=\sum w_ia_i^{\otimes3}$ з лінійно незалежними $a_i$, розклад єдиний, на відміну від матричного $\sum w_ia_ia_i^\top$. На цьому стоять ICA і спектральні методи для LDA.

### Аналіз і графіка

> [!app] Вищі похідні
> [[an.03.06 Higher-order derivatives#^thm-schwarz-m|Симетрія мішаних похідних]] каже, що $f^{(p)}(a)\in ST_p(\vec E)$. Член Тейлора $\frac1{p!}f^{(p)}(a)(h,\dots,h)$ — відповідний многочлен. Пропозиція 3 пояснює, чому формула Тейлора, яка містить лише значення на діагоналі, не втрачає інформації.

> [!app] Криві Безьє
> Многочлен $f(t)$ степеня $p$ має єдину симетричну функцію $\alpha(t_1,\dots,t_p)$, афінну за кожним аргументом, з $f(t)=\alpha(t,\dots,t)$ (*blossom*; це поляризація однорідного многочлена від $(t,s)$ при $s=1$). Контрольні точки — $\alpha(0,\dots,0,1,\dots,1)$. Алгоритм де Кастельжо — афінність за одним аргументом: $\alpha(t,\cdot)=(1-t)\alpha(0,\cdot)+t\,\alpha(1,\cdot)$. Рисунок вище.

### Фізика й складність

> [!app] Бозони
> Якщо $V$ — простір станів частинки, то стани $p$ однакових бозонів утворюють $S^p(V)$, а ферміонів — зовнішній степінь (§08.04). Амплітуда проходження бозонів через лінійну оптичну схему — перманент підматриці, а ферміонів — визначник. Звідси *boson sampling*: класично важка задача, яку оптична схема виконує сама.

## Термінологія

| uk | en | ru (Вінберг) |
|---|---|---|
| симетричне полілінійне відображення | symmetric multilinear map | симметрическое полилинейное отображение |
| симетричний степінь | symmetric power | симметрическая степень |
| симетрична алгебра | symmetric algebra | симметрическая алгебра |
| симетричний тензор | symmetric tensor | симметрический тензор |
| симетрування | symmetrization | симметрирование |
| поляризація | polarization | поляризация |
| симетричний добуток | symmetric product | симметрическое произведение |
| перманент | permanent | перманент |
| симетричний степінь оператора | symmetric power of an operator | симметрическая степень оператора |

> [!verify] Термінологія
> Російські терміни — зі скану с. 353–360. «Розділені степені», «blossom» — наші доповнення.

^verify-terms

## Код і тести

- `src/mathkit/core/symmetric.py`:
  - симетрування: `symmetrize`, `is_symmetric`, `vee`; базис: `monomials`, `dimension`;
  - поляризація: `restitution`, `polarize`, `polarize_by_differences`, `evaluate_poly`;
  - `permanent` (формула Райзера), `symmetric_power`, `newton_identity`.
- Тести: `tests/theorems/test_al_08_03_symmetric_algebra.py` (26).
- Рисунки: `src/mathkit/figures/algebra/al_08_symmetric_algebra.py` (5, з них 3 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch08/SymmetricAlgebra.lean`
> - $S(V)$: `Atlas.Al0803.vee_comm`, `Atlas.Al0803.lift_apply`, `Atlas.Al0803.lift_unique`, `Atlas.Al0803.equivPolynomials`;
> - поляризація: `Atlas.Al0803.polarization_two`, `Atlas.Al0803.polarization_three`, `Atlas.Al0803.no_polarization_char_two`;
> - (53) для $n=2$: `Atlas.Al0803.trace_sym_square`; перманент: `Atlas.Al0803.permanent_ones`.

## Вправи

**1.** Знайдіть $\dim S^2(K^3)$, $\dim S^4(K^3)$, $\dim S^3(K^{10})$.

> [!solution]-
> $\binom42=6$, $\binom64=15$, $\binom{12}3=220$. ∎ Тест `test_ex_dimensions`.

**2.** Чому дорівнює перманент матриці $n\times n$ з самих одиниць?

> [!solution]-
> $n!$: кожен з $n!$ доданків дорівнює $1$. ∎ Тест `test_ex_permanent_ones`; Lean: `Atlas.Al0803.permanent_ones`.

**3.** Доведіть, що при $\operatorname{char}K=0$ простір $S^p(V)$ породжений степенями $x\vee\dots\vee x$, $x\in V$.

> [!solution]-
> Формула з [[#^gap-differences|поляризації без коефіцієнтів]] працює для будь-якої симетричної полілінійної функції зі значеннями в просторі, зокрема для $\alpha(x_1,..,x_p)=x_1\vee\dots\vee x_p$. Вона виражає $x_1\vee\dots\vee x_p$ через $p$-ті степені сум $\sum_{i\in I}x_i$. ∎

## Задачі

### Задача 1. Поляризація і норма

Для $f(x)=x_1^2x_2$ на $\mathbb R^2$ знайдіть поляризацію $\alpha$ і найбільше значення $|\alpha(x,y,z)|$ на одиничних векторах.

> [!solution]- Розв'язок
> 1. **Поляризація:** одночлен має $\frac{3!}{2!1!}=3$ набори індексів, тож $\alpha=\frac13(x_1y_1z_2+x_1y_2z_1+x_2y_1z_1)$. Наприклад, $\alpha((1,0),(1,1),(0,1))=\frac13$.
> 2. **На діагоналі:** $|f|=\cos^2\varphi\,|\sin\varphi|$; з $s=|\sin\varphi|$ маємо $(1-s^2)s$, максимум при $s=\frac1{\sqrt3}$: $\frac2{3\sqrt3}$.
> 3. **Поза діагоналлю більше не буде** — *теорема Банаха: для симетричної полілінійної функції на евклідовому просторі максимум досягається при $x=y=z$ (з точністю до знаків)*. Для $\mathbb R^2$ це видно прямо. Для $x=(\cos a,\sin a)$, $y=(\cos b,\sin b)$, $z=(\cos c,\sin c)$ формули добутку дають
> $$\alpha=\tfrac1{12}\big(3\sin(a+b+c)+\sin(a+b-c)+\sin(a-b+c)+\sin(-a+b+c)\big).$$
> 4. **Умови максимуму:** нехай $s=a+b+c$, а три інші аргументи — $u,v,w$; їхня сума теж дорівнює $s$. Отже, треба максимізувати $3\sin(u+v+w)+\sin u+\sin v+\sin w$ за незалежними $u,v,w$. У точці максимуму $\cos u=\cos v=\cos w=-3\cos s$.
> 5. **Випадок $u=v=w$** означає $a=b=c$ (за модулем $\pi$) — діагональ. **Інакше** серед $u,v,w$ є $\theta$ і $-\theta$, тоді $s=\pm\theta$ і $\cos\theta=-3\cos\theta$, тобто $\cos\theta=0$. Тоді всі синуси $\pm1$; з $u=\theta,v=-\theta$, $w=s$ значення $3\sin s+\sin s=\pm4$, тобто $|\alpha|=\frac13<\frac2{3\sqrt3}\approx0{,}385$.
>
> **Відповідь:** $\alpha=\frac13(x_1y_1z_2+x_1y_2z_1+x_2y_1z_1)$; максимум $\frac2{3\sqrt3}$. Тести `test_task_polarize`, `test_task_max_on_sphere`.

^task-norm

### Задача 2. Перманент і подарунки

Четверо друзів принесли по подарунку й розігрують їх так, щоб ніхто не отримав свій. Скільки є способів? Виразіть відповідь через перманент.

> [!solution]- Розв'язок
> 1. **Перманент 0–1-матриці** рахує перестановки $\sigma$, для яких усі $a_{i\sigma(i)}=1$, — це досконалі паросполучення дводольного графа.
> 2. **Матриця дозволів:** $J-E$, одиниці всюди, крім діагоналі.
> 3. **Обчислення включенням-виключенням:** $4!\big(1-1+\frac12-\frac16+\frac1{24}\big)=9$.
>
> **Відповідь:** $\operatorname{per}(J-E)=9$. Для порівняння $\det(J-E)=-3$: знаки все псують. Тест `test_task_matchings`.
>
> ![[al.08.03-task-matchings.svg]]

^task-matchings

### Задача 3. Симетричний квадрат повороту

Нехай $\mathcal A$ — поворот площини на кут $\varphi$. Знайдіть $\operatorname{tr}S^2\mathcal A$ і власні числа. Який вектор $S^2(\mathbb R^2)$ нерухомий при всіх $\varphi$?

> [!solution]- Розв'язок
> 1. **Власні числа $\mathcal A$ над $\mathbb C$:** $e^{\pm i\varphi}$. Для $S^2\mathcal A$: $e^{2i\varphi},\,1,\,e^{-2i\varphi}$ — *[[#^thm-53|задача 1 Вінберга]]*.
> 2. **Слід:** $1+2\cos2\varphi$. Перевірка за (53): $\frac12(4\cos^2\varphi+2\cos2\varphi)=1+2\cos2\varphi$ ✓.
> 3. **Нерухомий вектор:** $e_1\vee e_1+e_2\vee e_2$. Як симетрична матриця це $E$, і $CEC^\top=E$ для ортогональної $C$.
>
> **Відповідь:** $1+2\cos2\varphi$; $\{1,e^{\pm2i\varphi}\}$; $e_1\vee e_1+e_2\vee e_2$ — вісь конуса на рисунку. Тест `test_task_symmetric_square_of_rotation`.

^task-rotation

### Задача 4. Твірна функція слідів

Доведіть, що $\displaystyle\sum_{p\ge0}\operatorname{tr}(S^p\mathcal A)\,t^p=\frac1{\det(E-t\mathcal A)}$ як формальні ряди, якщо характеристичний многочлен $\mathcal A$ має $n$ коренів у $K$. Знайдіть перші чотири сліди для $\mathcal A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. **Власні числа $S^p\mathcal A$:** у трикутному базисі, як у [[#^proof-53|доведенні для $p=2$]], на діагоналі стоять $\lambda_{i_1}\cdots\lambda_{i_p}$, $i_1\le\dots\le i_p$. Тож $\operatorname{tr}S^p\mathcal A=h_p(\lambda)$ — сума всіх одночленів степеня $p$.
> 2. **Добуток геометричних прогресій:** $\prod_i\frac1{1-t\lambda_i}=\prod_i\sum_kt^k\lambda_i^k=\sum_pt^ph_p(\lambda)$.
> 3. **Визначник:** $\det(E-t\mathcal A)=\prod(1-t\lambda_i)$ — *трикутна матриця*.
> 4. **Числа:** $\frac1{(1-t)(1-3t)}$, коефіцієнти $\frac{3^{p+1}-1}2$.
>
> **Відповідь:** $1,4,13,40$. Для $\mathcal A=\mathcal E$ виходить $\frac1{(1-t)^n}=\sum\binom{n+p-1}pt^p$ — знову розмірності $S^p(V)$. У фізиці той самий вираз — статистична сума бозонів. Тест `test_task_generating_function`.

^task-generating

## Перевірка

- [ ] Формули й формулювання зі скану: [[#^verify-p353|с. 353–360]], [[#^verify-terms|термінологія]].
- [ ] Доведення з книги: [[#^proof-correct|коректність]], [[#^proof-prop-1|пропозиція 1]], [[#^proof-projector|проєктор]], [[#^proof-prop-2|пропозиція 2]], [[#^proof-prop-3|пропозиція 3]], [[#^proof-50|(50)–(51)]], [[#^proof-53|(53)]].
- [ ] Наші доповнення: формула розмірності, [[#^gap-differences|поляризація за значеннями]], [[#^gap-remark-2|уточнення про $n=1$]], [[#^gap-divided|чому алгебри не ізоморфні]], розв'язок задачі 1 Вінберга.
- [ ] Вправи 1–3, задачі 1–4 (наші).

## Відкриті питання

- #q Найменша кількість $p$-х степенів лінійних форм, сумою яких є даний многочлен (ранг Уорінга), — симетричний аналог [[al.08.01 Tensor product of vector spaces#^def-1|тензорного рангу]]. Чи завжди він дорівнює звичайному тензорному рангу (гіпотеза Комона)?
- #q Чому визначник можна рахувати швидко, а перманент — ні? Чи можна записати $\operatorname{per}$ порядку $n$ як $\det$ поліноміального розміру (питання Валіанта, VP проти VNP)?
