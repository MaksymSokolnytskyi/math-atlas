---
type: section
node: an.04.09
src: "schwartz-1 с. 682–741"
created: 2026-12-17
tags: [section]
---

# §04.09 Особливі властивості мір Радона на прямій

*Radon measures on the real line* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.08 Product of measures. Multiple integrals|§04.08]]

Джерело: Шварц, «Анализ», т. 1, с. 682–741. Сторінки: `uv run mathkit pages schwartz-1 682 741`. Параграф великий (61 с.), нотатка пишеться частинами. **Частина 1** (с. 682–694): символ $\int_a^bd\vec\mu$, співвідношення Шаля, невизначені інтеграли мір і їх стрибки (теореми 81–83), функції обмеженої варіації (теореми 83₂–86). **Частина 2** (с. 694–706): варіація невизначеного інтеграла (теорема 87), похідна міра (теорема 88), довжина шляху, криволінійна абсциса, теорема 88₂. **Частина 3** (с. 706–720): невизначений інтеграл і первісна (теореми 89–90), формула Тейлора з інтегральним залишком (теорема 91 і наслідки), інтегрування частинами для мір (теорема 92). **Частина 4** (с. 720–741): заміна змінної (теореми 93–94, 99), невласні інтеграли, критерій Абеля й інтеграли Френеля (теореми 97–98), головне значення Коші й формула Сохоцького — Племеля (теореми 100–101).

