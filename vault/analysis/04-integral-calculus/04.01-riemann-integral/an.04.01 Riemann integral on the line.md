---
type: section
node: an.04.01
src: "schwartz-1 с. 416–439"
created: 2026-12-16
tags: [section]
---

# §04.01 Інтеграл Рімана на прямій

*Riemann integral on the line* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.11 Calculus of variations|§03.11]]

Джерело: Шварц, т. 1, с. 416–439. Сторінки: `uv run mathkit section an.04.01 --render`. Перший параграф глави IV.

> [!en] In a nutshell
> Schwartz integrates **bounded, compactly supported functions with values in a Banach space** $F$ from the start. The construction:
> - **Step functions** and their integral $\sum(c_{i+1}-c_i)f(\xi_i)$; this is linear, and $\|\int f\|\le\int\|f\|$ (Theorem 1).
> - The **upper integral** $\int^*f=\inf\{\int f_1:\ f_1\ge f\text{ step}\}$ for real $f\ge0$. It is monotone, positively homogeneous and convex (Theorem 2), but not additive, and not countably convex — which is exactly where Riemann loses to Lebesgue.
> - $f$ is **Riemann integrable** if $\int^*\|f-g\|\le\varepsilon$ for some step $g$. For an approximating sequence $g_n$, $\int g_n$ is Cauchy and converges, independently of the sequence (Theorem 3; this is where completeness of $F$ is used).
> - Properties: linearity (4), $\|\int f\|\le\int\|f\|$ (5), $\int L\circ f=L\int f$ (6), bilinear maps (7), mean value theorem.
> - Examples: **regulated functions** are exactly uniform limits of step functions (Theorem 8), so continuous and monotone functions are integrable; so is a bounded function with finitely many discontinuities (Theorem 9).
> - **Cauchy–Riemann sums** converge to $\int f$ as the mesh tends to 0, for arbitrary tags (Theorem 10). This gives the discrete formula for the mean value.

## Навіщо цей розділ

Глава III весь час користувалась інтегралом: формула скінченних приростів в інтегральній формі, залишок Тейлора, варіаційне числення. Тепер Шварц будує його сам. Будує так, щоб конструкція одразу працювала для **векторних і операторних** значень і щоб було видно, де вона ламається.

У прикладній математиці векторнозначні інтеграли трапляються постійно.
- **ODE і Scientific ML.** Розв'язок $x'=Ax+b(t)$ — $e^{tA}x_0+\int_0^te^{(t-s)A}b(s)\,ds$: інтеграл зі значеннями в $\mathbb R^n$. Neural ODE диференціюють такі інтеграли через спряжене рівняння, яке теж є інтегралом.
- **Чисельні методи.** Кожна квадратурна формула — сума Коші — Рімана з вдало вибраними точками. Теорема 10 — гарантія, що вони збігаються, а швидкість залежить від гладкості.
- **Ймовірність.** Математичне сподівання — інтеграл; для векторних випадкових величин — векторнозначний. Межі інтеграла Рімана (зауваження 4°) — причина, чому теорія ймовірностей будується на Лебегові.

Що варто винести:
1. Ступінчасті функції → верхній інтеграл → інтегровність як «$\varepsilon$-близькість до ступінчастої» → інтеграл як границя. Повнота $F$ — рівно в одному місці.
2. Верхній інтеграл опуклий, але не адитивний і не зліченно-опуклий (функції Діріхле і Тома).
3. Правильні функції = рівномірні границі ступінчастих; суми Коші — Рімана збігаються для довільних точок і розбиттів.

## Розбір

### Постановка: банахові значення, компактний носій (с. 416–418)

Шварц одразу пояснює, чому значення — у **банаховому** просторі $F$. Щоб писати суму $\sum(c_{i+1}-c_i)\vec f(\xi_i)$ (IV, 1; 2), потрібна векторна структура над $\mathbb R$. Щоб переходити до границі, потрібна норма. Щоб довести існування границі, не знаючи її наперед, потрібна повнота. Комплексні простори — окремий випадок дійсних.

Далі всі функції **обмежені** й визначені на всьому $\mathbb R$, з **компактним носієм**. Інтеграл по $[a,b]$ — інтеграл по $\mathbb R$ від функції, продовженої нулем (IV, 1; 3). **Носій** — замикання множини $\{f\ne0\}$, тобто найменша замкнена множина, поза якою $f\equiv0$. Для $\chi_{\mathbb Q}$ носій — уся пряма, хоча $\{f\ne0\}=\mathbb Q$. Носій суми лежить в об'єднанні носіїв, бо замикання об'єднання — об'єднання замикань.

### Ступінчасті функції (с. 418–420)

