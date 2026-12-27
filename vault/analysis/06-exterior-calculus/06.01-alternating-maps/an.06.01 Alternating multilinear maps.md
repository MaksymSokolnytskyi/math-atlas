---
type: section
node: an.06.01
src: "schwartz-2 с. 78–97"
created: 2026-12-27
tags: [section]
---

# §06.01 Мультилінійні альтернуючі відображення

*Alternating multilinear maps* · VI. Зовнішнє диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.05.04 Linear equations with constant coefficients|§05.04]]

Джерело: Шварц, «Анализ», т. 2, гл. VI §1, с. 78–97. Сторінки: `uv run mathkit pages schwartz-2 78 97`.

> [!en] In a nutshell
> An exterior $p$-form is a measuring device: feed it $p$ vectors, it returns a number that depends only on the oriented $p$-dimensional parallelepiped they span.
> - **Alternating = antisymmetric** for multilinear maps: swapping two arguments flips the sign; two equal arguments give $0$.
> - **Coordinates.** Every $p$-form on $\mathbb K^N$ is $\sum_{j_1<\dots<j_p}a_J\,\xi_{j_1}\wedge\dots\wedge\xi_{j_p}$, so $\dim\Lambda^pE'=\binom Np$. For $p=N$ there is one form up to scale: the determinant.
> - **Wedge product.** $(u_1\wedge\dots\wedge u_p)(X_1,\dots,X_p)=\det u_i(X_j)$. It is associative and graded-commutative: $u\wedge v=(-1)^{pq}v\wedge u$.
> - **Independence test.** $u_1\wedge\dots\wedge u_p\ne0$ iff the linear forms are independent.
> - **Why physicists care.** The electromagnetic field is one 2-form; phase space carries a 2-form; thermodynamics is wedge products on a plane.

## Навіщо цей розділ

У главі VI Шварц будує мову, якою сучасна фізика записує свої закони: **диференціальні форми**. Рівняння Максвелла в ній — два короткі рядки, а формули Гріна, Стокса й Остроградського — одна.

Диференціальна форма — це правило, що в кожній точці простору дає *алгебраїчну* форму. Тому починаємо з однієї точки, тобто з одного векторного простору. Питання цього параграфа: які функції кількох векторів природно вважати «площею», «об'ємом», «потоком»? Дві вимоги очевидні: лінійність за кожним вектором і нуль, коли паралелепіпед сплющений. Виявляється, що цього досить, і всі такі функції будуються з визначників.

Алгебраїчну сторону ми вже пройшли в [[al.08.04 The Grassmann algebra|§08.04 Вінберга]]. Тут інша точка зору: там $\Lambda^p(V)$ складалася з **векторів-площадок**, тут — з **функцій, що їх вимірюють**. Повтори нижче замінено посиланнями.

## Розбір

### Сигнатура перестановки (с. 78–80)

