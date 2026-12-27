---
type: section
node: al.08.04
src: "vinberg с. 360–371"
created: 2026-12-27
tags: [section]
---

# §08.04 Алгебра Грассмана

*The Grassmann (exterior) algebra* · 8. Тензорна алгебра · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.08.03 The symmetric algebra|§08.03]]

Джерело: Вінберг, «Курс алгебры», гл. 8 §4, с. 360–371. Сторінки: `uv run mathkit pages vinberg 360 371`.

> [!en] In a nutshell
> Skew-symmetric $p$-linear maps factor through the **exterior power** $\Lambda^p(V)$ with basis $e_{i_1}\wedge\dots\wedge e_{i_p}$, $i_1<\dots<i_p$; $\dim\Lambda^p(V)=\binom np$.
> - The **exterior algebra** $\Lambda(V)=\bigoplus\Lambda^p(V)$ has dimension $2^n$ and is *supercommutative*: $u\wedge v=(-1)^{pq}v\wedge u$.
> - **Subspaces become vectors:** $a_1\wedge\dots\wedge a_p=0$ iff the $a_i$ are dependent, and two $p$-vectors of this kind are proportional iff they span the same subspace.
> - The coordinates of $a_1\wedge\dots\wedge a_p$ are the $p\times p$ minors — **Plücker coordinates**; they are characterised by quadratic Plücker relations.
> - $a^m=m!\,\operatorname{pf}A\;e_1\wedge\dots\wedge e_{2m}$ defines the **Pfaffian**, and $\det A=(\operatorname{pf}A)^2$.
> - On $\Lambda^n(V)$ an operator acts as multiplication by its determinant.

## Навіщо цей розділ

Визначник ми знаємо з глави 2 як формулу. Тут стає видно, **чого** він є координатою. Два вектори задають площину й паралелограм у ній; об'єкт $x\wedge y$ запам'ятовує саме площину й орієнтовану площу і забуває все інше. Так само $p$ векторів дають орієнтований $p$-вимірний об'єм. Визначник — випадок $p=n$.

Правило обчислень одне: $x\wedge y=-y\wedge x$, тож $x\wedge x=0$. З нього виходять усі властивості визначників, координати для підпросторів, пфаффіан, а в наступних главах — диференціальні форми, які інтегрують по поверхнях. У фізиці те саме правило — принцип Паулі.

Скрізь $\operatorname{char}K\ne2$.

## Розбір

### Зовнішній степінь (с. 360–361)

