---
type: section
node: an.04.02
src: "schwartz-1 с. 439–489"
created: 2026-12-17
tags: [section]
---

# §04.02 Міри Радона на локально компактному просторі

*Radon measures on a locally compact space* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.01 Riemann integral on the line|§04.01]]

Джерело: Шварц, т. 1, с. 439–489. Сторінки: `uv run mathkit section an.04.02 --render`. Параграф довгий (51 с.), тож нотатка пишеться частинами. **Частина 1** (с. 439–452): означення, приклади, норми, локально компактний випадок, фізика, векторні міри. **Частина 2** (с. 452–465): розбиття одиниці та його наслідки (Урисон, нормальність, склеювання продовжень, розкладні функції, Тітце). **Частина 3** (с. 465–476): носій міри, продовження на функції з некомпактним носієм, склеювання мір. **Частина 4** (с. 476–489): комплексні, дійсні й додатні міри, решітки, теорема 18 і абсолютна мажоранта.

> [!en] In a nutshell
> Schwartz does not start from "measure of a set". A **Radon measure** is a *linear form on continuous functions*: $\mu(\varphi)=\int\varphi\,d\mu$.
> - On a **compact** $X$, a Radon measure is an element of the dual of the Banach space $\mathscr C(X)$ with the sup norm. Its norm is $\|\mu\|=\sup_{|\varphi|\le1}|\mu(\varphi)|$ (IV, 2; 2).
> - Examples: the **Dirac measure** $\delta_{(a)}(\varphi)=\varphi(a)$; **atomic** measures $\sum c_\nu\delta_{(a_\nu)}$ with norm $\sum|c_\nu|$ (7); measures with a **density** $p\,dx$; their sums, with norm $\sum|c_\nu|+\int|p|$ (16).
> - On a **locally compact** $X$ (e.g. $\mathbb R^n$), test functions are continuous with **compact support**, $\mathscr C(X)=\bigcup_K\mathscr C_K(X)$. A Radon measure is a linear form that is continuous on each $\mathscr C_K(X)$, with **local norms** $\|\mu\|_K$. The total norm may be $+\infty$: $e^{x^2}dx$ is a perfectly good Radon measure on $\mathbb R$.
> - Point masses, surface and line densities in physics are Radon measures. **Vector measures** take values in a normed space. The norm depends on the scalar field: $\delta_{(a)}+i\delta_{(b)}$ has norm 2 over $\mathbb C$ and $\sqrt2$ over $\mathbb R$.
> - **Partition of unity** (Theorem 11): on a locally compact space countable at infinity, every open cover has a subordinate, locally finite family $\alpha_i\ge0$ with $\sum\alpha_i=1$, of class $C^m$ on manifolds. It is built from *bump functions* $e^{-1/(\eta^2-|x-a|^2)}$ and an *exhaustion* by compact shells. Corollaries: Urysohn functions, normality, gluing of local extensions, density of finite-rank functions, and the Tietze extension theorem.
> - The **support** of $\mu$ is the complement of the largest open set where $\mu$ vanishes (Theorem 13: vanishing is local). $\mu(\varphi)$ depends only on $\varphi|_{\operatorname{supp}\mu}$ (13₂). Measures with finite support are finite sums of Dirac masses. The support of $\sum c_\nu\delta_{(a_\nu)}$ is the closure of the atoms — it can be a whole interval.
> - A measure can be applied to $\varphi$ with non-compact support if $\operatorname{supp}\mu\cap\operatorname{supp}\varphi$ is compact (Theorem 16); e.g. the total mass $\mu(1)$. Measures **glue** from local pieces that agree on overlaps (Theorem 17, a sheaf property).
> - **Real** measures satisfy $\mu=\bar\mu$; every complex measure splits as $\mu_1+i\mu_2$. A **positive** measure has $|\mu(\varphi)|\le\mu(|\varphi|)$, and its norm is a sup over $0\le\varphi\le1$.
> - **Theorem 18:** real measures form a *Dedekind complete vector lattice*. $\mu^+(\varphi)=\sup_{0\le\psi\le\varphi}\mu(\psi)$ (the Jordan decomposition $\mu=\mu^+-\mu^-$), $|\mu|=\mu^++\mu^-$, $\|\mu\|=\||\mu|\|$. Continuous functions are *not* a complete lattice; their dual is. A measure with values in an infinite-dimensional Banach space may have no absolute majorant (no total variation).

## Навіщо цей розділ

У §04.01 інтеграл — це число $\int_a^bf$, яке функції ставить у відповідність ступінчаста конструкція Рімана. Шварц робить різкий поворот: **інтеграл — це лінійна форма** на функціях, і будь-яку (неперервну в потрібному сенсі) лінійну форму на неперервних функціях оголошуємо мірою. Міра Лебега $dx$, точкова маса $\delta_{(a)}$, розподіл заряду на поверхні — усе це однаковою мірою «інтеграли». Різниця лише в тому, на чому зосереджена маса. Так думає функціональний аналіз (теорема Ріса — Маркова: на компакті міри Радона — це спряжений простір до $C(X)$), і так написаний наступний крок Шварца — теорія розподілів, де пробні функції ще гладші.

Для читача, що знає міри Лебега «через множини», варто тримати в голові словник: міра множини $A$ — це $\mu(\chi_A)$. Але $\chi_A$ розривна, тому її значення доведеться *здобути* граничним переходом (§04.03). Шварц спершу вивчає міри на неперервних функціях, де все конкретно, і лише потім продовжує. Для нас це також ближче до практики. Емпіричний розподіл даних — атомарна міра $\frac1N\sum\delta_{(x_i)}$. Квадратурна формула — атомарна міра, що наближає $dx$. Відстані між розподілами в ML (повна варіація, Вассерштейн, MMD) — це норми $\sup_\varphi|\mu(\varphi)-\nu(\varphi)|$ по різних класах пробних функцій.

Що варто винести з частини 1:
1. Міра — це $\varphi\mapsto\mu(\varphi)$, лінійна й неперервна. На локально компактному $X$ неперервна на кожному $\mathscr C_K(X)$, а не на всьому $\mathscr C(X)$.
2. Норми: $\|\sum c_\nu\delta_{(a_\nu)}+p\,dx\|=\sum|c_\nu|+\int|p|$, і функцію-свідка будуємо явно.
3. Атом на межі компакта $K$ невидимий для $\|\mu\|_K$. Загальна норма $\|\mu\|$ може бути $+\infty$. Норма залежить від поля скалярів.

І з частини 2:

4. Розбиття одиниці ріже функцію на шматки з малими носіями: $\varphi=\sum\alpha_i\varphi$. Будується з гладких шапочок і вичерпання компактами; працює, бо сума локально скінченна.
5. Усі «теореми існування неперервних функцій» (Урисон, Тітце, склеювання) — це опуклі комбінації локальних даних з вагами $\alpha_i$. Тому вони не збільшують sup-норму.

І з частини 3:

6. Носій — доповнення до найбільшої відкритої множини, де $\mu=0$; $\mu(\varphi)$ залежить лише від $\varphi$ на носії. Носій топологічний: у атомарної міри це може бути відрізок.
7. Розбиття одиниці робить «бути нулем» і «бути рівними» локальними властивостями. Звідси продовження на некомпактні носії і склеювання мір з локальних шматків.

І з частини 4:

8. Дійсні міри впорядковані: $\mu\ge0$ означає $\mu(\varphi)\ge0$ для $\varphi\ge0$. Для додатної міри норму видно на функціях $0\le\varphi\le1$.
9. Кожна дійсна міра — різниця двох додатних, $\mu=\mu^+-\mu^-$, мінімальним способом (розклад Жордана), і $\|\mu\|=\|\mu^+\|+\|\mu^-\|$. Простір мір — повна решітка, хоча простір неперервних функцій — ні.

## Розбір

### Міра Радона на компактному просторі (с. 439–440)

Нехай $X$ — компактний топологічний простір, $\mathscr C(X)$ — неперервні скалярні функції на $X$ (Шварц раніше писав $(\mathbb K^X)_c$; майже завжди $\mathbb K=\mathbb C$). Кожна $\varphi\in\mathscr C(X)$ обмежена ([[an.02.08 Continuous functions on compact spaces#^thm-extreme-value|теорема 29]]). Тому $|||\varphi|||=\sup_X|\varphi|$ — норма, збіжність у ній — рівномірна. З цією нормою $\mathscr C(X)$ — банахів простір ([[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach|наслідок теореми 64]]).

> [!def] Міра Радона на компакті · с. 440 · *Radon measure on a compact space*
> **Міра Радона** на компактному $X$ — елемент спряженого простору $\mathscr C'(X)$: лінійна форма $\mu:\varphi\mapsto\mu(\varphi)$,
> $$\mu(\varphi_1+\varphi_2)=\mu(\varphi_1)+\mu(\varphi_2),\quad\mu(k\varphi)=k\mu(\varphi),\tag{IV, 2; 1}$$
> неперервна: еквівалентно, $\varphi_n\to0$ рівномірно $\Rightarrow\mu(\varphi_n)\to0$, або
> $$|\mu(\varphi)|\le\|\mu\|\,|||\varphi|||,\qquad\|\mu\|=\sup_{|||\varphi|||\le1}|\mu(\varphi)|.\tag{IV, 2; 2}$$
> Сума й добуток на скаляр — поточкові: $(\mu+\nu)(\varphi)=\mu(\varphi)+\nu(\varphi)$ (3), $(k\mu)(\varphi)=k\mu(\varphi)$ (4). Інші записи: $\mu\cdot\varphi$, $\langle\mu,\varphi\rangle$, $\int_X\varphi\,d\mu$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-dual|спряжений простір]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded|неперервність ⇔ обмеженість]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-sup-norm|sup-норма]]

^def-radon-compact

$\mathscr C'(X)$ з нормою (2) — банахів простір як спряжений до нормованого ([[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete|теорема 50]]: $\mathcal L(E;F)$ повний, якщо $F=\mathbb C$ повний). Еквівалентність двох форм неперервності — це звичайне «лінійне відображення неперервне ⇔ обмежене» з §02.13.

> [!verify] с. 439–440: (IV, 2; 1)–(IV, 2; 4)
> Звірте: $\mu(\varphi_1+\varphi_2)=\mu(\varphi_1)+\mu(\varphi_2)$, $\mu(k\varphi)=k\mu(\varphi)$ при $k\in\mathbb K$ (1); $|\mu(\varphi)|\le\|\mu\|\,|||\varphi|||$ і $\|\mu\|=\sup_{|||\varphi|||\le1}|\mu(\varphi)|$ (2); (3), (4). Виноска 1 на с. 439: зміна позначення $(\mathbb K^X)_c\to\mathscr C(X)$, бо далі $X$ не компактний.

^verify-p440-def

### Приклади на компакті (с. 440–446)

**Міра Дірака.** $\delta_{(a)}(\varphi)=\varphi(a)$ (IV, 2; 5) — «одинична маса в точці $a$». У векторному просторі $\delta$ без індексу означає $\delta_{(0)}$. Очевидно $|\delta_{(a)}(\varphi)|\le|||\varphi|||$, і $\varphi\equiv1$ дає рівність: $\|\delta_{(a)}\|=1$.