> [!en] In a nutshell
> On $\mathbb R$ a Radon measure can be integrated over intervals. With the **half-open convention** $\int_a^bd\vec\mu=\vec\mu([a,b[)$ for $a<b$ and $-\vec\mu([b,a[)$ for $b<a$, **Chasles' relation** $\int_a^b+\int_b^c+\int_c^a=0$ holds (Theorem 81).
> - An **indefinite integral** of $\vec\mu$ is a function $M$ with $M(b)-M(a)=\int_a^bd\vec\mu$. They exist and differ by constants (Theorem 82); the Heaviside function is the indefinite integral of $\delta$.
> - $M$ is always **left-continuous**, has a right limit everywhere, and jumps by exactly $\vec\mu(\{c\})$ at $c$ (Theorem 83). For $d\vec\mu=\vec p\,dx$ it is continuous.
> - The **total variation** $V(M)=\sup_\Delta\sum d(M(c_i),M(c_{i+1}))$ is additive over adjacent closed intervals (83₂). Lipschitz functions have bounded variation, and BV functions are bounded and regulated (Theorem 84). A continuous function need not be BV ($M(1/n)=(-1)^n/n$).
> - $x\mapsto V([a,x];M)$ is left/right-continuous exactly where $M$ is (84₂). For left-continuous $M$, the supremum is a **limit** over partitions with mesh $\to0$ (Theorem 85).
> - **Jordan decomposition** (Theorem 86): a real function is BV iff it is a difference of two bounded increasing functions; a vector function is BV iff all its coordinates are.
> - Part 2. The variation of an indefinite integral of $\vec p\lambda$ is $\int\|\vec p\|\,d\lambda$ (Theorem 87). Conversely, in finite dimension every left-continuous function of locally bounded variation is the indefinite integral of a unique **derivative measure** $\overrightarrow{dM}$, with $|\overrightarrow{dM}|([a,b[)=V([a,b];M)$ (Theorem 88). Lipschitz with constant $k$ ⇔ density bounded by $k$.
> - Part 3. For continuous $f$, indefinite integrals and primitives coincide (Theorem 89); in general $F'=f$ almost everywhere (Lebesgue, Theorem 90). One integral gives the $m$-th primitive, $F_m(x)=\int_c^x\frac{(x-\xi)^{m-1}}{(m-1)!}f(\xi)\,d\xi$ (Theorem 91), whence **Taylor's formula with integral remainder**. **Integration by parts** holds for two measures without common atoms: the proof splits a square into two triangles and a diagonal (Theorem 92).
> - Part 4. **Change of variable** $\int_a^b f\,dx=\int_\alpha^\beta f(\xi)\xi'\,dt$ (Theorem 93); in the set form $\int_{\mathcal O}f\,dx=\int_\Omega f(\xi)|\xi'|\,dt$ it says that $dx$ is the image of $|\xi'|dt$ (Theorem 94). An **absolutely convergent improper integral is just a Lebesgue integral** (Theorem 97); only **conditionally convergent** ones such as $\int_0^{\to\infty}\frac{\sin x}x=\frac\pi2$ or Fresnel's are new, and they need the arrow notation. They are handled by integration by parts (**Abel's test** = by-parts formula, Theorem 98) and substitution (Theorem 99). The **Cauchy principal value** exists iff the even part is integrable (Theorem 100), and $\int\frac{f(x)}{x\pm iy}dx\to\mathrm{v.p.}\int\frac fx\mp i\pi f(0)$ (**Sokhotski–Plemelj**, Theorem 101).
> - The **length of a path** is its total variation, i.e. the least nonnegative functional with $\ell\ge d(A,B)$ that is additive under concatenation. The **curvilinear abscissa** $s(t)$ gives the natural (unit-speed) parametrization and the arc-length measure $ds$. A rectifiable path in $\mathbb R^n$, $n\ge2$, has Lebesgue measure zero (Theorem 88₂).

## Навіщо цей розділ

Досі міри жили на довільному локально компактному просторі. Пряма має додаткову структуру — **порядок**, і з ним з'являються інтервали, «інтеграл від $a$ до $b$» і функція $x\mapsto\int_c^xd\mu$. Це місток між абстрактною теорією §04.02–04.08 і класичним аналізом: інтегралом Стілтьєса, функціями розподілу, первісними.

Головна ідея частини 1: **міра на прямій ↔ функція (з точністю до сталої)**. Мірі відповідає її невизначений інтеграл $M$, і всі властивості міри читаються з $M$:
- атоми — це стрибки $M$ (теорема 83);
- маса інтервалу — це приріст $M$;
- повна варіація міри на інтервалі — це повна варіація $M$ (теорема 87 у наступній частині).

Звідси природний клас функцій — **[[Bounded variation|функції обмеженої варіації]]** (BV). Це рівно невизначені інтеграли мір (на компактному інтервалі). Для дійсних функцій це різниці зростаючих, тобто «функції розподілу» додатних мір.

Що варто винести:
1. Конвенція $[a,b[$ — не дрібниця: вона робить $M$ неперервною зліва і забезпечує співвідношення Шаля навіть з атомами в кінцях.
2. Стрибок $M$ у точці $c$ — це атом $\mu(\{c\})$. Немає атомів — немає стрибків.
3. BV ⇔ різниця двох монотонних (Жордан). Ліпшицеві ⊂ BV ⊂ правильні (обмежені, з односторонніми границями), а неперервні ⊄ BV.

## Розбір (частина 1, с. 682–694)

### Інтервали й символ $\int_a^bd\vec\mu$ (с. 682–683)

Позначення $[a,b[$ Шварц розуміє «орієнтовано»: при $a<b$ це $a\le x<b$, а при $b<a$ — $b<x\le a$. Так само для $]a,b]$ тощо. Тобто перша дужка стоїть біля першої точки, хоч би де вона була.

> [!def] Означення · с. 682–683, (IV, 9; 1) · *The symbol $\int_a^bd\vec\mu$*
> Нехай $\vec\mu$ — міра Радона на інтервалі $\mathbb R_1\subset\mathbb R$ (відкритому, напіввідкритому чи замкненому) зі значеннями в банаховому $\vec E$ і з дійсною базою $\mu_0\ge0$. Її можна продовжити на характеристичні функції компактних інтервалів. Для $a,b\in\mathbb R_1$ покладемо
> $$\int_a^bd\vec\mu=\begin{cases}\displaystyle\int_{[a,b[}d\vec\mu,&a<b,\\\vec0,&a=b,\\\displaystyle-\int_{[b,a[}d\vec\mu,&b<a.\end{cases}\qquad\text{(IV, 9; 1)}$$
> Для $d\vec\mu=\vec p(x)\,dx$ (густина $\vec p$ локально $dx$-інтегровна) це звичайне $\int_{[a,b]}\vec p\,dx$ при $a\le b$ і $-\int_{[b,a]}\vec p\,dx$ при $a\ge b$ (IV, 9; 2): кінці мають $dx$-міру нуль.
>
> *Спирається на:* [[an.04.05 Multiplying a measure by a function (densities)#^def-base|міра з базою]] · [[an.04.05 Multiplying a measure by a function (densities)#^def-product|міра з густиною]] · [[Radon measure]]

^def-symbol

Шварц у виносці попереджає: мера може мати точкові маси. Тоді байдуже, чи брати півінтервали, що містять лівий кінець, чи такі, що містять правий, — але вибір треба зробити один раз і назавжди. Наш вибір $[a,b[$ дає, наприклад, $\int_1^3d(2\delta_{(1)})=2$, але $\int_0^1d(2\delta_{(1)})=0$ (тест `test_eq1_half_open_convention_matters_for_atoms`).

> [!thm] Теорема 81 · с. 683, (IV, 9; 3) · *Chasles' relation*
> $$\int_a^bd\vec\mu+\int_b^cd\vec\mu+\int_c^ad\vec\mu=\vec0.\qquad\text{(IV, 9; 3)}$$
>
> *Спирається на:* [[#^def-symbol|означення]] · адитивність міри на диз'юнктних півінтервалах

^thm-81

«Доведення очевидне: досить розглянути всі можливі випадки». Розберемо їх. Можна вважати точки попарно різними: якщо дві збігаються, рівність зводиться до $\int_a^b=-\int_b^a$, а це просто означення. Циклічна перестановка $(a,b,c)\to(b,c,a)$ не змінює суми, а транспозиція міняє знак кожного доданка. Тож досить випадку $a<b<c$. Тут $[a,c[=[a,b[\sqcup[b,c[$ — диз'юнктне об'єднання, і $\int_a^b+\int_b^c=\vec\mu([a,c[)=-\int_c^a$. Саме тут потрібна узгоджена конвенція: точка $b$ потрапляє рівно в один з двох півінтервалів (тест `test_thm81_chasles` з атомом у $b$; Lean `Atlas.An0409.chasles` — для густин).

### Невизначені інтеграли (с. 683–686)

> [!def] Означення · с. 683–684, (IV, 9; 4) · *Indefinite integral of a measure*
> Функція $M$ на $\mathbb R_1$ зі значеннями в афінному нормованому повному просторі $E$ (асоційованому з $\vec E$) — **невизначений інтеграл від міри** $\vec\mu$, якщо для всіх $a,b\in\mathbb R_1$
> $$\overrightarrow{M(b)-M(a)}=\int_a^bd\vec\mu.\qquad\text{(IV, 9; 4)}$$
> Якщо $d\vec\mu=\vec p\,d\mu_0$, кажуть, що $M$ — **невизначений інтеграл від функції** $\vec p$ за мірою $\mu_0$.
>
> *Спирається на:* [[#^def-symbol|символ $\int_a^b$]]

^def-indefinite

> [!thm] Теорема 82 · с. 684 · *Existence and uniqueness up to a constant*
> Міра $\vec\mu$ має нескінченно багато невизначених інтегралів зі значеннями в $E$. Для $c\in\mathbb R_1$ функція $\vec M\colon x\mapsto\int_c^xd\vec\mu$ — невизначений інтеграл зі значеннями у $\vec E$. Додаючи до неї довільні сталі елементи $E$, отримуємо всі невизначені інтеграли зі значеннями в $E$.
>
> *Спирається на:* [[#^thm-81|теорема 81]]

^thm-82

> [!proof]- Доведення
> 1. **$\vec M$ — невизначений інтеграл:** $\vec M(b)-\vec M(a)=\int_c^b-\int_c^a=\int_a^b$ — *співвідношення Шаля з точками $a,c,b$*.
> 2. **Різниця двох — стала:** якщо $M_1$, $M_2$ — невизначені інтеграли, то з (IV, 9; 4) $M_1(b)-M_1(a)=M_2(b)-M_2(a)$, тобто $M_1-M_2$ набуває однакових значень у будь-яких $a$, $b$.
> 3. **Навпаки:** сума невизначеного інтеграла і сталої — теж невизначений інтеграл — *приріст сталої нульовий*. ∎ Тест `test_thm82_indefinite_integrals_differ_by_constant`.

^proof-82

Шварц зауважує, що різниця двох невизначених інтегралів зі значеннями в $E$ — стала з $\vec E$, а сума невизначеного інтеграла зі значеннями в $\vec E$ і сталої з $E$ — невизначений інтеграл у $E$. Афінна мова тут точна: $M$ — «точка», її приріст — «вектор».

> [!example] Приклад: функція Хевісайда · с. 684, (IV, 9; 5) · *Heaviside function*
> $$Y(x)=\begin{cases}0,&x\le0,\\1,&x>0\end{cases}\qquad\text{(IV, 9; 5)}$$
> — невизначений інтеграл від $\delta$: $Y(x)=\int_{-\infty}^xd\delta$, або $\int_a^xd\delta$ для будь-якого $a\le0$.

^ex-heaviside

Зверніть увагу на $Y(0)=0$: за конвенцією $[a,0[$ не містить нуля. Значення в точці стрибку — те, що зліва; це загальне правило теореми 83 (тест `test_eq5_heaviside_is_indefinite_integral_of_delta`). Про запис $\int_{-\infty}^x$: Шварц тут неформально має на увазі $\int_a^x$ з будь-яким $a<0$ (з $a\le0$ — для $x>0$; при $a=0$ і $x\le0$ вийде $-\delta([x,0[)=0$, тож теж правильно).

> [!thm] Теорема 83 · с. 685 · *Left-continuity and jumps*
> Кожен невизначений інтеграл $M$ від міри Радона $\vec\mu$ на $\mathbb R_1$ неперервний зліва в кожній точці. Він неперервний справа в точці $c$ тоді й лише тоді, коли $\vec\mu(\{c\})=\vec0$. У кожному разі існує границя справа, і стрибок дорівнює $\vec\mu(\{c\})$:
> $$M(c+0)=M(c)+\vec\mu(\{c\}).$$
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема Лебега]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^rem-families|граничний перехід за параметром]] · [[an.04.05 Multiplying a measure by a function (densities)#^def-base|база міри]]

^thm-83

> [!proof]- Доведення
> Нехай $d\vec\mu=\vec p\,d\mu_0$, $\mu_0\ge0$.
> 1. **Зліва:** при $h\ge0$ маємо $\overrightarrow{M(c)-M(c-h)}=\vec\mu([c-h,c[)=\int\varphi_h\vec p\,d\mu_0$, де $\varphi_h$ — індикатор $[c-h,c[$ — *(IV, 9; 4)*.
> 2. **Поточкова границя:** при $h\to0^+$ функції $\varphi_h$ прямують до 0 у кожній точці — *$\bigcap_{h>0}[c-h,c[=\varnothing$*. Отже, $\varphi_h\vec p\to\vec0$ поточково.
> 3. **Мажоранта:** при $h\le h_0$ маємо $\|\varphi_h\vec p\|\le\|\vec p\|\varphi_{h_0}$ — функція $\ge0$ і $\mu_0$-інтегровна, бо $\vec p$ локально інтегровна — *[[an.04.05 Multiplying a measure by a function (densities)#^def-product|міра з густиною]]*.
> 4. **Лебег:** з теореми Лебега для узагальнених границь (за неперервним параметром $h$) різниці прямують до $\vec0$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^rem-families|зауваження с. 541]]*. Це неперервність зліва.
> 5. **Справа:** $\overrightarrow{M(c+h)-M(c)}=\int\psi_h\vec p\,d\mu_0$, $\psi_h$ — індикатор $[c,c+h[$. Тепер $\psi_h\to\psi_0$ — індикатор $\{c\}$ — *$\bigcap_{h>0}[c,c+h[=\{c\}$*. З тією самою мажорантою різниці прямують до $\int\psi_0\vec p\,d\mu_0=\vec\mu(\{c\})$.
> 6. **Висновок:** границя справа існує і $M(c+0)=M(c)+\vec\mu(\{c\})$. Неперервність справа ⇔ $\vec\mu(\{c\})=\vec0$. ∎ Тест `test_thm83_left_continuous_jump_is_atom`.

^proof-83

![[an.04.09-indefinite.svg]]

**Зауваження (с. 685–686).** Те саме доведення дає неперервність маси інтервалу за кінцем. При $c'\to c$ зліва $\vec\mu([a,c'[)\to\vec\mu([a,c[)$, а при $c'\to c$ справа $\vec\mu([a,c'[)\to\vec\mu([a,c])=\vec\mu([a,c[)+\vec\mu(\{c\})$. Відповідно, $\vec\mu([a,c'])$ має границі $\vec\mu([a,c[)$ і $\vec\mu([a,c])$.

> [!thm] Наслідки 1–2 · с. 686 · *Continuity for densities; measurability*
> 1. Якщо $\vec p$ локально інтегровна за мірою Лебега $dx$, то кожен невизначений інтеграл $x\mapsto\int_c^x\vec p(t)\,dt$ — неперервна функція $x$.
> 2. Невизначений інтеграл міри на $\mathbb R_1$ — правильна функція, а отже, борелівська і вимірна відносно будь-якої міри Радона на $\mathbb R_1$.
>
> *Спирається на:* [[#^thm-83|теорема 83]] · [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated|правильна функція]] · [[an.04.01 Riemann integral on the line#^thm-regulated|теорема 8]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]

^cor-83

Наслідок 1: відносно $\vec p\,dx$ кожна точка має міру нуль, тож стрибків немає (тест `test_cor1_density_gives_continuous_integral`; Lean `Atlas.An0409.cor1`). Наслідок 2: правильність — з теореми 83 (є обидві односторонні границі). Далі, правильна функція — рівномірна границя ступінчастих ([[an.04.01 Riemann integral on the line#^thm-regulated|теорема 8]]). Ступінчасті функції борелівські, бо індикатор інтервалу борелівський. Границя борелівських — борелівська ([[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]).

### Функції обмеженої варіації (с. 686–689)

> [!def] Повна варіація · с. 686, (IV, 9; 6) · *Total variation*
> Нехай $M$ — відображення частини $\mathbb R_1\subset\mathbb R$ у метричний простір $E$. **Повна варіація** $M$ — це
> $$V(M)=V(\mathbb R_1,M)=\sup_\Delta\sum_\Delta,\qquad\sum_\Delta=\sum_{i=0}^{n-1}d\big(M(c_i),M(c_{i+1})\big),\qquad\text{(IV, 9; 6)}$$
> де супремум береться по всіх скінченних зростаючих послідовностях $c_0\le c_1\le\dots\le c_n$ з $\mathbb R_1$ (**розбиттях** $\Delta$). Це число з $[0,+\infty]$. Якщо $V(\mathbb R_1,M)<\infty$, кажуть, що $M$ має **обмежену варіацію** на $\mathbb R_1$.
>
> *Спирається на:* [[Metric space]]

^def-variation

Варіація монотонна за множиною: якщо $\mathbb R_2\subset\mathbb R_1$, то $V(\mathbb R_2,M)\le V(\mathbb R_1,M)$. Найчастіше $\mathbb R_1$ — інтервал, $\mathbb N$ або $\mathbb Z$. Для послідовностей це обмежена варіація з [[an.02.14 Series in normed spaces#^def-bounded-variation|§02.14]] (ознака Абеля). Далі Шварц вважає $\mathbb R_1$ інтервалом.

Для $M$ зі значеннями в $\mathbb R^2$ сума $\sum_\Delta$ — довжина вписаної ламаної, і $V(M)$ — довжина кривої. Це означення довжини шляху з наступних сторінок §04.09.

![[an.04.09-variation.svg]]

**Ліпшицеві функції (с. 687).** З $d(M(x''),M(x'))\le k|x''-x'|$ випливає $\sum_\Delta\le k\sum(c_{i+1}-c_i)\le k\cdot|\mathbb R_1|$, тобто $V(M)\le k$, помножене на довжину інтервалу. Зокрема, диференційовна функція з обмеженою похідною на інтервалі скінченної довжини має обмежену варіацію. Вона ліпшицева за [[an.03.05 Mean value inequality#^cor-lipschitz|наслідком 2 теореми 13 гл. III]] (тест `test_lipschitz_has_bounded_variation`; Lean `Atlas.An0409.lipschitz_bv`).

> [!thm] Властивості · с. 687, (IV, 9; 6₂) · *BV functions form a vector space*
> Для $N$ зі значеннями в афінному нормованому $E$, $\vec M$ — у $\vec E$ і скаляра $k$:
> $$V(N+\vec M)\le V(N)+V(\vec M),\qquad V(k\vec M)=|k|\,V(\vec M).\qquad\text{(IV, 9; 6}_2)$$
> Тому функції обмеженої варіації зі значеннями в $\vec E$ утворюють векторний простір. $\vec M\mapsto V(\vec M)$ — не норма на ньому: $V(\vec M)=0$ ⇔ $\vec M$ стала, але не обов'язково $\vec M\equiv\vec0$.

^prop-6-2

Обидві властивості — з нерівності трикутника й однорідності норми для кожної суми $\sum_\Delta$ окремо (тест `test_eq6_2_subadditive_homogeneous`). Ключове спостереження Шварца: якщо послідовність $c_i$ замінити більшою, що її містить, сума не зменшиться — *нерівність трикутника*. Тому при обчисленні супремуму можна обмежитися розбиттями, що містять наперед задані точки (тест `test_refinement_increases_sum`).

> [!thm] Теорема 83₂ · с. 687 · *Additivity of total variation*
> Якщо $a<b<c$ — точки $\mathbb R_1$, то
> $$V([a,c];M)=V([a,b];M)+V([b,c];M).$$
>
> *Спирається на:* [[#^prop-6-2|уточнення розбиття]]

^thm-83-2

Ліву частину можна обчислювати як супремум сум по розбиттях $a=c_0\le\dots\le c_n=c$, що містять $b$ — *уточнення не зменшує суму*. Така сума розпадається на суму по $[a,b]$ і суму по $[b,c]$, а супремуми незалежні (тест `test_thm83_2_additivity`; Lean `Atlas.An0409.thm83_2`).

Шварц у виносці попереджає: аналог для напіввідкритих інтервалів, $V([a,c[)=V([a,b[)+V([b,c[)$, загалом хибний. Він правильний, якщо $M$ неперервна зліва в $b$, бо тоді $V([a,b[)=V([a,b])$ (лема 2). Контрприклад — $M=\mathbf 1_{[1,\infty[}$ на $[0,2[$: ліва частина 1, права 0 (тест `test_thm83_2_footnote_half_open_fails`).

> [!thm] Теорема 84 · с. 688 · *BV functions are bounded and regulated*
> Кожна функція обмеженої варіації на інтервалі $\mathbb R_1$ зі значеннями в метричному $E$ обмежена. Якщо $E$ повний, вона правильна, а отже, борелівська і вимірна відносно будь-якої міри Радона на $\mathbb R_1$.
>
> *Спирається на:* [[#^def-variation|повна варіація]] · [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated|правильна функція]] · [[Complete metric space]]

^thm-84

> [!proof]- Доведення
> 1. **Обмеженість:** $d(M(x),M(y))\le V(M)$ для всіх $x,y$ — *розбиття з двох точок*. Lean `Atlas.An0409.thm84`.
> 2. **Границя справа в $c$:** нехай $x_n\to c$, $x_n>c$. Переставимо члени так, щоб $x_n$ спадала. Тоді для будь-якого $n$ сума $\sum_{i<n}d(M(x_i),M(x_{i+1}))$ обмежена числом $V(M)$ — *вона є сумою $\sum_\Delta$ для розбиття $x_n<\dots<x_0$*. Отже, ряд $\sum d(M(x_i),M(x_{i+1}))$ збіжний.
> 3. **Коші:** при $m\ge n+1$ маємо $d(M(x_n),M(x_m))\le\sum_{i=n}^{m-1}d(\dots)\to0$ — *хвіст збіжного ряду*. $E$ повний, тож $M(x_n)$ збігається.
> 4. **Незалежність від послідовності:** для двох послідовностей $(x'_n)$, $(x''_n)$ «перемішана» $x'_0,x''_0,x'_1,x''_1,\dots$ теж прямує до $c$ справа. Значення $M$ на ній збігаються за кроком 3, тож обидві підпослідовності мають ту саму границю $M(c+0)$.
> 5. **Границя за $x\to c^+$:** якби $M(x)\not\to M(c+0)$, знайшлося б $\varepsilon>0$ і $x_n\in\,]c,c+1/n]$ з $d(M(x_n),M(c+0))>\varepsilon$. Але $x_n\to c^+$, і за кроком 4 $M(x_n)\to M(c+0)$ — суперечність.
> 6. **Зліва** — так само. ∎ Тест `test_thm84_bv_is_bounded_and_regulated`.

^proof-84

**Зауваження (с. 689): обернене хибне.** Правильна і навіть неперервна на $[a,b]$ дійсна функція не обов'язково має обмежену варіацію. Приклад Шварца: на $[0,1]$ покладемо $M(1/n)=(-1)^n/n$, $M$ лінійна на кожному $[1/(n+1),1/n]$, $M(0)=0$. Вона неперервна (в нулі — бо $|M(x)|\le x$). Проте
$$V(M)=\Big(1+\frac12\Big)+\Big(\frac12+\frac13\Big)+\Big(\frac13+\frac14\Big)+\dots=+\infty$$
— подвоєний гармонічний ряд (тест `test_remark_continuous_not_bv`).

![[an.04.09-zigzag.svg]]

### Функція варіації (с. 689–690)

> [!thm] Теорема 84₂ · с. 689 · *Continuity of the variation function*
> Нехай $M$ — відображення $[a,b]$ ($a<b$) у метричний $E$, обмеженої варіації, і $V([a,x];M)$ — повна варіація звуження $M$ на $[a,x]$. Функція $x\mapsto V([a,x];M)$ зростає, і вона неперервна зліва (справа) в точці $c$ тоді й лише тоді, коли $M$ неперервна зліва (справа) в $c$.
>
> *Спирається на:* [[#^lem-1|лема 1]] · [[#^lem-2|лема 2]] · [[#^thm-83-2|теорема 83₂]]

^thm-84-2

> [!thm] Лема 1 · с. 689 · *Variation of $[a,x]$ tends to that of $[a,c[$*
> Якщо $M\colon[a,c[\,\to E$, то при $x\to c^-$ маємо $V([a,x];M)\to V([a,c[;M)\le+\infty$.

^lem-1

> [!proof]- Доведення леми 1
> 1. **Монотонність:** $x\mapsto V([a,x])$ зростає — *вкладені множини*. Тож при $x\to c^-$ границя існує і $\le V([a,c[)$.
> 2. **Знизу:** для будь-якого $V<V([a,c[)$ є розбиття $a=c_0\le\dots\le c_n<c$ з $\sum_\Delta\ge V$ (IV, 9; 7) — *означення супремуму; розбиття лежить у $[a,c[$, тож $c_n<c$*. Тоді для $c_n\le x<c$
> $$V([a,x])\ge V([a,c_n])\ge\sum_\Delta\ge V.\qquad\text{(IV, 9; 8)}$$
> ∎

^proof-lem-1

> [!thm] Лема 2 · с. 689–690 · *$V([a,c[)=V([a,c])$ iff left-continuous at $c$*
> Якщо $M\colon[a,c]\to E$ обмеженої варіації, то $V([a,c];M)=V([a,c[;M)$ тоді й лише тоді, коли $M$ неперервна зліва в $c$.

^lem-2

Шварц у виносці зауважує: якщо $M$ не має обмеженої варіації на $[a,c]$, то вона не має її й на $[a,c[$, і рівність $V([a,c])=V([a,c[)=+\infty$ виконується незалежно від неперервності.

> [!proof]- Доведення леми 2
> 1. **Завжди** $V([a,c[)\le V([a,c])$.
> 2. **⇐:** нехай $M$ неперервна зліва в $c$, $\varepsilon>0$. Є $\eta>0$ таке, що $d(M(c),M(x))\le\varepsilon/2$ при $c-\eta\le x<c$. Є розбиття $\Delta$ відрізка $[a,c]$ з $\sum_\Delta\ge V([a,c])-\varepsilon/2$ (IV, 9; 9). Можна вважати $c_{n-1}\ge c-\eta$ — *інакше додамо точку $c-\eta$, сума лише зросте*. Тоді
> $$V([a,c[)\ge V([a,c_{n-1}])\ge\sum_\Delta-d(M(c),M(c_{n-1}))\ge V([a,c])-\varepsilon.\qquad\text{(IV, 9; 10)}$$
> 3. **⇒:** нехай $V([a,c])=V([a,c[)$. Для $\varepsilon>0$ є розбиття $\Delta$ інтервалу $[a,c[$ з $\sum_\Delta\ge V([a,c])-\varepsilon$ (IV, 9; 7). Для $c_n\le x<c$ додамо до нього точки $x$ і $c$:
> $$V([a,c])-\varepsilon\le\sum_\Delta\le\sum_\Delta+d(M(x),M(c))\le V([a,c])\qquad\text{(IV, 9; 11)}$$
> — *остання сума відповідає розбиттю $[a,c]$, що уточнює $\Delta$ (точку $x$ можна вставити, бо $c_n\le x$)*. Звідси $d(M(x),M(c))\le\varepsilon$ при $c_n\le x<c$ (IV, 9; 12), тобто $M$ неперервна зліва в $c$. ∎ Тест `test_lemma2_left_continuity_needed`.

^proof-lem-2

> [!gap] Крок 3 леми 2 і вставка точки $x$
> У (IV, 9; 11) $\sum_\Delta+d(M(x),M(c))$ — це, строго кажучи, ще не сума для розбиття $c_0,\dots,c_n,x,c$. Та сума дорівнює $\sum_\Delta+d(M(c_n),M(x))+d(M(x),M(c))$ і ще більша. Нерівність Шварца правильна, бо ми лише відкидаємо невід'ємний доданок $d(M(c_n),M(x))$. Сама оцінка $\le V([a,c])$ стосується повної суми.

^gap-lem-2

> [!proof]- Доведення теореми 84₂
> 1. **Зліва:** за лемою 1 границя $V([a,x])$ при $x\to c^-$ дорівнює $V([a,c[)$. За лемою 2 вона дорівнює $V([a,c])$ ⇔ $M$ неперервна зліва в $c$.
> 2. **Справа:** аналогічно лемі 1, при $x\to c^+$ $V([x,b])\to V(]c,b])$. Аналогічно лемі 2, $V(]c,b])=V([c,b])$ ⇔ $M$ неперервна справа в $c$.
> 3. **Перенесення на $V([a,x])$:** $V([a,x])=V([a,b])-V([x,b])$ — *теорема 83₂*. Отже, $V([a,x])\to V([a,b])-V(]c,b])$, і це дорівнює $V([a,c])=V([a,b])-V([c,b])$ ⇔ $M$ неперервна справа в $c$. ∎ Тест `test_thm84_2_variation_function_continuity`: стрибок $V$ дорівнює $|$стрибку $M|$.

^proof-84-2

### Варіація як границя сум (с. 690–692)

Якщо $\mathbb R_1=[a,b]$ і $M$ неперервна зліва (або справа), то варіацію можна виразити не як супремум, а як **границю** сум (IV, 9; 6) по довільній послідовності розбиттів $\Delta_0,\Delta_1,\dots$, у яких найбільша довжина інтервалу прямує до нуля. Так само в інтегралі Рімана.

> [!thm] Теорема 85 · с. 691 · *Variation as a limit over fine partitions*
> Нехай $M$ — відображення $[a,b]$ у метричний простір $E$, скрізь неперервне зліва. Тоді для будь-якого $V_1<V(M)$ знайдеться $\eta>0$ таке, що для кожного розбиття $a=c_0\le\dots\le c_n=b$ з усіма $c_{i+1}-c_i\le\eta$
> $$\sum_{i=0}^{n-1}d\big(M(c_i),M(c_{i+1})\big)\ge V_1.\qquad\text{(IV, 9; 13)}$$
>
> *Спирається на:* [[#^def-variation|повна варіація]] · неперервність зліва

^thm-85

> [!proof]- Доведення
> 1. **Опорне розбиття:** візьмемо $V_1<V_2<V(M)$ і розбиття $\Delta_0\colon a=d_0,d_1,\dots,d_N=b$ з $\sum_{\Delta_0}\ge V_2$ (IV, 9; 14) — *означення супремуму*.
> 2. **Вибір $\eta$:** (1) $\eta<d_{j+1}-d_j$ для всіх $j$; тоді кожен $[c_i,c_{i+1}]$ з $c_{i+1}-c_i\le\eta$ містить не більше одної точки $d_j$. (2) $d(M(x),M(d_j))\le(V_2-V_1)/2(N-1)$ при $d_j-\eta\le x<d_j$, $j=1,\dots,N-1$ — *неперервність зліва в $d_j$*.
> 3. **Порівняння:** нехай $\Delta$ — розбиття з кроком $\le\eta$, а $\Delta'$ — $\Delta$ з доданими точками $d_j$. Тоді $\sum_{\Delta'}\ge\sum_{\Delta_0}\ge V_2$ — *уточнення*. Сума $\sum_\Delta$ відрізняється від $\sum_{\Delta'}$ доданками (IV, 9; 15) по трійках $c_i<d_j<c_{i+1}$:
> $$d(M(c_i),M(d_j))+d(M(d_j),M(c_{i+1}))-d(M(c_i),M(c_{i+1})).$$
> 4. **Оцінка доданка:** за нерівністю трикутника $d(M(d_j),M(c_{i+1}))-d(M(c_i),M(c_{i+1}))\le d(M(c_i),M(d_j))$ (IV, 9; 16). Тому доданок $\le2d(M(c_i),M(d_j))\le2\frac{V_2-V_1}{2(N-1)}$ (IV, 9; 17) — *$d_j-\eta\le c_i<d_j$ і крок 2(2)*.
> 5. **Підсумок:** доданків не більше $N-1$, тож $\sum_\Delta\ge\sum_{\Delta'}-(V_2-V_1)\ge V_1$ (IV, 9; 18). ∎ Тест `test_thm85_fine_partitions`.

^proof-85

Неперервність зліва суттєва. Індикатор одної точки $p\in\,]a,b[$ має $V=2$, але розбиття, що оминають $p$, дають суму 0, хоч який дрібний крок (тест `test_thm85_needs_left_continuity`). На рисунку видно й швидкість збіжності: у клітинці зі стрибком сума втрачає $O(\eta\cdot|M'|)$, тож відставання від $V$ лінійне за $\eta$.

![[an.04.09-fine-partitions.svg]]

### Скінченновимірні значення і розклад Жордана (с. 692–694)

> [!thm] Теорема 86 · с. 692 · *Coordinates; Jordan decomposition*
> Нехай $E$ — дійсний афінний нормований простір розмірності $n$ із системою координат $0,\vec e_1,\dots,\vec e_n$.
> 1. Функція $M\colon\mathbb R_1\to E$ має обмежену варіацію тоді й лише тоді, коли кожна її координата має обмежену варіацію.
> 2. Дійсна функція на $\mathbb R_1$ має обмежену варіацію тоді й лише тоді, коли вона — різниця двох зростаючих обмежених функцій.
>
> *Спирається на:* [[Equivalent norms|еквівалентні норми]] · [[#^thm-83-2|теорема 83₂]]

^thm-86

> [!proof]- Доведення
> 1. **Заміна норми:** при заміні норми на еквівалентну функція обмеженої варіації лишається такою — *суми $\sum_\Delta$ змінюються не більш ніж у стале число разів; [[Equivalent norms|теореми 12–13 гл. II]]*. Шварц у виносці зауважує, що саме значення варіації змінюється, а скінченність — ні. Беремо $\|(x_1,\dots,x_n)\|=\sum|x_j|$.
> 2. **Покоординатно:** для $M(x)=0+\sum X_j(x)\vec e_j$ маємо
> $$\big\|\overrightarrow{M(c_{i+1})-M(c_i)}\big\|=\sum_j|X_j(c_{i+1})-X_j(c_i)|.\qquad\text{(IV, 9; 19)}$$
> Тому $V(X_j)\le V(M)\le\sum_jV(X_j)$. Звідси пункт 1. Виноска: з уточнень видно, що в цій нормі $V(M)=\sum_jV(X_j)$ точно.
> 3. **Монотонна ⇒ BV:** якщо $M$ монотонна, усі різниці $M(c_{i+1})-M(c_i)$ одного знака, і $\sum_\Delta=|M(c_n)-M(c_0)|$. Обмежена монотонна має обмежену варіацію, а різниця двох таких — теж (IV, 9; 6₂).
> 4. **BV ⇒ різниця:** виберемо $c\in\mathbb R_1$ і покладемо
> $$V(x)=\begin{cases}V([c,x];M),&x>c,\\0,&x=c,\\-V([x,c];M),&x<c.\end{cases}\qquad\text{(IV, 9; 20)}$$
> $V$ зростає і обмежена. При $y>x$ різниця $V(y)-V(x)$ — повна варіація на $[x,y]$ — *теорема 83₂* — і тому $\ge M(y)-M(x)$:
> $$V(y)-V(x)\ge M(y)-M(x),\qquad V(y)-M(y)\ge V(x)-M(x).\qquad\text{(IV, 9; 21)}$$
> Отже, $W=V-M$ зростає й обмежена, і $M=V-W$. ∎ Тести `test_thm86_components_and_jordan`; Lean `Atlas.An0409.thm86`, `Atlas.An0409.monotone_bv`.

^proof-86

![[an.04.09-jordan.svg]]

> [!thm] Наслідок · с. 693–694, (IV, 9; 22) · *Piecewise monotone functions*
> Нехай $|a,b|$ — інтервал прямої (кінці можуть входити чи ні). Якщо дійсна $M$ на $|a,b|$ обмежена і кусково монотонна, то вона має обмежену варіацію. Для $|a,b|=\,]a,b[$ з точками розбиття $a=a_0<a_1<\dots<a_n=b$ (на кожному $]a_i,a_{i+1}[$ монотонна)
> $$V(]a,b[;M)=\sum_{i=0}^{n-1}|M(a_{i+1}-0)-M(a_i+0)|+\sum_{i=1}^{n-1}\big(|M(a_i)-M(a_i-0)|+|M(a_i+0)-M(a_i)|\big).\qquad\text{(IV, 9; 22)}$$
>
> *Спирається на:* [[#^thm-86|теорема 86]] · [[#^thm-83-2|теорема 83₂]]

^cor-86

Справді, за теоремою 83₂ варіація розкладається на варіації на $]a_i,a_{i+1}[$ і в точках $a_i$. На відкритому інтервалі монотонності це $|M(a_{i+1}-0)-M(a_i+0)|$ (крок 3 доведення теореми 86 і граничний перехід). Точка $a_i$ додає два «півстрибки»: від лівої границі до значення і від значення до правої границі (тест `test_eq22_piecewise_monotone`). Значення в точці розриву може «виступати» за обидві односторонні границі, і тоді варіація більша за $|M(a_i+0)-M(a_i-0)|$.

> [!verify] с. 682–694
> Звірте: кінець §8 ((IV, 8; 57), про $C^m$); вступ §9 про $[a,b[$ при $b<a$; означення $\int_a^bd\vec\mu$, (IV, 9; 1), виноску про точкові маси, (IV, 9; 2); теорему 81, (IV, 9; 3); означення невизначеного інтеграла, (IV, 9; 4), «неопределенный интеграл от функции $\vec p$ по мере $\mu_0$»; теорему 82 і доведення; приклад Хевісайда (IV, 9; 5) і «где $a\le0$ — произвольное число»; зауваження про сталі; теорему 83 і доведення ($\varphi_h$, $\psi_h$, «замечание на стр. 541»); зауваження с. 685–686 ($\vec\mu([a,c'[)$, $\vec\mu([a,c'])$); наслідки 1–2 і посилання «теоремы 8 и 23»; означення повної варіації, (IV, 9; 6), «$\mathbb N$ (см. стр. 142)»; заголовок про ліпшицеві функції («(?)» у змісті) і «следствия 2 из теоремы 13 гл. III»; (IV, 9; 6₂); абзац про уточнення; теорему 83₂ і виноску; теорему 84 і доведення; зауваження з прикладом $M(1/n)=(-1)^n/n$ і рядом $(1+1/2)+(1/2+1/3)+\dots$; теорему 84₂, лему 1, (IV, 9; 7)–(8), лему 2 і виноску, (IV, 9; 9)–(12), доведення теореми; абзац перед теоремою 85; теорему 85, (IV, 9; 13)–(18) і умови 1)–2) на $\eta$ (зокрема $(V_2-V_1)/2(N-1)$); теорему 86, (IV, 9; 19), виноски, (IV, 9; 20)–(21); наслідок і (IV, 9; 22) (на скані інтервал позначено $|a,b|$).

^verify-p682

## Розбір (частина 2, с. 694–706)

### Варіація невизначеного інтеграла (с. 694–697)

Перша частина дала зв'язок «міра → функція». Тепер кількісно: **повна варіація невизначеного інтеграла дорівнює повній варіації міри**. Для міри з густиною це $\int\|\vec p\|$.

> [!def] Локально обмежена варіація · с. 694 · *Locally bounded variation*
> Функція на інтервалі $\mathbb R_1$ має **локально обмежену варіацію**, якщо вона має обмежену варіацію на кожному компактному інтервалі $[a,b]\subset\mathbb R_1$.

^def-local-bv

> [!thm] Теорема 87 · с. 694, (IV, 9; 23) · *Variation of an indefinite integral*
> Нехай $\vec\mu=\vec p\lambda$ — міра Радона на $\mathbb R_1$ з базою $\lambda\ge0$. Кожен невизначений інтеграл $M$ від $\vec\mu$ має локально обмежену варіацію. Він має обмежену варіацію на кожному інтервалі $|a,b|$, на якому $\vec p$ $\lambda$-інтегровна, і
> $$V(|a,b|;M)=\int_{|a,b[}\|\vec p\|\,d\lambda\le+\infty.\qquad\text{(IV, 9; 23)}$$
>
> *Спирається на:* [[#^def-indefinite|невизначений інтеграл]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36]] · [[#^lem-1|лема 1 до теореми 84₂]]

^thm-87

> [!verify] с. 694, (IV, 9; 23)
> Справа у (IV, 9; 23) інтеграл по $|a,b[$ — кінець $b$ виключено (узгоджено з конвенцією $[a,b[$: атом у $b$ не входить у варіацію на $[a,b[$). Звірте, чи на скані саме $|a,b[$, а не $|a,b|$.

^verify-87

> [!proof]- Доведення
> 1. **Нерівність ≤ (IV, 9; 24):** для розбиття $c_0\le\dots\le c_n$ маємо $\|\overrightarrow{M(c_{i+1})-M(c_i)}\|=\big\|\int_{c_i}^{c_{i+1}}\vec p\,d\lambda\big\|\le\int_{c_i}^{c_{i+1}}\|\vec p\|\,d\lambda$ — *норма інтеграла ≤ інтеграл норми*. Сума по $i$ дає $\sum_\Delta\le\int\|\vec p\|\,d\lambda$, і $V\le\int\|\vec p\|$ (IV, 9; 24₂).
> 2. **Рівність для неперервної $\vec p$ на $[a,b]$:** нехай $\Lambda=\int_a^bd\lambda$. $\vec p$ рівномірно неперервна на компакті, тож є $\eta>0$ з $\|\vec p(x')-\vec p(x'')\|\le\varepsilon/2\Lambda$ при $|x'-x''|\le\eta$. Для розбиття з кроком $\le\eta$ і $c_i\le x\le c_{i+1}$
> $$\big|\|\vec p(x)\|-\|\vec p(c_i)\|\big|\le\|\vec p(x)-\vec p(c_i)\|\le\frac{\varepsilon}{2\Lambda}.\qquad\text{(IV, 9; 25)}$$
> 3. **Оцінка знизу ланки (26)–(28):** $\overrightarrow{M(c_{i+1})-M(c_i)}=\vec p(c_i)\int_{c_i}^{c_{i+1}}d\lambda+\int_{c_i}^{c_{i+1}}(\vec p-\vec p(c_i))\,d\lambda$, звідки $\|\dots\|\ge\|\vec p(c_i)\|\int d\lambda-\frac{\varepsilon}{2\Lambda}\int d\lambda$ — *нерівність трикутника, (25)*. Аналогічно $\|\vec p(c_i)\|\int d\lambda\ge\int\|\vec p\|\,d\lambda-\frac{\varepsilon}{2\Lambda}\int d\lambda$ (27). Разом: $\|\overrightarrow{M(c_{i+1})-M(c_i)}\|\ge\int_{c_i}^{c_{i+1}}\|\vec p\|\,d\lambda-\frac\varepsilon\Lambda\int_{c_i}^{c_{i+1}}d\lambda$ (28).
> 4. **Підсумок (29):** $V([a,b];M)\ge\sum_\Delta\ge\int_a^b\|\vec p\|\,d\lambda-\varepsilon$. Оскільки $\varepsilon$ довільне, разом з кроком 1 маємо (23).
> 5. **Довільна інтегровна $\vec p$:** за теоремою 32 є неперервна $\vec q$ з $\int_a^b\|\vec p-\vec q\|\,d\lambda\le\varepsilon/2$ (30) — *щільність неперервних функцій у $L^1$*. Нехай $N$ — невизначений інтеграл від $\vec q\lambda$. Тоді
> $$V(M)\ge V(N)-V(\overrightarrow{M-N})\qquad\text{(IV, 9; 31)}$$
> — *(IV, 9; 6₂) для $N=M+(\overrightarrow{N-M})$*. Далі $V(N)=\int\|\vec q\|$ (32) за кроком 4, а $V(\overrightarrow{M-N})\le\int\|\vec p-\vec q\|\le\varepsilon/2$ (33) за кроком 1. Отже, $V(M)\ge\int\|\vec q\|-\varepsilon/2\ge\int\|\vec p\|-\int\|\vec p-\vec q\|-\varepsilon/2\ge\int\|\vec p\|-\varepsilon$ (34).
> 6. **Незамкнений інтервал:** наприклад, для $]a,b[$ $V(]a,b[;M)$ — границя $V([a',b'];M)$ при $a'\downarrow a$, $b'\uparrow b$ — *лема 1 до теореми 84₂*. А $\int_{[a',b'[}\|\vec p\|\,d\lambda\to\int_{]a,b[}\|\vec p\|\,d\lambda$ — *теорема 36 (монотонна збіжність, у Шварца — «теорема Фату»)*. ∎ Тести `test_thm87_variation_is_integral_of_norm`, `test_thm87_discontinuous_density`; Lean `Atlas.An0409.thm87_bv` (якісна частина: BV).

^proof-87

Крок 5 — типовий прийом Шварца: довести для неперервних, а потім наблизити в $L^1$. Варіація поводиться «напівнеперервно знизу» щодо $L^1$-збурень густини, і цього досить.

![[an.04.09-thm87.svg]]

> [!thm] Наслідок · с. 697, (IV, 9; 35) · *Indefinite integral of a $dx$-integrable function*
> Якщо $\vec p$ — локально $dx$-інтегровна функція на $\mathbb R_1$ зі значеннями в банаховому $\vec E$, то невизначений інтеграл $M\colon x\mapsto\int_c^x\vec p(t)\,dt$ — неперервна функція з обмеженою варіацією на кожному замкненому $[a,b]\subset\mathbb R_1$, і для будь-якого інтервалу $|a,b|$
> $$V(|a,b|;M)=\int_{|a,b|}\|\vec p(t)\|\,dt.\qquad\text{(IV, 9; 35)}$$
> Якщо $\vec E$ скінченновимірний, правильне й обернене (теорема 88).
>
> *Спирається на:* [[#^thm-87|теорема 87]] · [[#^cor-83|наслідок 1 теореми 83]]

^cor-87

Тепер кінці інтервалу байдужі: $dx$ не має атомів. Окремий випадок — **довжина гладкої кривої** $\int_a^b\|M'(t)\|\,dt$ (коли $M\in C^1$, $\vec p=M'$; див. теорему 89 у частині 3).

### Похідна міра (с. 697–701)

> [!thm] Теорема 88 · с. 697, (IV, 9; 36)–(37) · *Every left-continuous BV function is an indefinite integral*
> Нехай $M$ — неперервна зліва функція локально обмеженої варіації на інтервалі $\mathbb R_1$ зі значеннями в **скінченновимірному** афінному нормованому $E$. Тоді $M$ — невизначений інтеграл від деякої міри $\vec\mu$ на $\mathbb R_1$ зі значеннями в $\vec E$ і з базою $\ge0$. Ця міра єдина, якщо $\mathbb R_1$ не має найбільшої точки або якщо вимагати, щоб $\vec\mu$ не мала маси в ній. Для кожного $|a,b|\subset\mathbb R_1$, $a<b$:
> $$\int_a^bd|\vec\mu|=|\vec\mu|([a,b[)=V([a,b[;M)=V([a,b];M),\qquad\text{(IV, 9; 36)}$$
> де $|\vec\mu|$ — найменша абсолютна мажоранта $\vec\mu$. Міра $\vec\mu$ має скінченну норму на $\mathbb R_1$ ⇔ $M$ має обмежену варіацію на $\mathbb R_1$.
>
> Якщо $L$ — дійсна зростаюча неперервна зліва функція (тобто невизначений інтеграл міри $\lambda\ge0$) і
> $$\big\|\overrightarrow{M(x'')-M(x')}\big\|\le L(x'')-L(x')\quad\text{при }x'\le x'',\qquad\text{(IV, 9; 37)}$$
> то (за тих самих умов на найбільшу точку) $\vec\mu$ абсолютно мажорується мірою $\lambda$.
>
> *Спирається на:* [[#^thm-86|теорема 86]] · [[#^thm-84-2|теорема 84₂]] · [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse|теорема 37 гл. II]] · [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]] · [[an.04.02 Radon measures on a locally compact space#^def-majorant|абсолютна мажоранта]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54|теорема 54]]

^thm-88

**Позначення.** Міру, невизначеним інтегралом якої є $M$, позначають $\overrightarrow{dM}$ і називають **похідною мірою** функції $M$ (*derivative measure*). Для $M\in C^1$ вона дорівнює $\overrightarrow{M'}(x)\,dx$ (наслідок 1 теореми 89). Неперервність зліва потрібна через теорему 83: невизначені інтеграли іншими не бувають. Лема 2 до теореми 84₂ дає рівність двох останніх членів у (36).

> [!proof]- Доведення
> 1. **Єдиність:** якщо $M$ — невизначений інтеграл від $\vec\mu$, то відомі $\vec\mu([a,b[)=\overrightarrow{M(b)-M(a)}$. Далі $\vec\mu([a,b])=\lim\vec\mu([a,b'[)$ при $b'\downarrow b$, якщо $b$ — не найбільша точка $\mathbb R_1$ — *зауваження після теореми 83*. Так само $\vec\mu(]a,b[)$ і $\vec\mu(]a,b])$ — границі при $a'\downarrow a$. Отже, $\vec\mu(\varphi)$ відома для кожної ступінчастої $\varphi$ з компактним носієм. Кожна $\varphi\in\mathcal C(\mathbb R_1)$ — рівномірна границя таких, з носіями в одному компакті — *[[an.04.01 Riemann integral on the line#^thm-regulated|теорема 8]]*. Тому $\vec\mu$ єдина. Якщо $\mathbb R_1$ має найбільшу точку $b_0$, масу в $b_0$ можна змінювати довільно: $\vec\mu([a,b[)$ її не бачать. Без маси в $b_0$ міра знову єдина.
> 2. **Зведення до дійсних:** у координатах $M=0+\sum_iM_i\vec e_i$, кожна $M_i$ дійсна, неперервна зліва, локально BV — *теорема 86, п. 1*. Якщо $M_i$ — невизначений інтеграл від $\mu_i$, то $M$ — від $\sum\mu_i\vec e_i$.
> 3. **Зведення до зростаючих:** $M=V-(V-M)$ — *теорема 86*, і обидві функції неперервні зліва — *теорема 84₂*. Досить довести, що зростаюча неперервна зліва функція — невизначений інтеграл від міри $\ge0$.
> 4. **Строго зростаюча неперервна $M$:** тоді $M$ — гомеоморфізм $\mathbb R_1$ на інтервал $\mathbb R_2$ — *теорема 37 гл. II*. Нехай $\mu$ — образ міри Лебега $dy$ на $\mathbb R_2$ під дією $M^{-1}$. За наслідком 1 теореми 60 $\mu([a,b[)=dy([M(a),M(b)[)=M(b)-M(a)$ — *образ міри*.
> 5. **Загальна зростаюча неперервна зліва $M$:** точки розриву $a_i$ (зліченні) зі стрибками $c_i$ дають $\sum_{a_i\in[a,b[}c_i\le M(b)-M(a)$. Міра $\lambda=\sum c_i\delta_{(a_i)}$ має невизначений інтеграл $L$ з тими самими стрибками — *теорема 83*. Тоді $M-L$ зростає (з нерівності вище) і неперервна. А $M-L+\varepsilon x$ строго зростає й неперервна, тож за кроком 4 це інтеграл від міри $\mu_\varepsilon\ge0$. Отже, $M$ — інтеграл від $\mu=\mu_\varepsilon+\lambda-\varepsilon\,dx$.
> 6. **$\mu\ge0$:** з формули це не видно ($-\varepsilon\,dx$), але $\mu$ не залежить від $\varepsilon$ (єдиність, крок 1). Отже, $\mu\ge\mu_\varepsilon+\lambda-\varepsilon\,dx\ge-\varepsilon\,dx$ для кожного $\varepsilon>0$, тобто $\mu\ge0$.
> 7. **Мажорація (37):** нехай $\vec\mu$, $\lambda$ — міри з інтегралами $M$, $L$. На кожному $[a,b[$ маємо $\|\vec\mu([a,b[)\|\le\lambda([a,b[)$. Граничним переходом (як у кроці 1) — і на інтервалах інших типів. Звідси $\|\vec\mu(\varphi)\|\le\lambda(\varphi)$ для ступінчастих $\varphi\ge0$ з компактним носієм, а граничним переходом — для всіх $\varphi\ge0$ з $\mathcal C(\mathbb R_1)$. Це і є абсолютна мажорація — *[[an.04.02 Radon measures on a locally compact space#^def-majorant|означення]]*.
> 8. **(36):** якщо $\lambda$ — база $\vec\mu=\vec p\lambda$, то $|\vec\mu|=\|\vec p\|\,d\lambda$ — *теорема 54*. Тоді (36) рівносильне (23) з теореми 87.
> 9. **Скінченна норма:** завжди $\|\vec\mu\|\le\||\vec\mu|\|$, але рівності загалом немає при $\dim\vec E\ge2$ (теорема 15). У скінченновимірному $\vec E$ з базисом $(\vec e_i)$ маємо $\vec\mu=\sum\vec e_i\mu_i$, і $\sum\|\vec e_i\|\,|\mu_i|$ — абсолютна мажоранта (с. 488). Якщо $\|\vec\mu\|<\infty$, то скінченні норми $\mu_i$ і $|\mu_i|$ — *теорема 18*. Тож скінченна й норма найменшої мажоранти: $\|\vec\mu\|<\infty$ ⇔ $\int_{\mathbb R_1}d|\vec\mu|<\infty$ ⇔ $V(\mathbb R_1;M)<\infty$ — *(36)*. ∎ Тест `test_thm88_recovers_measure`.

^proof-88

> [!gap] Де потрібна скінченновимірність
> Крок 2 (координати) і крок 9 (норма через базис) використовують $\dim E<\infty$. У нескінченновимірному $\vec E$ BV-функція не обов'язково є невизначеним інтегралом міри. Шварц про це не каже, але контрприклад з $\ell^2$ у таблиці нижче показує, що навіть зв'язок «BV ⇔ координати BV» там рветься. Наслідок с. 697 тому й формулює обернене лише для скінченновимірного $\vec E$.

^gap-88

![[an.04.09-derivative-measure.svg]]

> [!thm] Наслідок · с. 701 · *Lipschitz ⇔ bounded density*
> Функція $M$ на $\mathbb R_1$ зі значеннями в скінченновимірному афінному нормованому $E$ ліпшицева з константою $k$ ⇔ $M$ — невизначений інтеграл за мірою Лебега від деякої $\vec p$ з $\|\vec p\|\le k$ скрізь.
>
> *Спирається на:* [[#^thm-88|теорема 88]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54|теорема 53 Данфорда — Петтіса]]

^cor-88

> [!proof]- Доведення
> 1. **⇐:** $\|\overrightarrow{M(x'')-M(x')}\|=\big\|\int_{x'}^{x''}\vec p\,dx\big\|\le k(x''-x')$.
> 2. **⇒:** нерівність Ліпшиця — це (37) з $L(x)=kx$. Отже, $M$ — невизначений інтеграл міри $\vec\mu$ (без маси в найбільшій точці), яку абсолютно мажорує $k\,dx$ — *теорема 88*. За теоремою 53 Данфорда — Петтіса $d\vec\mu=\vec p\,dx$ з $\|\vec p\|\le k$. ∎ Тест `test_cor_lipschitz_iff_bounded_density`.

^proof-cor-88

Це варіант теореми Радемахера в розмірності 1: ліпшицева функція майже скрізь диференційовна, а її похідна обмежена й відновлює функцію інтегруванням.

### Довжина шляху в метричному просторі (с. 701–705)

> [!def] Довжина шляху · с. 701 · *Length of a path*
> **Шлях** у метричному просторі $E$ — неперервне відображення $M$ відрізка $[a,b]$ в $E$ (с. 90). Його **довжина** — повна варіація $V(M)\in[0,+\infty]$. Шлях **спрямлюваний** (має скінченну довжину) ⇔ $M$ має обмежену варіацію. У скінченновимірному афінному просторі з координатами — ⇔ кожна координата має обмежену варіацію (теорема 86).
>
> *Спирається на:* [[#^def-variation|повна варіація]] · [[#^thm-86|теорема 86]]

^def-length

Для прямолінійного шляху $t\mapsto A+t\overrightarrow{(B-A)}$ кожна ланка має довжину $(c_{i+1}-c_i)\|\overrightarrow{B-A}\|$, тож $\sum_\Delta=\|\overrightarrow{B-A}\|$ для будь-якого розбиття — як і слід. Для довільного шляху $\sum_\Delta$ — довжина вписаної ламаної з вершинами $M(c_0),\dots,M(c_n)$, а довжина шляху — точна верхня грань довжин вписаних ламаних. У довільному метричному просторі «ламаної» немає (немає відрізків), але $d(M(c_i),M(c_{i+1}))$ визначене — і означення працює.

**Еквівалентні шляхи.** Шляхи $M\colon[a,b]\to E$ і $N\colon[\alpha,\beta]\to E$ еквівалентні, якщо $N=M\circ\xi$ для гомеоморфізму $\xi\colon[\alpha,\beta]\to[a,b]$. Тоді в них однакова довжина: $\xi$ (монотонна) переводить розбиття в розбиття (тест `test_length_invariant_under_reparametrization`; Lean `Atlas.An0409.length_reparam`).

> [!thm] Властивості довжини · с. 702–703, (IV, 9; 37₂) · *Characterization of length*
> 1° Довжина шляху з початком $A$ і кінцем $B$ не менша за $d(A,B)$ — *розбиття $c_0=a$, $c_1=b$*. В афінному нормованому просторі: відрізок — найкоротший шлях.
>
> 2° Якщо шлях складений з двох, то його довжина — сума їхніх довжин. Шляхи $M_1\colon[a,b]\to E$ і $M_2\colon[b,c]\to E$ з $M_1(b)=M_2(b)$ дають
> $$M(t)=\begin{cases}M_1(t),&a\le t\le b,\\M_2(t),&b\le t\le c,\end{cases}\qquad\text{(IV, 9; 37}_2)$$
> і 2° — це теорема 83₂.
>
> Довжина — **найменша** функція на шляхах з невід'ємними значеннями, що має властивості 1° і 2°.
>
> *Спирається на:* [[#^thm-83-2|теорема 83₂]]

^thm-length

Чому найменша: якщо функція $\ell\ge0$ має 1° і 2°, то для розбиття $\Delta$ шлях складається з дуг $M_{[c_i,c_{i+1}]}$. За 2° $\ell(M)=\sum\ell(M_{[c_i,c_{i+1}]})$, а за 1° кожен доданок $\ge d(M(c_i),M(c_{i+1}))$. Отже, $\ell(M)\ge\sum_\Delta$ для всіх $\Delta$, тобто $\ell(M)\ge V(M)$.

Шварц робить дві виноски. Перша: найкоротший шлях не обов'язково єдиний. У деяких нормах є три неколінеарні точки з $\|\overrightarrow{C-A}\|=\|\overrightarrow{B-A}\|+\|\overrightarrow{C-B}\|$ — наприклад, у $\ell^1$ «сходинка» має ту саму довжину, що й діагональ (тест `test_footnote2_shortest_path_not_unique_in_l1`). Друга: адитивність 2° має «особливий характер». Шлях, що йде з $A$ у $C$ і повертається, має довжину $2\|\overrightarrow{C-A}\|$, а не 0: довжина рахує пройдений шлях, а не переміщення (тест `test_properties_1_2_of_length`).

З теореми 85 (шлях неперервний) довжину можна означити і як **границю** довжин вписаних ламаних при дрібнішанні розбиття, а не лише як верхню грань.

![[an.04.09-path-length.svg]]

> [!def] Невласний шлях; криволінійна абсциса · с. 703–704 · *Improper path; curvilinear abscissa*
> Нехай $\mathbb R_1$ — не обов'язково замкнений інтервал, $M\colon\mathbb R_1\to E$ неперервна. Тоді $M$ задає **невласний шлях**. Він **спрямлюваний**, якщо кожне звуження $M_{[a,b]}$ на компактний $[a,b]\subset\mathbb R_1$ має скінченну довжину (тобто $M$ має локально обмежену варіацію; сам шлях може мати нескінченну довжину).
>
> Для $c\in\mathbb R_1$ **криволінійна абсциса** (*curvilinear abscissa*, натуральний параметр) з початком $c$ — це функція $s(t)$, що дорівнює довжині дуги $M_{[c,t]}$ при $t\ge c$ і мінус довжині $M_{[t,c]}$ при $t<c$. Це функція (IV, 9; 20) — неперервна (теорема 84₂) і зростаюча, загалом строго.
>
> *Спирається на:* [[#^def-local-bv|локально обмежена варіація]] · [[#^thm-84-2|теорема 84₂]]

^def-abscissa

Шварц у виносці попереджає: криволінійну абсцису **точки** $P$ брати не можна, лише значення параметра $t$. Одна точка $P$ може бути образом кількох $t$ («кратні точки» шляху).

**Натуральна параметризація.** Якщо $s$ строго зростає, вона — гомеоморфізм $\mathbb R_1$ на інтервал $\mathbb R_2$ (теорема 37 гл. II). Тоді $s$ можна взяти за новий параметр: виходить еквівалентна параметризація, **натуральна**. Вона залежить від метрики $E$, а не лише від топології. Різні вибори $c$ і знаків дають еквівалентні натуральні параметризації.

Якщо $s$ не строго зростає, то на кожному інтервалі сталості $s$ шлях стоїть на місці — *варіація нуль ⇒ $M$ стала*. Тоді $M(t)=M_0(s(t))$ для деякої $M_0\colon\mathbb R_2\to E$, і $M_0$ 1-ліпшицева:
$$\big\|\overrightarrow{M_0(s'')-M_0(s')}\big\|\le|s''-s'|,\qquad\text{(IV, 9; 37}_3)$$
бо образ $[s',s'']$ — дуга довжини $|s''-s'|$. $M_0$ вже не еквівалентна $M$ ($s$ не ін'єктивна), але зберігає все «цікаве» в $M$. Шварц і її називає натуральною параметризацією (тест `test_arc_length_constant_where_path_stops`, `test_natural_parametrization_is_1_lipschitz`; Lean `Atlas.An0409.natural_param`, `Atlas.An0409.natural_param_unit_speed` — у mathlib це `naturalParameterization` з `HasUnitSpeedOn`).

![[an.04.09-arc-length.svg]]

**Міра довжин.** Зростаюча неперервна $s$ — невизначений інтеграл деякої міри $\ge0$ на $\mathbb R_1$ (теорема 88), у якій кожен $[t',t'']$ має міру $|s''-s'|$ — довжину дуги $M_{[t',t'']}$. Цю міру позначають $ds$ і називають **мірою довжин** на шляху (*arc-length measure*). Це міра на $\mathbb R_1$, а не на образі шляху. З (IV, 9; 20) і (IV, 9; 36): у скінченновимірному $E$ $ds$ — найменша абсолютна мажоранта $\overrightarrow{dM}$. За теоремою 54 Данфорда — Петтіса $\overrightarrow{dM}=\vec p\,ds$ з $\|\vec p\|=1$ $ds$-майже скрізь — «одиничний дотичний вектор» без жодної диференційовності.

Якщо $E$ локально компактний і зліченний на нескінченності, а $M$ $ds$-власне, то існує образ $M(ds)$ — міра $\ge0$ на $E$ з носієм у замиканні образу шляху. **Криволінійний інтеграл**
$$\int\vec f\,ds:=\int_{\mathbb R}\vec f(M(t))\,d(s(t))$$
за теоремою 60 є інтегралом $\vec f$ за образом $M(ds)$. Шварц у виносці радить писати $\int_{(M)}\vec f\,ds$, бо результат залежить від шляху $M$.

> [!thm] Теорема 88₂ · с. 705 · *A rectifiable path has measure zero*
> Образ спрямлюваного невласного шляху в $\mathbb R^n$ ($n\ge2$) має міру нуль відносно $dx=dx_1\otimes dx_2\otimes\dots\otimes dx_n$.
>
> *Спирається на:* [[#^def-abscissa|натуральна параметризація]] · [[an.04.08 Product of measures. Multiple integrals#^thm-73|тензорний добуток мір]]

^thm-88-2

> [!proof]- Доведення
> 1. **Натуральна параметризація:** образи $M$ і $M_0$ збігаються, тож працюємо з $M_0\colon\mathbb R_2\to\mathbb R^n$ (1-ліпшицева, (37₃)).
> 2. **Розбиття:** нехай $[a,b]\subset\mathbb R_2$ і $\Delta$ — розбиття з кроком $\le\eta$, $c'_i$ — середина $[c_i,c_{i+1}]$.
> 3. **Кубик:** довжина дуги не менша за хорду (1°), тож $\|M_0(t)-M_0(c'_i)\|\le(c_{i+1}-c_i)/2$ при $t\in[c_i,c_{i+1}]$. Отже, образ $M_0([c_i,c_{i+1}])$ лежить у кубі з центром $M_0(c'_i)$ і ребром $c_{i+1}-c_i$ — *норма — максимум модулів координат (будь-яка норма еквівалентна)*.
> 4. **Об'єм:** куб має об'єм $(c_{i+1}-c_i)^n\le\eta^{n-1}(c_{i+1}-c_i)$. Образ $[a,b]$ має зовнішню міру $\le\eta^{n-1}(b-a)$ — *сума по $i$*. Оскільки $\eta$ довільне, міра нуль.
> 5. **Зліченність:** $\mathbb R_2$ — зліченне об'єднання відрізків $[a,b]$, а зліченне об'єднання множин міри нуль має міру нуль. ∎ Тест `test_thm88_2_rectifiable_image_is_null`.

^proof-88-2

> [!verify] Крок 3 і норма
> Шварц пише «у кубі з центром $M(c'_i)$ зі сторонами довжини $c_{i+1}-c_i$, паралельними осям». Це точно для норми $\max|x_j|$. Для евклідової норми куб треба взяти з ребром $c_{i+1}-c_i$ (куля радіуса $r$ лежить у кубі з ребром $2r$) — те саме. Для довільної норми — з точністю до сталої еквівалентності, що на висновок не впливає. Звірте формулювання на с. 706.

^verify-88-2

**Зауваження (с. 706).** Для неспрямлюваних шляхів результат хибний: крива Пеано заповнює квадрат. Шварц відсилає до зауваження до наслідку 1 теореми 102₂ (§10).

![[an.04.09-thm88-2.svg]]

> [!verify] с. 694–706
> Звірте: заголовок «Функции ограниченной вариации и неопределенные интегралы»; означення локально обмеженої варіації; теорему 87 і (IV, 9; 23) ($|a,b[$ під інтегралом); (IV, 9; 24), (24₂); доведення (25)–(29) з $\Lambda=\int_a^bd\lambda$ і $\varepsilon/2\Lambda$; (30)–(34), «согласно теореме 32»; граничний перехід для $]a,b[$ (лема 1, теорема 36 Фату); наслідок і (IV, 9; 35); теорему 88, (IV, 9; 36), (37), позначення $\overrightarrow{dM}$ і «производной мерой»; доведення с. 698–701 ($M-L+\varepsilon x$, $\mu=\mu_\varepsilon+\lambda-\varepsilon\,dx$; «теорему 15», «стр. 488», «теорема 18», «теореме 54»); наслідок про ліпшицеві функції і «теоремы 53 Данфорда — Петтиса»; «Длина пути в метрическом пространстве» (с. 90; виноска про $t$, $u$); прямолінійний шлях; дужки про метричний простір; еквівалентні шляхи (виноска «стр. 352»); 1°, 2° і виноски 2–3; (IV, 9; 37₂) і посилання «(IV, 9; 6₃)» (?); найменшу функцію з 1°–2°; невласний шлях і виноску про $f_A$, $f|A$; криволінійну абсцису, виноску про кратні точки; натуральну параметризацію, (IV, 9; 37₃); міру довжин $ds$, образ $M(ds)$, криволінійний інтеграл і виноску $\int_{(M)}$; теорему 88₂, її доведення ($\eta^{n-1}(c_{i+1}-c_i)$) і зауваження про теорему 102₂.

^verify-p694

## Розбір (частина 3, с. 706–720)

Частина 3 повертає нас до класичного аналізу. Досі «невизначений інтеграл» означав функцію $M$ з $M(b)-M(a)=\int_a^bd\vec\mu$ — об'єкт теорії міри. Тепер беремо $d\vec\mu=\vec f\,dx$ і питаємо, коли $M'=\vec f$, тобто коли невизначений інтеграл є **первісною**. Відповідь — у точках неперервності $\vec f$ (теорема 89) і майже скрізь для довільної локально інтегровної $\vec f$ (теорема 90, Лебег). Далі на цій основі Шварц перебудовує формулу Тейлора з **інтегральним залишком** (теорема 91 і наслідки) і доводить інтегрування частинами — для $C^1$-функцій і, що цікавіше, для двох мір зі стрибками (теорема 92).

### Невизначений інтеграл і первісна (с. 706–711)

> [!thm] Теорема 89 · с. 706, (IV, 9; 38)–(38₂) · *An indefinite integral is differentiable at points of continuity*
> Нехай $\vec f$ — локально інтегровна за мірою Лебега $dx$ функція на інтервалі $\mathbb R_1$ зі значеннями в банаховому $\vec E$, і $F$ — її невизначений інтеграл за $dx$. Тоді в кожній точці $c$, де $\vec f$ неперервна (зліва, справа), $F$ має похідну (ліву, праву), що дорівнює $\vec f(c)$.
>
> *Спирається на:* [[#^def-indefinite|невизначений інтеграл]] · [[#^thm-81|теорема 81]] · [[an.04.01 Riemann integral on the line#^cor-norm|оцінка інтеграла]]

^thm-89

> [!proof]- Доведення
> 1. **Різницева частка як середнє:** для $h\ne0$ (у $\mathbb R_1$)
> $$\frac{\overrightarrow{F(c+h)-F(c)}}{h}-\vec f(c)=\frac1h\int_c^{c+h}\big(\vec f(x)-\vec f(c)\big)\,dx\qquad\text{(IV, 9; 38)}$$
> — *означення невизначеного інтеграла і $\int_c^{c+h}\vec f(c)\,dx=h\vec f(c)$; для $h<0$ — та сама формула через [[#^thm-81|співвідношення Шаля]]*.
> 2. **Оцінка:** норма правої частини
> $$\le\sup_{|x-c|\le|h|}\big\|\vec f(x)-\vec f(c)\big\|\qquad\text{(IV, 9; 38}_2)$$
> — *$\|\int\vec g\|\le\int\|\vec g\|$, а $\frac1{|h|}\int$ від сталої оцінки дає саму оцінку*.
> 3. **Границя:** якщо $\vec f$ неперервна в $c$, супремум $\to0$ при $h\to0$; для неперервності лише справа (зліва) — те саме при $h\downarrow0$ ($h\uparrow0$), і отримуємо праву (ліву) похідну. ∎ Тести `test_thm89_derivative_at_continuity_points`, `test_thm89_one_sided_at_jump`.

^proof-89

> [!thm] Наслідок 1 · с. 706–707 · *For continuous $f$, primitives = indefinite integrals*
> Якщо $\vec f$ неперервна на $\mathbb R_1$, то невизначені інтеграли $\vec f$ за $dx$ (зі значеннями в афінному $E$) і первісні $\vec f$ (функції з похідною $\vec f$) — це ті самі функції. Кожна функція класу $C^1$ на $\mathbb R_1$ — невизначений інтеграл своєї похідної за мірою Лебега $dx$.
>
> *Спирається на:* [[#^thm-89|теорема 89]] · [[#^thm-82|теорема 82]] · [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial|теорема 22 гл. III]]

^cor-89-1

> [!proof]- Доведення
> 1. **Невизначений інтеграл — первісна:** теорема 89 у кожній точці ($\vec f$ неперервна скрізь).
> 2. **Первісна — невизначений інтеграл:** дві первісні відрізняються сталою вектором з $\vec E$ — *теорема 22 гл. III з $m=0$: нульова похідна на інтервалі ⇒ стала*. Отже, довільна первісна = невизначений інтеграл + стала, і за [[#^thm-82|теоремою 82]] це теж невизначений інтеграл. ∎

^proof-cor-89-1

Шварц додає чотири зауваження. **1°.** Звідси головна формула інтегрального числення: для будь-якої первісної $F$ неперервної $\vec f$
$$\overrightarrow{F(b)-F(a)}=\int_a^b\vec f(x)\,dx.\qquad\text{(IV, 9; 38}_3)$$
**2°.** Функція двох змінних $\vec F(x,y)=\int_x^y\vec f(t)\,dt$ з неперервною $\vec f$ має повну похідну, у диференціалах
$$d\vec F=\vec f(y)\,dy-\vec f(x)\,dx,\qquad\text{(IV, 9; 39)}$$
бо за Шалем $\vec F(x,y)=\int_a^y\vec f-\int_a^x\vec f$ (IV, 9; 40) — сума функції лише від $y$ і функції лише від $x$ (тест `test_eq38_3_and_eq39`). **3°.** Диференційовна функція з не всюди неперервною похідною **не обов'язково** є невизначеним інтегралом своєї похідної — похідна може навіть не бути локально інтегровною за Лебегом. Класичний приклад (не Шварца): $F(x)=x^2\sin(1/x^2)$, $F(0)=0$. $F'$ існує скрізь, але $|F'(x)|\sim\frac2x|\cos(1/x^2)|$ і $\int_0^1|F'|=\infty$ (тест `test_remark3_derivative_not_integrable`). **4°.** Наслідок пов'язує два різні поняття. Первісна — це про **похідну**: для неперервної $\vec f\colon\Omega\to\mathcal L(\vec E;\vec F)$ на відкритому $\Omega\subset E$ шукають функцію з похідною $\vec f$ (і її може не бути — потрібні умови симетрії, §III). Невизначений інтеграл — це про **міру Радона**, і він має сенс для будь-якої міри $\vec\mu$ на прямій. На прямій для $\vec\mu=\vec f\,dx$ з неперервною $\vec f$ ці два поняття збігаються.

![[an.04.09-thm89.svg]]

> [!thm] Наслідок 2 · с. 708, (IV, 9; 40₂) · *Arc length of a $C^1$ path*
> Якщо $M$ — відображення класу $C^1$ інтервалу $\mathbb R_1$ в афінне нормоване $E$, то воно задає спрямлюваний шлях, і для кожного $|a,b|\subset\mathbb R_1$, $a\le b$:
> $$s(b)-s(a)=\int_{|a,b|}\big\|\overrightarrow{M'}(t)\big\|\,dt.\qquad\text{(IV, 9; 40}_2)$$
>
> *Спирається на:* [[#^cor-89-1|наслідок 1]] · [[#^thm-87|теорема 87]] · [[#^cor-87|наслідок теореми 87]] · [[#^def-abscissa|криволінійна абсциса]]

^cor-89-2

Доведення в один рядок: за наслідком 1 $M$ — невизначений інтеграл від $\overrightarrow{M'}(t)\,dt$, тому має локально обмежену варіацію (теорема 87) і задає спрямлюваний шлях, а за (IV, 9; 23) або (35) довжина $M_{|a,b|}$ (повна варіація) дорівнює $\int\|\overrightarrow{M'}\|\,dt$. Тест `test_cor2_arc_length_c1` порівнює цю формулу з довжиною вписаної ламаної.

> [!thm] Теорема 89₂ · с. 708–710, (IV, 9; 40₃)–(40₇) · *Tangent to a $C^1$ path; arc ~ chord*
> Якщо $M\colon\mathbb R_1\to E$ (афінне нормоване) класу $C^1$, то криволінійна абсциса $s$ теж класу $C^1$. У кожній точці $t_0$, де $\overrightarrow{M'}(t_0)\ne0$, шлях має дотичну з одиничним вектором $\overrightarrow{M'}(t_0)/\|\overrightarrow{M'}(t_0)\|$. В околі $t_0$ натуральна параметризація $M_0$ — функція класу $C^1$ від $s$ і
> $$\frac{\overrightarrow{M'}(t_0)}{\|\overrightarrow{M'}(t_0)\|}=\Big(\frac{\overrightarrow{dM_0}}{ds}\Big)_{s=s_0}.\qquad\text{(IV, 9; 40}_3)$$
> Крім того, якщо $t',t''\to t_0$, довжина дуги між $M(t')$ і $M(t'')$ еквівалентна довжині хорди.
>
> *Спирається на:* [[#^cor-89-2|наслідок 2]] · [[an.03.08 Implicit function theorem#^thm-inverse-function|теорема 29 гл. III]] · [[an.03.04 Chain rule#^thm-chain|похідна композиції]] · [[an.03.05 Mean value inequality#^cor-linear|наслідок 1 теореми 13 гл. III]]

^thm-89-2

> [!proof]- Доведення
> 1. **$s\in C^1$:** $s$ — невизначений інтеграл неперервної $t\mapsto\|\overrightarrow{M'}(t)\|$ — *наслідок 2* — отже, $s\in C^1$ і $s'=\|\overrightarrow{M'}\|$ — *наслідок 1*.
> 2. **Обернена функція:** якщо $s'(t_0)\ne0$, то за теоремою про обернену функцію (теорема 29 гл. III) в околі $t_0$ можна виразити $t$ як $C^1$-функцію $s$, і
> $$\Big(\frac{dt}{ds}\Big)_{s=s_0}=\frac1{(ds/dt)_{t=t_0}}=\frac1{\|\overrightarrow{M'}(t_0)\|}.\qquad\text{(IV, 9; 40}_4)$$
> 3. **Похідна $M_0$:** функція $M_0(s)=M(t(s))$ — визначена без жодних припущень про диференційовність (с. 704) — диференційовна поблизу $s(t_0)$ — *похідна композиції*:
> $$\Big(\frac{\overrightarrow{dM_0}}{ds}\Big)_{s=s_0}=\frac{\overrightarrow{dM}}{dt}\cdot\frac{dt}{ds}=\frac{\overrightarrow{M'}(t_0)}{\|\overrightarrow{M'}(t_0)\|}.\qquad\text{(IV, 9; 40}_5)$$
> 4. **Дотична:** дотична до шляху в $t_0$ — це границя (якщо існує) прямої через $M(t_0)$ і $M(t_0+\Delta t)$, $\Delta t\to0$. Якщо $\overrightarrow{M'}(t_0)\ne0$, то напрям $\overrightarrow{M(t_0+\Delta t)-M(t_0)}/\Delta t\to\overrightarrow{M'}(t_0)$, тож дотична існує і $\overrightarrow{M'}(t_0)$ — її вектор.
> 5. **Хорда й дуга:** нехай $t',t''\to t_0$, $s',s''\to s_0$. За формулою скінченних приростів (наслідок 1 теореми 13 гл. III)
> $$\overrightarrow{M_0(s'')-M_0(s')}=\overrightarrow{M_0'}(s_0)(s''-s')+\vec\omega\,|s''-s'|,\qquad\|\vec\omega\|\le\sup_{\theta\in[s',s'']}\big\|\overrightarrow{M_0'}(\theta)-\overrightarrow{M_0'}(s_0)\big\|.\qquad\text{(IV, 9; 40}_6)$$
> 6. **Оцінка:** оскільки $\|\overrightarrow{M_0'}(s_0)\|=1$,
> $$\Big|\big\|\overrightarrow{M_0(s'')-M_0(s')}\big\|-|s''-s'|\Big|\le\big\|\overrightarrow{M_0(s'')-M_0(s')}-\overrightarrow{M_0'}(s_0)(s''-s')\big\|\le\|\vec\omega\|\,|s''-s'|\qquad\text{(IV, 9; 40}_7)$$
> — *нерівність трикутника*. Неперервність $\overrightarrow{dM_0}/ds$ дає $\|\vec\omega\|\to0$, тобто $|\text{хорда}|/|\text{дуга}|\to1$. ∎ Тест `test_thm89_2_tangent_and_chord`.

^proof-89-2

> [!warning] Дотична до шляху ≠ дотична до образу
> Шварц наголошує: це дотична до **шляху** в значенні параметра $t_0$, а не до множини-образу в сенсі контингенції ([[an.03.03 Derivative of a map between affine spaces#^def-contingent|с. 218]]). Та сама точка $M(t_0)$ може бути образом інших $t\ne t_0$ — інших «гілок» кривої, що проходять через неї, і похідна в $t_0$ нічого не каже про дотичні до цих гілок. Вектор $\overrightarrow{dM_0}/ds$ має норму 1 і задає **напівдотичну** «у напрямку зростання $t$» — границю півпрямої з початком $M(t)$ через $M(t+\Delta t)$ при $\Delta t\downarrow0$. Умова $\overrightarrow{M'}(t_0)\ne0$ суттєва: у вістрі $(t^2,t^3)$ похідна в 0 нульова, і обидві напівдотичні дивляться в один бік (тест `test_thm89_2_cusp_no_tangent_direction_from_derivative`).

![[an.04.09-tangent.svg]]

Теорема 89 дає лише **достатню** умову диференційовності $F$. $F$ може мати похідну і в точках розриву $\vec f$; буває навіть, що локально інтегровна $\vec f$ розривна в усіх точках (як індикатор раціональних, [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31|с. 532]]). Проте майже скрізь $F'=\vec f$ все одно — це глибока теорема Лебега, яку Шварц бере без доведення.

> [!thm] Теорема 90 (Лебег) · с. 710 · *Lebesgue differentiation theorem*
> Якщо $\vec f$ — функція на інтервалі $\mathbb R_1$ зі значеннями в банаховому $\vec E$, локально інтегровна за мірою Лебега $dx$, то кожен невизначений інтеграл $F$ від $\vec f$ за $dx$ має похідну $\vec f(x)$ для $dx$-майже всіх $x$.
>
> *Спирається на:* [[#^thm-89|теорема 89]] (без доведення в Шварца)

^thm-90

Більшого очікувати не можна: $F$ не змінюється, якщо змінити $\vec f$ на множині міри нуль. У точці стрибку ступінчастої $f$ немає навіть похідної, а симетрична різницева частка дає середнє односторонніх значень (тест `test_thm90_lebesgue_differentiation`). У mathlib теорема 90 — `MeasureTheory.ae_tendsto_average` / `integral_hasDerivAt_of_tendsto_ae` (диференціювання Лебега, Vitali-покриття).

> [!thm] Наслідок 1 теореми 90 · с. 711 · *Bounded derivative vs Lipschitz*
> 1. Функція $F$ на $\mathbb R_1$ зі значеннями в афінному нормованому $E$, що має **всюди** похідну з нормою $\le k$, ліпшицева з константою $k$.
> 2. Функція $F$ на $\mathbb R_1$ зі значеннями в **скінченновимірному** $E$, ліпшицева з константою $k$, має $dx$-майже скрізь похідну з нормою $\le k$.
>
> *Спирається на:* [[an.03.05 Mean value inequality#^cor-lipschitz|наслідок 2 теореми 13 гл. III]] · [[#^thm-90|теорема 90]] · [[#^cor-88|наслідок теореми 88]]

^cor-90-1

Перша частина — нерівність скінченних приростів. Друга: за наслідком с. 701 ліпшицева $F$ — невизначений інтеграл від $\vec p$ з $\|\vec p\|\le k$, а за теоремою 90 $F'=\vec p$ майже скрізь. Шварц підкреслює, що ці дві частини **не обернені** одна до одної. $|x|$ 1-ліпшицева, але в нулі похідної немає — «всюди» не повернути. Функція Хевісайда (IV, 9; 5) має $dx$-майже скрізь похідну 0, але не ліпшицева і навіть не неперервна — «майже скрізь» не дає ліпшицевості (тест `test_cor1_thm90_lipschitz_counterexamples`).

> [!thm] Наслідок 2 теореми 90 · с. 711 · *A rectifiable path has a tangent $ds$-almost everywhere*
> Нехай $t\mapsto M(t)$ — спрямлюваний шлях у скінченновимірному афінному нормованому $E$, $ds$ — міра довжин, $s$ — криволінійна абсциса. Тоді шлях має дотичну $ds$-майже скрізь.
>
> *Спирається на:* [[#^def-abscissa|натуральна параметризація і міра довжин]] · [[#^thm-90|теорема 90]] · [[#^thm-89-2|теорема 89₂]]

^cor-90-2

Доведення: візьмемо натуральну параметризацію $s\mapsto M_0(s)$. На с. 705 ми бачили, що $\overrightarrow{dM_0}=\vec p\,ds$ з $\|\vec p\|=1$ $ds$-майже скрізь. За теоремою 90 $M_0$ має $ds$-майже скрізь похідну $\vec p$, а там, де похідна $\ne0$, є дотична (с. 709). Знову — дотична до шляху, а не до образу.

> [!gap] Яка міра в теоремі 90 у наслідку 2
> Теорему 90 сформульовано для міри Лебега $dx$. Шварц застосовує її до $M_0$ як функції натурального параметра $s$, тобто до міри Лебега $ds$ **на інтервалі $\mathbb R_2$ значень $s$** — ця міра і є $dx$ у змінній $s$. А «$ds$-майже скрізь» у формулюванні стосується міри довжин на $\mathbb R_1$ (параметр $t$). Перехід між ними: $s\colon\mathbb R_1\to\mathbb R_2$ переводить міру довжин у міру Лебега (за означенням $ds$), тож множина нульової міри Лебега в $\mathbb R_2$ має $ds$-нульовий прообраз. Шварц цей крок пропускає.

^gap-cor-90-2

### Послідовні первісні неперервної функції (с. 711–716)

Як інтегрування дає первісну, так **одне** інтегрування з ядром дає $m$-ту первісну — без $m$ послідовних інтегрувань.

> [!thm] Теорема 91 · с. 712, (IV, 9; 41) · *Cauchy's formula for repeated integration*
> Якщо $\vec f$ — неперервне відображення інтервалу $\mathbb R_1$ в банахів $\vec E$, то існує, і притому єдина, $m$-та первісна $\vec F_m$ відображення $\vec f$, яка обертається в нуль разом зі своїми похідними до $(m-1)$-го порядку включно в точці $x=c\in\mathbb R_1$. Вона задається інтегралом
> $$\vec F_m(x)=\int_c^x\frac{(x-\xi)^{m-1}}{(m-1)!}\vec f(\xi)\,d\xi.\qquad\text{(IV, 9; 41)}$$
>
> *Спирається на:* [[#^cor-89-1|наслідок 1 теореми 89]] · [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial|теорема 22 гл. III]] · [[an.04.08 Product of measures. Multiple integrals#^thm-77|теорема Фубіні]] · [[an.04.08 Product of measures. Multiple integrals#^thm-16|інший порядок інтегрування]]

^thm-91

Шварц у виносці попереджає: формула «вимагає великої уваги» — $\xi$ є змінною інтегрування, а $x$, яке **не** є змінною інтегрування, стоїть і в межі, і під знаком інтеграла.

> [!proof]- Доведення
> 1. **Єдиність:** різниця двох $m$-тих первісних має нульову $m$-ту похідну, тож це многочлен степеня $\le m-1$ — *теорема 22 гл. III*. Похідні до $(m-1)$-ї в $c$ у нього нульові, тож за формулою Тейлора для многочленів він тотожний нуль.
> 2. **База $m=1$:** $\vec F_1(x)=\int_c^x\vec f$ — первісна з $\vec F_1(c)=0$ — *наслідок 1 теореми 89*.
> 3. **Крок індукції:** нехай $\vec F_{m-1}(x)=\int_c^x\frac{(x-\xi)^{m-2}}{(m-2)!}\vec f(\xi)\,d\xi$ (IV, 9; 42) — первісна порядку $m-1$ з нулями похідних до порядку $m-2$ в $c$. Тоді шукана $\vec F_m$ — первісна від $\vec F_{m-1}$, що обертається в нуль у $c$:
> $$\vec F_m(x)=\int_c^x\vec F_{m-1}(t)\,dt=\int_c^xdt\int_c^t\frac{(t-\xi)^{m-2}}{(m-2)!}\vec f(\xi)\,d\xi.\qquad\text{(IV, 9; 43)}$$
> Її похідні до $(m-1)$-ї в $c$ — нуль: $\vec F_m(c)=0$, а $\vec F_m^{(k)}=\vec F_{m-1}^{(k-1)}$.
> 4. **Подвійний інтеграл:** при $x>c$ повторний інтеграл (43) дорівнює
> $$\iint_A\frac{(t-\xi)^{m-2}}{(m-2)!}\vec f(\xi)\,dt\,d\xi,\qquad A=\{(\xi,t):c\le\xi\le t\le x\}\qquad\text{(IV, 9; 44)}$$
> — *теорема Фубіні: підінтегральна функція неперервна на компакті $A$*. (Виноска Шварца: $\le$ можна замінити на $<$ — це змінює підінтегральну функцію лише на множині міри нуль.)
> 5. **Інший порядок:** інтегруючи спершу по $t$, потім по $\xi$ — *(IV, 8; 35)*:
> $$\vec F_m(x)=\int_c^x\vec f(\xi)\,d\xi\int_\xi^x\frac{(t-\xi)^{m-2}}{(m-2)!}\,dt,\qquad\text{(IV, 9; 45)}$$
> а внутрішній інтеграл дорівнює $(x-\xi)^{m-1}/(m-1)!$. Для $x<c$ міркування аналогічні. ∎ Тести `test_thm91_repeated_primitive`, `test_thm91_example_exp`; Lean `Atlas.An0409.thm91_two`.

^proof-91

![[an.04.09-repeated-primitive.svg]]

> [!thm] Наслідок 1 теореми 91 · с. 713–714, (IV, 9; 46) · *Primitive of order $m$ with prescribed initial data*
> Нехай $\vec f$ задовольняє умови теореми. Тоді на $\mathbb R_1$ існує, і притому єдина, первісна $F_m$ порядку $m$ для $\vec f$ зі значеннями в афінному просторі $E$ з приєднаним $\vec E$, похідні якої до $(m-1)$-го порядку включно набувають заданих значень $F_m(c),\vec F_m'(c),\dots,\vec F_m^{(m-1)}(c)$ у точці $c$:
> $$F_m(x)=F_m(c)+\frac{x-c}{1!}\vec F_m'(c)+\dots+\frac{(x-c)^{m-1}}{(m-1)!}\vec F_m^{(m-1)}(c)+\int_c^x\frac{(x-\xi)^{m-1}}{(m-1)!}\vec f(\xi)\,d\xi.\qquad\text{(IV, 9; 46)}$$
>
> *Спирається на:* [[#^thm-91|теорема 91]]

^cor-91-1

Доведення: функція (46) — сума первісної порядку $m$ з нульовими похідними в $c$ (теорема 91) і многочлена, похідні якого в $c$ задані; єдиність — як у теоремі. Шварц пише «похідні до $(m+1)$-го порядку» — очевидна описка, має бути $m-1$.

> [!verify] с. 714, (IV, 9; 46)
> У доведенні наслідку 1: «производные которой до $(m+1)$-го порядка в точке $c$ обращаются в нуль». За змістом має бути $(m-1)$. Звірте на скані — описка в оригіналі чи в нашому прочитанні.

^verify-46

> [!thm] Наслідок 2 (нова формула Тейлора) · с. 714–715, (IV, 9; 47)–(48) · *Taylor's formula with integral remainder*
> Нехай $f$ — функція на інтервалі $\mathbb R_1$ зі значеннями в афінному нормованому $F$, з неперервними похідними порядків $\le m+1$. Тоді
> $$f(x)=f(c)+\frac{x-c}{1!}\vec f'(c)+\dots+\frac{(x-c)^m}{m!}\vec f^{(m)}(c)+\int_c^x\frac{(x-\xi)^m}{m!}\vec f^{(m+1)}(\xi)\,d\xi,\qquad\text{(IV, 9; 47)}$$
> $$f(x+h)=f(x)+\frac h{1!}\vec f'(x)+\dots+\frac{h^m}{m!}\vec f^{(m)}(x)+h^{m+1}\int_0^1\frac{(1-t)^m}{m!}\vec f^{(m+1)}(x+th)\,dt.\qquad\text{(IV, 9; 48)}$$
>
> *Спирається на:* [[#^cor-91-1|наслідок 1]]

^cor-91-2

Перша формула — це (46) з заміною $\vec f,\vec F_m,m$ на $\vec f^{(m+1)},f,m+1$: $f$ — первісна порядку $m+1$ неперервної $\vec f^{(m+1)}$, і її похідні в $c$ відомі. Друга — заміна змінної $\xi=x+th$ або (47) на $[0,1]$ для $t\mapsto f(x+t\vec h)$. Шварц у виносці зауважує: простір не треба вважати повним, як у теоремі. Інтеграл тут існує, бо функція $f$ задана (він дорівнює різниці $f(x)$ і многочлена). Тести `test_cor2_taylor_integral_remainder`, `test_cor2_vector_valued`.

> [!thm] Наслідок 3 (нове загальне вираження формули Тейлора) · с. 715, (IV, 9; 49) · *Taylor's formula with integral remainder in several variables*
> Нехай $f$ — відображення класу $C^{m+1}$ відкритої множини $\Omega$ афінного нормованого $E$ в афінне нормоване $F$. Якщо відрізок $[x,x+\vec h]$ лежить в $\Omega$, то
> $$f(x+\vec h)=f(x)+\frac{\vec f'(x)}{1!}\vec h+\dots+\frac{\vec f^{(m)}(x)}{m!}\vec h^m+\int_0^1\frac{(1-t)^m}{m!}\big(\vec f^{(m+1)}(x+t\vec h)\,\vec h^{m+1}\big)\,dt.\qquad\text{(IV, 9; 49)}$$
>
> *Спирається на:* [[#^cor-91-2|наслідок 2]] · [[an.03.06 Higher-order derivatives#^thm-comp-cm|похідні композиції]]

^cor-91-3

> [!proof]- Доведення і порівняння з гл. III
> 1. **Зведення до прямої:** застосуємо (47) на $[0,1]$ до $g(t)=f(x+t\vec h)$. За теоремою про похідну композиції $g^{(k)}(t)=\vec f^{(k)}(x+t\vec h)\vec h^k$ — *лінійна заміна аргументу*. Підставляючи, маємо (49).
> 2. **Лагранж (дійсні значення):** за теоремою про середнє (IV, 1; 31) існує $\theta\in\,]0,1[$ з
> $$\int_0^1\frac{(1-t)^m}{m!}\big(\vec f^{(m+1)}(x+t\vec h)\vec h^{m+1}\big)dt=\frac{\vec f^{(m+1)}(x+\theta\vec h)\vec h^{m+1}}{(m+1)!}\qquad\text{(IV, 9; 50)}$$
> — *[[an.04.01 Riemann integral on the line#^cor-mean-value|теорема про середнє]], вага $(1-t)^m/m!\ge0$ з інтегралом $1/(m+1)!$*. Це формула Тейлора з залишком у формі Лагранжа [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange|(III, 7; 1₂)]].
> 3. **Оцінка (будь-які значення):** за (IV, 1; 24)
> $$\Big\|\int_0^1\dots\,dt\Big\|\le\|\vec h\|^{m+1}\,|||\vec f^{(m+1)}|||\int_0^1\frac{(1-t)^m}{m!}dt=|||\vec f^{(m+1)}|||\,\frac{\|\vec h\|^{m+1}}{(m+1)!}\qquad\text{(IV, 9; 51)}$$
> — супремум по відрізку; це [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound|нерівність Тейлора (III, 7; 2)]].
> 4. **Юнг (Пеано):** для $(m+1)$-лінійного неперервного $L\colon\vec E^{m+1}\to\vec F$, з огляду на $\int_0^1\frac{(1-t)^m}{m!}dt=\frac1{(m+1)!}$,
> $$\int_0^1\dots\,dt=\frac{L}{(m+1)!}\vec h^{m+1}+\int_0^1\frac{(1-t)^m}{m!}\big((\vec f^{(m+1)}(x+t\vec h)-L)\vec h^{m+1}\big)dt,\qquad\text{(IV, 9; 52)}$$
> де останній інтеграл не перевищує $\sup_{0\le t\le1}\|\vec f^{(m+1)}(x+t\vec h)-L\|\,\frac{\|\vec h\|^{m+1}}{(m+1)!}$ (IV, 9; 53). При $L=\vec f^{(m+1)}(x)$ це [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano|формула (III, 7; 9)]]. ∎ Тести `test_cor3_multivariate_taylor`, `test_eq50_lagrange_and_eq51_bound`.

^proof-cor-91-3

Отже, усі формули Тейлора гл. III — наслідки нової, і вона дає **явний вираз залишку**. Але платимо умовою: $f^{(m+1)}$ має бути неперервною в $\Omega$, тоді як у гл. III вони доведені за менш обмежувальних умов. Шварц нагадує, що ці слабші умови потрібні, наприклад, у доведенні [[an.03.05 Mean value inequality#^thm-limit-derivative|теореми 14 гл. III]]. Ще одна відмінність: форма Лагранжа (50) працює **лише для дійсних значень** — для $f(t)=(\cos t,\sin t)$, $h=2\pi$, $m=0$ залишок $f(2\pi)-f(0)=0$, а $f'(\theta h)h\ne0$ ні для якого $\theta$ (тест `test_eq50_fails_for_vector_values`). Інтегральна форма і оцінка (51) працюють завжди.

![[an.04.09-taylor.svg]]

### Формула інтегрування частинами (с. 716–720)

> [!thm] Теорема 92 · с. 716–717, (IV, 9; 54)–(55) · *Integration by parts*
> **1° (елементарний випадок).** Нехай $\vec u,\vec v$ — функції класу $C^1$ на відрізку $[a,b]$ ($a<b$, $a=b$ або $a>b$) зі значеннями в банахових $\vec E$ і $\vec F$, а $B$ — неперервне білінійне відображення $\vec E\times\vec F$ у банахів $\vec G$. Тоді
> $$\int_a^bB\big(\vec u(x),\vec v'(x)\big)dx=B\big(\vec u(b),\vec v(b)\big)-B\big(\vec u(a),\vec v(a)\big)-\int_a^bB\big(\vec u'(x),\vec v(x)\big)dx.\qquad\text{(IV, 9; 54)}$$
> **2° (загальний випадок).** Нехай $\vec\mu,\vec\nu$ — міри Радона на $[a,b]$ зі значеннями в банахових $\vec E$, $\vec F$, що мають бази $\ge0$, $B$ — як вище, $\vec M,\vec N$ — невизначені інтеграли $\vec\mu$ і $\vec\nu$. Якщо $\vec\mu$ і $\vec\nu$ **не мають спільних точкових мас**, то інтеграли $\int_a^bB(\vec M,d\vec\nu)$ і $\int_a^bB(d\vec\mu,\vec N)$ мають сенс і
> $$\int_a^bB(\vec M,d\vec\nu)=B\big(\vec M(b),\vec N(b)\big)-B\big(\vec M(a),\vec N(a)\big)-\int_a^bB(d\vec\mu,\vec N).\qquad\text{(IV, 9; 55)}$$
>
> *Спирається на:* [[an.03.04 Chain rule#^thm-bilinear-comp|теорема 12 гл. III]] · [[#^cor-89-1|(IV, 9; 38₃)]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54|теорема 53 Данфорда — Петтіса]] · [[an.04.05 Multiplying a measure by a function (densities)#^cor-51|наслідок теореми 51]] · [[an.04.08 Product of measures. Multiple integrals#^thm-79|теорема 79]] · [[an.04.08 Product of measures. Multiple integrals#^thm-77|теорема 77 Фубіні — Лебега]] · [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector|інтеграл за векторною мірою (IV, 5; 13)]]

^thm-92

**1°** випливає одразу: за теоремою 12 гл. III $\vec F=B(\vec u,\vec v)$ має похідну
$$\vec F'=B(\vec u',\vec v)+B(\vec u,\vec v'),\qquad\text{(IV, 9; 56)}$$
і (38₃), застосоване до $\vec F$, дає (54) (тест `test_thm92_by_parts_c1`). **2°** узагальнює 1°: при $d\vec\mu=\vec u'dx$, $d\vec\nu=\vec v'dx$ маємо $\vec M=\vec u$, $\vec N=\vec v$ (наслідок 1 теореми 89), обидві міри мають базу $dx\ge0$ і не мають точкових мас, тож (55) з урахуванням (IV, 5; 13) зводиться до (54).

> [!proof]- Доведення загального випадку
> 1. **Орієнтація:** оскільки $\int_a^b=-\int_b^a$, можна вважати $a<b$.
> 2. **Спільна база:** нехай $\mu_0,\nu_0\ge0$ — бази $\vec\mu$, $\vec\nu$. Міра $\lambda_0=\mu_0+\nu_0$ мажорує обидві, тож за теоремою 53 Данфорда — Петтіса $d\mu_0=p_0\,d\lambda_0$, $d\nu_0=q_0\,d\lambda_0$ з локально $\lambda_0$-інтегровними $p_0,q_0$. Оскільки $d\vec\mu=\vec p\,d\mu_0$, $d\vec\nu=\vec q\,d\nu_0$, за наслідком теореми 51
> $$d\vec\mu=(\vec pp_0)\,d\lambda_0=\vec f\,d\lambda_0,\qquad d\vec\nu=(\vec qq_0)\,d\lambda_0=\vec g\,d\lambda_0.\qquad\text{(IV, 9; 57)}$$
> 3. **Подвійний інтеграл по квадрату:** розглянемо
> $$\iint_{[a,b[\times[a,b[}B\big(\vec f(x),\vec g(y)\big)\,d\lambda_0(x)\,d\lambda_0(y).\qquad\text{(IV, 9; 58)}$$
> Він існує, бо $\vec f,\vec g$ $\lambda_0$-інтегровні на **компакті** $[a,b]$, і дорівнює
> $$B\Big(\int_a^b\vec f\,d\lambda_0,\int_a^b\vec g\,d\lambda_0\Big)=B\big(\vec M(b)-\vec M(a),\vec N(b)-\vec N(a)\big)\qquad\text{(IV, 9; 59)}$$
> — *теорема 79*.
> 4. **Розбиття квадрата (рис. 19):** $[a,b[\times[a,b[$ — об'єднання трьох диз'юнктних $\lambda_0\otimes\lambda_0$-вимірних множин: (1) $a\le y<x<b$; (2) $a\le x<y<b$; (3) діагональ $a\le x=y<b$.
> 5. **Трикутник 1:** за Фубіні — Лебегом (теорема 77)
> $$\iint_{(1)}=\int_{]a,b[}d\lambda_0(x)\int_a^xB\big(\vec f(x),\vec g(y)\big)\,d\lambda_0(y).\qquad\text{(IV, 9; 60)}$$
> Функція $\vec g$ $\lambda_0$-інтегровна на $[a,x[$, а $\vec g\mapsto B(\vec f(x),\vec g)$ — лінійне неперервне відображення $\vec F\to\vec G$, тож
> $$\int_a^xB\big(\vec f(x),\vec g(y)\big)\,d\lambda_0(y)=B\Big(\vec f(x),\int_a^x\vec g\,d\lambda_0\Big)=B\big(\vec f(x),\vec N(x)-\vec N(a)\big).\qquad\text{(IV, 9; 61)}$$
> При $x=a$ це нуль, тож $\int_{]a,b[}$ можна замінити на $\int_a^b$ і, з урахуванням (IV, 5; 13),
> $$\iint_{(1)}=\int_a^bB\big(\vec f(x),\vec N(x)-\vec N(a)\big)\,d\lambda_0(x)=\int_a^bB\big(d\vec\mu(x),\vec N(x)-\vec N(a)\big).\qquad\text{(IV, 9; 62)}$$
> 6. **Трикутник 2:** так само $\iint_{(2)}=\int_a^bB\big(\vec M(x)-\vec M(a),d\vec\nu(x)\big)$ (IV, 9; 63).
> 7. **Діагональ:** за Фубіні при фіксованому $x$ внутрішній інтеграл по множині $\{x\}$ нульовий, крім випадку, коли $\lambda_0$ має атом у $x$; тоді він дорівнює $B(\vec f(x),\vec g(x))\lambda_0(\{x\})$. Отже,
> $$\iint_{(3)}=\int_a^bB\big(\vec f(x),\vec g(x)\big)\lambda_0(\{x\})\,d\lambda_0(x).\qquad\text{(IV, 9; 64)}$$
> Маса $\vec\mu$ у точці $x$ дорівнює $\vec f(x)\lambda_0(\{x\})$, маса $\vec\nu$ — $\vec g(x)\lambda_0(\{x\})$. Відсутність спільних атомів означає: у кожному атомі $\lambda_0$ хоча б одна з $\vec f(x)$, $\vec g(x)$ нульова. Тому підінтегральна функція в (64) тотожно нуль, і $\iint_{(3)}=0$.
> 8. **Складання:** з (59), (62), (63)
> $$B\big(\vec M(b)-\vec M(a),\vec N(b)-\vec N(a)\big)=\int_a^bB\big(d\vec\mu(x),\vec N(x)-\vec N(a)\big)+\int_a^bB\big(\vec M(x)-\vec M(a),d\vec\nu(x)\big).\qquad\text{(IV, 9; 65)}$$
> 9. **Розкриття:** розкриваючи дужки й переставляючи інтеграл з лінійним неперервним відображенням, як у (61) (IV, 9; 66), і враховуючи $\int_a^bd\vec\mu=\vec M(b)-\vec M(a)$, $\int_a^bd\vec\nu=\vec N(b)-\vec N(a)$, після скорочення однакових членів маємо (55). ∎ Тест `test_thm92_by_parts_measures`.

^proof-92

Цей доказ — гарний приклад того, навіщо потрібна вся машинерія мір: формула інтегрування частинами зі стрибками — це просто **розбиття квадрата** на два трикутники й діагональ, а умова «немає спільних атомів» — рівно умова, що діагональ має нульову масу. Якщо спільний атом у $c$ є, діагональ дає додатковий доданок $B(\vec\mu(\{c\}),\vec\nu(\{c\}))$. Для $\mu=\nu=\delta_{(1/2)}$ на $[0,1]$ ліва частина (55) — $\int M\,d\nu=M(1/2)=0$ (неперервність зліва!), а права — $1-0=1$ (тест `test_thm92_common_atom_breaks_formula`). Це відповідає на відкрите питання вище: конвенція $[a,b[$ Шварца робить асиметрію між $\vec M$ і $\vec N$ видимою саме на діагоналі.

![[an.04.09-by-parts.svg]]

> [!verify] с. 706–720
> Звірте: заголовок «Неопределенный интеграл и первообразная»; теорему 89 (локальна інтегровність за Лебегом, «непрерывна (слева, справа)»), (IV, 9; 38), (38₂); наслідок 1 і «теорема 22 гл. III», «теорема 82»; зауваження 1°–4°, (38₃), (39), (40); 3° («не обязательно локально интегрируема»); 4° ($\Omega$, $\mathcal L(\vec E;\vec F)$); наслідок 2 і (40₂) з $|a,b|$; теорему 89₂, (40₃); доведення: «теоремы 29 гл. III», (40₄), (40₅); абзац про дотичну до образу і «стр. 218», виноску про контингенцію; напівдотичну; (40₆), (40₇) і «следствие 1 теоремы 13 гл. III»; «пример на стр. 532»; теорему 90 (банахів $\vec E$); наслідок 1 і зауваження ($|x|$, Хевісайд); наслідок 2 і доведення («на стр. 705», «на стр. 709»); теорему 91, (41) і виноску; (42)–(45), «(IV, 8; 35)», виноску про $\le$/$<$; наслідок 1, (46); наслідок 2, (47), (48) і виноску про повноту; наслідок 3, (49); (50) з «(IV, 1; 31)» і «(III, 7; 1₂)»; (51) з «(IV, 1; 24)» і «(III, 7; 2)»; (52), (53), «(III, 7; 9)», «теоремы 14 гл. III»; теорему 92, виноску про $a,b$, (54), (55); (56) з «теоремы 12 гл. III»; «(IV, 5; 13)»; (57) з «теоремы 53 Данфорда — Петтиса» і «следствия теоремы 51»; (58)–(59) з «теореме 79»; рис. 19; (60) з «теореме 77»; (61)–(66).

^verify-p706

## Розбір (частина 4, с. 720–741)

Остання частина параграфа — «класичне» інтегральне числення на прямій, переказане мовою мір. Спочатку **заміна змінної** — у звичайному вигляді з $\int_a^b$ і в «множинному» з $\int_{[a,b]}$. Друга форма потім узагальниться на кратні інтеграли (§10). Далі **невласні інтеграли**. Шварц чітко розводить два поняття. *Абсолютно* збіжний невласний інтеграл — це просто інтеграл Лебега (теорема 97), тут нічого нового. *Умовно* збіжний — нове поняття, і для нього потрібен окремий символ $\int_{[a,\to b[}$. Головні інструменти тут — інтегрування частинами (критерій Абеля) і заміна змінної. Нарешті, **головне значення Коші** — ще слабше поняття збіжності, і **формула Сохоцького — Племеля** (теорема 101), з якої виростає теорія розподілів.

### Заміна змінної в простому інтегралі (с. 720–724)

> [!thm] Теорема 93 · с. 720–721, (IV, 9; 67) · *Change of variable*
> Нехай $t\mapsto x=\xi(t)$ — функція класу $C^1$ на відрізку $[\alpha,\beta]$ ($\alpha,\beta$ — будь-які числа, $\alpha\gtrless\beta$), $\xi(\alpha)=a$, $\xi(\beta)=b$, і $\vec f$ — неперервна функція зі значеннями в банаховому $\vec F$. Тоді
> $$\int_a^b\vec f(x)\,dx=\int_\alpha^\beta\vec f(\xi(t))\,\xi'(t)\,dt.\qquad\text{(IV, 9; 67)}$$
>
> *Спирається на:* [[#^thm-89|теорема 89]] · [[#^cor-89-1|(IV, 9; 38₃)]] · [[an.03.04 Chain rule#^thm-chain|похідна композиції]]

^thm-93

> [!proof]- Доведення
> 1. **Первісна:** $\vec\Phi(u)=\int_a^u\vec f(x)\,dx$ (IV, 9; 68) — класу $C^1$ і первісна $\vec f$ — *теорема 89, $\vec f$ неперервна*. $\vec\Phi(a)=0$, $\vec\Phi(b)$ — ліва частина (67).
> 2. **Композиція:** $\vec\Psi(s)=\vec\Phi(\xi(s))$ — класу $C^1$, $\vec\Psi(\alpha)=\vec\Phi(a)=0$ і
> $$\vec\Psi'(s)=\vec\Phi'(\xi(s))\,\xi'(s)=\vec f(\xi(s))\,\xi'(s)\qquad\text{(IV, 9; 69)}$$
> — *похідна композиції*.
> 3. **Відновлення:** $\vec\Psi(s)=\int_\alpha^s\vec f(\xi(t))\xi'(t)\,dt$ (IV, 9; 70) — *(38₃): $C^1$-функція — інтеграл своєї похідної*.
> 4. **$s=\beta$:** $\vec\Psi(\beta)=\vec\Phi(b)$ — ліва частина (67) дорівнює правій. ∎ Тест `test_thm93_change_of_variable` (немонотонні кубічні $\xi$, векторна $\vec f$); Lean `Atlas.An0409.change_of_var`.

^proof-93

> [!gap] Де має бути визначена $\vec f$
> Шварц бере $\vec f$ неперервною «на інтервалі $[a,b]$». Але $\xi$ не зобов'язана бути монотонною і може виходити за $[a,b]$. Тоді права частина (67) використовує значення $\vec f$ поза $[a,b]$, і доведення теж: $\vec\Phi(\xi(s))$ потребує $\vec\Phi$ на всьому $\xi([\alpha,\beta])$. Правильна умова: $\vec f$ неперервна на **відрізку $\xi([\alpha,\beta])$** — він містить $[a,b]$ за теоремою про проміжне значення ([[an.02.09 Connected spaces#^cor-ivp|§02.09]]). Приклад: $\xi(t)=\sin t$ на $[0,\pi]$ — $a=b=0$, а $\xi$ пробігає $[0,1]$ (тест `test_thm93_needs_f_on_whole_image`). У mathlib (`intervalIntegral.integral_comp_mul_deriv`) $g$ просто неперервна на всій $\mathbb R$.

^gap-93

![[an.04.09-change-of-var.svg]]

Ця формула не переноситься на кратні інтеграли: вона спирається на орієнтований символ $\int_a^b$, якого в $\mathbb R^n$ немає. Узагальнюється інша форма. Нехай $I$ — відрізок з кінцями $a,b$, $J$ — з кінцями $\alpha,\beta$. Якщо $\xi$ **монотонна** на $J$, то
$$\int_I\vec f(x)\,dx=\int_J\vec f(\xi(t))\,|\xi'(t)|\,dt.\qquad\text{(IV, 9; 71)}$$
Справді, $\int_I=\varepsilon\int_a^b$ і $\int_J=\varepsilon'\int_\alpha^\beta$, де $\varepsilon,\varepsilon'=\pm1$. Для зростаючої $\xi$ $\varepsilon=\varepsilon'$ і $|\xi'|=\xi'$. Для спадної $\varepsilon=-\varepsilon'$ і $|\xi'|=-\xi'$ (тест `test_eq71_monotone_abs_derivative`).

> [!thm] Теорема 94 · с. 722–723, (IV, 9; 72) · *Change of variable for open sets*
> Нехай $\mathcal O$, $\Omega$ — відкриті множини в $\mathbb R$, $\xi$ — гомеоморфізм $\Omega$ на $\mathcal O$, який разом з оберненим належить класу $C^1$, $\vec f$ — неперервна на $\mathcal O$ функція з компактним носієм зі значеннями в банаховому $\vec F$. Тоді
> $$\int_{\mathcal O}\vec f(x)\,dx=\int_\Omega\vec f(\xi(t))\,|\xi'(t)|\,dt.\qquad\text{(IV, 9; 72)}$$
>
> *Спирається на:* [[#^thm-93|(IV, 9; 71)]] · [[an.04.02 Radon measures on a locally compact space#^thm-partition|розбиття одиниці]] · [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse|теорема 37 гл. II]]

^thm-94

> [!proof]- Доведення
> 1. **Скінченне покриття:** кожна точка носія $\vec f$ — центр відкритого інтервалу, замикання якого лежить в $\mathcal O$ — *$\mathcal O$ відкрита*. Носій компактний, тож вистачає скінченного числа $]a_i,b_i[$, $i\in I$.
> 2. **Розбиття одиниці:** нехай $(\gamma_i)$ — розбиття одиниці, підпорядковане цьому покриттю — *теорема 11*. Тоді
> $$\int_{\mathcal O}\vec f\,dx=\sum_{i\in I}\int_{[a_i,b_i]}\gamma_i\vec f\,dx.\qquad\text{(IV, 9; 73)}$$
> 3. **Монотонність на шматку:** $\xi^{-1}$ — гомеоморфізм інтервалу $]a_i,b_i[$ на його образ, отже, $\xi^{-1}$ і $\xi$ строго монотонні там — *теорема 37 гл. II* (виноска Шварца: інакше знайшлися б $u<v<w$ з $\xi^{-1}(v)$ вище або нижче обох сусідів, і $\xi^{-1}$ набувала б деяких значень двічі, що суперечить бієктивності).
> 4. **Формула (71) на шматку:** з $a_i=\xi(\alpha_i)$, $b_i=\xi(\beta_i)$
> $$\int_{[a_i,b_i]}\gamma_i\vec f\,dx=\int_{[\alpha_i,\beta_i]}\gamma_i(\xi(t))\vec f(\xi(t))\,|\xi'(t)|\,dt.\qquad\text{(IV, 9; 74)}$$
> 5. **Підсумовування:** складаючи (74) і використовуючи $\sum\gamma_i\circ\xi=1$ на носії $\vec f\circ\xi$, дістаємо (72) (IV, 9; 75). ∎ Тест `test_thm94_pushforward_of_abs_derivative_is_lebesgue` ($\xi=\exp\colon\mathbb R\to]0,+\infty[$).

^proof-94

> [!thm] Наслідки 1–2 · с. 723–724 · *The image of $|\xi'|dt$ is $dx$*
> 1. В умовах теореми 94 образ міри $|\xi'(t)|\,dt$ на $\Omega$ при відображенні $\xi\colon\Omega\to\mathcal O$ — міра Лебега $dx$ на $\mathcal O$.
> 2. Довільна $\vec f$ на $\mathcal O$ інтегровна відносно $dx$ ⇔ $t\mapsto\vec f(\xi(t))\,|\xi'(t)|$ інтегровна відносно $dt$; тоді (72) правильна.
>
> *Спирається на:* [[#^thm-94|теорема 94]] · [[an.04.06 Image (push-forward) of a measure#^def-image|образ міри]] · [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]

^cor-94

Перший наслідок — це (72) для скалярних неперервних $f$ з компактним носієм, тобто означення образу міри. Другий: за теоремою 60 $\vec f$ інтегровна відносно $dx=\xi(|\xi'|dt)$ ⇔ $\vec f\circ\xi$ інтегровна відносно $|\xi'|dt$, а за теоремою 51 це те саме, що інтегровність $(\vec f\circ\xi)|\xi'|$ відносно $dt$ (тест `test_cor94_2_integrability_transfers`).

### Невласні інтеграли (с. 724–728)

Нехай $[a,b[$, $a<b$ — інтервал без правого кінця, $\vec\mu$ — міра Радона на ньому зі значеннями в банаховому $\vec E$ і базою $\ge0$.

> [!def] Невласний інтеграл · с. 724–725 · *Improper integral*
> **Невласний інтеграл** $\int_{[a,\to b[}d\vec\mu$ **збігається**, якщо $\int_{[a,b'[}d\vec\mu$ має сенс для кожного $b'\in[a,b[$ і існує границя в $\vec E$ при $b'\to b$. Рівносильно: кожен невизначений інтеграл $\vec M$ міри $\vec\mu$ має границю $\vec M(b')$ при $b'\to b$. Для локально $\lambda$-інтегровної $\vec f$ ($\lambda\ge0$) $\int_{[a,\to b[}\vec f\,d\lambda$ збігається, якщо збігається $\int_{[a,\to b[}d\vec\mu$ для $\vec\mu=\vec f\lambda$. Він збігається **абсолютно** (нормально), якщо збігається $\int_{[a,\to b[}\|\vec f\|\,d\lambda$. Аналогічно $\int_{]a\leftarrow,b]}$. Інтеграл $\int_{]a\leftarrow,\to b[}$ збігається, якщо $\int_{[a',b'[}$ має границю, коли $a'\to a$ і $b'\to b$ **незалежно**. Тоді для будь-якого $c\in]a,b[$ обидва $\int_{[c,\to b[}$ і $\int_{]a\leftarrow,c]}$ мають сенс. Кінці можуть бути $\pm\infty$; інші позначення — $\int_a^{\to b}$, $\int_{a\leftarrow}^b$.
>
> *Спирається на:* [[#^def-indefinite|невизначений інтеграл]] · [[#^def-symbol|символ $\int_a^b$]]

^def-improper

Стрілка в позначенні — принципова. Вираз $\int_{[a,b[}$ означає інтеграл від інтегровної на $[a,b[$ функції, а невласний інтеграл таким може й не бути.

> [!thm] Теорема 97 · с. 725–727 · *Absolute convergence = Lebesgue integrability*
> Нехай $\lambda\ge0$ — міра Радона на $[a,b[$, а $\vec f$ — функція зі значеннями в банаховому $\vec F$, $\lambda$-інтегровна на кожному $[a,b'[$, $b'\in[a,b[$. Тоді рівносильні:
> 1. $\int_{[a,\to b[}\vec f\,d\lambda$ збігається абсолютно;
> 2. $\int_{[a,b'[}\|\vec f\|\,d\lambda$ обмежений як функція $b'$;
> 3. $\vec f$ $\lambda$-інтегровна на $[a,b[$.
>
> І тоді $\int_{[a,\to b[}\vec f\,d\lambda$ збігається і дорівнює $\int_{[a,b[}\vec f\,d\lambda$.
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36 (Фату)]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35 (Лебег)]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable|вимірність]]

^thm-97

> [!proof]- Доведення
> Нехай $\varphi_b$ — індикатор $[a,b[$.
> 1. **1 ⇔ 2:** $b'\mapsto\int_{[a,b'[}\|\vec f\|\,d\lambda$ зростає, тож має границю при $b'\to b$ ⇔ обмежена — *монотонна функція*.
> 2. **2 ⇔ 3:** локально інтегровна $\vec f$ вимірна — *примітка на с. 592*. Тому $\vec f$ інтегровна ⇔ $\int^*\|\vec f\|\varphi_b\,d\lambda<+\infty$. За теоремою Фату це границя $\int^*\|\vec f\|\varphi_{b'}\,d\lambda=\int_{[a,b'[}\|\vec f\|\,d\lambda$ — *теорема 36: $\|\vec f\|\varphi_{b'}\uparrow\|\vec f\|\varphi_b$*.
> 3. **Значення:** при $b'\to b$ $\vec f\varphi_{b'}\to\vec f\varphi_b$ просто, і $\|\vec f\varphi_{b'}\|\le\|\vec f\|$ — інтегровна мажоранта. Тоді $\int_{[a,b'[}\vec f\,d\lambda\to\int_{[a,b[}\vec f\,d\lambda$ — *теорема 35 Лебега*. ∎ Тести `test_thm97_absolute_convergence_equals_lebesgue`, `test_thm97_counterexample_sinc_not_lebesgue`.

^proof-97

Шварц робить звідси методологічний висновок. Інтегровність за Лебегом — це рівно абсолютно збіжний невласний інтеграл Рімана, тож поняття «абсолютно збіжного невласного інтеграла» нічого нового не дає. Новими є лише **умовно збіжні** інтеграли: збіжні, але не абсолютно. Вони — **не** інтеграли від інтегровних функцій, і запис $\int_{[a,b[}$ для них не має сенсу. Класичний приклад — у виносці: усі пишуть $\int_0^{+\infty}\frac{\sin x}x\,dx=\frac\pi2$, хоча $\frac{\sin x}x$ не інтегровна на $[0,+\infty[$. Треба писати $\int_0^{\to+\infty}$.

![[an.04.09-improper.svg]]

> [!thm] Наслідки 1–2 теореми 97 · с. 727–728, (IV, 9; 76) · *Powers $1/|x|^\alpha$*
> 1. На обмеженому $[a,b]\ni0$ функція $1/|x|^\alpha$ інтегровна за Лебегом ⇔ $\alpha<1$. На $[a,+\infty[$ або $]-\infty,a]$, що не містять 0, — ⇔ $\alpha>1$.
> 2. Для комплексного $\alpha$ і $x>0$ покладемо $1/x^\alpha=e^{-\alpha\ln x}$. Тоді $1/x^\alpha$ інтегровна на $]0,a]$ ($a>0$) ⇔ $\operatorname{Re}\alpha<1$, на $[a,+\infty[$ ⇔ $\operatorname{Re}\alpha>1$. Невласні інтеграли $\int_{]0\leftarrow,a]}$ і $\int_{[a,\to+\infty[}$ від $dx/x^\alpha$ збігаються **лише абсолютно**.
>
> *Спирається на:* [[#^thm-97|теорема 97]] · [[#^thm-89|теорема 89]]

^cor-97

> [!proof]- Доведення
> 1. **Первісна:** у $\complement\{0\}$ функція $1/|x|^\alpha$ неперервна, отже локально інтегровна. Її первісна — $\frac{\varepsilon}{1-\alpha}\frac1{|x|^{\alpha-1}}$ ($\alpha\ne1$; $\varepsilon=\pm1$ — знак $x$) або $\varepsilon\ln|x|$ ($\alpha=1$). Для $0<c<d<+\infty$
> $$\int_{[c,d]}\frac{dx}{|x|^\alpha}=\begin{cases}\dfrac1{1-\alpha}\Big(\dfrac1{d^{\alpha-1}}-\dfrac1{c^{\alpha-1}}\Big),&\alpha\ne1,\\[2mm]\ln d-\ln c,&\alpha=1.\end{cases}\qquad\text{(IV, 9; 76)}$$
> 2. **Біля нуля:** $1/x^\alpha\ge0$, тож інтегровна на $]0,b]$ ⇔ збігається $\int_{]0\leftarrow,b]}$ — *теорема 97*. Це рівносильно існуванню скінченної границі первісної при $x\to0+$, тобто $\alpha<1$. Тоді $\int_{]0,b]}dx/x^\alpha=\frac1{1-\alpha}b^{1-\alpha}$. Те саме на $[a,0]$, а на $[a,b]$ — якщо на обох половинах.
> 3. **На нескінченності:** так само $\int_{[a,+\infty[}dx/x^\alpha$ існує ⇔ $\alpha>1$ і дорівнює $\frac1{\alpha-1}a^{1-\alpha}$.
> 4. **Комплексне $\alpha$:** $|1/x^\alpha|=1/x^{\operatorname{Re}\alpha}$, а $1/x^\alpha$ неперервна, отже вимірна — інтегровність зводиться до п. 1. Для збіжності — та сама первісна: з (76) границя $x^{1-\alpha}$ при $x\to0+$ (чи $+\infty$) існує лише при $\operatorname{Re}\alpha<1$ (чи $>1$). При $\operatorname{Re}\alpha=1$, $\alpha\ne1$ вираз $x^{1-\alpha}=e^{-i\operatorname{Im}\alpha\cdot\ln x}$ обертається по колу й границі не має. ∎ Тести `test_eq76_power_integral`, `test_cor97_1_power_integrability`, `test_cor97_2_complex_exponent_no_conditional_convergence`; Lean `Atlas.An0409.cor97_1_zero`, `Atlas.An0409.cor97_1_infty`, `Atlas.An0409.eq76_infty`, `Atlas.An0409.cor97_2`.

^proof-cor-97

> [!verify] с. 721–728
> Звірте: виноску на с. 721 («$\alpha,\beta,a,b$ — произвольные числа»); (68)–(70), зокрема нижню межу в (70) — на скані вона схожа на «$a$», за змістом має бути $\alpha$; (71) і міркування з $\varepsilon=\pm1$; теорему 94 і (72)–(75), виноску про строгу монотонність $\xi^{-1}$; наслідки 1–2 і посилання на теореми 60 і 51; означення невласного інтеграла, позначення $\int_{[a,\to b[}$, $\int_{]a\leftarrow,b]}$, «абсолютно или нормально сходится»; формулювання теореми 97, коментар про умовну збіжність, виноску з $\sin x/x$; доведення (1°–3°, $\varphi_b$, теореми 35 і 36); наслідки 1–2 і (76).

^verify-p720

### Інтегрування частинами і заміна змінної в невласних інтегралах (с. 728–735)

> [!thm] Теорема 98 · с. 728–729, (IV, 9; 77)–(78) · *Integration by parts for improper integrals*
> **1° (елементарний випадок).** Нехай $\vec u,\vec v$ — функції класу $C^1$ на $[a,b[$ зі значеннями в банахових $\vec E$, $\vec F$, $B$ — неперервне білінійне відображення $\vec E\times\vec F\to\vec G$. Якщо $B(\vec u(x),\vec v(x))$ має границю при $x\to b$, то $\int_a^{\to b}B(\vec u,\vec v')\,dx$ існує ⇔ існує $\int_a^{\to b}B(\vec u',\vec v)\,dx$, і
> $$\int_a^{\to b}B(\vec u,\vec v')\,dx=\lim_{b'\to b}B\big(\vec u(b'),\vec v(b')\big)-B\big(\vec u(a),\vec v(a)\big)-\int_a^{\to b}B(\vec u',\vec v)\,dx.\qquad\text{(IV, 9; 77)}$$
> **2° (загальний випадок).** Для мір $\vec\mu,\vec\nu$ на $[a,b[$ з базами $\ge0$ без спільних точкових мас і невизначених інтегралів $\vec M,\vec N$: якщо $B(\vec M(x),\vec N(x))$ має границю при $x\to b$, то
> $$\int_a^{\to b}B(\vec M,d\vec\nu)=\lim_{b'\to b}B\big(\vec M(b'),\vec N(b')\big)-B\big(\vec M(a),\vec N(a)\big)-\int_a^{\to b}B(d\vec\mu,\vec N),\qquad\text{(IV, 9; 78)}$$
> і один інтеграл існує ⇔ існує інший.
>
> *Спирається на:* [[#^thm-92|теорема 92]] · [[#^def-improper|невласний інтеграл]]

^thm-98

Доведення — одразу: формула (54)/(55) для $[a,b']$ і граничний перехід $b'\to b$. Виноска: «друга формула про середнє», якою часто користуються в застосуваннях, — частковий випадок (78). Тест `test_thm98_by_parts_improper`: $\int_1^{\to\infty}\frac{\sin x}x=\cos1-\int_1^\infty\frac{\cos x}{x^2}$, і другий інтеграл уже абсолютно збіжний.

> [!thm] Наслідок (критерій Абеля для напівзбіжних інтегралів) · с. 729–731, (IV, 9; 79) · *Abel's test*
> Нехай $\vec u,\vec v$ — функції на $[a,b[$, $-\infty<a<b\le+\infty$, зі значеннями в банахових $\vec E$, $\vec F$, $B\colon\vec E\times\vec F\to\vec G$ — неперервне білінійне. Нехай
> 1. $\vec u$ має обмежену варіацію на $[a,b[$ і $\vec u(x)\to0$ при $x\to b$;
> 2. $\vec v$ локально $dx$-інтегровна і має обмежені невизначені інтеграли: $\vec\sigma_{c,d}=\int_{[c,d]}\vec v\,dx$ обмежені за нормою незалежно від $c,d$.
>
> Тоді, якщо $\vec E$ скінченновимірний, $\int_{[a,\to b[}B(\vec u,\vec v)\,dx$ має сенс, і
> $$\Big\|\int_{[c,\to b[}B(\vec u,\vec v)\,dx\Big\|\le\|B\|\,U(c)\,V(c),\quad a\le c<b,\qquad\text{(IV, 9; 79)}$$
> де $U(c)$ — повна варіація $\vec u$ на $]c,b[$, $V(c)=\sup_{d\in[c,b[}\|\vec\sigma_{c,d}\|$.
>
> *Спирається на:* [[#^thm-98|теорема 98]] · [[#^thm-88|теорема 88]] · [[#^thm-87|теорема 87]]

^cor-98

> [!proof]- Доведення (для $\vec E=\vec F=\vec G=\mathbb C$, $B$ — множення)
> 1. **Міра з $u$:** $u=:M$ має обмежену варіацію, тож $dM=\mu$ — міра Радона на $[a,b[$ скінченної норми, $U(c)=\int_{[c,b[}d|\mu|$ — *теорема 88; тут потрібна скінченновимірність $\vec E$*.
> 2. **Міра з $v$:** $\nu=v\,dx$, $N(x)=\int_c^xv(t)\,dt$, $N(c)=0$. $N$ неперервна й обмежена, $V(c)=\sup_{c\le x<b}|N(x)|$.
> 3. **Частинами:** у $\nu$ немає атомів, тож спільних атомів з $\mu$ немає — *теорема 98*: $\int_{[a,\to b[}M\,dN$ має сенс ⇔ має сенс $\int_{[a,\to b[}N\,dM$, і
> $$\int_{[a,\to b[}M\,dN=\big(\lim_{x\to b}M(x)N(x)\big)-M(a)N(a)-\int_{[a,\to b[}N\,dM.\qquad\text{(IV, 9; 81)}$$
> 4. **Границі:** $M(x)\to0$, $N$ обмежена ⇒ $MN\to0$. Інтеграл $\int N\,dM$ збігається **абсолютно**: $\mu$ має скінченну норму, $N$ обмежена. Отже, лівий інтеграл збігається, хоч і не обов'язково абсолютно.
> 5. **Оцінка:** замінивши $a$ на $c$ і врахувавши $N(c)=0$,
> $$\int_{[c,\to b[}uv\,dx=-\int_{[c,b[}N\,d\mu\ \Rightarrow\ \Big|\int_{[c,\to b[}uv\,dx\Big|\le\int_{[c,b[}|N|\,d|\mu|\le V(c)\,U(c).\qquad\text{(IV, 9; 81₂)}$$
> ∎ Тест `test_abel_bound_eq84`.

^proof-cor-98

> [!gap] Скінченновимірність $\vec E$
> Шварц пояснює у виносці, навіщо вона: через теорему 88 треба отримати, що $\vec u$ — невизначений інтеграл деякої міри з базою $\ge0$, а в нескінченновимірному просторі BV-функція такою може не бути (контрприклад у $\ell^2$ — у таблиці частини 1). Якщо це відомо заздалегідь (наприклад, $\vec u\in C^1$ — наслідок 1 теореми 89), обмеження не потрібне. У випадку $u=M\in C^1$ (81) стає
> $$\int_{[a,\to b[}uv\,dx=\big(\lim MN\big)-M(a)N(a)-\int_{[a,b[}M'N\,dx,\qquad\Big|\int_{[c,\to b[}uv\,dx\Big|\le V(c)\int_{[c,b[}|M'|\,dx=U(c)V(c).\qquad(81_3)$$
> На скані в обох формулах (81₃) під інтегралом стоїть $M'(x)v(x)$ (і «$M'vx$»). За змістом має бути $M'(x)N(x)$ — інакше оцінка через $V(c)=\sup|N|$ не мала б сенсу.

^gap-cor-98

**Зауваження (с. 732).** Тепер видно те, що не було очевидним для рядів: **теореми Абеля — це формула інтегрування частинами**. Теорема Абеля для рядів ([[an.02.14 Series in normed spaces#^thm-abel|теорема 63 гл. II]]) — частковий випадок інтегральної. Для послідовностей $\vec u_n$, $\vec v_n$ покладемо
$$\vec u(x)=\vec u_n,\quad\vec v(x)=\vec v_n\quad\text{при }n\le x<n+1.\qquad\text{(IV, 9; 82)}$$
Послідовність $(\vec u_n)$ має обмежену варіацію ⇔ функція $\vec u$ має. Часткові суми $\vec\sigma_{m,n}$ обмежені ⇔ обмежені $\int_{[c,d]}\vec v\,dx$. Тоді теорема 63 гл. II і оцінка (II, 14; 31) випливають з (79) при $c=m+1$ (тест `test_abel_series_as_step_functions`).

**Приклади застосування критерію Абеля.** Нехай $u$ — комплексна функція на $[a,+\infty[$ з обмеженою варіацією, $u\to0$ на нескінченності. Тоді для дійсного $\lambda\ne0$ збігається
$$\int_{[a,\to+\infty[}e^{i\lambda x}u(x)\,dx,\qquad\Big\|\int_{[c,\to+\infty[}e^{i\lambda x}u\,dx\Big\|\le U(c)\frac2{|\lambda|}.\qquad\text{(IV, 9; 83)–(84)}$$
Справді, $v=e^{i\lambda x}$ має $\sigma_{c,d}=\frac{e^{i\lambda d}-e^{i\lambda c}}{i\lambda}$, $|\sigma_{c,d}|\le2/|\lambda|$. При $\lambda=0$ результат хибний. Так само — для $\int\cos\lambda x\,u\,dx$ і $\int\sin\lambda x\,u\,dx$ (85); останній має сенс і при $\lambda=0$. Виноска 2 дає ще одне доведення для дійсної спадної $u\ge0$. Блоки $\int_{[n\pi/\lambda,(n+1)\pi/\lambda]}u\sin\lambda x\,dx$ мають знак $(-1)^n$ і спадають за модулем ($u(x+\pi/\lambda)\le u(x)$), тож це загальний член знакозмінного ряду Лейбніца (тест `test_abel_alternating_blocks_footnote2`). Якщо $u$ не інтегровна на $[a,+\infty[$, усі три інтеграли **напівзбіжні**.

![[an.04.09-abel.svg]]

Особливий інтерес мають інтеграли
$$\int_{[0,\to+\infty[}\frac{e^{i\lambda x}}{x^\alpha}dx,\quad\int_{[0,\to+\infty[}\frac{\cos\lambda x}{x^\alpha}dx,\quad\int_{[0,\to+\infty[}\frac{\sin\lambda x}{x^\alpha}dx.\qquad\text{(IV, 9; 86)}$$
Тут $u=1/x^\alpha$ має особливість у нулі, тож розбиваємо інтеграл на $\int_0^1+\int_1^{\to+\infty}$. $\int_0^1$ — інтеграл Лебега при $\alpha<1$ (для третього — при $\alpha<2$, бо $\sin\lambda x/x^\alpha\sim\lambda x^{1-\alpha}$). $\int_1^{\to+\infty}$ — критерій Абеля, бо $1/x^\alpha$ спадна й обмежена, тобто має обмежену варіацію, і $\to0$ при $\alpha>0$. Отже, перші два збігаються при $0<\alpha<1$, третій — при $0<\alpha<2$ (тест `test_eq86_sine_power_convergence_ranges`). Шварц обіцяє обчислити їх пізніше через Γ-функцію:
$$\int_{[0,\to+\infty[}\frac{\sin\lambda x}x\,dx=\frac\pi2,\qquad\int_{[0,\to+\infty[}\frac{\cos\lambda x}{\sqrt x}dx=\int_{[0,\to+\infty[}\frac{\sin\lambda x}{\sqrt x}dx=\sqrt{\frac\pi{2\lambda}}\qquad(\lambda>0).\qquad\text{(IV, 9; 87)–(87₂)}$$
(тест `test_eq87_sine_integral`).

> [!thm] Теорема 99 · с. 735, (IV, 9; 88) · *Change of variable in improper integrals*
> Нехай $[\alpha,\beta[$ і $[a,b[$ — інтервали прямої, обмежені чи ні, $\xi$ — відображення класу $C^1$ інтервалу $[\alpha,\beta[$ в $[a,b[$, $\xi(\alpha)=a$, $\lim_{\beta'\to\beta}\xi(\beta')=b$ (взаємне розміщення $\alpha,\beta$, як і $a,b$, довільне). Тоді для локально $dx$-інтегровної $\vec f$ на $[a,b[$ інтеграл $\int_a^{\to b}\vec f\,dx$ збігається ⇔ збігається $\int_\alpha^{\to\beta}\vec f(\xi(t))\xi'(t)\,dt$, і
> $$\int_a^{\to b}\vec f(x)\,dx=\int_\alpha^{\to\beta}\vec f(\xi(t))\,\xi'(t)\,dt.\qquad\text{(IV, 9; 88)}$$
>
> *Спирається на:* [[#^cor-94|наслідок 2 теореми 94]] · [[#^def-improper|невласний інтеграл]]

^thm-99

Доведення: формула для $[\alpha,\beta']$ і $\beta'\to\beta$. Для монотонної $\xi$ звідси виходять формули типу (71). Заміна змінної може перетворити невласний інтеграл на власний: $\int_0^{\to1}\frac{dx}{\sqrt{1-x}}$ з $\xi(t)=1-(1-t)^2$ стає $\int_0^12\,dt$ (тест `test_thm99_change_of_variable_improper_to_proper`).

> [!example] Інтеграли Френеля · с. 735, (IV, 9; 89)–(90) · *Fresnel integrals*
> $$\int_{[0,\to+\infty[}\cos\lambda x^2\,dx,\qquad\int_{[0,\to+\infty[}\sin\lambda x^2\,dx.\qquad\text{(IV, 9; 89)}$$
> Підінтегральні функції при $x\to\infty$ навіть не прямують до 0, тож збіжність не очевидна. Але графіки дедалі швидше коливаються: нулі $\sin\lambda x^2$ — це $x=\sqrt{n\pi/\lambda}$, відстань між сусідніми $\sim\sqrt{\pi/\lambda}\,\frac1{2\sqrt n}\to0$. Тому збіжність природна — вона випливає з теореми про знакозмінні ряди. Заміна $x=\sqrt t$ (теорема 99) зводить (89) до (87₂):
> $$\int_{[0,\to+\infty[}\cos\lambda x^2\,dx=\int_{[0,\to+\infty[}\sin\lambda x^2\,dx=\frac12\sqrt{\frac\pi{2\lambda}}.\qquad\text{(IV, 9; 90)}$$
> Тест `test_eq90_fresnel`.

^ex-fresnel

![[an.04.09-fresnel.webp]]

> [!verify] с. 728–735
> Звірте: наслідок 2 теореми 97, $1/x^\alpha=e^{-\alpha\ln x}$; теорему 98, 1° і 2°, (77)–(78), виноску про «вторую формулу о среднем»; критерій Абеля: умови 1°–2°, $\vec\sigma_{c,d}$, виноску про скінченновимірність, (79)–(81₂), (81₃) з $M'v$ на скані; зауваження про теорему 63 гл. II, (82), «(II, 14; 31) при $c=m+1$»; (83)–(85), обидві виноски на с. 733; (86), межі $\alpha<1$ і $\alpha<2$, (87), (87₂); теорему 99, (88), обидві виноски; (89)–(90) і виноску 3 про нулі $\sin\lambda x^2$.

^verify-p728

### Головне значення Коші (с. 736–741)

Нехай $c\in]a,b[$, а $\vec f$ задана на $[a,b]\setminus\{c\}$ і інтегровна на $[a,c-\delta]$ і $[c+\delta',b]$ при всіх $\delta,\delta'>0$, але не обов'язково на $[a,b]$. «$\int_{[a,b]}\vec f\,dx$ збігається як невласний» означає, що збігаються обидва $\int_{[a,\to c[}$ і $\int_{]c\leftarrow,b]}$. Тобто $\int_{[a,c-\delta]}+\int_{[c+\delta',b]}$ має границю, коли $\delta,\delta'\to0$ **незалежно**.

> [!def] Головне значення · с. 736 · *Cauchy principal value*
> Якщо ця границя існує лише при $\delta'=\delta\to0$, кажуть, що інтеграл збігається **в сенсі головного значення Коші**:
> $$\mathrm{v.p.}\int_{[a,b]}\vec f(x)\,dx=\lim_{\delta\to0}\Big(\int_{[a,c-\delta]}+\int_{[c+\delta,b]}\Big).$$
> Так само для $\vec f$, інтегровної на кожному скінченному інтервалі: $\mathrm{v.p.}\int_{]-\infty,+\infty[}\vec f\,dx=\lim_{B\to\infty}\int_{[-B,B]}\vec f\,dx$. Для $\vec f$, сумовної на кожній множині $\{|x|\ge\delta\}$ в $\mathbb R^n$, v.p. — границя $\int_{|x|\ge\delta}\vec f\,dx$ при $\delta\to0$.
>
> *Спирається на:* [[#^def-improper|невласний інтеграл]]

^def-pv

> [!thm] Теорема 100 · с. 736–737, (IV, 9; 91)–(93) · *When does the principal value exist*
> v.p.$\int_{[a,b]}\vec f\,dx$ існує ⇔ в околі $c$ функція $\vec f$ є сумою антисиметричної $\vec f_1$ ($\vec f_1(c+u)=-\vec f_1(c-u)$) і симетричної $\vec f_2$ ($\vec f_2(c+u)=\vec f_2(c-u)$), для якої збігається $\int_{]c\leftarrow,b]}\vec f_2\,dx$.
>
> *Спирається на:* [[#^def-pv|головне значення]] · [[#^thm-93|заміна $x=c+u$]]

^thm-100

> [!proof]- Доведення
> 1. **Зведення до $c=0$:** заміна $x=c+u$; симетрія стає парністю, антисиметрія — непарністю.
> 2. **Розклад:** кожна $\vec f$ єдиним чином розкладається біля 0 на непарну й парну частини:
> $$\vec f(x)=\underbrace{\frac{\vec f(x)-\vec f(-x)}2}_{\vec f_1\ (\text{непарна})}+\underbrace{\frac{\vec f(x)+\vec f(-x)}2}_{\vec f_2\ (\text{парна})}.\qquad\text{(IV, 9; 91)}$$
> 3. **Непарна частина зникає:** для $a\le-\alpha<0<\alpha\le b$
> $$\int_{[-\alpha,-\delta]}\vec f_1\,dx+\int_{[\delta,\alpha]}\vec f_1\,dx=0\qquad\text{(IV, 9; 92)}$$
> — *заміна $x\mapsto-x$*. Отже, v.p. на $[a,b]$ (чи, що те саме, на $[-\alpha,\alpha]$) існує для $\vec f$ ⇔ існує для $\vec f_2$.
> 4. **Парна частина подвоюється:** $\int_{[-\alpha,-\delta]}\vec f_2+\int_{[\delta,\alpha]}\vec f_2=2\int_{[\delta,\alpha]}\vec f_2$ (IV, 9; 93), і v.p. існує ⇔ збігається $\int_{]0\leftarrow,\alpha]}\vec f_2\,dx$. ∎ Тест `test_thm100_odd_even_decomposition`.

^proof-100

> [!gap] Плутанина з $\vec f_1$ і $\vec f_2$ у тексті
> У формулюванні теореми 100 $\vec f_1$ антисиметрична, а $\vec f_2$ симетрична. Але у (91) на скані $\vec f_1=\frac{\vec f(x)+\vec f(-x)}2$ — парна частина, а $\vec f_2$ — непарна. У доведенні (92)–(93) — знову як у формулюванні ($\vec f_1$ непарна, $\vec f_2$ парна). На с. 738 для $]-\infty,+\infty[$ — навпаки: «$\vec f_1$ — парна, $\vec f_2$ — непарна, і збігається $\int_{[0,\to+\infty[}\vec f_2$». Логіка однозначна: непарна частина зникає при симетричному вирізанні, і умова стосується **парної** частини. Ми скрізь пишемо $\vec f_1$ — непарна, $\vec f_2$ — парна. Для $]-\infty,+\infty[$ умова така: збігається $\int_{[0,\to+\infty[}$ від **парної** частини. Також у (92) на скані перший інтеграл $\int_{[-\alpha,\delta]}$ — має бути $[-\alpha,-\delta]$.

^gap-100

![[an.04.09-principal-value.svg]]

**Приклад (с. 737–738).** Нехай біля $c$ функція — «ряд Лорана» $\vec f(x)=\frac{\vec c_{-1}}{x-c}+\vec c_0+\vec c_1(x-c)+\dots$. Функція $1/(x-c)$ антисиметрична, тож v.p. існує. Явно:
$$\int_{[c+\delta,b]}\vec f\,dx=\vec c_{-1}\big(\ln(b-c)-\ln\delta\big)+\int_{[c+\delta,b]}\Big(\vec f-\frac{\vec c_{-1}}{x-c}\Big)dx,$$
$$\int_{[a,c-\delta]}\vec f\,dx=\vec c_{-1}\big(\ln\delta-\ln(c-a)\big)+\int_{[a,c-\delta]}\Big(\vec f-\frac{\vec c_{-1}}{x-c}\Big)dx.$$
Другі доданки мають границі ($\vec f-\frac{\vec c_{-1}}{x-c}$ інтегровна на $[a,b]$), а перші окремо — ні, через $\mp\ln\delta$. У сумі $\pm\vec c_{-1}\ln\delta$ скорочуються:
$$\mathrm{v.p.}\int_{[a,b]}\vec f\,dx=\vec c_{-1}\ln\frac{b-c}{c-a}+\int_{[a,b]}\Big(\vec f-\frac{\vec c_{-1}}{x-c}\Big)dx.\qquad\text{(IV, 9; 94)}$$
Зокрема,
$$\mathrm{v.p.}\int_{[a,b]}\frac{dx}x=\ln\Big|\frac ba\Big|\ (a<0<b),\qquad\mathrm{v.p.}\int_{]-\infty,+\infty[}\frac{dx}x=0.\qquad\text{(IV, 9; 95)–(96)}$$
Тести `test_eq94_laurent_pv`, `test_eq95_pv_one_over_x`, `test_eq96_pv_on_line_needs_symmetry`; Lean `Atlas.An0409.eq95` (сума $\int_a^{-\delta}+\int_\delta^b\frac{dx}x$ не залежить від $\delta$). На скані в першій формулі перед інтегралом стоїть «−»; за змістом має бути «+» (див. verify).

**Зауваження (ряди по $\mathbb Z$, с. 738–739).** Для $\sum_{n=-\infty}^{+\infty}\vec u_n$ збіжність не визначена, бо $\mathbb Z\ne\mathbb N$. Є лише безумовна збіжність, рівносильна абсолютній у скінченновимірному просторі ([[an.02.14 Series in normed spaces#^def-unconditional|§02.14]]). Зазвичай кажуть, що ряд збігається, якщо збігаються обидва ряди $\sum_{n\ge0}\vec u_n$ і $\sum_{n\ge0}\vec u_{-n}$, тобто $\sum_{-N_1}^{N_2}$ має границю при незалежних $N_1,N_2\to\infty$. Можна було б сказати, що ряд збігається **в сенсі головного значення**, якщо збігається $\sum_{-N}^{N}$. Наприклад, при $\vec u_n=-\vec u_{-n}$ така збіжність завжди є, і сума нульова (тест `test_series_pv_remark`).

### Теорема 101: формула Сохоцького — Племеля (с. 739–741)

Цей приклад, за словами Шварца, особливо важливий у квантовій механіці.

> [!thm] Теорема 101 · с. 739, (IV, 9; 97)–(98) · *Sokhotski–Plemelj formula*
> Нехай $a<0<b$, $\vec f$ — інтегровна на $[a,b]$ функція зі значеннями в банаховому $\vec F$. Якщо $\vec f$ диференційовна в нулі або, загальніше, $\|\vec f(x)-\vec f(0)\|/|x|^\alpha$ обмежене при $x\to0$ для деякого $\alpha>0$, то $\int_{[a,b]}\frac{\vec f(x)}x\,dx$ існує в сенсі головного значення в нулі. Крім того, інтеграл
> $$\int_{[a,b]}\frac{\vec f(x)}{x+iy}\,dx\qquad\text{(IV, 9; 97)}$$
> прямує, коли $y\to0$ зі знаком $\varepsilon=\pm1$, до
> $$\mathrm{v.p.}\int_{[a,b]}\frac{\vec f(x)}x\,dx-\varepsilon i\pi\vec f(0).\qquad\text{(IV, 9; 98)}$$
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35 (Лебег)]] · [[#^cor-97|наслідок 1 теореми 97]] · [[#^thm-100|теорема 100]]

^thm-101

Можна було б очікувати в границі лише v.p.-член. Але суттєвий саме другий, $-\varepsilon i\pi\vec f(0)$.

> [!proof]- Доведення
> 1. **Далеко від нуля:** на $[a,-A]$ і $[A,b]$ ($A>0$) функція $\vec f/(x+iy)$ вимірна й мажорується $\|\vec f\|/A$, отже інтегровна. При $y\to0$ $\int_{[A,b]}\frac{\vec f}{x+iy}\to\int_{[A,b]}\frac{\vec f}x$ — *теорема 35*. Лишається відрізок $[-A,A]$.
> 2. **Розклад:**
> $$\int_{[-A,A]}\frac{\vec f(x)}{x+iy}dx=\vec f(0)\int_{[-A,A]}\frac{dx}{x+iy}+\int_{[-A,A]}\frac{\vec f(x)-\vec f(0)}{x+iy}dx.\qquad\text{(IV, 9; 99)}$$
> 3. **Перший доданок, $\varepsilon=+1$:** у площині без півпрямої $\{y=0,\,x\le0\}$ визначено $\ln z=\ln r+i\varphi$, $z=re^{i\varphi}$, $-\pi<\varphi<\pi$ (с. 164). Він класу $C^1$ з похідною $1/z$. Тому при $y\ne0$ функція $x\mapsto\ln(x+iy)$ диференційовна з похідною $1/(x+iy)$, і перший доданок дорівнює
> $$\vec f(0)\big[\ln(x+iy)\big]_{x=-A}^{x=+A}.\qquad\text{(IV, 9; 100)}$$
> Бо $|A+iy|=|-A+iy|$, логарифми модулів скорочуються, і (100) $=\vec f(0)\,i(\varphi_2-\varphi_1)$, де $\varphi_2,\varphi_1$ — аргументи $A+iy$ і $-A+iy$. При $y\to0+$ вони прямують до $0$ і $\pi$, тож перший доданок $\to-i\pi\vec f(0)$.
> 4. **Другий доданок:** при $y\to0$ підінтегральна функція прямує до $\frac{\vec f(x)-\vec f(0)}x$ всюди, крім нуля, тобто майже скрізь. Вона мажорується функцією $\frac{\|\vec f(x)-\vec f(0)\|}{|x|}=\frac{\|\vec f(x)-\vec f(0)\|}{|x|^\alpha}\cdot\frac1{|x|^{1-\alpha}}\le\frac{\mathrm{const}}{|x|^{1-\alpha}}$, інтегровною — *наслідок 1 теореми 97, $1-\alpha<1$*. За теоремою Лебега другий доданок $\to\int_{[-A,A]}\frac{\vec f(x)-\vec f(0)}x\,dx$ (IV, 9; 101).
> 5. **Це v.p.:** підінтегральна функція інтегровна, тож її інтеграл збігається з v.p. З непарності $1/x$
> $$\mathrm{v.p.}\int_{[-A,A]}\frac{\vec f}x\,dx-\vec f(0)\,\mathrm{v.p.}\int_{[-A,A]}\frac{dx}x=\mathrm{v.p.}\int_{[-A,A]}\frac{\vec f}x\,dx\qquad\text{(IV, 9; 102)}$$
> — заодно маємо існування v.p. Складаючи обидві границі (99), дістаємо (98).
> 6. **$\varepsilon=-1$:** при $y\to0-$ $\varphi_2\to0$, $\varphi_1\to-\pi$, і (100) $\to+i\pi\vec f(0)$. ∎ Тести `test_thm101_sokhotski_plemelj`, `test_eq100_log_term`, `test_thm101_condition_needed`.

^proof-101

Код обчислює (97) саме за розкладом (99): перший доданок — явно через логарифм і арктангенс, другий — квадратурою з обмеженою підінтегральною функцією. Наївна квадратура $\int f/(x+iy)$ при $y=10^{-5}$ губить пік ширини $y$ і дає неправильну дійсну частину. Розклад Шварца — не лише доведення, а й чисельний метод.

![[an.04.09-sokhotski.webp]]

> [!gap] Зауваження Шварца і знак $\delta$-члена
> Для скалярної неперервної $f$ з компактним носієм хотілося б сказати, що міра $\frac{dx}{x+iy}$ при $y\to0$ зі знаком $\varepsilon$ широко збігається до «міри» v.p.$\frac{dx}x+\varepsilon i\pi\delta$. Але так казати не можна: $1/x$ не локально інтегровна, тож v.p.$\frac{dx}x$ — не міра Радона. Збіжність є не для всіх неперервних $f$, а лише для диференційовних або з умовою в нулі, як у теоремі. Пояснення дає теорія розподілів: $\frac1{x\pm i0}=\mathrm{v.p.}\frac1x\mp i\pi\delta$. На скані в зауваженні стоїть «$+\varepsilon i\pi\delta$», а з (98) випливає $-\varepsilon i\pi\delta$ — звірте. Контрприклад на умову теореми: $f(x)=\operatorname{sgn}x/|\ln|x||$ неперервна, $f(0)=0$, але $f(x)/|x|^\alpha$ необмежена при кожному $\alpha>0$. Тоді $f/x=1/(|x|\,|\ln|x||)$ парна, і $\int_{\delta<|x|<1/2}f/x=2\big(\ln|\ln\delta|-\ln\ln2\big)\to\infty$: v.p. не існує (тест `test_thm101_condition_needed`).

^gap-101

> [!verify] с. 736–741
> Звірте: означення збіжності на $[a,b]\setminus\{c\}$ і v.p.; теорему 100, (91) — порядок доданків на скані ($\vec f_1$ = парна частина?), (92) з $[-\alpha,\delta]$, (93); приклад з $\vec c_{-1}$, знак «−» перед другим інтегралом у першій формулі, (94); v.p. на $]-\infty,+\infty[$ і умову з «$\vec f_1$ — четная»; (95)–(96); зауваження про ряди по $\mathbb Z$, «(см. замечание 2°) на стр. 133»; v.p. для кратних; теорему 101, (97)–(98), $\varepsilon=\pm1$; доведення: (99), $\ln z$ на с. 164, (100) — на скані «$|x+iA|=|x-iA|$», за змістом $|A+iy|=|-A+iy|$; (101)–(102); зауваження про $\mathrm{v.p.}(dx/x)+\varepsilon i\pi\delta$.

^verify-p736

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| теорема 81 | одна конвенція півінтервалів для всіх доданків | змішавши $[a,b[$ і $]b,c]$, атом у $b$ порахуємо двічі або жодного разу |
| теорема 83 | — | неперервність справа: $Y=\int d\delta$ розривна справа в 0, $Y(0+0)-Y(0)=1=\delta(\{0\})$ |
| наслідок 1 | міра $\vec p\,dx$ (без атомів) | $dx+\delta$: невизначений інтеграл має стрибок |
| ліпшицева ⇒ BV | інтервал скінченної довжини | $M(x)=x$ на $\mathbb R$: ліпшицева, $V=\infty$ |
| теорема 83₂ | замкнені $[a,b]$, $[b,c]$ | півінтервали: $\mathbf 1_{[1,\infty[}$ на $[0,2[$ — $1\ne0+0$ |
| теорема 84 (правильність) | $E$ повний | $E=\mathbb Q$, $M(x)$ — монотонна з границею $\sqrt2$ при $x\to0^+$: границі в $E$ немає |
| обернене до 84 | — | зигзаг $M(1/n)=(-1)^n/n$: неперервна, $V=\infty$; так само $x\sin(1/x)$ |
| лема 2 | неперервність зліва в $c$ | $2\cdot\mathbf 1_{[1,\infty[}$ на $[0,1]$: $V([0,1])=2$, $V([0,1[)=0$ |
| теорема 85 | неперервність зліва скрізь | індикатор $\{\sqrt2/3\}$: $V=2$, суми по дрібних «невдалих» розбиттях — 0 |
| теорема 86, п. 1 | $\dim E<\infty$ | у $\ell^2$: $M(x)=\sum_n\frac1n\mathbf 1_{]1/(n+1),1]}(x)\,e_n$ — кожна координата має варіацію $1/n$, а $V(M)=\sum1/n=\infty$ |
| теорема 86, п. 2 | обмеженість $V$ | зигзаг — не різниця обмежених зростаючих |
| теорема 87 | $\vec p$ $\lambda$-інтегровна на $\|a,b\|$ | $p=1/x$ на $]0,1]$: $M=\ln x$, $V(]0,1];M)=\infty=\int\|p\|$ — рівність є, але варіація нескінченна |
| теорема 88 | неперервність зліва | $\mathbf 1_{[1,\infty[}$ — не невизначений інтеграл жодної міри (інтеграл $\delta_{(1)}$ — це $\mathbf 1_{]1,\infty[}$) |
| теорема 88 | $\dim E<\infty$ | приклад у $\ell^2$ вище: координати BV, функція — ні |
| теорема 88 (єдиність) | немає найбільшої точки | на $[0,1]$ міри $\mu$ і $\mu+\delta_{(1)}$ мають той самий невизначений інтеграл |
| наслідок с. 701 | $\|\vec p\|\le k$ | $\sqrt x$: $p=1/(2\sqrt x)$ необмежена — неліпшицева в 0 |
| теорема 88₂ | спрямлюваність | крива Пеано: неперервна, образ — квадрат міри 1 |
| теорема 88₂ | $n\ge2$ | при $n=1$ образ $t\mapsto t$ — інтервал додатної міри |
| теорема 89 | неперервність $f$ у $c$ | $f=\operatorname{sign}$: $F=\lvert x\rvert$ має в 0 лише односторонні похідні $\pm1$ |
| наслідок 1 теореми 89 | неперервність $f'$ (для «$F$ — інтеграл від $F'$») | $x^2\sin(1/x^2)$: $F'$ існує скрізь, але $\int\lvert F'\rvert=\infty$ (зауваження 3°) |
| теорема 89₂ | $\overrightarrow{M'}(t_0)\ne0$ | вістря $(t^2,t^3)$ і астроїда: $M'=0$, натуральна параметризація не $C^1$ |
| теорема 90 | «майже скрізь», не «скрізь» | ступінчаста $f$: у точках стрибку $F'$ немає |
| наслідок 1 теореми 90, п. 1 | похідна **скрізь** | Хевісайд: $F'=0$ майже скрізь, але $F$ розривна |
| наслідок 1 теореми 90, п. 2 | — (обернене хибне) | $\lvert x\rvert$: 1-ліпшицева, похідної в 0 немає |
| теорема 91 | неперервність $f$ | $f=\operatorname{sign}$: (41) дає $F_2=x\lvert x\rvert/2$, але $F_2''$ у нулі не існує — $F_2$ не друга первісна |
| формула (50) (Лагранж) | дійсні значення | $f=(\cos t,\sin t)$, $h=2\pi$: залишок 0, а $f'(\theta h)h\ne0$ |
| теорема 92, 2° | немає спільних атомів | $\mu=\nu=\delta_{(1/2)}$ на $[0,1]$: ліва частина 0, права 1 |
| теорема 93 | $\vec f$ визначена на всьому $\xi([\alpha,\beta])$ | $\xi=\sin$ на $[0,\pi]$: $[a,b]=\{0\}$, а права частина бере $f$ на $[0,1]$ |
| (IV, 9; 71) | $\xi$ монотонна | $\xi(t)=t^2$ на $[-1,1]$: $I=\{1\}$, $\int_I=0$, а $\int_J f(t^2)\,2\lvert t\rvert\,dt=2\int_0^1f$ |
| теорема 97 | абсолютна збіжність | $\sin x/x$: $\int_0^{\to\infty}=\pi/2$, але не інтегровна за Лебегом |
| наслідок 2 теореми 97 | $\operatorname{Re}\alpha\ne1$ | $\alpha=1+i$: $\int_1^Rx^{-\alpha}dx=(1-R^{-i})/i$ обертається по колу |
| критерій Абеля, 1° | $u\to0$ | $u\equiv1$, $v=\cos x$: $\int_0^R\cos x=\sin R$ без границі |
| критерій Абеля, 2° | обмежені $\int v$ | $u=1/x$, $v\equiv1$: $\ln R\to\infty$ |
| (IV, 9; 83) | $\lambda\ne0$ | $\lambda=0$, $u=1/(1+x)$: $\int_0^R u=\ln(1+R)\to\infty$ |
| v.p. ⇒ невласний | — (обернене хибне) | $1/x$ на $[-1,1]$: v.p. $=0$, вирізання $]-\delta,2\delta[$ дає $-\ln2$ |
| теорема 100 | парна частина інтегровна біля $c$ | $1/x+1/\lvert x\rvert$: симетричні суми $\sim2\ln(1/\delta)$ |
| (IV, 9; 96) | симетричні межі $[-B,B]$ | $\int_{-B}^{2B}dx/x$ (поза нулем) $=\ln2$ |
| теорема 101 | $\lVert f(x)-f(0)\rVert\le C\lvert x\rvert^\alpha$ | $f=\operatorname{sgn}x/\lvert\ln\lvert x\rvert\rvert$: неперервна, але v.p.$\int f/x=\infty$ |

## Застосування

### Ймовірність і статистика

> [!app] Функція розподілу — невизначений інтеграл закону
> Закон $\mu$ дійсної випадкової величини — додатна міра маси 1, а її функція розподілу — невизначений інтеграл (теорема 82). У Шварца $M(x)=\mu(]-\infty,x[)$ неперервна зліва (це традиція радянської школи: $F(x)=P(X<x)$). У західній — $F(x)=P(X\le x)$, неперервна справа. Стрибки $F$ — атоми (теорема 83), неперервна $F$ — немає атомів. Розклад Лебега §04.05 дає $F=F_{\rm ac}+F_{\rm sing}+F_{\rm jump}$. Емпірична функція розподілу — невизначений інтеграл від $\frac1n\sum\delta_{(X_i)}$, і статистика Колмогорова — Смирнова порівнює дві такі функції.

![[an.04.09-cdf.svg]]

> [!app] Інтеграл Стілтьєса й процеси
> $\int f\,dM$ для зростаючої $M$ — інтеграл за мірою, невизначеним інтегралом якої є $M$; для BV $M=V-W$ — різниця двох таких. Так означають інтеграл за процесом обмеженої варіації (наприклад, за пуассонівським), математичне сподівання $\int x\,dF(x)$ і перетворення Лапласа — Стілтьєса. Броунівський рух має *необмежену* варіацію на кожному відрізку — тому для нього потрібен інтеграл Іто, а не Стілтьєса.

> [!app] Важкі хвости й розподіл Коші
> Наслідок 1 теореми 97 — критерій існування моментів: щільність з хвостом $\sim x^{-\alpha-1}$ (Парето, Стьюдент) має скінченний $k$-й момент ⇔ $\alpha>k$. Розподіл Коші $\frac1{\pi(1+x^2)}$ не має середнього: $\int x\,p(x)\,dx$ розбігається на обох кінцях, хоча **v.p.**$\int_{\mathbb R}\frac{x\,dx}{\pi(1+x^2)}=0$. Саме тому вибіркові середні Коші не збігаються (закон великих чисел вимагає абсолютної збіжності, тобто інтеграла Лебега, а не головного значення).

### Сигнали й зображення

> [!app] Total variation: регуляризація, що зберігає стрибки
> Знешумлення Рудіна — Ошера — Фатемі мінімізує $\frac12\|u-f\|^2+\lambda V(u)$. Для кусково гладкої $u$ варіація — це $\int|u'|$ плюс сума $|$стрибків$|$ (формула (IV, 9; 22)). Тому TV не карає за різкий край сильніше, ніж за плавний підйом тієї самої висоти — края зберігаються, на відміну від $\int|u'|^2$. На тій самій ідеї стоять TV-регуляризація в комп'ютерній томографії, compressed sensing для кусково сталих сигналів і fused LASSO в статистиці.

> [!app] Фур'є-інтеграли: sinc і ідеальний фільтр
> Імпульсна характеристика ідеального низькочастотного фільтра — $\frac{\sin\Omega t}{\pi t}$, і вона **не** інтегровна за Лебегом (теорема 97). Тому ідеальний фільтр не BIBO-стійкий, а $\int\frac{\sin\Omega t}{\pi t}dt=1$ — лише умовно збіжний інтеграл. Оцінка (84) — швидкість затухання хвоста Фур'є-інтеграла функції обмеженої варіації: $\lvert\hat u(\lambda)\rvert\lesssim V(u)/\lvert\lambda\rvert$. Звідси повільне ($1/\lambda$) спадання спектра функцій зі стрибками.

### Scientific ML і чисельні методи

> [!app] TVD-схеми й ударні хвилі
> Для законів збереження $u_t+f(u)_x=0$ розв'язки мають розриви (ударні хвилі), але повна варіація за $x$ не зростає з часом. Схеми, що це зберігають (TVD — total variation diminishing: Хартен, лімітери MUSCL/minmod), не дають хибних осциляцій біля фронту. Простір $BV$ — природний для ентропійних розв'язків (Кружков, Глімм). У PINN і нейрооператорах для гіперболічних рівнянь TV-штраф або TVD-шари використовують із тієї самої причини.

> [!app] Теорема 85 як алгоритм
> Варіацію (і довжину кривої) обчислюють як границю сум по дрібних розбиттях — так влаштований `variation` у коді. Теорема 85 гарантує, що для неперервних зліва функцій такий чисельний метод збігається до правильної відповіді. Без неї випадкові сітки могли б «пропустити» ізольовану точку (контрприклад).

> [!app] Довжина дуги й репараметризація кривих
> Натуральна параметризація (с. 704) — стандартний крок у роботі з кривими: рівномірна вибірка точок за довжиною дуги для сплайнів і траєкторій, нормалізація траєкторій у робототехніці й motion planning, обчислення кривини як $|d^2M/ds^2|$. У ML — порівняння кривих (shape analysis, SRVF), де саме інваріантність довжини щодо репараметризації (Lean `length_reparam`) прибирає «швидкість проходження» з метрики. Теорема 85 обґрунтовує, чому довжина ламаної по дрібній вибірці — коректна оцінка довжини, а теорема 88₂ — чому крива «не має площі», тож при растеризації вона займає $O(1/\eta)$ пікселів, а не $O(1/\eta^2)$.

> [!app] Ліпшицевість ⇔ обмежена похідна
> Наслідок с. 701 — одновимірна теорема Радемахера: $k$-ліпшицева функція — інтеграл від густини з $\|p\|\le k$. Тому ліпшицеві нейромережі (spectral normalization, WGAN з обмеженням градієнта) контролюють саме $\sup\|\nabla f\|$: обмеження норми похідної майже скрізь рівносильне ліпшицевості. У нейро-ODE та PINN це оцінка довжини траєкторії: $\text{length}\le kT$.

> [!app] Формула Тейлора з інтегральним залишком у чисельних методах
> Інтегральна форма (47)–(49) — робоча конячка аналізу похибок: з неї виводять оцінки похибки квадратурних формул (ядро Пеано — це рівно $(x-\xi)_+^m/m!$ з теореми 91), локальну похибку методів Рунге — Кутти й Адамса, оцінки скінченних різниць у PINN-дискретизаціях. Перевага над формою Лагранжа — вона працює для **векторних** функцій (стан ODE-системи, ваги мережі), де «точки $\theta$» немає (тест `test_eq50_fails_for_vector_values`). Теорема 91 — це ж і формула Коші для повторного інтегрування, звідки дробові інтеграли Рімана — Ліувілля $I^\alpha f=\int_c^x\frac{(x-\xi)^{\alpha-1}}{\Gamma(\alpha)}f$ — основа дробових PDE й «пам'яті» в моделях аномальної дифузії.

> [!app] Інтегрування частинами для мір: Стілтьєс, ймовірність, ціноутворення
> Формула (55) — це $\mathbb E[g(X)]=g(b)-\int_a^bg'(x)F(x)\,dx$ для функції розподілу $F$, тобто $\mathbb E[X]=\int_0^\infty P(X>x)\,dx$ для $X\ge0$ (задача 9 — частковий випадок). Умова «немає спільних атомів» — та сама, що в формулі Іто — Стілтьєса для процесів зі стрибками: якщо обидва процеси стрибають одночасно, з'являється доданок $\sum\Delta M\,\Delta N$ (квадратична коваріація). У фінансах так рахують виплати купонів (атоми) проти неперервного дисконтування.

> [!app] Заміна змінних у квадратурі й нормалізаційних потоках
> Теорема 99 — основа квадратур з **подвійною експонентою** (tanh-sinh): заміна $x=\tanh(\frac\pi2\sinh t)$ переводить $[-1,1]$ з особливостями на кінцях у $\mathbb R$ з надзвичайно швидко спадною підінтегральною функцією. Так само $\int_0^{\to1}dx/\sqrt{1-x}$ стає власним (тест до теореми 99). Наслідок 1 теореми 94 — одновимірна формула **нормалізаційних потоків**: густина $p_Y(y)=p_X(\xi^{-1}(y))\,\lvert(\xi^{-1})'(y)\rvert$, а умова «гомеоморфізм класу $C^1$ разом з оберненим» — рівно та, яку забезпечують монотонні шари.

> [!app] Сингулярні інтеграли в чисельних методах
> Головне значення — стандартна конструкція в **методі граничних елементів** (ядра $1/(x-t)$ на межі), у **перетворенні Гільберта** $\mathcal Hf(t)=\frac1\pi\mathrm{v.p.}\int\frac{f(x)}{t-x}dx$ (аналітичний сигнал, огинаюча, миттєва частота) і в нейрооператорах для задач з сингулярними ядрами. Квадратура QUADPACK QAWC (`scipy.integrate.quad(weight='cauchy')`) обчислює v.p. за формулою (94): віднімає $c_{-1}/(x-c)$ і інтегрує решту. А розклад (99) з доведення теореми 101 — стійкий чисельний спосіб рахувати $\int f/(x+iy)$ при малому $y$, де наївна квадратура губить пік.

### Фізика

> [!app] Робота вздовж шляху і криволінійний інтеграл
> Криволінійний інтеграл $\int f\,ds$ (с. 705) — маса дроту з лінійною густиною $f$, енергія струни, циркуляція поля. Він не вимагає гладкості шляху: досить спрямлюваності, а міра довжин $ds$ і одиничний «дотичний» вектор $\vec p$ з $\overrightarrow{dM}=\vec p\,ds$ існують за теоремами 88 і 54. Так влаштовані траєкторії броунівського типу «з тертям» у фізиці полімерів: модель ланцюга — ламана, довжина контуру — варіація.

> [!app] Кумулятивні величини
> Маса стрижня з точковими масами — невизначений інтеграл лінійної густини-міри: точкова маса дає стрибок, неперервна густина — неперервний ріст. Так само заряд на відрізку, накопичена енергія, кількість частинок з енергією $<E$ (інтегрована густина станів — сходинки в атомарних спектрах). Функція Хевісайда (IV, 9; 5) у фізиці й теорії керування — відгук на одиничний стрибок, а $\delta$ — її «похідна» (у теорії розподілів буквально).

> [!app] Сохоцький — Племель: функції Гріна, Крамерс — Кроніг
> У квантовій механіці й теорії розсіяння резольвента береться як $\frac1{E-H+i0}$, і формула (98), $\frac1{x\pm i0}=\mathrm{v.p.}\frac1x\mp i\pi\delta$, розщеплює її на дисперсійну (v.p.) і поглинальну ($\delta$) частини. Звідси «золоте правило Фермі» (швидкість переходу $\propto\pi\delta(E_f-E_i)$) і **співвідношення Крамерса — Кроніга** в оптиці: дійсна й уявна частини причинного відгуку пов'язані перетворенням Гільберта (v.p.-інтегралом). Знак $\varepsilon$ — це вибір запізнювальної чи випереджальної функції Гріна, тобто напрям часу.

> [!app] Інтеграли Френеля в оптиці
> Інтеграли (89) описують **дифракцію Френеля** на краю екрана: амплітуда в точці спостереження — відрізок спіралі Корню (рисунок до (90)). Осциляції інтенсивності біля межі тіні — це «закручування» спіралі до граничної точки. Та сама клотоїда — крива перехідних ділянок доріг і залізниць: її кривина лінійна за довжиною дуги.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| співвідношення Шаля | Chasles' relation | соотношение Шаля | relation de Chasles |
| невизначений інтеграл міри | indefinite integral (distribution function) of a measure | неопределенный интеграл от меры | intégrale indéfinie d'une mesure |
| функція Хевісайда | Heaviside function | функция Хевисайда | fonction de Heaviside |
| стрибок | jump | скачок | saut |
| неперервність зліва (справа) | left (right) continuity | непрерывность слева (справа) | continuité à gauche (à droite) |
| повна варіація | total variation | полная вариация | variation totale |
| обмежена варіація | bounded variation | ограниченная вариация | variation bornée |
| розбиття | partition | разбиение | subdivision |
| правильна функція | regulated function | правильная функция | fonction réglée |
| локально обмежена варіація | locally bounded variation | локально ограниченная вариация | variation localement bornée |
| кусково монотонна функція | piecewise monotone function | кусочно монотонная функция | fonction monotone par morceaux |
| розклад Жордана | Jordan decomposition | (представление в виде разности возрастающих) | décomposition de Jordan |
| похідна міра | derivative measure (Lebesgue–Stieltjes measure) | производная мера | mesure dérivée |
| шлях; довжина шляху | path; length of a path | путь; длина пути | chemin; longueur d'un chemin |
| спрямлюваний шлях | rectifiable path | спрямляемый путь | chemin rectifiable |
| невласний шлях | improper path | несобственный путь | chemin impropre |
| вписана ламана | inscribed polygonal line | вписанная ломаная | ligne polygonale inscrite |
| криволінійна абсциса | curvilinear abscissa (arc-length parameter) | криволинейная абсцисса | abscisse curviligne |
| натуральна параметризація | natural (arc-length) parametrization | натуральная параметризация | paramétrage normal |
| міра довжин | arc-length measure | мера длин | mesure des longueurs |
| криволінійний інтеграл | line (curvilinear) integral | криволинейный интеграл | intégrale curviligne |
| первісна; первісна порядку $m$ | primitive (antiderivative); $m$-th primitive | первообразная; первообразная порядка $m$ | primitive; primitive d'ordre $m$ |
| дотична до шляху / до образу | tangent to a path / to the image | касательная к пути / к образу пути | tangente au chemin / à l'image |
| напівдотична | half-tangent | полукасательная | demi-tangente |
| інтегральний залишковий член | integral remainder | остаточный член (в интегральной форме) | reste intégral |
| інтегрування частинами | integration by parts | интегрирование по частям | intégration par parties |
| точкова маса | point mass (atom) | точечная масса | masse ponctuelle |
| заміна змінної | change of variable (substitution) | замена переменной | changement de variable |
| невласний інтеграл | improper integral | несобственный интеграл | intégrale impropre (généralisée) |
| абсолютно (нормально) збіжний | absolutely convergent | абсолютно (нормально) сходящийся | absolument convergente |
| умовно збіжний, напівзбіжний | conditionally convergent | условно сходящийся, полусходящийся | semi-convergente |
| критерій Абеля | Abel's (Dirichlet's) test | критерий Абеля | critère d'Abel |
| інтеграли Френеля; спіраль Корню | Fresnel integrals; Cornu spiral (clothoid) | интегралы Френеля | intégrales de Fresnel; spirale de Cornu |
| головне значення Коші | Cauchy principal value | главное значение в смысле Коши | valeur principale de Cauchy |
| формула Сохоцького — Племеля | Sokhotski–Plemelj formula | (у Шварца без назви) | formule de Sokhotski–Plemelj |

> [!verify] Термінологія
> Зі скану: «соотношение Шаля», «неопределенным интегралом от меры Радона», «функцию Хевисайда», «скачок», «непрерывна слева», «Полной вариацией», «ограниченную вариацию», «разбиениям», «правильная», «локально ограниченную вариацию» (с. 694), «кусочно монотонна», «производной мерой» (с. 698), «Длина пути», «спрямляем», «несобственный путь», «вписанных ломаных», «криволинейной абсциссой», «натуральными параметризациями», «мерой длин», «криволинейном интеграле»; частина 3 — «первообразные», «касательная к пути», «полукасательной», «остаточного члена», «интегрирования по частям», «точечных масс». «Розклад Жордана» — наша назва; Шварц формулює теорему 86 без імені. Французькі — наші (зокрема *paramétrage normal* — звірити). Частина 4: «замена переменной», «несобственный интеграл», «абсолютно или нормально сходится», «полусходящихся», «критерий Абеля», «интегралы Френеля», «главного значения Коши»; «Сохоцький — Племель» у Шварца не названо (наш термін).

^verify-terms

## Код і тести

- `src/mathkit/core/bounded_variation.py`:
  - міри на прямій: `LineMeasure` (атоми + густина, вектори дозволені; `interval`, `atom`), `chasles_integral` ((IV, 9; 1)), `indefinite` (теорема 82), `heaviside` ((IV, 9; 5)), `one_sided`;
  - варіація: `partition_sum` ((IV, 9; 6)), `variation` (на дрібному розбитті з особливими точками), `variation_function` ((IV, 9; 20), на спільному розбитті), `lipschitz_bound`, `fine_partition_sums` (теорема 85);
  - приклади: `zigzag`, `zigzag_partial_variation` (зауваження с. 689), `jordan` (теорема 86), `piecewise_monotone_variation` ((IV, 9; 22));
  - частина 2: `variation_of_density_integral` (теорема 87), `derivative_measure` (теорема 88, чисельно: атоми + густина), `lipschitz_density_bound` (наслідок с. 701), `path_length`, `straight_path_length`, `arc_length_function`, `natural_parametrization` ((IV, 9; 37₃)), `chord_cover_volume` і `box_count_area` (теорема 88₂);
  - частина 3: `difference_quotient`, `quotient_bound` ((IV, 9; 38)–(38₂)), `arc_length_c1` ((40₂)), `unit_tangent` ((40₃)), `chord_arc_ratio` ((40₇)), `repeated_primitive` ((41)) і `iterated_primitive` (для порівняння), `taylor_integral` ((47)), `taylor_remainder_unit` ((48)), `taylor_multivariate` ((49)), `lagrange_theta` ((50)), `by_parts_c1` ((54)), `by_parts_measures` ((55), скалярні міри з атомами).
  - частина 4: `change_of_variable` ((67)), `change_of_variable_abs` ((71)), `truncated_integrals` (невласний інтеграл як границя), `power_integral` ((76)), `power_integrable` (наслідки 1–2 теореми 97), `sine_integral`, `abs_sine_integral`, `alternating_blocks` (виноска на с. 733), `abel_oscillatory` ((83)–(84)), `abel_step_functions` ((82)), `fresnel_partial` ((90)), `principal_value_sym`, `pv_cauchy` (QAWC), `odd_even_parts` ((91)), `pv_laurent` ((94)), `sokhotski` ((97) через розклад (99)), `log_term` ((100)), `symmetric_partial_sums` (v.p. ряду).
- Тести: `tests/theorems/test_an_04_09_measures_on_line.py` (98; hypothesis на теореми 81–83, 83₂, 85, 87, 91, (IV, 9; 6₂), (40₂), (47), (54), ліпшицеві функції, інваріантність довжини; контрприклади на умови).
- Рисунки: `src/mathkit/figures/analysis/an_04_measures_on_line.py` (24, з них 2 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/MeasuresOnLine.lean`
> - теорема 81: `Atlas.An0409.chasles`; наслідок 1 теореми 83: `Atlas.An0409.cor1`;
> - теорема 83₂: `Atlas.An0409.thm83_2`; теорема 84: `Atlas.An0409.thm84`; ліпшицеві: `Atlas.An0409.lipschitz_bv`;
> - теорема 86: `Atlas.An0409.thm86`, `Atlas.An0409.monotone_bv`;
> - теорема 84₂ (справа, обидва напрями): `Atlas.An0409.thm84_2_right`; теорема 87 (BV невизначеного інтеграла): `Atlas.An0409.thm87_bv`;
> - довжина при репараметризації: `Atlas.An0409.length_reparam`; натуральна параметризація: `Atlas.An0409.natural_param`, `Atlas.An0409.natural_param_unit_speed`;
> - частина 3: теорема 89 `Atlas.An0409.thm89`, (38₃) `Atlas.An0409.eq38_3`, наслідок 1 теореми 90 (п. 1) `Atlas.An0409.cor90_1`, теорема 91 при $m=2$ `Atlas.An0409.thm91_two`, теорема 92, 1° `Atlas.An0409.thm92`, заміна змінної (теорема 93 наступної частини) `Atlas.An0409.change_of_var`.
> - частина 4: наслідок 1 теореми 97 `Atlas.An0409.cor97_1_zero`, `Atlas.An0409.cor97_1_infty`, (76) на нескінченності `Atlas.An0409.eq76_infty`, наслідок 2 `Atlas.An0409.cor97_2`, (95) — незалежність від $\delta$ `Atlas.An0409.eq95`.
>
> У mathlib повна варіація — `eVariationOn f s : ℝ≥0∞` (супремум сум по монотонних скінченних послідовностях у $s$, як (IV, 9; 6)), `BoundedVariationOn`, `LocallyBoundedVariationOn`. Невизначений інтеграл міри зі стрибками в mathlib зручніше брати як `StieltjesFunction` — вона там неперервна *справа* (західна конвенція).

## Вправи

**1.** Доведіть, що $x\mapsto x\sin(1/x)$ ($0$ у нулі) неперервна на $[0,1]$, але не має обмеженої варіації, а $x\mapsto x^2\sin(1/x)$ має.

> [!solution]-
> 1. **$x\sin(1/x)$:** у точках $x_k=1/(\frac\pi2+k\pi)$ значення $\pm x_k$ чергуються за знаком. Сума по розбиттю з цих точок $\ge\sum_k(x_k+x_{k+1})\ge\sum_k\frac1{(k+1)\pi}=\infty$ — *гармонічний ряд*. Неперервність у нулі — з $|x\sin(1/x)|\le x$.
> 2. **$x^2\sin(1/x)$:** похідна $2x\sin(1/x)-\cos(1/x)$ обмежена числом 3 на $]0,1]$, а в нулі похідна 0. Отже, функція 3-ліпшицева — *[[an.03.05 Mean value inequality#^cor-lipschitz|наслідок 2 теореми 13 гл. III]]* — і $V\le3$. ∎ Тест `test_exercise1_x_sin_vs_x2_sin`.

**2.** Нехай $M$ зростає на $[a,b]$. Доведіть, що $M$ має не більш ніж зліченну множину розривів і що $\sum_c|M(c+0)-M(c-0)|\le M(b)-M(a)$.

> [!solution]-
> 1. **Стрибки диз'юнктні:** для точок розриву $c_1<\dots<c_k$ інтервали $]M(c_i-0),M(c_i+0)[$ не перетинаються і лежать у $[M(a),M(b)]$ — *монотонність*. Звідси сума стрибків по будь-якій скінченній множині $\le M(b)-M(a)$.
> 2. **Зліченність:** стрибків величини $>1/n$ не більше $n(M(b)-M(a))$, а розриви — об'єднання по $n$. ∎ Для BV через теорему 86 — те саме для $V$ і $W$.

**3.** Доведіть, що в теоремі 85 «неперервна зліва» можна замінити на «неперервна справа», але не на «неперервна зліва в усіх точках, крім однієї».

> [!solution]-
> 1. **Справа:** $\widetilde M(x)=M(a+b-x)$ неперервна зліва, а відображення $x\mapsto a+b-x$ переводить розбиття з кроком $\le\eta$ у такі ж, зберігаючи суми.
> 2. **Одна погана точка:** індикатор точки $p$ розривний зліва і справа лише в $p$. Розбиття з кроком $\le\eta$, що оминають $p$, дають 0, а $V=2$ (тест `test_thm85_needs_left_continuity`). ∎

**4.** Доведіть, що довжина графіка $x\mapsto(x,f(x))$ дійсної функції на $[a,b]$ (як шляху в $\mathbb R^2$) скінченна ⇔ $f$ має обмежену варіацію. Виведіть, що графік $x\sin(1/x)$ на $[0,1]$ — неспрямлюваний шлях, а графік $f\in C^1$ має довжину $\int_a^b\sqrt{1+f'^2}\,dx$.

> [!solution]-
> 1. **Оцінки:** для кожної ланки $|f(x)-f(y)|\le\|(x,f(x))-(y,f(y))\|\le|x-y|+|f(x)-f(y)|$. Сумуючи, $V(f)\le\text{length}\le(b-a)+V(f)$.
> 2. **$x\sin(1/x)$:** $V=\infty$ (вправа 1), отже довжина графіка нескінченна, хоч шлях неперервний (тест `test_exercise4_graph_of_non_bv_is_not_rectifiable`).
> 3. **$C^1$:** шлях $M(x)=(x,f(x))$ — невизначений інтеграл від $\vec p=(1,f')$, і за наслідком теореми 87 довжина $=\int\|\vec p\|\,dx=\int\sqrt{1+f'^2}\,dx$. ∎

**5.** Виведіть з (IV, 9; 39) правило Лейбніца: для неперервної $f$ і $a,b\in C^1$
$\frac d{dx}\int_{a(x)}^{b(x)}f(t)\,dt=f(b(x))b'(x)-f(a(x))a'(x)$.

> [!solution]-
> 1. **Функція двох змінних:** $\Phi(u,v)=\int_u^vf$ має повну похідну $d\Phi=f(v)dv-f(u)du$ — *(IV, 9; 39)*.
> 2. **Композиція:** $x\mapsto\Phi(a(x),b(x))$; за правилом ланцюга — *[[an.03.04 Chain rule#^thm-chain|теорема 11 гл. III]]* — похідна дорівнює $f(b)b'-f(a)a'$. ∎ Тест `test_exercise5_leibniz_rule`.

**6.** Нехай $f\in C^2(\mathbb R)$ і $f''\ge0$. Доведіть з (48), що $f(x+h)\ge f(x)+hf'(x)$ для всіх $x,h$ (опукла функція лежить над дотичною).

> [!solution]-
> 1. **Тейлор з $m=1$:** $f(x+h)=f(x)+hf'(x)+h^2\int_0^1(1-t)f''(x+th)\,dt$ — *(48)*.
> 2. **Знак:** $h^2\ge0$, $1-t\ge0$ на $[0,1]$, $f''\ge0$ — інтеграл невід'ємний. ∎ Без форми Лагранжа і без теореми про середнє.

**7.** Доведіть інтегруванням частинами, що $I_n=\int_0^{\pi/2}\sin^nx\,dx$ задовольняє $I_n=\frac{n-1}nI_{n-2}$, і виведіть $I_{2k}=\frac{(2k-1)!!}{(2k)!!}\cdot\frac\pi2$.

> [!solution]-
> 1. **Частинами:** $u=\sin^{n-1}x$, $v'=\sin x$, $v=-\cos x$ — *(54) з $B(u,v)=uv$*: $I_n=[-\sin^{n-1}x\cos x]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,dx$.
> 2. **Позаінтегральний член** — нуль; $\cos^2=1-\sin^2$ дає $I_n=(n-1)(I_{n-2}-I_n)$, звідки $nI_n=(n-1)I_{n-2}$.
> 3. **Індукція:** $I_0=\pi/2$. ∎ Тест `test_exercise7_wallis_recursion`.

**8.** Доведіть інтегруванням частинами (77), що $\int_0^{\to\infty}\frac{\sin^2x}{x^2}dx=\frac\pi2$. Чи є цей інтеграл інтегралом Лебега?

> [!solution]-
> 1. **Частинами:** $u=\sin^2x$, $v=-1/x$: $\int_\varepsilon^{\to\infty}\frac{\sin^2x}{x^2}=\Big[-\frac{\sin^2x}x\Big]_\varepsilon^{\to\infty}+\int_\varepsilon^{\to\infty}\frac{2\sin x\cos x}x\,dx$ — *(77), позаінтегральний член має границю*.
> 2. **Границя:** при $\varepsilon\to0$ позаінтегральний член $\to0$, а $\int_0^{\to\infty}\frac{\sin2x}x=\frac\pi2$ — *(87) з $\lambda=2$*.
> 3. **Лебег:** так, $0\le\frac{\sin^2x}{x^2}\le\min(1,x^{-2})$ — інтегровна мажоранта, тож за теоремою 97 це інтеграл Лебега, хоча обчислюється через умовно збіжний. ∎ Тест `test_exercise8_sin_squared_over_x_squared`.

**9.** При яких натуральних $n$ існує v.p.$\int_{-1}^1\frac{dx}{x^n}$?

> [!solution]-
> 1. **Непарні $n$:** $1/x^n$ непарна, тож за теоремою 100 ($\vec f_2=0$) v.p. існує і дорівнює 0.
> 2. **Парні $n\ge2$:** функція парна, $\vec f_1=0$, і v.p. існує ⇔ $\int_{]0\leftarrow,1]}x^{-n}dx$ збігається — *теорема 100*. За наслідком 1 теореми 97 це так лише при $n<1$. Симетричні суми $\frac2{n-1}(\delta^{1-n}-1)\to\infty$. ∎ Тест `test_exercise9_pv_of_inverse_powers`.

**10.** Доведіть, що $\int_0^{\to\infty}\sin(e^x)\,dx$ збігається, і виразіть його через $\mathrm{Si}(1)=\int_0^1\frac{\sin t}t\,dt$. Чи збігається він абсолютно?

> [!solution]-
> 1. **Заміна:** $t=e^x$, $x=\ln t$ — $C^1$-відображення $[1,\to\infty[$ на $[0,\to\infty[$, тож за теоремою 99 $\int_0^{\to\infty}\sin(e^x)dx=\int_1^{\to\infty}\frac{\sin t}t\,dt$.
> 2. **Значення:** $=\frac\pi2-\mathrm{Si}(1)\approx0.6247$ — *(87)*.
> 3. **Абсолютна збіжність:** $\int\lvert\sin e^x\rvert dx=\int_1^{\to\infty}\frac{\lvert\sin t\rvert}t\,dt=\infty$ — ні. Цікаво, що підінтегральна функція $\sin(e^x)$ навіть не прямує до нуля. ∎ Тест `test_exercise10_sin_exp_by_substitution`.

## Задачі

### Задача 1. Варіація $\cos$ і розклад Жордана

Знайдіть повну варіацію $\cos x$ на $[0,2\pi]$, функцію варіації $V(x)=V([0,x])$ і розклад $\cos=V-W$.

> [!solution]- Розв'язок
> 1. **Кусково монотонна:** $\cos$ спадає на $[0,\pi]$ і зростає на $[\pi,2\pi]$. Тому $V([0,x])=1-\cos x$ при $x\le\pi$ і $2+(1+\cos x)=3+\cos x$ при $x\ge\pi$ — *(IV, 9; 22) без стрибків і теорема 83₂*.
> 2. **Повна варіація:** $V(2\pi)=4$.
> 3. **$W=V-\cos$:** $1-2\cos x$ на $[0,\pi]$ (зростає від $-1$ до $3$) і $3$ на $[\pi,2\pi]$.
>
> **Відповідь:** $V=4$, $W$ як вище. Тест `test_problem1_cos_jordan`.
>
> ![[an.04.09-task-cos.svg]]

^task-cos

### Задача 2. Варіація векторної функції — довжина кола

Знайдіть повну варіацію $M(t)=(\cos t,\sin t)$ на $[0,2\pi]$ в евклідовій нормі і в нормі $\|x\|_1=|x_1|+|x_2|$.

> [!solution]- Розв'язок
> 1. **Евклідова:** $\sum_\Delta$ — периметр вписаного многокутника, супремум — довжина кола $2\pi$. Крива ліпшицева з константою 1, тож $V\le2\pi$. Правильні $n$-кутники дають $2n\sin(\pi/n)\to2\pi$ — *теорема 85, крива неперервна*.
> 2. **$\ell^1$:** у цій нормі $V(M)=V(\cos)+V(\sin)=4+4=8$ — *виноска до теореми 86*.
> 3. **Еквівалентність:** $2\pi\le8\le\sqrt2\cdot2\pi$ — *$\|x\|_2\le\|x\|_1\le\sqrt2\|x\|_2$*.
>
> **Відповідь:** $2\pi$ і $8$. Тест `test_problem2_circle_length`.

^task-circle

### Задача 3. Невизначений інтеграл змішаної міри

Нехай $\mu=0.3\,\delta_{(0)}+0.7\,e^{-x}\mathbf 1_{x>0}\,dx$. Знайдіть невизначений інтеграл $M(x)=\int_{-1}^xd\mu$, його стрибки і $P(0\le X<1)=\int_0^1d\mu$.

> [!solution]- Розв'язок
> 1. **Формула:** при $x\le0$ $M(x)=\mu([-1,x[)=0$ (атом 0 у $[-1,0[$ не входить). При $x>0$ $M(x)=0.3+0.7(1-e^{-x})$.
> 2. **Стрибок:** $M(0+0)-M(0)=0.3=\mu(\{0\})$ — *теорема 83*. Інших стрибків немає.
> 3. **Інтеграл:** $\int_0^1d\mu=M(1)-M(0)=0.3+0.7(1-e^{-1})\approx0.7425$ — *(IV, 9; 4)*.
>
> **Відповідь:** $M$ як вище, неперервна зліва; $\int_0^1d\mu\approx0.7425$. Тест `test_problem3_mixed_cdf`; рисунок — у розділі «Ймовірність».

^task-cdf

### Задача 4. Варіація зі стрибками

Обчисліть $V(]0,3[;M)$ для $M(x)=x^2$ на $]0,1[$, $M(1)=3$, $M(x)=3-x$ на $]1,2[$, $M(x)=5+x$ на $[2,3[$.

> [!solution]- Розв'язок
> За (IV, 9; 22) з $a_0=0,a_1=1,a_2=2,a_3=3$:
> 1. **Інтервали монотонності:** $]0,1[$: $|1-0|=1$; $]1,2[$: $|1-2|=1$; $]2,3[$: $|8-7|=1$.
> 2. **Точка 1:** $|M(1)-M(1-0)|+|M(1+0)-M(1)|=|3-1|+|2-3|=3$ — значення $3$ «виступає» над обома границями.
> 3. **Точка 2:** $|M(2)-M(2-0)|+|M(2+0)-M(2)|=|7-1|+0=6$.
>
> **Відповідь:** $V=1+1+1+3+6=12$. Тест `test_eq22_piecewise_monotone`.

^task-jumps


### Задача 5. Довжина арки циклоїди

Знайдіть довжину шляху $M(t)=(t-\sin t,\,1-\cos t)$, $t\in[0,2\pi]$, і криволінійну абсцису $s(t)$ з початком 0.

> [!solution]- Розв'язок
> 1. **Густина:** $M$ — невизначений інтеграл від $\vec p(t)=(1-\cos t,\sin t)$, $\|\vec p\|=\sqrt{2-2\cos t}=2|\sin(t/2)|$.
> 2. **Наслідок теореми 87:** $s(t)=\int_0^t2\sin(\tau/2)\,d\tau=4(1-\cos(t/2))$ при $t\in[0,2\pi]$ — *(IV, 9; 35)*.
> 3. **Довжина:** $s(2\pi)=8$. Натуральна параметризація: $t=2\arccos(1-s/4)$. У точках повернення $t=0,2\pi$ швидкість $\|\vec p\|=0$, але шлях спрямлюваний і $s$ строго зростає.
>
> **Відповідь:** довжина 8, $s(t)=4(1-\cos(t/2))$. Тест `test_problem5_cycloid_length`.

^task-cycloid

### Задача 6. Похідна міра «сходинок»

Знайдіть похідну міру $dM$ і повну варіацію $V([0,3];M)$ для $M(x)=\lceil x\rceil+x^2/2$ на $[0,3]$.

> [!solution]- Розв'язок
> 1. **Неперервність зліва:** $\lceil x\rceil$ неперервна зліва (при $x\downarrow n$ стрибає вгору *після* $n$), тож теорема 88 застосовна.
> 2. **Стрибки:** $M(n+0)-M(n)=1$ при $n=0,1,2$ — *теорема 83: атоми $\delta_{(0)},\delta_{(1)},\delta_{(2)}$*. У точці 3 стрибок теж є, але він не входить у $[0,3[$.
> 3. **Неперервна частина:** $x\,dx$. Отже, на $[0,3[$ маємо $dM=\delta_{(0)}+\delta_{(1)}+\delta_{(2)}+x\,dx$.
> 4. **Варіація:** $dM\ge0$, тож $|dM|=dM$ і $V([0,3];M)=dM([0,3[)=3+9/2=7.5=M(3)-M(0)$ — *(IV, 9; 36); $M$ зростає*.
>
> **Відповідь:** $dM=\delta_{(0)}+\delta_{(1)}+\delta_{(2)}+x\,dx$ на $[0,3[$, $V=7.5$. Тест `test_problem6_derivative_measure_of_ceiling`.

^task-ceil

### Задача 7. Задача Коші для $y''=f$

Розв'яжіть $y''=\cos x$, $y(0)=1$, $y'(0)=2$ без окремого інтегрування двічі — однією формулою.

> [!solution]- Розв'язок
> 1. **Наслідок 1 теореми 91, $m=2$:** $y(x)=y(0)+xy'(0)+\int_0^x(x-\xi)\cos\xi\,d\xi$ — *(IV, 9; 46)*.
> 2. **Інтеграл:** частинами (54) з $u=x-\xi$, $v=\sin\xi$: $\int_0^x(x-\xi)\cos\xi\,d\xi=[(x-\xi)\sin\xi]_0^x+\int_0^x\sin\xi\,d\xi=1-\cos x$.
> 3. **Перевірка:** $y''=\cos x$, $y(0)=1+0+0=1$, $y'(0)=2+\sin0=2$.
>
> **Відповідь:** $y=2+2x-\cos x$. Тест `test_problem7_cauchy_problem`.

^task-cauchy

### Задача 8. Скільки членів Тейлора для $e$

Знайдіть найменше $m$, для якого многочлен Тейлора степеня $m$ функції $e^x$ у нулі гарантовано наближає $e$ з похибкою $<10^{-6}$ за оцінкою (51). Чи справді $m-1$ не досить?

> [!solution]- Розв'язок
> 1. **Оцінка (51):** $|R_m(1)|\le\sup_{[0,1]}|e^x|\cdot\frac{1}{(m+1)!}=\frac e{(m+1)!}$.
> 2. **Підбір:** $e/9!\approx7.5\cdot10^{-6}$, $e/10!\approx7.5\cdot10^{-7}$ — тож $m+1=10$, $m=9$.
> 3. **Точність оцінки:** залишок $R_8(1)=\int_0^1\frac{(1-t)^8}{8!}e^t\,dt\ge\frac1{9!}\approx2.8\cdot10^{-6}>10^{-6}$ — *(50) з $e^{\theta}\ge1$* — тож $m=8$ справді не досить.
>
> **Відповідь:** $m=9$. Тест `test_problem8_exp_taylor_degree`.

^task-exp

### Задача 9. Інтегрування частинами зі стрибками

На $[0,3]$ нехай $\mu=dx$, $\nu=\delta_{(1)}+\delta_{(2)}$, $M(x)=x$, $N(x)=\nu([0,x[)$. Обчисліть $\int_0^3M\,d\nu$ безпосередньо і за формулою (55).

> [!solution]- Розв'язок
> 1. **Безпосередньо:** $\int_0^3x\,d\nu=1+2=3$.
> 2. **Умова теореми:** $\mu$ не має атомів — спільних точкових мас немає.
> 3. **За (55):** $N(x)=0$ на $[0,1]$, $1$ на $]1,2]$, $2$ на $]2,3]$ (неперервна зліва — *теорема 83*). $M(3)N(3)-M(0)N(0)=6$, $\int_0^3N\,dx=0+1+2=3$. Отже, $6-3=3$.
>
> **Відповідь:** 3 — обидва способи. Тест `test_problem9_stieltjes_by_parts`.

^task-stieltjes

### Задача 10. Довжина астроїди

Знайдіть довжину астроїди $M(t)=(\cos^3t,\sin^3t)$, $t\in[0,2\pi]$, і точки, де теорема 89₂ не дає дотичної.

> [!solution]- Розв'язок
> 1. **Похідна:** $\overrightarrow{M'}=3\sin t\cos t(-\cos t,\sin t)$, $\|\overrightarrow{M'}\|=3|\sin t\cos t|=\frac32|\sin2t|$.
> 2. **Наслідок 2 теореми 89:** $s(2\pi)=\int_0^{2\pi}\frac32|\sin2t|\,dt=\frac32\cdot4=6$ — *(40₂)*.
> 3. **Особливі точки:** $M'=0$ при $t=k\pi/2$ — чотири вістря. Там умова $\overrightarrow{M'}(t_0)\ne0$ порушена, і в цих точках напівдотичні з двох боків збігаються, як у вістрі $(t^2,t^3)$.
>
> **Відповідь:** 6; вістря в $(\pm1,0)$, $(0,\pm1)$. Тест `test_problem10_astroid_length`.

^task-astroid


### Задача 11. Степені на півосі

При яких $p\in\mathbb R$, $q>0$ збігається $\int_0^{\to\infty}\frac{x^p}{1+x^q}dx$? Чи можна писати $\int_{[0,+\infty[}$? Обчисліть інтеграл при $p=0$, $q=2$.

> [!solution]- Розв'язок
> 1. **Біля нуля:** $\frac{x^p}{1+x^q}\sim x^p$, і за наслідком 1 теореми 97 потрібно $p>-1$.
> 2. **На нескінченності:** $\sim x^{p-q}$, потрібно $q-p>1$.
> 3. **Абсолютність:** підінтегральна функція додатна, тож збіжність абсолютна, і це інтеграл Лебега — *теорема 97*: писати $\int_{[0,+\infty[}$ можна.
> 4. **Значення:** $\int_0^\infty\frac{dx}{1+x^2}=[\operatorname{arctg}x]_0^{\to\infty}=\frac\pi2$. Загалом $\frac\pi{q\sin(\pi(p+1)/q)}$ (лишки або бета-функція).
>
> **Відповідь:** $-1<p<q-1$; $\pi/2$. Тест `test_problem11_power_rational`.
>
> ![[an.04.09-task-powers.svg]]

^task-powers

### Задача 12. Хвіст за Абелем

Доведіть, що $\int_1^{\to\infty}\frac{\cos x}x\,dx$ збігається, але не абсолютно. Знайдіть $c$, після якого хвіст $\int_c^{\to\infty}$ гарантовано менший за $10^{-3}$.

> [!solution]- Розв'язок
> 1. **Абель:** $u=1/x$ спадає до 0, $U(c)=1/c$; $v=\cos x$, $\lvert\sigma_{c,d}\rvert=\lvert\sin d-\sin c\rvert\le2$ — *критерій Абеля*.
> 2. **Оцінка (79):** $\Big\lvert\int_c^{\to\infty}\frac{\cos x}x\Big\rvert\le\frac2c$; $c=2000$ досить.
> 3. **Не абсолютно:** $\lvert\cos x\rvert\ge\cos^2x=\frac{1+\cos2x}2$, а $\int\frac{dx}{2x}=\infty$, тоді як $\int\frac{\cos2x}{2x}$ збігається.
>
> **Відповідь:** $c=2000$ (насправді хвіст $=\lvert\mathrm{Ci}(c)\rvert\approx\lvert\sin c\rvert/c$). Тест `test_problem12_abel_tail_cosine`.

^task-abel

### Задача 13. Головне значення з експонентою

Обчисліть v.p.$\int_{-1}^2\frac{e^x}x\,dx$.

> [!solution]- Розв'язок
> 1. **Лоран:** $\frac{e^x}x=\frac1x+\frac{e^x-1}x$, $c_{-1}=1$, $g=\frac{e^x-1}x$ — неперервна (в нулі 1).
> 2. **(94):** v.p. $=\ln\frac{2-0}{0-(-1)}+\int_{-1}^2\frac{e^x-1}x\,dx=\ln2+\int_{-1}^2\frac{e^x-1}x\,dx$.
> 3. **Через Ei:** це $\mathrm{Ei}(2)-\mathrm{Ei}(-1)\approx4.954+0.219=5.174$, де $\mathrm{Ei}$ — інтегральна показникова функція (сама визначена як v.p.).
>
> **Відповідь:** $\mathrm{Ei}(2)-\mathrm{Ei}(-1)\approx5.174$. Тест `test_problem13_pv_exp_over_x`.

^task-pv

### Задача 14. Сохоцький для косинуса

Знайдіть $\lim_{y\to0\pm}\int_{-\pi/2}^{\pi}\frac{\cos x}{x+iy}dx$.

> [!solution]- Розв'язок
> 1. **Умова теореми 101:** $\cos$ диференційовна в нулі.
> 2. **v.p.:** на $[-\pi/2,\pi/2]$ функція $\frac{\cos x}x$ непарна, тож внесок v.p. — нуль. Лишається $\int_{\pi/2}^\pi\frac{\cos x}x\,dx=\mathrm{Ci}(\pi)-\mathrm{Ci}(\pi/2)\approx-0.546$.
> 3. **(98):** $\cos0=1$, отже границя $=\mathrm{Ci}(\pi)-\mathrm{Ci}(\pi/2)\mp i\pi$.
>
> **Відповідь:** $\mathrm{Ci}(\pi)-\mathrm{Ci}(\pi/2)\mp i\pi\approx-0.546\mp3.142i$. Тест `test_problem14_sokhotski_cosine`.

^task-sokhotski

## Перевірка

- [ ] Формули й формулювання зі сканів: [[#^verify-p682|с. 682–694]], [[#^verify-p694|с. 694–706]], [[#^verify-87|(IV, 9; 23)]], [[#^verify-88-2|теорема 88₂]], [[#^verify-p706|с. 706–720]], [[#^verify-p720|с. 720–728]], [[#^verify-p728|с. 728–735]], [[#^verify-p736|с. 736–741]], [[#^verify-46|(IV, 9; 46)]], [[#^verify-terms|термінологія]].
- [ ] Кроки доведень: [[#^proof-82|теорема 82]], [[#^proof-83|теорема 83]], [[#^proof-84|теорема 84]], [[#^proof-lem-1|лема 1]], [[#^proof-lem-2|лема 2]], [[#^proof-84-2|теорема 84₂]], [[#^proof-85|теорема 85]], [[#^proof-86|теорема 86]], [[#^proof-87|теорема 87]], [[#^proof-88|теорема 88]], [[#^proof-cor-88|наслідок с. 701]], [[#^proof-88-2|теорема 88₂]], [[#^proof-89|теорема 89]], [[#^proof-cor-89-1|наслідок 1 теореми 89]], [[#^proof-89-2|теорема 89₂]], [[#^proof-91|теорема 91]], [[#^proof-cor-91-3|наслідок 3 і порівняння з гл. III]], [[#^proof-92|теорема 92]]; обґрунтування мінімальності довжини після [[#^thm-length|властивостей 1°–2°]].
- [ ] Прогалини: [[#^gap-lem-2|вставка точки в лемі 2]], [[#^gap-88|скінченновимірність у теоремі 88]], [[#^gap-cor-90-2|міра в наслідку 2 теореми 90]].
- [ ] Частина 4: доведення [[#^proof-93|теореми 93]], [[#^proof-94|94]], [[#^proof-97|97]], [[#^proof-cor-97|наслідків 97]], [[#^proof-cor-98|критерію Абеля]], [[#^proof-100|100]], [[#^proof-101|101]]; прогалини [[#^gap-93|область $f$ у теоремі 93]], [[#^gap-cor-98|$M'N$ у (81₃)]], [[#^gap-100|$f_1$/$f_2$ у теоремі 100]], [[#^gap-101|знак $\delta$-члена]]; вправи 8–10, задачі 11–14.
- [ ] Наші доповнення: розбір випадків теореми 81, таблиця контрприкладів (зокрема $\ell^2$ до теореми 86), вправи 1–7, задачі 1–10, приклад $x^2\sin(1/x^2)$ до зауваження 3°, контрприклад до форми Лагранжа для векторних функцій.

## Відкриті питання

- #q Шварц пише, що абсолютно збіжні невласні інтеграли «не представляют никакого интереса». Але в $\mathbb R^n$ немає природного порядку «наближення до межі», і умовно збіжні кратні інтеграли залежать від вичерпування. Як тоді влаштовано v.p. у $\mathbb R^n$ (вирізання куль $|x|\ge\delta$ — с. 739) і чому для ядер Кальдерона — Зигмунда він існує?
- #q Теорема 101 вимагає гельдерівості $f$ у нулі. Яка точна умова існування v.p.$\int f/x$ для неперервних $f$ (Діні: $\int_0\frac{\omega(t)}t\,dt<\infty$ для модуля неперервності)? Чи вона ж — точна умова збіжності в (98)?
- #q Перетворення Гільберта обмежене в $L^p$, $1<p<\infty$ (Рісс), але не в $L^1$ і $L^\infty$. Як це видно з (94)–(96)?
- #q Шварц бере конвенцію $[a,b[$ (неперервність зліва), mathlib і ймовірнісники — $]a,b]$ (неперервність справа, `StieltjesFunction`). У теоремі 92 спільні атоми заборонені — тож конвенція там не грає ролі. Чи є місце, де вибір Шварца реально зручніший? Загальна формула зі спільними атомами: $\int M_-\,dN+\int N_+\,dM$ (ліва й права границі) — чи виводиться вона тим самим розбиттям квадрата?
- #q Теорема 90 у Шварца — для банахового $\vec E$ без жодних умов (Бохнер-інтегровні функції). Чи правильно це для довільного банахового простору (так — для інтеграла Бохнера), і як це узгоджується з тим, що ліпшицева функція в $L^1$ може бути ніде не диференційовна (наслідок 1, п. 2 — лише скінченновимірний)?
- #q Наслідок с. 701 (Ліпшиц ⇔ обмежена густина) у Шварца — лише для скінченновимірного $E$. У банахових просторах без властивості Радона — Нікодима (наприклад, $L^1$, $c_0$) ліпшицева $M\colon[0,1]\to E$ може ніде не бути диференційовною. Чи з'явиться в Шварца ця тонкість, коли дійде до диференціювання мір (§10)?
- #q Теорема 86, п. 1 хибна в нескінченній вимірності (приклад у $\ell^2$). Що тоді правильно: чи збігається BV у банаховому просторі зі «слабкою BV» ($\langle\vec\ell,M\rangle$ BV для кожного функціонала) — і як це пов'язано з векторними мірами обмеженої варіації і напівваріації з §04.02?
