---
type: section
node: an.03.05
src: "schwartz-1 с. 247–257"
created: 2026-12-16
tags: [section]
---

# §03.05 Формула скінченних приростів

*Mean value inequality* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.04 Chain rule|§03.04]] · далі: [[an.03.06 Higher-order derivatives|§03.06]]

Джерело: Шварц, т. 1, с. 247–257. Сторінки: `uv run mathkit section an.03.05 --render`.

> [!en] In a nutshell
> (III, 3; 13) describes increments for *infinitely small* $\vec h$; the mean value theorem bounds them for *finite* $\vec h$. For real-valued $f$ the equality $f(x+\vec h)-f(x)=f'(x+\theta\vec h)\vec h$ survives (Theorem 13A). For vector-valued maps it fails: $e^{2\pi ix}$ returns to its start, yet its derivative never vanishes. What survives is the *inequality* (Theorem 13): $\|f(x+\vec h)-f(x)\|\le M\|\vec h\|$ if $\|f'\|\le M$ on the open segment. It is proved through a lemma, $\|\vec f'\|\le g'\Rightarrow\|\vec f(1)-\vec f(0)\|\le g(1)-g(0)$, by "continuous induction" on the closed set $A_\varepsilon$. Remarks: one-sided derivatives suffice, and strictness propagates. Corollaries: $\|f(x+\vec h)-f(x)-L\vec h\|\le\sup\|f'-L\|\,\|\vec h\|$; on a *convex* set a bounded derivative gives a Lipschitz map; a uniformly continuous $f'$ gives uniform differentiability. Theorem 14: if $f'(x)\to L$ as $x\to c$, then $f'(c)=L$. Theorem 15: $f$ is $C^1$ iff its partial derivatives exist and are continuous; it is enough that all but one are continuous for $f'$ to exist.

## Навіщо цей розділ

Означення похідної (III, 3; 13) — твердження про нескінченно малі прирости. Воно не каже нічого про те, на скільки зміниться $f$ при зсуві на $\vec h=0.1$. Для цього й потрібна формула скінченних приростів — головний «робочий інструмент» аналізу. Через неї доводять, що похідна нуль ⇒ стала, неперервні частинні ⇒ диференційовність (теорема 15), перестановність похідних (§6), теорему про неявну функцію (§8), оцінки збіжності чисельних методів.

Принципова відмінність від шкільного Лагранжа: для векторних функцій **рівність** хибна, і Шварц будує все на **нерівності**. Вона доводиться без жодної «точки $c$», лише через неперервність і означення похідної, тож працює для кривих у будь-якому банаховому просторі. Цей прийом — «нехай $\beta$ — найбільша точка, до якої оцінка правильна; тоді вона правильна трохи далі» — універсальний. Він же доводить лему Гронвалла, оцінки для ODE і принципи максимуму.

Що варто винести:
1. $\|f(x+\vec h)-f(x)\|\le\sup_{]x,x+\vec h[}\|f'\|\cdot\|\vec h\|$ — для будь-яких $E,F$; потрібна диференційовність лише у внутрішніх точках відрізка.
2. На опуклій множині обмежена похідна ⇒ ліпшицевість. Без опуклості — ні (розріз площини).
3. Неперервні частинні похідні ⇒ $C^1$. Саме тому підручники вимагають їх у ланцюговому правилі — це зручна достатня умова, хоча потрібна лише диференційовність.

## Розбір

### Рівність для дійсних функцій і чому її немає для векторних (с. 247–249)