> [!thm] Атомарна міра і її норма · с. 441–442 · *Atomic measure*
> Нехай $a_\nu\in X$, $c_\nu\in\mathbb C$, $\sum_\nu|c_\nu|<\infty$. Тоді
> $$\Bigl(\sum_\nu c_\nu\delta_{(a_\nu)}\Bigr)(\varphi)=\sum_\nu c_\nu\varphi(a_\nu)\tag{IV, 2; 6}$$
> — міра Радона (**атомарна**, *atomic*). Якщо всі $a_\nu$ **різні**, то
> $$\Bigl\|\sum_\nu c_\nu\delta_{(a_\nu)}\Bigr\|=\sum_\nu|c_\nu|.\tag{IV, 2; 7}$$
> Запис $\sum$ коректний: ряд $\sum c_\nu\delta_{(a_\nu)}$ нормально збігається в $\mathscr C'(X)$, і його сума діє за формулою (6) (IV, 2; 11).
>
> *Спирається на:* [[#^def-radon-compact|міра на компакті]] · [[an.02.14 Series in normed spaces#^thm-absolute|теорема 55]] · [[an.02.14 Series in normed spaces#^thm-linear-series|теорема 60]]

^thm-atomic

> [!proof]- Доведення
> 1. **Ряд (6) збігається** для кожної $\varphi$: $|c_\nu\varphi(a_\nu)|\le|c_\nu|\,|||\varphi|||$, ряд мажорується збіжним — *абсолютна збіжність у $\mathbb C$ ([[an.02.14 Series in normed spaces#^thm-absolute|теорема 55]])*. Лінійність по $\varphi$ — почленно.
> 2. **Оцінка зверху** (IV, 2; 7₂): при $|||\varphi|||\le1$ маємо $|\mu(\varphi)|\le\sum|c_\nu|$ — *нерівність трикутника для ряду*. Отже $\mu$ неперервна і $\|\mu\|\le\sum|c_\nu|$.
> 3. **Оцінка знизу.** Дано $\varepsilon>0$. Беремо скінченне $J$ з $\sum_{\nu\in J}|c_\nu|\ge\sum_\nu|c_\nu|-\varepsilon/2$ — *означення суми ряду з додатними членами*.
> 4. Беремо неперервну $\varphi$ з $|\varphi|\le1$ і $\varphi(a_\nu)=\bar c_\nu/|c_\nu|$ при $\nu\in J$ — *можливо, бо точки $a_\nu$ різні; див. прогалину нижче*. Тоді $c_\nu\varphi(a_\nu)=|c_\nu|$ і
> $$\mu(\varphi)=\sum_{\nu\in J}|c_\nu|+\sum_{\nu\notin J}c_\nu\varphi(a_\nu).\tag{IV, 2; 8}$$
> 5. Другий доданок за модулем $\le\sum_{\nu\notin J}|c_\nu|\le\varepsilon/2$ — *п. 3*. Тому
> $$|\mu(\varphi)|\ge\Bigl(\sum|c_\nu|-\tfrac\varepsilon2\Bigr)-\tfrac\varepsilon2=\sum|c_\nu|-\varepsilon.\tag{IV, 2; 9–10}$$
> 6. $\|\mu\|\ge|\mu(\varphi)|\ge\sum|c_\nu|-\varepsilon$ для кожного $\varepsilon>0$ — *$|||\varphi|||\le1$ і (2)*. Разом з п. 2 — рівність (7).
> 7. **Запис $\sum$.** $\|c_\nu\delta_{(a_\nu)}\|=|c_\nu|$ — *(7) для одного атома*. Тож ряд $\sum c_\nu\delta_{(a_\nu)}$ нормально (абсолютно) збіжний у банаховому $\mathscr C'(X)$ і має суму $\mu_1$ — *теорема 55*. Відображення $\nu\mapsto\nu(\varphi)$ — неперервна лінійна форма на $\mathscr C'(X)$, тож переставляється з сумою: $\mu_1(\varphi)=\sum c_\nu\varphi(a_\nu)=\mu(\varphi)$ — *[[an.02.14 Series in normed spaces#^thm-linear-series|теорема 60]]*.

^proof-atomic

> [!gap] Існування $\varphi$ з заданими значеннями в скінченній кількості точок
> Крок 4 потребує неперервної $\varphi$ на компакті $X$, $|\varphi|\le1$, з наперед заданими значеннями $z_\nu$ ($|z_\nu|=1$) у різних точках $a_\nu$, $\nu\in J$. Шварц у виносці робить це для $X=[a,b]$ кусково-афінною функцією. Для довільного компакта відсилає до наслідку 3 теореми 11 (розбиття одиниці, частина 2). Для **метричного** $X$ ось явна конструкція. Нехай $r$ — половина мінімальної відстані між точками $a_\nu$, $\nu\in J$. Покладемо
> $$\varphi(x)=\sum_{\nu\in J}z_\nu\max\Bigl(0,\,1-\frac{d(x,a_\nu)}r\Bigr).$$
> Доданки мають попарно неперетинні носії — кулі $B(a_\nu,r)$. Тому в кожній точці ненульовий не більше ніж один доданок, $|\varphi|\le1$ і $\varphi(a_\nu)=z_\nu$. Неперервність — бо $x\mapsto d(x,a)$ неперервна. Код: `radon.norm_witness` будує саме таку функцію (на прямій — «шапочки»).
>
> Умова «$a_\nu$ різні» потрібна: $\delta_{(a)}-\delta_{(a)}=0$, а $\sum|c_\nu|=2$. Тест `test_atomic_norm_needs_distinct_points`.

^gap-atomic

**Міра Лебега на відрізку.** На $X=[a,b]$ інтеграл Рімана $\varphi\mapsto\int_{[a,b]}\varphi(x)\,dx$ — міра Радона. З (IV, 1; 19) ([[an.04.01 Riemann integral on the line#^thm-norm|теорема 5 §04.01]]) $\|\cdot\|\le b-a$, а $\varphi\equiv1$ дає рівність: норма дорівнює $b-a$. Загальніше, для комплексної $p$, інтегровної за Ріманом,
$$\mu(\varphi)=\int_{[a,b]}p(x)\varphi(x)\,dx\tag{IV, 2; 12}$$
— **міра з густиною** $p$ відносно $dx$, позначення $p\,dx$ або $p(x)\,dx$. Такі міри — **розсіяні** (*diffuse*): точкових мас у них немає. Загальну міру пишуть $d\mu$, а $\mu(\varphi)$ — **інтеграл** $\varphi$ **за мірою** $\mu$:
$$\int_X\varphi(x)\,d\mu(x),\qquad\int_X\varphi\,d\mu,\qquad\int_X\varphi\,\mu.\tag{IV, 2; 13}$$
У виносці Шварц зауважує, що запис $dx$ логічно незграбний: $x$ — лише змінна інтегрування. Коректніше «міра $1(x)\,dx$» або «міра $\varphi\mapsto\int\varphi(x)\,dx$».

> [!thm] Норма суми атомарної і розсіяної мір · с. 443–445 · *Norm of Σcδ + p dx*
> Для
> $$\mu(\varphi)=\sum_\nu c_\nu\varphi(a_\nu)+\int_{[a,b]}p(x)\varphi(x)\,dx,\qquad\mu=\sum_\nu c_\nu\delta_{(a_\nu)}+p\,dx\tag{IV, 2; 14–15}$$
> з різними $a_\nu\in[a,b]$, $\sum|c_\nu|<\infty$ і $p$, інтегровною за Ріманом:
> $$\|\mu\|=\sum_\nu|c_\nu|+\int_{[a,b]}|p(x)|\,dx.\tag{IV, 2; 16}$$
>
> *Спирається на:* [[#^thm-atomic|атомарна міра]] · [[an.04.01 Riemann integral on the line#^def-integrable|інтегровність за Ріманом]] · [[an.04.01 Riemann integral on the line#^thm-norm|теорема 5 §04.01]]

^thm-norm-sum

> [!proof]- Доведення
> 1. **$\le$:** $|\mu(\varphi)|\le\sum|c_\nu|\,|\varphi(a_\nu)|+\int|p||\varphi|\le\sum|c_\nu|+\int|p|$ при $|\varphi|\le1$ — *нерівність трикутника і теорема 5 §04.01*.
> 2. **Вибір $J$ і $q$.** Дано $\varepsilon>0$. Беремо скінченне $J$ з $\sum_{\nu\notin J}|c_\nu|\le\varepsilon/6$. Беремо ступінчасту $q$ з $\int|p-q|\le\varepsilon/6$ (16₂) — *означення інтегровності за Ріманом ([[an.04.01 Riemann integral on the line#^def-integrable|§04.01]])*.
> 3. **Розбиття.** $d_0=a<d_1<\dots<d_n=b$ — точки розбиття для $q$ разом із точками $a_\nu$, $\nu\in J$; $q=q_i$ на $]d_i,d_{i+1}[$. Беремо $[d_i',d_{i+1}'']\subset\,]d_i,d_{i+1}[$ такі, що
> $$\sum_{i=0}^{n-1}|q_i|\bigl((d_i'-d_i)+(d_{i+1}-d_{i+1}'')\bigr)\le\frac\varepsilon6\tag{IV, 2; 16₃}$$
> — *відступи можна взяти як завгодно малими*.
> 4. **Функція $\varphi$:** $\bar q_i/|q_i|$ на $[d_i',d_{i+1}'']$; $\bar c_\nu/|c_\nu|$ у точці $d_i=a_\nu$, $\nu\in J$; афінна на решті. Тоді $|\varphi|\le1$ — *афінна інтерполяція між точками одиничного круга лишається в ньому*.
> 5. **Атоми:** $\bigl|\sum c_\nu\varphi(a_\nu)-\sum|c_\nu|\bigr|\le\frac{2\varepsilon}6$ (16₅). У розбитті трьох доданків (16₄) середній дорівнює 0 (бо $c_\nu\varphi(a_\nu)=|c_\nu|$ на $J$), а крайні $\le\varepsilon/6$ кожен — *п. 2*.
> 6. **Густина** (16₆–16₇): $\bigl|\int p\varphi-\int|p|\bigr|\le\bigl|\int(p-q)\varphi\bigr|+\bigl|\int q\varphi-\int|q|\bigr|+\bigl|\int|q|-\int|p|\bigr|$. Крайні доданки $\le\varepsilon/6$ — *(16₂) і $||q|-|p||\le|q-p|$*. Середній: $q\varphi=|q|$ на $[d_i',d_{i+1}'']$, а на решті $|q\varphi-|q||\le2|q_i|$. Отже він $\le2\varepsilon/6$ — *(16₃)*. Разом $\le2\varepsilon/3$.
> 7. **Підсумок:** $\bigl|\mu(\varphi)-(\int|p|+\sum|c_\nu|)\bigr|\le\frac\varepsilon3+\frac{2\varepsilon}3=\varepsilon$ (16₈) — *пп. 5–6*. Тому $\|\mu\|\ge\sum|c_\nu|+\int|p|-\varepsilon$ для всіх $\varepsilon$.

^proof-norm-sum

![[an.04.02-norm-witness.webp]]

Функція-свідок — центральний прийом частини: щоб знайти норму міри, будуємо $\varphi$ з $|\varphi|\le1$, яка «вирівнює фазу» міри, $\varphi\approx\overline{d\mu}/|d\mu|$. Анімація показує дійсний випадок: $\varphi\approx\operatorname{sgn}p$ з переходами біля точок розбиття і $\varphi=\operatorname{sgn}c_\nu$ в атомах. Тест `test_norm_eq16` (hypothesis, комплексні $c_\nu$ і $p$).

![[an.04.02-atomic-diffuse.svg]]

Звідси наслідок, який Шварц формулює окремо: **міра з густиною $p$ не змінюється, якщо змінити $p$ у скінченній кількості точок**. Різні густини можуть давати ту саму міру. Lean: `Atlas.An0402.density_finite_change`; тест `test_density_changed_at_finitely_many_points`. Пізніше (§04.03) «скінченна кількість» розшириться до «множини міри нуль».

**Приклад 3.** На паралелепіпеді $X=\prod[a_i,b_i]\subset\mathbb R^n$ міра $dx=dx_1\cdots dx_n$:
$$\varphi\mapsto\int\cdots\int_{\prod[a_i,b_i]}\varphi(x_1,\dots,x_n)\,dx_1\cdots dx_n,\tag{IV, 2; 17}$$
з нормою $\prod(b_i-a_i)$ — об'єм. Кратні інтеграли буде обґрунтовано в §04.08. Поки що досить, що повторний інтеграл неперервної функції — міра Радона.

> [!verify] с. 440–446: (5)–(17)
> Звірте (6): $\bigl(\sum c_\nu\delta_{(a_\nu)}\bigr)\cdot\varphi=\sum c_\nu\varphi(a_\nu)$; (7) — норма $=\sum|c_\nu|$ **при різних** $a_\nu$; (8)–(10) з $\varepsilon/2$; (11). Приклад 2: (12), «норма такої міри дорівнює $b-a$». (13)–(16): $\sum|c_\nu|+\int_{[a,b]}|p(x)|\,dx$; вибір $\varepsilon/6$ у (16₂), (16₃); підсумкові $2\varepsilon/3$ (16₇) і $\varepsilon$ (16₈). Посилання «(III, 2; 14)» у тексті перед (16₈) — я розумію його як нерівність трикутника для модуля. Перевірте, що там справді вона. (17) і норма $\prod(b_i-a_i)$.

^verify-p441-norms

### Міри на локально компактному просторі (с. 446–450)

Пряма $\mathbb R$ не компактна, але $\varphi\mapsto\varphi(a)$ і $\varphi\mapsto\int\varphi\,dx$ мають сенс, якщо в $\varphi$ **компактний носій**. Тому Шварц переходить до [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локально компактних]] просторів.

> [!def] Простори $\mathscr C(X)$ і $\mathscr C_K(X)$ · с. 446–447 · *Continuous functions with compact support*
> Для локально компактного $X$: $\mathscr C(X)$ — неперервні скалярні функції на **всьому** $X$ з компактним носієм. Для компакта $K\subset X$: $\mathscr C_K(X)$ — ті, у кого носій у $K$, тобто $\varphi=0$ на $\complement K$. Тоді $\varphi=0$ і на межі $K$ — *кожна точка межі — границя точок з $\complement K$, а $\varphi$ неперервна*. Маємо $\mathscr C(X)=\bigcup_K\mathscr C_K(X)$. Кожен $\mathscr C_K(X)$ з sup-нормою — **банахів** простір.
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локально компактний простір]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach|наслідок 3 теореми 65]] · [[an.02.11 Complete metric spaces#^thm-closed-complete|теорема 43]]

^def-ck

Банаховість $\mathscr C_K(X)$: це замкнений підпростір банахового $(\mathbb K^X)_{cb}$. Якщо $\varphi_n\in\mathscr C_K$ рівномірно прямують до $\varphi$, то з $\varphi_n=0$ на $\complement K$ маємо $\varphi=0$ там само. Замкнений підпростір повного — повний ([[an.02.11 Complete metric spaces#^thm-closed-complete|теорема 43]]). Шварц застерігає: не плутати $\mathscr C_K(X)$ і $\mathscr C(K)$. Функція $\varphi_1$ з рис. 13 лежить у $\mathscr C([a,b])$, але, продовжена нулем, має розриви в $a$ і $b$. Функція $\varphi_2$ з рис. 14 лежить у $\mathscr C_{[a,b]}(\mathbb R)$.

![[an.04.02-ck-vs-c.svg]]

> [!def] Міра Радона на локально компактному просторі · с. 447–448 · *Radon measure on a locally compact space*
> **Міра Радона** на локально компактному $X$ — лінійна форма $\mu$ на $\mathscr C(X)$, сужена якої на **кожен** $\mathscr C_K(X)$ ($K$ — компакт) неперервна. Тобто: якщо носії $\varphi_n$ лежать в одному компакті $K$ і $\varphi_n\to0$ рівномірно, то $\mu(\varphi_n)\to0$. Еквівалентно, для кожного $K$ є **локальна норма**
> $$|\mu(\varphi)|\le\|\mu\|_K\,|||\varphi|||\quad(\varphi\in\mathscr C_K(X)),\qquad\|\mu\|_K=\sup_{\varphi\in\mathscr C_K(X),\ |||\varphi|||\le1}|\mu(\varphi)|.\tag{IV, 2; 18}$$
> **Норма** міри $\|\mu\|=\sup_K\|\mu\|_K=\sup_{\varphi\in\mathscr C(X),\,|||\varphi|||\le1}|\mu(\varphi)|\in[0,+\infty]$ (IV, 2; 19). Простір мір позначають $\mathscr C'(X)$.
>
> *Спирається на:* [[#^def-ck|𝒞_K(X)]] · [[#^def-radon-compact|міра на компакті]]

^def-radon

> [!gap] Чому не sup-норма на всьому $\mathscr C(X)$
> Шварц коротко каже: sup-норму можна ввести на $\mathscr C(X)$, але простір не буде банаховим, і «це не та норма, що нас цікавить». Обидві причини видно на $X=\mathbb R$.
> - **Неповнота.** $\varphi_n(x)=e^{-x^2}\cdot\min(1,\max(0,n+1-|x|))$ (обрізка гауссіани поза $[-n-1,n+1]$) — фундаментальна в sup-нормі: $|||\varphi_n-\varphi_m|||\le e^{-\min(n,m)^2}$. Але її рівномірна границя $e^{-x^2}$ не має компактного носія. Тест `test_c_r_sup_norm_not_complete`.
> - **Найголовніша міра була б розривна.** $\varphi_n=\frac1n\cdot$ трапеція висоти 1 на $[0,n^2]$: $|||\varphi_n|||=\frac1n\to0$, а $\int\varphi_n\,dx\approx n\to\infty$. Отже $dx$ **не** неперервна на $(\mathscr C(\mathbb R),|||\cdot|||)$. Вона неперервна лише на кожному $\mathscr C_K$, бо там носії не «розповзаються». Тест `test_dx_not_continuous_in_sup_norm_on_c_r`.
>
> Тому в означенні неперервність лише на кожному $\mathscr C_K(X)$. Правильна топологія на $\mathscr C(X)$ — індуктивна границя просторів $\mathscr C_K(X)$, і міри Радона — це рівно її спряжений. Шварц цю топологію свідомо не вводить. У теорії розподілів так само влаштований $\mathscr D(\Omega)$.

^gap-topology

**Приклади на локально компактному просторі** (с. 448–449).

1. $\delta_{(a)}$ — міра Радона. $\sum c_\nu\delta_{(a_\nu)}$ — теж, якщо ряд $\sum|c_\nu|$ **локально збіжний**: $\sum_{a_\nu\in K}|c_\nu|<\infty$ для кожного компакта $K$. Тоді $\|\mu\|_K\le\sum_{a_\nu\in K}|c_\nu|$. Точніше: кожна $\varphi\in\mathscr C_K(X)$ обнуляється на межі $\dot K$, тож атоми на межі не враховуються, і методом с. 443
$$\|\mu\|_K=\sum_{a_\nu\in\mathring K}|c_\nu|\qquad(\mathring K\text{ — внутрішність }K).$$
2. $dx$ на $\mathbb R$ — **канонічна міра** прямої, або **міра Лебега**, з $\|dx\|_{[a,b]}=b-a$. Якщо $p$ **локально інтегровна за Ріманом** (на кожному обмеженому інтервалі), то $p\,dx$ — міра Радона, і $p$ — її **густина** відносно міри Лебега. Причому $\|p\,dx\|_{[a,b]}=\int_{[a,b]}|p|\,dx$.

> [!gap] Атом на межі компакта і супремум, що не досягається
> Формула $\|\mu\|_K=\sum_{\mathring K}|c_\nu|$ спершу дивує: $\|\delta_{(0)}\|_{[0,1]}=0$! Але це правильно: будь-яка $\varphi\in\mathscr C_{[0,1]}(\mathbb R)$ має $\varphi(0)=0$, тож $\delta_{(0)}(\varphi)=0$. Водночас для $\mathscr C([0,1])$ (функції на самому компакті) $\|\delta_{(0)}\|=1$. Тест `test_atom_on_boundary_is_invisible`.
>
> Звідси й тонкість у прикладі 2: $\|p\,dx\|_{[a,b]}=\int|p|$ **не** випливає прямо з (16), бо свідок з доведення (16) не обнуляється в $a$, $b$. Шварц (с. 449) лагодить це так. Беремо $a<a'<b'<b$ з $\int_{[a,a']}|p|+\int_{[b',b]}|p|\le\varepsilon/3$, будуємо свідка на $[a',b']$ і продовжуємо афінно до нуля в $a$, $b$. Похибка — $2\varepsilon/3+\varepsilon/3=\varepsilon$. Наслідок: для $dx$ супремум $\|dx\|_{[a,b]}=b-a$ **не досягається** на $\mathscr C_{[a,b]}(\mathbb R)$ — трапеції лише наближаються. Тест `test_lebesgue_norm_b_minus_a`.

^gap-boundary

Оскільки носії пробних функцій компактні, густина $p$ може рости на нескінченності як завгодно швидко: $e^{x^2}dx$ і навіть $e^{e^{x^2}}dx$ — міри Радона на $\mathbb R$. У них усі $\|\mu\|_K<\infty$, але $\|\mu\|=+\infty$. Тому $\|\cdot\|$ — не норма на $\mathscr C'(X)$, і $\mathscr C'(X)$ — лише векторний простір. **Обмежені** міри ($\|\mu\|<\infty$) утворюють банахів простір.

![[an.04.02-local-norms.svg]]

> [!verify] с. 446–450: $\mathscr C_K(X)$, означення, (18), (19)
> Звірте означення (курсивом на с. 447): лінійна форма на $\mathscr C(X)$, сужена якої на кожен $\mathscr C_K(X)$ неперервна. (18): $|\mu(\varphi)|\le\|\mu\|_K|||\varphi|||$ для $\varphi\in\mathscr C_K(X)$. Приклад 1: $\|\mu\|_K\le\sum_{a_\nu\in\mathring K}|c_\nu|$ і рівність. Приклад 2: «канонічна міра», «міра Лебега»; $\|\mu\|_{[a,b]}=\int_{[a,b]}|p(x)|dx$ з $\varepsilon/3$. Приклади густин $e^{x^2}$, $e^{e^{x^2}}$. (19): $\|\mu\|=\sup_{\varphi\in\mathscr C(X),\,|||\varphi|||\le1}|\mu(\varphi)|$.

^verify-p447-locally-compact

### Механіка й фізика (с. 450)

Розподіли мас і зарядів у евклідовому просторі $E$ — природні міри Радона. Точкова маса $m$ у точці $a$ — це $m\delta_{(a)}$, точковий заряд — $e\delta_{(a)}$. Розподіл з об'ємною густиною $p(x)$ — це $p\,dx$ (в координатах $p(x,y,z)\,dx\,dy\,dz$). Заряд на замкненій поверхні $\Sigma$ класу $C^1$ з поверхневою густиною $p$:
$$\mu(\varphi)=\int_\Sigma\varphi(x)p(x)\,dS\qquad(p\,dS),\tag{IV, 2; 20}$$
на замкненій кривій $L$ класу $C^1$ з лінійною густиною $p$:
$$\mu(\varphi)=\int_L\varphi(x)p(x)\,ds\qquad(p\,ds).\tag{IV, 2; 21}$$
Поверхневі інтеграли буде означено в §10. Фізичний сенс $\mu(\varphi)$: повна маса — $\mu(1)$ (на компактному носії міри), центр мас — $\mu(x)/\mu(1)$, потенціал у точці $y$ — значення $\mu$ на функції $x\mapsto1/|x-y|$ (у просторі) або $\ln(1/|x-y|)$ (на площині). Ці функції не мають компактного носія і мають особливість. Як застосовувати до них міру — тема «продовження міри» в частині 2. Поки що працюємо з мірами з компактним носієм і $y$ поза носієм.

![[an.04.02-physics.svg]]

> [!verify] с. 450: (20), (21)
> Звірте: $\mu(\varphi)=\int_\Sigma\varphi(x)p(x)\,dS$ (20), $p\,dS$; $\mu(\varphi)=\int_L\varphi(x)p(x)\,ds$ (21), $p\,ds$; вимога «замкнена поверхня (крива) класу $C^1$»; виноска про §10.

^verify-p450-physics

### Векторні міри; дійсні й комплексні міри (с. 450–452)

> [!def] Векторна міра · с. 450–451 · *Vector-valued measure*
> Нехай $\vec E$ — нормований векторний простір. **Міра на $X$ зі значеннями в $\vec E$** — лінійне відображення $\vec\mu:\mathscr C(X)\to\vec E$, сужена якого на кожен $\mathscr C_K(X)$ неперервна. Норми $\|\vec\mu\|_K$, $\|\vec\mu\|$ — як для скалярних. Приклади (для повного $\vec E$): $\sum\vec c_\nu\delta_{(a_\nu)}$ з $\sum_{a_\nu\in K}\|\vec c_\nu\|<\infty$ і $\vec p(x)\,dx$ з локально інтегровною за Ріманом $\vec p$. Причому
> $$\Bigl\|\sum\vec c_\nu\delta_{(a_\nu)}\Bigr\|_K\le\sum_{a_\nu\in K}\|\vec c_\nu\|,\qquad\|\vec p\,dx\|_{[a,b]}\le\int_{[a,b]}\|\vec p(x)\|\,dx.$$
>
> *Спирається на:* [[#^def-radon|міра Радона]] · [[an.02.14 Series in normed spaces#^thm-absolute|теорема 55]] · [[an.04.01 Riemann integral on the line#^thm-norm|теорема 5 §04.01]]

^def-vector-measure

> [!gap] Для векторних мір нерівності бувають строгими
> Шварц пише лише $\le$, і недарма. Візьмемо $\vec p(x)=(\cos x,\sin x)$ на $[0,2\pi]$ зі значеннями в $\mathbb R^2$, $\varphi$ — дійсні. Права частина: $\int\|\vec p\|=2\pi$. Ліва: $\sup_\varphi\|\int\varphi\vec p\|=\sup_{|u|=1}\sup_\varphi\langle\int\varphi\vec p,u\rangle=\sup_u\int|\langle\vec p,u\rangle|\,dx=\int_0^{2\pi}|\cos x|\,dx=4$. Свідок — $\varphi=\operatorname{sgn}\cos x$. Причина: напрямок $\vec p$ обертається, і жодна **скалярна** $\varphi$ не може «вирівняти» його в усіх точках одночасно. У (16) $\varphi$ вирівнювала фазу $\bar p/|p|$, бо значення скалярні. Норма $\sup_\varphi\|\vec\mu(\varphi)\|$ векторної міри називається **напівваріацією**, а $\int\|\vec p\|$ — **повною варіацією**. Рівність — якщо $\vec p$ має сталий напрямок. Тести `test_vector_measure_inequality_can_be_strict`, `test_vector_measure_scalar_direction_equality`.

^gap-vector

![[an.04.02-vector-measure.svg]]

**Поле скалярів** (довга виноска с. 451–452). Для комплексного $\vec E$ є два поняття. **$\mathbb C$-міра** — $\mathbb C$-лінійне відображення $\mathscr C(X;\mathbb C)\to\vec E$ на комплексних пробних функціях. **$\mathbb R$-міра** — $\mathbb R$-лінійне відображення $\mathscr C(X;\mathbb R)\to\vec E$ на дійсних. $\mathbb C$-міра $\vec\mu$ дає $\mathbb R$-міру $\vec\mu_{\mathbb R}$ — суження на дійсні функції. Навпаки, $\mathbb R$-міра $\vec\nu$ однозначно продовжується до $\mathbb C$-міри: $\vec\nu_{\mathbb C}(\varphi_1+i\varphi_2)=\vec\nu(\varphi_1)+i\vec\nu(\varphi_2)$. При цьому $(\vec\nu_{\mathbb C})_{\mathbb R}=\vec\nu$, $(\vec\mu_{\mathbb R})_{\mathbb C}=\vec\mu$. Навіть скалярна $\mathbb C$-міра $\mu$ дає $\mathbb R$-міру $\mu_{\mathbb R}$ зі значеннями в $\mathbb C\cong\mathbb R^2$ — тобто векторну.

> [!example] Норми $\mu$ і $\mu_{\mathbb R}$ різні · с. 451–452 · *Norms over ℂ and over ℝ*
> $\mu=\delta_{(a)}+i\delta_{(b)}$, $a\ne b$. На комплексних $\varphi$, $|\varphi|\le1$: $\sup|\varphi(a)+i\varphi(b)|=2$ (взяти $\varphi(a)=1$, $\varphi(b)=-i$). На дійсних: $\sup|\varphi(a)+i\varphi(b)|=\sqrt2$ — значення заповнюють квадрат $[-1,1]+i[-1,1]$.
>
> *Спирається на:* [[#^thm-atomic|(7)]] · [[#^gap-atomic|існування φ із заданими значеннями]]

^ex-complex-real

![[an.04.02-complex-real-norm.svg]]

> [!verify] с. 450–452: векторні міри, виноска про поле скалярів
> Звірте: означення векторної міри (с. 450–451); дві нерівності для норм наприкінці с. 451; виноску: $\vec\nu_{\mathbb C}(\varphi_1+i\varphi_2)=\vec\nu(\varphi_1)+i\vec\nu(\varphi_2)$, $(\vec\nu_{\mathbb C})_{\mathbb R}=\vec\nu$, $(\vec\mu_{\mathbb R})_{\mathbb C}=\vec\mu$; приклад $\delta_{(a)}+i\delta_{(b)}$ з нормами 2 і $\sqrt2$; «почти всегда берут $\mathbb K=\mathbb C$».

^verify-p451-vector

### Розбиття одиниці (с. 452–465)

Далі Шварц на тринадцять сторінок відходить від мір. Причина в тому, що вся подальша робота з мірами Радона — носій міри, склеювання мір, заданих локально, продовження на функції з некомпактним носієм — спирається на одну техніку. Неперервну функцію з компактним носієм треба **розрізати на шматочки** з малими носіями, і щоб сума шматочків дала її знову. Інструмент для цього — розбиття одиниці. У теорії розподілів (т. 2) воно знадобиться ще гостріше, з гладкими шматками, тому Шварц одразу доводить версію класу $C^m$.

> [!thm] Теорема 11 (розбиття одиниці) · с. 452 · *Partition of unity*
> Нехай $X$ — локально компактний простір, **зліченний на нескінченності** (об'єднання зліченної кількості компактів), і $(\Omega_i)_{i\in I}$ — відкрите покриття $X$, скінченне чи ні. Тоді існують неперервні дійсні функції $\alpha_i$, $i\in I$, такі, що:
> 1. $0\le\alpha_i\le1$, і носій $\alpha_i$ лежить в $\Omega_i$;
> 2. система $(\alpha_i)$ **локально скінченна**: кожна точка має окіл, де лише скінченна кількість $\alpha_i$ не тотожний нуль;
> 3. $\sum_{i\in I}\alpha_i=1$ (у кожній точці сума скінченна).
>
> Якщо $X$ — многовид класу $C^m$ над $\mathbb R$, то $\alpha_i$ можна взяти класу $C^m$. Сімейство $(\alpha_i)$ називають **розбиттям одиниці, підпорядкованим покриттю** $(\Omega_i)$ (*subordinate to the cover*).
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локально компактний простір]] · [[an.03.09 Differentiable manifolds#^def-abstract|многовид класу $C^m$]] · леми 1–3 нижче

^thm-partition

![[an.04.02-partition-1d.svg]]

Локальна скінченність означає ще й таке: на кожному компакті лише скінченно багато $\alpha_i$ не тотожний нуль (покриваємо компакт скінченною кількістю «хороших» околів). Якщо замикання $\overline\Omega_i$ компактні, то носії $\alpha_i$ компактні, тобто $\alpha_i\in\mathscr C(X)$ — саме ці функції ріжуть пробні функції міри на шматки.

![[an.04.02-partition-2d.svg]]

> [!gap] Де потрібна «зліченність на нескінченності» і що таке паракомпактність
> Шварц зазначає (с. 453, зауваження 3°–4°): без зліченності на нескінченності теорема в такому вигляді хибна, хоча леми 1–2 правильні для будь-якого локально компактного $X$. Справжня умова — **паракомпактність** (*paracompactness*): у кожне відкрите покриття можна вписати локально скінченне. Локально компактний зліченний на нескінченності простір паракомпактний. Метризовний простір паракомпактний (теорема Стоуна) — тому розбиття одиниці є в будь-якому метричному просторі, навіть нескінченновимірному. Типовий контрприклад — «довга пряма»: локально гомеоморфна $\mathbb R$, але не паракомпактна, і розбиття одиниці для деяких покриттів на ній немає. Тому в означенні многовиду вимагають зліченну базу (або паракомпактність). Скінченновимірний нормований простір зліченний на нескінченності: це об'єднання куль $\|x\|\le n$.

^gap-paracompact

**Лема 1** дає одну «шапочку».

> [!thm] Лема 1 · с. 453 · *Bump function*
> Нехай $X$ — локально компактний, $\Omega$ — відкрита множина, $a\in\Omega$. Існує неперервна $\gamma$ на $X$ з $0\le\gamma\le1$, компактним носієм в $\Omega$ і $\gamma(a)>0$. Для многовиду класу $C^m$ — $\gamma\in C^m$.
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локальна компактність]] · [[an.02.04 Metric spaces and topological spaces#^def-metrizable|метризовність]] · [[an.03.05 Mean value inequality#^thm-limit-derivative|теорема 14 гл. III]] · [[an.03.09 Differentiable manifolds#^thm-ck-local|теорема 33₃ гл. III]]

^lemma-bump

> [!proof]- Доведення (с. 453–456; загальний топологічний випадок Шварц не доводить)
> **Неперервний випадок, $X$ метризовний.**
> 1. **Беремо замкнену кулю $B(a,\eta)\subset\Omega$, і вона компактна.** — *чому можна: $a$ має компактний окіл $V$ ([[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локальна компактність]]), $\Omega\cap V$ — окіл $a$, він містить замкнену кулю, а замкнена підмножина компакта компактна.*
> 2. **Покладемо $F(t)=\eta-t$ на $[0,\eta]$ і $F(t)=0$ при $t>\eta$ (IV, 2; 22), $\gamma(x)=F(d(a,x))$.** — *чому можна: $F$ і $x\mapsto d(a,x)$ неперервні, композиція неперервна.*
> 3. **$\gamma(a)=F(0)=\eta>0$, а поза кулею $B(a,\eta)$ $\gamma=0$.** Отже, носій лежить у компактній кулі всередині $\Omega$. — *чому можна: $d(a,x)>\eta\Rightarrow F=0$; носій — замикання множини, де $\gamma\neq0$, а це частина замкненої кулі.*
>
> Метрика тут робить головне: вона «з нічого» дає багато неперервних функцій $x\mapsto d(a,x)$. На голому топологічному просторі апріорі відомі лише сталі. Там потрібна лема Урисона — окрема конструкція.
>
> **Випадок многовиду класу $C^m$.**
> 
> 4. **Зводимо до $\mathbb R^n$ картою.** Нехай $\Phi:\mathcal O_1\to V$ — карта, $a\in\Phi(\mathcal O_1)$, $\Omega_1=\Phi^{-1}(\Omega)$, $a_1=\Phi^{-1}(a)$. Якщо $\gamma_1\in C^m(\mathbb R^n)$ має компактний носій $K_1\subset\Omega_1$, $0\le\gamma_1\le1$, $\gamma_1(a_1)>0$, то покладемо $\gamma=\gamma_1\circ\Phi^{-1}$ на $\Phi(\Omega_1)$ і $\gamma=0$ поза ним. — *чому можна: біля $b\in\Phi(\Omega_1)$ це композиція $C^m$-функцій ([[an.03.09 Differentiable manifolds#^thm-ck-local|теорема 33₃ гл. III]]). Біля $b\notin\Phi(\Omega_1)$ є відкритий окіл $\complement\Phi(K_1)$, де $\gamma\equiv0$. Носій лежить у компакті $\Phi(K_1)\subset\Omega$.*
> 5. **У $\mathbb R^n$ функція $r=d(a_1,x_1)$ не годиться, а $r^2$ годиться.** — *чому можна: $r$ не диференційовна в $a_1$ (конус), а $r^2=\sum(x^j-a_1^j)^2$ — многочлен.*
> 6. **Гладка шапочка (IV, 2; 23):** $G(s)=e^{-1/(\eta_1^2-s)}$ при $s<\eta_1^2$, $G(s)=0$ при $s\ge\eta_1^2$, де $B(a_1,\eta_1)\subset\Omega_1$. Тоді $0\le G\le1$, $G(0)>0$, $G$ неперервна в $\eta_1^2$ ($e^{-\infty}=0$). — *чому можна: показник $-1/(\eta_1^2-s)\le0$, тому $G\le1$; при $s\to\eta_1^2-$ показник $\to-\infty$.*
> 7. **$G\in C^\infty$.** Індукцією за $k$: при $s<\eta_1^2$ маємо $G^{(k)}(s)=P_k\bigl(\tfrac1{\eta_1^2-s}\bigr)e^{-1/(\eta_1^2-s)}$ (IV, 2; 24), де $P_k$ — многочлен. Тоді $G^{(k)}(s)\to0$ при $s\to\eta_1^2-$, а праворуч $G^{(k)}\equiv0$. — *чому можна: з $u=1/(\eta_1^2-s)$ маємо $du/ds=u^2$, тому $\frac d{ds}[P(u)e^{-u}]=u^2(P'(u)-P(u))e^{-u}$, тобто $P_{k+1}=u^2(P_k'-P_k)$. Експонента $e^{-u}$ спадає швидше за будь-який многочлен від $u\to+\infty$. Далі [[an.03.05 Mean value inequality#^thm-limit-derivative|теорема 14 гл. III]] (похідна як границя похідних) крок за кроком дає $G^{(k+1)}(\eta_1^2)=0$.*
> 8. **$\gamma_1(x_1)=G(r^2)$ — шукана функція.** — *чому можна: композиція $C^\infty$-функцій; $\gamma_1(a_1)=G(0)>0$; $0\le\gamma_1\le1$; $\gamma_1=0$ при $r\ge\eta_1$, тож носій у кулі $B(a_1,\eta_1)\subset\Omega_1$.* ∎

^proof-bump

![[an.04.02-bumps.svg]]

![[an.04.02-bump3d.webp]]

> [!gap] Дві дрібниці в лемі 1
> 1. **$0\le F\le1$ потребує $\eta\le1$.** У (22) $F(0)=\eta$, а Шварц вимагає $0\le\gamma\le1$. Досить узяти $\eta\le1$ (кулю можна зменшити) або поділити $F$ на $\eta$. Тест `test_lemma1_tent_needs_eta_le_1`.
> 2. **Ряд Тейлора не працює.** Усі похідні $G$ в точці $\eta_1^2$ нульові, тож ряд Тейлора в цій точці тотожно нуль. Він збігається, але не до $G$ при $s<\eta_1^2$. Це той самий феномен, що й у $e^{-1/x^2}$: $C^\infty$ не означає аналітичність. І це не дефект, а суть: **аналітична** функція з компактним носієм тотожно нуль (за єдиністю аналітичного продовження). Тому розбиттів одиниці класу $C^\omega$ (чи голоморфних) не буває, і Шварц обмежується класом $C^m$, $m\le\infty$. Тест `test_G_flat_at_boundary`.

^gap-bump

**Лема 2** склеює скінченну кількість шапочок так, щоб сума була додатна на заданому компакті.

> [!thm] Лема 2 · с. 456 · *Positive sum on a compact set*
> $X$ — локально компактний, $(\Omega_i)_{i\in I}$ — відкрите покриття, $K$ — компакт. Існують неперервні $\beta_i\ge0$, усі нульові, крім скінченної кількості, з компактними носіями в $\Omega_i$, і такі, що $\sum_i\beta_i>0$ на $K$. Для многовиду — $\beta_i\in C^m$.
>
> *Спирається на:* [[#^lemma-bump|лема 1]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність (скінченне підпокриття)]]

^lemma-compact-sum

> [!proof]- Доведення (с. 456)
> 1. **Для кожної $\xi\in K$ вибираємо індекс $i(\xi)$ з $\xi\in\Omega_{i(\xi)}$ і шапочку $\gamma_\xi$ з леми 1 для $\Omega_{i(\xi)}$ і $\xi$.** — *чому можна: $(\Omega_i)$ покриває $X$; [[#^lemma-bump|лема 1]].*
> 2. **Множини $\omega_\xi=\{\gamma_\xi>0\}$ відкриті й покривають $K$.** — *чому можна: прообраз відкритого $]0,\infty[$ під неперервною функцією; $\xi\in\omega_\xi$, бо $\gamma_\xi(\xi)>0$.*
> 3. **Вибираємо скінченне підпокриття $\omega_{\xi_1},\dots,\omega_{\xi_l}$.** — *чому можна: $K$ компактний ([[an.02.07 Compact spaces. Elementary properties#^def-compact|означення]]).*
> 4. **Покладемо $\beta_i=\sum_{\nu:\,i(\xi_\nu)=i}\gamma_{\xi_\nu}$** (порожня сума — нуль). — *чому можна: скінченна сума неперервних (класу $C^m$) функцій.* Ненульових $\beta_i$ не більше $l$. Носій $\beta_i$ — у скінченному об'єднанні компактних носіїв $\gamma_{\xi_\nu}\subset\Omega_i$, тобто компакт в $\Omega_i$.
> 5. **$\sum\beta_i>0$ на $K$.** — *чому можна: $x\in K$ лежить у якомусь $\omega_{\xi_\nu}$, тому $\gamma_{\xi_\nu}(x)>0$ і $\beta_{i(\xi_\nu)}(x)>0$, а інші доданки $\ge0$.* ∎

^proof-compact-sum

> [!gap] Компактний окіл компакта (виноски с. 456–457)
> Із леми 2 випливає корисний факт: у локально компактному $X$ **кожен компакт $K$ має компактний окіл**, і навіть фундаментальну систему компактних околів. Носій $H$ функції $\beta=\sum\beta_i$ компактний і містить відкриту множину $\{\beta>0\}\supset K$. Прямо: якщо $U\supset K$ — окіл, то кожна $x\in K$ має відкритий окіл $\Omega_x$ з компактним замиканням $\overline\Omega_x\subset U$ ([[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|фундаментальна система компактних околів точки]]). Скінченна кількість $\Omega_x$ покриває $K$, і об'єднання їхніх замикань — компактний окіл $K$ всередині $U$.

^gap-compact-nbhd

**Лема 3** — технічне серце теореми. Вона розкладає $X$ на «кільця», кожне з яких бачить лише скінченну кількість сусідів.

> [!thm] Лема 3 · с. 457 · *Exhaustion by compact sets*
> $X$ — локально компактний, зліченний на нескінченності. Існують послідовності компактів $K_n$ і відкритих $U_n$ з компактними замиканнями такі, що $K_n\subset U_n$, $\bigcup K_n=X$ і **кожен компакт перетинає лише скінченну кількість $\overline U_n$**.
>
> *Спирається на:* [[#^gap-compact-nbhd|компактний окіл компакта]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]]

^lemma-exhaustion

> [!proof]- Доведення (с. 457–458)
> 1. **Нехай $X=\bigcup A_n$, $A_n$ компактні, $B_n$ — компактний окіл $A_n$.** Тоді $\bigcup\mathring B_n=X$. — *чому можна: зліченність на нескінченності; [[#^gap-compact-nbhd|компактний окіл]]; $\mathring B_n\supset A_n$.*
> 2. **$C_n=B_0\cup\dots\cup B_n$ — зростаючі компакти, $\bigcup\mathring C_n=X$, і кожен компакт $K$ лежить у деякому $\mathring C_n$.** — *чому можна: $\mathring C_n\cap K$ — зростаюче відкрите покриття $K$; зі скінченного підпокриття найбільший член уже покриває $K$.*
> 3. **$D_n=C_n\setminus\mathring C_{n-1}$ компактні, і $\bigcup D_n=X$.** — *чому можна: $D_n=C_n\cap\complement\mathring C_{n-1}$ — замкнена частина компакта. Для $x\in X$ візьмемо **перше** $n$ з $x\in C_n$. Тоді $x\notin C_{n-1}\supset\mathring C_{n-1}$, тож $x\in D_n$.*
> 4. **Нехай $p(n)$ — найменше $p$ з $\mathring C_p\supset C_n$, $q(n)$ — найбільше $q$ з $C_q\subset\mathring C_{n-1}$, і $E_n=C_{p(n)}\setminus\mathring C_{q(n)}$.** $E_n$ компактне й є околом $D_n$. — *чому можна: $p(n)$ існує за кроком 2. Для $x\in D_n$: $x\in C_n\subset\mathring C_{p(n)}$, а з $x\notin\mathring C_{n-1}\supset C_{q(n)}$ маємо $x\notin C_{q(n)}$. Тож $x$ лежить у відкритій $\mathring C_{p(n)}\cap\complement C_{q(n)}\subset E_n$.*
> 5. **$(E_n)$ локально скінченна.** Для компакта $K$ знайдемо $q$ з $K\subset\mathring C_q$, потім $n$ з $\mathring C_{n-1}\supset C_q$. Тоді $q(m)\ge q$ для всіх $m\ge n$, тому $\mathring C_{q(m)}\supset C_q\supset K$ і $E_m\cap K=\varnothing$. — *чому можна: крок 2 (двічі); монотонність $C_n$.*
> 6. **$K_n=D_n$, $U_n=\mathring E_n$.** — *чому можна: кроки 3–5; $\overline U_n\subset E_n$ компактне.* ∎

^proof-exhaustion

![[an.04.02-exhaustion.svg]]

> [!verify] с. 458, виноска: $U_n$ для нормованого простору
> Шварц пояснює побудову на $\mathbb R^n$: $A_n=\{\|x\|\le n\}$, $B_n=C_n=\{\|x\|\le n+1\}$, $D_n=K_n=\{n\le\|x\|\le n+1\}$, $p(n)=n+1$, $q(n)=n-2$ і, у нашому прочитанні, $U_n=\{n-1<\|x\|<n+1\}$. З означень виходить $E_n=C_{n+1}\setminus\mathring C_{n-2}=\{n-1\le\|x\|\le n+2\}$, тож $U_n=\{n-1<\|x\|<n+2\}$. З «$n+1$» не було б $K_n\subset U_n$ (сфера $\|x\|=n+1$). Звірте, чи це друкарська помилка в книзі, чи ми неправильно прочитали скан. Тест `test_lemma3_footnote_radius`.

^verify-p458-shells

> [!proof]- Доведення теореми 11 (с. 458–459)
> 1. **Для кожного $n$ застосуємо лему 2 до компакта $K_n$ і відкритого покриття $(\Omega_i\cap U_n)_i$:** отримаємо $\beta_{i,n}\ge0$ (класу $C^m$), скінченну кількість ненульових, з носіями в $\Omega_i\cap U_n$, і $\sum_i\beta_{i,n}>0$ на $K_n$. — *чому можна: [[#^lemma-compact-sum|лема 2]]; носії компактні, бо $\overline U_n$ компактне.*
> 2. **$\beta_i=\sum_n\beta_{i,n}$ — локально скінченна сума, тож $\beta_i$ неперервна (класу $C^m$).** — *чому можна: компакт $K$ (компактний окіл точки) перетинає лише скінченну кількість $U_n$ ([[#^lemma-exhaustion|лема 3]]). Для кожного такого $n$ ненульових $\beta_{i,n}$ скінченно, решта $\beta_{i,n}$ мають носії в $U_n$ і на $K$ нульові. Неперервність і диференційовність — локальні властивості.*
> 3. **Носій $\beta_i$ лежить в $\Omega_i$.** — *чому можна: він міститься в замиканні об'єднання носіїв $\beta_{i,n}$. Це об'єднання локально скінченне, отже замкнене ([[#^gap-locally-finite|прогалина нижче]]), і лежить в $\Omega_i$.*
> 4. **$\beta=\sum_i\beta_i=\sum_{i,n}\beta_{i,n}>0$ всюди і неперервна ($C^m$).** — *чому можна: те саме міркування, що в кроці 2; $x\in X$ лежить у якомусь $K_n$, де $\sum_i\beta_{i,n}(x)>0$.*
> 5. **$\alpha_i=\beta_i/\beta$.** — *чому можна: частка неперервних ($C^m$) зі знаменником $>0$; носій той самий, що в $\beta_i$; локальна скінченність успадковується; $\sum\alpha_i=\beta/\beta=1$.* ∎

^proof-partition

> [!gap] Об'єднання локально скінченного сімейства замкнених множин замкнене (виноска с. 459)
> Для нескінченних сімейств це хибно: $\bigcup_n\{1/n\}$ не замкнене. Нехай $(F_m)$ локально скінченне і $x\in\overline{\bigcup F_m}$. Компактний окіл $\mathcal V$ точки $x$ перетинає лише $F_m$ з $m\le n$. Тоді $x\in\overline{\bigcup_{m\le n}F_m}=\bigcup_{m\le n}F_m\subset\bigcup F_m$ — скінченне об'єднання замкнених замкнене. Тут вирішальна саме локальна скінченність: $\{1/n\}$ не локально скінченне біля нуля.

^gap-locally-finite

**Наслідки.** Теорема 11 швидко дає цілу серію класичних фактів. У Шварца вони сформульовані для локально компактного зліченного на нескінченності $X$, з варіантом класу $C^m$ для многовидів.

> [!thm] Наслідки 1, 2 (функція Урисона) · с. 459–460 · *Urysohn functions*
> 1. $F$ — замкнена, $\Omega\supset F$ — відкрита. Існує неперервна $\alpha$ ($C^m$) з носієм в $\Omega$, $0\le\alpha\le1$, $\alpha=1$ в **околі** $F$.
> 2. $A$, $B$ — замкнені неперетинні. Існує неперервна $\alpha$ ($C^m$), $\alpha=1$ в околі $A$, $\alpha=0$ в околі $B$.
>
> Якщо $F$ компактне, $\Omega$ можна взяти з компактним замиканням ([[#^gap-compact-nbhd|компактний окіл]]). Тоді $\alpha\in\mathscr C(X)$, і зліченність на нескінченності не потрібна.
>
> *Спирається на:* [[#^thm-partition|теорема 11]]

^cor-urysohn

> [!proof]- Доведення
> 1. **Теорема 11 для покриття $\{\Omega,\complement F\}$ дає $\alpha+\beta=1$ з $\operatorname{supp}\beta\subset\complement F$.** — *чому можна: $\Omega\cup\complement F=X$, бо $F\subset\Omega$.*
> 2. **Доповнення до $\operatorname{supp}\beta$ — відкрита множина, що містить $F$, і на ній $\beta=0$, тобто $\alpha=1$.** — *чому можна: носій замкнений.*
> 3. **Наслідок 2 — це наслідок 1 з $F=A$, $\Omega=\complement B$.** Носій $\alpha$ лежить у $\complement B$, тож $\alpha=0$ на відкритому $\complement\operatorname{supp}\alpha\supset B$. ∎

![[an.04.02-urysohn.svg]]

> [!thm] Наслідки 3, 6, 7 · с. 460–463 · *Vector values; normality; shrinking*
> 3. $F_1,\dots,F_n$ — замкнені, попарно неперетинні; $\vec E$ — банахів простір; $\vec e_1,\dots,\vec e_n\in\vec E$. Існує неперервна $\vec f:X\to\vec E$, $\vec f=\vec e_i$ в околі $F_i$, причому $|||\vec f|||=\max\|\vec e_i\|$. Будова: $\vec f=\sum\vec e_i\alpha_i$ (IV, 2; 25), де $(\alpha_i)$ підпорядковане $\Omega_i=\complement\bigcup_{j\neq i}F_j$.
> 6. Попарно неперетинні замкнені $F_1,\dots,F_n$ мають попарно неперетинні відкриті околи $\mathcal V_i=\{i-\frac12<G<i+\frac12\}$, де $G$ з наслідку 3 при $e_i=i$. Простори з цією властивістю — **нормальні**. Локально компактний зліченний на нескінченності простір нормальний, паракомпактний — теж. Обернене хибне.
> 7. Кожне відкрите покриття $(\Omega_i)$ має локально скінченне відкрите покриття $(\Omega'_i)$ з тими самими індексами і $\overline{\Omega'_i}\subset\Omega_i$: $\Omega'_i=\{\alpha_i>0\}$.
>
> *Спирається на:* [[#^thm-partition|теорема 11]] · [[#^cor-urysohn|наслідок 1]]

^cor-separation

Нерівність $|||\vec f|||\le\max\|\vec e_i\|$ у наслідку 3 — причина, чому розбиття одиниці «нічого не роздуває». $\vec f(x)$ — опукла комбінація $\vec e_i$ з вагами $\alpha_i(x)$, і норма опуклої комбінації не більша за найбільшу з норм. На $F_i$ досягається рівність. Тест `test_corollary3_sup_norm_is_max`. Цей самий аргумент працює в задачі 5 нижче.

> [!thm] Наслідки 4, 5 (склеювання продовжень) · с. 460–462 · *Gluing local extensions*
> 4. $F$ — замкнене, $\vec g:F\to\vec E$ неперервна. Нехай кожна $a\in F$ має відкритий окіл $\mathcal V_a$, де $\vec g|_{F\cap\mathcal V_a}$ продовжується до неперервної ($C^m$) $\vec G_a$ на $\mathcal V_a$. Тоді $\vec g$ продовжується до неперервної ($C^m$) $\vec G$ на всьому $X$.
> 5. $X$ — многовид класу $C^m$ ($m\ge1$) вимірності $N$, $V$ — замкнений підмноговид класу $C^m$ вимірності $n$, $\vec g:V\to\vec E$ класу $C^m$. Тоді $\vec g$ продовжується до $\vec G\in C^m(X;\vec E)$.
>
> *Спирається на:* [[#^thm-partition|теорема 11]] · [[an.03.09 Differentiable manifolds#^cor-straighten|наслідок 2₂ теореми 32 гл. III (випрямлення)]]

^cor-gluing

> [!proof]- Доведення
> **Наслідок 4.**
> 1. **Покриття $\{\mathcal V_a\}_{a\in F}\cup\{\complement F\}$ і підпорядковане розбиття одиниці: $\sum_a\alpha_a+\alpha_0=1$, $\operatorname{supp}\alpha_0\subset\complement F$.** — *чому можна: [[#^thm-partition|теорема 11]].*
> 2. **$\alpha_a\vec G_a$, продовжена нулем поза $\mathcal V_a$, неперервна ($C^m$) на $X$.** — *чому можна: у $\mathcal V_a$ це добуток неперервних. Для $x\notin\mathcal V_a$ вона нульова на відкритому $\complement\operatorname{supp}\alpha_a\ni x$.*
> 3. **$\vec G=\sum_a\alpha_a\vec G_a$ неперервна ($C^m$).** — *чому можна: сума локально скінченна.*
> 4. **На $F$: $\vec G(x)=\sum_a\alpha_a(x)\vec g(x)=\vec g(x)$.** — *чому можна: $\vec G_a=\vec g$ на $F\cap\mathcal V_a$; $\alpha_0=0$ на $F$, тому $\sum_a\alpha_a=1$ на $F$.*
>
> **Наслідок 5.** Перевіримо умову наслідку 4. Для $a\in V$ є окіл $\mathcal V_a$ і $C^m$-дифеоморфізм $\Phi_a:\mathcal O_a\subset\mathbb R^N\to\mathcal V_a$, що переводить $\mathcal O_a\cap\mathbb R^n$ (де $\mathbb R^N=\mathbb R^n\times\mathbb R^{N-n}$, $x=(y,z)$) у $\mathcal V_a\cap V$ — *[[an.03.09 Differentiable manifolds#^cor-straighten|випрямлення підмноговиду]]*. Функція $\vec h=\vec g\circ\Phi_a$ задана на $\mathcal O_a\cap\mathbb R^n$. Продовжимо її як $(y,z)\mapsto\vec h(y)$, не залежну від $z$, хоча б в околі $\Phi_a^{-1}(a)$, і перенесемо назад через $\Phi_a^{-1}$. ∎

![[an.04.02-gluing.svg]]

Наслідок 4 містить усі попередні як окремі випадки. Наприклад, наслідок 3 — це продовження функції, що дорівнює $\vec e_i$ на $F_i$. Зверніть увагу на роль $\alpha_0$. Без функції з носієм у $\complement F$ сума $\sum\alpha_a$ поза околом $F$ не дорівнювала б 1, і склеєна функція обривалася б стрибком (тест `test_corollary4_needs_complement_term`).

> [!def] Розкладна функція · с. 463 · *Decomposable function, finite rank*
> Неперервна $\vec f:X\to\vec F$ ($\vec F$ банахів) з компактним носієм **розкладна**, якщо $\vec f=\sum_{i=1}^N\vec g_i\varphi_i$, де $\vec g_i\in\vec F$ — сталі вектори, а $\varphi_i\in\mathscr C(X)$ — скалярні. Еквівалентно: $\vec f$ має значення в скінченновимірному підпросторі (**скінченний ранг**). Розкладні функції утворюють тензорний добуток $\mathscr C(X)\otimes\vec F\subset\mathscr C(X;\vec F)$, і він збігається з $\mathscr C(X;\vec F)$, якщо $\dim\vec F<\infty$.
>
> *Спирається на:* [[#^def-ck|$\mathscr C(X)$]]

^def-decomposable

> [!thm] Наслідок 8 (наближення розкладними функціями) · с. 464 · *Approximation by finite-rank functions*
> $K$ — компакт, $\vec f$ — неперервна з носієм у $K$ і значеннями в банаховому $\vec F$. Для будь-якого $\varepsilon>0$ і будь-якого околу $\mathcal V\supset K$ існує розкладна $\vec f_\varepsilon=\sum\vec g_i\varphi_i$ з $\varphi_i\ge0$, носієм у $\mathcal V$ і
> $$|||\vec f-\vec f_\varepsilon|||\le\varepsilon,\qquad\Bigl|\,\|\vec f\|-\sum\|\vec g_i\|\varphi_i\Bigr|\le\varepsilon.$$
>
> *Спирається на:* [[#^thm-partition|теорема 11]] · [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|неперервність у точці]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]]

^cor-decomposable

> [!proof]- Доведення (с. 464)
> 1. **Кожна $a\in K$ має відкритий окіл $\mathcal V_a\subset\mathcal V$ з $\|\vec f(x)-\vec f(a)\|\le\varepsilon$ на $\mathcal V_a$.** — *чому можна: неперервність $\vec f$ у точці $a$.*
> 2. **Вибираємо скінченне підпокриття $\mathcal V_{a_1},\dots,\mathcal V_{a_N}$ компакта $K$ і розбиття одиниці $\alpha_1,\dots,\alpha_N,\alpha_0$ для покриття $\{\mathcal V_{a_i}\}\cup\{\complement K\}$.** — *чому можна: компактність; [[#^thm-partition|теорема 11]] (або лема 2 з нормуванням).*
> 3. **$\vec f=\sum_{i\ge1}\alpha_i\vec f$.** — *чому можна: $\alpha_0\ne0$ лише в $\complement K$, де $\vec f=0$.*
> 4. **Покладемо $\vec f_\varepsilon=\sum\vec f(a_i)\alpha_i$. Тоді $\|\vec f(x)-\vec f_\varepsilon(x)\|=\|\sum(\vec f(x)-\vec f(a_i))\alpha_i(x)\|\le\sum\varepsilon\alpha_i(x)\le\varepsilon$.** — *чому можна: $\alpha_i(x)=0$ поза $\mathcal V_{a_i}$, а на $\mathcal V_{a_i}$ діє крок 1; $\sum\alpha_i\le1$.*
> 5. **Те саме для $\|\vec f\|$:** $\bigl|\|\vec f(x)\|-\sum\|\vec f(a_i)\|\alpha_i(x)\bigr|\le\sum\bigl|\|\vec f(x)\|-\|\vec f(a_i)\|\bigr|\alpha_i(x)\le\varepsilon$. ∎

^proof-decomposable

![[an.04.02-decomposable.svg]]

> [!verify] с. 464: умова наслідку 8
> У нашому прочитанні формулювання: «$\vec f$ — неперервна функція на $K$». Доведення ж використовує, що $\vec f=0$ на $\complement K$ (крок 3), тобто $\vec f$ — функція на $X$ з носієм у $K$. Ми так і записали. Звірте зі сканом, як саме сформульовано умову.

^verify-p464-cor8

Наслідок 8 — це обґрунтування того, що векторні міри можна застосовувати до векторних функцій. Для розкладної $\vec f=\sum\vec g_i\varphi_i$ і скалярної міри $\mu$ природно покласти $\mu(\vec f)=\sum\vec g_i\mu(\varphi_i)$. Наслідок 8 дає щільність розкладних функцій, і далі це визначення продовжується за неперервністю. У теорії розподілів (т. 2) та сама ідея лежить в основі ядерної теореми.

> [!thm] Теорема 12 (продовження Тітце) · с. 465 · *Tietze extension theorem*
> $X$ — довільний метричний простір, $Y\subset X$ — замкнене, $\vec g:Y\to\vec E$ — неперервна, $\vec E$ — скінченновимірний нормований простір. Існує неперервне продовження $\vec G:X\to\vec E$ з
> $$\sup_{x\in X}\|\vec G(x)\|=\sup_{y\in Y}\|\vec g(y)\|\le+\infty.\tag{IV, 2; 26}$$
> Для дійсної $g$ можна взяти дійсну $G$ з $\sup_XG=\sup_Yg$, $\inf_XG=\inf_Yg$ (IV, 2; 27), можливо $\pm\infty$. Якщо $X$ локально компактний і зліченний на нескінченності, те саме правильне для нескінченновимірного банахового $\vec E$.
>
> *Спирається на:* [[#^thm-partition|розбиття одиниці]] · [[#^gap-paracompact|паракомпактність метричних просторів]]

^thm-tietze

> [!gap] Шварц не доводить теорему 12
> Ось ідея доведення для метричного $X$ (конструкція Дюгунджі). На відкритій множині $X\setminus Y$ візьмемо покриття кулями $B(x,\frac12d(x,Y))$ і підпорядковане локально скінченне розбиття одиниці $(\alpha_s)$ (метричний простір паракомпактний). Для кожної кулі виберемо точку $y_s\in Y$, ближчу до кулі, ніж $2d(\cdot,Y)$. Покладемо $G=g$ на $Y$ і $G=\sum\alpha_sg(y_s)$ поза $Y$. Значення $G$ — **опуклі комбінації** значень $g$. Звідси (26) і (27): опукла комбінація не виходить за опуклу оболонку значень $g$. Неперервність у точках межі $Y$ випливає з того, що при $x\to y_0\in Y$ усі $y_s$ з $\alpha_s(x)\ne0$ теж прямують до $y_0$. Рисунок показує спрощений варіант на скінченному $Y$: ваги $\propto d(x,y_i)^{-p}$ (інтерполяція Шепарда). Тести `test_theorem12_sup_inf_preserved_1d`, `test_theorem12_vector_metric`; контрприклад до умови «$Y$ замкнене» — $\sin(1/y)$ на $]0,1]$, `test_theorem12_closed_needed`.

^gap-tietze

![[an.04.02-tietze.svg]]

> [!verify] с. 452–465: розбиття одиниці
> Звірте: умови теореми 11 (зліченність на нескінченності, «многовид над полем вещественных чисел»); зауваження 3°–4° с. 453 (паракомпактність, метризовні простори); (IV, 2; 22) — $F(t)=\eta-t$; (IV, 2; 23) — $G(s)=e^{-1/(\eta_1^2-s)}$; (IV, 2; 24) — $G^{(k)}=P_k\bigl(\frac1{\eta_1^2-s}\bigr)e^{-1/(\eta_1^2-s)}$; рис. 15; означення $p(n)$, $q(n)$, $E_n$ у лемі 3; (IV, 2; 25) — $\vec f=\sum\vec e_i\alpha_i$; (IV, 2; 26)–(27) у теоремі 12 і її останнє речення про нескінченновимірний $\vec E$.

^verify-p452-partition

### Носій міри Радона (с. 465–473)

Інтуїтивно носій розподілу маси чи заряду — найменша замкнена множина, що містить усю масу. Шварц формалізує це так, щоб не говорити про «міру множини» (якої ще немає): міра **нульова на відкритій множині**, якщо вона «не чує» жодної пробної функції, що там живе.

> [!def] Міра, нульова на відкритій множині · с. 465 · *Measure vanishing on an open set*
> $\vec\mu$ — міра Радона на локально компактному $X$ зі значеннями в нормованому $\vec E$, $\Omega\subset X$ відкрита. $\vec\mu$ **дорівнює нулю в $\Omega$**, якщо $\vec\mu(\varphi)=\vec0$ для кожної $\varphi\in\mathscr C(X)$ з носієм в $\Omega$. Міри $\vec\mu_1$, $\vec\mu_2$ **рівні в $\Omega$**, якщо $\vec\mu_1-\vec\mu_2$ дорівнює нулю в $\Omega$.
>
> *Спирається на:* [[#^def-radon|міра Радона]] · [[#^def-ck|$\mathscr C(X)$]]

^def-zero-on-open

Носій $\varphi$ компактний, а $\Omega$ відкрита — і це важливо (виноска с. 465). Якби дозволити замкнені $\Omega$, то $\delta_{(0)}$ виявилася б «нульовою на $[0,1]$», хоча $0\in[0,1]$. Справді, неперервна на $\mathbb R$ функція з носієм у $[0,1]$ зобов'язана мати $\varphi(0)=0$: інакше вона ненульова й трохи лівіше нуля. Межа замкненої множини «невидима» для пробних функцій, як атом на межі компакта в частині 1. Тест `test_theorem13_zero_on_pieces`.

> [!thm] Теорема 13 · с. 465–466 · *Vanishing is a local property*
> $X$ — локально компактний, $(\Omega_i)_{i\in I}$ — довільне сімейство відкритих множин. Якщо $\vec\mu$ дорівнює нулю в кожній $\Omega_i$, то й в об'єднанні $\Omega=\bigcup\Omega_i$.
>
> *Спирається на:* [[#^def-zero-on-open|нульова в Ω]] · [[#^lemma-compact-sum|лема 2]] (розбиття одиниці на компакті)

^thm-local-zero

> [!proof]- Доведення (с. 466)
> 1. **Нехай $\varphi\in\mathscr C(X)$ має компактний носій $K\subset\Omega$. Скінченна кількість $\Omega_i$, $i\in J$, покриває $K$.** — *чому можна: компактність $K$.*
> 2. **Беремо $\alpha_i$ ($i\in J$) і $\alpha_0$ — розбиття одиниці для покриття $\{\Omega_i\}_{i\in J}\cup\{\complement K\}$.** Тоді $\sum_{i\in J}\alpha_i=1$ на $K$. — *чому можна: [[#^lemma-compact-sum|лема 2]] з нормуванням; зліченність на нескінченності не потрібна, бо працюємо біля компакта; $\alpha_0=0$ на $K$.*
> 3. **$\varphi=\sum_{i\in J}\alpha_i\varphi$ на всьому $X$.** — *чому можна: на $K$ сума $\alpha_i$ дорівнює 1, поза $K$ обидві частини нульові.*
> 4. **$\vec\mu(\varphi)=\sum_{i\in J}\vec\mu(\alpha_i\varphi)=\vec0$.** — *чому можна: лінійність; носій $\alpha_i\varphi$ компактний і лежить в $\Omega_i$, де $\vec\mu=0$.* ∎

^proof-local-zero

Тут видно, **навіщо** розбиття одиниці. Функцію з носієм в об'єднанні $\Omega_i$ треба розкласти в скінченну суму $\varphi_i=\alpha_i\varphi$ з носіями в окремих $\Omega_i$. «Обрізати» $\varphi$ індикаторами не можна — вийдуть розривні функції, на яких міра не визначена.

![[an.04.02-support.svg]]

> [!def] Носій міри · с. 466 · *Support of a measure*
> За теоремою 13 серед відкритих множин, де $\vec\mu=0$, є **найбільша** — їх об'єднання. Замкнене доповнення до неї називається **носієм** $\vec\mu$: $\operatorname{supp}\vec\mu$. Порожній носій має лише міра $\vec\mu=0$.
>
> *Спирається на:* [[#^thm-local-zero|теорема 13]] · [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure|замкнені множини]]

^def-support

Звідси одразу: якщо $\operatorname{supp}\varphi\cap\operatorname{supp}\vec\mu=\varnothing$ (тобто $\varphi=0$ в околі носія), то $\vec\mu(\varphi)=0$. А якщо $\varphi_1=\varphi_2$ в околі носія — $\vec\mu(\varphi_1)=\vec\mu(\varphi_2)$. Шварц доводить сильніше: досить рівності **на самому носії**.

> [!thm] Теорема 13₂ · с. 467 · *Values on the support determine μ(φ)*
> Якщо $\varphi=0$ на $\operatorname{supp}\vec\mu$, то $\vec\mu(\varphi)=0$. Якщо $\varphi_1=\varphi_2$ на $\operatorname{supp}\vec\mu$, то $\vec\mu(\varphi_1)=\vec\mu(\varphi_2)$.
>
> *Спирається на:* [[#^def-support|носій]] · [[#^cor-urysohn|наслідок 1 теореми 11]] · [[#^def-radon|неперервність на $\mathscr C_K(X)$]]

^thm-support-values

> [!proof]- Доведення (с. 467)
> Нехай $F=\operatorname{supp}\vec\mu$, $K=\operatorname{supp}\varphi$, $\varepsilon>0$.
> 1. **Є $\eta>0$: $\psi\in\mathscr C_K(X)$, $|||\psi|||\le\eta$ ⇒ $\|\vec\mu(\psi)\|\le\varepsilon$.** — *чому можна: $\vec\mu$ неперервна на $\mathscr C_K(X)$ ([[#^def-radon|означення]]).*
> 2. **Є окіл $\mathcal U$ множини $F$, де $|\varphi|\le\eta$.** — *чому можна: $\varphi$ неперервна і нульова на $F$, тож $\{|\varphi|<\eta\}$ — відкрита множина, що містить $F$.*
> 3. **Беремо неперервну $\alpha$, $0\le\alpha\le1$, з компактним носієм у $\mathcal U$, рівну 1 в околі компакта $K\cap F$.** — *чому можна: [[#^cor-urysohn|наслідок 1 теореми 11]] для компакта $K\cap F$ і відкритої $\mathcal U$.*
> 4. **Носій $(\alpha-1)\varphi$ лежить у $\complement F$, тому $\vec\mu(\alpha\varphi)=\vec\mu(\varphi)$.** — *чому можна: носій лежить у $K$ (множник $\varphi$) і в $\complement(K\cap F)=\complement K\cup\complement F$ (бо $\alpha-1=0$ в околі $K\cap F$). Отже, в $K\cap(\complement K\cup\complement F)\subset\complement F$, де $\vec\mu=0$.*
> 5. **$\alpha\varphi\in\mathscr C_K(X)$ і $|||\alpha\varphi|||\le\eta$, тож $\|\vec\mu(\varphi)\|=\|\vec\mu(\alpha\varphi)\|\le\varepsilon$.** — *чому можна: $|\varphi|\le\eta$ на $\mathcal U\supset\operatorname{supp}\alpha$, $0\le\alpha\le1$; крок 1.*
> 6. **$\varepsilon$ довільне, тож $\vec\mu(\varphi)=\vec0$.** Друге твердження — перше для $\varphi_1-\varphi_2$. ∎

^proof-support-values

![[an.04.02-thm13-2.svg]]

> [!thm] Наслідок: міри зі скінченним носієм · с. 467–468 · *Finitely supported measures*
> $\vec\mu$ має носій у скінченній множині $A=\{a_1,\dots,a_n\}$ тоді й лише тоді, коли
> $$\vec\mu=\vec c_1\delta_{(a_1)}+\dots+\vec c_n\delta_{(a_n)}.\tag{IV, 2; 27₂}$$
> При цьому $\vec c_i=\vec\mu(\theta_i)$ для будь-яких $\theta_i\in\mathscr C(X)$ з $\theta_i(a_j)=\delta_{ij}$.
>
> *Спирається на:* [[#^thm-support-values|теорема 13₂]] · [[#^cor-separation|наслідок 3 теореми 11]]

^cor-finite-support

> [!proof]- Доведення (с. 468)
> 1. **«⇐»:** така міра нульова в $\complement A$. — *чому можна: $\varphi$ з носієм у $\complement A$ нульова в усіх $a_i$.*
> 2. **«⇒»:** беремо $\theta_i\in\mathscr C(X)$, $\theta_i(a_i)=1$, $\theta_i(a_j)=0$ при $j\ne i$, і покладемо $\vec c_i=\vec\mu(\theta_i)$. — *чому можна: [[#^cor-separation|наслідок 3]] з $F_i=\{a_i\}$ (для скінченної множини точок — і з компактним носієм).*
> 3. **$\varphi=\sum\varphi(a_i)\theta_i+\chi$ (27₃), де $\chi=0$ на $A$.** — *чому можна: обчислити в $a_j$ (Lean: `Atlas.An0402.finite_support_decomp`).*
> 4. **$\vec\mu(\chi)=\vec0$, отже $\vec\mu(\varphi)=\sum\varphi(a_i)\vec c_i$ (27₄).** — *чому можна: [[#^thm-support-values|теорема 13₂]]: $\chi=0$ на носії.* ∎

Тест `test_corollary_finite_support`. Практичний сенс: міру зі скінченним носієм можна «прочитати» як чорну скриньку — подати на вхід вузькі шапочки навколо точок і отримати ваги.

> [!thm] Теорема 14 · с. 468 · *Local characterization of the support*
> $a\in\operatorname{supp}\vec\mu$ ⇔ для кожного відкритого $\omega\ni a$ міра $\vec\mu$ не нульова в $\omega$. Еквівалентно: $a\notin\operatorname{supp}\vec\mu$ ⇔ є відкрите $\omega\ni a$, де $\vec\mu=0$.
>
> *Спирається на:* [[#^def-support|носій]]

^thm-support-local

Доведення — переформулювання означення (друге твердження — контрапозиція першого). Lean: `Atlas.An0402.mem_support_iff`. Тепер приклади.

> [!example] Приклад 1: носій атомарної міри · с. 468–469 · *Support of an atomic measure*
> $\vec\mu=\sum\vec c_\nu\delta_{(a_\nu)}$, $a_\nu$ різні, $\sum_{a_\nu\in K}\|\vec c_\nu\|<\infty$ для кожного компакта. Тоді $\operatorname{supp}\vec\mu=\overline{\{a_\nu\}}$ — замикання множини атомів (з $\vec c_\nu\ne0$).
>
> *Спирається на:* [[#^thm-support-local|теорема 14]] · [[#^lemma-bump|лема 1]] · [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure|замикання]]

^ex-atomic-support

> [!proof]- Доведення (с. 469)
> 1. **$\operatorname{supp}\vec\mu\subset\overline A$, $A=\{a_\nu\}$.** — *чому можна: $\varphi$ з носієм у $\complement\overline A$ нульова в усіх $a_\nu$, тож $\vec\mu(\varphi)=0$.*
> 2. **Досить показати $a_j\in\operatorname{supp}\vec\mu$ для кожного $j$:** тоді $A\subset\operatorname{supp}\vec\mu$, а носій замкнений, тож $\overline A\subset\operatorname{supp}\vec\mu$.
> 3. **Нехай $\mathcal V$ — компактний окіл $a_j$. Є скінченне $J$ з $\sum_{a_\nu\in\mathcal V,\,\nu\notin J}\|\vec c_\nu\|\le\frac12\|\vec c_j\|$.** — *чому можна: ряд $\sum_{a_\nu\in\mathcal V}\|\vec c_\nu\|$ збігається (умова на компакти).*
> 4. **Є відкрите $\omega\ni a_j$, $\omega\subset\mathcal V$, без інших точок $a_k$, $k\in J$.** Тоді $\sum_{a_\nu\in\omega,\,\nu\ne j}\|\vec c_\nu\|\le\frac12\|\vec c_j\|$ (28). — *чому можна: $J$ скінченне, точки різні.*
> 5. **Для будь-якого відкритого $\Omega\ni a_j$ беремо $\varphi$ з [[#^lemma-bump|леми 1]]: $0\le\varphi\le1$, носій в $\omega\cap\Omega$, $\varphi(a_j)=1$.** Тоді $\vec\mu(\varphi)=\vec c_j+\sum_{\nu\ne j}\vec c_\nu\varphi(a_\nu)$ (29), і $\|\vec\mu(\varphi)\|\ge\|\vec c_j\|-\frac12\|\vec c_j\|=\frac12\|\vec c_j\|>0$. — *чому можна: (28); нерівність трикутника; $\vec c_j\ne0$.*
> 6. **Отже, $\vec\mu$ не нульова в жодному $\Omega\ni a_j$, і $a_j\in\operatorname{supp}\vec\mu$.** — *[[#^thm-support-local|теорема 14]].* ∎

^proof-atomic-support

> [!gap] Атоми з нульовими коефіцієнтами і носій-відрізок
> 1. Доведення використовує $\vec c_j\ne0$ (крок 5). Атом з $\vec c_j=0$ — це не атом: формально $\overline{\{a_\nu\}}$ треба брати лише по $\nu$ з $\vec c_\nu\ne0$.
> 2. **Носій атомарної міри може бути відрізком.** Нехай $a_\nu=\{\nu\theta\}$ (дробова частина), $\theta=\frac{\sqrt5-1}2$, $c_\nu=2^{-\nu}$. Точки $a_\nu$ щільні в $[0,1]$ ([[al.01.02 Abelian groups#^thm-subgroups-of-r|підгрупа $\mathbb Z+\theta\mathbb Z$ щільна]]). Тому $\operatorname{supp}\mu=[0,1]$, хоча $\mu$ «зосереджена» на зліченній множині. Носій — топологічне поняття, а не «де лежить маса». Цю різницю розрізнятиме §04.03: міра множини атомів дорівнює 1, міра її доповнення в $[0,1]$ — нуль. Тести `test_example1_witness`, `test_atomic_support_is_whole_interval`.

^gap-dense-atoms

![[an.04.02-dense-atoms.webp]]

> [!example] Приклади 2–3: носій міри з густиною · с. 469–471 · *Support of p dx*
> 2. $\vec p$ — інтегровна за Ріманом на $\mathbb R$ зі значеннями в банаховому $\vec E$. Тоді $\operatorname{supp}(\vec p\,dx)\subset\operatorname{supp}\vec p$, а для **неперервної** $\vec p$ — рівність.
> 3. $\vec\mu=\sum\vec c_\nu\delta_{(a_\nu)}+\vec p\,dx$, $a_\nu$ різні, $\sum\|\vec c_\nu\|$ локально збіжний, $\vec p$ неперервна: $\operatorname{supp}\vec\mu=\overline{\{a_\nu\}}\cup\operatorname{supp}\vec p$.
>
> *Спирається на:* [[#^thm-support-local|теорема 14]] · [[#^ex-atomic-support|приклад 1]] · [[an.04.01 Riemann integral on the line#^thm-norm|оцінка інтеграла]]

^ex-density-support

> [!proof]- Доведення прикладу 2 (с. 470)
> 1. **$\operatorname{supp}\vec\mu\subset\operatorname{supp}\vec p$.** — *чому можна: якщо носій $\varphi$ у $\complement\operatorname{supp}\vec p$, то $\varphi\vec p\equiv0$ і $\int\varphi\vec p\,dx=0$.*
> 2. **Нехай $\vec p$ неперервна, $\vec p(a)\ne0$. Є відкрите $\omega\ni a$ з $\|\vec p(x)-\vec p(a)\|\le\frac12\|\vec p(a)\|$ на $\omega$ (30).** — *чому можна: неперервність у $a$.*
> 3. **Для відкритого $\Omega\ni a$ і $\varphi\ge0$ з носієм в $\omega\cap\Omega$, $\int\varphi>0$: $\bigl\|\int(\vec p(x)-\vec p(a))\varphi\,dx\bigr\|\le\frac12\|\vec p(a)\|\int\varphi$ (31).** — *чому можна: [[an.04.01 Riemann integral on the line#^thm-norm|$\|\int\vec f\|\le\int\|\vec f\|$]], крок 2, $\varphi\ge0$.*
> 4. **$\bigl\|\int\vec p\varphi\,dx\bigr\|\ge\|\vec p(a)\|\int\varphi-\frac12\|\vec p(a)\|\int\varphi=\frac12\|\vec p(a)\|\int\varphi>0$ (32).** — *чому можна: нерівність трикутника.*
> 5. **Отже, $\{\vec p\ne0\}\subset\operatorname{supp}\vec\mu$, і замикання теж.** — *[[#^thm-support-local|теорема 14]]; носій замкнений.*
>
> **Приклад 3** — те саме, що в прикладі 1, але $\omega$ вибираємо ще й з $\int_\omega\|\vec p\|\le\frac14\|\vec c_j\|$. Тоді $\|\vec\mu(\varphi)\|\ge\|\vec c_j\|-\frac12\|\vec c_j\|-\frac14\|\vec c_j\|=\frac14\|\vec c_j\|$. Для точок поза $\overline{\{a_\nu\}}$ з $\vec p(a)\ne0$ беремо $\omega$ з прикладу 2 без атомів. ∎

![[an.04.02-density-support.svg]]

**Зауваження (с. 470):** для розривної $\vec p$ рівності немає. Якщо $\vec p=0$ скрізь, крім точки $a$, то $\operatorname{supp}\vec p=\{a\}$, але $\vec p\,dx=0$ і її носій порожній. Тест `test_example2_remark_discontinuous_density`.

> [!thm] Теорема 15 (зведення) · с. 471–473 · *Atomic and density measures, summary*
> 1. $a_\nu$ — різні точки $X$, $\vec c_\nu\in\vec E$ (банахів), $\sum_{a_\nu\in K}\|\vec c_\nu\|<\infty$ для компактів $K$. Тоді $\vec\mu=\sum\vec c_\nu\delta_{(a_\nu)}$, $\vec\mu(\varphi)=\sum\vec c_\nu\varphi(a_\nu)$ (32₂) — міра, і
> $$\Bigl\|\sum\vec c_\nu\delta_{(a_\nu)}\Bigr\|_K\le\sum_{a_\nu\in\mathring K}\|\vec c_\nu\|\ \ (32_3),\qquad\Bigl\|\sum\vec c_\nu\delta_{(a_\nu)}\Bigr\|\le\sum\|\vec c_\nu\|\ \ (32_4).$$
> 2. $X=\mathbb R$, $\vec p$ — локально інтегровна за Ріманом: $\vec p\,dx\cdot\varphi=\int\vec p\varphi\,dx$ (32₅), $\|\vec p\,dx\|_{[a,b]}\le\int_{[a,b]}\|\vec p\|\,dx$ (32₆).
> 3. На компактному $[a,b]$: $\bigl\|\sum\vec c_\nu\delta_{(a_\nu)}+\vec p\,dx\bigr\|_{[a,b]}\le\sum_{a_\nu\in[a,b]}\|\vec c_\nu\|+\int_{[a,b]}\|\vec p\|\,dx$ (32₇).
> 4. Носії — як у прикладах 1–3.
>
> Для скалярного $\vec E$ усі нерівності стають рівностями.
>
> *Спирається на:* [[#^thm-norm-sum|(16)]] · [[#^ex-atomic-support|приклад 1]] · [[#^ex-density-support|приклади 2–3]] · [[#^gap-vector|напівваріація]]

^thm-summary

Виноска на с. 472 підтверджує нашу [[#^gap-vector|прогалину про напівваріацію]] для атомів. Нехай $\vec E=\mathbb R^n$ з нормою $\|x\|_p=(\sum|x_i|^p)^{1/p}$, $1<p\le\infty$, і $\vec\mu=\sum_{\nu=1}^n\vec e_\nu\delta_{(a_\nu)}$ (базисні вектори). Тоді $\|\vec\mu(\varphi)\|=(\sum|\varphi(a_\nu)|^p)^{1/p}$, супремум досягається при $\varphi=1$ і дорівнює $n^{1/p}<n=\sum\|\vec e_\nu\|$. Тест `test_footnote_p472_vector_atoms_norm`.

> [!verify] с. 465–473: носій
> Звірте: означення «міра нульова в $\Omega$» і виноску про відкриту $\Omega$ (с. 465); доведення теореми 13 і виноску про $\varphi=\sum\alpha_i\varphi$ (с. 466); теорему 13₂ і її доведення (с. 467); (27₂)–(27₄); (28)–(29) і число $\frac12$; (30)–(32); оцінку $\frac14\|\vec c_j\|$ у прикладі 3; (32₂)–(32₇), зокрема $\mathring K$ у (32₃) і $[a,b]$ (не внутрішність) у (32₇); виноску на с. 472 з $n^{1/p}$.

^verify-p465-support

### Продовження на функції з некомпактним носієм (с. 473–474)

Чому б не обчислити $\mu(1)$ — повну масу? Функція $1$ не має компактного носія, тож формально вона не пробна. Але якщо носій міри компактний, «лишня» частина $1$ лежить там, де $\mu=0$. Шварц робить це строго, і загальніше: досить, щоб **перетин** носіїв був компактним.

> [!thm] Теорема 16 · с. 473–474 · *Extension to functions with non-compact support*
> $A$, $B$ — замкнені множини з компактним перетином $K=A\cap B$. Для міри $\vec\mu$ з носієм в $A$ і неперервної скалярної $\varphi$ з носієм у $B$ покладемо
> $$\vec\mu(\varphi)=\vec\mu(\alpha\varphi),\tag{IV, 2; 33}$$
> де $\alpha\in\mathscr C(X)$ дорівнює 1 в околі $K$. Значення не залежить від $\alpha$. Відображення лінійне на таких $\varphi$. Якщо $\varphi_n$ (з носіями в $B$) рівномірно збігаються до 0 — навіть лише в околі $K$, — то $\vec\mu(\varphi_n)\to\vec0$. І $\|\vec\mu(\varphi)\|\le\|\vec\mu\|\sup|\varphi|$ (33₂).
>
> *Спирається на:* [[#^cor-urysohn|наслідок 1 теореми 11]] · [[#^thm-support-values|носій і теорема 13₂]]

^thm-extension

> [!proof]- Доведення (с. 473–474)
> 1. **$\alpha$ існує, і $\alpha\varphi\in\mathscr C(X)$.** — *чому можна: [[#^cor-urysohn|наслідок 1]] для компакта $K$; носій $\alpha\varphi$ лежить у $\operatorname{supp}\alpha\cap\operatorname{supp}\varphi$ — замкнена частина компакта.*
> 2. **Незалежність від $\alpha$.** Нехай $\alpha_1$, $\alpha_2$ дорівнюють 1 в околі $K$. Носій $(\alpha_1-\alpha_2)\varphi$ і носій $\vec\mu$ не перетинаються. — *чому можна: точка носія $\vec\mu$ лежить в $A$. Точка носія $(\alpha_1-\alpha_2)\varphi$ лежить в $B$ і в $\operatorname{supp}(\alpha_1-\alpha_2)\subset\complement K$ (різниця нульова в околі $K$). Перетин — у $A\cap B\cap\complement K=\varnothing$.*
> 3. **Тому $\vec\mu((\alpha_1-\alpha_2)\varphi)=\vec0$.** — *чому можна: функція нульова в околі носія $\vec\mu$ ([[#^def-support|наслідок означення]]).*
> 4. **Лінійність і збіжність.** Для $\varphi_1$, $\varphi_2$, $k\varphi$ беремо одну $\alpha$. Якщо $\varphi_n\to0$ рівномірно в околі $K$, то $\alpha\varphi_n\to0$ рівномірно в $\mathscr C_{\operatorname{supp}\alpha}(X)$ (для $\alpha$ з носієм у цьому околі). Далі — неперервність $\vec\mu$ на $\mathscr C_{\operatorname{supp}\alpha}(X)$.
> 5. **(33₂):** з $0\le\alpha\le1$ маємо $|||\alpha\varphi|||\le\sup|\varphi|$, отже $\|\vec\mu(\alpha\varphi)\|\le\|\vec\mu\|\,|||\alpha\varphi|||$ ([[#^def-radon|(2)]]). ∎

^proof-extension

![[an.04.02-extension.svg]]

> [!gap] Що саме стоїть у (33₂)
> У (33₂) стоїть загальна норма $\|\vec\mu\|$, яка може бути $+\infty$. Тоді оцінка тривіальна. Корисніша версія: $\|\vec\mu(\varphi)\|\le\|\vec\mu\|_{L}\sup_L|\varphi|$, де $L=\operatorname{supp}\alpha$ — будь-який компактний окіл $K$. Для неї потрібна $0\le\alpha\le1$ (наслідок 1 її дає). Тест `test_theorem16_estimate`.

^gap-extension

Окремий випадок — **міри з компактним носієм**: їх можна застосувати до будь-якої неперервної $\varphi$, $\vec\mu(\varphi)=\vec\mu(\alpha\varphi)$ з $\alpha=1$ біля носія. Для $\delta_{(a)}$ виходить $\delta_{(a)}(\varphi)=\varphi(a)$ для будь-якої $\varphi$ (у §04.03 — навіть розривної). **Повна маса** — $\vec\mu(1)\in\vec E$. Для $\sum\vec c_\nu\delta_{(a_\nu)}$ з атомами в одному компакті й $\sum\|\vec c_\nu\|<\infty$ вона дорівнює $\sum\vec c_\nu$. Для $\vec p\,dx$ з компактним носієм — $\int\vec p\,dx$. У фізиці це повний (алгебраїчний!) заряд: для диполя $\delta_{(a)}-\delta_{(b)}$ він нульовий. Тест `test_total_mass`.

Те саме обґрунтовує задачу 1 частини 1. Логарифмічний потенціал $U(y)=\mu(\ln\frac1{|x-y|})$ застосовує міру з компактним носієм (кільце) до функції з некомпактним носієм. За теоремою 16 це законно, якщо $y$ не лежить на носії (інакше ядро розривне на носії).

### Принцип склеювання мір (с. 475–476)

> [!thm] Теорема 17 (склеювання) · с. 475 · *Gluing (sheaf) principle for measures*
> $X$ — локально компактний, $(\Omega_i)_{i\in I}$ — відкрите покриття $X$, $\vec\mu_i$ — міри на (локально компактних) $\Omega_i$ зі значеннями в одному нормованому $\vec E$. Якщо на кожному перетині $\Omega_i\cap\Omega_j$ міри $\vec\mu_i$ і $\vec\mu_j$ рівні, то існує єдина міра $\vec\mu$ на $X$, рівна $\vec\mu_i$ в кожній $\Omega_i$.
>
> *Спирається на:* [[#^thm-local-zero|теорема 13]] · [[#^thm-partition|теорема 11]]

^thm-gluing-measures

> [!proof]- Доведення (с. 475–476)
> 1. **Єдиність.** Якщо $\vec\mu_1$, $\vec\mu_2$ обидві підходять, то $\vec\mu_1-\vec\mu_2=0$ в кожній $\Omega_i$, отже в $\bigcup\Omega_i=X$. — *[[#^thm-local-zero|теорема 13]].*
> 2. **Існування (для $X$, зліченного на нескінченності; загальний випадок — модифікацією теореми 11).** Беремо розбиття одиниці $(\alpha_i)$, підпорядковане $(\Omega_i)$, і кладемо
> $$\vec\mu(\varphi)=\sum_i\vec\mu_i(\alpha_i\varphi).\tag{IV, 2; 33₃}$$
> — *чому можна: [[#^thm-partition|теорема 11]]; $\alpha_i\varphi\in\mathscr C(\Omega_i)$ (носій компактний в $\Omega_i$); на компакті $\operatorname{supp}\varphi$ лише скінченна кількість $\alpha_i\not\equiv0$, тож сума скінченна.*
> 3. **$\vec\mu$ — міра.** Лінійність очевидна. Для $\varphi\in\mathscr C_K(X)$: $\|\vec\mu(\varphi)\|\le\sum_{i\in J}\|\vec\mu_i\|_{K_i}\,|||\alpha_i\varphi|||\le\bigl(\sum_{i\in J}\|\vec\mu_i\|_{K_i}\bigr)|||\varphi|||$ (33₄). Тут $J$ — скінченна множина індексів з $\alpha_i\not\equiv0$ на $K$, а $K_i=\operatorname{supp}\alpha_i\cap K$ — компакти в $\Omega_i$. — *чому можна: (2) для кожної $\vec\mu_i$; $0\le\alpha_i\le1$.*
> 4. **$\vec\mu=\vec\mu_j$ в $\Omega_j$.** Якщо $\operatorname{supp}\varphi\subset\Omega_j$ компактний, то $\operatorname{supp}\alpha_i\varphi\subset\Omega_i\cap\Omega_j$, де $\vec\mu_i=\vec\mu_j$. Тому $\vec\mu(\varphi)=\sum\vec\mu_j(\alpha_i\varphi)=\vec\mu_j(\sum\alpha_i\varphi)=\vec\mu_j(\varphi)$ (33₅). — *чому можна: умова на перетинах; лінійність $\vec\mu_j$; $\sum\alpha_i=1$.* ∎

^proof-gluing-measures

![[an.04.02-gluing-measures.svg]]

Теорема 17 — те, що в сучасній мові називають **пучком** (*sheaf*): міри «склеюються» з локальних даних, узгоджених на перетинах. Без умови узгодженості формула (33₃) теж дає міру, але вона залежить від вибору розбиття одиниці (тест `test_theorem17_needs_agreement_on_overlaps`). Сама формула (33₃) — та сама, що в наслідку 4 для функцій, лише «двоїста»: там склеювали значення, тут склеюємо функціонали.

> [!verify] с. 473–476: продовження і склеювання
> Звірте: (33), (33₂) і зауваження після теореми 16 («досить рівномірної збіжності в околі $K$»); формулювання теореми 17 і виноску «відкрита множина локально компактного простору локально компактна»; (33₃)–(33₅); посилання на зауваження 3° теореми 11 про загальний випадок.

^verify-p473-extension

### Комплексні й дійсні міри (с. 476–478)

Досі поле скалярів $\mathbb K$ було «будь-яким з двох». Тепер $\mathbb K=\mathbb C$, $\mathscr C(X)=\mathscr C(X;\mathbb C)$, і серед комплексних мір виділяємо дійсні — аналог дійсних чисел серед комплексних.

> [!def] Дійсна міра; спряжена міра · с. 476–477 · *Real measure; conjugate measure*
> Комплексна міра $\mu\in\mathscr C'(X)$ **дійсна**, якщо $\mu(\varphi)\in\mathbb R$ для кожної дійсної $\varphi$. **Спряжена міра**:
> $$\bar\mu(\varphi)=\overline{\mu(\bar\varphi)},\qquad\text{тобто}\qquad\overline{\mu(\varphi)}=\bar\mu(\bar\varphi).\tag{IV, 2; 35}$$
>
> *Спирається на:* [[#^def-radon|міра Радона]]

^def-real-measure

> [!thm] Дійсні міри й розклад $\mu=\mu_1+i\mu_2$ · с. 476–478 · *Real and imaginary parts*
> 1. $\mu$ дійсна ⇔ $\mu(\bar\varphi)=\overline{\mu(\varphi)}$ для всіх комплексних $\varphi$ (34) ⇔ $\mu=\bar\mu$.
> 2. $\bar\mu$ — міра; $\bar{\bar\mu}=\mu$; $\mu\mapsto\bar\mu$ — напівлінійна бієкція: $\overline{\mu_1+\mu_2}=\bar\mu_1+\bar\mu_2$, $\overline{k\mu}=\bar k\bar\mu$ (37).
> 3. Кожна $\mu$ єдиним чином записується як $\mu=\mu_1+i\mu_2$ з дійсними $\mu_1$, $\mu_2$: $\mu_1=\frac{\mu+\bar\mu}2$, $\mu_2=\frac{\mu-\bar\mu}{2i}$ (38). При цьому $\bar\mu=\mu_1-i\mu_2$.
>
> *Спирається на:* [[#^def-real-measure|означення]]

^thm-real-parts

> [!proof]- Доведення (с. 477–478)
> 1. **(34).** Пишемо $\varphi=\varphi_1+i\varphi_2$ — єдиним чином, $\varphi_1,\varphi_2$ дійсні, неперервні, з компактним носієм. Якщо $\mu$ дійсна, то $\mu(\varphi)=\mu(\varphi_1)+i\mu(\varphi_2)$ і $\mu(\bar\varphi)=\mu(\varphi_1)-i\mu(\varphi_2)$ — спряжені. — *чому можна: лінійність; $\mu(\varphi_k)\in\mathbb R$.* Навпаки, для дійсної $\varphi$ з (34) $\mu(\varphi)=\overline{\mu(\varphi)}$.
> 2. **$\bar\mu$ лінійна:** $\bar\mu(k\varphi)=\overline{\mu(\bar k\bar\varphi)}=\overline{\bar k}\,\overline{\mu(\bar\varphi)}=k\bar\mu(\varphi)$ (36). — *чому можна: спряження в (35) стоїть **двічі**. Кожне окремо дає напівлінійне відображення: $\varphi\mapsto\overline{\mu(\varphi)}$ і $\varphi\mapsto\mu(\bar\varphi)$ напівлінійні (виноска с. 477), а їх композиція лінійна.* Неперервність на $\mathscr C_K(X)$ — бо $|\bar\mu(\varphi)|=|\mu(\bar\varphi)|$.
> 3. **(38).** Якщо $\mu=\mu_1+i\mu_2$ з дійсними $\mu_k$, то з (37) і $\bar\mu_k=\mu_k$ маємо $\bar\mu=\mu_1-i\mu_2$. Звідси $\mu_1$, $\mu_2$ однозначні. Навпаки, міри (38) збігаються зі своїми спряженими, тобто дійсні. ∎

^proof-real-parts

![[an.04.02-conjugate.svg]]

**Приклад (с. 480).** Для $\mu=\sum c_\nu\delta_{(a_\nu)}+p\,dx$ маємо $\bar\mu=\sum\bar c_\nu\delta_{(a_\nu)}+\bar p\,dx$ (40). Міра дійсна ⇔ $\sum(c_\nu-\bar c_\nu)\delta_{(a_\nu)}+(p-\bar p)\,dx=0$. Для неперервної $p$ це означає, що всі $c_\nu$ дійсні і $p$ дійсна ([[#^ex-density-support|приклад 3]]: носій нульової міри порожній). Для розривної $p$ — ні. Наприклад, $p=1+i\chi_{\{1/2\}}$ не дійсна, але $p\,dx=\operatorname{Re}p\,dx$, бо $(p-\operatorname{Re}p)\,dx=\frac{p-\bar p}2dx=0$. Тест `test_example_p480_discontinuous_imaginary_part`.

### Додатні міри (с. 478–481)

> [!def] Додатна міра; порядок · с. 478 · *Positive measure; order*
> Комплексна міра $\mu$ **додатна**, $\mu\ge0$, якщо $\mu(\varphi)\ge0$ для кожної $\varphi\ge0$ з $\mathscr C(X)$. Тоді $\mu$ дійсна і монотонна: $\varphi_1\le\varphi_2\Rightarrow\mu(\varphi_1)\le\mu(\varphi_2)$. Для дійсних мір $\mu\ge\nu$ означає $\mu-\nu\ge0$.
>
> *Спирається на:* [[#^def-real-measure|дійсна міра]]

^def-positive

Чому додатна міра дійсна: кожна дійсна $\varphi$ — різниця двох невід'ємних, $\varphi=|\varphi|-(|\varphi|-\varphi)$, тож $\mu(\varphi)\in\mathbb R$. Монотонність: $\mu(\varphi_2)-\mu(\varphi_1)=\mu(\varphi_2-\varphi_1)\ge0$. Lean: `Atlas.An0402.positive_monotone`.

> [!thm] Оцінки для додатних мір · с. 478–479 · *Estimates for positive measures*
> Для $\mu\ge0$ і будь-якої (дійсної чи комплексної) $\varphi\in\mathscr C(X)$:
> $$|\mu(\varphi)|\le\mu(|\varphi|).\tag{IV, 2; 39₂}$$
> Тому норму додатної міри можна рахувати на функціях $0\le\varphi\le1$:
> $$\|\mu\|_K=\sup_{\substack{\varphi\in\mathscr C_K(X)\\0\le\varphi\le1}}\mu(\varphi),\qquad\|\mu\|=\sup_{\substack{\varphi\in\mathscr C(X)\\0\le\varphi\le1}}\mu(\varphi).\tag{IV, 2; 39₇}$$
>
> *Спирається на:* [[#^def-positive|додатна міра]] · [[#^cor-decomposable|наслідок 8 теореми 11]]

^thm-positive-estimates

> [!proof]- Доведення (с. 478–479)
> 1. **Дійсна $\varphi$:** $-|\varphi|\le\varphi\le|\varphi|$, тож $-\mu(|\varphi|)\le\mu(\varphi)\le\mu(|\varphi|)$. — *чому можна: монотонність (Lean: `Atlas.An0402.positive_abs_le`).*
> 2. **Комплексна $\varphi$** — складніше: $|\varphi|$ нелінійно залежить від $\varphi_1$, $\varphi_2$. Нехай $K=\operatorname{supp}\varphi$, $\mathcal V$ — компактний окіл $K$. За [[#^cor-decomposable|наслідком 8]] є розкладна $\psi=\sum_{i=1}^Ng_i\psi_i$, $g_i\in\mathbb C$, $\psi_i\ge0$ з носіями в $\mathcal V$ (39₃), така що
> $$\Bigl|\varphi(x)-\sum g_i\psi_i(x)\Bigr|\le\frac{\varepsilon}{2\|\mu\|_{\mathcal V}}\ (39_4),\qquad\Bigl||\varphi(x)|-\sum|g_i|\psi_i(x)\Bigr|\le\frac{\varepsilon}{2\|\mu\|_{\mathcal V}}\ (39_5).$$
> 3. **Оцінка:** $|\mu(\varphi)|\le\bigl|\sum g_i\mu(\psi_i)\bigr|+\frac\varepsilon2\le\sum|g_i|\mu(\psi_i)+\frac\varepsilon2\le\mu(|\varphi|)+\varepsilon$ (39₆). — *чому можна: (39₄) і (2); нерівність трикутника для чисел $g_i\mu(\psi_i)$ з $\mu(\psi_i)\ge0$; (39₅) і (2).*
> 4. **$\varepsilon$ довільне.** (39₇): для $|\varphi|\le1$ маємо $|\mu(\varphi)|\le\mu(|\varphi|)$, і $0\le|\varphi|\le1$ з тим самим носієм. ∎

^proof-positive-estimates

Через (39₇) додатна $\mathbb C$-міра має ту саму норму, що й її $\mathbb R$-версія $\mu_{\mathbb R}$ (на дійсних функціях). Для довільної комплексної міри це хибно — приклад $\delta_{(a)}+i\delta_{(b)}$ ([[#^ex-complex-real|частина 1]]). Норма — це sup по всіх комплексних $\varphi$; для дійсної міри досить дійсних $\varphi$ (доведемо нижче), для додатної — $\varphi\ge0$. Тест `test_positive_norm39_7`.

**Порядок.** $\mu\le\nu$ — справжній порядок на дійсних мірах: з $\mu\le\nu\le\mu$ випливає $\mu(\varphi)=\nu(\varphi)$ для $\varphi\ge0$, а отже для всіх. Він узгоджений з лінійною структурою (39₈): $\mu_1\le\nu_1$, $\mu_2\le\nu_2\Rightarrow\mu_1+\mu_2\le\nu_1+\nu_2$; $\mu\le\nu$, $k\ge0\Rightarrow k\mu\le k\nu$. Векторний простір з таким порядком Шварц називає **напівупорядкованим векторним простором** (*ordered vector space*).

**Критерій додатності (с. 481).** Міра (15) з $c_\nu\ge0$, $p\ge0$ додатна. Для неперервної $p$ — і навпаки. Якщо $c_j<0$ або $p(a)<0$, то функції $\varphi\ge0$ з прикладів 1–3 (с. 468–471) дають $\mu(\varphi)<0$. Тест `test_positivity_criterion_p481`.

### Решітки (с. 481–489)

> [!def] Решітка; повна решітка · с. 481–482 · *Lattice; complete lattice*
> Упорядкована множина $E$ — **решітка**, якщо кожні два елементи мають точну верхню й точну нижню грані. **Повна решітка** (у Шварца; сучасна назва — *умовно повна*, *Dedekind complete*): кожна непорожня обмежена зверху частина має sup (тоді обмежена знизу має inf). $\mathbb R$, $\mathbb R^X$ — повні решітки. $(\mathbb R^X)_c$ (дійсні неперервні функції) — решітка, але **не повна**. Многочлени на $\mathbb R$ з поточковим порядком — навіть не решітка (вправа 12).
>
> *Спирається на:* [[an.01.04 Order relations|відношення порядку]]

^def-lattice

> [!thm] Решітка в упорядкованому векторному просторі · с. 481–482 · *Lattice calculus*
> Упорядкований векторний простір $E$ — решітка ⇔ для кожного $e$ існує $e^+=\sup(e,0)$. Тоді:
> - $\sup(e,f)=e+(f-e)^+$, $\inf(e,f)=-\sup(-e,-f)$, $\sup(e,f)+\inf(e,f)=e+f$;
> - $e=e^+-e^-$, $e^-=(-e)^+\ge0$; серед усіх розкладів $e=e_1-e_2$, $e_i\ge0$, частини $e^\pm$ найменші: $e_1=e^++a$, $e_2=e^-+a$, $a\ge0$;
> - $\inf(e^+,e^-)=0$ (диз'юнктність); $|e|=\sup(e,-e)=e^++e^-=\sup(e^+,e^-)$.
>
> *Спирається на:* [[#^def-lattice|решітка]]

^thm-lattice-calculus

> [!proof]- Доведення (с. 481–482)
> 1. **$e+(f-e)^+$ — найменша мажоранта $e$, $f$.** Вона мажорує $e+0=e$ і $e+(f-e)=f$. Якщо $g\ge e$, $g\ge f$, то $g-e\ge0$ і $g-e\ge f-e$, отже $g-e\ge(f-e)^+$. — *чому можна: означення $(f-e)^+$; порядок узгоджений з додаванням.*
> 2. **$\sup(e,f)+\inf(e,f)=e+f$.** $\sup(e-h,f-h)=\sup(e,f)-h$; з $h=e+f$: $\sup(-f,-e)=\sup(e,f)-(e+f)$, тобто $-\inf(e,f)=\sup(e,f)-e-f$. — *чому можна: зсув — ізоморфізм порядку.*
> 3. **$e=e^+-e^-$:** $e=e+0=\sup(e,0)+\inf(e,0)=e^+-\sup(-e,0)$. — *крок 2.*
> 4. **Мінімальність:** якщо $e=e_1-e_2$, $e_i\ge0$, то $e_1\ge e$ і $e_1\ge0$, тож $e_1\ge e^+$; $e_2=e_1-e\ge-e$ і $\ge0$, тож $e_2\ge e^-$. І $e_1-e^+=e_2-e^-=:a\ge0$.
> 5. **$\inf(e^+,e^-)=e^++\inf(0,e^--e^+)=e^++\inf(0,-e)=e^+-\sup(0,e)=0$.**
> 6. **$|e|$:** $|e|+e=\sup(2e,0)=2e^+$, отже $|e|=2e^+-e=e^++e^-$. Оскільки $\inf(e^+,e^-)=0$, з кроку 2 $e^++e^-=\sup(e^+,e^-)$. ∎
>
> Lean: `Atlas.An0402.pos_sub_neg`, `Atlas.An0402.abs_eq_pos_add_neg`, `Atlas.An0402.sup_add_inf'`, `Atlas.An0402.sup_eq_add_posPart`, `Atlas.An0402.pos_inf_neg`.

^proof-lattice-calculus

Аналогія Шварца (виноска с. 481): $e^-\ge0$, і «від'ємною частиною» краще називати $-e^-$. Так само уявна частина $a+bi$ — це $b$, хоча цієї назви більше заслуговує $bi$.

> [!thm] Теорема 18 (міри — повна решітка) · с. 482–487 · *Real measures form a complete lattice*
> Дійсні міри Радона на локально компактному $X$ утворюють повну решітку. Для дійсної $\mu$ і $\varphi\ge0$:
> $$\mu^+(\varphi)=\sup_{\substack{0\le\psi\le\varphi\\\psi\in\mathscr C(X)}}\mu(\psi)\ (41),\qquad|\mu|(\varphi)=\sup_{\substack{|\psi|\le\varphi\\\psi\in\mathscr C(X)}}\mu(\psi)\ (41_3),$$
> $$\|\mu\|=\|\mu^+\|+\|\mu^-\|=\||\mu|\|\quad(41_2)$$
> на $X$ і на кожному компакті. Отже, $\mu(\varphi)\le\mu^+(\varphi)$, $-\mu(\varphi)\le\mu^-(\varphi)$ для $\varphi\ge0$, і $|\mu(\varphi)|\le|\mu|(|\varphi|)$ для будь-якої $\varphi$.
>
> *Спирається на:* [[#^thm-lattice-calculus|решітка у векторному просторі]] · [[#^thm-positive-estimates|(39₇)]] · [[#^cor-urysohn|наслідок 1 теореми 11]]

^thm-lattice-measures

> [!proof]- Доведення: $\mu^+$ існує (с. 483–485)
> 1. **Означимо $\mu^+$ на $\mathscr C^+(X)=\{\varphi\ge0\}$ формулою (41).** Значення скінченне: $|\mu(\psi)|\le\|\mu\|_K|||\psi|||\le\|\mu\|_K|||\varphi|||$, $K=\operatorname{supp}\varphi$. І $\mu^+(\varphi)\ge0$ (бо $\psi=0$ допустима). — *чому можна: (2).*
> 2. **Адитивність на $\mathscr C^+$ (41₄).** «$\ge$»: якщо $0\le\psi_k\le\varphi_k$, то $0\le\psi_1+\psi_2\le\varphi_1+\varphi_2$ і $\mu(\psi_1)+\mu(\psi_2)\le\mu^+(\varphi_1+\varphi_2)$. «$\le$»: для $0\le\psi\le\varphi_1+\varphi_2$ покладемо $\psi_1=\inf(\psi,\varphi_1)$, $\psi_2=\psi-\psi_1$. Тоді $0\le\psi_k\le\varphi_k$ (перевірити окремо, де $\psi\le\varphi_1$ і де $\psi>\varphi_1$), і $\mu(\psi)=\mu(\psi_1)+\mu(\psi_2)\le\mu^+(\varphi_1)+\mu^+(\varphi_2)$. — *чому можна: $\inf$ неперервних неперервний; лінійність $\mu$.*
> 3. **Продовження на дійсні $\varphi$:** $\varphi=\varphi_1-\varphi_2$, $\varphi_k\ge0$, і $\mu^+(\varphi)=\mu^+(\varphi_1)-\mu^+(\varphi_2)$. Від розкладу не залежить: з $\varphi_1-\varphi_2=\varphi_3-\varphi_4$ маємо $\varphi_1+\varphi_4=\varphi_2+\varphi_3$, і (41₄) дає потрібне. Лінійність — так само. — *чому можна: (41₄). Брати лише $\varphi^\pm$ не можна, бо $(\varphi+\psi)^+\ne\varphi^++\psi^+$ (виноска с. 484).*
> 4. **Неперервність на $\mathscr C_K(X;\mathbb R)$:** беремо $\alpha\in\mathscr C(X)$, $\alpha=1$ біля $K$, $k=\mu^+(\alpha)$. Тоді $-|||\varphi|||\alpha\le\varphi\le|||\varphi|||\alpha$ (41₅), звідки $|\mu^+(\varphi)|\le k|||\varphi|||$. — *чому можна: [[#^cor-urysohn|наслідок 1]]; монотонність $\mu^+$ (крок 1: $\mu^+\ge0$).* Попутно доведено загальне: **лінійна форма на $\mathscr C(X)$, невід'ємна на $\mathscr C^+(X)$, автоматично є мірою** (виноска с. 485).
> 5. **$\mu^+=\sup(\mu,0)$.** $\mu^+\ge\mu$ (взяти $\psi=\varphi$) і $\mu^+\ge0$. Якщо $\nu\ge0$, $\nu\ge\mu$, то для $0\le\psi\le\varphi$: $\nu(\varphi)\ge\nu(\psi)\ge\mu(\psi)$, отже $\nu(\varphi)\ge\mu^+(\varphi)$. — *[[#^thm-lattice-calculus|досить $e^+$]].*

^proof-lattice-plus

> [!proof]- Доведення: норми (41₂), (41₃) і повнота (с. 485–487)
> 1. **(41₂).** $\|\mu\|_K\le\|\mu^+\|_K+\|\mu^-\|_K$ очевидно. Навпаки, для $\varepsilon>0$ за (39₇) є $\varphi_1\in\mathscr C_K$, $0\le\varphi_1\le1$, з $\mu^+(\varphi_1)\ge\|\mu^+\|_K-\frac\varepsilon4$. За (41) є $0\le\psi_1\le\varphi_1$ з $\mu(\psi_1)\ge\|\mu^+\|_K-\frac\varepsilon2$. Так само $\psi_2$ з $-\mu(\psi_2)\ge\|\mu^-\|_K-\frac\varepsilon2$. Тоді $\theta=\psi_1-\psi_2\in\mathscr C_K$, $|\theta|\le1$, $\mu(\theta)\ge\|\mu^+\|_K+\|\mu^-\|_K-\varepsilon$.
> 2. **(41₃).** Для $|\psi|\le\varphi$: $\mu(\psi)=\mu(\psi^+)-\mu(\psi^-)\le\mu^+(\psi^+)+\mu^-(\psi^-)\le\mu^+(\varphi)+\mu^-(\varphi)=|\mu|(\varphi)$. Навпаки, ті самі $\psi_1$, $\psi_2$ з кроку 1 (тепер $\le\varphi$) дають $\theta$ з $|\theta|\le\varphi$ і $\mu(\theta)\ge|\mu|(\varphi)-\varepsilon$. Звідси $\||\mu|\|_K=\|\mu\|_K$.
> 3. **Наслідок для $\mathbb C$-мір:** $\mu^\pm$, $|\mu|$ продовжуються на комплексні функції ($\mu^+(\varphi_1+i\varphi_2)=\mu^+(\varphi_1)+i\mu^+(\varphi_2)$) як додатні $\mathbb C$-міри. Тому $\|\mu\|=\||\mu|\|=\|\mu^+\|+\|\mu^-\|$ і для **дійсної $\mathbb C$-міри**: її норму можна рахувати на дійсних $\varphi$. І $|\mu(\varphi)|\le|\mu^+(\varphi)|+|\mu^-(\varphi)|\le|\mu|(|\varphi|)$ для комплексних $\varphi$. — *[[#^thm-positive-estimates|(39₂)]] для $\mu^\pm$.*
> 4. **Повнота.** Нехай $(\mu_i)_{i\in I}$ мажоровано: $\mu_i\le\nu$. Для скінченних $J\subset I$ нехай $\mu_J=\sup_{i\in J}\mu_i$ (решітка). Покладемо для $\varphi\ge0$
> $$\mu_0(\varphi)=\sup_J\mu_J(\varphi)\le\nu(\varphi).\tag{IV, 2; 41₆}$$
> **Увага:** це не $\sup_i\mu_i(\varphi)$! Вже для двох мір $(\sup(\mu_1,\mu_2))(\varphi)\ne\sup(\mu_1(\varphi),\mu_2(\varphi))$: $\mu^+(\varphi)\ne(\mu(\varphi))^+$.
> 5. **Адитивність $\mu_0$:** «$\le$» з $\mu_J(\varphi_1+\varphi_2)=\mu_J(\varphi_1)+\mu_J(\varphi_2)$. «$\ge$»: є $J$, $K$ з $\mu_J(\varphi_1)\ge\mu_0(\varphi_1)-\frac\varepsilon2$, $\mu_K(\varphi_2)\ge\mu_0(\varphi_2)-\frac\varepsilon2$. Для $L=J\cup K$: $\mu_0(\varphi_1+\varphi_2)\ge\mu_L(\varphi_1)+\mu_L(\varphi_2)\ge\mu_0(\varphi_1)+\mu_0(\varphi_2)-\varepsilon$. — *$\mu_L\ge\mu_J,\mu_K$.*
> 6. **Неперервність:** фіксуємо $i$; для $J\ni i$: $\mu_J^+\le\nu^+$, $\mu_J^-\le\mu_i^-$. Тому $|\mu_J(\varphi)|\le(\nu^++\mu_i^-)(|\varphi|)$, і після sup $|\mu_0(\varphi)|\le(\nu^++\mu_i^-)(|\varphi|)$, $\|\mu_0\|_K\le\|\nu^+\|_K+\|\mu_i^-\|_K$. — *[[#^thm-lattice-calculus|мінімальність $e^\pm$]]; sup по $J\ni i$ той самий, бо $\mu_{J\cup\{i\}}\ge\mu_J$.*
> 7. **$\mu_0=\sup\mu_J=\sup\mu_i$.** Мажорує всі $\mu_J$ і за (41₆) найменша з таких. ∎

^proof-lattice-complete

![[an.04.02-plus-witness.webp]]

![[an.04.02-complete-lattice.svg]]

Варто зупинитися на контрасті, який Шварц називає «чудовим». Простір $\mathscr C(X;\mathbb R)$ **не** є повною решіткою: трапеції $f_n\uparrow\chi_{[-1,1]}$ не мають неперервного супремуму. А двоїстий до нього простір мір — **є**: $\sup f_n\,dx=\chi_{[-1,1]}\,dx$. Дуальний простір «добудовує» те, чого бракує вихідному, — як у теорії Лебега (§04.03), де міра множини $\chi_{[-1,1]}$ з'явиться саме як такий супремум. Тест `test_complete_lattice_sup_of_trapezoids`.

> [!def] Абсолютна мажоранта · с. 488 · *Absolute majorant*
> Векторна міра $\vec\mu$ **абсолютно мажорується** дійсною мірою $\lambda\ge0$, якщо $\|\vec\mu(\varphi)\|\le\lambda(\varphi)$ для всіх дійсних $\varphi\ge0$ (42). Тоді $\|\vec\mu(\varphi)\|\le\lambda(|\varphi|)$ для дійсних $\varphi$ будь-якого знака (42₂), а розбиттям одиниці — і для комплексних. Для дійсної $\mathbb C$-міри найменша абсолютна мажоранта — $|\mu|$.
>
> *Спирається на:* [[#^def-vector-measure|векторна міра]] · [[#^thm-lattice-measures|теорема 18]]

^def-majorant

> [!thm] Існування найменшої абсолютної мажоранти · с. 488–489 · *Least absolute majorant; counterexample*
> 1. Якщо $\dim\vec E<\infty$ (базис $\vec e_1,\dots,\vec e_n$ над $\mathbb R$), то $\vec\mu(\varphi)=\sum\mu_i(\varphi)\vec e_i$ зі скалярними $\mathbb R$-мірами $\mu_i$, і $\vec\mu$ мажорується $\max\|\vec e_i\|\sum|\mu_i|$. Тому має **найменшу** абсолютну мажоранту $|\vec\mu|$ — inf непорожньої, обмеженої знизу нулем множини мажорант (повнота решітки). Тоді $\|\vec\mu(\varphi)\|\le|\vec\mu|(|\varphi|)$ і $\|\vec\mu\|\le\||\vec\mu|\|$. Рівність — для скалярних мір, але не для векторних ([[#^thm-summary|виноска до теореми 15]]).
> 2. Те саме для будь-якої міри в банаховому $\vec E$, яка має хоч одну абсолютну мажоранту.
> 3. **Але** міра зі значеннями в нескінченновимірному $\vec E$ може не мати жодної. $X$ компактний нескінченний, $\vec E=\mathscr C(X)$, $\vec\mu(\varphi)=\varphi$.
>
> *Спирається на:* [[#^def-majorant|абсолютна мажоранта]] · [[#^cor-separation|наслідок 6 теореми 11]] · [[#^lemma-bump|лема 1]]

^thm-majorant

> [!proof]- Доведення пункту 3 (с. 489)
> 1. **Нехай $\lambda$ — абсолютна мажоранта.** Тоді для $\varphi\ge0$: $|||\varphi|||=\|\vec\mu(\varphi)\|\le\lambda(\varphi)$.
> 2. **Для кожного $n$ є $n$ попарно неперетинних відкритих множин.** — *чому можна: $X$ нескінченний; [[#^cor-separation|наслідок 6]] для $n$ одноточкових (замкнених) множин.*
> 3. **У кожній — неперервна $\alpha_i$, $0\le\alpha_i\le1$, з носієм у ній і значенням 1 у точці.** — *[[#^lemma-bump|лема 1]].*
> 4. **$n\le\sum\lambda(\alpha_i)=\lambda(\sum\alpha_i)\le\lambda(1)$** — неможливо для всіх $n$, бо $\lambda(1)<\infty$ ($X$ компактний). — *чому можна: крок 1 з $|||\alpha_i|||=1$; лінійність; $\sum\alpha_i\le1$ (носії не перетинаються) і монотонність $\lambda$.* ∎

![[an.04.02-no-majorant.svg]]

**Зауваження (с. 489).** $|\mu|$ досі було означене лише для дійсних мір. Тепер його можна означити і для комплексної $\mathbb C$-міри та будь-якої міри зі значеннями в скінченновимірному $\vec E$ — як найменшу абсолютну мажоранту. Наприклад, для $\vec p\,dx$ це $\|\vec p\|\,dx$ (повна варіація з [[#^gap-vector|прогалини про напівваріацію]]). Тест `test_absolute_majorant_vector_density`.

> [!gap] Повна варіація як найменша мажоранта
> Шварц не обчислює $|\vec\mu|$ для мір з густиною. Для $\vec\mu=\vec p\,dx$ з неперервною $\vec p$ і евклідовою нормою в $\mathbb R^n$ маємо $|\vec\mu|=\|\vec p\|\,dx$. Мажоранта: $\|\int\varphi\vec p\|\le\int\varphi\|\vec p\|$ для $\varphi\ge0$. Найменша: якщо $\lambda\ge0$ мажорує, то для $\varphi\ge0$ з малим носієм біля $x_0$ маємо $\lambda(\varphi)\ge\|\int\varphi\vec p\|\approx\|\vec p(x_0)\|\int\varphi$. Розбиттям одиниці склеюємо: $\lambda\ge\|\vec p\|\,dx$. Звідси $\|\vec\mu\|$ (напівваріація) $\le\||\vec\mu|\|$ (повна варіація) $=\int\|\vec p\|$. Приклад $(\cos x,\sin x)$ — 4 проти $2\pi$.

^gap-total-variation

> [!verify] с. 476–489: дійсні, додатні міри; решітки
> Звірте: (34)–(40) і таблицю (39); виноску с. 477 про подвійне спряження; означення додатної міри; (39₂)–(39₈); критерій додатності с. 481 і виноску (теореми 52–54); означення решітки й повної решітки; формули для $e^\pm$, $|e|$; теорему 18: (41), (41₂)–(41₆), «Увага» на с. 486; (42), (42₂); контрприклад с. 489 з $\vec E=\mathscr C(X)$; останнє зауваження про $|\vec\mu|$.

^verify-p476-lattice

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $\lVert\sum c_\nu\delta_{(a_\nu)}\rVert=\sum\lvert c_\nu\rvert$ (7) | $a_\nu$ різні | $\delta_{(a)}-\delta_{(a)}=0$, а $\sum\lvert c_\nu\rvert=2$ |
| $\sum c_\nu\delta_{(a_\nu)}$ — міра на $X$ | $\sum_{a_\nu\in K}\lvert c_\nu\rvert<\infty$ для компактів $K\subset X$ | $\sum_n\delta_{(1/n)}$: міра на $]0,\infty[$, але не на $\mathbb R$ — компакт $[0,1]$ містить усі атоми |
| $\lVert\mu\rVert_K$ враховує атом у $a$ | $a\in\mathring K$ | $\lVert\delta_{(0)}\rVert_{[0,1]}=0$: атом на межі |
| $\lVert\mu\rVert<\infty$ | міра обмежена | $e^{x^2}dx$: усі $\lVert\mu\rVert_K<\infty$, але $\lVert\mu\rVert=\infty$ |
| $dx$ неперервна | на кожному $\mathscr C_K(\mathbb R)$ | на всьому $(\mathscr C(\mathbb R),\sup)$ — ні: $\lVert\varphi_n\rVert=\frac1n$, $\int\varphi_n\approx n$ |
| $\lVert\vec p\,dx\rVert=\int\lVert\vec p\rVert$ | $\vec p$ сталого напрямку (або скалярна) | $\vec p=(\cos x,\sin x)$: 4 проти $2\pi$ |
| $\lVert\mu_{\mathbb R}\rVert=\lVert\mu\rVert$ | коефіцієнти дійсні | $\delta_{(a)}+i\delta_{(b)}$: $\sqrt2$ проти 2 |
| $\mu_n\to dx$ за нормою | — | суми Рімана $\mu_n\to dx$ на кожній $\varphi$, але $\lVert\mu_n-dx\rVert\approx2$ |

![[an.04.02-weak-not-norm.svg]]

Останній рядок таблиці — міст до §04.07. Квадратурні формули збігаються до $dx$ на кожній пробній функції. Але за нормою (16) атомарна і розсіяна міри завжди «далекі»: $\|\mu_n-dx\|=\|\mu_n\|+\|dx\|$. Тест `test_riemann_sums_converge_weakly_not_in_norm`.

Контрприклади до розбиття одиниці:

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| розбиття одиниці для кожного покриття (теорема 11) | $X$ зліченний на нескінченності (паракомпактний) | «довга пряма»: локально як $\mathbb R$, але не паракомпактна |
| $\gamma_1=G(r^2)\in C^\infty$ | $r^2$, а не $r$ | $G(r)$: $r=\lvert x-a\rvert$ не диференційовна в $a$ |
| $\alpha_i\in C^m$ | $m\le\infty$ | аналітична функція з компактним носієм $\equiv0$ |
| $0\le F\le1$ у (22) | $\eta\le1$ | $F(0)=\eta=2$ |
| $\bigcup F_m$ замкнене | сімейство локально скінченне | $\bigcup_n\{1/n\}$ не містить 0 |
| склеєне $G$ неперервне (наслідок 4) | є $\alpha_0$ з носієм у $\complement F$ | без неї стрибок на межі $\mathcal V_a$ |
| продовження Тітце | $Y$ замкнене | $\sin(1/y)$ на $]0,1]$ не продовжується в 0 |
| $\sum_kw(t-kh)\equiv1$ (задача 4) | $h=n/2$ для вікна Ганна | $h=0{,}4n$: сума коливається |

Контрприклади до носія, продовження і склеювання:

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| «$\mu=0$ в $\Omega$» осмислене | $\Omega$ відкрита | $\delta_{(0)}$ «нульова на $[0,1]$» |
| $\operatorname{supp}(\vec p\,dx)=\operatorname{supp}\vec p$ | $\vec p$ неперервна | $p=\chi_{\{a\}}$: $\{a\}$ проти $\varnothing$ |
| носій атомарної міри «малий» | — | $\sum2^{-\nu}\delta_{(\{\nu\theta\})}$: носій $[0,1]$ |
| $\lVert\sum\vec c_\nu\delta\rVert=\sum\lVert\vec c_\nu\rVert$ | $\vec E$ скалярний | $\mathbb R^n$ з $\lVert\cdot\rVert_p$: $n^{1/p}<n$ |
| $\mu(\varphi)=\mu(\alpha\varphi)$ не залежить від $\alpha$ | $A\cap B$ компактний | $dx$ на $[0,\infty[$, $\varphi\equiv1$: $\mu(\alpha_L)\approx L$ |
| склеєна міра не залежить від розбиття | $\mu_i=\mu_j$ на $\Omega_i\cap\Omega_j$ | $dx$ і $2dx$: відповідь залежить від $\alpha_i$ |

Контрприклади до частини 4:

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $p\,dx$ дійсна ⇔ $p$ дійсна | $p$ неперервна | $p=1+i\chi_{\{1/2\}}$: міра дійсна, $p$ — ні |
| $\lVert\mu\rVert=\sup_{0\le\varphi\le1}\lvert\mu(\varphi)\rvert$ (39₇) | $\mu\ge0$ | $\mu=\delta_{(0)}-\delta_{(1)}$: sup дорівнює 1, норма — 2 |
| $\lvert\mu(\varphi)\rvert\le\mu(\lvert\varphi\rvert)$ (39₂) | $\mu\ge0$ | $\mu=-\delta_{(0)}$: $1\le-1$ хибне |
| $(\sup(\mu,\nu))(\varphi)=\max(\mu(\varphi),\nu(\varphi))$ | лише для $\varphi$, зосереджених «на одному боці» | $\mu=\delta_{(0)}-\delta_{(1)}$, $\nu=0$, $\varphi\equiv1$: 1 проти 0 |
| точна верхня грань сімейства існує | сімейство мажороване | $\delta_{(1/n)}$ на $\mathbb R$: $\sum_n\varphi(1/n)=\infty$ |
| sup неперервних функцій неперервний | скінченне сімейство | трапеції $f_n\uparrow\chi_{[-1,1]}$ |
| існує абсолютна мажоранта | $\dim\vec E<\infty$ | $\vec\mu(\varphi)=\varphi\in\mathscr C(X)$ |
| $\lVert\vec\mu\rVert=\lVert\lvert\vec\mu\rvert\rVert$ | скалярна міра | $(\cos x,\sin x)\,dx$ на $[0,2\pi]$: 4 проти $2\pi$ |

## Застосування

### Machine learning / deep learning

> [!ml] Відстані між розподілами — норми мір на різних класах пробних функцій
> Повна варіація (*total variation*) — це рівно норма (16): $\mathrm{TV}(\mu,\nu)=\sup_{|\varphi|\le1}|\mu(\varphi)-\nu(\varphi)|$ (з точністю до множника ½). Вассерштейн-1 — та сама формула, але $\varphi$ 1-ліпшицеві (дуальність Канторовича — Рубінштейна). MMD — $\varphi$ з одиничної кулі RKHS. Усі вони — **інтегральні метрики ймовірностей** (IPM): $\sup_{\varphi\in\mathcal F}|\mu(\varphi)-\nu(\varphi)|$. Міра як лінійна форма тут — робоча мова, а не абстракція. Рядок «$\|\mu_n-dx\|\approx2$» з таблиці — це аргумент статті про Wasserstein GAN. Розподіли з неперетинними носіями (емпіричний і справжній) завжди на TV-відстані 2, і градієнт не несе інформації. А $W_1$ дає $\frac1{2n}$ (задача 2).

> [!ml] Дані — атомарні міри
> Вибірка $x_1,\dots,x_N$ — це емпірична міра $\frac1N\sum\delta_{(x_i)}$, а функція втрат — значення міри на функції: $\frac1N\sum\ell(x_i)=\hat\mu(\ell)$. Kernel mean embedding — це $\hat\mu$, застосована до $k(\cdot,y)$. Атомарні міри зі змінними вагами й точками — основа методів частинок (Stein variational gradient descent, частинкові фільтри). Mixture density networks — змішування атомів і густин, як (15).

> [!ml] Розклад Жордана: TV-відстань, оптимальний дискримінатор, ReLU
> Для ймовірностей $P$, $Q$ різниця $P-Q$ — дійсна міра з повною масою 0. Тоді $\mathrm{TV}(P,Q)=(P-Q)^+(1)=(P-Q)^-(1)=\frac12\|P-Q\|$ ([[#^thm-lattice-measures|(41₂)]]). Множина, де живе $(P-Q)^+$ (для густин — $\{p>q\}$, *множина Хана*), — це **оптимальний дискримінатор**: тест «$x\in\{p>q\}$» розрізняє $P$ і $Q$ з перевагою рівно TV (лема Шеффе, задача 9). Формула (41) $\mu^+(\varphi)=\sup_{0\le\psi\le\varphi}\mu(\psi)$ — це варіаційне формулювання: дискримінатор GAN шукає $\psi$ серед неперервних, і супремум **не досягається**, бо $\chi_{\{p>q\}}$ розривна (анімація до формули (41)). Решітковий апарат $e=e^+-e^-$, $|e|=e^++e^-$ — це також $x=\operatorname{ReLU}(x)-\operatorname{ReLU}(-x)$, $|x|=\operatorname{ReLU}(x)+\operatorname{ReLU}(-x)$. Будь-яку кусково-лінійну функцію можна записати через $\sup$ та $\inf$ афінних, тобто ReLU-мережі — це обчислення в решітці.

### Scientific ML і чисельні методи

> [!ml] Додатність як обмеження: схеми, що зберігають знак
> Густина, концентрація, ймовірність — додатні міри, і чисельна схема чи нейромережа, що їх наближає, має зберігати $\mu\ge0$. Нерівність (39₂) $|\mu(\varphi)|\le\mu(|\varphi|)$ — причина, чому для додатних квадратур (Гаусс, Кленшоу — Кертіс) похибка контролюється $\sum w_i=\mu(1)$, а для формул з від'ємними вагами (Ньютон — Котс високих порядків) $\sum|w_i|=\||\mu|\|$ росте і схема нестійка. Те саме в нейрооператорах для рівнянь Фоккера — Планка й кінетики: вихід пропускають через softplus або exp, щоб отримати додатну міру; знакозмінні «міри» дають від'ємні ймовірності.

> [!ml] Точкові джерела, функція Гріна, квадратури
> Права частина PDE часто — міра, а не функція: точкове джерело $-\Delta u=\delta_{(a)}$ (функція Гріна), сила, прикладена в точці балки (задача 3), лінійний заряд. Слабке формулювання FEM — це саме «$\mu(\varphi)$ для пробних $\varphi$». Тому FEM з δ-джерелами коректний, а «сильна» постановка PINN з δ — ні: нейромережа має наблизити функцію з особливістю, і втрату рахують у точках, де $\delta$ «не видно». Квадратура (Гаусс, Сімпсон, Монте-Карло) — атомарна міра, що наближає $dx$ у широкому сенсі (§04.07), але ніколи за нормою (16).

> [!ml] Розбиття одиниці в ML: гейтинг, нормовані RBF, інтерполяція
> **Mixture of experts.** Вихід $\sum_ig_i(x)f_i(x)$ з гейтингом $g=\operatorname{softmax}$: $g_i\ge0$, $\sum g_i=1$. Це розбиття одиниці, але без компактних носіїв — кожен експерт «відповідає» всюди, хоч і з малою вагою. Розріджений top-$k$ гейтинг наближає його до справжнього локально скінченного. Оцінка задачі 5 ($|\sum g_i(f_i-f)|\le\max\varepsilon_i$ на області «відповідальності») пояснює, чому MoE не гірший за найгіршого експерта там, де той відповідає. **Нормовані RBF-мережі** й **інтерполяція Шепарда** (рисунок до теореми 12) — це $\sum\alpha_i(x)y_i$ з $\alpha_i=k(x,x_i)/\sum_jk(x,x_j)$. Звідси принцип максимуму: прогноз не виходить за межі навчальних значень. Те саме Nadaraya — Watson у статистиці та attention у трансформерах: ваги $\operatorname{softmax}(q\cdot k_i)$ — розбиття одиниці на множині ключів, і вихід — опукла комбінація значень.

> [!ml] Склеювання локальних моделей: FBPINN, PUFEM, декомпозиція області
> **Finite basis PINNs** (Moseley, Markham, Nissen-Meyer, 2023) розбивають область на підобласті, що перекриваються. На кожній — своя невелика мережа $f_i$, а розв'язок — $\sum\alpha_if_i$ з гладкими вікнами $\alpha_i$, як у теоремі 11. Локальні мережі вчать «свої» частоти, і спектральне зміщення (*spectral bias*) великої мережі зникає. **Partition of unity FEM** (Babuška — Melenk) і XFEM множать розбиття одиниці на локальні збагачення (сингулярність біля тріщини, осциляції $e^{ikx}$). Похибка склеєного розв'язку контролюється найгіршою локальною, як у [[#^cor-decomposable|наслідку 8]] і задачі 5. Стара алгоритмічна основа — метод Шварца (Германа Шварца, не автора книги) декомпозиції області: кожна підобласть розв'язується окремо, а розбиття одиниці склеює розв'язки.

### Ймовірність і статистика

> [!app] Змішані розподіли
> Ймовірнісна міра — додатна міра Радона з $\mu(1)=1$ (частина 2). Розподіл виду (15) $\sum c_\nu\delta_{(a_\nu)}+p\,dx$ — **змішаний**: моделі з нуль-інфляцією (кількість опадів: з імовірністю $c_0$ рівно 0, інакше густина), цензуровані дані (Тобіт), спайк-і-слеб пріори в баєсівському відборі ознак. Формула (16) — повна варіація між такими розподілами: атомарні й неперервні частини рахуються окремо.

> [!ml] Носій розподілу даних і склеювання
> **Гіпотеза многовиду** (*manifold hypothesis*): носій розподілу даних — многовид малої вимірності в $\mathbb R^D$. Носій тут саме топологічний, як у Шварца. Від нього залежить, чи має сенс KL-дивергенція: якщо носії моделі й даних не перетинаються, $\mathrm{KL}=\infty$, а $W_1$ скінченна. **Mode collapse** у GAN — носій моделі значно менший за носій даних. [[#^thm-support-values|Теорема 13₂]] пояснює, чому дискримінатор може «бачити» лише значення на носіях. **Повна маса** $\mu(1)$ — нормувальна константа ненормованих моделей (energy-based models, $Z=\int e^{-E}$), і [[#^thm-extension|теорема 16]] каже, коли вона визначена без додаткових умов: коли носій компактний.

> [!app] Бази даних і розподілені обчислення: склеювання агрегатів
> Лінійний агрегат (сума, кількість, зважене середнє) — це міра на просторі ключів, застосована до функції. Якщо дані розбиті на шарди з **перекриттям** (репліки), наївна сума агрегатів шардів рахує репліки двічі. Формула склеювання (33₃) $\sum_i\mu_i(\alpha_i\varphi)$ рахує кожен запис з вагами $\alpha_i$, $\sum\alpha_i=1$, і дає точну відповідь для будь-якого розбиття одиниці. Узгодженість реплік на перетинах — умова теореми 17 (задача 7). Та сама схема працює для overlap-add у потокових обчисленнях і для злиття гістограм у Map-Reduce.

> [!app] Функції Урисона в теорії ймовірностей
> Слабка збіжність мір визначається на неперервних обмежених функціях, а ймовірності множин отримують наближенням індикаторів функціями Урисона $\alpha$: $\chi_F\le\alpha\le\chi_\Omega$ ([[#^cor-urysohn|наслідок 1]]). Так доводиться теорема Портманто ($\limsup\mu_n(F)\le\mu(F)$ для замкнених $F$). Сама міра Радона на неперервних функціях визначає значення на множинах лише через такі наближення — це наступний крок Шварца (§04.03).

> [!app] Теорема Ріса і розклад Хана: від додатних форм до ймовірностей
> Виноска с. 485 — «лінійна форма, невід'ємна на $\mathscr C^+(X)$, автоматично неперервна» — це половина теореми Ріса: **кожне** додатне середнє на неперервних функціях є інтегралом за мірою. У ймовірності це означає, що досить задати узгоджене «очікування» $E[\varphi]\ge0$ для $\varphi\ge0$, $E[1]=1$, і розподіл існує. Так будують міри в стохастичному аналізі (Даніель, Колмогоров). Розклад Хана — Жордана $\mu=\mu^+-\mu^-$ використовують у статистиці для різниці розподілів, у теорії ризику — для поділу виграшів і втрат, а в теорії ігор — для знакозмінних мір, що задають ціну коаліцій.

> [!app] CS: повні решітки й нерухомі точки
> «Повна решітка» — та сама структура, що лежить в основі **абстрактної інтерпретації** й аналізу потоків даних у компіляторах: теорема Кнастера — Тарського гарантує найменшу нерухому точку монотонного оператора на повній решітці. Решітка неперервних функцій не повна, і нерухома точка може «втекти» в розривні функції. Решітка мір повна, тому граничні об'єкти існують — це аргумент Шварца на с. 486, і саме він дозволить у §04.03 означити міру множини як супремум.

### Фізика й сигнали

> [!app] Заряди, маси, гребінка Дірака
> Розділ «механіка й фізика» Шварца буквально: електростатика працює з мірами $e\delta_{(a)}+p\,dS+p\,ds$, і потенціал — значення міри на ядрі. Гребінка Дірака $Ш=\sum_{n\in\mathbb Z}\delta_{(n)}$ — міра Радона на $\mathbb R$ з $\|Ш\|_{[-N,N]}=2N-1$ і $\|Ш\|=\infty$. Множення сигналу на $Ш$ — це дискретизація, а формула Пуассона $\sum\hat\varphi(n)=\sum\varphi(n)$ — твердження про перетворення Фур'є міри $Ш$ (тест `test_dirac_comb_radon`).

> [!app] Векторні міри: сили, струми, поляризація
> Розподілене навантаження на конструкції — векторна міра $\vec q(x)\,dx+\sum\vec P_\nu\delta_{(a_\nu)}$ зі значеннями в $\mathbb R^3$. Рівнодійна — $\vec\mu(1)$, момент — $\vec\mu$ на функціях координат (задача 3). Густина струму $\vec j\,dV$, поверхнева поляризація $\vec P\,dS$ — те саме. Прогалина про напівваріацію каже: «найбільша рівнодійна при $|\varphi|\le1$» може бути меншою за $\int\|\vec q\|$, якщо напрям сил змінюється.

> [!app] Overlap-add і розбиття одиниці в обробці сигналів
> Короткочасне перетворення Фур'є (STFT) ріже сигнал вікнами $w(t-kh)$. Якщо зсуви вікон утворюють розбиття одиниці, $\sum_kw(t-kh)\equiv1$ (умова **COLA**, *constant overlap-add*), то синтез overlap-add відновлює сигнал точно: $x=\sum_k w(\cdot-kh)x$. Вікно Ганна з кроком $n/2$ — підручниковий приклад (задача 4). У кодеках MP3/AAC (MDCT) і в спектрограмах для мовних моделей (Whisper, mel-спектрограми) працює те саме — розбиття одиниці на осі часу.

> [!app] Геометрія, графіка, фізика
> **Інтегрування на многовидах.** $\int_M\omega$ визначають як $\sum_i\int\alpha_i\omega$ у картах — саме для цього Шварц доводить версію $C^m$. Формула Стокса, рівняння Максвелла в диференціальних формах, ОТО — усе використовує цей крок. **Графіка й анімація:** B-сплайни утворюють розбиття одиниці (звідси властивість опуклої оболонки), а вага кісток у *linear blend skinning* — теж $\sum w_i=1$. **Квантова теорія поля:** гладкі зрізні функції (*smooth cutoffs*) з компактним носієм — шапочки леми 1. Те, що вони не аналітичні ([[#^gap-bump|прогалина]]), — фізично важливий факт: локалізоване збурення не може мати аналітичного профілю.

> [!app] Додатні й від'ємні заряди; економіка
> Розподіл заряду — дійсна міра. $\mu^+$ і $\mu^-$ — розподіли додатного й від'ємного заряду, $|\mu|$ — «скільки заряду взагалі», а повний заряд $\mu(1)=\mu^+(1)-\mu^-(1)$ (задача 8). Диз'юнктність $\inf(\mu^+,\mu^-)=0$ означає, що в жодній точці немає одночасно і додатного, і від'ємного заряду: розклад «скорочує» все, що можна. В економіці впорядковані векторні простори (*Riesz spaces*) — мова теорії рівноваги: простір товарів упорядкований, ціна — додатний функціонал, а $e^+$, $e^-$ — купівля й продаж.

> [!app] Фізика: де є заряд і скільки його
> Носій розподілу заряду — множина, поза якою поле створюється «ззовні». Потенціал $U(y)=\mu(\ln\frac1{|x-y|})$ визначений поза носієм за [[#^thm-extension|теоремою 16]] і гармонічний там. **Повний заряд** $\mu(1)$ — монопольний момент мультипольного розкладу, дипольний момент — $\vec\mu(x)$. Склеювання — так задають джерела в задачах з декомпозицією області: кожна підобласть знає свої джерела, а на перекриттях вони мають збігатися.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| міра Радона | Radon measure | мера Радона | mesure de Radon |
| спряжений простір | dual space | сопряженное пространство | dual (topologique) |
| міра Дірака, одинична маса | Dirac measure, unit mass | мера Дирака, единичная масса | mesure de Dirac, masse unité |
| атомарна міра | atomic (discrete) measure | атомическая мера | mesure atomique |
| розсіяна міра | diffuse measure | рассеянная мера | mesure diffuse |
| густина | density | плотность | densité |
| інтеграл за мірою | integral with respect to a measure | интеграл от функции по мере | intégrale par rapport à une mesure |
| носій функції; компактний носій | support; compact support | носитель; компактный носитель | support; support compact |
| локально компактний простір | locally compact space | локально компактное пространство | espace localement compact |
| канонічна міра, міра Лебега | Lebesgue measure | каноническая мера, мера Лебега | mesure de Lebesgue |
| локально збіжний ряд | locally convergent series | локально сходящийся ряд | série localement convergente |
| локально інтегровна | locally integrable | локально интегрируемая | localement intégrable |
| векторна міра | vector measure | векторная мера | mesure vectorielle |
| напівваріація; повна варіація | semivariation; total variation | — | semi-variation; variation totale |
| розбиття одиниці, підпорядковане покриттю | partition of unity subordinate to a cover | разложение единицы, соответствующее покрытию | partition de l'unité subordonnée à un recouvrement |
| зліченний на нескінченності | countable at infinity, σ-compact | счетное в бесконечности | dénombrable à l'infini |
| локально скінченне сімейство | locally finite family | локально конечная система | famille localement finie |
| паракомпактний | paracompact | паракомпактное | paracompact |
| нормальний простір | normal space | нормальное пространство | espace normal |
| розкладна функція; скінченного рангу | decomposable; of finite rank | разложимая; конечного ранга | décomposable; de rang fini |
| шапочка | bump function | — | fonction plateau |
| міра дорівнює нулю в Ω | measure vanishes on Ω | мера равна нулю в Ω | mesure nulle dans Ω |
| носій міри | support of a measure | носитель меры | support d'une mesure |
| повна маса | total mass | полная масса | masse totale |
| принцип склеювання мір | gluing (sheaf) principle | принцип кусочной склейки мер | principe de recollement |
| дійсна міра; спряжена міра | real measure; conjugate measure | вещественная мера; сопряженная мера | mesure réelle; mesure conjuguée |
| додатна міра | positive measure | мера ≥ 0, положительная мера | mesure positive |
| напівупорядкований векторний простір | ordered vector space | полуупорядоченное векторное пространство | espace vectoriel ordonné |
| решітка; повна решітка | (vector) lattice; Dedekind complete lattice | решетка; полная решетка | treillis; treillis complet |
| точна верхня грань | supremum, least upper bound | точная верхняя грань | borne supérieure |
| розклад Жордана | Jordan decomposition | — | décomposition de Jordan |
| абсолютна мажоранта | absolute majorant | абсолютная мажоранта | majorante absolue |

> [!verify] Терміни
> Зі скану: «мерами Радона», «сопряженное», «мерой Дирака», «единичной массой в точке», «атомической», «рассеянными», «плотностью», «интегралом от функции $\varphi$ по мере $\mu$», «компактный носитель», «локально сходящимся», «канонической мерой прямой», «мерой Лебега», «локально интегрируемой по Риману», «мерой … со значениями в $\vec E$», «разложением единицы», «счетное в бесконечности», «локально конечна», «паракомпактным», «нормальным», «разложима», «конечного ранга», «мера равна нулю в Ω», «носителем μ», «полной массой», «принцип кусочной склейки мер», «вещественной», «сопряженной», «мера ≥ 0», «полуупорядоченным векторным пространством», «решеткой», «полной решеткой», «абсолютно мажорируема». «Шапочка» і «розклад Жордана» — наші терміни. «Напівваріація» у Шварца не згадана — наше доповнення.

^verify-terms-radon

## Код і тести

- Математика: `src/mathkit/core/radon.py` — нове поняття «міра Радона».
  - Пробні функції `TestFn` (кусково-афінні з компактним носієм), `bump`, `plateau`.
  - Міри на прямій `Measure` (атоми + густина, сума, множення на скаляр), `dirac`, `lebesgue`, `atomic`, `riemann_measure`.
  - Норми: `norm_formula` ((16) з атомами лише у внутрішності), `norm_witness` (свідок Шварца), `atomic_norm_complex`, `atomic_norm_real`.
  - Векторні міри: `vector_density_apply`, `vector_total_variation`, `vector_semivariation_2d`.
  - Фізика: `CurveMeasure` (маса, центр мас), `circle`, `log_potential`.
- Тести: `tests/theorems/test_an_04_02_radon_measures.py` (27 тестів).
- Рисунки: `src/mathkit/figures/analysis/an_04_integral_radon.py` (9 рисунків; анімації — свідок норми й δ як границя густин).
- Частина 2: `src/mathkit/core/partition_unity.py` — нове поняття «розбиття одиниці».
  - Шапочки: `tent_F` (22), `smooth_G` (23), `g_derivative_polys` і `smooth_G_derivative` (24), `bump_rn`.
  - `Partition` (розбиття одиниці для покриття інтервалами), `uniform_cover`; лема 3 — `exhaustion_shells`, `shells_meeting`.
  - Наслідки: `urysohn_1d`, `glue_extension` (з $\alpha_0$ для $\complement F$), `decomposable_approx`; теорема 12 — `tietze_extend_1d`, `dugundji_extend_metric`.
  - Задачі: `hann_shift_sum`, `pu_blend`.
- Тести частини 2: `tests/theorems/test_an_04_02_partition_unity.py` (26 тестів: (24) проти скінченних різниць, $\sum\alpha_i=1$ і носії, вичерпання, Урисон, нормальність, склеювання, наслідок 8, Тітце; контрприклади на $\eta\le1$, покриття, $\alpha_0$, замкненість $Y$).
- Рисунки частини 2: `src/mathkit/figures/analysis/an_04_integral_partition.py` (11 рисунків; гладка шапочка в $\mathbb R^2$ — обертова анімація).
- Частина 3 (у `radon.py`): `apply_fn` (міра на довільній неперервній функції з носієм у відрізку), `cutoff` і `smooth_step` (α з наслідку 1), `extend_apply` (33), `tent`, `recover_atoms` (27₂–27₄), `atom_witness` (свідок (28)–(29)), `glue_measures` (33₃).
- Тести частини 3: `tests/theorems/test_an_04_02_support_gluing.py` (19 тестів: теореми 13, 13₂, наслідок, приклади 1–3, виноска с. 472, теорема 16 і повна маса, теорема 17; контрприклади на компактність перетину й узгодженість на перекриттях).
- Рисунки частини 3: `src/mathkit/figures/analysis/an_04_integral_support.py` (7 рисунків; анімація — атоми, щільні у відрізку).
- Частина 4 (у `radon.py`): `conj_measure` (35), `re_im_parts` (38), `jordan` ($\mu^\pm$), `abs_measure` ($|\mu|$), `plus_witness` (свідки формули (41)), `sup_family_density`.
- Тести частини 4: `tests/theorems/test_an_04_02_real_positive.py` (19 тестів: (34)–(38), приклад с. 480, (39₂), (39₇), критерій додатності, теорема 18 — (41), (41₂), (41₃), sup ≠ max, повнота на трапеціях, немажороване сімейство, абсолютна мажоранта, міра без мажоранти; задачі 8–9).
- Рисунки частини 4: `src/mathkit/figures/analysis/an_04_integral_lattice.py` (6 рисунків; анімація — свідки формули (41)).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/RadonMeasures.lean`
> - міра Дірака на $C(X,\mathbb C)$, $X$ компактний: `Atlas.An0402.dirac`, `Atlas.An0402.dirac_apply`, `Atlas.An0402.dirac_bound`;
> - (2): `Atlas.An0402.radon_bound`; (7₂): `Atlas.An0402.atomic_bound`;
> - мірнотеоретичний δ: `Atlas.An0402.integral_dirac_eq`;
> - приклад 2: `Atlas.An0402.lebesgue_one`, `Atlas.An0402.lebesgue_norm_le`;
> - густина з точністю до скінченної множини: `Atlas.An0402.density_finite_change`;
> - гладка шапочка (23) через `expNegInvGlue`: `Atlas.An0402.capG`, `Atlas.An0402.capG_contDiff`, `Atlas.An0402.capG_eq_zero`, `Atlas.An0402.capG_pos`, `Atlas.An0402.capG_nonneg`;
> - теорема 11 (з mathlib `PartitionOfUnity.exists_isSubordinate`; σ-компактний локально компактний гаусдорфів простір паракомпактний і нормальний): `Atlas.An0402.partition_of_unity`;
> - наслідки 2 і 6: `Atlas.An0402.urysohn`, `Atlas.An0402.separate`; теорема 12 для дійсних функцій зі збереженням меж: `Atlas.An0402.tietze`;
> - носій (мірнотеоретичний, `Measure.support` з mathlib): `Atlas.An0402.support_isClosed`, теорема 14 — `Atlas.An0402.mem_support_iff`, `Atlas.An0402.support_eq_empty`, `Atlas.An0402.support_add` (для додатних мір — рівність), `Atlas.An0402.support_dirac`;
> - теорема 13₂: `Atlas.An0402.integral_eq_of_eqOn_support`; (27₃): `Atlas.An0402.finite_support_decomp`;
> - решітки (с. 481–482), у будь-якій решітково впорядкованій групі: `Atlas.An0402.pos_sub_neg`, `Atlas.An0402.abs_eq_pos_add_neg`, `Atlas.An0402.sup_add_inf'`, `Atlas.An0402.sup_eq_add_posPart`, `Atlas.An0402.pos_inf_neg`;
> - додатні форми на $C(X,\mathbb R)$: монотонність `Atlas.An0402.positive_monotone`, (39₂) для дійсних $\varphi$ — `Atlas.An0402.positive_abs_le`.

## Вправи

**1.** Знайдіть $\|\mu\|_{[0,2]}$ для $\mu=3\delta_{(0)}-2i\delta_{(1)}+\delta_{(2)}+(x-1)\,dx$ на $\mathbb R$. Чому відповідь не 7?

> [!solution]-
> 1. Атоми $0$ і $2$ лежать на межі $[0,2]$, тож не враховуються: будь-яка $\varphi\in\mathscr C_{[0,2]}(\mathbb R)$ має $\varphi(0)=\varphi(2)=0$ — *[[#^gap-boundary|прогалина про межу]]*.
> 2. Атом $1\in\,]0,2[$ дає $|-2i|=2$.
> 3. Густина: $\int_0^2|x-1|\,dx=1$.
> 4. За (16) у варіанті с. 448–449: $\|\mu\|_{[0,2]}=2+1=3$.
>
> «Наївне» $3+2+1+1=7$ — це норма на $\mathscr C([0,2])$ (функції на самому відрізку), а не на $\mathscr C_{[0,2]}(\mathbb R)$. Тест `test_atom_on_boundary_is_invisible` перевіряє той самий ефект.

**2.** Доведіть, що $dx$ не є неперервною лінійною формою на $\mathscr C(\mathbb R)$ з sup-нормою, і що $(\mathscr C(\mathbb R),|||\cdot|||)$ не повний.

> [!solution]-
> 1. $\varphi_n$ — трапеція: $\frac1n$ на $[\frac12,n^2-\frac12]$, лінійно до 0 в $0$ і $n^2$. Тоді $\varphi_n\in\mathscr C(\mathbb R)$ і $|||\varphi_n|||=\frac1n\to0$.
> 2. $\int\varphi_n\,dx=\frac{n^2-\frac12}n\to\infty$. Неперервна лінійна форма переводила б $\varphi_n\to0$ у числа, що прямують до 0 — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded|неперервність ⇔ обмеженість]]*. Суперечність.
> 3. **Неповнота:** $\psi_n=e^{-x^2}\min(1,\max(0,n+1-|x|))$. При $m>n$ функції $\psi_n$ і $\psi_m$ відрізняються лише при $|x|\ge n$, де $e^{-x^2}\le e^{-n^2}$. Тож $|||\psi_n-\psi_m|||\le e^{-n^2}$ — послідовність фундаментальна.
> 4. Рівномірна границя — $e^{-x^2}$, що ніде не дорівнює нулю. Компактного носія немає, тож у $\mathscr C(\mathbb R)$ границі немає.
>
> Тести `test_dx_not_continuous_in_sup_norm_on_c_r`, `test_c_r_sup_norm_not_complete`. Мораль — [[#^gap-topology|прогалина про топологію]].

**3.** Нехай $\mu=\sum_{\nu=1}^mc_\nu\delta_{(a_\nu)}$ з різними $a_\nu$ і комплексними $c_\nu$. Доведіть, що $\frac2\pi\|\mu\|\le\|\mu_{\mathbb R}\|\le\|\mu\|$, і що стала $\frac2\pi$ точна.

> [!solution]-
> 1. **Праворуч:** дійсні $\varphi$ — частина комплексних, тож супремум менший — *означення норми*.
> 2. **Ліворуч.** Для кута $\theta$ беремо дійсну $\varphi$ з $\varphi(a_\nu)=\operatorname{sgn}\operatorname{Re}(c_\nu e^{-i\theta})$, $|\varphi|\le1$ — *[[#^gap-atomic|існування φ]]*. Тоді
> $$\|\mu_{\mathbb R}\|\ge|\mu(\varphi)|\ge\operatorname{Re}\bigl(e^{-i\theta}\mu(\varphi)\bigr)=\sum_\nu|\operatorname{Re}(c_\nu e^{-i\theta})|.$$
> 3. Усереднюємо по $\theta\in[0,2\pi]$: $\frac1{2\pi}\int_0^{2\pi}|\operatorname{Re}(ce^{-i\theta})|\,d\theta=|c|\cdot\frac1{2\pi}\int_0^{2\pi}|\cos t|\,dt=\frac2\pi|c|$. Максимум не менший за середнє: $\|\mu_{\mathbb R}\|\ge\frac2\pi\sum|c_\nu|=\frac2\pi\|\mu\|$ — *(7)*.
> 4. **Точність:** $c_\nu=e^{2\pi i\nu/m}$. При $m\to\infty$ величина $\|\mu_{\mathbb R}\|/m$ — це «рівномірна» сума $\frac1m\sum|\operatorname{Re}(c_\nu e^{-i\theta})|\to\frac2\pi$.
>
> Тест `test_real_norm_constant_2_over_pi_sharp` ($m=16$): відношення в $[\frac2\pi,\frac2\pi+0.01)$. Приклад Шварца ($m=2$): $\sqrt2/2\approx0.707>\frac2\pi\approx0.637$.

**4.** Нехай $p_n(x)=n\max(0,1-n|x|)$. Доведіть, що $\int p_n\varphi\,dx\to\varphi(0)$ для кожної $\varphi\in\mathscr C(\mathbb R)$, але $\|p_n\,dx-\delta_{(0)}\|_{[-1,1]}=2$ для всіх $n\ge2$.

> [!solution]-
> 1. $\int p_n=1$, $p_n\ge0$, носій $[-\frac1n,\frac1n]$. Тому $\bigl|\int p_n\varphi-\varphi(0)\bigr|=\bigl|\int p_n(x)(\varphi(x)-\varphi(0))\,dx\bigr|\le\sup_{|x|\le1/n}|\varphi(x)-\varphi(0)|\to0$ — *неперервність $\varphi$ у 0*.
> 2. $p_n\,dx-\delta_{(0)}$ — сума атома $-1$ у $0\in\,]-1,1[$ і густини $p_n$. За (16) у локальному варіанті: $\|\cdot\|_{[-1,1]}=1+\int|p_n|=2$ — *[[#^thm-norm-sum|(16)]], [[#^gap-boundary|с. 449]]*.
>
> Рисунок — анімація нижче. Слабка збіжність без збіжності за нормою, як і для сум Рімана.

![[an.04.02-dirac-limit.webp]]

**5.** Покажіть, що $\|\mu_n-dx\|_{[-\varepsilon,1+\varepsilon]}=2+2\varepsilon$ для «мір Рімана» $\mu_n=\sum_{k=0}^{n-1}\frac1n\delta_{(k/n)}$, хоча $\mu_n(\varphi)\to\int\varphi\,dx$ для кожної $\varphi\in\mathscr C(\mathbb R)$.

> [!solution]-
> 1. **Збіжність на $\varphi$:** $\mu_n(\varphi)=\sum\frac1n\varphi(\frac kn)$ — сума Коші — Рімана на рівномірному розбитті $[0,1]$ з лівими точками. Вона прямує до $\int_0^1\varphi$ — *[[an.04.01 Riemann integral on the line#^thm-sums|теорема 10 §04.01]]*. А $\int_0^1\varphi$ — це $dx$ на $\varphi$, звужене на $[0,1]$. Для $dx$ на $\mathbb R$ треба брати $\int_{\mathbb R}\varphi$ — тоді збіжність лише за умови, що носій $\varphi$ у $[0,1]$. Правильніше порівнювати з $\chi_{[0,1]}dx$.
> 2. **Норма** $\mu_n-\chi_{[0,1]}dx$ на $K=[-\varepsilon,1+\varepsilon]$: усі атоми $k/n$ у внутрішності $K$, $\sum|c_\nu|=1$; густина $-\chi_{[0,1]}$, $\int|p|=1$. За (16) — 2. Для $\mu_n-dx$ (густина $-1$ на всьому $K$) — $1+(1+2\varepsilon)=2+2\varepsilon$ — *(16)*.
>
> Тест `test_riemann_sums_converge_weakly_not_in_norm`. **Уточнення до формулювання:** при порівнянні з $dx$ на всій прямій слабка збіжність — для $\varphi$ з носієм у $[0,1]$. Тому в тесті й на рисунку $\varphi$ саме така.

**6.** Виведіть рекурсію $P_{k+1}(u)=u^2\bigl(P_k'(u)-P_k(u)\bigr)$ для многочленів у (IV, 2; 24) і обчисліть $P_1$, $P_2$, $P_3$. Чому $\deg P_k=2k$?

> [!solution]-
> 1. **Заміна:** $u=\frac1{\eta^2-s}$, тоді $\frac{du}{ds}=\frac1{(\eta^2-s)^2}=u^2$ — *похідна композиції*.
> 2. **Крок індукції:** якщо $G^{(k)}=P_k(u)e^{-u}$, то $G^{(k+1)}=\bigl(P_k'(u)-P_k(u)\bigr)e^{-u}\cdot u^2$ — *добуток і ланцюгове правило*.
> 3. $P_0=1$, $P_1=-u^2$, $P_2=u^2(-2u+u^2)=u^4-2u^3$, $P_3=u^2\bigl(4u^3-6u^2-u^4+2u^3\bigr)=-u^6+6u^5-6u^4$.
> 4. **Степінь:** множення на $u^2$ додає 2, а $-P_k$ зберігає старший член (похідна його степінь знижує). Тому $\deg P_{k+1}=\deg P_k+2$, $\deg P_k=2k$, старший коефіцієнт $(-1)^k$.
>
> Тест `test_formula24_polynomials`; узгодженість зі скінченними різницями — `test_formula24_matches_finite_differences`.

**7.** Чому не існує розбиття одиниці на $\mathbb R$ з аналітичних функцій, підпорядкованого покриттю $\{]-\infty,1[,\ ]0,+\infty[\}$? А з поліномів?

> [!solution]-
> 1. **Носій $\alpha_1$ лежить у $]-\infty,1[$**, тож $\alpha_1=0$ на $]1,+\infty[$ — *означення підпорядкованості*.
> 2. **Аналітична функція, що дорівнює нулю на інтервалі, тотожно нуль на $\mathbb R$** — *єдиність аналітичного продовження (ряд Тейлора в точці інтервалу нульовий, а множина, де всі похідні нульові, відкрита й замкнена)*. Отже $\alpha_1\equiv0$, і так само $\alpha_2\equiv0$.
> 3. **Тоді $\alpha_1+\alpha_2\equiv0\ne1$** — суперечність. Поліноми аналітичні, тож і з них не можна.
>
> Саме тому лема 1 бере $e^{-1/(\eta^2-s)}$: функція $C^\infty$, але не аналітична в $\eta^2$ ([[#^gap-bump|прогалина]]).

**8.** Для $X=\mathbb R^2$ і $A_n=\{\|x\|\le n\}$ виконайте побудову леми 3 й обчисліть $p(n)$, $q(n)$, $E_n$, $U_n$. Скільки $\overline U_n$ перетинає круг $\|x\|\le R$?

> [!solution]-
> 1. $B_n=\{\|x\|\le n+1\}$ — компактний окіл $A_n$; $C_n=B_0\cup\dots\cup B_n=B_n$ — *кулі вкладені*.
> 2. $D_n=C_n\setminus\mathring C_{n-1}=\{n\le\|x\|\le n+1\}$.
> 3. $p(n)$: найменше $p$ з $\{\|x\|<p+1\}\supset\{\|x\|\le n+1\}$, тобто $p=n+1$. $q(n)$: найбільше $q$ з $\{\|x\|\le q+1\}\subset\{\|x\|<n\}$, тобто $q=n-2$.
> 4. $E_n=C_{n+1}\setminus\mathring C_{n-2}=\{n-1\le\|x\|\le n+2\}$, $U_n=\{n-1<\|x\|<n+2\}$ ([[#^verify-p458-shells|звірка з виноскою]]).
> 5. $\overline U_n$ перетинає $\{\|x\|\le R\}$, коли $n-1\le R$: це $n=0,1,\dots,\lfloor R\rfloor+1$, тобто $\lfloor R\rfloor+2$ шари — скінченно.
>
> Тест `test_lemma3_shells`; рисунок [[#^lemma-exhaustion|до леми 3]].

**9.** Доведіть, що $\operatorname{supp}(\mu+\nu)\subset\operatorname{supp}\mu\cup\operatorname{supp}\nu$, і наведіть приклад строгого включення. Чому для додатних мір (Lean: `Atlas.An0402.support_add`) буде рівність?

> [!solution]-
> 1. **Включення.** Відкрита $\Omega=\complement(\operatorname{supp}\mu\cup\operatorname{supp}\nu)$ лежить у множинах, де $\mu=0$ і де $\nu=0$. Отже, для $\varphi$ з носієм в $\Omega$: $(\mu+\nu)(\varphi)=0+0$. Тобто $\mu+\nu=0$ в $\Omega$, і $\operatorname{supp}(\mu+\nu)\subset\complement\Omega$ — *[[#^def-support|означення носія]]*.
> 2. **Строге:** $\mu=\delta_{(0)}$, $\nu=-\delta_{(0)}$: $\operatorname{supp}(\mu+\nu)=\varnothing\subsetneq\{0\}$. Менш тривіально: $\mu=\chi_{[0,1]}dx$, $\nu=-\chi_{[0,1/2]}dx$, сума $\chi_{]1/2,1]}dx$ має носій $[\frac12,1]\subsetneq[0,1]$.
> 3. **Додатні міри** не скорочуються. Якщо $a\in\operatorname{supp}\mu$, то для кожного околу є $\varphi\ge0$ з носієм у ньому і $\mu(\varphi)>0$ (див. частину 4 про додатні міри). Тоді $(\mu+\nu)(\varphi)\ge\mu(\varphi)>0$.

**10.** Знайдіть носій міри $\mu=\sum_{n\ge1}\frac1{n^2}\bigl(\delta_{(n)}-\delta_{(n+1/n)}\bigr)$ на $\mathbb R$. Чи має $\mu$ повну масу в сенсі теореми 16? Чому $\mu(1)$, обчислене «наївно» як $\sum$ коефіцієнтів, дорівнює нулю, а $\mu(\alpha_L)$ для зрізок $\alpha_L$ — ні?

> [!solution]-
> 1. **Носій.** Атоми $n$ і $n+\frac1n$ різні (для $n\ge2$; при $n=1$ атом $1+1=2$ збігається з атомом $n=2$ — коефіцієнти додаються: $-1+\frac14=-\frac34$). Множина атомів замкнена й дискретна (на кожному компакті скінченно атомів). Тому $\operatorname{supp}\mu=\{1\}\cup\{2\}\cup\{n,\,n+\frac1n:n\ge2\}$ — *[[#^ex-atomic-support|приклад 1]]*.
> 2. **Повна маса за теоремою 16** вимагає компактного $\operatorname{supp}\mu\cap\operatorname{supp}1=\operatorname{supp}\mu$ — а він некомпактний. Отже, $\mu(1)$ не визначене — *[[#^thm-extension|теорема 16]]*.
> 3. **Зрізки.** Якщо $\alpha_L=1$ на $[0,L]$ і спадає до 0 на $[L,L+\delta]$, то $\mu(\alpha_L)$ залежить від того, чи потрапляє $n+\frac1n$ у зону спаду. Наприклад, $L=n+\frac1{2n}$, $\delta<\frac1{2n}$: атом $n$ врахований з вагою 1, а $n+\frac1n$ — ні. $\mu(\alpha_L)$ відрізняється від «наївної» суми на $\frac1{n^2}$ — це прямує до 0, тож у цьому прикладі границя все ж існує: $\sum$ збігається абсолютно. Висновок: для мір зі скінченною **загальною** нормою $\|\mu\|=\sum|c|<\infty$ повну масу можна визначити граничним переходом — це крок §04.03 (інтегровні функції), але не теорема 16.

**11.** Нехай $\mu\ge0$. Доведіть: $a\in\operatorname{supp}\mu$ ⇔ для кожного околу $V\ni a$ є $\varphi\ge0$ з носієм у $V$ і $\mu(\varphi)>0$. (Це закриває крок 3 вправи 9.)

> [!solution]-
> 1. **⇐.** Якщо такі $\varphi$ є для всіх $V$, то $\mu$ не дорівнює нулю в жодному околі $a$, тобто $a\in\operatorname{supp}\mu$ — *[[#^def-support|означення носія]]*.
> 2. **⇒.** $a\in\operatorname{supp}\mu$, $V$ — відкритий окіл. Тоді $\mu\ne0$ у $V$: є $\varphi\in\mathscr C(X)$ з носієм у $V$ і $\mu(\varphi)\ne0$.
> 3. **Розкладаємо:** $\varphi=\varphi_1+i\varphi_2$, $\varphi_k=\varphi_k^+-\varphi_k^-$. Усі чотири частини $\ge0$, неперервні, з носіями в $\operatorname{supp}\varphi\subset V$ — *$t\mapsto t^\pm$ неперервні й зберігають нуль*.
> 4. **$\mu(\varphi)$ — лінійна комбінація $\mu(\varphi_k^\pm)$**, отже хоч одне з цих чисел ненульове. Воно $\ge0$, бо $\mu\ge0$, тому $>0$. ∎

**12.** Доведіть, що многочлени на $\mathbb R$ з поточковим порядком не утворюють решітки: у них немає $\sup(x,0)$.

> [!solution]-
> 1. **Нехай $S$ — найменша многочленна мажоранта $x$ і $0$.** Для кожного $x_0>0$ многочлен $P(x)=x+\lambda(x-x_0)^2$ з $\lambda=\frac1{4x_0}$ теж мажорує обидва: $P\ge x$ очевидно, а $\min P=x_0-\frac1{4\lambda}=0$ (у точці $x_0-\frac1{2\lambda}$). — *пряма перевірка.*
> 2. **Тоді $S\le P$**, і в $x_0$: $S(x_0)\le P(x_0)=x_0$. Разом з $S\ge x$ маємо $S(x_0)=x_0$ для всіх $x_0>0$. — *$S$ найменша.*
> 3. **Многочлен, що збігається з $x$ на $]0,\infty[$, дорівнює $x$** (різниця має нескінченно багато коренів). Але $S(-1)=-1<0$ — суперечність з $S\ge0$. ∎
>
> Решітку утворюють, наприклад, неперервні кусково-лінійні функції: $\max(x,0)$ — серед них. Саме на цьому стоять ReLU-мережі.

**13.** Нехай $\mu=\sum_{\nu=1}^Nc_\nu\delta_{(a_\nu)}+p\,dx$ — дійсна міра на $\mathbb R$ з неперервною $p$. Доведіть, що $\mu^+=\sum c_\nu^+\delta_{(a_\nu)}+p^+dx$.

> [!solution]-
> 1. **$\nu:=\sum c_\nu^+\delta+p^+dx$ — мажоранта $\mu$ і $0$:** $\nu\ge0$ і $\nu-\mu=\sum c_\nu^-\delta+p^-dx\ge0$ — *критерій додатності с. 481*. Отже, $\mu^+\le\nu$ — *[[#^thm-lattice-measures|теорема 18]]: $\mu^+$ найменша.*
> 2. **$\nu\le\mu^+$:** для $\varphi\ge0$ будуємо $\psi_n$ як у `plus_witness`: $\psi_n=\varphi\cdot\min\bigl(1,\operatorname{clip}(np,0,1)+\sum_{c_\nu>0}T_\nu\bigr)\cdot\prod_{c_\nu<0}(1-T_\nu)$ з наметами $T_\nu$ радіуса $r_n\to0$. Маємо $0\le\psi_n\le\varphi$, $\psi_n(a_\nu)=\varphi(a_\nu)$ для $c_\nu>0$ і $0$ для $c_\nu<0$ (при малому $r_n$ і різних $a_\nu$).
> 3. **Збіжність.** Нехай $K=\operatorname{supp}\varphi$. Поза наметами $\psi_n=\varphi$ на $\{p\ge\frac1n\}$ і $\psi_n=0$ на $\{p\le0\}$, тобто там $p\psi_n=p^+\varphi$. Решта — множина $\{0<p<\frac1n\}$, де $|p\varphi|\le\frac1n|||\varphi|||$, і намети сумарної довжини $\le2Nr_n$, де підінтегральні вирази не більші за $\|p\|_K|||\varphi|||$. Тому $\bigl|\int p\psi_n-\int p^+\varphi\bigr|\le|||\varphi|||\bigl(\frac{|K|}n+4Nr_n\|p\|_K\bigr)\to0$. Отже, $\mu(\psi_n)\to\nu(\varphi)$, і $\mu^+(\varphi)\ge\nu(\varphi)$ — *(41)*. ∎
>
> Тести `test_jordan_decomposition_and_norm41_2`, `test_mu_plus_as_supremum41`.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Центр мас і потенціал кільця

На площині кільце радіуса $R=2$ з центром $c=(1,-1)$ має лінійну густину $p=\frac12$. Знайдіть масу, центр мас і логарифмічний потенціал $U(y)=\mu\bigl(\ln\frac1{|x-y|}\bigr)$ всередині та зовні кільця. Як зміниться центр мас, якщо додати точкову масу 2 у центрі одиничного кола з густиною $1+x_1$?

> [!solution]- Розв'язок
> 1. **Маса:** $\mu(1)=\int_Lp\,ds=\frac12\cdot2\pi R=2\pi$ — *(21)*.
> 2. **Центр мас:** $\mu(x)/\mu(1)$. Параметризуємо $x=c+R(\cos t,\sin t)$, $ds=R\,dt$. Тоді $\int(c+R(\cos t,\sin t))\,dt=2\pi c$, і центр мас дорівнює $c$ — *симетрія*.
> 3. **Потенціал.** Функція $u(y)=\frac1{2\pi}\int_0^{2\pi}\ln\frac1{|c+R(\cos t,\sin t)-y|}dt$ дорівнює $\ln\frac1R$ при $|y-c|<R$ і $\ln\frac1{|y-c|}$ при $|y-c|>R$. Це класична формула середнього $\frac1{2\pi}\int_0^{2\pi}\ln|re^{it}-w|\,dt=\ln\max(r,|w|)$ (формула Єнсена). Отже $U(y)=-2\pi\ln2$ всередині (стала! — як у сферичної оболонки в 3D) і $U(y)=-2\pi\ln|y-c|$ зовні — кільце діє як точкова маса в центрі.
> 4. **Друга конфігурація:** $\mu=2\delta_{(0)}+(1+x_1)\,ds$ на одиничному колі. Маса $2+\int_0^{2\pi}(1+\cos t)\,dt=2+2\pi$. Момент $\mu(x_1)=0+\int_0^{2\pi}(1+\cos t)\cos t\,dt=\pi$, $\mu(x_2)=0$. Центр мас $\bigl(\frac\pi{2+2\pi},0\bigr)\approx(0.379,0)$ — зсунутий у бік більшої густини.
>
> **Відповідь:** $2\pi$; $c$; $U=-2\pi\ln2$ всередині, $-2\pi\ln|y-c|$ зовні; $\bigl(\frac\pi{2+2\pi},0\bigr)$. Тести `test_ring_mass_centre_potential`, `test_point_masses_plus_line_density`.
>
> ![[an.04.02-physics.svg]]

### Задача 2. Квадратура: повна варіація проти Вассерштейна

Для $\mu_n=\sum_{k=0}^{n-1}\frac1n\delta_{(k/n)}$ і $\lambda=\chi_{[0,1]}dx$ знайдіть $\sup|\mu_n(\varphi)-\lambda(\varphi)|$ по (а) $|\varphi|\le1$; (б) 1-ліпшицевих $\varphi$. Поясніть, чому для навчання генеративних моделей метрика (б) краща.

> [!solution]- Розв'язок
> 1. **(а)** За (16): атоми — $\sum|c_\nu|=1$, густина — $\int|{-\chi_{[0,1]}}|=1$, разом 2 при будь-якому $n$ — *[[#^thm-norm-sum|(16)]]*. Свідок дорівнює $-1$ скрізь, крім вузьких піків $+1$ в атомах.
> 2. **(б), оцінка зверху.** На клітинці $[\frac kn,\frac{k+1}n]$: $\bigl|\frac1n\varphi(\frac kn)-\int_{k/n}^{(k+1)/n}\varphi\bigr|\le\int_{k/n}^{(k+1)/n}|\varphi(\tfrac kn)-\varphi(x)|\,dx\le\int_0^{1/n}t\,dt=\frac1{2n^2}$ — *ліпшицевість*. Сума по $n$ клітинках: $\le\frac1{2n}$.
> 3. **(б), досягається:** «пилка» $\varphi(x)=x-\frac kn$ на кожній клітинці (з неперервним стрибком униз ширини $\to0$). Вона 1-ліпшицева, $\mu_n(\varphi)=0$, а $\int\varphi=n\cdot\frac1{2n^2}=\frac1{2n}$.
> 4. **Чому (б).** TV не бачить, наскільки близько атоми до маси $\lambda$: будь-які неперетинні носії дають 2. $W_1=\frac1{2n}\to0$ відображає геометрію, і градієнт за положенням атомів ненульовий. Це аргумент Arjovsky et al. (2017) за Wasserstein GAN.
>
> **Відповідь:** (а) 2; (б) $\frac1{2n}$. Тест `test_task2_wasserstein_vs_total_variation`.
>
> ![[an.04.02-weak-not-norm.svg]]

### Задача 3. Реакції опор балки

Балка $[0,L]$, $L=6$ м, лежить на опорах у $0$ і $L$. Навантаження (вниз) — міра $\mu=q\,dx+P\delta_{(a)}$, $q(x)=2+0{,}5x$ кН/м, $P=10$ кН, $a=4$ м. Знайдіть реакції $R_A$, $R_B$.

> [!solution]- Розв'язок
> 1. **Рівновага сил:** $R_A+R_B=\mu(1)=\int_0^6(2+0{,}5x)\,dx+10=12+9+10=31$ кН — *$\mu(1)$ — рівнодійна*.
> 2. **Рівновага моментів** відносно $0$: $L\cdot R_B=\mu(x)=\int_0^6x(2+0{,}5x)\,dx+10\cdot4=36+36+40=112$ кН·м — *момент — значення міри на функції $x\mapsto x$*.
> 3. $R_B=\frac{112}6\approx18{,}67$ кН, $R_A=31-18{,}67\approx12{,}33$ кН.
>
> Атомарна частина ($P\delta_{(a)}$) і розсіяна ($q\,dx$) входять однаково — через $\mu(1)$ і $\mu(x)$. Точкова сила — це не «нескінченна густина», а атом міри. Саме тому епюра поперечної сили має стрибок у $a$. **Відповідь:** $R_A\approx12{,}33$ кН, $R_B\approx18{,}67$ кН. Тест `test_task3_beam_reactions`.
>
> ![[an.04.02-atomic-diffuse.svg]]

### Задача 4. Вікна Ганна й overlap-add

Вікно Ганна довжини $n$: $w(t)=\sin^2\frac{\pi t}n$ на $[0,n]$, нуль поза ним. Доведіть, що зсуви $w(t-kh)$ з кроком $h=n/2$ утворюють розбиття одиниці на $[n/2,\infty[$. Чому з цього випливає точне відновлення сигналу при STFT з overlap-add? Що буде при $h=n/3$ і при $h=0{,}4n$?

> [!solution]- Розв'язок
> 1. **Покриття.** Для $t\ge n/2$ точку $t$ накривають рівно два вікна: з $k$ і $k+1$, де $kh\le t-n/2<(k+1)h$. Інші вікна в точці $t$ нульові — *носії $[kh,kh+n]$ довжини $n=2h$*.
> 2. **Сума двох сусідніх.** Нехай $s=t-(k+1)h\in[0,h]$. Тоді вікно $k+1$ дає $\sin^2\frac{\pi s}n$, а вікно $k$ — $\sin^2\frac{\pi(s+n/2)}n=\cos^2\frac{\pi s}n$. Сума $\sin^2+\cos^2=1$ — *тотожність Піфагора*.
> 3. **Відновлення.** Аналіз STFT обчислює кадри $x_k=w(\cdot-kh)x$. Overlap-add синтез: $\sum_kx_k=x\sum_kw(\cdot-kh)=x$ — *розбиття одиниці, як у кроці 3 доведення [[#^cor-decomposable|наслідку 8]]*.
> 4. **$h=n/3$:** точку накривають три вікна з фазами, зсунутими на $\pi/3$. $\sin^2\theta+\sin^2(\theta+\frac\pi3)+\sin^2(\theta+\frac{2\pi}3)=\frac32$ — стала, але не 1. Розбиття одиниці виходить після ділення на $\frac32$. **$h=0{,}4n$:** сума коливається між $\approx1{,}2$ і $\approx1{,}3$ — немає сталої суми, відновлення спотворює амплітуду з періодом $h$.
>
> **Відповідь:** $\sum_kw(t-kn/2)=1$; при $h=n/3$ сума $\frac32$; при $h=0{,}4n$ — не стала. Тести `test_task_hann_cola`, `test_task_hann_wrong_hop`.
>
> ![[an.04.02-hann-cola.svg]]

### Задача 5. Склеювання локальних наближень (FBPINN)

Відрізок $[0,2\pi]$ покрито шістьма інтервалами $]a_i,b_i[$ з перекриттям. На кожному $f=\sin$ наближено многочленом Тейлора $f_i$ третього степеня в центрі інтервалу, і $\varepsilon_i=\sup_{]a_i,b_i[}|f_i-f|$. Доведіть, що $F=\sum\alpha_if_i$ з розбиттям одиниці $(\alpha_i)$, підпорядкованим цим інтервалам, має $\sup|F-f|\le\max\varepsilon_i$. Чи можна сказати більше?

> [!solution]- Розв'язок
> 1. **$F-f=\sum\alpha_i(f_i-f)$** — *$\sum\alpha_i=1$ на $[0,2\pi]$*.
> 2. **У точці $x$ ненульові лише $\alpha_i$ з $x\in]a_i,b_i[$, і для них $|f_i(x)-f(x)|\le\varepsilon_i$** — *носій $\alpha_i$ у своєму інтервалі*.
> 3. **$|F(x)-f(x)|\le\sum\alpha_i(x)\varepsilon_i\le\max\varepsilon_i$** — *$\alpha_i\ge0$, $\sum\alpha_i=1$: опукла комбінація*.
> 4. **Більше:** оцінка локальна, $|F(x)-f(x)|\le\max\{\varepsilon_i(x):x\in]a_i,b_i[\}$, де $\varepsilon_i(x)=|f_i(x)-f(x)|$. Тейлор точний у центрі й погіршується до країв. А розбиття одиниці надає найбільшої ваги тому $f_i$, у центрі якого лежить $x$. Тому реальна похибка склеєного (рисунок, логарифмічна шкала) на порядок менша за $\max\varepsilon_i$, яку визначають краї інтервалів.
>
> **Відповідь:** $\sup|F-f|\le\max\varepsilon_i$. Тест `test_task_pu_blend_error`. Так склеюють локальні мережі у FBPINN і локальні збагачення в PUFEM.
>
> ![[an.04.02-task-blend.svg]]

### Задача 6. Носій атомарної міри — відрізок

Нехай $a_\nu=\{\nu\theta\}$ (дробова частина), $\theta=\frac{\sqrt5-1}2$, і $\mu=\sum_{\nu\ge1}2^{-\nu}\delta_{(a_\nu)}$. (а) Знайдіть $\|\mu\|$ і $\operatorname{supp}\mu$. (б) Для $a=\frac12$ і $r=0{,}01$ побудуйте за Шварцем $\varphi\ge0$ з носієм у $]a-r,a+r[$ і явною оцінкою $\mu(\varphi)\ge\frac12c_j$. (в) Чи існує неперервна $\varphi\ge0$, $\varphi\not\equiv0$, з носієм у $[0,1]$ і $\mu(\varphi)=0$?

> [!solution]- Розв'язок
> 1. **(а)** $a_\nu$ різні ($\theta$ ірраціональне), коефіцієнти додатні, тож $\|\mu\|=\sum2^{-\nu}=1$ — *[[#^thm-atomic|(7)]]*. $\{a_\nu\}$ щільна в $[0,1]$ — *[[al.01.02 Abelian groups#^thm-subgroups-of-r|$\mathbb Z+\theta\mathbb Z$ щільна в $\mathbb R$]]*. Отже, $\operatorname{supp}\mu=\overline{\{a_\nu\}}=[0,1]$ — *[[#^ex-atomic-support|приклад 1]]*.
> 2. **(б)** Шукаємо атом $a_j\in\,]a-\frac r2,a+\frac r2[$ з найменшим $j$ (найважчий). Перебір: $j=72$, $a_{72}\approx0{,}49845$. Хвіст $\sum_{\nu>j}2^{-\nu}=2^{-j}=c_j$ більший за $\frac12c_j$, тому $J=\{1,\dots,j+1\}$: хвіст поза $J$ дорівнює $2^{-j-1}=\frac12c_j$ (28). Інтервал $\omega$ навколо $a_{72}$ без інших $a_k$, $k\le73$, і $\varphi$ — намет з вершиною 1 в $a_{72}$, носій $\approx[0{,}4959;\,0{,}5009]\subset\,]0{,}49;0{,}51[$. За (29) $\mu(\varphi)\ge c_j-\frac12c_j=\frac12c_j=2^{-73}$. Чисельно навіть $\mu(\varphi)=2^{-72}$: інші атоми в носій $\varphi$ просто не потрапили.
> 3. **(в)** Ні. Якщо $\varphi\ge0$ неперервна й $\varphi(x_0)>0$, то $\varphi>0$ на інтервалі, який містить атом $a_\nu$ (щільність). Тоді $\mu(\varphi)\ge2^{-\nu}\varphi(a_\nu)>0$. Отже, «на носії» міра чує кожну невід'ємну ненульову функцію, хоча зосереджена на зліченній множині.
>
> **Відповідь:** $\|\mu\|=1$, $\operatorname{supp}\mu=[0,1]$; (в) ні. Тести `test_example1_witness`, `test_atomic_support_is_whole_interval`.
>
> ![[an.04.02-dense-atoms.webp]]

### Задача 7. Шардована агрегація без подвійного обліку

Журнал подій (час $t$, сума $v$): $(0{,}5;10)$, $(2;3)$, $(4{,}5;7)$, $(5{,}2;1)$, $(5{,}9;4)$, $(8;6)$. Він зберігається у двох шардах $S_1=]-\infty,6[$, $S_2=]4,\infty[$, і події з $]4,6[$ є в обох (репліки). Кожен шард уміє рахувати лише $\mu_i(f)=\sum_{t\in S_i}v\,f(t)$. Як отримати точну загальну суму з двох запитів? Чому відповідь не залежить від вибору ваг, і що буде, якщо репліки розійдуться?

> [!solution]- Розв'язок
> 1. **Модель.** $\mu_i$ — атомарні міри на відкритих $S_i$; на перетині $S_1\cap S_2=]4,6[$ вони рівні (ті самі події) — умова [[#^thm-gluing-measures|теореми 17]].
> 2. **Наївно:** $\mu_1(1)+\mu_2(1)=(10+3+7+1+4)+(7+1+4+6)=25+18=43$ — репліки $7+1+4=12$ пораховано двічі.
> 3. **Склеювання (33₃):** беремо $\alpha_1+\alpha_2=1$, $\operatorname{supp}\alpha_i\subset S_i$ і запитуємо $\mu_1(\alpha_1)+\mu_2(\alpha_2)$. Кожна подія в перетині входить з вагою $\alpha_1(t)+\alpha_2(t)=1$, поза ним — з вагою 1 у «своєму» шарді. Разом $31$ — *(33₅)*.
> 4. **Незалежність від ваг** — єдиність склеєної міри (крок 1 доведення теореми 17). **Якщо репліки розійдуться** ($\mu_1\ne\mu_2$ на перетині), відповідь залежатиме від $\alpha$ — тест `test_theorem17_needs_agreement_on_overlaps`. Різниця відповідей при двох різних $\alpha$ — простий детектор розбіжності реплік.
>
> **Відповідь:** 31 (наївно 43). Тест `test_task_sharded_aggregation`.
>
> ![[an.04.02-task-shards.svg]]

### Задача 8. Додатний і від'ємний заряд

На відрізку $[0,1]$ розподілено заряд: точкові $+3$ у $0{,}2$ і $-2$ у $0{,}7$ та лінійна густина $\sin2\pi x$. Знайдіть розподіли додатного й від'ємного заряду, $|\mu|$, норму $\|\mu\|$ і повний заряд. Чому $\|\mu\|\ne|\mu(1)|$?

> [!solution]- Розв'язок
> 1. **Модель:** $\mu=3\delta_{(0,2)}-2\delta_{(0,7)}+\sin(2\pi x)\chi_{[0,1]}\,dx$ — дійсна міра з компактним носієм $[0,1]$. Повний заряд $\mu(1)$ визначений — *[[#^thm-extension|теорема 16]]*.
> 2. **Розклад Жордана** (вправа 13; густина розривна лише в точках 0 і 1, де вона дорівнює 0, тож неперервна): $\mu^+=3\delta_{(0,2)}+(\sin2\pi x)^+dx$, $\mu^-=2\delta_{(0,7)}+(\sin2\pi x)^-dx$. Носії: $[0,\frac12]$ і $[\frac12,1]$.
> 3. **Заряди:** $\mu^+(1)=3+\int_0^{1/2}\sin2\pi x\,dx=3+\frac1\pi$, $\mu^-(1)=2+\frac1\pi$.
> 4. **Норма** — *[[#^thm-lattice-measures|(41₂)]]*: $\|\mu\|=\|\mu^+\|+\|\mu^-\|=\mu^+(1)+\mu^-(1)=5+\frac2\pi\approx5{,}637$. Для додатної міри з компактним носієм $\|\nu\|=\nu(1)$ — *(39₇)*.
> 5. **Повний заряд** $\mu(1)=\mu^+(1)-\mu^-(1)=1$. Норма рахує заряди обох знаків, а $\mu(1)$ їх компенсує: $|\mu(1)|\le\||\mu|\|$, і рівність буває лише для мір сталого знака.
>
> **Відповідь:** $Q^+=3+\frac1\pi$, $Q^-=2+\frac1\pi$, $\|\mu\|=5+\frac2\pi$, $\mu(1)=1$. Тест `test_task8_charges_jordan`.
>
> ![[an.04.02-jordan.svg]]

### Задача 9. Повна варіація двох гауссіан і оптимальний тест

$P=N(0,1)$, $Q=N(1,1)$. Знайдіть $\mathrm{TV}(P,Q)=\sup_A|P(A)-Q(A)|$ через розклад Жордана міри $P-Q$ і вкажіть множину, на якій супремум досягається. Яку найбільшу точність має класифікатор, що за одним спостереженням вгадує, з $P$ чи з $Q$ воно взяте (апріорі навпіл)?

> [!solution]- Розв'язок
> 1. **$P-Q=(p-q)\,dx$** — дійсна міра, $(P-Q)(1)=0$. Отже, $(P-Q)^+(1)=(P-Q)^-(1)$ — *$\mu=\mu^+-\mu^-$*.
> 2. **$p>q$** ⇔ $e^{-x^2/2}>e^{-(x-1)^2/2}$ ⇔ $x<\frac12$. Тому $(P-Q)^+=(p-q)^+dx$ живе на $]-\infty,\frac12]$ — *вправа 13 (для неперервної густини)*.
> 3. **Обчислення:** $(P-Q)^+(1)=\int_{-\infty}^{1/2}(p-q)=\Phi(\tfrac12)-\Phi(-\tfrac12)=2\Phi(\tfrac12)-1\approx0{,}3829$.
> 4. **Супремум по множинах:** для будь-якої $A$ маємо $P(A)-Q(A)\le(P-Q)^+(A)\le(P-Q)^+(1)$, з рівністю для $A=]-\infty,\frac12[$ — множини Хана. Шварц поки не має мір множин; тут $P(A)$ — у сенсі §04.03, а в його мові — $\sup$ у (41) по $0\le\psi\le1$, що не досягається на неперервних $\psi$.
> 5. **Класифікатор:** правило «$x<\frac12\Rightarrow P$» вгадує з імовірністю $\frac12P(A)+\frac12(1-Q(A))=\frac12+\frac12\mathrm{TV}\approx0{,}691$, і краще не можна (лема Шеффе / тест Неймана — Пірсона).
>
> **Відповідь:** $\mathrm{TV}=2\Phi(\frac12)-1\approx0{,}383=\frac12\|P-Q\|$; оптимальна точність $\approx69{,}1\%$. Тест `test_task9_total_variation_gaussians`.
>
> ![[an.04.02-task-tv.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p440-def|(1)–(4)]], [[#^verify-p441-norms|(5)–(17)]], [[#^verify-p447-locally-compact|означення на локально компактному X, (18)–(19)]], [[#^verify-p450-physics|(20)–(21)]], [[#^verify-p451-vector|векторні міри й поле скалярів]], [[#^verify-terms-radon|терміни]].
- [ ] Доведення: [[#^proof-atomic|(7)]], [[#^proof-norm-sum|(16)]].
- [ ] Прогалини: [[#^gap-atomic|існування φ]], [[#^gap-topology|чому не sup-норма на 𝒞(X)]], [[#^gap-boundary|атом на межі; sup не досягається]], [[#^gap-vector|напівваріація]].
- [ ] Частина 2, звірка: [[#^verify-p452-partition|(22)–(27), теорема 11, леми]], [[#^verify-p458-shells|виноска про $U_n$]], [[#^verify-p464-cor8|умова наслідку 8]].
- [ ] Частина 2, доведення: [[#^proof-bump|лема 1]], [[#^proof-compact-sum|лема 2]], [[#^proof-exhaustion|лема 3]], [[#^proof-partition|теорема 11]], [[#^cor-urysohn|наслідки 1–2]], [[#^cor-gluing|наслідки 4–5]], [[#^proof-decomposable|наслідок 8]].
- [ ] Частина 2, прогалини: [[#^gap-paracompact|паракомпактність]], [[#^gap-bump|η ≤ 1; C^∞ ≠ аналітична]], [[#^gap-compact-nbhd|компактний окіл компакта]], [[#^gap-locally-finite|локально скінченне об'єднання]], [[#^gap-tietze|доведення Тітце]].
- [ ] Частина 3, звірка: [[#^verify-p465-support|носій, (27)–(32₇)]], [[#^verify-p473-extension|(33)–(33₅)]].
- [ ] Частина 3, доведення: [[#^proof-local-zero|теорема 13]], [[#^proof-support-values|теорема 13₂]], [[#^cor-finite-support|скінченний носій]], [[#^proof-atomic-support|приклад 1]], [[#^ex-density-support|приклади 2–3]], [[#^proof-extension|теорема 16]], [[#^proof-gluing-measures|теорема 17]].
- [ ] Частина 3, прогалини: [[#^gap-dense-atoms|носій-відрізок]], [[#^gap-extension|оцінка (33₂)]].
- [ ] Частина 4, звірка: [[#^verify-p476-lattice|(34)–(42₂), теорема 18, контрприклад с. 489]].
- [ ] Частина 4, доведення: [[#^proof-real-parts|дійсні частини]], [[#^proof-positive-estimates|(39₂), (39₇)]], [[#^proof-lattice-calculus|решітки]], [[#^proof-lattice-plus|існування μ⁺]], [[#^proof-lattice-complete|норми й повнота]], [[#^thm-majorant|міра без мажоранти]].
- [ ] Частина 4, прогалини: [[#^gap-total-variation|повна варіація як найменша мажоранта]].
- [ ] Наші доповнення: вправи 1–13, задачі 1–9, застосування.

## Відкриті питання

- #q У (16) Шварц бере $a_\nu\in[a,b]$ на компактному $X=[a,b]$, і атоми на кінцях враховуються. На $\mathbb R$ (с. 448) атоми на межі $K$ — ні. Чи варто окремо формулювати «(16) для $\mathscr C([a,b])$» і «(16) для $\mathscr C_{[a,b]}(\mathbb R)$» як два твердження?
- #q Вправа 5: Шварц порівнює суми Рімана з $dx$ лише на відрізку. На $\mathbb R$ коректне порівняння — з $\chi_{[0,1]}dx$, а це міра з розривною густиною. Чи це вже «міра з густиною, інтегровною за Ріманом» у сенсі прикладу 2 (так: $\chi_{[0,1]}$ інтегровна за Ріманом на кожному відрізку)?
- #q Розбиття одиниці дає існування $\varphi$ із заданими значеннями в скінченній кількості точок на будь-якому локально компактному гаусдорфовому $X$ ([[#^cor-separation|наслідок 3]] з $F_i=\{a_i\}$; для компактних $F_i$ зліченність на нескінченності не потрібна). Чи замінити метричну конструкцію в [[#^gap-atomic|прогалині]] посиланням на наслідок 3?
- #q Шварц формулює теорему 11 для «локально компактного» простору, не згадуючи аксіому Гаусдорфа, а mathlib її вимагає (`T2Space`). У Шварца гаусдорфовість входить в означення топологічного простору (гл. II)? Варто звірити й записати в [[an.02.04 Metric spaces and topological spaces|§02.04]].
- #q Теорема 17 у Шварца доведена для $X$, зліченного на нескінченності, з посиланням на «модифіковану теорему 11» для загального випадку. Як саме? Мабуть, через локальну скінченність лише на компактах: для кожної $\varphi$ досить розбиття одиниці біля $\operatorname{supp}\varphi$ (лема 2), а незалежність від вибору — з умови на перетинах.
- #q Теорема 12 сформульована для метричного $X$, а наша Lean-версія `tietze` — для нормального. Чи потрібна окремо версія Дюгунджі (нескінченновимірний $\vec E$, опукла множина значень)?
- #q «Повна решітка» у Шварца — це *умовно повна* (Dedekind complete): sup існує лише в мажорованих сімейств. У сучасній термінології «повна решітка» вимагає sup у **кожної** частини. Чи варто перейменувати в нотатці й у [[_glossary]]?
- #q Зауваження с. 489: $\|\mu\|=\||\mu|\|$ для **комплексних** $\mathbb C$-мір, де $|\mu|$ — найменша абсолютна мажоранта. Доведення Шварц не наводить; ймовірно, через розбиття одиниці, як у (39₂). Дописати як прогалину?
- #q mathlib має розклад Жордана для знакових мір (`MeasureTheory.SignedMeasure.toJordanDecomposition`) і теорему Ріса — Маркова для додатних функціоналів (`RealRMK`). Чи формалізувати теорему 18 через них, а не лише алгебру решіток?