> [!thm] Теорема 1 · с. 78–79, (VI, 1; 1)–(VI, 1; 6) · *Signature*
> Існує єдине відображення $\varepsilon:\mathfrak S\to\{1,-1\}$ групи перестановок скінченної множини з властивостями: $\varepsilon_{\sigma\tau}=\varepsilon_\sigma\varepsilon_\tau$; $\varepsilon_I=1$; $\varepsilon_\sigma=-1$ для транспозиції.
>
> *Спирається на:* [[al.04.06 Homomorphisms#^thm-sign|знак — гомоморфізм]] · [[al.02.04 Determinants#^prop-transposition|транспозиція змінює парність]]

^thm-1

> [!proof]- Доведення (спосіб Шварца)
> 1. **Єдиність:** кожна перестановка — добуток транспозицій — *тож значення вимушені*.
> 2. **Існування:** для $\{1,\dots,N\}$ і $P=\prod_{i<j}(j-i)$ покладемо $\sigma(P)=\prod_{i<j}(\sigma(j)-\sigma(i))$. Множники ті самі з точністю до знака, тож $\sigma(P)=\varepsilon_\sigma P$, $\varepsilon_\sigma=(-1)^{\nu(\sigma)}$, де $\nu$ — кількість інверсій.
> 3. **Загальніше:** $\prod_{i<j}(f(\sigma_j)-f(\sigma_i))=\varepsilon_\sigma\prod_{i<j}(f(j)-f(i))$ для **будь-якої** функції $f$ — *змін знака стільки ж*.
> 4. **Мультиплікативність:** беремо $f=\sigma$ і перестановку $\tau$: $\varepsilon_{\sigma\tau}P=\varepsilon_\tau\,\sigma(P)=\varepsilon_\tau\varepsilon_\sigma P$.
> 5. **Транспозиція** $\alpha<\beta$: інверсії $(\alpha,k)$ і $(k,\beta)$ для $\alpha<k<\beta$ ідуть парами, плюс одна $(\alpha,\beta)$. Разом непарне число. ∎ Тест `test_thm1_signature`; Lean: `Atlas.An0601.sign_mul`, `Atlas.An0601.sign_swap`.

^proof-1

### Симетричні й антисиметричні відображення (с. 80–83)

> [!def] Дія перестановки, (анти)симетричність · с. 80, (VI, 1; 7)–(VI, 1; 10) · *Symmetric, antisymmetric*
> Для $f:E^N\to F$ покладемо $(\sigma f)(x_1,\dots,x_N)=f(x_{\sigma_1},\dots,x_{\sigma_N})$; тоді $\sigma(\tau f)=(\sigma\tau)f$. Відображення **симетричне**, якщо $\sigma f=f$, і **антисиметричне** ($F$ — векторний простір), якщо $\sigma f=\varepsilon_\sigma f$ для всіх $\sigma$. Досить перевіряти транспозиції.
>
> *Спирається на:* [[#^thm-1|теорема 1]]

^def-antisymmetric

> [!thm] Теорема 2 · с. 81, (VI, 1; 11)–(VI, 1; 16) · *Antisymmetrisation*
> Нехай $Sf=\sum_\sigma\sigma f$, $Af=\sum_\sigma\varepsilon_\sigma\,\sigma f$. Відображення (анти)симетричне тоді й лише тоді, коли воно є (анти)симетризацією якогось відображення. Якщо $f$ антисиметричне, то $Af=N!\,f$.
>
> *Спирається на:* [[#^def-antisymmetric|означення]]

^thm-2

> [!proof]- Доведення
> 1. **$f$ антисиметричне ⇒** кожен з $N!$ доданків $\varepsilon_\sigma\sigma f=\varepsilon_\sigma^2f=f$. Отже, $f=A\big(\frac1{N!}f\big)$.
> 2. **$Af$ завжди антисиметричне:** $\tau(Af)=\sum_\sigma\varepsilon_\sigma(\tau\sigma)f=\varepsilon_\tau\sum_\sigma\varepsilon_{\tau\sigma}(\tau\sigma)f=\varepsilon_\tau Af$ — *$\tau\sigma$ пробігає групу рівно раз*. ∎ Тест `test_thm2_symmetrization` ($f$ нелінійна).

^proof-2

> [!def] Альтернуюче відображення; зовнішня форма · с. 82–83 · *Alternating map; exterior form*
> $f:E^N\to F$ **альтернуюче**, якщо $f(x_1,\dots,x_N)=0$, щойно два аргументи збігаються. **Зовнішня $p$-форма** на $\vec E$ зі значеннями у $\vec F$ — $p$-лінійне антисиметричне відображення $\vec E^p\to\vec F$. Неперервні такі форми складають простір $A\mathcal L_p(\vec E^p;\vec F)$; для $\vec F=\mathbb K$ пишуть $\Lambda^p\vec E'$, а елементи звуть **$p$-ковекторами**. За домовленістю $\Lambda^0\vec E'=\mathbb K$, а $\Lambda^1\vec E'=\vec E'$.
>
> *Спирається на:* [[#^def-antisymmetric|антисиметричність]] · [[al.08.04 The Grassmann algebra#^def-skew|кососиметричне відображення у Вінберга]]

^def-form

> [!thm] Теорема 3 · с. 82–83, (VI, 1; 17)–(VI, 1; 20) · *Antisymmetric ⇔ alternating*
> Мультилінійне відображення векторних просторів над $\mathbb R$ або $\mathbb C$ антисиметричне тоді й лише тоді, коли воно альтернуюче.
>
> *Спирається на:* [[#^def-form|означення]]

^thm-3

> [!proof]- Доведення
> 1. **⇒** (лінійність не потрібна): якщо $x_i=x_j$, перестановка цих аргументів нічого не міняє, але змінює знак. Отже, $f=-f$ і $f=0$.
> 2. **⇐** Ставимо $X_i+X_j$ на обидва місця: $0=f(\dots X_i\dots X_i\dots)+f(\dots X_i\dots X_j\dots)+f(\dots X_j\dots X_i\dots)+f(\dots X_j\dots X_j\dots)$ — *мультилінійність*. Крайні доданки нульові, тож середні протилежні. ∎ Тест `test_thm3_alternating`; Lean: `Atlas.An0601.antisymmetric`.

^proof-3

> [!counterex] Навіщо тут лінійність
> $g(x,y)=(x-y)^2$ альтернуюче: $g(x,x)=0$. Але $g(x,y)=g(y,x)$ — воно симетричне, а не антисиметричне.

^ex-nonlinear

**Як це уявляти.** 1-форма $u$ — стос паралельних площин $u=\text{const}$: число $u(X)$ каже, скільки площин перетнув вектор. 2-форма $u\wedge v$ — два стоси, що нарізають простір на трубки: $(u\wedge v)(X,Y)$ — скільки трубок проходить крізь паралелограм.

![[an.06.01-one-form.webp]]

### Координати форм (с. 83–87)

> [!thm] Теорема 4 · с. 83–84, (VI, 1; 21)–(VI, 1; 22) · *The determinant as an antisymmetrisation*
> У базисі $e_1,\dots,e_N$ антисиметризація форми $(X_1,\dots,X_N)\mapsto X_{1,1}X_{2,2}\cdots X_{N,N}$ — визначник $\det(X_{i,j})$.
>
> *Спирається на:* [[#^thm-2|теорема 2]] · [[al.02.04 Determinants#^def-determinant|визначник]]

^thm-4

Це означення визначника, прочитане по-новому: $\sum_\sigma\varepsilon_\sigma X_{\sigma_1,1}\cdots X_{\sigma_N,N}$. Тест `test_thm4_determinant`.

> [!thm] Теорема 5 · с. 84–86, (VI, 1; 23)–(VI, 1; 26) · *Coordinates of a $p$-form*
> Нехай $\dim\vec E=N$. Відображення $\vec u:\vec E^p\to\vec F$ $p$-лінійне й антисиметричне тоді й лише тоді, коли
> $$\vec u(X_1,\dots,X_p)=\sum_{j_1<\dots<j_p}\vec a_{j_1\dots j_p}\,\Delta_{j_1\dots j_p}(X_1,\dots,X_p),\qquad\Delta_{j_1\dots j_p}=\det(X_{k,j_l}).$$
> Коефіцієнти єдині: $\vec a_{j_1\dots j_p}=\vec u(e_{j_1},\dots,e_{j_p})$. Для нормованих просторів відповідність $\vec u\leftrightarrow(\vec a_J)$ — лінійний гомеоморфізм $A\mathcal L_p(\vec E^p;\vec F)$ і $\vec F^{\binom Np}$.
>
> *Спирається на:* [[#^thm-3|теорема 3]] · [[#^thm-4|теорема 4]]

^thm-5

> [!proof]- Доведення
> 1. **Розкладаємо кожен вектор за базисом:** $\vec u(X_1,\dots,X_p)=\sum X_{1,j_1'}\cdots X_{p,j_p'}\,\vec u(e_{j_1'},\dots,e_{j_p'})$ за всіма наборами — *мультилінійність*.
> 2. **Набори з повторами зникають** — *альтернування*.
> 3. **Групуємо решту** за множиною індексів $j_1<\dots<j_p$: $\sum_{\tau\in\mathfrak S_p}\varepsilon_\tau X_{1,j_{\tau_1}}\cdots X_{p,j_{\tau_p}}\,\vec u(e_{j_1},\dots,e_{j_p})$ — *антисиметричність*. Сума — визначник.
> 4. **Єдиність:** $\Delta_J(e_{k_1},\dots,e_{k_p})=\delta_{JK}$ для зростаючих наборів.
> 5. **Неперервність:** $\|\vec u\|\le\text{const}\sum\|\vec a_J\|$ і $\|\vec a_J\|\le\|e_{j_1}\|\cdots\|e_{j_p}\|\,\|\vec u\|$. ∎ Тест `test_thm5_coordinates`.

^proof-5

> [!thm] Наслідки 1–3 · с. 87 · *Dimensions*
> 1. Якщо $p>N$, кожна $p$-форма нульова.
> 2. Кожна $N$-форма — визначник, помножений на сталий вектор. Визначник — єдина $N$-форма, що дорівнює $1$ на базисі.
> 3. $\dim\Lambda^p\vec E'=\binom Np$.
>
> *Спирається на:* [[#^thm-5|теорема 5]]

^cor-5

Наслідок 2 — найкоротше пояснення, **чому об'єм — це визначник**: полілінійна функція, нульова на сплющених паралелепіпедах, одна з точністю до масштабу. Тест `test_cor_dimensions`; Lean: `Atlas.An0601.top_form`, `Atlas.An0601.vanishes_on_dependent`.

> [!verify] с. 78–87, (VI, 1; 1)–(VI, 1; 26)
> Описка: с. 87, наслідок 1 — «при $p>n$», має бути $p>N$.

^verify-p78

### Зовнішній добуток форм (с. 88–94)

> [!def] Зовнішній добуток · с. 88–90, (VI, 1; 27)–(VI, 1; 35) · *Exterior (wedge) product*
> Для лінійних форм $u_1\wedge\dots\wedge u_p$ — антисиметризація добутку $u_1(X_1)\cdots u_p(X_p)$, тобто
> $$(u_1\wedge\dots\wedge u_p)(X_1,\dots,X_p)=\det(u_i(X_j)),\qquad(u\wedge v)(X,Y)=u(X)v(Y)-u(Y)v(X).$$
> Для $p$-форми $u$ і $q$-форми $v$:
> $$(u\wedge v)(X_1,\dots,X_{p+q})=\frac1{p!\,q!}\sum_{\sigma\in\mathfrak S_{p+q}}\varepsilon_\sigma\,u(X_{\sigma_1},\dots,X_{\sigma_p})\,v(X_{\sigma_{p+1}},\dots,X_{\sigma_{p+q}}).$$
>
> *Спирається на:* [[#^thm-2|антисиметризація]] · [[#^thm-4|теорема 4]]

^def-wedge

> [!gap] Звідки $\frac1{p!\,q!}$
> Перестановки, що лише тасують аргументи всередині $u$ та всередині $v$, дають однакові доданки: зміну $\varepsilon_\sigma$ компенсує антисиметричність $u$ і $v$. Таких $p!\,q!$, і множник прибирає повторний рахунок. Залишається сума за $\binom{p+q}p$ способами **роздати** аргументи між $u$ і $v$. Завдяки цьому для розкладних форм означення узгоджене: $(u_1\wedge\dots\wedge u_p)\wedge(v_1\wedge\dots\wedge v_q)=u_1\wedge\dots\wedge v_q$.
>
> У Вінберга стоїть $\frac1{(p+q)!}$, і його добуток відрізняється сталим множником — див. [[al.08.04 The Grassmann algebra#^gap-normalisation|два стандарти нормування]]. У Шварца $\xi_1\wedge\xi_2$ — площа, а не її половина.

^gap-factor

![[an.06.01-two-form.svg]]

> [!thm] Теорема 6 · с. 90–91, (VI, 1; 35₂)–(VI, 1; 37) · *Basis of $\Lambda^pE'$*
> Нехай $\xi_i$ — координатні форми базису $e_i$. Тоді $\Delta_{j_1\dots j_p}=\xi_{j_1}\wedge\dots\wedge\xi_{j_p}$, і ці форми при $j_1<\dots<j_p$ — базис $\Lambda^p\vec E'$. Отже, кожна форма — сума **розкладних** (добутків лінійних форм): $u=\sum_Ja_J\,\xi_J$.
>
> *Спирається на:* [[#^thm-5|теорема 5]] · [[#^def-wedge|означення добутку]]

^thm-6

> [!thm] Теореми 7–8 · с. 91–93, (VI, 1; 38)–(VI, 1; 44) · *Associative and graded-commutative*
> Зовнішній добуток полілінійний, асоціативний, і для $p$-форми $u$ та $q$-форми $v$
> $$u\wedge v=(-1)^{pq}\,v\wedge u.$$
>
> *Спирається на:* [[#^thm-6|теорема 6]] · [[#^def-wedge|означення]] · порівняйте [[al.08.04 The Grassmann algebra#^thm-super|суперкомутативність]]

^thm-7-8

> [!proof]- Доведення
> 1. **Асоціативність** для розкладних форм очевидна — *обидва боки — той самий добуток лінійних форм*. За лінійністю — для всіх, якщо $\dim\vec E<\infty$ — *теорема 6*.
> 2. **Нескінченновимірний випадок** книга лишає читачеві. Рівність треба перевірити на конкретних векторах $X_1,\dots,X_m$. Обмежимо всі форми на їхню лінійну оболонку: вона скінченновимірна, а значення добутку залежать лише від обмежень. Крок 1.
> 3. **Знак:** нехай $\tau$ переводить $(1,\dots,p+q)$ у $(q+1,\dots,q+p,1,\dots,q)$. Вона має $pq$ інверсій. Замінюємо в сумі $\sigma$ на $\sigma\tau$: $\varepsilon_{\sigma\tau}=(-1)^{pq}\varepsilon_\sigma$, а $u$ і $v$ міняються місцями. ∎ Тест `test_thm7_8_associative_graded`.

^proof-7-8

> [!thm] Наслідки теореми 8 · с. 93–94, (VI, 1; 45)–(VI, 1; 48)
> 1. $u_{\sigma_1}\wedge\dots\wedge u_{\sigma_p}=\varepsilon_\sigma\,u_1\wedge\dots\wedge u_p$ для лінійних форм.
> 2. Добуток лінійних форм, дві з яких пропорційні, — нуль.
>
> *Спирається на:* [[#^thm-7-8|теорема 8]] · [[#^thm-3|теорема 3]]

^cor-8

> [!counterex] Квадрат форми парного степеня
> $u=\xi_1\wedge\xi_2+\xi_3\wedge\xi_4$ на $\mathbb R^4$: $u\wedge u=2\,\xi_1\wedge\xi_2\wedge\xi_3\wedge\xi_4\ne0$. Правило $u\wedge u=0$ діє лише для **непарних** степенів. Саме ненульові квадрати несуть фізичний зміст: об'єм фазового простору й $E\cdot B$. Тест `test_eq48_square`.

^ex-square

> [!thm] Теорема 9 · с. 94, (VI, 1; 49)–(VI, 1; 52) · *Independence test*
> Лінійні форми $u_1,\dots,u_p$ незалежні тоді й лише тоді, коли $u_1\wedge\dots\wedge u_p\ne0$.
>
> *Спирається на:* [[#^def-wedge|формула з визначником]] · [[#^cor-8|наслідок 2]] · двоїсте до [[al.08.04 The Grassmann algebra#^thm-1|теореми 1 §08.04]]

^thm-9

> [!proof]- Доведення
> 1. **Незалежні:** існують вектори з $u_i(X_j)=\delta_{ij}$ — *відображення $X\mapsto(u_1(X),\dots,u_p(X))$ сюр'єктивне на $\mathbb K^p$, інакше його образ лежав би в гіперплощині $\sum c_iy_i=0$, а це залежність*. Добуток на них дорівнює $\det I=1$.
> 2. **Залежні:** $u_p=\sum_{i<p}c_iu_i$ ⇒ добуток — сума доданків з повтореним множником — *наслідок 2*. ∎ Тест `test_thm9_independence`.

^proof-9

> [!verify] с. 88–94, (VI, 1; 27)–(VI, 1; 52)
> Описки: с. 89, (VI, 1; 31) — останній аргумент $v_q$ має бути $X_{\tau(\sigma''_{p+q})}$; с. 91 — добуток набуває значень не «в полі скалярів», а в $\Lambda^{p+q+r}\vec E'$; с. 93, (VI, 1; 42) — під обома сумами пропущено множник $\varepsilon_\sigma$.

^verify-p88

### Форми з векторними й комплексними значеннями (с. 95–97)

> [!def] Добуток відносно білінійного відображення · с. 95, (VI, 1; 53)–(VI, 1; 54) · *Wedge with respect to a pairing*
> Нехай $u$ і $v$ набувають значень у $\vec F$, $\vec G$, а $B:\vec F\times\vec G\to\vec H$ білінійне. Тоді $u\wedge_{(B)}v$ визначають тією самою формулою, замінивши $u(\dots)v(\dots)$ на $B(u(\dots),v(\dots))$.
>
> *Спирається на:* [[#^def-wedge|зовнішній добуток]]

^def-wedge-b

Асоціативності й правила знаків загалом **немає**. Вони зберігаються, коли всі форми комплекснозначні або коли лише одна векторна, а решта скалярні.

> [!counterex] Добуток 1-форми на себе, що не зникає
> Нехай $B$ — векторний добуток у $\mathbb R^3$. Знак міняється двічі: раз від форм, раз від $B$. Тому для 1-форм $u\wedge_{(B)}v=v\wedge_{(B)}u$, і $u\wedge_{(B)}u$ зазвичай не нуль. Саме це відрізняє поля Янга — Міллса від електромагнетизму: у їхній напруженості $F=dA+A\wedge A$ другий доданок не зникає, бо $A$ набуває матричних значень. Тест `test_eq54_vector_valued`.

^ex-vector-valued

> [!example] Комплексні форми · с. 96, (VI, 1; 55)–(VI, 1; 56)
> На $\mathbb C=\mathbb R^2$ з координатами $\xi,\eta$: $\zeta=\xi+i\eta$, $\bar\zeta=\xi-i\eta$. Тоді $\zeta\wedge\bar\zeta=-2i\,\xi\wedge\eta$. Далі це стане формулою $dz\wedge d\bar z=-2i\,dx\wedge dy$. Тест `test_eq56_complex`.
>
> *Спирається на:* [[#^def-wedge-b|означення]]

^ex-complex

**$p$-вектори.** Для скінченновимірного $\vec E$ маємо $\vec E=(\vec E')'$, тож $\Lambda^p\vec E$ — форми на спряженому просторі. Це [[al.08.04 The Grassmann algebra#^def-exterior-power|зовнішній степінь Вінберга]].

**Стежте за полем скалярів (с. 96–97).** Якщо $\dim_{\mathbb C}\vec E=n$, то $\Lambda^2$ над $\mathbb C$ має комплексну розмірність $\frac{n(n-1)}2$, а над $\mathbb R$ — дійсну $n(2n-1)$. Вектори $e$ та $ie$ залежні над $\mathbb C$ і незалежні над $\mathbb R$: $e\wedge_{\mathbb C}ie=0$, $e\wedge_{\mathbb R}ie\ne0$.

> [!verify] с. 95–97, (VI, 1; 53)–(VI, 1; 56)
> Звірте знаки в (VI, 1; 56): $\zeta\wedge\bar\zeta\,(z,z')=z\bar z'-z'\bar z=-2i(xy'-yx')$.

^verify-p95

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| альтернуюче ⇒ антисиметричне | мультилінійність | [[#^ex-nonlinear\|$(x-y)^2$]] |
| антисиметричне ⇒ альтернуюче | $2\ne0$ у полі | над $\mathbb F_2$: $xy$ антисиметричне, але $1\cdot1\ne0$ |
| $u\wedge u=0$ | степінь непарний | [[#^ex-square\|$\xi_1\wedge\xi_2+\xi_3\wedge\xi_4$]] |
| кожна форма розкладна | $p\in\{0,1,N-1,N\}$ | та сама форма в $\mathbb R^4$ |
| $u\wedge v=(-1)^{pq}v\wedge u$ | скалярні значення | [[#^ex-vector-valued\|значення в $\mathbb R^3$ з векторним добутком]] |
| $\dim\Lambda^p=\binom Np$ | поле зафіксоване | $e\wedge ie$ над $\mathbb C$ і $\mathbb R$ |

## Застосування

### Фізика

> [!app] Електромагнітне поле — одна 2-форма
> У просторі-часі з координатами $t,x,y,z$ ($c=1$) усі шість компонент поля зібрані в
> $$F=(E_x\,dx+E_y\,dy+E_z\,dz)\wedge dt+B_x\,dy\wedge dz+B_y\,dz\wedge dx+B_z\,dx\wedge dy.$$
> $\binom42=6$ — саме стільки, скільки в $E$ і $B$ разом. Поділ на електричне й магнітне залежить від спостерігача, а $F$ — ні. Див. [[#^task-faraday|задачу 2]].

![[an.06.01-boost.svg]]

> [!app] Потік
> Магнітне поле в просторі — 2-форма: воно «з'їдає» два вектори рамки й повертає потік. Швидкість рідини, струм, потік тепла — так само. Тому інтеграл поля по поверхні не потребує ні нормалі, ні метрики: досить орієнтації.

![[an.06.01-flux.webp]]

> [!app] Механіка: фазовий простір
> На просторі координат та імпульсів живе $\omega=\sum dq_i\wedge dp_i$. Рівняння Гамільтона — це рівно ті рухи, що зберігають $\omega$. Теорема Ліувілля про сталість фазового об'єму — наслідок: об'єм дорівнює $\frac{\omega^n}{n!}$. Див. [[#^task-symplectic|задачу 5]]. На цій теоремі стоїть статистична фізика.

![[an.06.01-liouville.webp]]

> [!app] Термодинаміка
> Стан газу описують дві незалежні змінні, а величин багато: $P,V,T,S,U$. Їхні диференціали — 1-форми на **двовимірному** просторі, де всі 2-форми пропорційні. Часткова похідна — відношення двох 2-форм. Усі «загадкові» тотожності термодинаміки — наслідок $dT\wedge dS=dP\wedge dV$. Див. [[#^task-maxwell|задачі 3]] і [[#^task-carnot|4]].

> [!app] Квантова механіка: ферміони
> Стан кількох електронів — антисиметрична функція, найпростіший — $u_1\wedge\dots\wedge u_p$ (визначник Слейтера). Принцип Паулі — це наслідок 2: два однакові множники дають нуль. Докладно — [[al.08.04 The Grassmann algebra#^task-fermions|§08.04, задача 5]].

### ML і Scientific ML

> [!app] Нормалізаційні потоки й симплектичні мережі
> Густина під заміною змінних множиться на $\det$ — коефіцієнт, з яким перетворення діє на **єдину** $N$-форму. А гамільтонові й симплектичні нейромережі (HNN, SympNets) будують так, щоб шар зберігав $\omega$: тоді довгі прогнози не втрачають і не набирають енергії штучно.

> [!app] Антисиметричні нейромережі
> FermiNet і PauliNet шукають хвильову функцію багатьох електронів. Їхня архітектура — сума визначників від виходів еквівариантної мережі, тобто сума розкладних форм. Наївна антисиметризація (14) коштувала б $N!$ обчислень, визначник — $O(N^3)$.

### Геометрія й CS

> [!app] Орієнтація й предикати
> Знак $N$-форми на $N$ векторах каже, з якого боку лежить точка: ліворуч чи праворуч від прямої, всередині чи зовні кола. На таких предикатах працюють опуклі оболонки, тріангуляції й перевірка перетинів у графіці.

## Термінологія

| uk | en | ru (Шварц) |
|---|---|---|
| сигнатура перестановки | signature of a permutation | сигнатура перестановки |
| число інверсій | number of inversions | число инверсий |
| симетризація, антисиметризація | symmetrisation, antisymmetrisation | симметризация, антисимметризация |
| альтернуюче відображення | alternating map | альтернирующее отображение |
| зовнішня $p$-форма | exterior $p$-form | внешняя $p$-форма |
| ковектор, $p$-ковектор | covector, $p$-covector | ковектор, $p$-ковектор |
| зовнішній добуток | exterior (wedge) product | внешнее произведение |
| розкладна форма | decomposable form | разложимая форма |
| зовнішня алгебра | exterior algebra | внешняя алгебра |
| симплектична форма | symplectic form | — |

> [!verify] Термінологія
> Шварц каже «антисимметричное» й «альтернирующее», Вінберг — «кососимметрическое». Для мультилінійних відображень над $\mathbb R$ і $\mathbb C$ це те саме (теорема 3).

^verify-terms

## Код і тести

- `src/mathkit/core/exterior_forms.py`:
  - `symmetrize`, `antisymmetrize` — для будь-яких функцій; `wedge`, `wedge_b`, `evaluate`, `coefficients`, `from_coefficients`;
  - поле: `faraday`, `fields`, `boost`, `pullback`;
  - `symplectic`, `henon_heiles`, `loop_area`; термодинаміка: `partial`.
- Алгебра $p$-векторів — `src/mathkit/core/grassmann.py` з [[al.08.04 The Grassmann algebra|§08.04]].
- Тести: `tests/theorems/test_an_06_01_alternating.py` (18).
- Рисунки: `src/mathkit/figures/analysis/an_06_alternating.py` (6, з них 3 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch06/AlternatingMaps.lean`
> - теорема 1: `Atlas.An0601.sign_mul`, `Atlas.An0601.sign_swap`; теорема 3: `Atlas.An0601.antisymmetric`;
> - наслідки теореми 5: `Atlas.An0601.top_form`, `Atlas.An0601.vanishes_on_dependent`;
> - задачі: `Atlas.An0601.binet_cauchy`, `Atlas.An0601.dot_invariant`, `Atlas.An0601.norm_invariant`, `Atlas.An0601.heat_capacities`.

## Вправи

**1.** Обчисліть $(\xi_1+2\xi_2)\wedge(3\xi_1-\xi_3)\wedge(\xi_2+\xi_3)$ на $\mathbb R^3$.

> [!solution]-
> За наслідком 2 теореми 5 це $c\,\xi_1\wedge\xi_2\wedge\xi_3$, де $c=\det\begin{pmatrix}1&2&0\\3&0&-1\\0&1&1\end{pmatrix}=1\cdot(0+1)-2\cdot(3-0)=-5$ — *[[#^def-wedge|формула з визначником]]*. ∎ Тест `test_eq29_wedge_is_determinant`.

**2.** Скільки доданків лишається у формулі для $u\wedge v$ при $p=1$, $q=2$ після скорочення на $p!\,q!$? Випишіть їх.

> [!solution]-
> $\binom31=3$: $(u\wedge v)(X,Y,Z)=u(X)v(Y,Z)+u(Y)v(Z,X)+u(Z)v(X,Y)$ — *циклічні перестановки парні*. ∎ Тест `test_thm7_8_associative_graded`.

**3.** Чи кожна 2-форма на $\mathbb R^3$ розкладна?

> [!solution]-
> Так. Форма $u=B_1\xi_2\wedge\xi_3+B_2\xi_3\wedge\xi_1+B_3\xi_1\wedge\xi_2$ дорівнює $u(X,Y)=\det(B,X,Y)$. Якщо $B\ne0$, візьмемо базис з $e_3'=B$: форма залежить лише від перших двох координат, тож $u=c\,\xi_1'\wedge\xi_2'$. Геометрично: у тривимірному магнітного поля в точці завжди є один напрямок. У $\mathbb R^4$ це вже хибно. ∎ Тест `test_eq48_square`.

## Задачі

### Задача 1. Векторний добуток без правила правої руки

Нехай $a,b$ — вектори $\mathbb R^3$, а $u=(a,\cdot)$, $v=(b,\cdot)$ — відповідні лінійні форми. Виразіть $u\wedge v$ через $a\times b$ і доведіть тотожність $(a\times b)\cdot(c\times d)=(a\cdot c)(b\cdot d)-(a\cdot d)(b\cdot c)$.

> [!solution]- Розв'язок
> 1. **Коефіцієнти:** $u\wedge v=\sum_{i<j}(a_ib_j-a_jb_i)\,\xi_i\wedge\xi_j$ — *[[#^thm-5|теорема 5]]*. Це компоненти $a\times b$: $u\wedge v=(a\times b)_1\,\xi_2\wedge\xi_3+(a\times b)_2\,\xi_3\wedge\xi_1+(a\times b)_3\,\xi_1\wedge\xi_2$.
> 2. **Обчислюємо на $c,d$ двома способами.** Через коефіцієнти: $(\xi_2\wedge\xi_3)(c,d)=(c\times d)_1$ і так далі, тож виходить $(a\times b)\cdot(c\times d)$.
> 3. **Через визначник:** $(u\wedge v)(c,d)=\det\begin{pmatrix}a\cdot c&a\cdot d\\b\cdot c&b\cdot d\end{pmatrix}$ — *[[#^def-wedge|означення]]*.
>
> **Відповідь:** доведено. При $c=a$, $d=b$ виходить тотожність Лагранжа $|a\times b|^2=|a|^2|b|^2-(a\cdot b)^2$. Векторний добуток існує лише в $\mathbb R^3$, бо тільки там $\binom N2=N$; зовнішній — у будь-якій розмірності. Тест `test_task_cross_product`; Lean: `Atlas.An0601.binet_cauchy`.

^task-cross

### Задача 2. Чи можна вибігти з електричного поля?

В одній точці $E=(0,3,0)$, $B=(0,0,5)$ (одиниці з $c=1$). Чи існує спостерігач, для якого поле суто магнітне? А якщо $E\cdot B\ne0$?

> [!solution]- Розв'язок
> 1. **Інваріант перший:** $F\wedge F=2(E\wedge dt)\wedge B=-2(E\cdot B)\,dt\wedge dx\wedge dy\wedge dz$ — *непарні перестановки $dt$*. Перетворення Лоренца мають визначник $1$, тож 4-форма об'єму не змінюється, а отже, не змінюється і $E\cdot B$.
> 2. **Інваріант другий:** $|B|^2-|E|^2$. Для руху вздовж осі $x$: $E'=(E_x,\gamma(E_y-vB_z),\gamma(E_z+vB_y))$, $B'=(B_x,\gamma(B_y+vE_z),\gamma(B_z-vE_y))$, і $\gamma^2(1-v^2)=1$. Підставляємо — збігається.
> 3. **Умова:** $E'=0$ можливе лише при $E\cdot B=0$ і $|B|>|E|$. Тут $E\cdot B=0$, $25-9=16>0$.
> 4. **Швидкість:** $E_y-vB_z=0$, $v=\frac35$ уздовж $x$. Тоді $\gamma=\frac54$, $B'_z=\frac54\big(5-\frac95\big)=4$, і $4^2=16$ ✓.
>
> **Відповідь:** так, при $v=0{,}6$ вздовж $E\times B$: $E'=0$, $|B'|=4$. Якщо $E\cdot B\ne0$ — ні: жоден рух не прибере жодного з полів. Рух заряду зі швидкістю $\frac{E\times B}{|B|^2}$ — це дрейф у плазмі. Тести `test_task_faraday`, `test_task_faraday_frame`; Lean: `Atlas.An0601.dot_invariant`, `Atlas.An0601.norm_invariant`.

^task-faraday

### Задача 3. Термодинаміка за п'ять рядків

Для газу $dU=T\,dS-P\,dV$, стан визначають дві змінні. Прийміть, що $dT\wedge dS=dP\wedge dV$ (це $d(dU)=0$, буде в §06.04). Доведіть:
а) $\big(\frac{\partial S}{\partial V}\big)_T=\big(\frac{\partial P}{\partial T}\big)_V$; б) $\big(\frac{\partial P}{\partial V}\big)_T\big(\frac{\partial V}{\partial T}\big)_P\big(\frac{\partial T}{\partial P}\big)_V=-1$; в) $C_P-C_V=T\big(\frac{\partial P}{\partial T}\big)_V\big(\frac{\partial V}{\partial T}\big)_P$.

> [!solution]- Розв'язок
> 1. **Ключ:** $\big(\frac{\partial a}{\partial b}\big)_c=\frac{da\wedge dc}{db\wedge dc}$. Справді, $da=\alpha\,db+\beta\,dc$ — *$db,dc$ — базис*; множимо на $dc$: $da\wedge dc=\alpha\,db\wedge dc$. Ділити можна — *[[#^cor-5|2-форми на площині пропорційні]]*.
> 2. **а)** $\frac{dS\wedge dT}{dV\wedge dT}=\frac{-dP\wedge dV}{dV\wedge dT}=\frac{dP\wedge dV}{dT\wedge dV}$.
> 3. **б)** $\frac{dP\wedge dT}{dV\wedge dT}\cdot\frac{dV\wedge dP}{dT\wedge dP}\cdot\frac{dT\wedge dV}{dP\wedge dV}$: кожна форма трапляється двічі з протилежними знаками, разом $(-1)^3=-1$.
> 4. **в)** $dS=\big(\frac{\partial S}{\partial T}\big)_VdT+\big(\frac{\partial S}{\partial V}\big)_TdV$. Множимо на $dP$ і ділимо на $dT\wedge dP$: $\big(\frac{\partial S}{\partial T}\big)_P=\big(\frac{\partial S}{\partial T}\big)_V+\big(\frac{\partial S}{\partial V}\big)_T\big(\frac{\partial V}{\partial T}\big)_P$. Множимо на $T$ і підставляємо а).
>
> **Відповідь:** доведено. Для ідеального газу ($PV=RT$) в) дає $C_P-C_V=T\cdot\frac RV\cdot\frac RP=R$ — формула Маєра. Тест `test_task_maxwell_relations`; Lean: `Atlas.An0601.heat_capacities`.

^task-maxwell

### Задача 4. Робота циклу Карно

Ідеальний газ ($PV=T$, $R=1$) проходить цикл: ізотерма $T_1$ від $V_1$ до $V_2$, адіабата, ізотерма $T_2<T_1$, адіабата. Знайдіть роботу без жодного інтегрування по адіабатах.

> [!solution]- Розв'язок
> 1. **Робота** — площа в координатах $(V,P)$. Рівність $dT\wedge dS=dP\wedge dV$ означає: перехід $(V,P)\to(S,T)$ зберігає площі — *коефіцієнт між 2-формами — якобіан, і він дорівнює $1$*.
> 2. **У координатах $(S,T)$** ізотерми горизонтальні, адіабати вертикальні: цикл — прямокутник.
> 3. **Сторони:** $T_1-T_2$ і $\Delta S=\int\frac PT\,dV=\ln\frac{V_2}{V_1}$ на ізотермі — *$dU=0$ при сталій $T$, тож $T\,dS=P\,dV$*.
>
> **Відповідь:** $W=(T_1-T_2)\ln\frac{V_2}{V_1}$. Отримано тепла $T_1\Delta S$, тож ККД $1-\frac{T_2}{T_1}$. Тест `test_task_carnot`.
>
> ![[an.06.01-task-carnot.svg]]

^task-carnot

### Задача 5. Об'єм із площ

Нехай $\omega=\sum_{i=1}^n\xi_i\wedge\eta_i$ на $\mathbb R^{2n}$ ($\xi_i=dq_i$, $\eta_i=dp_i$). Обчисліть $\omega^n=\omega\wedge\dots\wedge\omega$. Виведіть, що лінійне перетворення $M$, яке зберігає $\omega$, має $\det M=1$. Чи правильне обернене?

> [!solution]- Розв'язок
> 1. **Доданки $\xi_i\wedge\eta_i$ парного степеня** комутують і мають нульовий квадрат — *[[#^thm-7-8|теорема 8]], [[#^cor-8|наслідок 2]]*.
> 2. **Розкриваємо $n$-й степінь:** виживають лише добутки всіх $n$ різних доданків, їх $n!$ однакових: $\omega^n=n!\,\xi_1\wedge\eta_1\wedge\dots\wedge\xi_n\wedge\eta_n$.
> 3. **$M$ зберігає $\omega$ ⇒ зберігає $\omega^n$**, тобто форму об'єму. На неї $M$ діє множенням на $\det M$ — *[[#^cor-5|наслідок 2 теореми 5]]*. Отже, $\det M=1$.
> 4. **Обернене хибне при $n\ge2$:** $M=\operatorname{diag}(2,\frac12)$ на $(q_1,q_2)$ і тотожне на імпульсах має $\det M=1$, але множить $\xi_1\wedge\eta_1$ на $2$.
>
> **Відповідь:** $\omega^n=n!\cdot$(форма об'єму); $\det M=1$. Зберігати $\omega$ — набагато сильніше, ніж зберігати об'єм: сталою лишається сума орієнтованих площ проєкцій кожної петлі. Тест `test_task_symplectic`.

^task-symplectic

## Перевірка

- [ ] Формули й формулювання зі скану: [[#^verify-p78|с. 78–87]], [[#^verify-p88|с. 88–94]], [[#^verify-p95|с. 95–97]], [[#^verify-terms|термінологія]]. Там же перелік помічених описок.
- [ ] Доведення з книги: [[#^proof-1|теорема 1]], [[#^proof-2|2]], [[#^proof-3|3]], [[#^proof-5|5]], [[#^proof-7-8|7–8]] (крок 2 — наш), [[#^proof-9|9]].
- [ ] Наші доповнення: [[#^gap-factor|звідки $\frac1{p!q!}$]], контрприклади [[#^ex-nonlinear|$(x-y)^2$]] і [[#^ex-vector-valued|векторні значення]].
- [ ] Вправи 1–3, задачі 1–5 (наші).

## Відкриті питання

- #q У задачі 3 рівність $dT\wedge dS=dP\wedge dV$ прийнято без доведення. Повернутися після §06.04 ($d\circ d=0$).
- #q Другий інваріант $|B|^2-|E|^2$ — це $F\wedge{*F}$. Зірка Ходжа потребує метрики; чи з'явиться вона у Шварца?