> [!def] Кососиметричне полілінійне відображення · с. 360, означення 1 · *Skew-symmetric multilinear map*
> $p$-лінійне $\varphi\colon V\times\dots\times V\to U$ **кососиметричне**, якщо $\varphi(x_{i_1},\dots,x_{i_p})=\operatorname{sgn}(i_1,\dots,i_p)\,\varphi(x_1,\dots,x_p)$ для кожної перестановки. Досить вимагати зміни знака при перестановці двох аргументів.
>
> *Спирається на:* [[al.08.01 Tensor product of vector spaces#^def-multilinear|полілінійне відображення]] · [[al.02.04 Determinants#^prop-transposition|транспозиція змінює парність]]

^def-skew

Якщо серед аргументів є два однакові, то $\varphi=0$: перестановка їх нічого не змінює, але множить значення на $-1$, тож $2\varphi=0$. Саме тут потрібно $\operatorname{char}K\ne2$. У характеристиці $2$ за означення беруть одразу «$\varphi=0$ при однакових аргументах».

> [!def] Зовнішній степінь · с. 361, означення 2, (54) · *Exterior power*
> Нехай $\{e_1,\dots,e_n\}$ — базис $V$. Простір $\Lambda$ з кососиметричним $p$-лінійним відображенням $(x_1,\dots,x_p)\mapsto x_1\wedge\dots\wedge x_p$ називається **$p$-м зовнішнім степенем** $V$, якщо вектори
> $$e_{i_1}\wedge\dots\wedge e_{i_p},\qquad i_1<\dots<i_p,$$
> утворюють базис $\Lambda$. Позначення: $\Lambda^p(V)$. Його елементи — **полівектори** ($p$-вектори; бівектори, тривектори); елементи вигляду $x_1\wedge\dots\wedge x_p$ — **розкладні**.
>
> *Спирається на:* [[#^def-skew|кососиметричне відображення]]

^def-exterior-power

> [!thm] Коректність, розмірність і універсальність · с. 361, пропозиція 1, (55) · *Universal property*
> Означення не залежить від базису; $\Lambda^p(V)$ існує і єдиний з точністю до ізоморфізму;
> $$\dim\Lambda^p(V)=\binom np,\qquad\Lambda^p(V)=0\ \text{ при }p>n.$$
> Для кожного кососиметричного $p$-лінійного $\varphi\colon V\times\dots\times V\to U$ існує єдине лінійне $\psi\colon\Lambda^p(V)\to U$ з $\varphi(x_1,\dots,x_p)=\psi(x_1\wedge\dots\wedge x_p)$.
>
> *Спирається на:* [[#^def-exterior-power|зовнішній степінь]]

^prop-1

> [!proof]- Доведення
> 1. **Незалежність від базису та єдиність** — *дослівно як для симетричного степеня: [[al.08.03 The symmetric algebra#^proof-correct|§08.03, кроки 1 і 3]]; єдина відмінність — добутки з однаковими індексами зникають*.
> 2. **Існування:** беремо простір з базисом $\{s_I\}$, де $I$ — $p$-елементні підмножини $\{1,\dots,n\}$. Кладемо $e_{i_1}\wedge\dots\wedge e_{i_p}=\operatorname{sgn}(i_1,\dots,i_p)\,s_{\{i_1,\dots,i_p\}}$ при різних індексах і $0$ інакше. Продовжуємо полілінійно. Кососиметричність на базисних наборах — *транспозиція змінює знак перестановки*; звідси й скрізь.
> 3. **Універсальність:** на базисі $\psi(e_{i_1}\wedge\dots\wedge e_{i_p})=\varphi(e_{i_1},\dots,e_{i_p})$, $i_1<\dots<i_p$. Для довільного порядку індексів обидві частини змінюються однаково, при повторенні обидві нульові; далі — полілінійність. ∎ Тест `test_dimension`; Lean: `Atlas.Al0804.dim_power`.

^proof-prop-1

![[al.08.04-bivector.webp]]

### Зовнішня алгебра (с. 361–362)

> [!def] Алгебра Грассмана · с. 361–362, (56) · *Exterior algebra*
> $$\Lambda(V)=\bigoplus_{p=0}^\infty\Lambda^p(V),\qquad(x_1\wedge\dots\wedge x_p)\wedge(x_{p+1}\wedge\dots\wedge x_{p+q})=x_1\wedge\dots\wedge x_{p+q}.$$
> Це градуйована асоціативна алгебра з одиницею, $\dim\Lambda(V)=2^n$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[al.08.02 The tensor algebra of a vector space#^def-external-sum|зовнішня пряма сума]]

^def-exterior-algebra

Формула (56) коректно задає білінійне множення: при фіксованих $x_{p+1},\dots,x_{p+q}$ права частина кососиметрична за $x_1,\dots,x_p$, тож за пропозицією 1 залежить лише від $x_1\wedge\dots\wedge x_p$; так само за другою групою. Число $2^n$ — кількість підмножин $\{1,\dots,n\}$, а це і є базисні елементи.

> [!thm] Суперкомутативність · с. 362 · *Supercommutativity*
> $u\wedge v=(-1)^{pq}\,v\wedge u$ для $u\in\Lambda^p(V)$, $v\in\Lambda^q(V)$.
>
> *Спирається на:* [[#^def-exterior-algebra|алгебра Грассмана]]

^thm-super

> [!proof]- Доведення
> Досить перевірити для розкладних $u=x_1\wedge\dots\wedge x_p$, $v=y_1\wedge\dots\wedge y_q$ — *вони породжують, а обидві частини білінійні*. Кожен з $q$ векторів $y_j$ переносимо повз $p$ векторів $x_i$: разом $pq$ перестановок сусідніх множників, кожна змінює знак. ∎ Тест `test_algebra_is_associative_and_supercommutative`; Lean для векторів: `Atlas.Al0804.wedge_swap`.

^proof-super

> [!counterex] $a\wedge a=0$ — лише для непарних степенів
> Для $a=e_1\wedge e_2+e_3\wedge e_4$ маємо $a\wedge a=2\,e_1\wedge e_2\wedge e_3\wedge e_4\ne0$: елементи парного степеня комутують з усіма. На таких степенях і побудовано пфаффіан. Тест `test_even_square_need_not_vanish`.

^ex-square

![[al.08.04-layers.svg]]

### Кососиметричні тензори (с. 362–363)

> [!def] Альтернування · с. 362, (57) · *Skew-symmetric tensors, alternation*
> Тензор $T\in T^p(V)$ **кососиметричний**, якщо $T^\sigma=(\operatorname{sgn}\sigma)T$ для всіх $\sigma\in S_p$; такі тензори утворюють підпростір $\Lambda T^p(V)$. При $\operatorname{char}K=0$ оператор **альтернування** —
> $$\operatorname{Alt}T=\frac1{p!}\sum_{\sigma\in S_p}(\operatorname{sgn}\sigma)\,T^\sigma.$$
>
> *Спирається на:* [[al.08.03 The symmetric algebra#^def-sym|дія $T\mapsto T^\sigma$]]

^def-alt

> [!thm] Пропозиція 2 · с. 362, (58) · *$\Lambda^p(V)\cong\Lambda T^p(V)$*
> Нехай $\operatorname{char}K=0$. Тоді $\operatorname{Alt}$ — проєктор на $\Lambda T^p(V)$, і є ізоморфізм $\mu\colon\Lambda^p(V)\to\Lambda T^p(V)$ з $\mu(x_1\wedge\dots\wedge x_p)=\operatorname{Alt}(x_1\otimes\dots\otimes x_p)$.
>
> *Спирається на:* [[#^def-alt|альтернування]] · [[#^prop-1|пропозиція 1]]

^prop-2

> [!proof]- Доведення
> 1. **Проєктор:** $(\operatorname{Alt}T)^\tau=\frac1{p!}\sum_\sigma(\operatorname{sgn}\sigma)T^{\sigma\tau}=(\operatorname{sgn}\tau)\operatorname{Alt}T$ — *$\operatorname{sgn}\sigma=\operatorname{sgn}\tau\cdot\operatorname{sgn}\sigma\tau$, а $\sigma\mapsto\sigma\tau$ — бієкція*. На кососиметричному $T$ усі $p!$ доданків дорівнюють $T$.
> 2. **$\mu$ існує** — *права частина $p$-лінійна й кососиметрична; пропозиція 1*.
> 3. **Коефіцієнти кососиметричного тензора:** при повторенні індексів вони нульові — *перестановка двох однакових індексів змінює знак*; решта визначаються коефіцієнтами з $i_1<\dots<i_p$. Отже, $T$ — єдина комбінація тензорів $\operatorname{Alt}(e_{i_1}\otimes\dots\otimes e_{i_p})$, $i_1<\dots<i_p$, тобто $\mu$ переводить базис у базис. ∎ Тести `test_eq57_alt_is_projector`, `test_prop2_basis_images`.

^proof-prop-2

Добуток тензорів степенів $p$ і $q$ виводить за межі $\Lambda T(V)$, тому множення, що відповідає $\wedge$, — $T\wedge U=\operatorname{Alt}(T\otimes U)$.

> [!thm] Зовнішній добуток функцій · с. 363–364, (59)–(61) · *Exterior product of skew-symmetric functions*
> Застосуємо все до $V^*$: $\Lambda T_p(V)=\Lambda T^p(V^*)$ — простір кососиметричних $p$-лінійних функцій на $V$. Множення в ньому:
> $$(\alpha\wedge\beta)(x_1,\dots,x_{p+q})=\frac{p!\,q!}{(p+q)!}\sum_{(i_1,\dots,i_p|i_{p+1},\dots,i_{p+q})}\operatorname{sgn}(i_1,\dots,i_{p+q})\,\alpha(x_{i_1},\dots,x_{i_p})\,\beta(x_{i_{p+1}},\dots,x_{i_{p+q}}),$$
> де сума — за розбиттями $\{1,\dots,p+q\}$ на дві групи з $p$ і $q$ елементів. Для лінійних функцій
> $$(\alpha_1\wedge\dots\wedge\alpha_p)(x_1,\dots,x_p)=\frac1{p!}\det\big(\alpha_i(x_j)\big).$$
>
> *Спирається на:* [[#^prop-2|пропозиція 2]] · [[al.08.02 The tensor algebra of a vector space#^thm-34|множення полілінійних функцій]] · [[al.02.04 Determinants#^def-determinant|визначник]]

^thm-60

> [!proof]- Доведення
> $\operatorname{Alt}(\alpha\otimes\beta)$ — сума за всіма $\sigma\in S_{p+q}$ з множником $\frac1{(p+q)!}$. Перестановки, що дають те саме розбиття на групи, відрізняються перестановками всередині груп; їх $p!\,q!$. Доданки рівні — *$\alpha$, $\beta$ кососиметричні, тож зміна знака компенсує зміну $\operatorname{sgn}\sigma$*. Друга формула — $\operatorname{Alt}(\alpha_1\otimes\dots\otimes\alpha_p)$, розписана за означенням: сума $\sum_\sigma\operatorname{sgn}\sigma\prod\alpha_i(x_{\sigma(i)})$ і є визначником. ∎ Тест `test_eq60_61_wedge_of_functions`.

^proof-60

> [!gap] Два стандарти нормування
> Зауваження 1 (с. 364): множник перед сумою в (60) можна прибрати, і вийде ізоморфна алгебра. Тоді (61) стає просто $\det(\alpha_i(x_j))$, формула працює над будь-яким полем, а $\varepsilon_1\wedge\varepsilon_2$ — це **площа** паралелограма, а не її половина. Так роблять у теорії диференціальних форм і в `mathlib`. Перевіряйте домовленість, перш ніж порівнювати формули з двох книжок: розбіжність — множник $\frac{(p+q)!}{p!\,q!}$.

^gap-normalisation

Порівняйте з [[al.08.03 The symmetric algebra#^thm-50|симетричним випадком]]: там на місці визначника стоїть перманент. Одна зміна знака відділяє величину, яку рахують за $O(n^3)$, від $\#P$-складної.

### Лінійна залежність і підпростори (с. 364–365)

> [!thm] Теорема 1 · с. 364 · *Wedge products detect subspaces*
> 1. Вектори $a_1,\dots,a_p$ лінійно залежні $\iff$ $a_1\wedge\dots\wedge a_p=0$.
> 2. Для лінійно незалежних систем: $\langle a_1,\dots,a_p\rangle=\langle b_1,\dots,b_p\rangle$ $\iff$ $a_1\wedge\dots\wedge a_p$ і $b_1\wedge\dots\wedge b_p$ пропорційні.
>
> *Спирається на:* [[#^def-exterior-power|зовнішній степінь]] · [[al.05.01 Subspaces#^thm-1|базис, узгоджений з двома підпросторами]]

^thm-1

> [!proof]- Доведення
> 1. **Залежні:** нехай $a_p=\sum_{i<p}\lambda_ia_i$. Тоді $a_1\wedge\dots\wedge a_p=\sum_{i<p}\lambda_ia_1\wedge\dots\wedge a_{p-1}\wedge a_i=0$ — *у кожному доданку вектор $a_i$ повторюється*.
> 2. **Незалежні:** доповнимо до базису $V$. Тоді $a_1\wedge\dots\wedge a_p$ — один з базисних векторів $\Lambda^p(V)$ — *означення не залежить від базису*, тож не нуль.
> 3. **Рівні підпростори:** $b_j$ — комбінації $a_i$, тож $b_1\wedge\dots\wedge b_p$ — комбінація добутків $a_{i_1}\wedge\dots\wedge a_{i_p}$. Кожен з них — $0$ або $\pm a_1\wedge\dots\wedge a_p$.
> 4. **Різні підпростори:** є базис $V$, у якому $\langle a\rangle=\langle e_1,\dots,e_p\rangle$, $\langle b\rangle=\langle e_{d+1},\dots,e_{d+p}\rangle$, $0<d\le p$ — *базис, узгоджений з обома; $p-d$ — розмірність перетину*. За кроком 3 наші $p$-вектори пропорційні $e_1\wedge\dots\wedge e_p$ і $e_{d+1}\wedge\dots\wedge e_{d+p}$, а це різні базисні вектори. ∎ Тест `test_thm1_dependence_and_subspaces`; Lean для кроку 1: `Atlas.Al0804.wedge_eq_zero`.

^proof-1

Отже, $p$-вимірний підпростір — це точка проєктивного простору $P\Lambda^p(V)$. Множина розкладних $p$-векторів називається **конусом Грассмана**, а її проєктивізація — **многовидом Грассмана** $\operatorname{Gr}_p(V)$; його точки — усі $p$-вимірні підпростори $V$.

> [!prop] Критерій розкладності (наше доповнення) · *Decomposability via the annihilator*
> Для $w\in\Lambda^p(V)$, $w\ne0$, нехай $W=\{x\in V\colon x\wedge w=0\}$. Тоді $\dim W\le p$, і рівність виконується $\iff$ $w$ розкладний; тоді $w=c\,e_1\wedge\dots\wedge e_p$ для базису $W$.
>
> *Спирається на:* [[#^thm-1|теорема 1]]

^prop-annihilator

> [!proof]- Доведення
> 1. **Базис:** доповнимо базис $e_1,\dots,e_k$ простору $W$ до базису $V$; нехай $w=\sum_Iw_Ie_I$, де $e_I=e_{i_1}\wedge\dots\wedge e_{i_p}$ для $I=\{i_1<\dots<i_p\}$.
> 2. **Умова $e_i\wedge w=0$** для $i\le k$ означає $w_I=0$ при всіх $I\not\ni i$ — *$e_i\wedge e_I$ для таких $I$ — різні базисні вектори з точністю до знака*.
> 3. **Отже, ненульові $w_I$ мають $I\supset\{1,\dots,k\}$**, тому $k\le p$. При $k=p$ лишається єдине $I$.
> 4. **Навпаки:** для $w=a_1\wedge\dots\wedge a_p\ne0$ умова $x\wedge w=0$ рівносильна $x\in\langle a_1,\dots,a_p\rangle$ — *теорема 1 1)*. ∎ Тест `test_ex2_and_annihilator_criterion`.

^proof-annihilator

### Координати Плюккера (с. 365–368)

> [!thm] Мінори як координати · с. 366, (63) · *Plücker coordinates*
> Нехай $a_i=\sum_ja_{ij}e_j$, $A=(a_{ij})$ — матриця $p\times n$. Тоді
> $$a_1\wedge\dots\wedge a_p=\sum_{i_1<\dots<i_p}M_{i_1\dots i_p}\,e_{i_1}\wedge\dots\wedge e_{i_p},$$
> де $M_{i_1\dots i_p}$ — мінор зі стовпців $i_1,\dots,i_p$. Ці числа — **плюккерові координати** підпростору $\langle a_1,\dots,a_p\rangle$; вони визначені з точністю до спільного множника $c\ne0$.
>
> *Спирається на:* [[#^thm-1|теорема 1]] · [[al.02.04 Determinants#^def-determinant|визначник]] · [[al.07.06 Projective spaces#^def-1|проєктивний простір]]

^thm-63

> [!proof]- Доведення
> Розкриваємо за полілінійністю: $\sum_{i_1,\dots,i_p}a_{1i_1}\cdots a_{pi_p}\,e_{i_1}\wedge\dots\wedge e_{i_p}$. Доданки з однаковими індексами зникають; у решті впорядковуємо індекси, вносячи $(-1)^s$, $s$ — число інверсій. Коефіцієнт при $e_{i_1}\wedge\dots\wedge e_{i_p}$, $i_1<\dots<i_p$, — сума за перестановками, тобто мінор. ∎ Тест `test_eq63_minors`.

^proof-63

![[al.08.04-shadows.webp]]

Не кожен набір чисел — координати підпростору. Домовимося: числа $\mu_{i_1\dots i_p}$, задані при $i_1<\dots<i_p$, продовжуємо на довільні індекси кососиметрично.

> [!thm] Теорема 2. Співвідношення Плюккера · с. 366–367, (64) · *Plücker relations*
> Числа $\mu_{i_1\dots i_p}$, не всі нульові, — плюккерові координати деякого $p$-вимірного підпростору тоді й лише тоді, коли для всіх $i_1,\dots,i_{p+1},j_1,\dots,j_{p-1}$
> $$\sum_{k=1}^{p+1}(-1)^k\mu_{i_1\dots\hat i_k\dots i_{p+1}}\,\mu_{i_kj_1\dots j_{p-1}}=0.$$
>
> *Спирається на:* [[#^thm-63|плюккерові координати]] · [[al.02.04 Determinants#^thm-laplace|розклад за рядком]]

^thm-2

> [!proof]- Доведення
> **Необхідність.**
> 1. Розкладемо $M_{i_kj_1\dots j_{p-1}}$ за першим стовпцем: $\sum_sa_{si_k}N_s$, де $N_s$ не залежить від $k$. Тож досить довести $\sum_k(-1)^kM_{i_1\dots\hat i_k\dots i_{p+1}}a_{si_k}=0$ (65) для кожного $s$.
> 2. Допишемо до $A$ знизу її ж $s$-й рядок. Ліва частина (65) — з точністю до знака розклад за останнім рядком визначника зі стовпців $i_1,\dots,i_{p+1}$. У ньому два однакові рядки, тож він нульовий.
>
> **Достатність.**
> 3. **Нормування:** перенумеруємо базис і помножимо всі числа на сталу так, щоб $\mu_{1\dots p}=1$. Шукаємо $A=(E\,|\,*)$ з одиничним блоком у перших $p$ стовпцях.
> 4. **Вибір:** для такої матриці $M_{1\dots\hat i\dots pj}=(-1)^{p-i}a_{ij}$ при $j>p$ — *розклад за рядком $i$, де серед узятих стовпців ненульовий лише елемент $a_{ij}$*. Тож кладемо $a_{ij}=(-1)^{p-i}\mu_{1\dots\hat i\dots pj}$. Тепер $\mu_I=M_I$ для всіх $I$, що відрізняються від $\{1,\dots,p\}$ не більш ніж одним елементом.
> 5. **Індукція за числом $m\ge2$ елементів $I$ поза $\{1,\dots,p\}$:** нехай $i_1\notin\{1,\dots,p\}$. Співвідношення (64) для наборів $(i_1,1,\dots,p)$ та $(i_2,\dots,i_p)$, з $\mu_{1\dots p}=1$, дає
> $$\mu_{i_1i_2\dots i_p}=\sum_{k=1}^p(-1)^{k+1}\mu_{i_11\dots\hat k\dots p}\,\mu_{ki_2\dots i_p}.$$
> 6. **Праворуч усе вже відоме:** перший множник відрізняється від $\{1,\dots,p\}$ одним елементом, другий — $m-1$ елементом (або нульовий). Для мінорів $A$ виконано те саме співвідношення — *необхідність*. Тож $\mu_{i_1\dots i_p}=M_{i_1\dots i_p}$. ∎ Тест `test_thm2_plucker_relations`; код: `from_plucker`.

^proof-2

> [!example] Прямі в просторі: $n=4$, $p=2$ · с. 368, (69)
> Лишається одне співвідношення:
> $$\mu_{12}\mu_{34}+\mu_{23}\mu_{14}+\mu_{31}\mu_{24}=0.$$
> Прямі тривимірного проєктивного простору — точки [[al.07.06 Projective spaces#^def-4|квадрики]] в $P^5$ (квадрика Кляйна), її розмірність — $4$. Тест `test_ex1_single_relation`; Lean в обидва боки: `Atlas.Al0804.plucker`, `Atlas.Al0804.plucker_converse`.

^ex-1

![[al.08.04-lines.webp]]

> [!example] Гіперплощини: $p=n-1$ · с. 368
> Кожен $(n-1)$-вектор розкладний. Наше доведення: $x\mapsto x\wedge w$ — лінійне відображення $V\to\Lambda^n(V)$, а $\dim\Lambda^n(V)=1$. Ядро має розмірність принаймні $n-1=p$, тож працює [[#^prop-annihilator|критерій розкладності]]. Зокрема, у тривимірному просторі кожен бівектор — це площина з площею, і тому його можна подати вектором нормалі: звідси векторний добуток.

^ex-2

### Зовнішній степінь оператора (с. 364)

> [!thm] Функторіальність, визначник, слід · с. 364, (62) · *Exterior powers of an operator*
> Для $\mathcal A\in L(V)$ оператор $\Lambda^p\mathcal A$ на $\Lambda^p(V)$ задано умовою $\Lambda^p\mathcal A(x_1\wedge\dots\wedge x_p)=\mathcal Ax_1\wedge\dots\wedge\mathcal Ax_p$. Тоді:
> 1. $\Lambda^p(\mathcal A\mathcal B)=\Lambda^p\mathcal A\cdot\Lambda^p\mathcal B$; матриця $\Lambda^p\mathcal A$ складається з мінорів порядку $p$;
> 2. $\Lambda^n\mathcal A$ — множення на $\det\mathcal A$;
> 3. $\det(\mathcal E+t\mathcal A)=\sum_{p=0}^nt^p\operatorname{tr}\Lambda^p\mathcal A$; зокрема, $\operatorname{tr}\Lambda^2\mathcal A=\frac12\big((\operatorname{tr}\mathcal A)^2-\operatorname{tr}\mathcal A^2\big)$.
>
> *Спирається на:* [[#^prop-1|пропозиція 1]] · [[#^thm-63|мінори]] · [[al.06.01 The matrix of a linear operator#^thm-algebra|визначник оператора]]

^thm-operator

> [!proof]- Доведення
> У книзі є лише означення й формула (62) — як задача 2; пункти 1–3 — наше доповнення.
> 1. **Існування** — *права частина кососиметрична й $p$-лінійна*; рівність 1) перевіряємо на розкладних. Матриця — *(63) для векторів $\mathcal Ae_{i_1},\dots,\mathcal Ae_{i_p}$*.
> 2. **$p=n$:** $\mathcal Ae_1\wedge\dots\wedge\mathcal Ae_n=\det A\cdot e_1\wedge\dots\wedge e_n$ — *(63), мінор один*.
> 3. **Розкриваємо** $(e_1+t\mathcal Ae_1)\wedge\dots\wedge(e_n+t\mathcal Ae_n)$: вибираємо множину $S$ тих $i$, де взято $t\mathcal Ae_i$. Доданок дорівнює $t^{|S|}\det A_S\cdot e_1\wedge\dots\wedge e_n$, де $\det A_S$ — головний мінор. Сума головних мінорів порядку $p$ — це $\operatorname{tr}\Lambda^p\mathcal A$. При $p=2$: $\sum_{i<j}(a_{ii}a_{jj}-a_{ij}a_{ji})$. ∎ Тест `test_problem2_trace_and_powers`; Lean: `Atlas.Al0804.trace_wedge_square`.

^proof-operator

Пункт 2 дає означення визначника **без координат**, а пункт 1 при $p=n$ — теорему $\det\mathcal A\mathcal B=\det\mathcal A\det\mathcal B$ в один рядок (порівняйте з [[al.02.04 Determinants#^thm-product|главою 2]]). При $p<n$ для прямокутних матриць пункт 1 — **формула Коші — Біне**. Її окремий випадок $\det AA^\top=\sum_IM_I^2$ означає, що квадрат $p$-вимірного [[al.05.05 Euclidean space#^thm-4-5|об'єму]] — сума квадратів об'ємів координатних тіней. Тест `test_gram_is_squared_length`.

### Пфаффіан (с. 368–371)

Нехай $n=2m$, $A=(a_{ij})$ — кососиметрична матриця. Їй відповідає бівектор $a=\sum_{i<j}a_{ij}\,e_i\wedge e_j=\frac12\sum_{i,j}a_{ij}\,e_i\wedge e_j$.

> [!def] Пфаффіан · с. 369, (70)–(72) · *Pfaffian*
> $$\operatorname{pf}A=\sum_{(i_1i_2|\dots|i_{n-1}i_n)}\operatorname{sgn}(i_1,\dots,i_n)\,a_{i_1i_2}\cdots a_{i_{n-1}i_n},$$
> де сума — за розбиттями множини $\{1,\dots,n\}$ на пари. Тоді
> $$a^m=\underbrace{a\wedge\dots\wedge a}_m=m!\,(\operatorname{pf}A)\,e_1\wedge\dots\wedge e_n.$$
>
> *Спирається на:* [[#^def-exterior-algebra|алгебра Грассмана]]

^def-pfaffian

> [!proof]- Чому означення коректне і звідки (72)
> 1. **Коректність:** перестановка елементів у парі змінює і $\operatorname{sgn}$, і знак $a_{ij}$; перестановка двох пар — парна перестановка. Тож доданок залежить лише від розбиття.
> 2. **Степінь:** $a^m=\frac1{2^m}\sum_{i_1,\dots,i_n}a_{i_1i_2}\cdots a_{i_{n-1}i_n}\,e_{i_1}\wedge\dots\wedge e_{i_n}$; ненульові доданки — перестановки, і $e_{i_1}\wedge\dots\wedge e_{i_n}=\operatorname{sgn}(i_1,\dots,i_n)\,e_1\wedge\dots\wedge e_n$.
> 3. **Кожне розбиття** з'являється $2^mm!$ разів з однаковим внеском. Ділимо на $2^m$. ∎ Тести `test_eq72_power_of_bivector`, `test_pfaffian_number_of_terms`.

^proof-pfaffian-def

Доданків $(2m-1)!!=1,3,15,105,\dots$ Якщо розставити вершини по колу, знак доданка — парність числа перетинів хорд.

![[al.08.04-pfaffian.svg]]

> [!thm] Теорема 3 · с. 369 · *$\det A=(\operatorname{pf}A)^2$*
> Для кососиметричної матриці $A$ порядку $n=2m$:
> 1. $\operatorname{pf}CAC^\top=\det C\cdot\operatorname{pf}A$ для будь-якої матриці $C$ порядку $n$;
> 2. $(\operatorname{pf}A)^2=\det A$.
>
> *Спирається на:* [[#^def-pfaffian|пфаффіан]] · [[#^thm-operator|визначник через $\Lambda^n$]] · [[al.05.04 Bilinear and quadratic functions#^thm-6|симплектичний базис]] · [[al.02.04 Determinants#^thm-product|визначник добутку]]

^thm-3

> [!proof]- Доведення
> 1. **$\operatorname{char}K=0$:** нехай $\{e_j'\}$ — базис, а $(e_1,\dots,e_n)=(e_1',\dots,e_n')C$, тобто $e_i=\sum_kc_{ki}e_k'$. Матриця $C$ може бути й виродженою: (72) правильна і для залежних $e_i$ — *тоді обидві частини нульові, бо $a$ — бівектор простору розмірності менше $n$*.
> 2. **Той самий бівектор у двох записах:** $a=\frac12\sum_{k,l}a'_{kl}e_k'\wedge e_l'$, $a'_{kl}=\sum_{i,j}c_{ki}a_{ij}c_{lj}$, тобто $A'=CAC^\top$.
> 3. **Рахуємо $a^m$ двічі:** $m!\operatorname{pf}A\cdot e_1\wedge\dots\wedge e_n=m!\operatorname{pf}A'\cdot e_1'\wedge\dots\wedge e_n'$, а $e_1\wedge\dots\wedge e_n=\det C\cdot e_1'\wedge\dots\wedge e_n'$. Скорочуємо $m!$.
> 4. **Довільне поле:** рівність 1) — тотожність між многочленами з **цілими** коефіцієнтами від елементів $A$ і $C$. Вона правильна над $\mathbb Q$, отже, правильна як рівність многочленів, а тоді й над кожним полем. *(Прямо довести не можна: у характеристиці $\le m$ число $m!$ — нуль.)*
> 5. **Частина 2:** $A=CFC^\top$, де $C$ невироджена, $F$ — блоки $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ ($k$ штук) і нулі — *теорема 5.4.6*. Тут $\det F=\operatorname{pf}F$ дорівнює $1$ при $k=m$ і $0$ при $k<m$. Тому $(\operatorname{pf}A)^2=(\det C)^2(\operatorname{pf}F)^2=(\det C)^2\det F=\det A$. ∎ Тест `test_thm3_pfaffian`; Lean при $n=4$: `Atlas.Al0804.det_eq_pf_sq`.

^proof-3

> [!example] Порядок 4 і розкладність бівектора · с. 371, приклад 3
> $\operatorname{pf}A=a_{12}a_{34}+a_{23}a_{14}+a_{31}a_{24}$ — ліва частина (69). Тож бівектор у чотиривимірному просторі розкладний $\iff\operatorname{pf}A=0\iff\det A=0\iff\operatorname{rk}A\le2$ — *ранг кососиметричної матриці парний*. Остання рівносильність правильна при будь-якому $n$: у симплектичному базисі $a=e_1\wedge e_2+\dots+e_{2k-1}\wedge e_{2k}$, і $a\wedge a\ne0$ при $k\ge2$, а для розкладного $a\wedge a=0$. Тест `test_ex3_rank_two`.

^ex-3

> [!verify] с. 360–371, (54)–(72)
> Звірте: (54)–(62), формулювання теорем 1–3, (64), (69)–(72). Описки, які я бачу:
> - с. 364, (60): після $\alpha(x_{i_1},\dots,x_{i_p})$ пропущено $\beta$;
> - с. 366: у тексті після (63) стоїть $M_{i_1\dots i_k}$ замість $M_{i_1\dots i_p}$.

^verify-p360

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $\varphi(x,x)=0$ | $\operatorname{char}K\ne2$ | над $\mathbb F_2$ функція $xy$ кососиметрична, але $\varphi(1,1)=1$ |
| $a\wedge a=0$ | $a$ непарного степеня | $(e_1\wedge e_2+e_3\wedge e_4)^2\ne0$ |
| кожен $p$-вектор розкладний | $p\in\{0,1,n-1,n\}$ | $e_1\wedge e_2+e_3\wedge e_4$ при $n=4$ |
| набір чисел — координати підпростору | (64) | випадкові шість чисел |
| $T^p=ST^p\oplus\Lambda T^p$ | $p=2$ | $p\ge3$: $e_1\otimes e_2\otimes e_2$ |
| $\det A=(\operatorname{pf}A)^2$ | порядок парний | при непарному $\det A=\det(-A^\top)=-\det A=0$ |

## Застосування

### Фізика

> [!app] Ферміони й принцип Паулі
> Якщо стани однієї частинки — вектори $V$, то стани $p$ однакових ферміонів — елементи $\Lambda^p(V)$. Рівність $\varphi\wedge\varphi=0$ — **принцип Паулі**: два ферміони не можуть бути в одному стані. Розкладний елемент $\varphi_1\wedge\dots\wedge\varphi_p$ у координатах — **визначник Слейтера** $\frac1{\sqrt{p!}}\det\varphi_i(x_j)$, основа методу Гартрі — Фока. Загальна хвильова функція — **сума** таких добутків, і саме нерозкладність робить квантову хімію складною. Нейромережеві анзаци (*FermiNet*) вчать узагальнені визначники Слейтера.

![[al.08.04-fermions.svg]]

> [!app] Момент імпульсу
> Момент — бівектор $r\wedge p$: площина обертання разом з величиною. Стрілку вздовж осі замість нього можна намалювати лише при $n=3$, де $\dim\Lambda^2=3$. На площині це одне число, у чотиривимірному просторі-часі — шість: три звичайні моменти і три, пов'язані з рухом центра мас.

> [!app] Електромагнітне поле
> Вектори $\mathbf E$ і $\mathbf B$ разом — шість координат **одного** кососиметричного тензора $F$ у просторі-часі. Якщо $F_{0i}=E_i$, $F_{23}=B_1$, $F_{31}=B_2$, $F_{12}=B_3$, то $\operatorname{pf}F=\mathbf E\cdot\mathbf B$ і $\det F=(\mathbf E\cdot\mathbf B)^2$. За теоремою 3 при переході до іншої системи відліку ($\det C=1$) число $\mathbf E\cdot\mathbf B$ не змінюється. Якщо воно нульове, як у світловій хвилі, то $F$ розкладний. Тест `test_app_electromagnetic_pfaffian`.

> [!app] Статистична фізика
> Кількість способів укрити ґратку димерами — пфаффіан, див. [[#^task-dominoes|задачу 2]]. До такого ж пфаффіана зводиться статистична сума двовимірної моделі Ізінга без зовнішнього поля.

### ML і Scientific ML

> [!app] Детермінантний відбір (DPP)
> Щоб вибрати різноманітний набір товарів, документів чи точок експерименту, беруть $P(S)\propto\det L_S$, де $L$ — матриця схожості. Це квадрат об'єму, натягнутого на вектори ознак. Нормування $\sum_S\det L_S=\det(E+L)$ — пункт 3 [[#^thm-operator|теореми про оператор]]; без нього довелося б сумувати $2^n$ доданків. Див. [[#^task-dpp|задачу 4]].

![[al.08.04-dpp.svg]]

> [!app] Промені в комп'ютерному зорі
> Промінь камери задають шістьма числами $(d,\,o\times d)$ — це плюккерові координати прямої. Вони не залежать від того, яку точку $o$ на промені взято. Тому *Plücker embeddings* подають на вхід моделям, що синтезують нові ракурси.

> [!app] Показники Ляпунова
> Суму $p$ найбільших показників вимірюють за ростом $p$-вимірного об'єму $|\Lambda^pD\,(x_1\wedge\dots\wedge x_p)|$, де $D$ — похідна потоку. Самі вектори швидко стають майже паралельними, а об'єм через QR-розклад рахується стійко. Див. похибки прогнозів у [[an.05.02 Existence and uniqueness theorems#^task-error|§05.02 аналізу]].

### CS

> [!app] Паросполучення
> Візьмемо граф і кососиметричну матрицю з незалежними змінними на ребрах (**матриця Татта**). Її пфаффіан — ненульовий многочлен тоді й лише тоді, коли є досконале паросполучення. Підставляємо випадкові числа за великим модулем і рахуємо визначник — імовірнісний алгоритм за $O(n^3)$, що добре паралелиться. Підрахувати ж кількість паросполучень у довільному графі — $\#P$-складно; для плоских графів це можливо.

## Термінологія

| uk | en | ru (Вінберг) |
|---|---|---|
| алгебра Грассмана, зовнішня алгебра | Grassmann algebra, exterior algebra | алгебра Грассмана, внешняя алгебра |
| кососиметричний | skew-symmetric, alternating | кососимметрический |
| зовнішній степінь | exterior power | внешняя степень |
| полівектор, бівектор, тривектор | multivector, bivector, trivector | поливектор, бивектор, тривектор |
| розкладний | decomposable, simple | разложимый |
| суперкомутативна алгебра | supercommutative algebra | суперкоммутативная алгебра |
| альтернування | alternation, antisymmetrization | альтернирование |
| зовнішнє множення | exterior (wedge) product | внешнее умножение |
| многовид Грассмана, грассманіан | Grassmannian | грассманово многообразие |
| плюккерові координати | Plücker coordinates | плюккеровы координаты |
| пфаффіан | Pfaffian | пфаффиан |

> [!verify] Термінологія
> Російські терміни — зі скану с. 360–371. «Формула Коші — Біне», «грассманіан», «квадрика Кляйна» — загальновживані; у Вінберга на цих сторінках їх немає.

^verify-terms

## Код і тести

- `src/mathkit/core/grassmann.py`:
  - алгебра: `wedge`, `basis`, `sign`, `alternate`, `wedge_forms`, `interior`;
  - підпростори: `plucker`, `plucker_defects`, `from_plucker`, `annihilator`;
  - оператори й пфаффіан: `exterior_power`, `pfaffian_sum`, `pfaffian`, `matchings`;
  - застосування: `kasteleyn`, `dpp_sample`.
- Тести: `tests/theorems/test_al_08_04_grassmann_algebra.py` (26); вибірку з `dpp_sample` звірено з мінорами в `test_dpp_sampler_matches_minors`.
- Рисунки: `src/mathkit/figures/algebra/al_08_grassmann.py` (8, з них 3 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch08/GrassmannAlgebra.lean`
> - $x\wedge x=0$, $x\wedge y=-y\wedge x$: `Atlas.Al0804.wedge_self`, `Atlas.Al0804.wedge_swap`; розмірність: `Atlas.Al0804.dim_power`;
> - теорема 1 (залежні $\Rightarrow0$): `Atlas.Al0804.wedge_eq_zero`;
> - (69) в обидва боки: `Atlas.Al0804.plucker`, `Atlas.Al0804.plucker_converse`;
> - $\det=\operatorname{pf}^2$ при $n=4$: `Atlas.Al0804.det_eq_pf_sq`; (62): `Atlas.Al0804.trace_wedge_square`.

## Вправи

**1 (задача 1 Вінберга, с. 363).** Доведіть, що $T^2(V)=ST^2(V)\oplus\Lambda T^2(V)$, але при $\dim V>1$, $p>2$ маємо $T^p(V)\ne ST^p(V)+\Lambda T^p(V)$.

> [!solution]-
> При $p=2$: $T=\operatorname{Sym}T+\operatorname{Alt}T$, а в перетині $T^\sigma=T=-T$ для транспозиції, тож $T=0$. При $p\ge3$ візьмемо цикл $\sigma=(1\,2\,3)$. Він парний, тому $T^\sigma=T$ і для симетричних, і для кососиметричних $T$, а отже, для всіх елементів суми. Але тензор $e_1\otimes e_2\otimes e_2\otimes\dots\otimes e_2$ цикл змінює. ∎ Тест `test_problem1_decomposition`.

**2 (задача 2 Вінберга, с. 364).** Доведіть (62).

> [!solution]-
> Пункт 3 [[#^thm-operator|теореми про оператор]]: $\sum_{i<j}(a_{ii}a_{jj}-a_{ij}a_{ji})=\frac12\sum_{i,j}(a_{ii}a_{jj}-a_{ij}a_{ji})$ — *при $i=j$ доданок нульовий*. Перша сума — $(\operatorname{tr}\mathcal A)^2$, друга — $\operatorname{tr}\mathcal A^2$. Разом із [[al.08.03 The symmetric algebra#^thm-53|(53)]]: $\operatorname{tr}S^2\mathcal A+\operatorname{tr}\Lambda^2\mathcal A=(\operatorname{tr}\mathcal A)^2$ — слід на $T^2(V)$. ∎

**3 (задача 3 Вінберга, с. 368).** Доведіть, що при $p\le q$ формула
$$\varphi(x_1\wedge\dots\wedge x_p,\ \alpha_1\wedge\dots\wedge\alpha_q)=\sum_{i_1,\dots,i_p}\operatorname{sgn}(i_1,\dots,i_p,j_1,\dots,j_{q-p})\,\alpha_{i_1}(x_1)\cdots\alpha_{i_p}(x_p)\,\alpha_{j_1}\wedge\dots\wedge\alpha_{j_{q-p}}$$
коректно задає білінійне відображення $\Lambda^p(V)\times\Lambda^q(V^*)\to\Lambda^{q-p}(V^*)$.

> [!solution]-
> 1. Порядок $j_1,\dots,j_{q-p}$ неважливий: при транспозиції змінюють знак і $\operatorname{sgn}$, і добуток $\alpha_{j_1}\wedge\dots$
> 2. Права частина лінійна за кожним $x_r$ і за кожним $\alpha_s$. Перестановка $x_r$ і $x_{r'}$ рівносильна перестановці $i_r$ та $i_{r'}$, тобто змінює знак.
> 3. Перестановка $\alpha_s$ і $\alpha_{s'}$: перейменуємо індекси $s\leftrightarrow s'$ у сумі. Кожен $\operatorname{sgn}$ змінить знак, решта збіжиться.
> 4. Отже, вираз кососиметричний за кожною групою; двічі застосовуємо [[#^prop-1|пропозицію 1]]. ∎ Тест `test_problem3_4_interior_product`.

**4 (задача 4 Вінберга, с. 368).** Нехай $0\ne\delta\in\Lambda^n(V^*)$. Доведіть, що $u\mapsto\varphi(u,\delta)$ — ізоморфізм $\Lambda^p(V)\to\Lambda^{n-p}(V^*)$, який переводить розкладні елементи в розкладні. Виведіть, що кожен $(n-1)$-вектор розкладний.

> [!solution]-
> 1. **Базис:** нехай $\{\varepsilon_i\}$ спряжений до $\{e_i\}$, $\delta=c\,\varepsilon_1\wedge\dots\wedge\varepsilon_n$ — *$\dim\Lambda^n=1$*. У сумі для $u=e_I$ виживає один доданок: $\varphi(e_I,\delta)=\pm c\,\varepsilon_{\bar I}$, де $\bar I$ — доповнення. Базис переходить у базис з точністю до ненульових множників.
> 2. **Розкладні:** $u=x_1\wedge\dots\wedge x_p\ne0$; беремо базис з $e_i=x_i$ при $i\le p$. Тоді образ — $\pm c\,\varepsilon_{p+1}\wedge\dots\wedge\varepsilon_n$. Геометрично: підпростір $U$ переходить у свій [[al.05.03 The dual space#^def-annihilator|анулятор]] $U^0$.
> 3. **$p=n-1$:** образи лежать у $\Lambda^1(V^*)=V^*$. Для $0\ne\xi\in V^*$ виберемо базис $V$ так, щоб $\varepsilon_n=\xi$ — *[[al.05.03 The dual space#^cor-1|кожен базис $V^*$ спряжений до базису $V$]]*. Тоді $\xi$ — образ розкладного $\pm c^{-1}e_1\wedge\dots\wedge e_{n-1}$. Відображення взаємно однозначне, тож інших $(n-1)$-векторів немає. ∎

## Задачі

### Задача 1. Чи перетинаються прямі?

Пряма $\ell$ проходить через $(0,0,0)$ і $(1,1,0)$, пряма $m$ — через $(1,0,t)$ і $(0,1,1)$. При якому $t$ вони перетинаються? Виразіть відстань між прямими через зовнішній добуток і обчисліть її при $t=0$.

> [!solution]- Розв'язок
> 1. **Однорідні координати:** точці $a\in\mathbb R^3$ відповідає $\hat a=(1,a)\in\mathbb R^4$, прямій — двовимірний підпростір $\langle\hat a,\hat b\rangle$, тобто бівектор $\hat a\wedge\hat b$.
> 2. **Критерій:** підпростори $\langle\hat a,\hat b\rangle$ і $\langle\hat c,\hat d\rangle$ мають ненульовий спільний вектор $\iff$ $\hat a\wedge\hat b\wedge\hat c\wedge\hat d=0$ — *теорема 1 1)*. Спільний вектор — точка перетину або, якщо перша координата нульова, спільний напрямок.
> 3. **Обчислюємо:**
> $$\begin{vmatrix}1&0&0&0\\1&1&1&0\\1&1&0&t\\1&0&1&1\end{vmatrix}=\begin{vmatrix}1&1&0\\1&0&t\\0&1&1\end{vmatrix}=-t-1.$$
> 4. **Перетин при $t=-1$**, у точці $(\frac12,\frac12,0)$; напрямки $(1,1,0)$ і $(-1,1,2)$ не паралельні.
> 5. **Відстань:** віднявши перший рядок від решти, бачимо, що визначник — мішаний добуток векторів $b-a$, $c-a$, $d-a$, тобто за модулем $|(c-a,\,u\times v)|$, $u=b-a$, $v=d-c$. Ділимо на площу основи: $\rho=\dfrac{|\hat a\wedge\hat b\wedge\hat c\wedge\hat d|}{|u\times v|}$.
> 6. **При $t=0$:** $u\times v=(1,1,0)\times(-1,1,1)=(1,-1,2)$, тож $\rho=\frac1{\sqrt6}$.
>
> **Відповідь:** $t=-1$; $\rho=\frac1{\sqrt6}\approx0{,}408$. Тест `test_task_lines`.

^task-lines

### Задача 2. Скількома способами вкрити шахівницю доміно?

Вершини графа — клітинки дошки $r\times s$ ($rs$ парне), ребра з'єднують сусідні. Зорієнтуємо горизонтальні ребра праворуч, а вертикальні — вниз у непарних стовпцях і вгору в парних. Нехай $k_{ij}=1$, якщо ребро веде від $i$ до $j$, $-1$, якщо навпаки, і $0$, якщо ребра немає. Доведіть, що кількість покриттів доміно дорівнює $|\operatorname{pf}K|$, і обчисліть її для дошки $2\times3$.

> [!solution]- Розв'язок
> 1. **Доданки:** ненульовий доданок $\operatorname{pf}K$ — розбиття клітинок на пари сусідніх, тобто покриття; він дорівнює $\pm1$. Треба довести, що знаки однакові.
> 2. **Два покриття $P$, $Q$ разом** утворюють спільні ребра й цикли парної довжини, де ребра $P$ і $Q$ чергуються. На циклі $v_1v_2\dots v_{2k}$ візьмемо пари $(v_1v_2)(v_3v_4)\dots$ і $(v_2v_3)\dots(v_{2k}v_1)$. Порядки вершин відрізняються циклічним зсувом $2k$ елементів — непарною перестановкою. Тому відношення доданків — добуток за циклами чисел
> $$-k_{v_1v_2}k_{v_2v_3}\cdots k_{v_{2k}v_1}=-(-1)^{\text{число ребер проти обходу}}.$$
> Отже, досить, щоб на кожному циклі була **непарна** кількість ребер за годинниковою стрілкою (довжина парна, тож і проти — непарна).
> 3. **Одна клітинка ґратки:** з горизонтальних ребер за стрілкою йде рівно одне (верхнє); вертикальні протилежні, тож обидва за стрілкою або обидва проти. Разом $1$ або $3$ — непарно.
> 4. **Довільний цикл $C$:** нехай усередині $F$ клітинок ґратки, $E$ внутрішніх ребер, $v$ внутрішніх вершин, а $c$ — кількість ребер $C$ за стрілкою. Сума за клітинками чисел ребер за стрілкою $\equiv F$. Водночас вона дорівнює $c+E$ — *внутрішнє ребро йде за стрілкою рівно для однієї з двох своїх клітинок*. Формула Ейлера: $v-E+F=1$. Тому $c\equiv F-E=1-v\pmod2$.
> 5. **$v$ парне:** ребра $P$ не перетинають $C$, а вершини $C$ спаровані між собою, тож внутрішні вершини теж спаровані між собою. Отже, $c$ непарне.
> 6. **Дошка $2\times3$:** нумеруємо $1,2,3$ — верхній рядок, $4,5,6$ — нижній. $k_{12}=k_{23}=k_{45}=k_{56}=1$, $k_{14}=k_{36}=1$, $k_{25}=-1$. Доданки: $(14)(25)(36)$ — знак перестановки $-1$, добуток $-1$; $(12)(36)(45)$ — $+1$; $(14)(23)(56)$ — $+1$. Разом $3$.
>
> **Відповідь:** $3$. Для дошок $2\times n$ виходять числа Фібоначчі, для $4\times4$ — $36$, для $8\times8$ — $12\,988\,816$ (Кастелейн; Темперлі й Фішер, 1961). Без вибору знаків не працює: якщо всі ребра $2\times2$ зорієнтувати праворуч і вниз, два доданки скоротяться. Тест `test_task_dominoes`.
>
> ![[al.08.04-task-dominoes.svg]]

^task-dominoes

### Задача 3. Лема Картана

Вектори $x_1,\dots,x_p$ лінійно незалежні, і $\sum_{i=1}^px_i\wedge y_i=0$. Доведіть, що $y_i=\sum_jc_{ij}x_j$ з **симетричною** матрицею $(c_{ij})$.

> [!solution]- Розв'язок
> 1. **$y_i\in\langle x_1,\dots,x_p\rangle$:** помножимо рівність на $x_1\wedge\dots\wedge\hat x_i\wedge\dots\wedge x_p$. Усі доданки, крім $i$-го, містять повторений множник. Лишається $\pm x_1\wedge\dots\wedge x_p\wedge y_i=0$, тобто ці вектори залежні — *теорема 1 1)*. Самі $x_j$ незалежні, тож $y_i$ — їхня комбінація.
> 2. **Симетричність:** підставляємо: $\sum_{i,j}c_{ij}\,x_i\wedge x_j=\sum_{i<j}(c_{ij}-c_{ji})\,x_i\wedge x_j=0$. Вектори $x_i\wedge x_j$, $i<j$, лінійно незалежні — *частина базису $\Lambda^2$*.
>
> **Відповідь:** $c_{ij}=c_{ji}$; обернене теж правильне. Лема — робочий інструмент диференціальної геометрії: з неї випливає симетричність другої квадратичної форми поверхні. Тест `test_task_cartan_lemma`.

^task-cartan

### Задача 4. Рекомендації без повторів

Є три товари; матриця схожості $L=\begin{pmatrix}1&0{,}9&0\\0{,}9&1&0\\0&0&1\end{pmatrix}$. Набір $S$ показують з імовірністю $P(S)=\det L_S/Z$, де $\det L_\varnothing=1$. Знайдіть $Z$, імовірності пар $\{1,2\}$ та $\{1,3\}$ і середній розмір набору.

> [!solution]- Розв'язок
> 1. **Нормування:** $Z=\sum_S\det L_S=\sum_p\operatorname{tr}\Lambda^pL=\det(E+L)$ — *[[#^thm-operator|теорема про оператор, 3)]] при $t=1$*. Тут $Z=(4-0{,}81)\cdot2=6{,}38$.
> 2. **Пари:** $P(\{1,2\})=\frac{1-0{,}81}{6{,}38}\approx0{,}030$; $P(\{1,3\})=\frac1{6{,}38}\approx0{,}157$. Дві схожі речі показують разом у п'ять разів рідше.
> 3. **Середній розмір:** $\sum_St^{|S|}\det L_S=\det(E+tL)=\prod(1+t\lambda_i)$. Логарифмічна похідна при $t=1$ дає $\mathbb E|S|=\sum\frac{\lambda_i}{1+\lambda_i}$.
> 4. **Власні числа:** $1{,}9;\ 0{,}1;\ 1$. Маємо $0{,}655+0{,}091+0{,}5=1{,}246$.
>
> **Відповідь:** $Z=6{,}38$; $0{,}030$ і $0{,}157$; $\approx1{,}25$. Тест `test_task_dpp`.

^task-dpp

### Задача 5. Ферміони уникають один одного

Дві частинки в ящику $[0,1]$ займають стани $\varphi_k(x)=\sqrt2\sin\pi kx$, $k=1,2$. Обчисліть $\langle(x_1-x_2)^2\rangle$, якщо частинки а) різні: $\psi=\varphi_1(x_1)\varphi_2(x_2)$; б) ферміони: $\psi=\frac1{\sqrt2}\big(\varphi_1(x_1)\varphi_2(x_2)-\varphi_2(x_1)\varphi_1(x_2)\big)$; в) бозони (знак «плюс»).

> [!solution]- Розв'язок
> 1. **Різні:** $\langle x^2\rangle_1+\langle x^2\rangle_2-2\langle x\rangle_1\langle x\rangle_2$. Тут $\langle x\rangle_k=\frac12$ — *симетрія*, $\langle x^2\rangle_k=\frac13-\frac1{2\pi^2k^2}$ — *інтегрування частинами*. Разом $\frac23-\frac1{2\pi^2}\cdot\frac54-\frac12=\frac16-\frac5{8\pi^2}\approx0{,}1033$.
> 2. **Обмінний доданок:** $|\psi|^2$ для б), в) відрізняється від симетризованого а) на $\mp\varphi_1(x_1)\varphi_2(x_1)\varphi_1(x_2)\varphi_2(x_2)$. Члени $x_1^2$, $x_2^2$ дають нуль — *$\varphi_1\perp\varphi_2$*, а член $-2x_1x_2$ — внесок $\pm2d^2$, де $d=\int_0^1x\varphi_1\varphi_2dx$.
> 3. **Інтеграл:** $2\sin\pi x\sin2\pi x=\cos\pi x-\cos3\pi x$ і $\int_0^1x\cos m\pi x\,dx=-\frac2{m^2\pi^2}$ при непарному $m$. Тож $d=-\frac2{\pi^2}\big(1-\frac19\big)=-\frac{16}{9\pi^2}$, $2d^2=\frac{512}{81\pi^4}\approx0{,}0649$.
>
> **Відповідь:** а) $\approx0{,}103$; б) $\approx0{,}168$; в) $\approx0{,}038$. Жодної сили між частинками немає: відштовхування ферміонів — наслідок самого лише знака в $\Lambda^2$. Тест `test_task_two_fermions`.

^task-fermions

## Перевірка

- [ ] Формули зі скану й дві описки: [[#^verify-p360|с. 360–371]], [[#^verify-terms|термінологія]].
- [ ] Доведення з книги: [[#^proof-prop-2|пропозиція 2]], [[#^proof-1|теорема 1]], [[#^proof-2|теорема 2]], [[#^proof-3|теорема 3]].
- [ ] Наші доповнення: [[#^proof-annihilator|критерій розкладності]], [[#^proof-operator|функторіальність і $\det(\mathcal E+t\mathcal A)$]], [[#^ex-2|гіперплощини]], [[#^ex-3|ранг бівектора при довільному $n$]].
- [ ] Вправи 1–4 (задачі Вінберга), задачі 1–5 (наші).

## Відкриті питання

- #q Співвідношення (64) багато, а розмірність $\operatorname{Gr}_p(V)$ — $p(n-p)$. Які з них зайві й чи породжують вони всі многочлени, що зникають на многовиді Грассмана?
- #q Перевірка «чи $w$ — сума $k$ розкладних» для бівекторів — це ранг. А для тривекторів? Чи так само складно, як тензорний ранг у [[al.08.01 Tensor product of vector spaces|§08.01]]?