> [!def] Ступінчаста функція · с. 418 · *Step function*
> $f:\mathbb R\to F$ — **ступінчаста**, якщо є скінченна зростаюча послідовність $c_0<\dots<c_n$ (**допустиме розбиття** $\Delta$), така що $f$ стала на кожному з інтервалів $]-\infty,c_0[,\ ]c_0,c_1[,\dots,]c_n,+\infty[$. Значення в самих $c_i$ довільні. Розбиття $\Delta'$ — **подрібнення** $\Delta$, якщо містить усі його точки.
>
> *Спирається на:* [[an.01.04 Order relations|порядок на ℝ]]

^def-step

Будь-яке подрібнення допустимого розбиття допустиме. Два розбиття мають спільне подрібнення — об'єднання точок. Тому сума ступінчастих і добуток на скаляр — ступінчасті.

> [!def] Інтеграл ступінчастої функції · с. 419 · *(IV, 1; 4)*
> Для ступінчастої $f$ з компактним носієм і допустимого розбиття $c_0,\dots,c_n$:
> $$\int\vec f=\sum_{i=0}^{n-1}(c_{i+1}-c_i)\,\vec f(\xi_i),\qquad\xi_i\in\,]c_i,c_{i+1}[.$$
> Поза $[c_0,c_n]$ функція нульова (компактний носій), а значення в $c_i$ не беруть участі. $F$ тут — будь-який векторний простір, норма не потрібна.
>
> *Спирається на:* [[#^def-step|ступінчаста функція]]

^def-step-integral

**Коректність** (від розбиття не залежить):
1. Для двох допустимих розбиттів $\Delta',\Delta''$ візьмемо спільне подрібнення $\Delta$ — *об'єднання точок*. Досить показати, що сума за $\Delta'$ дорівнює сумі за $\Delta$.
2. Інтервал $]c'_i,c'_{i+1}[$ розбивається точками $\Delta$ на $]d_l,d_{l+1}[$, $l=j,\dots,k-1$, і на всіх них $f=\vec f_i$ — та сама стала. Тоді $\sum_l(d_{l+1}-d_l)\vec f_i=(c'_{i+1}-c'_i)\vec f_i$ (IV, 1; 5) — *телескопічна сума*.

Тест `test_integral_independent_of_partition` (випадкові подрібнення, точні дроби).

![[an.04.01-steps.svg]]

> [!thm] Теорема 1 · с. 420 · *Step functions*
> Ступінчасті функції з компактним носієм і значеннями у векторному $F$ утворюють векторний простір, і $\vec f\mapsto\int\vec f$ — лінійне відображення в $F$ (IV, 1; 6). Якщо $F=\mathbb R$ і $f\ge0$, то $\int f\ge0$. Якщо $F$ нормований:
> $$\Bigl\|\int\vec f\Bigr\|\le\int\|\vec f\|,\qquad\Bigl\|\int_{[a,b]}\vec f\Bigr\|\le(b-a)\sup_{a\le x\le b}\|\vec f(x)\|.\qquad(IV, 1; 7)$$
> Зміна значень у скінченній кількості точок лишає функцію ступінчастою й не змінює інтеграла.
>
> *Спирається на:* [[#^def-step-integral|інтеграл ступінчастої]] · [[an.02.13 Normed vector spaces and Banach spaces|нормовані простори]]

^thm-step

> [!proof]- Доведення
> 1. **Лінійність.** Для $\lambda\vec f$ — очевидно. Для $\vec f+\vec g$ беремо спільне допустиме розбиття — *[[#^def-step|подрібнення]]* — і на ньому (IV, 1; 4) адитивна почленно.
> 2. **Оцінки (IV, 1; 7).** На допустимому розбитті з $c_0=a$, $c_n=b$: $\bigl\|\sum(c_{i+1}-c_i)\vec f_i\bigr\|\le\sum(c_{i+1}-c_i)\|\vec f_i\|\le(b-a)\sup_i\|\vec f_i\|$ — *нерівність трикутника й однорідність норми*. Середня сума — це $\int\|\vec f\|$, бо $\|\vec f\|$ ступінчаста на тому самому розбитті.
> 3. **Скінченна зміна.** Точки, де $\vec f$ і $\vec g$ відрізняються, додамо до розбиття. Значення в точках розбиття в (IV, 1; 4) не входять.

Контрприклад без повноти з таблиці нижче — тест `test_completeness_counterexample_c00`. Тести `test_theorem1_linear`, `test_theorem1_norm_bounds` (вектори в $\mathbb R^3$), `test_theorem1_finite_change`.

### Верхній інтеграл (с. 421–423)

> [!def] Верхній інтеграл Рімана · с. 421 · *(IV, 1; 8)*
> Для обмеженої $f\ge0$ з компактним носієм:
> $$\int^*f=\inf_{\substack{f_1\ \text{ступінчаста}\\ f_1\ge f}}\int f_1\ \ge0.$$
> Обмеженість і компактний носій потрібні рівно для того, щоб ступінчасті мажоранти з компактним носієм існували. Для ступінчастої $f$ маємо $\int^*f=\int f$ (беремо $f_1=f$).
>
> *Спирається на:* [[#^thm-step|теорема 1]] · [[Supremum and infimum|точна нижня межа]]

^def-upper

> [!thm] Теорема 2 · с. 421 · *Upper integral is monotone and convex*
> Якщо $f\le g$, то $\int^*f\le\int^*g$. Для $f,g\ge0$ і $\lambda\ge0$:
> $$\int^*\lambda f=\lambda\int^*f,\qquad\int^*(f+g)\le\int^*f+\int^*g.\qquad(IV, 1; 9)$$
> Верхній інтеграл не змінюється від зміни $f$ у скінченній кількості точок.
>
> *Спирається на:* [[#^def-upper|верхній інтеграл]] · [[#^thm-step|теорема 1]]

^thm-upper

> [!proof]- Доведення
> 1. **Монотонність.** Кожна мажоранта $g$ — мажоранта $f$, тож інфімум для $f$ береться по ширшій множині.
> 2. **Опуклість.** Нехай $f_1\ge f$, $g_1\ge g$ — ступінчасті мажоранти. Тоді $f_1+g_1\ge f+g$ і $\int^*(f+g)\le\int(f_1+g_1)=\int f_1+\int g_1$ (IV, 1; 10) — *лінійність, [[#^thm-step|теорема 1]]*. Беремо інфімум справа окремо по $f_1$ і по $g_1$.
> 3. **Скінченна зміна.** Нехай $f=g$ поза скінченною множиною і $f_1\ge f$ — мажоранта. Змінимо $f_1$ у цих точках, щоб отримати $g_1\ge g$. Тоді $g_1$ ступінчаста й $\int g_1=\int f_1$ — *[[#^thm-step|теорема 1]]*. Отже $\int^*g\le\int^*f$; симетрично — рівність.

**Зауваження 1°–4° (с. 422–423)** — де верхній інтеграл поводиться погано.
- **1°.** Нижній інтеграл $\int_*f$ (супремум по мінорантах) **угнутий**: $\int_*(f+g)\ge\int_*f+\int_*g$ (IV, 1; 11). Шварц ним майже не користується.
- **2°. Не адитивний.** $f=\chi_{\mathbb Q\cap[0,1]}$, $g=\chi_{[0,1]\setminus\mathbb Q}$. Будь-яка мажоранта $f$ на кожному інтервалі розбиття всередині $[0,1]$ має значення $\ge1$, бо раціональні точки щільні. Тому $\int^*f=1$, так само $\int^*g=1$. Але $f+g=\chi_{[0,1]}$ ступінчаста і $\int^*(f+g)=1<1+1$. Для нижніх: $\int_*f=\int_*g=0$, $\int_*(f+g)=1>0+0$.
- **3°.** Зміна на **зліченній** множині вже може змінити $\int^*$: $\chi_{\mathbb Q\cap[0,1]}$ відрізняється від 0 лише на $\mathbb Q$, а $\int^*=1\ne0$.
- **4°. Немає зліченної опуклості.** $\mathbb Q\cap[0,1]=\{a_0,a_1,\dots\}$, $f_n=\chi_{\{a_n\}}$, $\int^*f_n=0$ (мажоранта висоти 1 на інтервалі довжини $\varepsilon$). Проте $\sum f_n=\chi_{\mathbb Q\cap[0,1]}$ і $\int^*\sum f_n=1>\sum\int^*f_n=0$. Верхній інтеграл Лебега матиме цю властивість — «суттєва перевага інтеграла Лебега над інтегралом Рімана» (Шварц).

^rem-upper

Тести `test_remark2_upper_integral_not_additive`, `test_remark4_countable_convexity_fails`, `test_theorem2_convexity_on_partitions`.

![[an.04.01-upper.webp]]

### Інтегровні функції зі значеннями в банаховому просторі (с. 423–425)

> [!def] Інтегровність за Ріманом · с. 423 · *(IV, 1; 12)*
> Обмежена $\vec f:\mathbb R\to F$ з компактним носієм ($F$ банахів) **інтегровна за Ріманом**, якщо для кожного $\varepsilon>0$ є ступінчаста $\vec g$ з компактним носієм, для якої
> $$\int^*\|\vec f-\vec g\|\le\varepsilon.$$
> Рівносильно: є послідовність ступінчастих $\vec f_n$ з $\int^*\|\vec f-\vec f_n\|\to0$ — **апроксимуюча послідовність**.
>
> *Спирається на:* [[#^def-upper|верхній інтеграл]] · [[an.02.13 Normed vector spaces and Banach spaces#^def-banach|банахів простір]]

^def-integrable

Виноска Шварца: апроксимуюча послідовність **не мусить збігатися** до $\vec f$ поточково. На с. 550 він наведе приклад, де $\vec f_n(x)$ не збігається до $\vec f(x)$ в жодній точці. Збіжність тут — «в середньому», за $\int^*\|\cdot\|$.

> [!gap] Що Шварц пропускає: рівносильність двох формулювань
> «Для кожного $\varepsilon$ є $\vec g$» ⇒ «є послідовність»: беремо $\varepsilon=1/n$ і $\vec g=\vec f_n$. Обернене — означення границі. Функції, що відрізняються в скінченній кількості точок, мають ті самі апроксимуючі послідовності — *[[#^thm-upper|теорема 2]]: $\int^*\|\vec f-\vec f_n\|$ не змінюється*.

^gap-equivalent

**Зауваження 1°–3° (с. 424–425)** — зручні критерії.
1. **Інтегровні наближають інтегровну.** Якщо для кожного $\varepsilon$ є *інтегровна* $\vec g$ з $\int^*\|\vec f-\vec g\|\le\varepsilon$, то $\vec f$ інтегровна. Доведення: $\vec g$ наближаємо ступінчастою $\vec h$ з $\int^*\|\vec g-\vec h\|\le\varepsilon/2$ і застосовуємо опуклість $\int^*\|\vec f-\vec h\|\le\int^*\|\vec f-\vec g\|+\int^*\|\vec g-\vec h\|$ — *[[#^thm-upper|(IV, 1; 9)]]*. Зокрема, рівномірна границя інтегровних функцій зі спільним компактним носієм інтегровна.
2. **Ступінчаста мажоранта похибки.** $\vec f$ інтегровна ⇔ для кожного $\varepsilon$ є ступінчасті $\vec g$ і $h\ge0$ з $\|\vec f-\vec g\|\le h$, $\int h\le\varepsilon$. Доведення: за означенням $\int^*$ — інфімумом — береться ступінчаста $h\ge\|\vec f-\vec g\|$ з $\int h\le\int^*\|\vec f-\vec g\|+\varepsilon/2$.
3. **Дійсний випадок — суми Дарбу.** Дійсна $f$ інтегровна ⇔ для кожного $\varepsilon$ є ступінчасті $g_1\le f\le g_2$ з $\int(g_2-g_1)\le\varepsilon$. З 2°: $g_{1,2}=g\mp h$.

^rem-criteria

### Інтеграл (с. 425–427)

> [!thm] Теорема 3 · с. 425 · *The integral is well defined*
> Нехай $\vec f$ інтегровна за Ріманом і $(\vec f_n)$ — апроксимуюча послідовність. Тоді $\int\vec f_n$ збігаються в $F$, і границя не залежить від вибору послідовності.
>
> *Спирається на:* [[#^def-integrable|інтегровність]] · [[#^thm-step|теорема 1]] · [[#^thm-upper|теорема 2]] · [[an.02.11 Complete metric spaces#^def-complete|повнота]]

^thm-integral

> [!proof]- Доведення
> 1. **Послідовність Коші.** $\vec f_m-\vec f_n$ ступінчаста, тому
> $$\Bigl\|\int\vec f_m-\int\vec f_n\Bigr\|\le\int\|\vec f_m-\vec f_n\|\le\int^*\|\vec f-\vec f_m\|+\int^*\|\vec f-\vec f_n\|\qquad(IV, 1; 13)$$
> — *перша нерівність — [[#^thm-step|(IV, 1; 7)]]; друга — $\|\vec f_m-\vec f_n\|\le\|\vec f-\vec f_m\|+\|\vec f-\vec f_n\|$, монотонність і опуклість $\int^*$ ([[#^thm-upper|теорема 2]])*. Права частина $\to0$, тож $(\int\vec f_n)$ — *[[an.02.11 Complete metric spaces#^def-cauchy|послідовність Коші]]*.
> 2. **Границя існує.** $F$ повний — *[[an.02.11 Complete metric spaces#^def-complete|повнота]]*. Це **єдине** місце, де вона потрібна (виноска Шварца).
> 3. **Незалежність.** Для двох апроксимуючих послідовностей $(\vec f_n)$, $(\vec g_n)$ перемежована $\vec f_0,\vec g_0,\vec f_1,\vec g_1,\dots$ теж апроксимуюча. Її інтеграли збігаються за кроком 1–2, тож підпослідовності $\int\vec f_n$ і $\int\vec g_n$ мають ту саму границю.

^proof-integral

**Означення.** $\int\vec f=\int\vec f(x)\,dx:=\lim\int\vec f_n\in F$ — **інтеграл Рімана**. $\vec f$ **інтегровна на $[a,b]$**, якщо інтегровна $\vec f\cdot\chi_{[a,b]}$, і $\int_{[a,b]}\vec f:=\int\vec f\chi_{[a,b]}$ (IV, 1; 13₂). Для ступінчастої $\vec f$ — апроксимуюча послідовність $\vec f,\vec f,\dots$, тож нове означення узгоджене з (IV, 1; 4). Функції, що відрізняються в скінченній кількості точок, мають рівні інтеграли.

> [!verify] с. 425–426, (IV, 1; 13) і (IV, 1; 13₂)
> Номер «13₂» з індексом — так у скані (друга формула з тим самим номером). Звірте нерівність (IV, 1; 13): у ній $\int^*$ стоїть лише в правій частині.

^verify-p425-eq13

> [!thm] Теорема 4 · с. 426 · *Linearity*
> Інтегровні за Ріманом функції утворюють векторний простір над $\mathbb K$, а $\int$ — лінійне відображення в $F$ (IV, 1; 14).
>
> *Спирається на:* [[#^thm-integral|теорема 3]] · [[#^thm-upper|теорема 2]]

^thm-linear

> [!proof]- Доведення
> Для суми: якщо $\vec f_n,\vec g_n$ апроксимують $\vec f,\vec g$, то
> $$\int^*\|(\vec f+\vec g)-(\vec f_n+\vec g_n)\|\le\int^*\|\vec f-\vec f_n\|+\int^*\|\vec g-\vec g_n\|\qquad(IV, 1; 15)$$
> — *нерівність трикутника, монотонність і опуклість $\int^*$*. Отже $\vec f_n+\vec g_n$ апроксимує $\vec f+\vec g$, і $\int(\vec f+\vec g)=\lim\int(\vec f_n+\vec g_n)=\lim\int\vec f_n+\lim\int\vec g_n$ — *[[#^thm-step|лінійність на ступінчастих]]*.

**Наслідок (адитивність, с. 427).** Для $a\le b\le c$: $\vec f$ інтегровна на $[a,c]$ ⇔ інтегровна на $[a,b]$ і на $[b,c]$, і $\int_{[a,c]}=\int_{[a,b]}+\int_{[b,c]}$ (IV, 1; 16).
- «⇐»: $\vec f\chi_{[a,b]}+\vec f\chi_{]b,c]}=\vec f\chi_{[a,c]}$, а $\vec f\chi_{]b,c]}$ відрізняється від $\vec f\chi_{[b,c]}$ в одній точці — *теорема 4*.
- «⇒»: апроксимуюча послідовність для $[a,c]$ апроксимує й на підвідрізках, бо $\int^*_{[a,b]}\|\cdot\|\le\int^*_{[a,c]}\|\cdot\|$ — *монотонність*.

Lean: `Atlas.An0401.theorem4`, `Atlas.An0401.additivity`.

![[an.04.01-dirichlet.svg]]

### Оцінки (с. 428–433)

> [!thm] Теорема 5 · с. 428 · *‖∫f‖ ≤ ∫‖f‖*
> Якщо $\vec f$ інтегровна, то $\|\vec f\|$ — інтегровна дійсна функція $\ge0$ і
> $$\Bigl\|\int\vec f\Bigr\|\le\int\|\vec f\|.\qquad(IV, 1; 17)$$
>
> *Спирається на:* [[#^thm-integral|теорема 3]] · [[#^thm-step|теорема 1]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous|неперервність норми]]

^thm-norm

> [!proof]- Доведення
> 1. $\bigl|\|\vec f\|-\|\vec f_n\|\bigr|\le\|\vec f-\vec f_n\|$ (IV, 1; 18) — *нерівність трикутника*. Тому ступінчасті $\|\vec f_n\|$ апроксимують $\|\vec f\|$, і $\int\|\vec f_n\|\to\int\|\vec f\|$.
> 2. $\|\int\vec f_n\|\le\int\|\vec f_n\|$ — *[[#^thm-step|(IV, 1; 7)]]*.
> 3. Переходимо до границі: $\int\vec f_n\to\int\vec f$, а норма неперервна — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous|теорема 9 гл. II]]*.

**Наслідки (с. 428–430).**
1. Дійсна $f\ge0$ інтегровна ⇒ $\int f\ge\bigl|\int f\bigr|\ge0$ — *(IV, 1; 17) з $|f|=f$*.
2. $f\le g$ ⇒ $\int f\le\int g$ — *наслідок 1 для $g-f$*.
3. $\|\int_{[a,b]}\vec f\|\le(b-a)\sup_{[a,b]}\|\vec f\|$ (IV, 1; 19); для дійсної $m\le f\le M$: $m(b-a)\le\int_{[a,b]}f\le M(b-a)$ (IV, 1; 20).
4. **Інтеграл дійсної $f\ge0$ дорівнює її верхньому інтегралу.** Можна вважати $f_n\ge0$ (замінити на $|f_n|$). Тоді $f\le f_n+|f-f_n|$ і $f_n\le f+|f_n-f|$ (IV, 1; 20₂–20₃), звідки $\bigl|\int^*f-\int f_n\bigr|\le\int^*|f-f_n|\to0$ (IV, 1; 20₄).
5. Якщо $\vec f_n$ інтегровні і $\int^*\|\vec f-\vec f_n\|\to0$ (зокрема, $\vec f_n\rightrightarrows\vec f$ на спільному компакті), то $\vec f$ інтегровна і $\int\vec f_n\to\int\vec f$ (IV, 1; 21). **Рівномірна** збіжність дозволяє переставити $\lim$ і $\int$; поточкова — ні (зауваження 4°).

^cor-norm

Lean: `Atlas.An0401.theorem5`, `Atlas.An0401.corollary2`, `Atlas.An0401.corollary3`.

![[an.04.01-vector.svg]]

> [!thm] Теорема 6 · с. 430 · *Integral commutes with continuous linear maps*
> Нехай $L:F\to G$ — неперервне лінійне відображення банахових просторів, $\vec f$ інтегровна зі значеннями в $F$. Тоді $L\circ\vec f$ інтегровна й
> $$\int L\circ\vec f=L\Bigl(\int\vec f\Bigr)\in G.\qquad(IV, 1; 22)$$
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|норма оператора]] · [[#^thm-integral|теорема 3]]

^thm-linear-map

> [!proof]- Доведення
> 1. **Ступінчасті.** $L\circ\vec g$ ступінчаста, і $\int L\circ\vec g=\sum(c_{i+1}-c_i)L\vec g_i=L\bigl(\sum(c_{i+1}-c_i)\vec g_i\bigr)$ (IV, 1; 23) — *лінійність $L$*.
> 2. **Апроксимація.** $\|L\circ\vec f-L\circ\vec f_n\|\le\|L\|\,\|\vec f-\vec f_n\|$, тож $\int^*\|L\circ\vec f-L\circ\vec f_n\|\le\|L\|\int^*\|\vec f-\vec f_n\|\to0$ (IV, 1; 24) — *[[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|норма оператора]], однорідність $\int^*$*.
> 3. Граничний перехід у (IV, 1; 23) з $\vec g=\vec f_n$: зліва $\to\int L\circ\vec f$ (крок 2); справа $\to L(\int\vec f)$ — *неперервність $L$*.

Окремі випадки: інтеграл координати — координата інтеграла ($L$ = проєкція); $\int\operatorname{tr}A(t)\,dt=\operatorname{tr}\int A(t)\,dt$; $\int BA(t)\,dt=B\int A(t)\,dt$. Lean: `Atlas.An0401.theorem6`; тест `test_theorem6_linear_map_commutes` ($A(t)=e^{tA}$).

> [!thm] Теорема 7 · с. 431 · *Bilinear maps*
> Нехай $\vec f,\vec g$ інтегровні зі значеннями в $F$, $G$, а $B:F\times G\to H$ — неперервне білінійне. Тоді $x\mapsto B(\vec f(x),\vec g(x))$ інтегровна і
> $$\Bigl\|\int B(\vec f,\vec g)\Bigr\|\le\|B\|\;|||\vec f|||\int\|\vec g\|,\qquad(IV, 1; 24_2)$$
> де $|||\vec f|||=\sup\|\vec f\|$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm|норма білінійного]] · [[#^thm-integral|теорема 3]] · [[#^thm-norm|теорема 5]]

^thm-bilinear

> [!proof]- Доведення
> 1. **Рівномірна обмеженість апроксимацій.** Можна вважати $|||\vec g_n|||\le3|||\vec g|||$. На інтервалі, де стала $\vec g_n$ має норму $>3|||\vec g|||$, маємо $\|\vec g-\vec g_n\|\ge2|||\vec g|||$. Замінимо там $\vec g_n$ на пропорційний вектор $\vec g'_n$ з нормою $|||\vec g|||$. Тоді $\|\vec g-\vec g'_n\|\le2|||\vec g|||\le\|\vec g-\vec g_n\|$, і $\vec g'_n$ лишається апроксимуючою.
> 2. **Оцінка.** $B(\vec f,\vec g)-B(\vec f_n,\vec g_n)=B(\vec f-\vec f_n,\vec g_n)+B(\vec f,\vec g-\vec g_n)$ — *білінійність*. Звідси
> $$\int^*\|B(\vec f_n,\vec g_n)-B(\vec f,\vec g)\|\le\|B\|\Bigl(3|||\vec g|||\int^*\|\vec f_n-\vec f\|+|||\vec f|||\int^*\|\vec g_n-\vec g\|\Bigr)\to0\qquad(IV, 1; 26)$$
> — *$\|B(u,v)\|\le\|B\|\|u\|\|v\|$, [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded|теорема про білінійні]]*.
> 3. Отже $B(\vec f_n,\vec g_n)$ — ступінчаста апроксимуюча послідовність. Інтегруючи $\|B(\vec f,\vec g)\|\le\|B\|\,|||\vec f|||\,\|\vec g\|$ (IV, 1; 27), отримуємо (IV, 1; 24₂) — *[[#^thm-norm|теорема 5]] і [[#^cor-norm|наслідок 2]]*.

^proof-bilinear

Крок 1 потрібен, бо апроксимуючі ступінчасті функції можуть мати величезні значення на малих інтервалах. Тоді доданок $B(\vec f-\vec f_n,\vec g_n)$ не контролювався б.

**Наслідки (с. 432–433).**
1. Комплексні інтегровні $f,g$ ⇒ $fg$ інтегровна і $|\int fg|\le|||f|||\int|g|$ (IV, 1; 28).
2. **Теорема про середнє.** Для дійсних інтегровних $f,g$ з $g\ge0$ і $m\le f\le M$: $m\int g\le\int fg\le M\int g$ (IV, 1; 29). Якщо $f$ неперервна на відрізку, то $\int fg=f(\xi)\int g$ (IV, 1; 31) — *[[an.02.09 Connected spaces#^cor-ivp|теорема про проміжні значення]]*.

^cor-mean-value

> [!warning] Умова $g\ge0$ (виноска Шварца)
> Без неї (IV, 1; 29) хибна: $f=g=x$ на $[-1,1]$, $M=1$, але $\int x^2=\frac23>1\cdot\int x=0$. Шварц: «досвід показує, що, попри застереження, ця помилка дуже живуча». Lean `Atlas.An0401.mean_value_needs_sign`; тест `test_mean_value_theorem_and_its_condition`.

### Приклади інтегровних функцій (с. 433–435)

> [!thm] Теорема 8 · с. 433 · *Regulated = uniform limits of step functions*
> Функція $f:[a,b]\to F$, $F$ — метричний простір, **правильна** (лише точки неперервності й розриви першого роду) ⇔ вона — рівномірна границя ступінчастих функцій на $[a,b]$. Для «⇒» повнота $F$ не потрібна; для «⇐» потрібна.
>
> *Спирається на:* [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated|правильна функція]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange|теорема 66 гл. II]] · [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel|Гейне — Борель]]

^thm-regulated

> [!proof]- Доведення
> 1. **⇐.** $f_n\rightrightarrows f$, $f_n$ ступінчасті, $c\in[a,b]$. Кожна $f_n$ має границю при $x\to c+0$. Рівномірна збіжність і повнота $F$ дають границю $f$ при $x\to c+0$ — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange|теорема 66 гл. II]] (переставлення границь)*. Так само зліва. Отже кожна точка — неперервності або розриву першого роду.
> 2. **⇒, локально.** Нехай $f$ правильна, $\varepsilon>0$, $x\in[a,b]$, $x\ne a$. Границя $f(y)$ при $y\to x-0$ існує, тож є $]x-\alpha,x[$, на якому $d(f(\xi),f(\eta))\le\varepsilon$ — *критерій Коші для однобічної границі*. Так само $]x,x+\beta[$. Отже є відкритий у $[a,b]$ інтервал навколо $x$, де значення по один бік від $x$ відрізняються менш ніж на $\varepsilon$.
> 3. **⇒, глобально.** $[a,b]$ компактний — *[[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel|Гейне — Борель — Лебег]]* — тож вистачає скінченної кількості таких інтервалів. Їхні кінці й центри дають розбиття $a=c_0<\dots<c_n=b$, і кожен $]c_i,c_{i+1}[$ лежить по один бік від центру одного з інтервалів.
> 4. Покладемо $g(c_i)=f(c_i)$ і $g=f(\xi_i)$ на $]c_i,c_{i+1}[$ для довільної $\xi_i$ звідти. Тоді $d(f(x),g(x))\le\varepsilon$ всюди. Беремо $\varepsilon=1,\frac12,\frac13,\dots$

^proof-regulated

**Наслідки.**
1. Неперервна на $[a,b]$ ⇒ рівномірна границя ступінчастих. Тут простіше: $f$ **рівномірно** неперервна — *[[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|теорема 31 гл. II]]* — тож рівне розбиття з кроком $\le\eta$ дає $d(f,g)\le\varepsilon$.
2. **Правильна функція з компактним носієм і банаховими значеннями інтегровна** — *[[#^rem-criteria|зауваження 1°]], бо $\int^*\|\vec f-\vec g\|\le(b-a)\sup\|\vec f-\vec g\|$*. Зокрема, будь-яка неперервна з компактним носієм. Lean: `Atlas.An0401.continuous_integrable`.
3. Монотонна на $[a,b]$ ⇒ інтегровна, бо монотонна правильна. Lean: `Atlas.An0401.monotone_integrable`.

^cor-regulated

Є й неправильні інтегровні функції: $\sin(1/x)$ на $]0,1]$ (0 поза ним) — розрив у нулі не першого роду. Наступна теорема це покриває.

![[an.04.01-regulated.svg]]

> [!thm] Теорема 9 · с. 435 · *Finitely many discontinuities*
> Обмежена функція з компактним носієм і банаховими значеннями, неперервна всюди, крім скінченної кількості точок, інтегровна за Ріманом.
>
> *Спирається на:* [[#^rem-criteria|зауваження 1°]] · [[#^cor-regulated|наслідок 2 теореми 8]]

^thm-finite-discontinuities

> [!proof]- Доведення
> 1. $M=\sup\|\vec f\|$, $c_1,\dots,c_N$ — точки розриву, $\eta=\varepsilon/(2NM)$.
> 2. $\vec g=\vec f$ поза $\bigcup[c_i-\eta,c_i+\eta]$ і $\vec g=0$ на цих інтервалах. $\vec g$ неперервна, крім скінченної кількості розривів **першого роду** (у $c_i\pm\eta$) — правильна, отже інтегровна — *[[#^cor-regulated|наслідок 2 теореми 8]]*.
> 3. $\|\vec f-\vec g\|$ мажорується ступінчастою: $M$ на кожному з $N$ інтервалів, 0 поза ними. Тому $\int^*\|\vec f-\vec g\|\le M\cdot2N\eta=\varepsilon$ — *[[#^def-upper|означення $\int^*$]]*.
> 4. За [[#^rem-criteria|зауваженням 1°]] $\vec f$ інтегровна.

Виноска Шварца: таку функцію не завжди можна зробити неперервною, змінивши скінченну кількість значень — приклад $\sin(1/x)$. Тест `test_theorem8_sin_inv_not_regulated_but_integrable`: $\int_0^1\sin(1/x)\,dx=\sin1-\operatorname{Ci}(1)\approx0{,}50407$.

![[an.04.01-sin-inv.svg]]

> [!gap] Що Шварц пропускає: де межа теореми 9
> Скінченну кількість розривів можна замінити множиною розривів **міри нуль** — це критерій Лебега (див. [[Riemann integral]]). Функція Тома $T(p/q)=1/q$, $T=0$ на ірраціональних, розривна в **кожній** раціональній точці, але інтегровна: на рівному розбитті з $n$ інтервалів верхня сума обмежена величиною $\frac2n\sum_{q\le Q}(q+1)+\frac1Q$, тож $\to0$ при $n\to\infty$, потім $Q\to\infty$. Тому $\int T=0$. Функція Діріхле $\chi_{\mathbb Q}$ розривна всюди — не інтегровна. Тест `test_thomae_integrable_dirichlet_not`.

^gap-lebesgue-criterion

### Суми Коші — Рімана (с. 435–438)

> [!thm] Теорема 10 · с. 436 · *Cauchy–Riemann sums*
> Нехай $\vec f$ інтегровна на $[a,b]$. Для кожного $\varepsilon>0$ є $\eta>0$ таке: для будь-якого розбиття $a=c_0<\dots<c_n=b$ з $\max(c_{i+1}-c_i)\le\eta$ і будь-яких $\vec\theta_i$ з **замикання** множини значень $\vec f$ на $[c_i,c_{i+1}]$
> $$\Bigl\|\int_{[a,b]}\vec f-\sum_{i=0}^{n-1}(c_{i+1}-c_i)\vec\theta_i\Bigr\|\le\varepsilon.\qquad(IV, 1; 32)$$
>
> *Спирається на:* [[#^rem-criteria|зауваження 2°]] · [[#^thm-norm|теорема 5]]

^thm-sums

> [!proof]- Доведення
> 1. **Вибір.** За [[#^rem-criteria|зауваженням 2°]] є ступінчасті $\vec g$ і $h\ge0$ з $\|\vec f-\vec g\|\le h$, $\int h\le\varepsilon/4$. Нехай $a=d_0<\dots<d_N=b$ — спільне розбиття для $\vec g$ і $h$, $M=|||\vec f|||$, $\eta=\varepsilon/(8MN)$.
> 2. **Сума як інтеграл.** $\vec\theta$ — ступінчаста, $=\vec\theta_i$ на $[c_i,c_{i+1}[$. Тоді сума Коші — Рімана $=\int_{[a,b]}\vec\theta$, і $\|\int\vec f-\int\vec\theta\|\le\int\|\vec f-\vec\theta\|$ — *[[#^thm-norm|теорема 5]]*.
> 3. **Інтервали всередині $]d_j,d_{j+1}[$.** $\|\vec f(x)-\vec\theta_i\|\le\|\vec f(x)-\vec g(x)\|+\|\vec g(x)-\vec\theta_i\|$ (IV, 1; 33). Перший доданок $\le h(x)$. Другий $\le\sup_\xi\|\vec g(\xi)-\vec f(\xi)\|$ (IV, 1; 34), бо $\vec\theta_i$ — точка дотику значень $\vec f$, а $\vec g$ стала на інтервалі. Це $\le h(x)$, бо $h$ теж стала. Отже $\|\vec f-\vec\theta\|\le2h$ (IV, 1; 35), і внесок цих інтервалів $\le2\int h\le\varepsilon/2$.
> 4. **Інтервали, що містять якусь $d_j$.** Їх $\le2N$, довжина кожного $\le\eta$, і $\|\vec f-\vec\theta\|\le2M$. Внесок $\le4MN\eta=\varepsilon/2$.
> 5. Разом $\int\|\vec f-\vec\theta\|\le\varepsilon$ (IV, 1; 36).

^proof-sums

> [!verify] с. 436–438, сталі в доведенні теореми 10
> У скані: $\int h\le\varepsilon/4$, $\eta=\varepsilon/(8MN)$, «$2\int h\le\varepsilon/2$» і «$4MN\eta=\varepsilon/2$». Звірте.

^verify-p436-thm10

**Наслідок (с. 438).** Для дійсної інтегровної $f$ і розбиття з дрібністю $\le\eta$: $\sum(c_{i+1}-c_i)m_i\le\int f\le\sum(c_{i+1}-c_i)M_i$ (IV, 1; 37) і $\sum(c_{i+1}-c_i)(M_i-m_i)\le\varepsilon$ (IV, 1; 38), де $m_i,M_i$ — inf і sup на $[c_i,c_{i+1}]$. Це суми Дарбу. Так уточнюється зауваження 3° про $g_1\le f\le g_2$.

Тести `test_theorem10_any_partition_any_tags` (випадкові розбиття й точки), `test_theorem10_step_function_with_jumps`, `test_rates_left_vs_mid`.

![[an.04.01-sums.svg]]

### Середнє значення (с. 438–439)

> [!def] Середнє значення · с. 438 · *(IV, 1; 39)*
> $$\mathfrak M(\vec f;[a,b])=\frac1{b-a}\int_{[a,b]}\vec f(x)\,dx\in F\qquad(a<b;\ \text{при }a=b\text{ — значення }\vec f(a)).$$
> З (IV, 1; 19)–(IV, 1; 20): $\|\mathfrak M\|\le|||\vec f|||$; для дійсної $f$ — між $\inf f$ і $\sup f$; для неперервної — $=f(c)$, $c\in[a,b]$.
>
> *Спирається на:* [[#^cor-norm|наслідок 3]] · [[#^thm-sums|теорема 10]]

^def-mean

**Дискретна формула.**
$$\mathfrak M(\vec f;[a,b])=\lim_{n\to\infty}\frac1{n+1}\sum_{k=0}^n\vec f\Bigl(a+k\frac{b-a}n\Bigr).\qquad(IV, 1; 40)$$
Доведення: рівне розбиття на $n$ частин дає суму Коші — Рімана $\sum_{k=0}^{n-1}\frac{b-a}n\vec f(a+k\frac{b-a}n)\to\int\vec f$ (IV, 1; 41) — *[[#^thm-sums|теорема 10]]*. Множимо на $\frac n{n+1}\cdot\frac1{b-a}\to\frac1{b-a}$ і додаємо $\frac1{n+1}\vec f(b)\to0$. Тест `test_mean_value_eq40`; Lean `Atlas.An0401.mean_sin` ($\mathfrak M(\sin;[0,\pi])=2/\pi$).

![[an.04.01-mean.svg]]

## Приклади й контрприклади

| Твердження | Умова | Без неї |
|---|---|---|
| ступінчасті мажоранти існують | $f$ обмежена, носій компактний | $1/x$ на $]0,1]$; $f\equiv1$ на $\mathbb R$ |
| інтеграл існує (теорема 3) | $F$ повний | $F=c_{00}$ (фінітні послідовності, sup-норма), $\vec f=e_n$ на $]\frac1{n+1},\frac1n]$: обрізання $\vec f_N$ мають $\int^*\|\vec f-\vec f_N\|\le\frac1{N+1}$, але $\int\vec f_N\to\bigl(\frac1{n(n+1)}\bigr)_n\notin c_{00}$ |
| $\int^*$ адитивний | — | хибно: $\chi_{\mathbb Q}$ і $\chi_{\mathbb R\setminus\mathbb Q}$ на $[0,1]$ (зауваження 2°) |
| $\lim\int=\int\lim$ | рівномірна збіжність | $\sum_n\chi_{\{a_n\}}=\chi_{\mathbb Q\cap[0,1]}$ — не інтегровна (4°) |
| теорема про середнє (IV, 1; 29) | $g\ge0$ | $f=g=x$ на $[-1,1]$ |
| теорема 8 «⇐» | $F$ повний | $F=\mathbb Q$, $f=r_n$ на $]\frac1{n+1},\frac1n]$, $r_n\to\sqrt2$ раціональні: рівномірна границя ступінчастих, але в 0 немає границі справа в $\mathbb Q$ |
| теорема 9 | скінченно розривів | $\chi_{\mathbb Q}$ розривна всюди; але Тома (зліченно розривів) — інтегровна |
| $|f|$ інтегровна ⇒ $f$ інтегровна | — | хибно: $\chi_{\mathbb Q}-\chi_{\mathbb R\setminus\mathbb Q}$ на $[0,1]$ (вправа 3) |

## Застосування

> [!ml] Scientific ML: векторні й матричні інтеграли в ODE
> Розв'язок $x'=Ax+b(t)$: $x(t)=e^{tA}x_0+\int_0^te^{(t-s)A}b(s)\,ds$ — інтеграл зі значеннями в $\mathbb R^n$. Теорема 6 дозволяє винести $e^{tA}$ за інтеграл. Для сталого $b$ це $\int_0^te^{sA}ds=A^{-1}(e^{tA}-I)$ — інтеграл зі значеннями в банаховій алгебрі матриць (задача 3). Так дискретизують лінійні системи (zero-order hold у теорії керування) і будують експоненційні інтегратори (ETD, Rosenbrock) для жорстких PDE. У neural ODE градієнт за параметрами — $\int_0^T a(t)^\top\partial_\theta f\,dt$, векторний інтеграл, який рахують тим самим солвером.

> [!ml] Чисельні методи: квадратури — це суми Коші — Рімана
> Теорема 10 гарантує збіжність будь-якої схеми «точка в кожному інтервалі». Порядок залежить від гладкості: ліві точки — $O(h)$, середини й трапеції — $O(h^2)$, Сімпсон — $O(h^4)$, Гаусс — експоненційно для аналітичних. Для функцій зі стрибками (рисунок до теореми 10) всі дають $O(h)$ — тоді розбиття підганяють під розриви, як у доведенні теореми 8. Monte Carlo — випадкові точки замість сітки: похибка $O(n^{-1/2})$, але без залежності від розмірності.

> [!ml] Ймовірність: сподівання і межі Рімана
> $\mathbb E[X]=\int x\,dF(x)$; для векторних $X$ — векторнозначний інтеграл, і теорема 6 — це $\mathbb E[AX]=A\,\mathbb E[X]$. Теорема 5 — це $\|\mathbb E X\|\le\mathbb E\|X\|$ (нерівність Єнсена для норми). Зауваження 4° показує, чому ймовірність не будують на Рімані: подія «випадкове число раціональне» не має ймовірності в сенсі Рімана, а граничні переходи $\lim\mathbb E=\mathbb E\lim$ вимагали б рівномірної збіжності.

> [!ml] Сигнали й фізика: середнє значення
> $\mathfrak M$ з (IV, 1; 39) — постійна складова сигналу, ефективне значення $\sqrt{\mathfrak M(f^2)}$ (RMS), середня потужність. Дискретна формула (IV, 1; 40) — це рівно те, що обчислює АЦП: середнє за $n+1$ відліком. У фізиці — середні за періодом (усереднення в механіці, теорема віріалу).

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| ступінчаста функція | step function | ступенчатая функция | fonction en escalier |
| допустиме розбиття, подрібнення | admissible subdivision, refinement | допустимое разбиение, измельчение | subdivision adaptée, plus fine |
| носій | support | носитель | support |
| верхній (нижній) інтеграл | upper (lower) integral | верхний (нижний) интеграл | intégrale supérieure (inférieure) |
| інтегровна за Ріманом | Riemann integrable | интегрируемая по Риману | intégrable au sens de Riemann |
| апроксимуюча послідовність | approximating sequence | аппроксимирующая последовательность | suite approximante |
| правильна функція | regulated function | правильная функция | fonction réglée |
| сума Коші — Рімана | Riemann sum | сумма Коши — Римана | somme de Riemann |
| середнє значення | mean value | среднее значение | valeur moyenne |
| теорема про середнє | mean value theorem (for integrals) | теорема о среднем | formule de la moyenne |

> [!verify] Терміни
> Зі скану: «ступенчатой», «разбиением … допустимым», «измельчением», «носителем», «верхним интегралом Римана», «интегрируема по Риману», «аппроксимирующей последовательностью», «правильная», «сумма Коши — Римана», «средним значением», «теоремой о среднем».

^verify-terms-riemann

## Код і тести

- Математика: `src/mathkit/core/riemann.py` — нове поняття «інтеграл Рімана».
  - Ступінчасті функції `Step` з векторними значеннями: `refine`, `integral`, `add`, `scale`, `apply`.
  - Верхні й нижні суми `darboux`, мажоранти, функції Діріхле й Тома (`dirichlet_sup_inf`, `thomae_sup_inf` — точні sup на відрізках).
  - Суми Коші — Рімана `riemann_sum` (ліві/праві/середні/випадкові), `random_partition`, `mesh`, `mean_value` (40), `step_approximation`.
- Тести: `tests/theorems/test_an_04_01_riemann_integral.py`.
- Рисунки: `src/mathkit/figures/analysis/an_04_integral_riemann.py`. Анімації — подрібнення в `upper` і обертова гвинтова лінія `helix`.

![[an.04.01-helix.webp]]

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/RiemannIntegral.lean`
> mathlib будує інтеграл Бохнера, тому властивості — для `∫ x in a..b, f x`:
> - теореми 4–6: `Atlas.An0401.theorem4`, `Atlas.An0401.theorem5`, `Atlas.An0401.theorem6`, `Atlas.An0401.additivity`, `Atlas.An0401.corollary2`, `Atlas.An0401.corollary3`;
> - інтегровність: `Atlas.An0401.continuous_integrable`, `Atlas.An0401.monotone_integrable`, `Atlas.An0401.step_const`;
> - межі Рімана: `Atlas.An0401.dirichlet_lebesgue` (інтеграл Лебега від $\chi_{\mathbb Q}$ дорівнює 0);
> - виноска і середнє: `Atlas.An0401.mean_value_needs_sign`, `Atlas.An0401.mean_sin`.

## Вправи

**1.** Покажіть, що носій $\vec f+\vec g$ може бути строго меншим за $\operatorname{supp}\vec f\cup\operatorname{supp}\vec g$.

> [!solution]-
> $\vec g=-\vec f$: $\operatorname{supp}(\vec f+\vec g)=\varnothing$. Менш тривіально: $f=\chi_{[0,2]}$, $g=-\chi_{[1,2]}$, $f+g=\chi_{[0,1[}$ з носієм $[0,1]$, а об'єднання носіїв — $[0,2]$.

**2.** Доведіть угнутість нижнього інтеграла (IV, 1; 11) і обчисліть $\int_*$ для $\chi_{\mathbb Q\cap[0,1]}$ і функції Тома.

> [!solution]-
> Якщо $f_1\le f$, $g_1\le g$ — ступінчасті міноранти, то $f_1+g_1\le f+g$, тож $\int_*(f+g)\ge\int f_1+\int g_1$. Беремо супремум окремо — *дзеркально до [[#^thm-upper|теореми 2]]*. Обидва нижні інтеграли дорівнюють 0: кожен інтервал розбиття містить ірраціональну точку, де функції нульові, тож будь-яка міноранта $\le0$ поза точками розбиття.

**3.** Доведіть: якщо дійсна $f$ інтегровна, то $|f|$, $f^+$, $f^-$ інтегровні. Покажіть, що обернене хибне.

> [!solution]-
> $\bigl||f|-|f_n|\bigr|\le|f-f_n|$ — *як (IV, 1; 18) у [[#^thm-norm|теоремі 5]]*, тож $|f_n|$ апроксимують $|f|$. Далі $f^\pm=\frac{|f|\pm f}2$ — *[[#^thm-linear|теорема 4]]*. Контрприклад: $f=\chi_{\mathbb Q}-\chi_{\mathbb R\setminus\mathbb Q}$ на $[0,1]$. Тут $|f|=\chi_{[0,1]}$ інтегровна, а $f$ — ні: верхні суми 1, нижні −1.

**4.** Композиція інтегровних може бути неінтегровною. Наведіть приклад.

> [!solution]-
> $T$ — функція Тома на $[0,1]$ (інтегровна, [[#^gap-lebesgue-criterion|див. вище]]), $\varphi(y)=0$ при $y=0$ і $1$ при $y\ne0$ (ступінчаста). Тоді $\varphi\circ T=\chi_{\mathbb Q\cap[0,1]}$ — не інтегровна. Якщо ж зовнішня функція неперервна, композиція інтегровна (за критерієм Лебега, або за теоремою 6 для лінійних).

**5.** Знайдіть $\lim_{n\to\infty}\frac1n\sqrt[n]{n!}$ через (IV, 1; 40)-подібну суму.

> [!solution]-
> $\ln\Bigl(\frac{\sqrt[n]{n!}}n\Bigr)=\frac1n\sum_{k=1}^n\ln\frac kn$ — права сума Коші — Рімана для $\ln x$ на $]0,1]$. Функція необмежена в 0, тож теорема 10 напряму не діє. Обрізаємо на $[\delta,1]$ і оцінюємо хвіст: $\frac1n\sum_{k\le\delta n}|\ln\frac kn|\le\int_0^{\delta+1/n}|\ln x|\,dx\to0$ — *монотонність $\ln$*. Границя $\int_0^1\ln x\,dx=-1$, тож відповідь $1/e$. Тест `test_exercise5_nth_root_factorial`.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Границі через суми Коші — Рімана (рівень Демідовича)

Обчисліть $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac n{n^2+k^2}$ і $\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^n\sin\frac{k\pi}n$.

> [!solution]- Розв'язок
> 1. $\frac n{n^2+k^2}=\frac1n\cdot\frac1{1+(k/n)^2}$ — тож сума — права сума Коші — Рімана $f(x)=\frac1{1+x^2}$ на $[0,1]$ з рівним розбиттям, $h=1/n$.
> 2. $f$ неперервна ⇒ інтегровна — *[[#^cor-regulated|наслідок 2 теореми 8]]*. За [[#^thm-sums|теоремою 10]] сума $\to\int_0^1\frac{dx}{1+x^2}=\arctan1=\frac\pi4$.
> 3. Аналогічно, $\frac1n\sum\sin\frac{k\pi}n=\frac1\pi\cdot\frac\pi n\sum\sin\frac{k\pi}n\to\frac1\pi\int_0^\pi\sin x\,dx=\frac2\pi$. Це $\mathfrak M(\sin;[0,\pi])$ — *(IV, 1; 40)*.
> 4. **Швидкість.** $f$ спадає, тож права сума — міноранта, і похибка $\approx\frac{f(0)-f(1)}{2n}=\frac1{4n}$ (формула Ейлера — Маклорена).
>
> **Відповідь:** $\frac\pi4$ і $\frac2\pi$. Тест `test_problem1_limits_via_riemann_sums` (зокрема, що права сума менша за $\pi/4$).
>
> ![[an.04.01-limit-sum.svg]]

### Задача 2. Функція Тома інтегровна, $\int T=0$

Доведіть, що функція Тома $T$ на $[0,1]$ інтегровна за Ріманом, і знайдіть $\int T$. Оцініть верхню суму на рівному розбитті.

> [!solution]- Розв'язок
> 1. Нехай $\varepsilon>0$, $Q=\lceil2/\varepsilon\rceil$. Точок $p/q\in[0,1]$ з $q\le Q$ скінченно: $K\le\sum_{q\le Q}(q+1)\le Q^2$.
> 2. Рівне розбиття на $n$ частин. Кожна така точка лежить не більше ніж у двох замкнених інтервалах розбиття. На решті інтервалів $T\le1/Q$.
> 3. Ступінчаста мажоранта: 1 на $\le2K$ «поганих» інтервалах, $1/Q$ на решті. Її інтеграл $\le\frac{2K}n+\frac1Q\le\frac{2Q^2}n+\frac\varepsilon2\le\varepsilon$ при $n\ge4Q^2/\varepsilon$.
> 4. Міноранта — 0 (у кожному інтервалі є ірраціональні точки). Отже $0\le\int_*T\le\int^*T\le\varepsilon$ для кожного $\varepsilon$, і $T$ інтегровна з $\int T=0$ — *[[#^rem-criteria|зауваження 3°]]*.
>
> **Відповідь:** інтегровна, $\int_0^1T=0$. Точні верхні суми рахує `thomae_sup_inf` (найменший знаменник на відрізку). При $n=10,100,1000$ вони $\approx0{,}457;\ 0{,}131;\ 0{,}037$. Тести `test_thomae_integrable_dirichlet_not`, `test_thomae_upper_sums_decrease`; рисунок — до зауважень 2°–4° вище.

### Задача 3. Матричний інтеграл і лінійна ODE

Для $A=\begin{pmatrix}0&1\\-2&-0{,}3\end{pmatrix}$ доведіть $\int_0^1e^{tA}\,dt=A^{-1}(e^A-I)$ і перевірте $\operatorname{tr}\int_0^1e^{tA}dt=\int_0^1\operatorname{tr}e^{tA}dt$. Як це дає розв'язок $x'=Ax+b$ з $b$ сталим?

> [!solution]- Розв'язок
> 1. $t\mapsto e^{tA}$ неперервна зі значеннями в банаховому просторі $\mathcal L(\mathbb R^2)$ ⇒ інтегровна — *[[#^cor-regulated|наслідок 2 теореми 8]]*.
> 2. $A\cdot$ — неперервне лінійне відображення $\mathcal L(\mathbb R^2)\to\mathcal L(\mathbb R^2)$ ⇒ $A\int_0^1e^{tA}dt=\int_0^1Ae^{tA}dt$ — *[[#^thm-linear-map|теорема 6]]*.
> 3. $Ae^{tA}=\frac d{dt}e^{tA}$, тож $\int_0^1Ae^{tA}dt=e^A-I$ (формула Ньютона — Лейбніца, яку Шварц доведе далі в главі IV; тут перевіряємо сумами). $\det A=2\ne0$ ⇒ множимо на $A^{-1}$.
> 4. Слід — неперервний лінійний функціонал ⇒ $\operatorname{tr}\int=\int\operatorname{tr}$ — *теорема 6*.
> 5. **ODE.** $x(t)=e^{tA}x_0+\int_0^te^{sA}ds\;b=e^{tA}x_0+A^{-1}(e^{tA}-I)b$. Перевірка: $x'=Ae^{tA}x_0+e^{tA}b=Ax+b$.
>
> **Відповідь:** доведено. Тест `test_theorem6_linear_map_commutes`: середні суми з $n=400$ збігаються з $A^{-1}(e^A-I)$ до $10^{-5}$, слід і множення на $B$ комутують з інтегралом. Рисунок — векторний інтеграл у $\mathbb R^2$ як ламана.
>
> ![[an.04.01-vector.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p425-eq13|(IV, 1; 13)]], [[#^verify-p436-thm10|сталі теореми 10]], [[#^verify-terms-riemann|терміни]].
- [ ] Доведення: [[#^proof-integral|теорема 3]] (де повнота), [[#^proof-bilinear|теорема 7]] (крок 1 з $3|||\vec g|||$), [[#^proof-regulated|теорема 8]], [[#^proof-sums|теорема 10]].
- [ ] Наші доповнення: [[#^gap-equivalent|рівносильність означень]], [[#^gap-lebesgue-criterion|критерій Лебега й функція Тома]], контрприклад до повноти в таблиці, вправи 4–5, задачі 2–3.

## Відкриті питання

- #q Контрприклад до теореми 3 без повноти (таблиця, $F=c_{00}$) — наш. Чи наводить Шварц власний у наступних параграфах?
- #q Шварц обіцяє на с. 550 апроксимуючу послідовність, що ніде не збігається поточково. Звірити, коли дійдемо до §04.04 (теорема Лебега).