> [!thm] Теорема 13A · с. 248 · *Mean value equality for real functions*
> $f$ — дійсна неперервна функція на відкритій $\Omega$ дійсного афінного нормованого $E$. Якщо відрізок $[x,x+\vec h]\subset\Omega$ і $f$ має похідне відображення в кожній точці $]x,x+\vec h[$, то
> $$f(x+\vec h)-f(x)=f'(x+\theta\vec h)\vec h\in\mathbb R,\qquad0<\theta<1.\tag{III, 5; 0}$$
>
> *Спирається на:* [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value|теорема 5 (Лагранж)]] · [[an.03.04 Chain rule#^thm-chain|теорема 11]]

^thm-mvt-real

> [!proof]- Доведення
> 1. $\Phi(t)=f(x+t\vec h)$ на $[0,1]$ — композиція $t\mapsto x+t\vec h$ і $f$.
> 2. $\Phi$ неперервна на $[0,1]$ (теорема 10 гл. II) і диференційовна на $]0,1[$ з $\Phi'(t)=f'(x+t\vec h)\vec h$ (III, 5; 0₂) — *[[an.03.04 Chain rule#^thm-chain|теорема 11]]*.
> 3. $\Phi(1)-\Phi(0)=f(x+\vec h)-f(x)$; застосовуємо (III, 2; 2) до $\Phi$ — *[[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value|теорема 5]]*.
>
> Тест: `test_theorem13a_theta_exists`.

> [!counterex] Для векторних (і комплексних) функцій рівності немає · с. 248–249
> $f(x)=e^{2\pi ix}$ на $[0,1]$ — функція $\mathbb R\to\mathbb C=\mathbb R^2$. $f(0)=f(1)=1$, тож рівність (III, 2; 2) вимагала б $c\in\,]0,1[$ з $f'(c)=0$. Але $f'(x)=2\pi ie^{2\pi ix}$, $|f'|\equiv2\pi$ — ніде не нуль.
>
> *Спирається на:* [[#^thm-mvt-real|теорема 13A]]

^counterex-circle

Lean: `Atlas.An0305.circle_endpoints`, `Atlas.An0305.circle_deriv_ne_zero`; тест `test_complex_mvt_fails`.

![[an.03.05-complex-mvt.svg]]

Геометрично: рівність Лагранжа стверджує, що якийсь **один** вектор швидкості паралельний хорді і має правильну довжину. Для кривої в площині швидкість обертається, і такого вектора може не бути. Нерівність же стверджує лише, що хорда не довша за шлях, а шлях не довший за $M\cdot$час.

### Теорема 13 і лема (с. 249–251) · *Mean value inequality*

> [!thm] Теорема 13 · с. 249 · *Mean value inequality*
> $f$ — неперервне відображення відкритої $\Omega$ афінного нормованого $E$ в афінний нормований $F$. Якщо $[x,x+\vec h]\subset\Omega$ і $f$ має похідну в кожній точці **відкритого** інтервалу $]x,x+\vec h[$ з нормою $\le M$, то
> $$\|\overrightarrow{f(x+\vec h)-f(x)}\|\le M\|\vec h\|.\tag{III, 5; 1}$$
>
> *Спирається на:* [[#^lemma-curve|лема]] · [[an.03.04 Chain rule#^thm-chain|теорема 11]]

^thm-mvt

> [!thm] Лема · с. 249 · *Curve vs scalar comparison*
> $\vec f:[0,1]\to F$, $g:[0,1]\to\mathbb R$ неперервні на $[0,1]$ і диференційовні на $]0,1[$. Якщо
> $$\|\vec f'(x)\|\le g'(x)\quad(0<x<1),\tag{III, 5; 2}$$
> то $\|\vec f(1)-\vec f(0)\|\le g(1)-g(0)$ (III, 5; 3).
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-total|означення похідної]] · [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value|замкнена множина на $[0,1]$ має максимум]]

^lemma-curve

> [!proof]- Доведення леми
> 1. **Множина.** Зафіксуємо $\varepsilon>0$. $A_\varepsilon=\{x\in[0,1]:\ \|\vec f(x)-\vec f(0)\|\le g(x)-g(0)+\varepsilon x+\varepsilon\}$ (III, 5; 4).
> 2. **Замкненість.** $x\mapsto\|\vec f(x)-\vec f(0)\|-g(x)+g(0)-\varepsilon x-\varepsilon$ (III, 5; 4₂) неперервна, і $A_\varepsilon$ — прообраз $]-\infty,0]$. Отже, $A_\varepsilon$ замкнена й містить свою верхню грань $\beta$ — *прообраз замкненої*.
> 3. **$\beta\ne0$.** У нулі функція (III, 5; 4₂) дорівнює $-\varepsilon<0$, тож за неперервністю $A_\varepsilon$ містить окіл нуля.
> 4. **$\beta<1$ неможливо.** За означенням похідної є $\delta>0$ ($\beta+\delta\le1$) з
> $$\|\vec f(\beta+\delta)-\vec f(\beta)\|\le\|\vec f'(\beta)\|\delta+\tfrac\varepsilon2\delta\le g'(\beta)\delta+\tfrac\varepsilon2\delta,\qquad g(\beta+\delta)-g(\beta)\ge g'(\beta)\delta-\tfrac\varepsilon2\delta\tag{III, 5; 5}$$
> — *(III, 3; 13) для $\vec f$ і $g$ у точці $\beta$, плюс (III, 5; 2)*. Звідси $\|\vec f(\beta+\delta)-\vec f(\beta)\|\le g(\beta+\delta)-g(\beta)+\varepsilon\delta$ (III, 5; 6).
> 5. Додамо нерівність для $\beta\in A_\varepsilon$ (III, 5; 6₂): $\|\vec f(\beta+\delta)-\vec f(0)\|\le g(\beta+\delta)-g(0)+\varepsilon(\beta+\delta)+\varepsilon$ (III, 5; 6₃) — *нерівність трикутника*. Тобто $\beta+\delta\in A_\varepsilon$ — суперечність з максимальністю $\beta$.
> 6. **Отже $\beta=1$:** $\|\vec f(1)-\vec f(0)\|\le g(1)-g(0)+2\varepsilon$ (III, 5; 6₄). $\varepsilon$ довільне ⇒ (III, 5; 3).
>
> Lean: `Atlas.An0305.curve_bound`. Тести: `test_lemma_curve_vs_scalar`, `test_lemma_strict_remark2`.

![[an.03.05-lemma-anim.webp]]

> [!gap] Чому в кроці 4 потрібна диференційовність лише у внутрішніх точках
> Точка $\beta$ лежить у $]0,1[$ — тут похідна є. Кінці $0$ і $1$ використовуються лише через неперервність (крок 3 і замкненість $A_\varepsilon$). Тому лема (і теорема 13) не вимагає диференційовності в кінцях. Це суттєво для теореми 14 нижче, де в одному кінці похідна якраз невідома.

^gap-endpoints

> [!proof]- Доведення теореми 13
> 1. $\Phi(t)=f(x+t\vec h)$, $\Phi'(t)=f'(x+t\vec h)\vec h$ (III, 5; 7) — *[[an.03.04 Chain rule#^thm-chain|теорема 11]]*.
> 2. $\|\Phi'(t)\|\le\|f'(x+t\vec h)\|\|\vec h\|\le M\|\vec h\|$ — *норма оператора*.
> 3. Лема з лінійною $g(t)=M\|\vec h\|t$: $\|\Phi(1)-\Phi(0)\|\le M\|\vec h\|$ — це (III, 5; 1).
>
> Lean: `Atlas.An0305.mean_value_ineq`. Тест: `test_theorem13_inequality`.

**Зауваження до леми.**
1. Досить **правих** похідних і $\|\vec f'_+\|\le g'_+$ — це видно з доведення (крок 4 рухається праворуч). Заміна $\vec f(x),g(x)\to-\vec f(1-x),-g(1-x)$ дає те саме для лівих.
2. **Строгість.** Якщо хоч в одній $c\in\,]0,1[$ маємо $\|\vec f'_+(c)\|<g'_+(c)$, то $\|\vec f(1)-\vec f(0)\|<g(1)-g(0)$. Нехай $\delta=g'_+(c)-\|\vec f'_+(c)\|$. Тоді для малого $h>0$: $\|\vec f(c+h)-\vec f(c)\|\le g(c+h)-g(c)-\frac\delta3h$ (III, 5; 6₅). Застосуємо лему на $[0,c]$ і $[c+h,1]$ (III, 5; 6₆) і додамо.
3. Для **дійсної** $f$ досить похідної всюди на $[0,1]$, скінченної або $-\infty$, і $f'_+\le g'_+$. Тоді $f(1)-f(0)\le g(1)-g(0)$ (без модуля), зі строгістю як у 2°.
4. Звідси — узагальнення з зауважень після теорем 4, 5, 7 у [[an.03.02 Real functions of a real variable. One-sided continuity#^counterex-rolle|§03.02]]. Наприклад, Ролль з правою похідною: $f'_+<0$ всюди неможливо (з $g=0$ вийшло б $f(1)-f(0)<0$), так само $f'_+>0$. Отже, є $c_1$ з $f'_+(c_1)\le0$ і $c_2$ з $f'_+(c_2)\ge0$. Тест: `test_remark4_rolle_right_derivative`.

> [!verify] Опечатка в зауваженні 2° (с. 250)
> У скані: $\|\vec f(c+h)-\vec f(c)\|\le\|\vec f'_+(c)\|h+\frac13h=g'_+(c)-\frac23\delta h$ і $g(c+h)-g(c)\ge g'_+(c)-\frac\delta3h$. Мабуть, має бути $\|\vec f'_+(c)\|h+\frac\delta3h=\bigl(g'_+(c)-\frac23\delta\bigr)h$ і $g(c+h)-g(c)\ge\bigl(g'_+(c)-\frac\delta3\bigr)h$ (пропущені $\delta$ і дужки). Тоді різниця дає (III, 5; 6₅) з $-\frac\delta3h$. Звір зі сканом.

^verify-p250-typo

> [!verify] с. 247–251: теореми 13A, 13, лема, зауваження
> Звір: (III, 5; 0), (III, 5; 0₂) і виноску про $\mathbb R\to\mathbb C$; приклад $e^{2i\pi x}$; формулювання теореми 13 («открытого интервала $]x,x+\vec h[$»); лему (III, 5; 2)–(III, 5; 6₄), зокрема $\frac\varepsilon2$ в (III, 5; 5); зауваження 1°–4° (позначення $f'_\text{п}$ — права похідна); (III, 5; 7).

^verify-p247-mvt

### Наслідки (с. 251–253) · *Corollaries*

> [!thm] Наслідок 1 · с. 251–252 · *Linear correction*
> $L:\vec E\to\vec F$ лінійне неперервне. За умов теореми 13
> $$\|\overrightarrow{f(x+\vec h)-f(x)}-L\vec h\|\le\omega\|\vec h\|,\qquad\omega=\sup_{\xi\in]x,x+\vec h[}\|f'(\xi)-L\|.\tag{III, 5; 8}$$
> Зазвичай $f$ диференційовна в $x$ і $L=f'(x)$.
>
> *Спирається на:* [[#^thm-mvt|теорема 13]]

^cor-linear

Доведення: теорема 13 для $\xi\mapsto f(\xi)-L(\xi-x)$, похідна якої $f'(\xi)-L$. Lean: `Atlas.An0305.mean_value_linear`; тест `test_corollary1_linear_correction`.

> [!thm] Наслідок 2 · с. 252 · *Bounded derivative on a convex set ⇒ Lipschitz*
> $\Omega$ відкрита **опукла**, $f:\Omega\to F$ диференційовна, $\|f'\|\le M$ всюди. Тоді $\|f(x')-f(x'')\|\le M\|x'-x''\|$ (III, 5; 9): $f$ ліпшицева і, отже, рівномірно неперервна.
>
> *Спирається на:* [[#^thm-mvt|теорема 13]] · [[an.03.01 Affine spaces#^def-convex|опуклість]] · [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity|рівномірна неперервність]]

^cor-lipschitz

Lean: `Atlas.An0305.lipschitz_of_bounded_deriv`.

> [!counterex] «Умова опуклості вельми суттєва» (виноска, с. 252)
> $\Omega=\{r>1\}\setminus\{(x,0):x<0\}$ — площина без круга й розрізу; $\varphi=\arg(x,y)\in\,]-\pi,\pi[$. Тут $\|\varphi'\|=1/r<1$, але $\varphi(-2,\pm\varepsilon)\to\pm\pi$: точки близькі, значення — ні. Відрізок між ними перетинає розріз, і теорема 13 не застосовна. Правильне твердження для зв'язних областей: $\|f(x')-f(x'')\|\le M\cdot d_\Omega(x',x'')$, де $d_\Omega$ — довжина найкоротшого шляху **в** $\Omega$.
>
> *Спирається на:* [[#^cor-lipschitz|наслідок 2]]

^counterex-slit

Тест: `test_corollary2_needs_convexity`.

![[an.03.05-slit-plane.svg]]

> [!thm] Наслідок 3 · с. 252 · *Uniform differentiability*
> $f:E\to F$ диференційовна, і $f'$ **рівномірно** неперервна з $E$ у $\mathcal L(\vec E;\vec F)$. Тоді $x\mapsto\frac{f(x+\vec h)-f(x)-f'(x)\vec h}{\|\vec h\|}$ прямує до $\vec0$ рівномірно за $x$ при $\vec h\to0$.
>
> *Спирається на:* [[#^cor-linear|наслідок 1]] · [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity|рівномірна неперервність]]

^cor-uniform

Доведення: для $\varepsilon$ беремо $\eta$ з рівномірної неперервності $f'$. При $\|\vec h\|\le\eta$ величина $\omega$ в (III, 5; 8) з $L=f'(x)$ не більша за $\varepsilon$ — для всіх $x$ одразу.

**Зауваження.** 1) Для $E=\mathbb K$: $\frac{f(x+h)-f(x)}h\to f'$ рівномірно — $f$ **рівномірно диференційовна**. 2) Якщо $f$ задана лише на відкритій $\Omega$ (або на напіввідкритому чи замкненому інтервалі), обмежимося $\|\vec h\|\le\delta$. Тоді все визначене на $\Omega_\delta=\{x:\ d(x,\complement\Omega)>\delta\}$, і рівномірна збіжність має місце там. Тест: `test_corollary3_uniform_differentiability` (sin — так, $x^3$ на $\mathbb R$ — ні).

![[an.03.05-uniform-diff.svg]]

> [!thm] Теорема 14 · с. 253 · *Derivative as the limit of derivatives*
> $\Omega\subset E$ відкрита, $c\in\Omega$, $\Omega_0=\Omega\setminus\{c\}$, $f:\Omega\to F$ неперервна, диференційовна в $\Omega_0$. Якщо $f'(x)\to L\in\mathcal L(\vec E;\vec F)$ при $x\in\Omega_0$, $x\to c$, то $f$ диференційовна в $c$ і $f'(c)=L$.
>
> *Спирається на:* [[#^cor-linear|наслідок 1]] · [[#^gap-endpoints|диференційовність у кінцях не потрібна]]

^thm-limit-derivative

> [!proof]- Доведення
> 1. (III, 5; 8) з $x=c$: $\|f(c+\vec h)-f(c)-L\vec h\|\le\omega(\vec h)\|\vec h\|$, $\omega(\vec h)=\sup_{\xi\in]c,c+\vec h[}\|f'(\xi)-L\|$ — *наслідок 1; у кінці $c$ похідна не потрібна*.
> 2. $\omega(\vec h)\to0$ при $\vec h\to0$ — *$f'(\xi)\to L$, а $]c,c+\vec h[\subset\Omega_0$*. Отже, $L$ — похідна в $c$ за (III, 3; 13).
>
> Шварц: «тепер видно, чому в теоремі 13 і наслідку 1 суттєво не припускати диференційовності в кінцях». Lean: `Atlas.An0305.deriv_of_limit`. Тести: `test_theorem14_limit_of_derivatives`, `test_theorem14_not_necessary`.

![[an.03.05-theorem14.svg]]

> [!verify] с. 251–253: наслідки 1–3, теорема 14
> Звір: (III, 5; 8) (sup по **відкритому** інтервалу); наслідок 2, (III, 5; 9) і виноску «Условие выпуклости весьма существенно»; наслідок 3 і зауваження 1°–2° ($\Omega_\delta$ — відстань до $\complement\Omega$ більша за $\delta$); формулювання теореми 14.

^verify-p251-corollaries

### Повна і частинна диференційовність (с. 253–257) · *Theorem 15*

> [!thm] Теорема 15 · с. 253–254 · *$C^1$ iff continuous partial derivatives*
> $E_1,E_2,F$ — афінні нормовані, $f:\Omega\subset E_1\times E_2\to F$, $\Omega$ відкрита. $f$ неперервно диференційовна в $\Omega$ ⟺ частинні похідні $\frac{\partial f}{\partial x_1}$, $\frac{\partial f}{\partial x_2}$ існують і неперервні в $\Omega$.
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps|теорема 9]] · [[#^cor-linear|наслідок 1]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear|теорема 51 (II, 13; 26–30)]]

^thm-c1-partials

> [!proof]- Доведення
> 1. **Норми.** Лінійне неперервне $u:\vec E_1\times\vec E_2\to\vec F$ розкладається як $u(\vec h_1,\vec h_2)=u_1\vec h_1+u_2\vec h_2$, і $\|u_1\|\le\|u\|$, $\|u_2\|\le\|u\|$, $\|u\|\le\|u_1\|+\|u_2\|$ (III, 5; 10) — *(II, 13; 26–30)*.
> 2. **⇒.** За теоремою 9 частинні існують і $f'=(\partial_1f,\partial_2f)$. $\|f'(x)-f'(x_0)\|\to0$ ⇒ за першою нерівністю (10) $\|\partial_if(x)-\partial_if(x_0)\|\to0$.
> 3. **⇐: розклад приросту** по ламаній (III, 5; 11): $f(a_1+\vec h_1,a_2+\vec h_2)-f(a_1,a_2)=[f(a_1+\vec h_1,a_2+\vec h_2)-f(a_1+\vec h_1,a_2)]+[f(a_1+\vec h_1,a_2)-f(a_1,a_2)]$. Тут $\|\vec h_i\|\le\rho$, щоб усе лежало в $\Omega$.
> 4. **Другий відрізок (по $x_2$).** Наслідок 1 для $x_2\mapsto f(a_1+\vec h_1,x_2)$ з $L=\partial_2f(a_1,a_2)$: $[\dots]=\partial_2f(a_1,a_2)\vec h_2+\vec\omega\|\vec h_2\|$ (III, 5; 12), де $\|\vec\omega\|\le\sup_{0<\theta<1}\|\partial_2f(a_1+\vec h_1,a_2+\theta\vec h_2)-\partial_2f(a_1,a_2)\|$ (III, 5; 13). Це $\to0$ при $\vec h\to0$ — *неперервність $\partial_2f$ у $(a_1,a_2)$*.
> 5. **Перший відрізок (по $x_1$).** За означенням частинної похідної: $[\dots]=\partial_1f(a_1,a_2)\vec h_1+\vec\alpha\|\vec h_1\|$, $\vec\alpha\to0$ (III, 5; 14) — *тут неперервність $\partial_1f$ не потрібна*.
> 6. **Разом** (III, 5; 15): $=\bigl(\partial_1f\,\vec h_1+\partial_2f\,\vec h_2\bigr)+\bigl(\vec\alpha\|\vec h_1\|+\vec\omega\|\vec h_2\|\bigr)$. Перша дужка — лінійне неперервне $u$ з $u_i=\partial_if(a)$. Норма другої $\le(\|\vec\alpha\|+\|\vec\omega\|)\|\vec h\|$, і $\|\vec\alpha\|+\|\vec\omega\|\to0$. Отже, $f'(a)$ існує.
> 7. **Неперервність $f'$** — з другої нерівності (10): $\|f'(x)-f'(x_0)\|\le\sum_i\|\partial_if(x)-\partial_if(x_0)\|\to0$.
>
> Тести: `test_theorem15_continuous_partials`, `test_theorem15_partials_discontinuous_in_counterexample`.

![[an.03.05-theorem15-path.svg]]

**Зауваження.**
1. Для **існування** $f'$ досить неперервності $\partial_2f$ і лише **існування** $\partial_1f$ — видно з кроків 4–5. Для неперервності $f'$ цього не досить. Тест: `test_theorem15_remark1_one_partial_enough` ($x^2\sin\frac1x+y$).
2. Те саме для $n$ множників: досить неперервності всіх частинних, крім однієї, і існування цієї однієї.
3. **Параметр.** Якщо $f$ залежить від параметра $\lambda$ з топологічного $\Lambda$ і $\partial_if(x_1,x_2,\lambda)$ неперервні за $(x_1,x_2,\lambda)$, то так само $f'(x_1,x_2,\lambda)$. Це основа диференціювання розв'язків ODE за параметрами.

> [!thm] Наслідки 1–2 теореми 15 · с. 256–257 · *Coordinates*
> $E$ скінченновимірний з координатами $0,(\vec e_j)_{j\in J}$: $f$ класу $C^1$ ⟺ частинні похідні $\frac{\partial f}{\partial x_j}$ неперервні в $\Omega$. Якщо ще й $F$ скінченновимірний з координатами $(\vec f_i)$, то $f\in C^1$ ⟺ функції $F_i$ мають неперервні звичайні частинні похідні $\frac{\partial F_i}{\partial x_j}$.
>
> *Спирається на:* [[#^thm-c1-partials|теорема 15]] · [[an.03.03 Derivative of a map between affine spaces#^thm-product-target|теорема 8₄]]

^cor-c1-coordinates

Шварц тут коментує педагогіку. Курси, які для ланцюгового правила вимагають неперервних частинних похідних, вимагають **забагато**: ця умова дає існування **і неперервність** повної похідної, а теоремі 11 потрібне лише існування. Але неперервність частинних — умова, яку легко перевірити, а саме лише існування частинних нічого не дає ([[an.03.03 Derivative of a map between affine spaces#^counterex-directional|(III, 3; 9)]]).

> [!verify] с. 253–257: теорема 15, зауваження, наслідки
> Звір: формулювання теореми 15; посилання (II, 13; 26), (II, 13; 28), (II, 13; 30); (III, 5; 10)–(III, 5; 15), зокрема межі $0<\theta<1$ у (III, 5; 13); зауваження 1°–3°; наслідки 1, 2 (виноска — позначення (III, 3; 16)); коментар про курси аналізу.

^verify-p253-thm15

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без неї |
|---|---|---|
| рівність (III, 5; 0) | $F=\mathbb R$ | $e^{2\pi ix}$: $f(0)=f(1)$, $f'\ne0$ |
| ліпшицевість (наслідок 2) | $\Omega$ опукла | $\arg$ на площині з розрізом |
| рівномірна диференційовність (наслідок 3) | $f'$ рівномірно неперервна | $x^3$ на $\mathbb R$ |
| теорема 14 | $f$ неперервна в $c$ | $\operatorname{sgn}x$: $f'=0$ поза 0, але розривна |
| теорема 14 — лише достатня | — | $x^2\sin\frac1x$: $f'(0)=0$, $\lim f'$ немає |
| теорема 15 | частинні **неперервні** | (III, 3; 9): частинні є, похідної немає |
| $C^1$ з теореми 15 | **усі** частинні неперервні | $x^2\sin\frac1x+y$: $f'$ є, але не $C^1$ |

## Застосування

### Оптимізація і ML

> [!ml] Лема про спуск і крок $1/L$
> Якщо $\|f''\|\le L$ на опуклій множині, наслідок 2 для $\nabla f$ дає $\|\nabla f(x)-\nabla f(y)\|\le L\|x-y\|$ ($L$-гладкість). Тоді наслідок 1 у інтегральній формі дає лему про спуск $f(y)\le f(x)+f'(x)(y-x)+\frac L2\|y-x\|^2$, звідки градієнтний спуск з кроком $1/L$ монотонно зменшує $f$. Це основна оцінка в теорії збіжності SGD/Adam, і вона ж пояснює, чому learning rate обмежується кривиною.

![[an.03.05-descent-lemma.svg]]

> [!ml] Сертифікати робастності й спектральна нормалізація
> Для мережі $f$ теорема 13 дає $\|f(x+\delta)-f(x)\|\le\sup_{[x,x+\delta]}\|J_f\|\cdot\|\delta\|$. Якщо глобально $\|J_f\|\le\prod_k\|W_k\|$ (для 1-ліпшицевих активацій), отримуємо сертифікат: жодне збурення норми $<\varepsilon$ не змінить клас, якщо зазор логітів $>2\varepsilon\prod\|W_k\|$. Спектральна нормалізація (GAN, Lipschitz-мережі) обмежує саме цей добуток. Опуклість простору входів ($\mathbb R^n$) робить наслідок 2 застосовним без застережень.

### Чисельні методи і ODE

> [!ml] Оцінки похибок і зауваження 3° про параметри
> Наслідок 1 — основа оцінок методу Ньютона: $\|F(x)-F(x^*)-F'(x^*)(x-x^*)\|\le\sup\|F'-F'(x^*)\|\cdot\|x-x^*\|$. Звідси квадратична збіжність, якщо $F'$ ліпшицева. Зауваження 3° (неперервність за параметром) — це те, що дозволяє диференціювати розв'язок ODE за параметрами й початковими умовами. На цьому стоять adjoint-метод у Neural ODE і чутливість у SciML.

### Аналіз

Лема з «неперервною індукцією» — шаблон для лем Гронвалла ($\|u'\|\le k\|u\|$ ⇒ $\|u(t)\|\le\|u(0)\|e^{kt}$; візьміть $g=\|u(0)\|e^{kt}$) і принципів порівняння для диференціальних нерівностей. Теорема 14 часто «склеює» функції: кусково заданий сплайн із неперервною похідною в точках склейки диференційовний і там.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| формула (нерівність) скінченних приростів | mean value theorem (inequality) | формула конечных приращений | formule (inégalité) des accroissements finis |
| нескінченно малі прирости | infinitesimal increments | бесконечно малые приращения | accroissements infiniment petits |
| умова Ліпшиця | Lipschitz condition | условие Липшица | condition de Lipschitz |
| рівномірно диференційовна | uniformly differentiable | равномерно дифференцируемая | uniformément dérivable |
| повна / частинна диференційовність | total / partial differentiability | полная / частная дифференцируемость | différentiabilité totale / partielle |
| лема про спуск | descent lemma | (лемма о спуске) | lemme de descente |

> [!verify] Терміни
> Російські — зі скану: «формула конечных приращений», «бесконечно малых приращений», «условию Липшица», «равномерно дифференцируема», «полная дифференцируемость и частная дифференцируемость». «Лема про спуск» — термін з оптимізації, у Шварца відсутній.

^verify-terms-mvt

## Код і тести

- Математика (`src/mathkit/core/derivatives.py`):
  - теорема 13 і 13A: `mvt_ratio`, `mvt_thetas`;
  - лема: `lemma_set`;
  - контрприклад до наслідку 2: `slit_angle`;
  - наслідок 3: `uniform_remainder`.
- Тести: `tests/theorems/test_an_03_05_mean_value.py` — 14 тестів.
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_mean_value.py` — 6 статичних і анімація леми.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/MeanValue.lean`
> - теорема 13 і наслідки 1–2: `Atlas.An0305.mean_value_ineq`, `Atlas.An0305.mean_value_linear`, `Atlas.An0305.lipschitz_of_bounded_deriv`;
> - лема для кривої: `Atlas.An0305.curve_bound`;
> - контрприклад $e^{2\pi ix}$: `Atlas.An0305.circle_endpoints`, `Atlas.An0305.circle_deriv_ne_zero`;
> - теорема 14 для $\mathbb R$: `Atlas.An0305.deriv_of_limit`.
>
> У mathlib теорема 13 сформульована відразу для опуклих множин (`Convex.norm_image_sub_le_of_norm_hasFDerivWithin_le`), тобто в силі наслідку 2. Теорема 15 у загальному вигляді в mathlib відсутня (є для `ContDiff` через `contDiff_prod_iff`-подібні твердження).

## Вправи

**1.** Доведіть: якщо $f'\equiv0$ на зв'язній відкритій $\Omega$, то $f$ стала.

> [!solution]-
> 1. Для $a\in\Omega$ множина $A=\{x\in\Omega:f(x)=f(a)\}$ замкнена в $\Omega$ — *неперервність*.
> 2. $A$ відкрита: для $x\in A$ візьмемо кулю $B(x,r)\subset\Omega$. Куля опукла, тож за наслідком 2 з $M=0$ $f$ стала на ній.
> 3. $\Omega$ зв'язна, $A\ne\varnothing$ ⇒ $A=\Omega$ — *[[an.02.09 Connected spaces|зв'язність]]*. Без зв'язності — ні: індикатор однієї з двох компонент.

**2.** Знайдіть найменше $M$ у (III, 5; 1) для $f(x,y)=(\cos x,\sin y)$ і покажіть, що для $\vec h=(\pi,\pi)$ нерівність не стає рівністю.

> [!solution]-
> 1. $f'=\operatorname{diag}(-\sin x,\cos y)$, $\|f'\|=\max(|\sin x|,|\cos y|)\le1$; $M=1$.
> 2. З $(0,0)$ до $(\pi,\pi)$: $\|f(\pi,\pi)-f(0,0)\|=\|(-2,0)\|=2<\pi\sqrt2=M\|\vec h\|$. Строгість — зауваження 2°: у точці $(\pi/2,\pi/2)$ похідна дорівнює $\operatorname{diag}(-1,0)$ — вона зменшує компоненту вздовж $\vec h$.

**3.** $f:\mathbb R^2\to\mathbb R$ має $\partial f/\partial y$ неперервну, а $\partial f/\partial x$ лише існує. Чи диференційовна $f$? Наведіть приклад, коли вона не $C^1$.

> [!solution]-
> Так (зауваження 1° до теореми 15). Приклад: $f=g(x)+y$, $g=x^2\sin\frac1x$. $\partial_yf=1$ неперервна, $\partial_xf=g'$ існує всюди, але розривна в $x=0$. $f'(0,0)=(0,1)$ існує, але $f'$ розривна, тож $f\notin C^1$.

**4.** Покажіть, що $f(x)=\sqrt{|x|}$ на $[-1,1]$ не ліпшицева, і поясніть, яка умова наслідку 2 порушена.

> [!solution]-
> $|f(h)-f(0)|/|h|=|h|^{-1/2}\to\infty$. $[-1,1]$ опуклий, але $f$ не диференційовна в 0, а поза нулем $|f'|=\frac1{2\sqrt{|x|}}$ необмежена. Порушена умова $\|f'\|\le M$.

**5.** Доведіть лему Гронвалла: $\|\vec u'(t)\|\le k\|\vec u(t)\|$ на $[0,T]$, $\vec u(0)\ne0$ ⇒ $\|\vec u(t)\|\le\|\vec u(0)\|e^{kt}$.

> [!solution]-
> 1. Нехай $\varphi(t)=\|\vec u(t)\|$. З нерівності трикутника $|\varphi(t+s)-\varphi(t)|\le\|\vec u(t+s)-\vec u(t)\|$, тож $\varphi$ має «верхню праву похідну» $\le\|\vec u'(t)\|\le k\varphi(t)$.
> 2. $\psi=\varphi e^{-kt}$: верхня права похідна $\le0$. За зауваженням 1° до леми (для правих похідних) і зауваженням 3° (дійсна функція, $g=0$): $\psi(t)\le\psi(0)$.
> 3. Отже, $\|\vec u(t)\|\le\|\vec u(0)\|e^{kt}$. Застосування — стійкість ODE і вибухи градієнтів у RNN (оцінка $\|h_t\|\le\|h_0\|\,\|W\|^t$ — дискретний аналог).

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Стала Ліпшиця мережі

$f(x)=W_2\tanh(W_1x)$, $W_1=\begin{psmallmatrix}2&0\\0&1\end{psmallmatrix}$, $W_2=\begin{pmatrix}1&1\end{pmatrix}$. Оцініть сталу Ліпшиця на $\mathbb R^2$ і знайдіть її точне значення.

> [!solution]- Розв'язок
> 1. $f'(x)=W_2\operatorname{diag}(1-\tanh^2(W_1x))W_1$. $\|\operatorname{diag}\|\le1$ ⇒ $\|f'\|\le\|W_2\|\|W_1\|=\sqrt2\cdot2\approx2.83$.
> 2. Точно: $f'(x)=(2(1-\tanh^2 2x_1),\ 1-\tanh^2x_2)$, і в нулі $\|f'(0)\|=\|(2,1)\|=\sqrt5\approx2.24$. Це максимум, бо $1-\tanh^2\le1$ досягає 1 лише в нулі.
> 3. $\mathbb R^2$ опуклий ⇒ за наслідком 2 стала Ліпшиця $=\sup\|f'\|=\sqrt5$.
>
> **Відповідь:** оцінка добутком норм $2\sqrt2$, точна стала $\sqrt5$. Тест: `test_theorem13_inequality` (та сама нерівність для випадкових tanh-мереж).
>
> ![[an.03.05-descent-lemma.svg]]

### Задача 2. Похибка лінеаризації

Оцініть $|\sqrt{4.1}-2-\frac{0.1}{4}|$ через наслідок 1.

> [!solution]- Розв'язок
> 1. $f=\sqrt x$, $L=f'(4)=\frac14$, $h=0.1$ — *наслідок 1 з $x=4$*.
> 2. $f'$ спадає, тож $\omega=\sup_{\xi\in]4,4.1[}|f'(\xi)-\frac14|=\frac14-\frac1{2\sqrt{4.1}}=0.25-0.246932=0.003068$.
> 3. Оцінка: $\omega h\approx3.07\cdot10^{-4}$. Фактично $\sqrt{4.1}=2.0248457\dots$, і $|2.0248457-2.025|=1.54\cdot10^{-4}\le3.07\cdot10^{-4}$ ✓.
>
> **Відповідь:** похибка $\le3.1\cdot10^{-4}$ (фактична $1.5\cdot10^{-4}$ — Тейлор дав би $h^2/(8\cdot4^{3/2})=1.56\cdot10^{-4}$). Тест: `test_corollary1_linear_correction`.
>
> ![[an.03.05-theorem14.svg]]

### Задача 3. Опуклість чи шлях

На кільці $1<r<3$ функція $\varphi=\arg$ (на розрізаному кільці) має $\|\varphi'\|\le1$. Яка найменша $C$ з $|\varphi(p)-\varphi(q)|\le C\|p-q\|$ для $p,q$ з $r=2$ по різні боки розрізу на відстані $2\varepsilon$?

> [!solution]- Розв'язок
> 1. $|\varphi(p)-\varphi(q)|\to2\pi$, $\|p-q\|=2\varepsilon$ ⇒ $C\ge\pi/\varepsilon\to\infty$. Глобальної сталої немає.
> 2. Відносно внутрішньої відстані (довжина шляху в області): шлях по колу $r=2$ має довжину $\approx4\pi$, і $|\Delta\varphi|\le\frac12\cdot4\pi=2\pi$ ✓ — *наслідок 2 на кожному малому відрізку шляху*.
>
> **Відповідь:** евклідової сталої Ліпшиця немає; відносно внутрішньої метрики $C=1/r_{\min}=1$. Тест: `test_corollary2_needs_convexity`.
>
> ![[an.03.05-slit-plane.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p247-mvt|теорема 13 і лема]], [[#^verify-p250-typo|опечатка в зауваженні 2°]], [[#^verify-p251-corollaries|наслідки, теорема 14]], [[#^verify-p253-thm15|теорема 15]], [[#^verify-terms-mvt|терміни]].
- [ ] [[#^gap-endpoints|Диференційовність у кінцях не потрібна]] — наше пояснення.
- [ ] [[#^counterex-slit|Розріз площини]] — наш приклад до виноски «опуклість суттєва».
- [ ] Задача 2: арифметика.

## Відкриті питання

- #q Лема «неперервною індукцією» — чи формулює Шварц десь загальний принцип (типу «якщо множина замкнена, непорожня і відкрита праворуч, то це весь відрізок»)?
- #q Теорема 15 у mathlib: чи є загальне «неперервні часткові похідні ⇒ `HasFDerivAt`» для добутку банахових просторів?
