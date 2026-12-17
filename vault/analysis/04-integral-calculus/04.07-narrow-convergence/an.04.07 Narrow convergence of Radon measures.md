---
type: section
node: an.04.07
src: "schwartz-1 с. 630–657"
created: 2026-12-17
tags: [section]
---

# §04.07 Широка збіжність мір Радона

*Narrow (vague) convergence of Radon measures* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.06 Image (push-forward) of a measure|§04.06]]

Джерело: Шварц, «Анализ», т. 1, с. 630–645 (до пункту «Компактні підмножини простору $\mathscr C_K(X)$»). Частина 2 — с. 645–657: теорема 66, збіжність до міри Дірака, вузька збіжність мір скінченної норми. Сторінки: `uv run mathkit pages schwartz-1 630 645`.

> [!en] In a nutshell
> When does $\vec\mu_n\to\vec\mu$? **Norm** convergence $\|\vec\mu_n-\vec\mu\|\to0$ (or **local** norm convergence $\|\vec\mu_n-\vec\mu\|_K\to0$ for every compact $K$) is natural, but *far too strong*: $\|\delta_{(a_n)}-\delta_{(a)}\|=2$ even as $a_n\to a$. The right notion is **narrow convergence** (Schwartz: *широкая сходимость*; in modern English usually *vague* convergence, since test functions have compact support): $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ for every $\varphi\in\mathscr C(X)$ — simple convergence of the measures as functions on $\mathscr C(X)$.
> - **Examples:** $\delta_{(a_n)}\to\delta_{(a)}$; translations $\tau_{h_n}\mu\to\tau_h\mu$ (uniform continuity of compactly supported $\varphi$); images $H_n\mu\to H\mu$ when $H_n\to H$ pointwise (dominated convergence); Riemann sums (IV, 7; 3) $\to dx/(b-a)$. Norm convergence of densities $p_n\mu\to p\mu$ follows from dominated convergence (IV, 7; 1).
> - **Riemann integrability w.r.t. $\mu\ge0$:** the upper Riemann integral is $\inf\mu(\varphi)$ over *continuous* majorants $\varphi$. For $\mu=dx$ it agrees with the step-function version of §1, but for $\mu=dx+\delta$ and $f=\chi_{]0,1]}$ the two give 1 and 2. **Theorem 62:** $\mu_n\to\mu$ narrowly, $f$ Riemann-integrable w.r.t. the *limit* $\mu$ (and measurable for each $\mu_n$) ⇒ $\int f\,d\mu_n\to\int f\,d\mu$. **Theorem 63 (Lebesgue's criterion):** $f$ is $\mu$-Riemann-integrable ⇔ its discontinuity set is $\mu$-null. **Corollary 2:** $\mu(\partial A)=0$ ⇒ $\mu_n(A)\to\mu(A)$ (portmanteau). **Theorem 64** (exercise): on $\mathbb R$, convergence on intervals with null endpoints implies narrow convergence.
> - **Theorem 65 (Banach–Steinhaus)**, via the **Baire lemma**: pointwise convergent continuous linear maps on a *Banach* space have uniformly bounded norms, the limit is continuous linear, and convergence is uniform on compact sets. **Corollary 1:** narrowly convergent measures have bounded $\|\mu_n\|_K$, and $\mu_n(\varphi)\to\mu(\varphi)$ uniformly on compacts of $\mathscr C_K(X)$ (not on the unit ball). **Corollary 2:** $\varphi_n\to\varphi$ uniformly with supports in one compact ⇒ $\mu_n(\varphi_n)\to\mu(\varphi)$.

## Навіщо цей розділ

У §§1–6 міра була одна. Тепер з'являються послідовності мір, і питання «що означає $\mu_n\to\mu$» виявляється змістовним. Відповідь Шварца — [[Vague convergence of measures|*широка збіжність*]]: $\mu_n(\varphi)\to\mu(\varphi)$ для кожної пробної функції. Це головна топологія на мірах у всьому сучасному аналізі. Центральна гранична теорема, закон великих чисел для емпіричних мір, апроксимація інтеграла квадратурною формулою, наближення одиниці згортками, границі середнього поля в нейромережах і частинкові методи — усе це твердження про широку збіжність.

Друга половина розділу — про те, *що можна вивести* з широкої збіжності. З одного боку, інтеграли від розривних функцій: тут природно виникає інтеграл Рімана відносно довільної міри, і закривається прогалина §1 — [[an.04.01 Riemann integral on the line#^gap-lebesgue-criterion|критерій Лебега]] (теорема 63). З другого боку, рівномірність: [[Banach-Steinhaus theorem|теорема Банаха — Штейнгауза]] каже, що поточкова збіжність на банаховому просторі автоматично дає обмеженість норм і рівномірність на компактах. Шварц називає її однією з найглибших і найплідніших теорем сучасного аналізу.

Що варто винести:
1. Збіжність за нормою — надто сильна ($\|\delta_{(a_n)}-\delta_{(a)}\|=2$), поточкова на $\mathscr C(X)$ — якраз така, як треба.
2. Інтеграл Рімана відносно $\mu$ означується через **неперервні** мажоранти, і тоді атом на розриві робить функцію неінтегровною.
3. $\mu(\text{розриви }f)=0$ ⇔ $f$ інтегровна за Ріманом відносно $\mu$ ⇒ $\mu_n(f)\to\mu(f)$.
4. Банах — Штейнгауз: поточково ⇒ обмежено ⇒ рівномірно на компактах. Повнота суттєва.

## Розбір (частина 1, с. 630–645)

### Збіжність за нормою і локальна збіжність за нормою (с. 630–632)

Найпростіша ідея: $\vec\mu_n\to\vec\mu$, якщо $\|\vec\mu_n-\vec\mu\|\to0$. Але [[an.04.02 Radon measures on a locally compact space#^def-radon|норма міри Радона]] може бути нескінченною, тож це не справжня норма на всьому просторі мір.

> [!def] Локальна збіжність за нормою · с. 631 · *Local convergence in norm*
> Послідовність мір $\vec\mu_n$ на $X$ зі значеннями в $\vec E$ **збігається** до граничної міри $\vec\mu$ (*локально за нормою*), якщо для кожного компакта $K\subset X$ маємо $\|\vec\mu_n-\vec\mu\|_K\to0$. Рівносильно: для кожного $K$ функції $\vec\mu_n$ на $\mathscr C(X)$ збігаються до $\vec\mu$ рівномірно на одиничній кулі $\mathscr C_K(X)$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона, локальні норми $\|\mu\|_K$]] · [[an.04.02 Radon measures on a locally compact space#^def-vector-measure|векторна міра]]

^def-local-norm

> [!thm] Приклад: густини · с. 631–632 · *Densities converge locally in norm*
> Нехай $\mu\ge0$ фіксована, $\vec p_n$ локально $\mu$-інтегровні, $\vec p_n\to\vec p$ просто $\mu$-майже скрізь, і $\|\vec p_n(x)\|\le g(x)$ з фіксованою локально $\mu$-інтегровною $g\ge0$. Тоді $\vec p_n\mu\to\vec p\mu$ локально за нормою.
>
> *Спирається на:* [[an.04.05 Multiplying a measure by a function (densities)|міра з густиною]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема Лебега 35]]

^ex-densities

> [!proof]- Доведення
> 1. **Оцінка норми:** для компакта $K$
> $$\|\vec\mu_n-\vec\mu\|_K\le\int_K\|\vec p_n-\vec p\|\,d\mu\qquad(\text{IV},7;1)$$
> — *норма міри з густиною, [[an.04.05 Multiplying a measure by a function (densities)|§04.05]]*.
> 2. **Збіжність інтеграла:** $\|\vec p_n-\vec p\|\to0$ $\mu$-м. с. і мажорується $2g$, інтегровною на $K$. Отже, права частина $\to0$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]]*. ∎ Тест `test_local_norm_convergence_densities`.

^proof-ex-densities

Попри природність, означення **надто жорстке**. Якщо $a_n\to a$, $a_n\ne a$, то $\|\delta_{(a_n)}-\delta_{(a)}\|=2$ ([[an.04.02 Radon measures on a locally compact space#^thm-atomic|норма атомарної міри]]). Тож міри Дірака не збігаються, хоча мали б.

### Широка збіжність (с. 632–634)

> [!def] Широка збіжність · с. 632 · *Narrow (vague) convergence*
> $\vec\mu_n$ **широко збігається** до $\vec\mu$, якщо для кожної $\varphi\in\mathscr C(X)$ маємо $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ в $\vec E$. Якщо $\mu_n$ дійсні (або $\ge0$), то такою ж буде $\mu$. Як функції на $\mathscr C(X)$, міри збігаються **просто** (поточково); тому широку збіжність часто називають простою. Локальна збіжність за нормою тягне широку.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-ck|простір $\mathscr C(X)$]] · [[#^def-local-norm|локальна збіжність за нормою]]

^def-narrow

Виноска Шварца варта уваги. У [[an.02.15 Common function spaces. Pointwise and uniform convergence|§2.15]] проста збіжність функцій виявилася надто слабкою, і довелося ввести рівномірну. Тут навпаки: рівномірна (за нормою) надто сильна, і доводиться повертатися до простої.

> [!thm] Приклади 1°–4° · с. 632–634 · *Dirac, translations, images, Riemann sums*
> 1. $a_n\to a$ ⇒ $\delta_{(a_n)}\to\delta_{(a)}$ широко.
> 2. $X$ — скінченновимірний афінний простір, $\vec h_n\to\vec h$ ⇒ $\tau_{\vec h_n}\vec\mu\to\tau_{\vec h}\vec\mu$ широко (для будь-якої $\vec\mu$):
> $$\big(\tau_{\vec h_n}\vec\mu-\tau_{\vec h}\vec\mu\big)(\varphi)=\int\big(\varphi(x+\vec h_n)-\varphi(x+\vec h)\big)\,d\vec\mu(x).\qquad(\text{IV},7;2)$$
> 3. $H_n\colon X\to Y$ неперервні, $H_n\to H$ просто, $H$ неперервне, $\mu\ge0$ скінченної норми ⇒ $H_n\mu\to H\mu$ широко.
> 4. $X=[a,b]$:
> $$\mu_n=\frac1{n+1}\Big(\delta_{(a)}+\delta_{(a+\frac{b-a}n)}+\dots+\delta_{(a+k\frac{b-a}n)}+\dots+\delta_{(b)}\Big)\qquad(\text{IV},7;3)$$
> широко збігається до $dx/(b-a)$.
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[an.04.06 Image (push-forward) of a measure#^def-image|образ міри]] · [[an.04.06 Image (push-forward) of a measure#^def-notation|зсув міри]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34|теорема 34]] · [[an.04.01 Riemann integral on the line#^thm-sums|суми Рімана]]

^ex-1-4

> [!proof]- Доведення
> 1. **1°:** $\delta_{(a_n)}(\varphi)=\varphi(a_n)\to\varphi(a)$ — *неперервність $\varphi$*.
> 2. **2°, носії:** якщо $K_0=\operatorname{supp}\varphi\subset B(a_0,R_0)$ і $p=\sup\|\vec h_n\|$, то носії $x\mapsto\varphi(x+\vec h_n)$ лежать у компакті $B(a_0,R_0+p)$ — *$\vec h_n$ обмежені як збіжна послідовність*.
> 3. **2°, рівномірна неперервність:** $\varphi$ неперервна з компактним носієм ⇒ рівномірно неперервна на $X$. На компакті $B(a_0,R_0+1)$ це [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|теорема Гейне — Кантора]] (з $\eta\le1$). Якщо $x',x''$ не обидві в $B(a_0,R_0)$ і $\|x'-x''\|\le\eta$, то обидві поза $K_0$, і $\varphi(x')=\varphi(x'')=0$.
> 4. **2°, висновок:** $\|\vec h_n-\vec h\|\le\eta$ ⇒ $|\varphi(x+\vec h_n)-\varphi(x+\vec h)|\le\varepsilon$ для всіх $x$. Тож $\tau_{-\vec h_n}\varphi\to\tau_{-\vec h}\varphi$ в $\mathscr C_K(X)$, а $\vec\mu$ неперервна на $\mathscr C_K(X)$ — *[[an.04.02 Radon measures on a locally compact space#^def-radon|означення міри Радона]]*.
> 5. **3° (і 2° для $\mu\ge0$):** $\varphi(H_n(x))\to\varphi(H(x))$ просто, $|\varphi\circ H_n|\le|||\varphi|||$, і стала інтегровна, бо $\|\mu\|<\infty$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]], [[an.04.06 Image (push-forward) of a measure#^def-image|(IV, 6; 4)]]*. Рівномірна збіжність тут не потрібна.
> 6. **4°:** $\mu_n(\varphi)$ — сума Рімана для $\varphi$ на рівномірному розбитті, тож вона прямує до $\frac1{b-a}\int_a^b\varphi\,dx$ — *[[an.04.01 Riemann integral on the line#^cor-mean-value|формула про середнє (IV, 1; 40)]]*. ∎ Тести `test_example1_dirac`, `test_example2_translation`, `test_example3_images`, `test_example4_riemann_sums`; Lean `Atlas.An0407.example1_dirac`, `Atlas.An0407.example2_translate`, `Atlas.An0407.example3_images`.

^proof-ex-1-4

![[an.04.07-dirac-norm-vs-narrow.svg]]

![[an.04.07-riemann-sums-anim.webp]]

> [!gap] Що дає норма в 3°
> Шварц обмежується $\|\mu\|<\infty$ «для простоти» і згадує, що можна було б припускати щось на кшталт власних відображень. Без скінченності норми твердження хибне. Приклад: $\mu=dx$ на $\mathbb R$, $H_n(x)=x/n\to H\equiv0$. Тоді $H_n\mu=n\,dx$ (за [[an.04.06 Image (push-forward) of a measure|(IV, 6; 28)]]), $H_n\mu(\varphi)=n\int\varphi\to\infty$, а $H\mu$ навіть не міра Радона ($H$ не власне, а $\|dx\|=\infty$).

^gap-ex-3

### Інтеграл Рімана відносно міри (с. 634–637)

Чи можна з широкої збіжності вивести $\int\vec f\,d\vec\mu_n\to\int\vec f\,d\vec\mu$ для $f\notin\mathscr C(X)$? Не для довільної $f$: $\delta_{(a_n)}\to\delta_{(a)}$, але $f(a_n)\not\to f(a)$, якщо $f$ розривна в $a$. Отже, потрібен клас функцій, і Шварц будує його для дійсних мір $\mu\ge0$.

> [!def] Верхній інтеграл Рімана відносно $\mu$ · с. 635 · *Upper Riemann integral w.r.t. a measure*
> Нехай $\mu\ge0$ — дійсна міра Радона на $X$, $f\ge0$ — дійсна, обмежена, з компактним носієм. **Верхній інтеграл Рімана** $\int^{*R}f\,d\mu$ — точна нижня грань $\mu(\varphi)$ по всіх $\varphi\in\mathscr C(X)$, що мажорують $f$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-positive|додатна міра]] · [[an.04.01 Riemann integral on the line#^def-upper|верхній інтеграл Рімана в §1]]

^def-upper-riemann

У §1 мажорували *ступінчастими* функціями, бо інших інтегралів тоді не було. Для $\mu=dx$ обидва означення збігаються (с. 635–636). Неперервна мажоранта $\varphi$ дає $\int^{*R_1}f\le\mu(\varphi)$, тож $\int^{*R_1}\le\int^{*R_2}$. Навпаки, ступінчасту $g\ge f$ з $\int g\le\int^{*R_1}f+\frac\varepsilon2$ можна зрізати в неперервну $\varphi\ge g$: кожна сходинка $g_i\chi_{]a_i,b_i[}$ продовжується лінійно на проміжки довжини $\varepsilon/4MN$. Звідси $\mu(\varphi)\le\int g+\frac\varepsilon2$.

Для довільної $\mu$ на $\mathbb R$ означення **розходяться**. Приклад Шварца: $\mu=dx+\delta$, $f=\chi_{]0,1]}$. Через ступінчасті функції $\int^{*R_1}f\,d\mu=\int f\,d\mu=1$: $f$ сама ступінчаста, а $\delta_0(f)=0$. Через неперервні — будь-яка $\varphi\ge f$ має $\varphi(0)\ge1$ (неперервність у $0$ і $f=1$ на $]0,1]$), отже $\mu(\varphi)=\int\varphi\,dx+\varphi(0)\ge1+1$, і $\int^{*R_2}f\,d\mu=2$. Шварц обирає неперервні мажоранти: вони працюють на будь-якому локально компактному $X$ і дають теореми 62–63.

![[an.04.07-upper-riemann.svg]]

> [!def] $\mu$-інтегровність за Ріманом · с. 636–637 · *Riemann μ-integrable function*
> Обмежена $\vec f$ з компактним носієм і значеннями в банаховому $\vec F$ **$\mu$-інтегровна за Ріманом**, якщо існує послідовність $\vec f_n\in\mathscr C(X)\otimes\vec F$ (неперервні розкладні функції з компактним носієм) з $\int^{*R}\|\vec f-\vec f_n\|\,d\mu\to0$. Тоді $\vec f$ інтегровна за Лебегом, і її інтеграл Рімана збігається з інтегралом Лебега. Кожна $\varphi\in\mathscr C(X)$ інтегровна за Ріманом. Інтегровні за Ріманом функції обов'язково обмежені.
>
> *Спирається на:* [[#^def-upper-riemann|верхній інтеграл Рімана]] · [[an.04.02 Radon measures on a locally compact space#^def-decomposable|розкладні функції]] · [[an.04.03 Extension of a positive measure. Lebesgue theory|інтеграл Лебега]]

^def-riemann-integrable

Зауваження Шварца: на $\mathbb R$ *правильна* функція не обов'язково інтегровна за Ріманом відносно $\mu$. Це спростовує [[an.04.01 Riemann integral on the line#^cor-regulated|наслідок 2 теореми 8]] для $\mu\ne dx$: $\chi_{]0,1]}$ правильна, але для $\mu=dx+\delta$ її верхній інтеграл Рімана 2, а інтеграл Лебега 1.

> [!thm] Теорема 62 · с. 637–638 · *Passing to the limit under narrow convergence*
> Нехай $\mu_n\ge0$ — дійсні міри Радона, що широко збігаються до $\mu$. Нехай $\vec f$ — обмежена, з компактним носієм, зі значеннями в $\vec F$, вимірна для кожної $\mu_n$ і **$\mu$-інтегровна за Ріманом**. Тоді $\int\vec f\,d\mu_n\to\int\vec f\,d\mu$.
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[#^def-riemann-integrable|інтегровність за Ріманом]]

^thm-62

> [!proof]- Доведення
> 1. **Наближення:** існують розкладна неперервна $\vec g$ з компактним носієм і дійсна неперервна $h\ge0$ з компактним носієм такі, що $\|\vec f-\vec g\|\le h$ і $\mu(h)\le\varepsilon/8$ — *означення інтегровності за Ріманом, [[an.04.01 Riemann integral on the line#^rem-criteria|зауваження 2° с. 424]] (зі заміною ступінчастих функцій розкладними)*.
> 2. **$h$ під $\mu_n$:** $\mu_n(h)\to\mu(h)$, тож для $n\ge p$ маємо $|\mu_n(h)-\mu(h)|\le\varepsilon/8$ і $\mu_n(h)\le\varepsilon/4$ — *широка збіжність*.
> 3. **$\vec g$ під $\mu_n$:** $\int\vec g\,d\nu=\sum_i\vec g_i\,\nu(\varphi_i)$ для розкладної $\vec g=\sum\varphi_i\vec g_i$, тож $\int\vec g\,d\mu_n\to\int\vec g\,d\mu$, і для $n\ge q$ маємо $\|\int\vec g\,d\mu_n-\int\vec g\,d\mu\|\le\varepsilon/2$.
> 4. **Трикутник:** для $n\ge\max(p,q)$
> $$\Big\|\int\vec f\,d\mu_n-\int\vec f\,d\mu\Big\|\le\int\|\vec f-\vec g\|\,d\mu_n+\Big\|\int\vec g\,d\mu_n-\int\vec g\,d\mu\Big\|+\int\|\vec g-\vec f\|\,d\mu\le\mu_n(h)+\frac\varepsilon2+\mu(h)\le\varepsilon.$$
> ∎ Тести `test_thm62_convergence`, `test_thm62_needs_riemann_integrability`.

^proof-62

Тонкість, яку Шварц підкреслює: інтегровність за Ріманом потрібна лише відносно **граничної** міри $\mu$. Від $\mu_n$ вимагається тільки вимірність, щоб $\int\vec f\,d\mu_n$ мав сенс у сенсі Лебега.

> [!thm] Теорема 63 (критерій Лебега) · с. 638–640 · *Lebesgue's criterion for Riemann μ-integrability*
> Обмежена $\vec f$ з компактним носієм на $X$ зі значеннями в $\vec F$ $\mu$-інтегровна за Ріманом тоді й лише тоді, коли множина її точок розриву має $\mu$-міру (Лебега) нуль.
>
> *Спирається на:* [[#^def-riemann-integrable|інтегровність за Ріманом]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin|критерій Лузіна]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2|теорема 39₂]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc|напівнеперервні функції]]

^thm-63

**Коливання.** На околі $\mathscr V$ точки $a$ коливання $\omega(\vec f;\mathscr V)=\sup_{x,y\in\mathscr V}\|\vec f(x)-\vec f(y)\|$, у точці — $\omega(\vec f;a)=\inf_{\mathscr V}\omega(\vec f;\mathscr V)$. Це те саме, що [[an.03.02 Real functions of a real variable. One-sided continuity#^def-first-kind|коливання з §3.2]] для правильних функцій. $\vec f$ неперервна в $a$ ⇔ $\omega(\vec f;a)=0$.

> [!proof]- Доведення
> **⇒ (1°).**
> 1. **Наближення:** нехай $\vec g$, $h$ — як у теоремі 62: $\|\vec f-\vec g\|\le h$, $\mu(h)\le\varepsilon$.
> 2. **Коливання $\vec f$ контролює $h$:** $\omega(\vec f;a)\le\omega(\vec g;a)+\omega(\vec f-\vec g;a)=\omega(\vec f-\vec g;a)$ — *$\vec g$ неперервна*. На околі $\mathscr V$ маємо $\|(\vec f-\vec g)(x)-(\vec f-\vec g)(y)\|\le h(x)+h(y)$. Отже $\omega(\vec f-\vec g;a)\le2h(a)$ — *$h$ неперервна*.
> 3. **Множини $A_\alpha$:** $A_\alpha=\{\omega(\vec f;x)\ge\alpha\}\subset\{h\ge\alpha/2\}$, тож $\mu^*(A_\alpha)\le2\varepsilon/\alpha$ — *нерівність Чебишова для $h\ge0$*. Оскільки $\varepsilon$ довільне, $\mu(A_\alpha)=0$.
> 4. **Усі розриви:** множина розривів — $\bigcup_k A_{1/k}$, зліченне об'єднання нульових.
>
> **⇐ (2°).**
> 5. **Вимірність:** нехай $A$ — множина розривів, $\mu(A)=0$. Для компакта $K$ і $\delta>0$ є відкрита $\mathscr O\supset A$ з $\mu(\mathscr O)\le\delta$. На компакті $K_\delta=K\cap\complement\mathscr O$ функція $\vec f$ неперервна (на $X$), тож і її звуження; $\mu(K-K_\delta)\le\delta$. Отже $\vec f$ задовольняє [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin|критерій Лузіна]], вимірна, а обмежена з компактним носієм — інтегровна за Лебегом.
> 6. **Неперервне наближення:** є розкладна неперервна $\vec g$ з компактним носієм, $\|\vec f-\vec g\|=h$, $\int h\,d\mu\le\varepsilon/2$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]*.
> 7. **Верхня обвідна:** $h^*(\mathscr V)=\sup_{x\in\mathscr V}h(x)$, $h^*(a)=\inf_{\mathscr V}h^*(\mathscr V)$. Тоді $h^*\ge h$ напівнеперервна зверху. $h^*=h$ там, де $h$ неперервна, тобто $\mu$-м. с. (бо $\vec g$ неперервна, а розриви $\vec f$ — $\mu$-нульові). Отже $\int h\,d\mu=\int h^*\,d\mu$.
> 8. **Неперервна мажоранта:** нехай $k\in\mathscr C(X)$ мажорує $h^*$. Тоді $k-h^*\ge0$ напівнеперервна знизу, і $\int(k-h^*)\,d\mu=\sup\mu(\psi)$ по $\psi\in\mathscr C(X)$, $0\le\psi\le k-h^*$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2|теорема 39₂]]*. Отже $\int h^*\,d\mu=\inf\mu(\varphi)$ по неперервних $\varphi=k-\psi\ge h^*$.
> 9. **Висновок:** є $\varphi\in\mathscr C(X)$, $\varphi\ge h^*\ge h=\|\vec f-\vec g\|$, з $\mu(\varphi)\le\int h\,d\mu+\varepsilon/2\le\varepsilon$, тобто $\int^{*R}\|\vec f-\vec g\|\,d\mu\le\varepsilon$. ∎ Тести `test_thm63_lebesgue_criterion`, `test_oscillation`, `test_dx_riemann_definitions_agree`.

^proof-63

Обчислювальний підсумок доведення: для $f\ge0$ верхній інтеграл Рімана дорівнює $\int f^*\,d\mu$ ($f^*$ — верхня обвідна), а нижній — $\int f_*\,d\mu$. Різниця — $\int\omega(f;\cdot)\,d\mu$ на множині розривів (функції `riemann_upper`, `riemann_lower`).

![[an.04.07-oscillation.svg]]

> [!thm] Наслідки 1–3 · с. 640 · *Sets with null boundary; Riemann integrability w.r.t. dx*
> 1. Частина $A\subset X$ з компактним замиканням має $\mu$-інтегровну за Ріманом характеристичну функцію ⇔ її межа має $\mu$-міру нуль.
> 2. Якщо $\mu_n\ge0$ широко збігаються до $\mu$, а $A$ — частина $X$ з компактним замиканням, вимірна для всіх $\mu_n$, і $\mu(\dot A)=0$, то $\mu_n(A)\to\mu(A)$.
> 3. Якщо міри $\mu_n$ на $\mathbb R$ широко збігаються до $dx$, а обмежена з компактним носієм $\varphi$ вимірна для всіх $\mu_n$ і інтегровна за Ріманом відносно $dx$, то $\int\varphi\,d\mu_n\to\int\varphi\,dx$.
>
> *Спирається на:* [[#^thm-62|теорема 62]] · [[#^thm-63|теорема 63]]

^cor-62-63

> [!proof]- Доведення
> 1. **Наслідок 1:** $\chi_A$ стала (1) в околі кожної внутрішньої точки і стала (0) в околі кожної зовнішньої. Тож її розриви — рівно межа $\dot A$; далі [[#^thm-63|теорема 63]].
> 2. **Наслідки 2, 3:** [[#^thm-62|теорема 62]] для $f=\chi_A$ (через наслідок 1) і для $\varphi$ відповідно. ∎ Тести `test_cor2_sets`, `test_cor2_needs_null_boundary`; Lean `Atlas.An0407.cor2_null_frontier` (портманто для ймовірнісних мір).

^proof-cor-62-63

![[an.04.07-boundary.svg]]

> [!thm] Теорема 64 · с. 640–641 · *Narrow convergence on ℝ from intervals*
> Нехай $\mu_n\ge0$ — міри Радона на $\mathbb R$. Якщо для кожного обмеженого $[a,b]$ з $\mu(\{a\})=\mu(\{b\})=0$ маємо $\mu_n([a,b])\to\mu([a,b])$, то $\mu_n\to\mu$ широко.
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[an.04.01 Riemann integral on the line#^thm-regulated|рівномірне наближення ступінчастими]]

^thm-64

Шварц лишає теорему як вправу; розв'язок — у [[#^ex-thm64|вправі 1]].

### Банах — Штейнгауз (с. 641–645)

Друге питання: чи можна знайти множини $\mathscr A$ функцій, на яких $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ *рівномірно*? Одинична куля $\mathscr C_K(X)$ не годиться: на ній рівномірна збіжність — це збіжність за нормою. Потрібні менші множини, і відповідь дає загальна теорема функціонального аналізу.

> [!thm] Лема (теорема Бера) · с. 641–642 · *Baire category theorem*
> Нехай $E$ — повний метричний простір, $\mathscr O_0,\mathscr O_1,\dots$ — відкриті щільні в $E$ множини. Тоді $A=\bigcap_n\mathscr O_n$ (уже не обов'язково відкрита) теж щільна в $E$. Рівносильно: зліченне об'єднання замкнених множин з порожньою внутрішністю має порожню внутрішність; зокрема, $\ne E$.
>
> *Спирається на:* [[an.02.11 Complete metric spaces|повний метричний простір]]

^lemma-baire

> [!proof]- Доведення
> 1. **Мета:** для довільної відкритої $\Omega\ne\varnothing$ показати $\Omega\cap A\ne\varnothing$.
> 2. **Перша куля:** $\mathscr O_0$ щільна ⇒ $\Omega\cap\mathscr O_0\ne\varnothing$, і вона відкрита ⇒ є замкнена куля $B_0=B(a_0,\delta_0)\subset\Omega\cap\mathscr O_0$.
> 3. **Індукція:** $\mathscr O_n$ щільна, $\mathring B_{n-1}$ відкрита ⇒ є замкнена $B_n=B(a_n,\delta_n)\subset\mathring B_{n-1}\cap\mathscr O_n$ з $\delta_n\le1/n$.
> 4. **Коші:** $a_{n+p}\in B_n$ ⇒ $d(a_{n+p},a_n)\le1/n$.
> 5. **Границя:** $E$ повний ⇒ $a_n\to a$. Оскільки $a_{n+p}\in B_n$ і $B_n$ замкнена, $a\in B_n\subset\Omega\cap\mathscr O_n$ для всіх $n$. Отже $a\in\Omega\cap A$ — *[[an.02.11 Complete metric spaces|повнота]]*.
> 6. **Двоїсте формулювання:** доповнення до відкритої щільної — замкнена з порожньою внутрішністю. ∎ Lean `Atlas.An0407.baire`.

^proof-baire

Неповний простір цієї властивості не має: $\mathbb Q$ — зліченне об'єднання одноточкових множин, кожна з яких замкнена в $\mathbb Q$ і має порожню внутрішність.

![[an.04.07-baire.svg]]

> [!thm] Теорема 65 (Банах — Штейнгауз) · с. 641–644 · *Banach–Steinhaus theorem (uniform boundedness)*
> Нехай $u_n$ — неперервні лінійні відображення банахового простору $\vec E$ у нормований $\vec F$, і $u_n\to u$ просто. Тоді:
> 1. норми $\|u_n\|$ обмежені однією сталою $M$;
> 2. $u$ лінійна й неперервна, $\|u\|\le M$;
> 3. $u_n\to u$ рівномірно на кожному компакті $\mathscr A\subset\vec E$.
>
> *Спирається на:* [[#^lemma-baire|лема Бера]] · [[an.02.13 Normed vector spaces and Banach spaces#^def-banach|банахів простір]] · [[Bounded linear operator|неперервні лінійні відображення]]

^thm-65

> [!proof]- Доведення
> 1. **Множини $F_k$:** $F_k=\{x:\|u_n(x)\|\le k\ \forall n\}=\bigcap_nF_{n,k}$ — замкнені, бо кожна $F_{n,k}=\{\|u_n(x)\|\le k\}$ замкнена — *неперервність $u_n$*.
> 2. **Покриття:** $\bigcup_kF_k=E$, бо для кожного $x$ послідовність $u_n(x)$ збігається, отже обмежена — *[[an.02.11 Complete metric spaces#^thm-cauchy-bounded|збіжна послідовність обмежена]]*.
> 3. **Бер:** $E$ повний ⇒ деяка $F_k$ має непорожню внутрішність: $B(a,\rho)\subset F_k$ — *[[#^lemma-baire|лема Бера]]*.
> 4. **Оцінка норми:** для $\|x\|\le\rho$ і всіх $n$: $\|u_n(x)\|\le\|u_n(x+a)\|+\|u_n(a)\|\le2k$ — *лінійність*. Отже $\|u_n\|\le2k/\rho=:M$. Зауважимо: тут знадобилась лише поточкова обмеженість, не збіжність.
> 5. **Границя:** $u(x+y)=\lim u_n(x+y)=u(x)+u(y)$, $u(kx)=ku(x)$. З $\|u_n(x)\|\le M\|x\|$ граничним переходом $\|u(x)\|\le M\|x\|$.
> 6. **Рівномірність на компакті:** $\mathscr A$ компактний ⇒ покривається скінченною кількістю куль радіуса $\varepsilon/3M$ з центрами $a_i\in\mathscr A$. Для кожного $i$ є $p_i$ з $\|u_n(a_i)-u(a_i)\|\le\varepsilon/3$ при $n\ge p_i$ (IV, 7; 16).
> 7. **Трикутник:** $p=\max p_i$; для $x\in\mathscr A$ на відстані $<\varepsilon/3M$ від $a_i$ і $n\ge p$:
> $$\|u_n(x)-u(x)\|\le\|u_n(x)-u_n(a_i)\|+\|u_n(a_i)-u(a_i)\|+\|u(a_i)-u(x)\|\le M\frac\varepsilon{3M}+\frac\varepsilon3+M\frac\varepsilon{3M}=\varepsilon.\qquad(\text{IV},7;17)$$
> ∎ Тести `test_thm65_needs_completeness`, `test_cor1_bounded_norms`; Lean `Atlas.An0407.thm65_bounded`, `Atlas.An0407.thm65_limit`, `Atlas.An0407.thm65_limit_apply`.

^proof-65

Шварц підкреслює: це одна з рідкісних теорем, де повним має бути **вихідний** простір. Без повноти висновок хибний. На $c_{00}$ (фінітні послідовності з нормою $\sup$) функціонали $u_n(x)=n\,x_n$ прямують до нуля в кожній точці (для фінітного $x$ рано чи пізно $x_n=0$), але $\|u_n\|=n$.

> [!thm] Наслідки 1–2 · с. 644 · *Bounded local norms; uniformity on compacts; moving test functions*
> 1. Якщо $\vec\mu_n$ широко збігаються до $\vec\mu$, то для кожного компакта $K$ норми $\|\vec\mu_n\|_K$ рівномірно обмежені. Якщо $\mathscr A$ — компакт простору $\mathscr C_K(X)$, то $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ рівномірно по $\varphi\in\mathscr A$.
> 2. Якщо $\vec\mu_n\to\vec\mu$ широко, а $\varphi_n\in\mathscr C(X)$ рівномірно збігаються до $\varphi$ і мають носії в одному компакті $K$, то $\vec\mu_n(\varphi_n)\to\vec\mu(\varphi)$.
>
> *Спирається на:* [[#^thm-65|теорема 65]] · [[an.04.02 Radon measures on a locally compact space#^def-ck|$\mathscr C_K(X)$ — банахів]]

^cor-65

> [!proof]- Доведення
> 1. **Наслідок 1:** $\mathscr C_K(X)$ з нормою $|||\cdot|||$ — банахів простір (с. 447), а звуження $\vec\mu_n$ на нього — неперервні лінійні відображення в $\vec E$, що збігаються просто. Застосовуємо [[#^thm-65|теорему 65]].
> 2. **Наслідок 2:** $\|\vec\mu_n\|_K\le M$ за наслідком 1, $\varphi_n\to\varphi$ в $\mathscr C_K(X)$, і
> $$\vec\mu_n(\varphi_n)-\vec\mu(\varphi)=\vec\mu_n(\varphi_n-\varphi)+(\vec\mu_n(\varphi)-\vec\mu(\varphi)).\qquad(\text{IV},7;17_2)$$
> Другий доданок $\to0$ за широкою збіжністю, перший за нормою $\le M\,|||\varphi_n-\varphi|||\to0$. ∎ Тести `test_cor1_uniform_only_on_compacts`, `test_cor2_moving_test_functions`, `test_cor2_needs_common_compact`; Lean `Atlas.An0407.cor2_moving`.

^proof-cor-65

Як упізнати компакти в $\mathscr C_K(X)$ — тема наступного пункту (теорема 66, частина 2). Найважливіший приклад — теорема Арцела — Асколі: рівностепенево неперервні рівномірно обмежені функції з носієм у $K$. Наприклад, множина 1-ліпшицевих $\varphi$ з $|\varphi|\le1$. На ній $\delta_{(1/n)}\to\delta_{(0)}$ рівномірно з похибкою $1/n$, а на одиничній кулі похибка весь час 2.

![[an.04.07-banach-steinhaus.svg]]

![[an.04.07-uniform-compact.svg]]

> [!verify] с. 630–645
> Звірте: означення збіжності за нормою і виноску про нескінченну норму; означення локальної збіжності за нормою; приклад з густинами і (IV, 7; 1); «оно, вообще говоря, слишком жестко», $\|\delta_{(a_n)}-\delta_{(a)}\|=2$; означення широкої збіжності, «простой сходимостью», виноску про §15 гл. II; приклади 1°–4°, (IV, 7; 2), (IV, 7; 3), доведення рівномірної неперервності ($B(a_0,R_0+1)$, $0<\eta\le1$), умову «мера $\ge0$ на $X$ с конечной нормой» і виноску про власні відображення; означення верхнього інтеграла Рімана відносно $\mu$; доведення збігу для $dx$ ($a'=a-\varepsilon/4MN$, $b'=b+\varepsilon/4MN$); приклад $\mu=dx+\delta$, $\chi_{]0,1]}$: 1 і 2; означення $\mu$-інтегровності за Ріманом через $\mathscr C(X)\otimes\vec F$; зауваження про наслідок 2 теореми 8; теорему 62 і доведення ($\varepsilon/8$, $\varepsilon/4$, $\varepsilon/2$); зауваження після неї; теорему 63 і доведення (коливання, $A_\alpha$, $2\varepsilon/\alpha$, Лузін, теорема 32, $h^*$, теорема 39₂); наслідки 1–3; теорему 64 («в качестве упражнения»); теорему 65, лему Бера і її доведення, двоїсте формулювання, приклад $\mathbb Q$; доведення теореми 65 ($F_{n,k}$, $2k/\rho$, (IV, 7; 16), (IV, 7; 17)); наслідки 1–2 і (IV, 7; 17₂), виноску про нескінченновимірність $\mathscr C_K(X)$.

^verify-p630-narrow

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| локальна збіжність за нормою (IV, 7; 1) | мажоранта $g$ | $p_n=n\chi_{]0,1/n[}$: $p_n\to0$ м. с., але $\|p_n\,dx\|_{[0,1]}=1$ |
| приклад 3°: $H_n\mu\to H\mu$ | $\|\mu\|<\infty$ | $\mu=dx$, $H_n(x)=x/n$: $H_n\mu(\varphi)=n\int\varphi\to\infty$ |
| теорема 62 | $f$ інтегровна за Ріманом відносно **граничної** $\mu$ | $\delta_{(1/n)}\to\delta_{(0)}$, $f=\chi_{]0,1]}$: $1\not\to0$ |
| наслідок 2 теореми 63 | $\mu(\dot A)=0$ | $A=]0,1]$, та сама послідовність |
| теорема 65 (обмеженість норм) | $\vec E$ повний | $c_{00}$, $u_n(x)=nx_n$ |
| наслідок 1: рівномірно | $\mathscr A$ компактна | одинична куля $\mathscr C_K$: $\sup|\delta_{(1/n)}(\varphi)-\delta_{(0)}(\varphi)|=2$ |
| наслідок 1 (контрапозиція): широка збіжність ⇒ $\|\mu_n\|_K$ обмежені | — | $\mu_n=n(\delta_{(1/n)}-\delta_{(0)})$: $\mu_n(\varphi)\to\varphi'(0)$ на $C^1$, але $\mu_n(\sqrt{|x|})=\sqrt n$ |
| наслідок 2 | носії в одному компакті | $\varphi_n=\frac1n\cdot$шапочка радіуса $n^2$: $\varphi_n\to0$ рівномірно, $\int\varphi_n\,dx=n$ |

## Застосування

### Ймовірність і статистика

> [!app] Слабка збіжність розподілів
> Збіжність за розподілом випадкових величин — це широка збіжність їхніх законів (для ймовірнісних мір тестові функції з компактним носієм можна замінити обмеженими неперервними; це «вузька» збіжність частини 2). Центральна гранична теорема, Муавр — Лаплас ([[#^cor-62-63|наслідок 2]]: $P(a<Z_n\le b)\to\Phi(b)-\Phi(a)$, бо межі мають гауссову міру 0) і закон великих чисел для емпіричних мір (Варадараджан) — це теореми про широку збіжність. Теорема 63 — точна умова, коли граничний перехід працює для розривних статистик (квантилі, індикатори подій).

### Machine learning і Scientific ML

> [!ml] Метрики на розподілах, середнє поле, частинки
> Генеративні моделі (GAN, дифузійні, flow matching) вчаться наближати розподіл даних, тобто будують $\mu_n\to\mu$ широко. Wasserstein-GAN міряє відстань $W_1=\sup$ по 1-ліпшицевих $\varphi$ — рівномірну похибку на компакті тестових функцій з [[#^cor-65|наслідку 1]]. Теорія середнього поля (mean-field) для широких нейромереж описує нейрони як частинки, а емпірична міра параметрів збігається широко до розв'язку рівняння типу Васерштайн-градієнтного потоку. У Scientific ML частинкові методи (SPH, Монте-Карло для рівнянь Больцмана і Фоккера — Планка) — це атомарні наближення густини, збіжні широко. Похибка для гладких спостережуваних контролюється модулем неперервності.

### Чисельні методи

> [!app] Квадратури і теорема Пойа
> Квадратурна формула — атомарна міра $Q_n=\sum w_k\delta_{(x_k)}$, а збіжність $Q_n(f)\to\int f$ для всіх неперервних $f$ — широка збіжність. Банах — Штейнгауз дає **теорему Пойа**: вона рівносильна збіжності на многочленах (щільна множина) разом з $\sup_n\sum|w_k|<\infty$. Звідси розбіжність Ньютона — Котеса високих порядків і збіжність Гаусса ([[#^task-polya|задача 2]]). Та сама схема — збіжність інтерполяційних процесів, рядів Фур'є (розбіжність у точці для неперервної функції — класичне застосування принципу рівномірної обмеженості).

### Фізика і сигнали

> [!app] Дельта-функції як границі
> Точкові заряди й маси, імпульсні відгуки, дискретизація сигналу — це $\delta$-міри як широкі границі гладких густин ([[#^task-mollifier|задача 4]]). Гребінка Дірака $\frac1n\sum\delta_{(k/n)}$ широко збігається до $dx$ — суми Рімана (приклад 4°), тобто вибірка сигналу на густій сітці відтворює інтеграли від нього. Теорема 62 пояснює, чому вибірка розривного сигналу не зобов'язана давати правильні середні, якщо розриви несуть масу граничної міри.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| збіжність за нормою | convergence in norm | сходимость по норме | convergence en norme |
| локальна збіжність за нормою | local convergence in norm | локальная сходимость по норме | convergence locale en norme |
| широка збіжність | vague (narrow, weak-*) convergence | широкая сходимость | convergence vague |
| проста збіжність | simple (pointwise) convergence | простая сходимость | convergence simple |
| верхній інтеграл Рімана | upper Riemann integral | верхний интеграл Римана | intégrale supérieure de Riemann |
| $\mu$-інтегровна за Ріманом | Riemann μ-integrable | μ-интегрируемая по Риману | μ-intégrable au sens de Riemann |
| коливання функції | oscillation | колебание функции | oscillation |
| лема (теорема) Бера | Baire category theorem | лемма (теорема) Бэра | théorème de Baire |
| теорема Банаха — Штейнгауза | Banach–Steinhaus (uniform boundedness) theorem | теорема Банаха — Штейнгауза | théorème de Banach-Steinhaus |
| порожня внутрішність | empty interior | пустая внутренность | intérieur vide |

> [!verify] Термінологія
> Зі скану: «сходимостью по норме», «локальной сходимостью по норме», «широко сходится», «простой сходимостью», «Верхним интегралом Римана», «μ-интегрируема по Риману», «колебанием функции», «Теорема Бэра», «Банаха — Штейнгауза», «пустую внутренность». Шварцове «широкая» відповідає французькому *vague*. «Узкая сходимость» (*étroite*, англ. *narrow*) з'явиться в частині 2 для мір скінченної норми. Англійські терміни в таблиці — сучасні відповідники, не з книги.

^verify-terms

## Код і тести

- `src/mathkit/core/narrow_convergence.py`:
  - атомарні міри: `dirac`, `apply_atomic`, `norm_atomic`, `sub_atomic`, `translate_atomic`, `image_atomic`, `mass_on`; суми Рімана (IV, 7; 3) `riemann_atoms`, `mean_value`;
  - інтеграл Рімана відносно міри: `usc_envelope`, `lsc_envelope`, `riemann_upper`, `riemann_lower`, приклад с. 636 `step_upper_dx_plus_delta`, `majorant_family`; коливання `oscillation`, `oscillation_at`, `discontinuity_mass`;
  - Банах — Штейнгауз: `difference_quotient`, `c00_functional`, `unit_ball_gap`, `lipschitz_gap`, `spreading_bumps`, `sequence_apply`;
  - задачі: `w1_to_uniform`, `newton_cotes_weights` (точно, `Fraction`), `gauss_atoms`, `runge`, `binomial_interval`, `normal_interval`, `mollifier_apply`.
- Тести: `tests/theorems/test_an_04_07_narrow_convergence.py` (30; hypothesis — центри й радіуси пробних функцій, межі інтервалів; контрприклад на кожну умову).
- Рисунки: `src/mathkit/figures/analysis/an_04_narrow_convergence.py` (11; дві webp-анімації — суми Рімана і згладжувальне ядро).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/NarrowConvergence.lean`
> - приклади 1°–3°: `Atlas.An0407.example1_dirac`, `Atlas.An0407.uniformContinuous_of_compact_support`, `Atlas.An0407.example2_translate`, `Atlas.An0407.example3_images`;
> - наслідок 2 теореми 63 (портманто): `Atlas.An0407.cor2_null_frontier`;
> - лема Бера: `Atlas.An0407.baire`; теорема 65: `Atlas.An0407.thm65_bounded`, `Atlas.An0407.thm65_limit`, `Atlas.An0407.thm65_limit_apply`; (IV, 7; 17₂): `Atlas.An0407.cor2_moving`.

## Вправи

**1.** Доведіть теорему 64.

> [!solution]-
> 1. **Множина «добрих» точок:** $D=\{x:\mu(\{x\})=0\}$. Атомів у $\mu$ на кожному компакті не більш ніж зліченно — *$\sum_{a\in K}\mu(\{a\})\le\mu(K)<\infty$*. Тож $D$ щільна в $\mathbb R$.
> 2. **Обмеженість на компакті:** нехай $\operatorname{supp}\varphi\subset[a,b]$, $a,b\in D$. Тоді $\mu_n([a,b])\to\mu([a,b])$, тож $\mu_n([a,b])\le C$ для всіх $n$.
> 3. **Ступінчасте наближення з добрими вузлами:** $\varphi$ рівномірно неперервна. Розбиття $a=x_0<\dots<x_N=b$ з $x_i\in D$ і дрібністю $\le\eta$ дає ступінчасту $g=\sum\varphi(x_i)\chi_{]x_{i-1},x_i]}$ з $|\varphi-g|\le\varepsilon$ на $[a,b]$ — *щільність $D$*.
> 4. **Збіжність на $g$:** $\mu_n(]x_{i-1},x_i])=\mu_n([x_{i-1},x_i])-\mu_n(\{x_{i-1}\})$. Атом $\mu_n(\{x\})\le\mu_n([x-\eta',x+\eta'])$ з $x\pm\eta'\in D$, а права частина прямує до $\mu([x-\eta',x+\eta'])$, малої при малому $\eta'$ — *$x\in D$*. Тож $\mu_n(g)\to\mu(g)$.
> 5. **Трикутник:** $|\mu_n(\varphi)-\mu(\varphi)|\le\varepsilon\mu_n([a,b])+|\mu_n(g)-\mu(g)|+\varepsilon\mu([a,b])\le\varepsilon(2C+1)$ при великих $n$. ∎

^ex-thm64

**2.** Покажіть, що для $\mu=dx+\delta_0$ функція $\chi_{[0,1]}$ (замкнений відрізок) теж не інтегровна за Ріманом відносно $\mu$, а $\chi_{[1/2,1]}$ — інтегровна. Обчисліть верхній і нижній інтеграли.

> [!solution]-
> Розриви $\chi_{[0,1]}$ — $\{0,1\}$, $\mu(\{0,1\})=1\ne0$ ⇒ не інтегровна (теорема 63). $f^*=\chi_{[0,1]}$, $f_*=\chi_{]0,1[}$: верхній $=1+1=2$, нижній $=1+0=1$. Для $\chi_{[1/2,1]}$ розриви $\{1/2,1\}$ мають $\mu$-міру 0, інтеграл $=1/2$. Тест `test_thm63_lebesgue_criterion`.

**3.** Доведіть, що непорожній повний метричний простір без ізольованих точок незліченний.

> [!solution]-
> Якби $E=\{x_1,x_2,\dots\}$, то $E=\bigcup\{x_n\}$. Кожна $\{x_n\}$ замкнена і має порожню внутрішність (бо $x_n$ не ізольована: кожна куля навколо $x_n$ містить інші точки). Це суперечить двоїстому формулюванню [[#^lemma-baire|леми Бера]]. Зокрема, $\mathbb R$ незліченна, а канторова множина — теж. ∎

**4.** Нехай $\mu_n\to\mu$ широко і $\varphi\in\mathscr C(X)$. Доведіть, що $\mu_n(\varphi(\cdot-h_n))\to\mu(\varphi(\cdot-h))$ на $\mathbb R^d$ при $h_n\to h$.

> [!solution]-
> $\varphi_n=\varphi(\cdot-h_n)\to\varphi(\cdot-h)$ рівномірно (приклад 2°), і носії лежать в одному компакті — *$h_n$ обмежені*. Застосовуємо [[#^cor-65|наслідок 2]]. ∎ Lean `Atlas.An0407.cor2_moving` (абстрактна форма).

## Задачі

### Задача 1. Емпірична міра і відстань Васерштайна

$X_1,\dots,X_n$ — незалежні рівномірні на $[0,1]$, $\mu_n=\frac1n\sum\delta_{(X_i)}$. Покажіть, що $W_1(\mu_n,dx)=\int_0^1|F_n(x)-x|\,dx$, обчисліть його точно для $n$ рівновіддалених точок $\frac{2k-1}{2n}$ і перевірте порядок $n^{-1/2}$ для випадкової вибірки.

> [!solution]- Розв'язок
> 1. **Формула:** на прямій $W_1(\mu,\nu)=\int|F_\mu-F_\nu|\,dx$ (транспорт за монотонною перестановкою, [[an.04.06 Image (push-forward) of a measure|§04.06]]). За Канторовичем — Рубінштейном це $\sup|\mu(\varphi)-\nu(\varphi)|$ по 1-ліпшицевих $\varphi$ — рівномірна похибка на компакті тестових функцій ([[#^cor-65|наслідок 1]]).
> 2. **Рівновіддалені точки:** $|F_n(x)-x|$ — «пилка» з $n$ зубцями висоти $\frac1{2n}$ на відрізках довжини $\frac1n$, площа кожного $\frac1{4n^2}$; разом $\frac1{4n}$.
> 3. **Випадкова вибірка:** $\mathbb E\,W_1\sim c/\sqrt n$ з $c=\mathbb E\int|B^0(t)|\,dt=\sqrt{\pi/32}\approx0{,}31$ ($B^0$ — броунівський міст; $\mathbb E|B^0(t)|=\sqrt{2t(1-t)/\pi}$).
>
> ![[an.04.07-task-empirical.svg]]
>
> **Відповідь:** $\frac1{4n}$ для регулярної сітки; $\approx0{,}31/\sqrt n$ для випадкової вибірки. Тест `test_task_empirical_w1`.

### Задача 2. Теорема Пойа

Квадратура $Q_n(f)=\sum_kw_k^{(n)}f(x_k^{(n)})$ на $[-1,1]$ точна на многочленах степеня $\le n$. Доведіть: $Q_n(f)\to\int_{-1}^1f$ для **всіх** $f\in C[-1,1]$ ⇔ $\sup_n\sum_k|w_k^{(n)}|<\infty$. Перевірте для Ньютона — Котеса і Гаусса.

> [!solution]- Розв'язок
> 1. **Функціонали:** $Q_n$ — неперервні лінійні на банаховому $C[-1,1]$, $\|Q_n\|=\sum|w_k|$ (норма атомарної міри).
> 2. **⇒:** збіжність для всіх $f$ — поточкова збіжність, тож $\|Q_n\|$ обмежені — *[[#^thm-65|теорема 65]]*.
> 3. **⇐:** на многочленах $Q_n(p)=\int p$ для $n\ge\deg p$. Для $f$ і $\varepsilon$ візьмемо $p$ з $\|f-p\|\le\varepsilon$ (Вейєрштрасс). Тоді $|Q_n(f)-\int f|\le\|Q_n\|\varepsilon+0+2\varepsilon$ — як у [[#^cor-65|(IV, 7; 17₂)]].
> 4. **Гаусс:** усі ваги додатні, $\sum|w|=\sum w=Q_n(1)=2$ — збігається.
> 5. **Ньютон — Котес:** з $n=8$ з'являються від'ємні ваги, $\sum|w|$ росте експоненційно ($\approx117$ при $n=16$, $>10^4$ при $n=24$). За Банахом — Штейнгаузом існує неперервна $f$, на якій $Q_n(f)$ розбігається. Практично її видно вже на функції Рунге.
>
> ![[an.04.07-task-polya.svg]]
>
> **Відповідь:** Гаусс збігається на всьому $C[-1,1]$, Ньютон — Котес — ні. Тести `test_task_polya_quadrature`, `test_task_newton_cotes_exact_weights`.

^task-polya

### Задача 3. Муавр — Лаплас як наслідок 2

$S_n\sim\mathrm{Bin}(n,p)$, $Z_n=(S_n-np)/\sqrt{np(1-p)}$. Доведіть, знаючи широку збіжність законів $Z_n$ до $N(0,1)$, що $P(a<Z_n\le b)\to\Phi(b)-\Phi(a)$, і оцініть похибку чисельно для $p=0{,}3$, $]a,b]=]-1;1{,}5]$.

> [!solution]- Розв'язок
> 1. **Межа:** $\partial\,]a,b]=\{a,b\}$, гауссова міра точок нуль. За [[#^cor-62-63|наслідком 2]] маємо $\mu_n(]a,b])\to\mu(]a,b])$.
> 2. **Чому не можна інакше:** $\chi_{]a,b]}\notin\mathscr C(X)$, і широка збіжність сама по собі нічого не гарантує на індикаторах. Потрібна саме теорема 62 з інтегровністю за Ріманом відносно **граничної** міри. Для граничного біноміального закону (атомарного) твердження хибне, коли $a$ чи $b$ — атом.
> 3. **Чисельно:** похибка порядку $1/\sqrt n$ (ґратковий ефект; поправка на неперервність $\pm\frac12$ його прибирає): $\approx0{,}03$ при $n=10$, $\approx0{,}003$ при $n=10^4$.
>
> **Відповідь:** $\Phi(1{,}5)-\Phi(-1)\approx0{,}7745$; похибка $O(n^{-1/2})$. Тест `test_cor2_sets`; рисунок — [[#^proof-cor-62-63|після наслідків 1–3]].

### Задача 4. Згладжувальне ядро

$\rho_\varepsilon(x)=\frac1\varepsilon\max(0,1-|x|/\varepsilon)$. Доведіть, що $\rho_\varepsilon\,dx\to\delta_0$ широко при $\varepsilon\to0$, оцініть похибку для $L$-ліпшицевої $\varphi$ і обчисліть її точно для $\varphi=\sqrt{|x|}$.

> [!solution]- Розв'язок
> 1. **Широка збіжність:** $\big|\int\varphi\rho_\varepsilon-\varphi(0)\big|=\big|\int(\varphi(x)-\varphi(0))\rho_\varepsilon(x)\,dx\big|\le\omega(\varphi;\varepsilon)$ — *$\int\rho_\varepsilon=1$, $\rho_\varepsilon\ge0$, носій $[-\varepsilon,\varepsilon]$*.
> 2. **Ліпшицева:** $\le L\int|x|\rho_\varepsilon\,dx=L\varepsilon/3$; рівність на $\varphi=|x|$.
> 3. **$\sqrt{|x|}$:** $2\int_0^\varepsilon\sqrt x(1-x/\varepsilon)\frac{dx}\varepsilon=\frac2\varepsilon\big(\frac23-\frac25\big)\varepsilon^{3/2}=\frac8{15}\sqrt\varepsilon$.
>
> ![[an.04.07-task-mollifier.webp]]
>
> **Відповідь:** $L\varepsilon/3$; $\frac8{15}\sqrt\varepsilon$. Швидкість задає модуль неперервності $\varphi$, а не широка збіжність. Тест `test_task_mollifier`.

^task-mollifier

## Перевірка

- [ ] Звірка: [[#^verify-p630-narrow|с. 630–645]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-ex-densities|густини]], [[#^proof-ex-1-4|приклади 1°–4°]], [[#^proof-62|теорема 62]], [[#^proof-63|теорема 63]], [[#^proof-cor-62-63|наслідки 1–3]], [[#^proof-baire|лема Бера]], [[#^proof-65|теорема 65]], [[#^proof-cor-65|наслідки 1–2]].
- [ ] Прогалина: [[#^gap-ex-3|норма в прикладі 3°]].
- [ ] Наші доповнення: вправа 1 (теорема 64), таблиця контрприкладів, задачі 1–4.

## Відкриті питання

- #q Теорема 62 вимагає $\mu_n\ge0$. Для знакозмінних $\mu_n$ з обмеженими $\|\mu_n\|_K$ (наслідок 1 це гарантує) чи досить інтегровності за Ріманом відносно $|\mu|$, чи потрібна ще якась умова на $|\mu_n|$? Контрприклад: $\mu_n=\delta_{(1/n)}-\delta_{(-1/n)}\to0$ широко, $f=\chi_{]0,1]}$: $\mu_n(f)=1\not\to0$, хоча $f$ інтегровна за Ріманом відносно $\mu=0$. Отже, знак істотний.
- #q Шварцова «широка» — це *vague* (тестові функції з компактним носієм). Чим вона відрізняється від «вузької» для мір скінченної норми? Втрата маси на нескінченності: $\delta_{(n)}\to0$ широко, але не вузько. Чекаємо частину 2.
