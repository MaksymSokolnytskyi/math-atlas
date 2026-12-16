---
type: section
node: al.03.10
src: "vinberg с. 147–153"
created: 2026-12-16
tags: [section]
---

# §03.10 Поле раціональних дробів

*The field of rational functions* · 3. Початки алгебри многочленів · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.03.09 Cubic equations|§03.09]]

Джерело: Вінберг, «Курс алгебры», с. 147–153. Сторінки: `uv run mathkit section al.03.10 --render`.

> [!en] In a nutshell
> Any integral domain $A$ embeds in its **field of fractions** $\operatorname{Quot}A$: pairs $(a,b)$, $b\ne0$, modulo $a_1b_2=a_2b_1$, with the usual rules. $\operatorname{Quot}\mathbb Z=\mathbb Q$ and $\operatorname{Quot}K[x]=K(x)$, the rational functions.
> - Over a Euclidean ring every fraction has an **irreducible form**, unique up to a unit; all other forms are its multiples (Proposition 1).
> - A rational function is uniquely a polynomial (**integer part**) plus a **proper fraction** (Proposition 2).
> - A proper fraction over a product of coprime denominators splits into proper fractions over the factors, via Bézout (Proposition 3).
> - **Theorem 1:** every proper fraction is uniquely a sum of **partial fractions** $r/p^j$ with $p$ irreducible and $\deg r<\deg p$. Over $\mathbb C$ these are $a/(x-c)^k$; over $\mathbb R$ also $(ax+b)/(x^2+px+q)^k$.
>
> Example 1: for distinct roots, $f/g=\sum f(c_i)/(g'(c_i)(x-c_i))$ (36), and multiplying by $g$ gives Lagrange interpolation. Problems: $1/(x^n-1)$, $1/(x^p-x)$ over $\mathbb F_p$, and an integral evaluated by partial fractions.

## Навіщо цей розділ

Останній параграф глави закриває дві лінії.
1. **Алгебраїчну.** Як з $\mathbb Z$ будують $\mathbb Q$, так з будь-якого цілісного кільця — поле. Конструкція — та сама фактормножина пар, що й у [[an.01.03 Equivalence relations. Quotient set|an.01.03]], і та сама ідея, що в кільцях лишків [[al.01.05 Residue rings|al.01.05]]: означити операції на представниках і перевірити, що вони не залежать від вибору. $K(x)$ — перше «справжнє» нескінченне розширення поля $K$, з ним працює теорія полів (гл. 9).
2. **Аналітичну.** Розклад на простіші дроби — «теорія, якою користуються в аналізі при інтегруванні раціональних функцій» (Вінберг). Він же — основа оберненого перетворення Лапласа (передатні функції в теорії керування), $z$-перетворення в цифровій обробці сигналів, теорії лишків у комплексному аналізі (гл. 7 Шварца), і раціональних наближень (Паде), що використовують у Scientific ML.

Що варто винести:
1. $\operatorname{Quot}A$: дроби як класи пар; над евклідовим кільцем — нескоротний вигляд, єдиний з точністю до оборотного.
2. $f/g=q+r/g$ однозначно; взаємно прості знаменники розділяються через Безу.
3. Кожен правильний дріб — однозначно сума простіших $r/p^j$; для простих коренів знаменника коефіцієнти — $f(c_i)/g'(c_i)$.

## Розбір

### Поле відношень (с. 147–149)

Нехай $A$ — цілісне кільце. На парах $(a,b)$, $a,b\in A$, $b\ne0$, покладемо $(a_1,b_1)\sim(a_2,b_2)\iff a_1b_2=a_2b_1$.

> [!def] Поле відношень · с. 147–148 · *Field of fractions*
> $\operatorname{Quot}A$ — множина класів $\frac ab$ з операціями
> $$\frac{a_1}{b_1}+\frac{a_2}{b_2}=\frac{a_1b_2+a_2b_1}{b_1b_2},\qquad\frac{a_1}{b_1}\cdot\frac{a_2}{b_2}=\frac{a_1a_2}{b_1b_2}.$$
> Це поле, і $a\mapsto\frac a1$ — вкладення $A\hookrightarrow\operatorname{Quot}A$.
>
> *Спирається на:* [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set|фактормножина]] · [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain|цілісне кільце]] · [[al.01.03 Rings and fields|поле]]

