---
type: section
node: an.04.07
src: "schwartz-1 с. 630–657"
created: 2026-12-17
tags: [section]
---

# §04.07 Широка збіжність мір Радона

*Narrow (vague) convergence of Radon measures* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.06 Image (push-forward) of a measure|§04.06]]

Джерело: Шварц, «Анализ», т. 1, с. 630–657. Сторінки: `uv run mathkit pages schwartz-1 630 657`. Нотатка у двох частинах. **Частина 1** (с. 630–645): збіжність за нормою, широка збіжність, інтеграл Рімана відносно міри, Банах — Штейнгауз. **Частина 2** (с. 645–657): компакти тестових функцій (теорема 66), збіжність до міри Дірака (теореми 67–68), вузька збіжність мір скінченної норми (теореми 69–72).

> [!en] In a nutshell
> When does $\vec\mu_n\to\vec\mu$? **Norm** convergence $\|\vec\mu_n-\vec\mu\|\to0$ (or **local** norm convergence $\|\vec\mu_n-\vec\mu\|_K\to0$ for every compact $K$) is natural, but *far too strong*: $\|\delta_{(a_n)}-\delta_{(a)}\|=2$ even as $a_n\to a$. The right notion is **vague convergence** (Schwartz: *широкая сходимость*, French *convergence vague*; test functions have compact support): $\vec\mu_n(\varphi)\to\vec\mu(\varphi)$ for every $\varphi\in\mathscr C(X)$ — simple convergence of the measures as functions on $\mathscr C(X)$. Part 2 adds **narrow convergence** (*узкая*, *étroite*): test functions bounded continuous; for probability measures this is weak convergence of distributions.
> - **Examples:** $\delta_{(a_n)}\to\delta_{(a)}$; translations $\tau_{h_n}\mu\to\tau_h\mu$ (uniform continuity of compactly supported $\varphi$); images $H_n\mu\to H\mu$ when $H_n\to H$ pointwise (dominated convergence); Riemann sums (IV, 7; 3) $\to dx/(b-a)$. Norm convergence of densities $p_n\mu\to p\mu$ follows from dominated convergence (IV, 7; 1).
> - **Riemann integrability w.r.t. $\mu\ge0$:** the upper Riemann integral is $\inf\mu(\varphi)$ over *continuous* majorants $\varphi$. For $\mu=dx$ it agrees with the step-function version of §1, but for $\mu=dx+\delta$ and $f=\chi_{]0,1]}$ the two give 1 and 2. **Theorem 62:** $\mu_n\to\mu$ narrowly, $f$ Riemann-integrable w.r.t. the *limit* $\mu$ (and measurable for each $\mu_n$) ⇒ $\int f\,d\mu_n\to\int f\,d\mu$. **Theorem 63 (Lebesgue's criterion):** $f$ is $\mu$-Riemann-integrable ⇔ its discontinuity set is $\mu$-null. **Corollary 2:** $\mu(\partial A)=0$ ⇒ $\mu_n(A)\to\mu(A)$ (portmanteau). **Theorem 64** (exercise): on $\mathbb R$, convergence on intervals with null endpoints implies narrow convergence.
> - **Theorem 65 (Banach–Steinhaus)**, via the **Baire lemma**: pointwise convergent continuous linear maps on a *Banach* space have uniformly bounded norms, the limit is continuous linear, and convergence is uniform on compact sets. **Corollary 1:** narrowly convergent measures have bounded $\|\mu_n\|_K$, and $\mu_n(\varphi)\to\mu(\varphi)$ uniformly on compacts of $\mathscr C_K(X)$ (not on the unit ball). **Corollary 2:** $\varphi_n\to\varphi$ uniformly with supports in one compact ⇒ $\mu_n(\varphi_n)\to\mu(\varphi)$.
> - **Theorem 66:** for compact $A$ and continuous $f\colon A\times B\to C$, $y\mapsto f(\cdot,y)$ is continuous into $(C^A)_{cb}$; hence $\{\varphi(\cdot,t)\}_{t\in T}$ is compact in $\mathscr C_K(X)$, and $\int\varphi(x,t)\,d\vec\mu_n\to\int\varphi(x,t)\,d\vec\mu$ uniformly in $t\in T$.
> - **Convergence to δ (Theorem 67):** $\mu_n\ge0$ and $\mu_n(\mathscr V)\to1$ for every compact neighbourhood $\mathscr V$ of $a$ ⇒ $\mu_n\to\delta_{(a)}$. Approximate identities $|k|^nf(kx)\,dx\to\delta$ (Gauss, Cauchy); $n\chi_{]0,1/n]}dx\to\delta$ explains where the mass goes when dominated convergence fails; $\|\mu_k-\delta\|_K\to2$. **Theorem 68:** nonnegative polynomials $P_n=\frac{e_n}{\sqrt{2\pi}}(1-\frac{e_n^2x^2}{2n})^n$ with $e_n\to\infty$, $e_n/\sqrt n\to0$ give $P_n\,dx\to\delta$ (the road to Weierstrass).
> - **Narrow convergence** of finite-norm measures: $\int\varphi\,d\vec\mu_n\to\int\varphi\,d\vec\mu$ for bounded continuous $\varphi$. **Theorem 69:** norms are bounded (Banach–Steinhaus on $(\mathbb K^X)_{cb}$). **Theorems 69₂–70:** Riemann integrability and the portmanteau for finite measures. **Theorem 71:** for $\mu_n\ge0$, narrow ⇔ vague + $\|\mu_n\|\to\|\mu\|$ — no mass escapes to infinity ($\delta_{(n)}\to0$ vaguely, not narrowly). **Theorem 72:** uniformity over a compact parameter set — e.g. characteristic functions converge uniformly on compacts.

## Навіщо цей розділ

У §§1–6 міра була одна. Тепер з'являються послідовності мір, і питання «що означає $\mu_n\to\mu$» виявляється змістовним. Відповідь Шварца — [[Vague convergence of measures|*широка збіжність*]]: $\mu_n(\varphi)\to\mu(\varphi)$ для кожної пробної функції. Це головна топологія на мірах у всьому сучасному аналізі. Центральна гранична теорема, закон великих чисел для емпіричних мір, апроксимація інтеграла квадратурною формулою, наближення одиниці згортками, границі середнього поля в нейромережах і частинкові методи — усе це твердження про широку збіжність.

Друга половина частини 1 — про те, *що можна вивести* з широкої збіжності. З одного боку, інтеграли від розривних функцій: тут природно виникає інтеграл Рімана відносно довільної міри, і закривається прогалина §1 — [[an.04.01 Riemann integral on the line#^gap-lebesgue-criterion|критерій Лебега]] (теорема 63). З другого боку, рівномірність: [[Banach-Steinhaus theorem|теорема Банаха — Штейнгауза]] каже, що поточкова збіжність на банаховому просторі автоматично дає обмеженість норм і рівномірність на компактах. Шварц називає її однією з найглибших і найплідніших теорем сучасного аналізу.

Частина 2 робить два кроки. Перший — найважливіший приклад широкої збіжності, до міри Дірака: гаусові ядра, ядро Пуассона, згладжувальні функції, многочлени Ландау. На них тримаються згортки, наближення одиниці, теорема Вейєрштрасса і розв'язання рівнянь теплопровідності й Лапласа. Другий — **вузька** збіжність мір скінченної норми, де тестові функції лише обмежені. Різниця між широкою і вузькою — маса, що тікає на нескінченність. Звідси щільність (tightness) і теорема Прохорова в теорії ймовірностей.

Що варто винести:
1. Збіжність за нормою — надто сильна ($\|\delta_{(a_n)}-\delta_{(a)}\|=2$), поточкова на $\mathscr C(X)$ — якраз така, як треба.
2. Інтеграл Рімана відносно $\mu$ означується через **неперервні** мажоранти, і тоді атом на розриві робить функцію неінтегровною.
3. $\mu(\text{розриви }f)=0$ ⇔ $f$ інтегровна за Ріманом відносно $\mu$ ⇒ $\mu_n(f)\to\mu(f)$.
4. Банах — Штейнгауз: поточково ⇒ обмежено ⇒ рівномірно на компактах. Повнота суттєва.
5. Ядра $|k|^nf(kx)\,dx$ з $\int f=1$, $f\ge0$ збігаються до $\delta$ широко, але ніколи за нормою ($\|\mu_k-\delta\|_K\to2$).
6. Вузька збіжність = широка + маса не тікає на нескінченність (для мір $\ge0$). Саме вона — «збіжність за розподілом» у ймовірності.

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

Як упізнати компакти в $\mathscr C_K(X)$ — тема наступного пункту ([[#^thm-66|теорема 66]], частина 2). Найважливіший приклад — теорема Арцела — Асколі: рівностепенево неперервні рівномірно обмежені функції з носієм у $K$. Наприклад, множина 1-ліпшицевих $\varphi$ з $|\varphi|\le1$. На ній $\delta_{(1/n)}\to\delta_{(0)}$ рівномірно з похибкою $1/n$, а на одиничній кулі похибка весь час 2.

![[an.04.07-banach-steinhaus.svg]]

![[an.04.07-uniform-compact.svg]]

> [!verify] с. 630–645
> Звірте: означення збіжності за нормою і виноску про нескінченну норму; означення локальної збіжності за нормою; приклад з густинами і (IV, 7; 1); «оно, вообще говоря, слишком жестко», $\|\delta_{(a_n)}-\delta_{(a)}\|=2$; означення широкої збіжності, «простой сходимостью», виноску про §15 гл. II; приклади 1°–4°, (IV, 7; 2), (IV, 7; 3), доведення рівномірної неперервності ($B(a_0,R_0+1)$, $0<\eta\le1$), умову «мера $\ge0$ на $X$ с конечной нормой» і виноску про власні відображення; означення верхнього інтеграла Рімана відносно $\mu$; доведення збігу для $dx$ ($a'=a-\varepsilon/4MN$, $b'=b+\varepsilon/4MN$); приклад $\mu=dx+\delta$, $\chi_{]0,1]}$: 1 і 2; означення $\mu$-інтегровності за Ріманом через $\mathscr C(X)\otimes\vec F$; зауваження про наслідок 2 теореми 8; теорему 62 і доведення ($\varepsilon/8$, $\varepsilon/4$, $\varepsilon/2$); зауваження після неї; теорему 63 і доведення (коливання, $A_\alpha$, $2\varepsilon/\alpha$, Лузін, теорема 32, $h^*$, теорема 39₂); наслідки 1–3; теорему 64 («в качестве упражнения»); теорему 65, лему Бера і її доведення, двоїсте формулювання, приклад $\mathbb Q$; доведення теореми 65 ($F_{n,k}$, $2k/\rho$, (IV, 7; 16), (IV, 7; 17)); наслідки 1–2 і (IV, 7; 17₂), виноску про нескінченновимірність $\mathscr C_K(X)$.

^verify-p630-narrow

## Розбір (частина 2, с. 645–657)

Друга частина відповідає на два питання, які залишила перша. Перше: *як* виглядають компакти тестових функцій, на яких широка збіжність рівномірна ([[#^cor-65|наслідок 1 теореми 65]])? Друге: що буде, якщо тестувати міри не лише фінітними функціями, а всіма обмеженими неперервними? Друга відповідь — вузька збіжність, головна збіжність теорії ймовірностей. Посередині Шварц розбирає найважливіший приклад широкої збіжності — до міри Дірака.

### Компакти в $\mathscr C_K(X)$: теорема 66 (с. 645–646)

> [!thm] Теорема 66 · с. 645 · *Partial maps of a continuous function*
> Нехай $A$, $B$, $C$ — топологічні простори, $A$ компактний, $C$ метричний, $f\colon A\times B\to C$ неперервне. Для кожного $y\in B$ частинне відображення $f_y\colon x\mapsto f(x,y)$ лежить у $(C^A)_{cb}$. Якщо $y\to b$ у $B$, то $f_y\to f_b$ рівномірно на $A$. Інакше кажучи, $y\mapsto f_y$ — неперервне відображення $B\to(C^A)_{cb}$.
>
> *Спирається на:* [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform|рівномірна збіжність]] · [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel|компактність (скінченні підпокриття)]] · [[an.02.06 Product topology|топологія добутку]]

^thm-66

> [!proof]- Доведення
> 1. **Локально біля $(a,b)$:** зафіксуємо $b$, $\varepsilon>0$ і точку $a\in A$. З неперервності $f$ у $(a,b)$ є відкриті околи $\mathscr U_a\ni a$ і $\mathscr V_a\ni b$ з $d(f(x,y),f(a,b))\le\varepsilon/2$ при $x\in\mathscr U_a$, $y\in\mathscr V_a$ (IV, 7; 18) — *означення неперервності в топології добутку*.
> 2. **Зокрема при $y=b$:** $d(f(x,b),f(a,b))\le\varepsilon/2$ (19), тож за трикутником $d(f(x,y),f(x,b))\le\varepsilon$ на $\mathscr U_a\times\mathscr V_a$ (20).
> 3. **Скінченне підпокриття:** $\{\mathscr U_a\}$ покривають компакт $A$; візьмемо скінченне $(\mathscr U_{a_i})_{i\in I}$ — *[[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel|компактність]]*.
> 4. **Спільний окіл $b$:** $\mathscr V=\bigcap_{i\in I}\mathscr V_{a_i}$ — окіл $b$ як скінченний перетин. Для $y\in\mathscr V$ і будь-якого $x\in A$ (він лежить у деякому $\mathscr U_{a_i}$) маємо (20): $d(f_y,f_b)\le\varepsilon$. ∎ Тести `test_thm66_uniform_on_compact`, `test_thm66_needs_compact_a`; Lean `Atlas.An0407.thm66`.

^proof-66

Якщо $A$ і $B$ обидва метричні компакти, доведення коротше. $f$ рівномірно неперервна на $A\times B$ ([[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|теорема 31 гл. II]]), тож $d(y,b)\le\eta$ дає $d(f(x,y),f(x,b))\le\varepsilon$ одразу для всіх $x$.

Без компактності $A$ теорема хибна. Для $f(x,y)=\sin(xy)$ на $A=[0,\infty)$ частинні функції $f_y$ при $y\ne b$ рано чи пізно розходяться по фазі на $\pi$. Тоді $\sup_A|f_y-f_b|=2$, хоч яким близьким буде $y$ до $b$.

![[an.04.07-partial-maps.svg]]

> [!thm] Наслідки 1–3 · с. 646 · *Compact families of test functions; uniformity in a parameter*
> 1. $A$, $B$ компактні, $C$ метричний, $f\colon A\times B\to C$ неперервне ⇒ $\{f_y:y\in B\}$ — компактна підмножина $(C^A)_{cb}$.
> 2. $X$ локально компактний, $T$ компактний, $\varphi\colon X\times T\to\mathbb R$ (або $\mathbb C$) неперервна, і носії всіх $\varphi_t$ лежать в одному компакті $K\subset X$ ⇒ $\{\varphi_t:t\in T\}$ — компактна частина $\mathscr C_K(X)$.
> 3. Якщо, крім того, $\vec\mu_n\to\vec\mu$ широко (міри Радона на $X$ зі значеннями в нормованому $\vec E$), то $\int\varphi(x,t)\,d\vec\mu_n(x)\to\int\varphi(x,t)\,d\vec\mu(x)$ **рівномірно** по $t\in T$.
>
> *Спирається на:* [[#^thm-66|теорема 66]] · [[#^cor-65|наслідок 1 теореми 65]] · [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel|образ компакта]]

^cor-66

Наслідок 1 — образ компакта $B$ при неперервному $y\mapsto f_y$. Наслідок 2 — наслідок 1 при $f=\varphi$, $A=K$, $B=T$, $C=\mathbb R$. Наслідок 3 — [[#^cor-65|наслідок 1 теореми 65]] (рівномірність на компактах $\mathscr C_K(X)$), застосований до компакта з наслідку 2. Типовий приклад — $\varphi(x,t)=\psi(x)e^{itx}$, $t\in[-T,T]$: перетворення Фур'є широко збіжних мір збігаються рівномірно на відрізках частот.

### Широка збіжність до міри Дірака (с. 646–651)

> [!thm] Теорема 67 · с. 646–647 · *A criterion for convergence to δ*
> Нехай $\mu_n\ge0$ — міри на локально компактному $X$, $a\in X$, і для кожного компактного околу $\mathscr V$ точки $a$
> $$\int_{\mathscr V}d\mu_n\xrightarrow[n\to\infty]{}1.$$
> Тоді $\mu_n\to\delta_{(a)}$ широко.
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[Radon measure|додатна міра Радона]]

^thm-67

Умова каже, що маса на скінченній відстані прямує до 1 і концентрується в $a$. Перед доведенням Шварц виводить з неї друге: **для кожного компакта $K\not\ni a$ маємо $\int_Kd\mu_n\to0$.** Справді, $\complement K$ відкрите й локально компактне, тож у ньому є компактний окіл $\mathscr V$ точки $a$, що не перетинає $K$. Тоді $\int_{\mathscr V\cup K}d\mu_n\to1$ і $\int_{\mathscr V}d\mu_n\to1$, а отже $\int_Kd\mu_n\to0$. Тут і далі $\mathscr V\cup K$ — компактний окіл $a$.

> [!proof]- Доведення
> 1. **Вибір околу:** нехай $\varphi\in\mathscr C(X)$ з компактним носієм $K$, $\varepsilon>0$. З неперервності $\varphi$ в $a$ є відкрита множина $\ni a$, на якій $|\varphi(x)-\varphi(a)|\le\varepsilon/4$; візьмемо в ній компактний окіл $\mathscr V$ — *локальна компактність*.
> 2. **Розклад на три доданки:**
> $$\int\varphi\,d\mu_n-\varphi(a)=\int_{\complement\mathscr V}\varphi\,d\mu_n+\int_{\mathscr V}(\varphi(x)-\varphi(a))\,d\mu_n(x)+\varphi(a)\Big[\int_{\mathscr V}d\mu_n-1\Big].\qquad(\text{IV},7;21)$$
> 3. **1°: поза $\mathscr V$.** Інтеграл фактично береться по $K\cap\complement\mathscr V$, тож він не більший за $|||\varphi|||\int_Ad\mu_n$, де $A=\overline{K\cap\complement\mathscr V}$ — *$\mu_n\ge0$*. $A$ — компакт (замкнена частина $K$) і не містить $a$ (бо $A\subset\overline{\complement\mathscr V}$, а $a$ — внутрішня точка $\mathscr V$). За зауваженням вище $\int_Ad\mu_n\to0$.
> 4. **3°: дужка** $\to0$ за умовою. Тож є $p'$, з якого сума модулів 1° і 3° не більша за $\varepsilon/2$.
> 5. **2°: усередині $\mathscr V$** доданок не більший за $\frac\varepsilon4\int_{\mathscr V}d\mu_n$ — *вибір $\mathscr V$, $\mu_n\ge0$*. Інтеграл прямує до 1, тож з деякого $p''$ він $\le2$, і доданок $\le\varepsilon/2$.
> 6. **Висновок:** при $n\ge p=\max(p',p'')$ маємо $\big|\int\varphi\,d\mu_n-\varphi(a)\big|\le\varepsilon$. ∎ Тести `test_example2_dilations_to_dirac`, `test_thm67_needs_positivity`.

^proof-67

![[an.04.07-thm67-terms.svg]]

Додатність $\mu_n$ працює в кроках 3 і 5: інтеграл модуля оцінюється масою. Без неї теорема хибна. Міри $\mu_n=n(\delta_{(1/n)}-\delta_{(0)})+\delta_{(0)}$ мають $\int_{\mathscr V}d\mu_n=1$ для кожного околу нуля, коли $1/n\in\mathscr V$. Але $\mu_n(\varphi)=n(\varphi(1/n)-\varphi(0))+\varphi(0)\to\varphi'(0)+\varphi(0)$ для гладкої $\varphi$ — це не $\delta$, а $\delta-\delta'$.

> [!thm] Приклади 1, 1₂, 2 · с. 648–651 · *Approximate identities*
> 1. $\mu_n\ge0$, $\int d\mu_n\to1$, носії $\mu_n$ **рівномірно збігаються до $a$** (кожен окіл $a$ містить $\operatorname{supp}\mu_n$ при великих $n$) ⇒ $\mu_n\to\delta_{(a)}$ широко.
> 
> 1₂. Зокрема, $p_n\ge0$ на $\mathbb R$, $\int p_n\,dx\to1$, носії $p_n$ рівномірно збігаються до $a$ ⇒ $p_n\,dx\to\delta_{(a)}$. Наприклад,
> $$p_n(x)=\begin{cases}n,&0<x\le1/n,\\0&\text{в інших точках}.\end{cases}\qquad(\text{IV},7;22)$$
> 2. $f\ge0$ на $\mathbb R^n$, $\int f\,dx=1$ ⇒ міри
> $$\mu_k=|k|^nf(kx)\,dx\qquad(\text{IV},7;23)$$
> широко збігаються до $\delta$ при $k\to\infty$. Для $\varphi\in\mathscr C(\mathbb R^n)$
> $$\mu_k(\varphi)=\int\varphi(x)f(kx)|k|^n\,dx=\int\varphi\Big(\frac\xi k\Big)f(\xi)\,d\xi.\qquad(\text{IV},7;24\text{–}25)$$
> Найуживаніші: a) гаусове ядро $f(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}$, $\mu_n=\frac1{\sqrt{2\pi}}e^{-nx^2/2}\sqrt n\,dx$ (IV, 7; 26–27), або $f(x)=e^{-\pi x^2}$ (28); b) ядро Коші $f(x)=\frac1\pi\frac1{1+x^2}$, $\mu_n=\frac{n\,dx}{\pi(1+n^2x^2)}$ (IV, 7; 29–30).
>
> *Спирається на:* [[#^thm-67|теорема 67]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35 (Лебег)]] · [[#^ex-1-4|приклад 3° (образи мір)]]

^ex-dirac

> [!proof]- Доведення
> 1. **Приклад 1:** для околу $\mathscr V$ точки $a$ з деякого $n$ маємо $\operatorname{supp}\mu_n\subset\mathscr V$, тож $\int_{\mathscr V}d\mu_n=\int d\mu_n\to1$ — *умова [[#^thm-67|теореми 67]]*.
> 2. **Приклад 2 через Лебега:** у (25) підінтегральна функція $\xi\mapsto\varphi(\xi/k)f(\xi)$ поточково прямує до $\varphi(0)f(\xi)$ — *неперервність $\varphi$ у нулі*. Вона мажорується $|||\varphi|||f(\xi)$, інтегровною. Тому $\mu_k(\varphi)\to\varphi(0)\int f=\varphi(0)$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]]*.
> 3. **Приклад 2 через образи:** $\mu_k=H_k(f\,dx)$ — образ при гомотетії $H_k\colon x\mapsto x/k$ (заміна змінних (25)). $H_k\to H\equiv0$ поточково, $f\,dx\ge0$ має скінченну норму 1. За [[#^ex-1-4|прикладом 3°]] $H_k(f\,dx)\to H(f\,dx)=1\cdot\delta$ — *приклад 1° с. 628: образ при сталому відображенні — маса в точці*. ∎

^proof-ex-dirac

![[an.04.07-delta-kernels.svg]]

Приклад 1₂ дає нове тлумачення випадку, де не працює теорема Лебега. Функції $p_n$ з (22) прямують до 0 у кожній точці, але не мажоруються жодною локально інтегровною функцією, і $\int p_n\,dx=1\not\to0$. Тепер видно, куди «поділася» маса: міри $p_n\,dx$ широко збігаються не до 0, а до $\delta$. Так буває часто: якщо $p_n\to p$ майже скрізь, а інтеграли не збігаються, то найчастіше $p_n\,dx$ збігаються до $p\,dx$ плюс кілька точкових мас. Виноска застерігає: «найчастіше» — не завжди. З $n^\alpha$ замість $n$ у (22) при $\alpha>1$ маси $n^{\alpha-1}\to\infty$, і граничної міри немає (тест `test_example1_2_lebesgue_fails`).

> [!gap] Зауваження с. 651: за нормою — ні
> Ці властивості неможливо сформулювати без широкої збіжності. Для $K=[-A,A]$ абсолютно неперервна частина і атом не перетинаються, тож
> $$\|\mu_k-\delta\|_K=\big\|f(kx)|k|^n\,dx-\delta\big\|_K=\int_Kf(kx)|k|^n\,dx+1\xrightarrow[k\to\infty]{}2.$$
> Локальної збіжності за нормою немає (тест `test_remark_local_norm_tends_to_2`). Це той самий ефект, що й $\|\delta_{(1/n)}-\delta_{(0)}\|=2$ з [[#^def-local-norm|частини 1]].

^gap-norm-dirac

### Теорема 68: многочлени, що збігаються до δ (с. 651–652)

> [!thm] Теорема 68 · с. 651 · *Polynomial approximate identity*
> Існує послідовність многочленів $P_n\ge0$ однієї дійсної змінної, для якої $P_n\,dx\to\delta$ широко.
>
> *Спирається на:* [[#^ex-dirac|приклад 2]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]]

^thm-68

Значення теореми — у наслідку: у §8 з неї вийде теорема Вейєрштрасса (теорема 80₂ про наближення неперервних функцій многочленами). Згортка $P_n*\varphi$ — многочлен, і вона наближає $\varphi$ ([[#^task-landau|задача 6]]).

> [!proof]- Доведення
> 1. **Конструкція:** $e_n\to+\infty$ з $e_n/\sqrt n\to0$ (наприклад, $e_n=n^{1/4}$),
> $$P_n(x)=\frac{e_n}{\sqrt{2\pi}}\Big(1-\frac{e_n^2x^2}{2n}\Big)^n.\qquad(\text{IV},7;31)$$
> Для парного $n$ маємо $P_n\ge0$.
> 2. **Заміна змінних:** для $\varphi\in\mathscr C(\mathbb R)$ з носієм у $[-A,A]$
> $$(P_n\,dx)(\varphi)=\frac1{\sqrt{2\pi}}\int\Big(1-\frac{\xi^2}{2n}\Big)^n\varphi\Big(\frac\xi{e_n}\Big)\,d\xi\qquad(\text{IV},7;33)$$
> по $[-e_nA,e_nA]$ — *$e_nx=\xi$*.
> 3. **Поточкова границя:** при фіксованому $\xi$ маємо $\varphi(\xi/e_n)\to\varphi(0)$ — *неперервність*, а $(1-\xi^2/2n)^n\to e^{-\xi^2/2}$. Гранична функція $\varphi(0)e^{-\xi^2/2}$ має інтеграл $\sqrt{2\pi}\,\varphi(0)$.
> 4. **Мажоранта, оцінка логарифма:** для $0\le u<1$ маємо $\ln(1-u)\le-u$, тож $(1-u)^n\le e^{-nu}$ і $(1-\xi^2/2n)^n\le e^{-\xi^2/2}$ при $\xi^2/2n<1$ — *розклад $\ln(1-u)=-u-u^2/2-\dots$*. Lean `Atlas.An0407.one_sub_pow_le_exp`.
> 5. **Тут потрібна умова $e_n/\sqrt n\to0$:** для $|\xi|\le e_nA$ маємо $\xi^2/2n\le(A^2/2)(e_n^2/n)$, і з деякого $p$ це $<1$. Тоді при $n\ge p$
> $$\Big|\Big(1-\frac{\xi^2}{2n}\Big)^n\varphi\Big(\frac\xi{e_n}\Big)\Big|\le|||\varphi|||\,e^{-\xi^2/2}\qquad(\text{IV},7;34)$$
> — інтегровна мажоранта. Застосовуємо [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорему 35]]. ∎ Тести `test_thm68_landau_to_dirac`, `test_thm68_log_bound`.

^proof-68

Умова $e_n/\sqrt n\to0$ не технічна. При $e_n=2\sqrt n$ маємо $P_n(x)\propto(1-2x^2)^n$, і на носії $[-2,2]$ значення сягають $7^n$. Інтеграли $\int P_n\varphi$ для $\varphi$ з носієм біля $x=1{,}8$ вибухають (тест `test_thm68_needs_e_over_sqrt_n_to_0`). Многочлен не може бути малим на всій прямій: поза «дзвоном» він неминуче росте, і умова гарантує, що це відбувається поза носієм $\varphi$.

![[an.04.07-landau.svg]]

### Вузька збіжність мір скінченної норми (с. 652–656)

Нехай $\vec\mu$ — міра Радона на $X$ зі значеннями в **скінченновимірному** $\vec E$ і зі **скінченною нормою**. Тоді для кожної скалярної обмеженої неперервної $\varphi$ інтеграл $\int\varphi\,d\vec\mu$ має сенс — *[[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2|наслідок теореми 54₂]]*. Це дозволяє ширший клас тестових функцій.

> [!def] Вузька збіжність · с. 652–653 · *Narrow convergence*
> Послідовність мір $\vec\mu_n$ скінченної норми зі значеннями в скінченновимірному $\vec E$ **вузько збігається** до міри $\vec\mu$ скінченної норми, якщо для кожної скалярної неперервної **обмеженої** $\varphi$ на $X$
> $$\int\varphi\,d\vec\mu_n\to\int\varphi\,d\vec\mu.$$
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2|обмежені неперервні функції інтегровні]]

^def-narrow-finite

Вузька збіжність тягне широку: тестових функцій більше. Вона слабша за збіжність за нормою, бо $\|\vec\mu_n-\vec\mu\|\to0$ дає збіжність $\int\varphi\,d\vec\mu_n$ *рівномірно* по $\varphi$ з $|||\varphi|||\le1$. Підставивши $\varphi\equiv1$, маємо $\int d\vec\mu_n\to\int d\vec\mu$. Зокрема, для $\mu_n,\mu\ge0$ норми збігаються: $\|\mu_n\|\to\|\mu\|$. У теорії ймовірностей це **слабка збіжність розподілів** (*weak convergence*, $\Rightarrow$): саме її мають на увазі в центральній граничній теоремі.

> [!thm] Теорема 69 · с. 653 · *Narrowly convergent sequences are bounded*
> Якщо міри $\vec\mu_n$ на $X$ зі значеннями в скінченновимірному нормованому $\vec E$ вузько збігаються до $\vec\mu$, то норми $\|\vec\mu_n\|$ обмежені в сукупності.
>
> *Спирається на:* [[#^thm-65|теорема 65 (Банах — Штейнгауз)]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach|$(\mathbb K^X)_{cb}$ банахів]]

^thm-69

> [!proof]- Доведення
> 1. **Функціонали:** $\vec\mu_n$ задає лінійне неперервне $u_n\colon(\mathbb K^X)_{cb}\to\vec E$, $\varphi\mapsto\int\varphi\,d\vec\mu_n$, на просторі скалярних обмежених неперервних функцій з sup-нормою.
> 2. **$\|u_n\|\ge\|\vec\mu_n\|$:** $\|\vec\mu_n\|$ — точна верхня межа $\|\vec\mu_n(\varphi)\|$ по $\varphi\in\mathscr C(X)$ з $|||\varphi|||\le1$, а це частина одиничної кулі $(\mathbb K^X)_{cb}$. (Насправді $\|u_n\|=\|\vec\mu_n\|$ — виноска.)
> 3. **Банах — Штейнгауз:** $(\mathbb K^X)_{cb}$ банахів — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach|наслідок 3 теореми 65 гл. II]]*. $u_n$ збігаються поточково — *вузька збіжність*. Отже, $\|u_n\|$ обмежені — *[[#^thm-65|теорема 65]]*, а з ними й $\|\vec\mu_n\|$. ∎ Тест `test_thm69_unbounded_norms_not_narrow`; Lean `Atlas.An0407.thm69`.

^proof-69

Для широкої збіжності аналог слабший: обмежені лише $\|\mu_n\|_K$ на компактах ([[#^cor-65|наслідок 1]]). Приклад $n\delta_{(n)}\to0$ широко, але $\|n\delta_{(n)}\|=n\to\infty$. Тому вузько ця послідовність не збігається, і $\varphi\equiv1$ це показує: $\int d(n\delta_{(n)})=n$.

**Інтеграл Рімана для мір скінченної норми** (с. 653–654). Нехай $\mu\ge0$ скінченної норми. **Верхній інтеграл Рімана** обмеженої $f\ge0$ (з довільним носієм) — точна нижня межа $\int g\,d\mu$ по неперервних обмежених $g\ge f$. Для $f$ з компактним носієм це те саме, що означення [[#^def-upper-riemann|с. 635]]. Якщо неперервна обмежена $g$ мажорує $f$, а $\alpha\in\mathscr C(X)$, $0\le\alpha\le1$, дорівнює 1 на околі носія $f$, то $\alpha g$ — фінітна мажоранта з $\int\alpha g\,d\mu\le\int g\,d\mu$. Неперервна обмежена $\vec f=\sum_{i=1}^N\vec g_i\varphi_i$ ($\vec g_i\in\vec F$, $\varphi_i$ скалярні неперервні обмежені) — **розкладна**. $\vec f$ **$\mu$-інтегровна за Ріманом**, якщо її наближає (у сенсі верхнього інтеграла Рімана від $\|\vec f-\vec f_k\|$) послідовність неперервних обмежених розкладних функцій.

> [!thm] Теореми 69₂, 70 і наслідки · с. 654 · *Riemann integrability for finite measures; portmanteau*
> - **69₂.** $\mu_n\ge0$ скінченної норми вузько збігаються до $\mu$ скінченної норми; $\varphi$ дійсна чи комплексна, обмежена, вимірна відносно всіх $\mu_n$ і $\mu$-інтегровна за Ріманом ⇒ $\int\varphi\,d\mu_n\to\int\varphi\,d\mu$.
> - **70.** Обмежена $\vec f$ зі значеннями в $\vec F$ $\mu$-інтегровна за Ріманом ⇔ множина її точок розриву має $\mu$-міру (Лебега) нуль.
> - **Наслідок 1.** $\chi_A$ $\mu$-інтегровна за Ріманом ⇔ $\mu(\dot A)=0$ (межа).
> - **Наслідок 2.** $\mu_n\ge0$ скінченної норми вузько збігаються до $\mu$ скінченної норми, $A$ вимірна відносно всіх $\mu_n$, $\mu(\dot A)=0$ ⇒ $\mu_n(A)\to\mu(A)$.
>
> *Спирається на:* [[#^thm-62|теорема 62]] · [[#^thm-63|теорема 63]] · [[#^def-narrow-finite|вузька збіжність]]

^thm-69-2-70

Доведення — дослівно як у теоремах [[#^proof-62|62]] і [[#^proof-63|63]]. Різниця одна: компактний носій замінюється скінченністю норми, і «$\varepsilon$-хвости» оцінюються масою. Головна відмінність від частини 1 — у наслідку 2: тепер $A$ може бути необмеженою, наприклад $A=]-\infty,b]$. Тому з вузької збіжності випливає збіжність функцій розподілу $F_n(b)\to F(b)$ у точках неперервності $F$. Без $\mu(\dot A)=0$ наслідок хибний: $\delta_{(1/n)}\to\delta_{(0)}$ вузько, але $\delta_{(1/n)}(]0,1])=1\ne0=\delta_{(0)}(]0,1])$ (тест `test_thm70_cor2_needs_null_boundary`).

### Широка збіжність і вузька: теореми 71–72 (с. 654–657)

> [!thm] Теорема 71 · с. 654–655 · *Narrow = vague + convergence of total masses*
> Послідовність мір $\mu_n\ge0$ скінченної норми вузько збігається до міри $\mu\ge0$ скінченної норми тоді й лише тоді, коли $\mu_n\to\mu$ широко і $\|\mu_n\|=\int d\mu_n\to\|\mu\|=\int d\mu$.
>
> *Спирається на:* [[#^def-narrow|широка збіжність]] · [[#^def-narrow-finite|вузька збіжність]] · [[Radon measure|норма міри ≥ 0]]

^thm-71

> [!proof]- Доведення
> 1. **Необхідність** очевидна: $\mathscr C(X)\subset(\mathbb K^X)_{cb}$ і $\varphi\equiv1$.
> 2. **Зрізка:** нехай $\varphi$ неперервна обмежена, $M=|||\varphi|||$, $\varepsilon>0$. Є неперервна $\alpha$ з компактним носієм, $0\le\alpha\le1$, з
> $$\int\alpha\,d\mu\ge\int d\mu-\frac\varepsilon{4M}\qquad(\text{IV},7;36)$$
> — *означення норми міри $\ge0$ як $\sup$ по фінітних $0\le\alpha\le1$*.
> 3. **Маса поза зрізкою:** $\int\alpha\,d\mu_n\to\int\alpha\,d\mu$ (широка збіжність) і $\int d\mu_n\to\int d\mu$ (умова). Тож з деякого $p'$ маємо $\int\alpha\,d\mu_n\ge\int d\mu_n-\frac\varepsilon{3M}$ (37), тобто
> $$\int(1-\alpha)\,d\mu_n\le\frac\varepsilon{3M},\qquad\int(1-\alpha)\,d\mu\le\frac\varepsilon{4M}.\qquad(\text{IV},7;38)$$
> 4. **Розклад:**
> $$\mu_n(\varphi)-\mu(\varphi)=\big(\mu_n(\alpha\varphi)-\mu(\alpha\varphi)\big)+\mu_n((1-\alpha)\varphi)-\mu((1-\alpha)\varphi).\qquad(\text{IV},7;39)$$
> 5. **Перший доданок:** $\alpha\varphi\in\mathscr C(X)$ фінітна, тож $|\mu_n(\alpha\varphi)-\mu(\alpha\varphi)|\le\varepsilon/3$ з деякого $p''$ (40) — *широка збіжність*.
> 6. **Решта:** $|\mu_n((1-\alpha)\varphi)|\le M\int(1-\alpha)\,d\mu_n$ — *$\mu_n\ge0$, $0\le1-\alpha\le1$*. З (38) при $n\ge p=\max(p',p'')$
> $$|\mu_n(\varphi)-\mu(\varphi)|\le\frac\varepsilon3+M\frac\varepsilon{3M}+M\frac\varepsilon{4M}<\varepsilon.\qquad(\text{IV},7;41)\ ∎$$
> Тести `test_thm71_binomial_narrow`, `test_thm71_mass_escapes`, `test_thm71_cutoff_properties`.

^proof-71

![[an.04.07-thm71-cutoff.svg]]

Додатність знову суттєва. Для знакозмінних мір $\mu_n=\delta_{(n)}-\delta_{(n+1)}$ маємо $\mu_n\to0$ широко і $\int d\mu_n=0=\int d0$. Але $\varphi(x)=\cos\pi x$ дає $\mu_n(\varphi)=2(-1)^n$ (тест `test_thm71_needs_positivity`). Для знакозмінних мір треба вимагати збіжності $|\mu_n|$, а не $\int d\mu_n$.

**Зауваження** (с. 655–656). Приклади 1, 1₂, 2 збіжності до $\delta$ — вузькі, так само як приклади 1°, 3°, 4° частини 1: усі міри там $\ge0$ з масами, що прямують до маси границі. Для теореми 68 упевненості немає: $\int P_n\,dx=+\infty$ (многочлен не інтегровний на прямій), тож норми нескінченні. Найпоказовіший приклад — $\delta_{(a_n)}$ з точками $a_n$, що необмежено віддаляються (*tend to infinity*, наслідок теореми 55). Для $\varphi\in\mathscr C(X)$ з якогось $n$ точки $a_n$ лежать поза компактним носієм $\varphi$, і $\varphi(a_n)=0$. Тож $\delta_{(a_n)}\to0$ широко (Lean `Atlas.An0407.escaping_dirac`), але $\|\delta_{(a_n)}\|=1$, і вузько вони до 0 не збігаються.

Фізичне тлумачення Шварца: широка збіжність враховує лише те, що відбувається на скінченній відстані. Додатні $\mu_n$ можуть широко збігатися до $\mu$, і при цьому значна частина маси «губиться» на нескінченності. Вузька збіжність цього не допускає: $\|\mu_n\|\to\|\mu\|$. У сучасній мові умова «маса не тікає» — це **щільність** (*tightness*) сімейства мір, а теорема Прохорова робить з неї критерій відносної компактності.

![[an.04.07-escaping-mass.webp]]

> [!thm] Теорема 72 · с. 656–657 · *Uniformity in a compact parameter (narrow version)*
> $X$ локально компактний, $T$ компактний, $\varphi$ — скалярна неперервна **обмежена** функція на $X\times T$. $\mu_n\ge0$ скінченної норми вузько збігаються до $\mu$. Тоді $\int\varphi(x,t)\,d\mu_n\to\int\varphi(x,t)\,d\mu$ **рівномірно** по $t\in T$.
>
> *Спирається на:* [[#^cor-66|наслідок 3 теореми 66]] · [[#^thm-71|теорема 71 і її доведення]]

^thm-72

> [!proof]- Доведення
> 1. **Зрізка, не залежна від $t$:** $M=\sup_{x,t}|\varphi(x,t)|$. Як у [[#^proof-71|доведенні теореми 71]], є фінітна $\alpha$ з (36), а отже (38) при $n\ge p'$ — *$\alpha$ залежить лише від $M$, не від $t$*.
> 2. **Розклад (39) для $\varphi_t\colon x\mapsto\varphi(x,t)$:** перший доданок $\mu_n(\alpha\varphi_t)-\mu(\alpha\varphi_t)$. Функція $(x,t)\mapsto\alpha(x)\varphi(x,t)$ неперервна, і всі $\alpha\varphi_t$ мають носій у фіксованому компакті $\operatorname{supp}\alpha$. Отже, за [[#^cor-66|наслідком 3 теореми 66]] збіжність рівномірна по $t$: одне $p''$ для всіх $t$ у (40).
> 3. **Решта** оцінюється (38) незалежно від $t$. Тож (41) виконується при $n\ge\max(p',p'')$ для всіх $t\in T$. ∎ Тести `test_thm72_char_functions_uniform_on_compact`, `test_thm72_needs_compact_t`.

^proof-72

Найважливіший випадок — $\varphi(x,t)=e^{itx}$, $T=[-T_0,T_0]$. Якщо розподіли $\mu_n$ вузько збігаються до $\mu$, то їхні **характеристичні функції** $\hat\mu_n(t)=\int e^{itx}d\mu_n$ збігаються до $\hat\mu(t)$ рівномірно на відрізках. Це «легка» половина теореми Леві про неперервність. Компактність $T$ суттєва: для стандартизованого біноміального закону $\hat\mu_n$ періодична з періодом $2\pi\sigma_n$ і повертається до $\pm1$, тож на всій прямій рівномірності немає.

![[an.04.07-char-functions.svg]]

> [!verify] с. 645–657
> Звірте: пункт «Компактні підмножини простору $\mathscr C_K(X)$»; теорему 66 і доведення ((IV, 7; 18)–(20), $\mathscr U_a$, $\mathscr V_a$); зауваження про метричні компакти і теорему 31 гл. II; наслідки 1–3 ($(C^A)_{cb}$, $\mathscr C_K(X)$, рівномірно по $t\in T$); теорему 67, зауваження перед доведенням (виноска про с. 453 і 475), доведення ((IV, 7; 21), $\varepsilon/4$, $A=\overline{K\cap\complement\mathscr V}$, 1°–3°, $p'$, $p''$, «не больше 2»); приклади 1 і 1₂, (IV, 7; 22), формулу (IV, 4; 11), виноску про $n^\alpha$, $\alpha>1$; приклад 2, (IV, 7; 23)–(25), теореми 35 і 102, гомотетію, приклад 1° с. 628 і приклад 3° с. 634; (IV, 7; 26)–(30), рис. 18; зауваження про $\|\mu_k-\delta\|_K\to2$ і формулу (IV, 2; 16); теорему 68, (IV, 7; 31)–(34), умову «$e_n/\sqrt n$ стремятся к нулю», $\ln(1-u)\le-u$, $(A^2/2)(e_n^2/n)<1$; означення вузької збіжності, наслідок теореми 54₂, виноску про «конечные»; теорему 69 і доведення, $(\mathbb K^X)_{cb}$, наслідок 3 теореми 65 гл. II, виноску $\|u_n\|=\|\vec\mu_n\|$; верхній інтеграл Рімана для мір скінченної норми, $\alpha g$, «разложимой», $\sum\vec g_i\varphi_i$; теореми 69₂, 70, наслідки 1–2; теорему 71 і доведення, (IV, 7; 36)–(41), $\varepsilon/4M$, $\varepsilon/3M$; зауваження про приклади с. 648–649 і 632–634; теорему 68 і $\int P_n\,dx=+\infty$; $\delta_{(a_n)}$ і наслідок теореми 55; фізичне тлумачення; теорему 72 і доведення.

^verify-p645-narrow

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
| теорема 66 | $A$ компактний | $\sin(xy)$ на $A=[0,\infty)$: $\sup_A|f_y-f_b|=2$ при $y\ne b$ |
| теорема 67 | $\mu_n\ge0$ | $\mu_n=n(\delta_{(1/n)}-\delta_{(0)})+\delta_{(0)}$: $\mu_n(\mathscr V)=1$, але $\mu_n(\varphi)\to\varphi(0)+\varphi'(0)$ |
| приклад 1₂ | $\int p_n\to1$ | $n^\alpha\chi_{]0,1/n]}$, $\alpha>1$: маси $n^{\alpha-1}\to\infty$ |
| теорема 68 | $e_n/\sqrt n\to0$ | $e_n=2\sqrt n$: $|P_n(2)|\sim7^n$, $\int P_n\varphi\to\infty$ |
| теорема 69 | вузька збіжність | $n\delta_{(n)}\to0$ широко, $\|n\delta_{(n)}\|=n$ |
| теорема 71 | $\mu_n\ge0$ | $\delta_{(n)}-\delta_{(n+1)}$: $\int d\mu_n=0$, але $\mu_n(\cos\pi x)=2(-1)^n$ |
| теорема 71 | $\|\mu_n\|\to\|\mu\|$ | $\frac12\delta_{(0)}+\frac12\delta_{(n)}\to\frac12\delta_{(0)}$ широко, але $\varphi\equiv1$ дає $1\ne\frac12$ |
| наслідок 2 теореми 70 | $\mu(\dot A)=0$ | $\delta_{(1/n)}\to\delta_{(0)}$ вузько, $A=]0,1]$ |
| теорема 72 | $T$ компактний | біноміальні $\hat\mu_n$ періодичні: $|\hat\mu_n(2\pi\sigma_n)|=1$ |

## Застосування

### Ймовірність і статистика

> [!app] Слабка збіжність розподілів
> Збіжність за розподілом випадкових величин — це широка збіжність їхніх законів (для ймовірнісних мір тестові функції з компактним носієм можна замінити обмеженими неперервними; це «вузька» збіжність частини 2). Центральна гранична теорема, Муавр — Лаплас ([[#^cor-62-63|наслідок 2]]: $P(a<Z_n\le b)\to\Phi(b)-\Phi(a)$, бо межі мають гауссову міру 0) і закон великих чисел для емпіричних мір (Варадараджан) — це теореми про широку збіжність. Теорема 63 — точна умова, коли граничний перехід працює для розривних статистик (квантилі, індикатори подій).
>
> Формально для ймовірнісних мір правильна саме **вузька** збіжність ([[#^def-narrow-finite|частина 2]]). [[#^thm-71|Теорема 71]] каже, що для розподілів вона рівносильна широкій, бо повні маси дорівнюють 1 і у межі. Інакше кажучи, щільність (*tightness*) — умова, що маса не тікає, — автоматична, якщо границя теж ймовірнісна. [[#^thm-72|Теорема 72]] з $\varphi(x,t)=e^{itx}$ — пряма половина теореми Леві: вузька збіжність ⇒ характеристичні функції збігаються рівномірно на компактах ([[#^task-char|задача 7]]). Обернена половина (з поточкової збіжності $\hat\mu_n$ до неперервної в нулі функції — вузька збіжність) — основний інструмент доведення ЦГТ.

### Machine learning і Scientific ML

> [!ml] Метрики на розподілах, середнє поле, частинки
> Генеративні моделі (GAN, дифузійні, flow matching) вчаться наближати розподіл даних, тобто будують $\mu_n\to\mu$ широко. Wasserstein-GAN міряє відстань $W_1=\sup$ по 1-ліпшицевих $\varphi$ — рівномірну похибку на компакті тестових функцій з [[#^cor-65|наслідку 1]]. Теорія середнього поля (mean-field) для широких нейромереж описує нейрони як частинки, а емпірична міра параметрів збігається широко до розв'язку рівняння типу Васерштайн-градієнтного потоку. У Scientific ML частинкові методи (SPH, Монте-Карло для рівнянь Больцмана і Фоккера — Планка) — це атомарні наближення густини, збіжні широко. Похибка для гладких спостережуваних контролюється модулем неперервності.
>
> Дифузійні моделі зашумлюють дані гаусовим ядром $\mu*G_\sigma$, а $G_\sigma\,dx\to\delta$ при $\sigma\to0$ ([[#^ex-dirac|приклад 2]]) — тому розподіл, відновлений при малому шумі, наближає розподіл даних. Gaussian smoothing, kernel density estimation і згладжування градієнтів у randomized smoothing — та сама наближена одиниця. «Маса, що тікає» — режим, у якому GAN або flow розкидає частину ймовірності далеко за межі даних: широко модель може збігатися, а вузько — ні.

### Чисельні методи

> [!app] Квадратури і теорема Пойа
> Квадратурна формула — атомарна міра $Q_n=\sum w_k\delta_{(x_k)}$, а збіжність $Q_n(f)\to\int f$ для всіх неперервних $f$ — широка збіжність. Банах — Штейнгауз дає **теорему Пойа**: вона рівносильна збіжності на многочленах (щільна множина) разом з $\sup_n\sum|w_k|<\infty$. Звідси розбіжність Ньютона — Котеса високих порядків і збіжність Гаусса ([[#^task-polya|задача 2]]). Та сама схема — збіжність інтерполяційних процесів, рядів Фур'є (розбіжність у точці для неперервної функції — класичне застосування принципу рівномірної обмеженості).
>
> [[#^thm-68|Теорема 68]] конструктивна: $P_n*\varphi$ — явний многочлен, що рівномірно наближає неперервну $\varphi$ ([[#^task-landau|задача 6]]). Збігається він повільно, зі швидкістю модуля неперервності на масштабі $1/e_n$. Практичні наближення (Чебишов, Бернштейн) кращі, але схема та сама: наближена одиниця + згортка.

### Фізика і сигнали

> [!app] Дельта-функції як границі
> Точкові заряди й маси, імпульсні відгуки, дискретизація сигналу — це $\delta$-міри як широкі границі гладких густин ([[#^task-mollifier|задача 4]]). Гребінка Дірака $\frac1n\sum\delta_{(k/n)}$ широко збігається до $dx$ — суми Рімана (приклад 4°), тобто вибірка сигналу на густій сітці відтворює інтеграли від нього. Теорема 62 пояснює, чому вибірка розривного сигналу не зобов'язана давати правильні середні, якщо розриви несуть масу граничної міри.
>
> Ядро Коші $\frac{y}{\pi(x^2+y^2)}$ — це ядро Пуассона верхньої півплощини: $u(x,y)=(P_y*\varphi)(x)$ гармонічна і прямує до $\varphi$ при $y\to0$ ([[#^task-poisson|задача 5]]). Гаусове ядро $G_{\sqrt{2t}}$ — розв'язок рівняння теплопровідності з початковою умовою $\delta$. В обох випадках «граничне значення» розуміється як широка збіжність до $\delta$. Шварц ще формалізує це в теорії розподілів (узагальнених функцій), де $\delta$ — границя гладких ядер.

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
| частинне відображення | partial map | частное отображение | application partielle |
| вузька збіжність | narrow convergence (weak convergence of distributions) | узкая сходимость | convergence étroite |
| міра скінченної норми | finite (bounded) measure | мера с конечной нормой | mesure bornée |
| розкладна функція | decomposable function | разложимая функция | fonction décomposable |
| необмежено віддалені точки | points tending to infinity | неограниченно удаляющиеся точки | points tendant vers l'infini |
| щільність сімейства мір | tightness | плотность (семейства мер) | tension (équitension) |

> [!verify] Термінологія
> Зі скану: «сходимостью по норме», «локальной сходимостью по норме», «широко сходится», «простой сходимостью», «Верхним интегралом Римана», «μ-интегрируема по Риману», «колебанием функции», «Теорема Бэра», «Банаха — Штейнгауза», «пустую внутренность». Шварцове «широкая» відповідає французькому *vague*. «Узкая сходимость» (*étroite*, англ. *narrow*) — для мір скінченної норми в частині 2: «узко сходится», «частное отображение», «с конечной нормой», «разложимой», «неограниченно удаляющихся точек». «Щільність» (*tightness*) — наш термін, у Шварца лише фізичне тлумачення «маса губиться на нескінченності». Англійські терміни в таблиці — сучасні відповідники, не з книги.

^verify-terms

## Код і тести

- `src/mathkit/core/narrow_convergence.py`:
  - атомарні міри: `dirac`, `apply_atomic`, `norm_atomic`, `sub_atomic`, `translate_atomic`, `image_atomic`, `mass_on`; суми Рімана (IV, 7; 3) `riemann_atoms`, `mean_value`;
  - інтеграл Рімана відносно міри: `usc_envelope`, `lsc_envelope`, `riemann_upper`, `riemann_lower`, приклад с. 636 `step_upper_dx_plus_delta`, `majorant_family`; коливання `oscillation`, `oscillation_at`, `discontinuity_mass`;
  - Банах — Штейнгауз: `difference_quotient`, `c00_functional`, `unit_ball_gap`, `lipschitz_gap`, `spreading_bumps`, `sequence_apply`;
  - задачі: `w1_to_uniform`, `newton_cotes_weights` (точно, `Fraction`), `gauss_atoms`, `runge`, `binomial_interval`, `normal_interval`, `mollifier_apply`;
  - частина 2: `partial_sup_distance` (теорема 66); ядра `gauss_density`, `cauchy_density`, `box_density`, `dilation_apply` (IV, 7; 24–25), `box_power_mass`, `local_norm_dilation`, `signed_dipole_apply`; многочлени Ландау `landau_poly`, `landau_apply`, `landau_convolve`, `one_minus_pow_bound`; вузька збіжність `apply_bounded_atomic`, `escaping_mass`, `thm71_cutoff`; характеристичні функції `binomial_char`, `char_sup_error`; ядро Пуассона `poisson_extension`.
- Тести: `tests/theorems/test_an_04_07_narrow_convergence.py` (56; hypothesis — центри й радіуси пробних функцій, межі інтервалів, параметри частинних відображень; контрприклад на кожну умову).
- Рисунки: `src/mathkit/figures/analysis/an_04_narrow_convergence.py` (20; три webp-анімації — суми Рімана, згладжувальне ядро, маса, що тікає).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/NarrowConvergence.lean`
> - приклади 1°–3°: `Atlas.An0407.example1_dirac`, `Atlas.An0407.uniformContinuous_of_compact_support`, `Atlas.An0407.example2_translate`, `Atlas.An0407.example3_images`;
> - наслідок 2 теореми 63 (портманто): `Atlas.An0407.cor2_null_frontier`;
> - лема Бера: `Atlas.An0407.baire`; теорема 65: `Atlas.An0407.thm65_bounded`, `Atlas.An0407.thm65_limit`, `Atlas.An0407.thm65_limit_apply`; (IV, 7; 17₂): `Atlas.An0407.cor2_moving`;
> - частина 2: теорема 66 `Atlas.An0407.thm66`; оцінка $(1-u)^n\le e^{-nu}$ `Atlas.An0407.one_sub_pow_le_exp`; маса, що тікає: `Atlas.An0407.escaping_dirac`, `Atlas.An0407.escaping_dirac_mass`; теорема 69 `Atlas.An0407.thm69` (Банах — Штейнгауз на `X →ᵇ ℝ`).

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

**5.** Доведіть наслідок 3 теореми 66 напряму для $X=\mathbb R$, $\varphi(x,t)=\psi(x)\cos tx$, $\psi\in\mathscr C(\mathbb R)$, $t\in[0,1]$, не посилаючись на Банаха — Штейнгауза, а використовуючи лише обмеженість $\|\mu_n\|_K$ і ліпшицевість по $t$.

> [!solution]-
> 1. **Ліпшицевість по $t$:** $|\varphi(x,t)-\varphi(x,s)|\le|\psi(x)||x||t-s|\le L|t-s|$ на носії $K$ функції $\psi$, $L=|||\psi|||\max_K|x|$.
> 2. **Сітка:** $t_j=j/N$. Тоді $|\mu_n(\varphi_t)-\mu(\varphi_t)|\le|\mu_n(\varphi_{t_j})-\mu(\varphi_{t_j})|+(\|\mu_n\|_K+\|\mu\|_K)L/N$ для найближчого $t_j$.
> 3. **Обмеженість:** $\|\mu_n\|_K\le C$ ([[#^cor-65|наслідок 1 теореми 65]] — тут він і потрібен). Вибираємо $N$ з $(C+\|\mu\|_K)L/N\le\varepsilon/2$, потім $n$ — для скінченного числа $t_j$. ∎

**6.** Покажіть, що всі міри прикладів 1, 1₂, 2 збігаються до $\delta$ вузько, а не лише широко.

> [!solution]-
> Міри $\ge0$, $\|\mu_n\|=\int d\mu_n\to1=\|\delta\|$ (у прикладі 2 — рівно 1), широка збіжність доведена — *[[#^thm-71|теорема 71]]*. ∎

**7.** Нехай $\mu_n\ge0$ вузько збігаються до $\mu$, $F_n(b)=\mu_n(]-\infty,b])$, $F(b)=\mu(]-\infty,b])$. Доведіть $F_n(b)\to F(b)$ у кожній точці, де $\mu(\{b\})=0$, і наведіть приклад, коли це хибне в атомі.

> [!solution]-
> Межа $]-\infty,b]$ — точка $\{b\}$, $\mu(\{b\})=0$ ⇒ [[#^thm-69-2-70|наслідок 2 теореми 70]]. Необмеженість множини тут не заважає — саме в цьому виграш вузької збіжності над широкою. Приклад: $\delta_{(1/n)}\to\delta_{(0)}$, $b=0$: $F_n(0)=0\not\to1=F(0)$. ∎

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

### Задача 5. Ядро Пуассона

Для обмеженої неперервної $\varphi$ на $\mathbb R$ покладемо $u(x,y)=\int\varphi(x-y\xi)\frac{d\xi}{\pi(1+\xi^2)}$, $y>0$. Доведіть, що $u(\cdot,y)\to\varphi$ при $y\to0$, і обчисліть $u$ для $\varphi=\chi_{]0,\infty[}$ (розривної).

> [!solution]- Розв'язок
> 1. **Наближена одиниця:** $u(x,y)=\int\varphi(x-t)\,d\mu_y(t)$ з $\mu_y=\frac{y\,dt}{\pi(y^2+t^2)}$ — гомотетія ядра Коші (IV, 7; 30) з $k=1/y$. За [[#^ex-dirac|прикладом 2]] $\mu_y\to\delta$ (і вузько, вправа 6).
> 2. **Збіжність:** $t\mapsto\varphi(x-t)$ обмежена неперервна, тож $u(x,y)\to\varphi(x)$ — *вузька збіжність*. Рівномірно по $x$ на компакті — *[[#^thm-72|теорема 72]] з $T$ = компакт значень $x$*.
> 3. **Сходинка:** $u(x,y)=\mu_y(]-\infty,x[)=\frac12+\frac1\pi\operatorname{arctg}\frac xy$. При $y\to0$: 1 для $x>0$, 0 для $x<0$ — *для $x\ne0$ межа $\{x\}$ має $\delta$-міру 0, [[#^thm-69-2-70|наслідок 2 теореми 70]]*. У точці розриву $x=0$ межа несе атом, і границя $\frac12$ — не $\varphi(0)=0$.
> 4. **Гармонічність:** $\frac{y}{x^2+y^2}=\operatorname{Im}\big(-\frac1{x+iy}\big)$ — гармонічна; диференціювання під інтегралом.
>
> ![[an.04.07-task-poisson.svg]]
>
> **Відповідь:** $u=\frac12+\frac1\pi\operatorname{arctg}\frac xy=1-\frac\theta\pi$ (θ — полярний кут). Тест `test_task_poisson_kernel`.

^task-poisson

### Задача 6. Вейєрштрасс через Ландау

Нехай $\varphi$ неперервна з носієм у $[-1,1]$. Доведіть, що $(P_n*\varphi)(x)=\int P_n(x-y)\varphi(y)\,dy$ — многочлен і що $P_n*\varphi\to\varphi$ рівномірно на $[-\frac12,\frac12]$. Оцініть похибку для $\varphi$ з куточком.

> [!solution]- Розв'язок
> 1. **Многочлен:** $P_n(x-y)=\sum_ka_k(y)x^k$ — розкладаємо $(x-y)^{2j}$ за біномом. Тож $P_n*\varphi=\sum_kx^k\int a_k(y)\varphi(y)\,dy$, степінь $\le2n$.
> 2. **Збіжність у точці:** $(P_n*\varphi)(x)=(P_n\,dt)(\varphi(x-\cdot))\to\varphi(x)$ — *[[#^thm-68|теорема 68]]* (але інтеграл береться лише по $[-1,1]$, тож поза $[x-1,x+1]$ многочлен не заважає).
> 3. **Рівномірно:** $\{\varphi(x-\cdot):|x|\le\frac12\}$ — компакт у $\mathscr C_K$ ([[#^cor-66|наслідок 2 теореми 66]]), тож збіжність рівномірна — *[[#^cor-66|наслідок 3]]*.
> 4. **Швидкість:** $\big|\int P_n(t)(\varphi(x-t)-\varphi(x))\,dt\big|\lesssim L\int|t|P_n\approx L\sqrt{2/\pi}/e_n$ для $L$-ліпшицевої $\varphi$ — порядок $1/e_n=n^{-0{,}4}$ при $e_n=n^{0{,}4}$.
>
> ![[an.04.07-task-landau-weierstrass.svg]]
>
> **Відповідь:** многочлен степеня $\le2n$, похибка $O(1/e_n)$ для ліпшицевої $\varphi$. Тест `test_task_landau_weierstrass`.

^task-landau

### Задача 7. Характеристичні функції біноміального закону

$Z_n=(S_n-n/2)/(\sqrt n/2)$, $S_n\sim\mathrm{Bin}(n,\frac12)$. Знайдіть $\hat\mu_n(t)=\mathbb Ee^{itZ_n}$, доведіть, що $\sup_{|t|\le T}|\hat\mu_n(t)-e^{-t^2/2}|\to0$, і покажіть, що на всій прямій це хибно.

> [!solution]- Розв'язок
> 1. **Формула:** $\hat\mu_n(t)=\big(\cos\frac t{\sqrt n}\big)^n$ — *незалежні доданки $\pm\frac1{\sqrt n}$*.
> 2. **Рівномірно на $[-T,T]$:** $\ln\cos u=-\frac{u^2}2-\frac{u^4}{12}+O(u^6)$, тож $n\ln\cos\frac t{\sqrt n}=-\frac{t^2}2-\frac{t^4}{12n}+\dots$, похибка $\le Ct^4/n$ — рівномірно при $|t|\le T$. Це й [[#^thm-72|теорема 72]] з $\varphi(x,t)=e^{itx}$ (вузька збіжність — Муавр — Лаплас).
> 3. **На всій прямій:** $\hat\mu_n(\pi\sqrt n)=(\cos\pi)^n=\pm1$, а $e^{-\pi^2n/2}\approx0$. Закон гратчастий (крок $2/\sqrt n$), тому $\hat\mu_n$ періодична — *компактність $T$ суттєва*.
>
> **Відповідь:** $(\cos\frac t{\sqrt n})^n$; похибка на $[-3,3]$ порядку $1/n$; на $\mathbb R$ sup дорівнює 1. Тести `test_thm72_char_functions_uniform_on_compact`, `test_thm72_needs_compact_t`; рисунок — [[#^proof-72|після теореми 72]].

^task-char

## Перевірка

- [ ] Звірка: [[#^verify-p630-narrow|с. 630–645]], [[#^verify-p645-narrow|с. 645–657]], [[#^verify-terms|термінологія]].
- [ ] Доведення (частина 1): [[#^proof-ex-densities|густини]], [[#^proof-ex-1-4|приклади 1°–4°]], [[#^proof-62|теорема 62]], [[#^proof-63|теорема 63]], [[#^proof-cor-62-63|наслідки 1–3]], [[#^proof-baire|лема Бера]], [[#^proof-65|теорема 65]], [[#^proof-cor-65|наслідки 1–2]].
- [ ] Доведення (частина 2): [[#^proof-66|теорема 66]], [[#^proof-67|теорема 67]], [[#^proof-ex-dirac|приклади 1, 2]], [[#^proof-68|теорема 68]], [[#^proof-69|теорема 69]], [[#^proof-71|теорема 71]], [[#^proof-72|теорема 72]].
- [ ] Прогалини: [[#^gap-ex-3|норма в прикладі 3°]], [[#^gap-norm-dirac|‖μₖ − δ‖_K → 2]].
- [ ] Наші доповнення: вправи 1 (теорема 64), 5–7, таблиця контрприкладів, задачі 1–7.

## Відкриті питання

- #q Теорема 62 вимагає $\mu_n\ge0$. Для знакозмінних $\mu_n$ з обмеженими $\|\mu_n\|_K$ (наслідок 1 це гарантує) чи досить інтегровності за Ріманом відносно $|\mu|$, чи потрібна ще якась умова на $|\mu_n|$? Контрприклад: $\mu_n=\delta_{(1/n)}-\delta_{(-1/n)}\to0$ широко, $f=\chi_{]0,1]}$: $\mu_n(f)=1\not\to0$, хоча $f$ інтегровна за Ріманом відносно $\mu=0$. Отже, знак істотний.
- #q Теорема 71 — для послідовності. Для сімейства мір відносна компактність у вузькій топології рівносильна обмеженості мас і щільності (теорема Прохорова). Шварц у т. 1 її не доводить. Чи виводиться вона з теореми Ріса (двоїстість $\mathscr C_0(X)'$) і теореми 71 так само коротко, як теорема 69 з Банаха — Штейнгауза?
- #q Теорема 72 дає пряму половину теореми Леві. Обернена — поточкова збіжність $\hat\mu_n\to\psi$, $\psi$ неперервна в нулі ⇒ вузька збіжність — потребує щільності, яку дає саме неперервність $\psi$ у нулі. Де це в Шварца (гл. про перетворення Фур'є)?