^def-quot

> [!proof]- Перевірки
> 1. **$\sim$ — еквівалентність.** Рефлексивність і симетричність очевидні. Транзитивність: з $a_1b_2=a_2b_1$, $a_2b_3=a_3b_2$ маємо $a_1b_2b_3=a_2b_1b_3=a_3b_1b_2$. Скорочуємо на $b_2\ne0$ — *цілісність* — і отримуємо $a_1b_3=a_3b_1$.
> 2. **Породження.** $(a,b)\sim(ac,bc)$ для $c\ne0$ (33). Будь-яка еквівалентність — наслідок двох таких кроків: $(a_1,b_1)\sim(a_1b_2,b_1b_2)=(a_2b_1,b_1b_2)\sim(a_2,b_2)$.
> 3. **Коректність операцій.** За кроком 2 досить перевірити множення членів однієї пари на $c$. Тоді обидва члени суми й добутку теж множаться на $c$.
> 4. **Аксіоми поля.** Скінченну кількість дробів зводимо до спільного знаменника, і додавання стає додаванням чисельників ⇒ абелева група з нулем $\frac01$ і протилежним $\frac{-a}b$. Множення комутативне й асоціативне; дистрибутивність — $\bigl(\frac{a_1}b+\frac{a_2}b\bigr)\frac{a_3}{b_3}=\frac{(a_1+a_2)a_3}{bb_3}$. Одиниця $\frac11$; при $a\ne0$ маємо $\bigl(\frac ab\bigr)^{-1}=\frac ba$.
> 5. **Вкладення.** $\frac a1\pm\frac{a'}1=\frac{a\pm a'}1$, $\frac a1\frac{a'}1=\frac{aa'}1$, $\frac a1=\frac{a'}1\iff a=a'$. А $\frac ab\cdot\frac b1=\frac a1$, тож $\frac ab$ — справді частка $a$ і $b$ у полі.

^proof-quot

Lean: `Atlas.Al0310.quot_surjective` (mathlib `IsFractionRing.div_surjective`). Тест `test_equivalence_transitive_and_quot_field` (аксіоми поля на випадкових дробах з $\mathbb Q(x)$). Без цілісності конструкція ламається на кроці 1: у $\mathbb Z_6$ маємо $(2,3)\sim(0,3)$ через $2\cdot3=0\cdot3$, і $(0,3)\sim(0,1)$, але $(2,3)\not\sim(0,1)$ — не транзитивно.

![[al.03.10-quot.svg]]

### Нескоротний вигляд (с. 149)

Над евклідовим кільцем ділимо чисельник і знаменник на НСД: $\frac ab$ з $(a,b)=1$ — **нескоротний** вигляд.

> [!thm] Пропозиція 1 · с. 149 · *Irreducible form*
> Над евклідовим кільцем будь-який вигляд дробу отримується з будь-якого нескоротного множенням чисельника й знаменника на той самий елемент.
>
> *Спирається на:* [[al.03.05 Divisibility in Euclidean rings#^thm-euclid|Безу]] · [[#^def-quot|означення]]

^prop-reduced

> [!proof]- Доведення
> 1. Нехай $\frac ab=\frac{a_0}{b_0}$, $(a_0,b_0)=1$. Тоді $ab_0=a_0b$, тож $b_0\mid a_0b$.
> 2. $(a_0,b_0)=1$ ⇒ $b_0\mid b$ — *[[al.03.05 Divisibility in Euclidean rings|вправа 2б §03.05]]*. Нехай $b=cb_0$.
> 3. $ab_0=a_0cb_0$, скорочуємо на $b_0$: $a=ca_0$.

**Наслідок.** Нескоротний вигляд єдиний з точністю до множення чисельника й знаменника на оборотний елемент. У $\mathbb Q$ — знак, у $K(x)$ — стала; її фіксуємо, вимагаючи нормований знаменник. Lean: `Atlas.Al0310.rat_reduced`, `Atlas.Al0310.ratfunc_num_div_denom`. Код `reduce`; тест `test_proposition1_reduced_form`.

$\operatorname{Quot}\mathbb Z=\mathbb Q$; $\operatorname{Quot}K[x]=K(x)$ — **поле раціональних дробів (функцій)**. Дріб $\frac fg$ задає функцію $c\mapsto f(c)/g(c)$ там, де знаменник нескоротного вигляду не нуль. Операції над дробами відповідають операціям над функціями в спільній області означення (тест `test_values_respect_operations`).

### Ціла частина і правильні дроби (с. 150)

$\frac fg$ — **правильний**, якщо $\deg f<\deg g$. Сума й добуток правильних — правильні.

> [!thm] Пропозиція 2 · с. 150 · *Integer part*
> Кожен раціональний дріб однозначно розкладається в суму многочлена й правильного дробу.
>
> *Спирається на:* [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division|ділення з остачею]]

^prop-integer-part

> [!proof]- Доведення
> 1. **Існування.** $f=qg+r$, $\deg r<\deg g$ (34) — *[[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division|ділення з остачею]]*. Тоді $\frac fg=q+\frac rg$ (35).
> 2. **Єдиність.** Якщо ще $\frac fg=q_1+\frac{r_1}{g_1}$, то $q-q_1=\frac{r_1}{g_1}-\frac rg$. Справа — правильний дріб (різниця правильних), зліва — многочлен.
> 3. Ненульовий многочлен $h$ не дорівнює правильному дробу $\frac uv$: інакше $hv=u$ і $\deg u=\deg h+\deg v\ge\deg v$. Отже $q=q_1$.

$q$ — **ціла частина** дробу. Lean: `Atlas.Al0310.proposition2`; тести `test_proposition2_*`. Геометрично $q$ — асимптота: правильний дріб прямує до 0 на нескінченності.

![[al.03.10-integer-part.svg]]

> [!thm] Пропозиція 3 · с. 150 · *Coprime denominators*
> Правильний дріб $\frac f{g_1g_2\cdots g_s}$ з попарно взаємно простими $g_i$ розкладається в суму правильних дробів зі знаменниками $g_1,\dots,g_s$.
>
> *Спирається на:* [[al.03.05 Divisibility in Euclidean rings#^thm-euclid|теорема 1 §03.05]] · [[#^prop-integer-part|пропозиція 2]]

^prop-coprime

> [!proof]- Доведення
> 1. **$s=2$.** $(g_1,g_2)=1$ ⇒ є $u_1,u_2$ з $g_1u_1+g_2u_2=f$ — *Безу, помножене на $f$*. Ділимо на $g=g_1g_2$: $\frac fg=\frac{u_2}{g_1}+\frac{u_1}{g_2}$.
> 2. Виділимо цілі частини $\frac{u_2}{g_1}$ і $\frac{u_1}{g_2}$ — *[[#^prop-integer-part|пропозиція 2]]*. Їхня сума дорівнює цілій частині $\frac fg$, тобто 0 (дріб правильний). Отже лишаються дві правильні дроби.
> 3. **$s>2$.** $g_1$ і $g_2\cdots g_s$ взаємно прості (спільний простий дільник ділив би якесь $g_i$, $i\ge2$ — *[[al.03.05 Divisibility in Euclidean rings#^lem-euclid|лема 1 §03.05]]*). Розкладаємо за кроком 2, далі — індукція.

Lean: `Atlas.Al0310.proposition3` (mathlib `div_eq_quo_add_rem_div_add_rem_div`). Код `split_coprime`. Тест `test_proposition3_and_problem2_uniqueness`.

### Простіші дроби (с. 151–152)

> [!def] Означення 1 · с. 151 · *Partial fraction*
> $\frac fg$ — **простіший** дріб, якщо $g=p^k$, $p$ незвідний, $\deg f<\deg p$.
>
> *Спирається на:* [[al.03.05 Divisibility in Euclidean rings#^def-prime|незвідний многочлен]]

^def-simple

Над $\mathbb C$ простіші дроби — це $\frac a{(x-c)^k}$, бо незвідні лінійні — *[[al.03.03 Fundamental theorem of algebra#^cor-splits|ОТА]]*. Над $\mathbb R$ ще й $\frac{ax+b}{(x^2+px+q)^k}$ з $p^2-4q<0$ — *[[al.03.04 Roots of polynomials with real coefficients#^cor-real-factorization|§03.04]]*.

> [!thm] Теорема 1 · с. 151 · *Partial fraction decomposition*
> Кожен правильний дріб $\frac fg$ розкладається в суму простіших. Якщо $g=p_1^{k_1}\cdots p_s^{k_s}$ — розклад на незвідні, то знаменники простіших — $p_1,p_1^2,\dots,p_1^{k_1},\dots,p_s,\dots,p_s^{k_s}$.
>
> *Спирається на:* [[#^prop-coprime|пропозиція 3]] · [[al.03.05 Divisibility in Euclidean rings#^thm-ufd|однозначний розклад]]

^thm-partial

> [!proof]- Доведення
> 1. $p_i^{k_i}$ попарно взаємно прості ⇒ $\frac fg$ — сума правильних дробів зі знаменниками $p_i^{k_i}$ — *[[#^prop-coprime|пропозиція 3]]*. Досить випадку $g=p^k$.
> 2. Ділимо $f$ на $p$: $f=f_1p+r$, $\deg r<\deg p$. Тоді $\frac f{p^k}=\frac{f_1}{p^{k-1}}+\frac r{p^k}$.
> 3. $\frac r{p^k}$ — простіший; $\frac{f_1}{p^{k-1}}$ — правильний як різниця правильних. Повторюємо $k$ разів.

^proof-partial

Крок 2–3 — це запис $f$ у «системі числення з основою $p$»: $f=d_0+d_1p+\dots+d_{k-1}p^{k-1}$, $\deg d_m<\deg p$, і $\frac f{p^k}=\sum_m\frac{d_m}{p^{k-m}}$. Так і реалізовано `partial_fractions`. **Зауваження 1:** розклад єдиний (задача 2 Вінберга — вправа 2 нижче). Тест `test_theorem1_partial_fractions` (збираємо доданки назад і порівнюємо).

> [!example] Приклад 1 · с. 152 · *(36) and Lagrange*
> Якщо $g=(x-c_1)\cdots(x-c_n)$, $c_i$ різні, $\deg f<n$, то
> $$\frac fg=\sum_{i=1}^n\frac{f(c_i)}{g'(c_i)(x-c_i)}.\qquad(36)$$
> Множачи на $g$, маємо формулу Лагранжа: $f=\sum_ib_i\prod_{j\ne i}\frac{x-c_j}{c_i-c_j}$, $b_i=f(c_i)$.
>
> *Спирається на:* [[#^thm-partial|теорема 1]] · [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-interpolation|інтерполяція]]

^ex-36

> [!proof]- Виведення
> 1. За теоремою 1 $\frac fg=\sum\frac{a_i}{x-c_i}$.
> 2. Множимо на $g$ і підставляємо $x=c_i$: зникають усі доданки, крім $i$-го, і $f(c_i)=a_i\prod_{j\ne i}(c_i-c_j)$.
> 3. $\prod_{j\ne i}(c_i-c_j)=g'(c_i)$ — *правило Лейбніца для добутку, [[al.03.02 General properties of polynomial roots#^prop-derivative|§03.02]]*. Отже $a_i=f(c_i)/g'(c_i)$.

Розклад на простіші дроби і інтерполяція — одне й те саме. Код `residues_simple`; тест `test_example1_eq36_and_lagrange`. У комплексному аналізі $a_i$ — **лишок** $f/g$ у полюсі $c_i$.

> [!example] Приклад 2 · с. 153 · *Undetermined coefficients over ℝ*
> $$\frac x{(x+1)(x^2+1)^2}=\frac a{x+1}+\frac{bx+c}{x^2+1}+\frac{dx+e}{(x^2+1)^2}.$$
> Множимо на знаменник: $x=a(x^2+1)^2+(bx+c)(x+1)(x^2+1)+(dx+e)(x+1)$.
> - $x=-1$: $-1=4a$.
> - $x=i$: $i=(e-d)+(d+e)i$, тож $d=e=\frac12$.
> - Вільні члени й $x^4$: $0=a+c+e$, $0=a+b$, тож $b=\frac14$, $c=-\frac14$.
>
> $$\frac x{(x+1)(x^2+1)^2}=-\frac1{4(x+1)}+\frac{x-1}{4(x^2+1)}+\frac{x+1}{2(x^2+1)^2}.$$
>
> *Спирається на:* [[#^thm-partial|теорема 1]]

^ex-2

Підстановка комплексного кореня $x=i$ дає два дійсні рівняння одразу. Lean: `Atlas.Al0310.example2` (`field_simp; ring`); тест `test_example2`.

> [!verify] с. 153, приклад 2
> Підсумкова формула і проміжне «$i=(di+e)(i+1)=(e-d)+(d+e)i$». Звірте знаки зі сканом; тест і Lean підтверджують підсумок.

^verify-p153-example2

![[al.03.10-example2.svg]]

![[al.03.10-poles.webp]]

## Приклади й контрприклади

| Твердження | Умова | Без неї |
|---|---|---|
| $\sim$ транзитивне | $A$ цілісне | $\mathbb Z_6$: $(2,3)\sim(0,3)\sim(0,1)$, але $(2,3)\not\sim(0,1)$ |
| пропозиція 1 | $A$ евклідове (є НСД) | $K[x^2,x^3]$: $\frac{x^6}{x^5}$ — НСД немає, «нескоротного» вигляду теж |
| єдиність цілої частини | розклад «многочлен + **правильний**» | $\frac{x^2}{x}=x+0=(x-1)+\frac{x}{x}$ — другий доданок неправильний |
| пропозиція 3 | $g_i$ попарно взаємно прості | $\frac1{x^2}$ не розкладається на дроби зі знаменниками $x$ і $x$ |
| простіші над $\mathbb R$ | $p^2-4q<0$ | $x^2-1$ звідний — простіші $\frac a{x\pm1}$ |
| (36) | корені $g$ прості | $\frac1{x^2}$: $g'(0)=0$ |
| функції визначають дріб (задача 1 В.) | $K$ нескінченне | $\mathbb F_2$: $\frac{x^2+x+1}{1}$ і $\frac11$ задають одну функцію |

## Застосування

> [!ml] Аналіз і Scientific ML: інтегрування й раціональні наближення
> - **Інтегрування.** Теорема 1 + інтеграли $\int\frac{dx}{(x-c)^k}$ і $\int\frac{ax+b}{(x^2+px+q)^k}dx$ дають первісну будь-якої раціональної функції в елементарних функціях (раціональні, $\ln$, $\arctan$). На цьому стоїть алгоритм Ерміта — Ростена в CAS (задача 3).
> - **Наближення Паде** — раціональні наближення, які «бачать» полюси. У Scientific ML раціональні активації (PAU, rational neural networks, Boullé et al.) і раціональні сурогати передатних функцій (vector fitting в електромагнітному моделюванні) — це параметризації дробів, а розклад на простіші дроби (полюси й лишки) — їх найкраща параметризація. Так влаштований **AAA-алгоритм** (Nakatsukasa — Sète — Trefethen).

> [!ml] Сигнали й керування: перетворення Лапласа і z-перетворення
> Передатна функція лінійної системи $H(s)=\frac{N(s)}{D(s)}$ — раціональний дріб. Розклад на простіші дроби дає імпульсну характеристику: $\frac{a}{s-c}\leftrightarrow ae^{ct}$, $\frac{a}{(s-c)^k}\leftrightarrow\frac{at^{k-1}}{(k-1)!}e^{ct}$. Стійкість ⇔ усі полюси в лівій півплощині. `scipy.signal.residue` / `residuez` роблять саме теорему 1 і (36). Для дискретних систем (IIR-фільтри) — те саме для $z$-перетворення. Лишки комплексно спряжених полюсів збираються в дійсні затухаючі коливання — це простіші дроби над $\mathbb R$.

> [!ml] Ймовірність і комбінаторика: твірні функції
> Раціональні твірні функції — це рівно лінійні рекуренції зі сталими коефіцієнтами. Розклад на простіші дроби дає явну формулу: з $\frac{1}{1-x-x^2}$ — формула Біне для Фібоначчі; з твірної функції часу поглинання ланцюга Маркова — розподіл часу. Асимптотика коефіцієнтів визначається найменшим за модулем полюсом (аналітична комбінаторика, Флажоле — Седжвік).

> [!ml] Алгебра й CS: поля частки
> Та сама конструкція дає $\mathbb Q$ з $\mathbb Z$, поле $\mathbb Q(i)$ з $\mathbb Z[i]$, $K(x_1,\dots,x_n)$ — у символьних обчисленнях. У базах даних і точних обчисленнях (дроби в Python `fractions.Fraction`, раціональні типи в SQL/Julia) нормалізація до нескоротного вигляду — пропозиція 1: без неї порівняння на рівність вимагало б перехресного множення. Локалізація (обертаємо лише частину елементів) — узагальнення, без якого не обходиться алгебраїчна геометрія.

## Термінологія

| Українською | English | Русский (Винберг) | Français |
|---|---|---|---|
| поле відношень (поле часток) | field of fractions | поле отношений (поле дробей) | corps des fractions |
| нескоротний вигляд | reduced form, lowest terms | несократимый вид | forme irréductible |
| поле раціональних дробів (функцій) | field of rational functions | поле рациональных дробей (функций) | corps des fractions rationnelles |
| правильний дріб | proper fraction | правильная дробь | fraction propre |
| ціла частина | polynomial (integer) part | целая часть | partie entière |
| простіший дріб | partial (simple) fraction | простейшая дробь | élément simple |
| розклад на простіші дроби | partial fraction decomposition | разложение на простейшие дроби | décomposition en éléments simples |
| лишок | residue | вычет | résidu |

> [!verify] Терміни
> Зі скану: «полем отношений (или полем дробей)», «несократимым», «полем рациональных дробей (или рациональных функций)», «правильной», «целой частью», «простейшей». «Лишок» — наше доповнення.

^verify-terms-ratfunc

## Код і тести

- Математика: `src/mathkit/core/ratfunc.py` — нове поняття «раціональний дріб».
  - Поле: `reduce`, `equivalent`, `add`, `mul`, `neg`, `inv`, `evaluate`.
  - Розклад: `is_proper`, `integer_part`, `split_coprime`, `partial_fractions`, `sum_terms`, `residues_simple` (36).
  - Усе працює і над $\mathbb Q$, і над $\mathbb F_p$ (аргумент `p`).
- Тести: `tests/theorems/test_al_03_10_rational_functions.py`.
- Рисунки: `src/mathkit/figures/algebra/al_03_rational_functions.py` (обертова поверхня $|R(z)|$ з полюсами).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch03/RationalFunctions.lean`
> - поле відношень: `Atlas.Al0310.quot_surjective`, `Atlas.Al0310.rat_reduced`, `Atlas.Al0310.ratfunc_num_div_denom`;
> - пропозиції 2–3: `Atlas.Al0310.proposition2`, `Atlas.Al0310.proposition3`;
> - приклад 2: `Atlas.Al0310.example2`; задача 3 при n = 2: `Atlas.Al0310.problem3_n2`.

## Вправи

**1.** (Задача 1 Вінберга.) Доведіть: якщо $\frac{f_1}{g_1}$, $\frac{f_2}{g_2}$ над нескінченним $K$ задають функції, що збігаються в спільній області означення, то $\frac{f_1}{g_1}=\frac{f_2}{g_2}$.

> [!solution]-
> $h=f_1g_2-f_2g_1$ зануляється в усіх точках, де $g_1g_2\ne0$, тобто всюди, крім скінченної кількості. Ненульовий многочлен має скінченно коренів — *[[al.03.02 General properties of polynomial roots#^thm-root-count|§03.02]]*, а $K$ нескінченне ⇒ $h=0$, тобто $(f_1,g_1)\sim(f_2,g_2)$. (Це наслідок теореми 1 §03.07 з $h=g_1g_2$.) Тест `test_problem1_vinberg_functions_determine_fraction`.

**2.** (Задача 2 Вінберга.) Доведіть єдиність розкладу з пропозиції 3, а звідси й з теореми 1.

> [!solution]-
> Нехай $\sum\frac{r_i}{g_i}=0$, $\deg r_i<\deg g_i$. Множимо на $g=\prod g_j$: $\sum_ir_i\prod_{j\ne i}g_j=0$. Кожен доданок, крім $i$-го, ділиться на $g_i$, тож $g_i\mid r_i\prod_{j\ne i}g_j$. Оскільки $(g_i,\prod_{j\ne i}g_j)=1$, маємо $g_i\mid r_i$ — *вправа 2б §03.05* — і $r_i=0$ за степенем. Для теореми 1: доданки зі знаменниками $p,\dots,p^k$ збираються в один правильний $\frac{f}{p^k}$, а запис $f$ за степенями $p$ («цифри» $d_m$) єдиний — як ділення з остачею.

**3.** Розкладіть $\frac{x^3+2}{x^2-1}$ на цілу частину й простіші дроби.

> [!solution]-
> $x^3+2=x(x^2-1)+(x+2)$ ⇒ $q=x$ — *[[#^prop-integer-part|(35)]]*. За (36) з $c=\pm1$, $g'=2x$: $\frac{x+2}{x^2-1}=\frac{3/2}{x-1}+\frac{1/(-2)}{x+1}$. Отже $\frac{x^3+2}{x^2-1}=x+\frac3{2(x-1)}-\frac1{2(x+1)}$.

**4.** Обчисліть $\frac{1}{x(x+1)(x+2)}$ розкладом і знайдіть $\sum_{n\ge1}\frac1{n(n+1)(n+2)}$.

> [!solution]-
> (36): $c=0,-1,-2$, $g'(0)=2$, $g'(-1)=-1$, $g'(-2)=2$ ⇒ $\frac1{2x}-\frac1{x+1}+\frac1{2(x+2)}=\frac12\bigl(\frac1x-\frac1{x+1}\bigr)-\frac12\bigl(\frac1{x+1}-\frac1{x+2}\bigr)$. Обидві суми телескопічні: $\frac12\cdot1-\frac12\cdot\frac12=\frac14$.

**5.** Чому в $\mathbb Q(x)$ немає елемента $y$ з $y^2=x$?

> [!solution]-
> Нехай $y=\frac fg$ нескоротний: $f^2=xg^2$. Порівняємо степені: $2\deg f=1+2\deg g$ — ліва частина парна, права непарна. Отже $K(x)$ — справді нове поле, де $\sqrt x$ треба приєднувати (розширення, гл. 9).

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. $1/(x^n-1)$ (задача 3 Вінберга)

Доведіть: $\displaystyle\frac1{x^n-1}=\frac1n\sum_{i=0}^{n-1}\frac{\varepsilon_i}{x-\varepsilon_i}$, де $\varepsilon_i$ — комплексні корені $n$-го степеня з 1.

> [!solution]- Розв'язок
> 1. $g=x^n-1=\prod(x-\varepsilon_i)$, корені прості: $g'=nx^{n-1}\ne0$ у них — *[[al.01.04 The field of complex numbers#^thm-roots|корені з 1]]*.
> 2. За (36) з $f=1$: коефіцієнт при $\frac1{x-\varepsilon_i}$ дорівнює $\frac1{g'(\varepsilon_i)}=\frac1{n\varepsilon_i^{n-1}}$ — *[[#^ex-36|приклад 1]]*.
> 3. $\varepsilon_i^n=1$ ⇒ $\varepsilon_i^{n-1}=\varepsilon_i^{-1}$ ⇒ коефіцієнт $=\frac{\varepsilon_i}n$.
> 4. Перевірка: $\sum\varepsilon_i/n=0$ — коефіцієнт при $x^{n-1}$ у чисельнику $\sum\varepsilon_i\prod_{j\ne i}(x-\varepsilon_j)$ має дорівнювати 0, бо чисельник — 1.
>
> **Відповідь:** доведено. Лишки $\varepsilon_i/n$ — вектори вздовж радіусів. Застосування: $\sum_{k\in\mathbb Z}\frac1{(k+a)^n}$-подібні суми і ДПФ (дискретне перетворення Фур'є «живе» на $\varepsilon_i$). Lean `Atlas.Al0310.problem3_n2` (випадок $n=2$); тест `test_problem3_one_over_xn_minus_1` для $n=2..6$.
>
> ![[al.03.10-residues.svg]]

### Задача 2. $1/(x^p-x)$ над $\mathbb Z_p$ (задача 4 Вінберга)

Розкладіть на простіші дроби над $\mathbb Z_p$ дріб $\frac1{x^p-x}$.

> [!solution]- Розв'язок
> 1. $x^p-x=\prod_{a\in\mathbb Z_p}(x-a)$: усі $a$ — корені (мала теорема Ферма, *[[al.01.05 Residue rings#^prop-fermat|§01.05]]*), їх $p$ = степеню — *[[al.03.02 General properties of polynomial roots#^thm-root-count|§03.02]]*.
> 2. Корені прості, тож за (36): коефіцієнт при $\frac1{x-a}$ дорівнює $\frac1{g'(a)}$ — *[[#^ex-36|приклад 1]]*.
> 3. $g'=px^{p-1}-1=-1$ у $\mathbb Z_p[x]$. Отже кожен коефіцієнт дорівнює $-1$.
>
> **Відповідь:** $\displaystyle\frac1{x^p-x}=-\sum_{a\in\mathbb Z_p}\frac1{x-a}$. Над $\mathbb Q$ з тими самими коренями $0,\dots,p-1$ коефіцієнти $\frac1{g'(a)}=\frac{(-1)^{p-1-a}}{a!\,(p-1-a)!}$ — різні; над $\mathbb Z_p$ вони «злипаються» в $-1$, бо $a!(p-1-a)!\equiv(-1)^{a+1}$ (Вілсон). Тест `test_problem4_over_fp` для $p=2,3,5,7,11$.
>
> ![[al.03.10-fp.svg]]

### Задача 3. Інтеграл через простіші дроби

Обчисліть $\displaystyle\int_0^\infty\frac{x\,dx}{(x+1)(x^2+1)^2}$.

> [!solution]- Розв'язок
> 1. Розклад — *[[#^ex-2|приклад 2]]*: $-\frac1{4(x+1)}+\frac{x-1}{4(x^2+1)}+\frac{x+1}{2(x^2+1)^2}$.
> 2. Інтегруємо доданки:
>    - $\int-\frac{dx}{4(x+1)}=-\frac14\ln(x+1)$;
>    - $\int\frac{x-1}{4(x^2+1)}dx=\frac18\ln(x^2+1)-\frac14\arctan x$;
>    - $\int\frac{x\,dx}{2(x^2+1)^2}=-\frac1{4(x^2+1)}$;
>    - $\int\frac{dx}{2(x^2+1)^2}=\frac x{4(x^2+1)}+\frac14\arctan x$ (зниження степеня інтегруванням частинами).
> 3. Сума: $F(x)=-\frac14\ln(x+1)+\frac18\ln(x^2+1)+\frac{x-1}{4(x^2+1)}$ — арктангенси скоротились.
> 4. $F(x)=\frac18\ln\frac{x^2+1}{(x+1)^2}+\frac{x-1}{4(x^2+1)}\to\frac18\ln1+0=0$ при $x\to\infty$; $F(0)=-\frac14$.
>
> **Відповідь:** $\frac14$. Тест `test_problem_integral_example2`: `scipy.integrate.quad` дає $0{,}25$ з похибкою $<10^{-10}$, а чисельна похідна $F$ збігається з підінтегральною функцією. Це місток до інтегралів у Шварца (гл. 4).
>
> ![[al.03.10-integral.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p153-example2|приклад 2]], [[#^verify-terms-ratfunc|терміни]].
- [ ] Доведення: [[#^proof-quot|поле відношень]] (транзитивність через цілісність), [[#^prop-reduced|пропозиція 1]], [[#^prop-integer-part|пропозиція 2]], [[#^prop-coprime|пропозиція 3]], [[#^proof-partial|теорема 1]], [[#^ex-36|(36)]].
- [ ] Наші доповнення: контрприклад $\mathbb Z_6$, вправи 4–5, задача 3 (інтеграл).

## Відкриті питання

- #q Задача 2 — чи хотів Вінберг саме формулу $-\sum\frac1{x-a}$, чи ще й зв'язок з $\frac{d}{dx}\ln(x^p-x)$ (логарифмічна похідна: $\frac{g'}{g}=\sum\frac1{x-a}$)?
- #q Локалізація й поле частки в гл. 9 — чи повторить Вінберг конструкцію для кілець лишків многочленів?
