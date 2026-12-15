---
type: section
node: an.02.16
src: "schwartz-1 с. 162–173"
created: 2026-12-15
tags: [section]
---

# §02.16 Нескінченні добутки чисел і функцій

*Infinite products of numbers and functions* · 2. Топологія · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.02.15 Common function spaces. Pointwise and uniform convergence|§02.15]]

Джерело: Шварц, т. 1, с. 162–173. Сторінки: `uv run mathkit section an.02.16 --render`.

> [!en] In a nutshell
> An infinite product $\prod u_n$ *converges* if its partial products tend to a finite limit **different from zero**. The limit $0$ counts as divergence, because otherwise one zero factor or a slow drift to 0 would make every product "convergent". A convergent product has $u_n\to1$ (Theorem 68) and satisfies a Cauchy criterion $\Pi_n/\Pi_m\to1$. Taking principal logarithms turns products into series: for $\operatorname{Re}u_n>0$, $\prod u_n$ converges iff $\sum\ln u_n$ converges (Theorem 69). $\prod(1+v_n)$ converges absolutely iff $\sum|v_n|<\infty$ (Theorem 70). This gives $\prod(1\pm n^{-\alpha})$ convergent iff $\alpha>1$, and the telescoping identities $\prod(1+1/k)=n+1$, $\prod(1-1/k)=1/n$. For products of functions, "uniform convergence" is ambiguous, but locally uniform convergence of continuous nonvanishing products is well-defined. The application is Euler's product $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ for $\operatorname{Re}s>1$ (Theorem 71). Hence $\zeta$ does not vanish there. At $s=1$ the product diverges (Theorem 72), so there are infinitely many primes and $\sum1/p=\infty$. The alternating series $\zeta_a$ (Dirichlet $\eta$) converges uniformly on compacts of $\operatorname{Re}s>0$ by Abel's test and continues $\zeta$ there, $\zeta(s)\sim1/(s-1)$.

## Навіщо цей розділ

Останній параграф глави — маленький, але з великим фіналом. Добуток — природна операція там, де щось **накопичується множенням**: ймовірності незалежних подій, коефіцієнти виживання, складні відсотки, якобіани шарів нейромережі, множники в розкладі функції за нулями. Логарифм переводить добуток у ряд, тож усе з §02.14 переноситься майже автоматично. Тонкість одна: границя нуль. Шварц домовляється вважати добуток, що прямує до 0, **розбіжним**. Ця домовленість робить теорію чистою: тоді збіжність добутку рівносильна збіжності ряду логарифмів, а значення збіжного добутку ніколи не дорівнює нулю.

Саме останнє дає змістовний результат. Добуток Ейлера $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ — аналітичне формулювання основної теореми арифметики. З нього негайно випливає, що $\zeta(s)\ne0$ при $\operatorname{Re}s>1$. А розбіжність добутку при $s=1$ — ще одне доведення нескінченності простих, сильніше за Евклідове: навіть $\sum1/p$ розбіжний. Шварц закінчує главу (і всю «Топологію») виходом на гіпотезу Рімана.

Що варто винести:
1. Збіжність добутку означає границю $\ne0$; тоді $u_n\to1$.
2. $\prod u_n$ збігається ⟺ $\sum\ln u_n$ збігається (головні логарифми, $\operatorname{Re}u_n>0$).
3. $\prod(1+v_n)$ абсолютно збіжний ⟺ $\sum|v_n|<\infty$ (і жоден $v_n\ne-1$).
4. Для добутків функцій коректне поняття — локально рівномірна збіжність.
5. $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ при $\sigma>1$; $\zeta(s)\ne0$; $\sum1/p=\infty$; $\zeta$ продовжується на $\sigma>0$ через $\zeta_a$.

## Розбір

### Означення і критерій Коші (с. 162–164) · *Definition and Cauchy criterion*

> [!def] Збіжний добуток · с. 162 · *Convergent infinite product*
> Нехай $u_0,u_1,\dots$ — дійсні чи комплексні числа. Добуток $\prod_{n=0}^\infty u_n$ **збігається**, якщо часткові добутки $\Pi_n=\prod_{0\le m\le n}u_m$ мають скінченну границю $\Pi\ne0$. В усіх інших випадках добуток **розбіжний**. Якщо $u_n\ge1$ дійсні, $\Pi_n$ зростають, і при розбіжності пишуть $\prod u_n=+\infty$. Якщо $\Pi_n\to0$, пишуть $\prod u_n=0$ (добуток при цьому розбіжний).
>
> *Спирається на:* [[an.02.05 Sequences. Limits. Convergence#^def-convergence|збіжність послідовності]]

^def-product

Якщо хоч один множник нуль, добуток розбіжний. Домовленість здається дивною, але її причину видно в теоремах 68–69: без неї зникла б відповідність між добутками й рядами логарифмів.

> [!thm] Теорема 68 · с. 163 · *The general term tends to 1*
> Якщо $\prod u_n$ збігається, то $u_n\to1$.
>
> *Спирається на:* [[#^def-product|збіжний добуток]]

^thm-general-term

> [!proof]- Доведення
> $\Pi_n\to\Pi$ і $\Pi_{n-1}\to\Pi$, а $\Pi\ne0$, тож $u_n=\Pi_n/\Pi_{n-1}\to\Pi/\Pi=1$ — *границя частки.*
>
> Для добутків, що прямують до 0, це хибно: $1\cdot\frac12\cdot\frac13\cdots\frac1n\to0$, а $1/n\not\to1$.

Залишок збіжного добутку $R_m=\prod_{n\ge m+1}u_n=\Pi/\Pi_m\to1$.

> [!prop] Критерій Коші · с. 163 · *Cauchy criterion for products*
> Нехай усі $u_n\ne0$. $\prod u_n$ збігається ⟺ $\Pi_n/\Pi_m\to1$ при $m,n\to\infty$.
>
> *Спирається на:* [[an.02.11 Complete metric spaces#^def-cauchy|послідовність Коші]] · [[an.02.11 Complete metric spaces#^def-complete|повнота ℂ]]

^prop-cauchy-product

> [!proof]- Доведення
> 1. **⇒.** $\Pi_n/\Pi_m\to\Pi/\Pi=1$.
> 2. **⇐, обмеженість.** Є $p$ з $|\Pi_n/\Pi_p-1|\le1$, тобто $|\Pi_p-\Pi_n|\le|\Pi_p|$, при $n\ge p$. Тоді $|\Pi_n|\le|\Pi_n-\Pi_p|+|\Pi_p|\le2|\Pi_p|$, і всі $\Pi_n$ обмежені. Нехай $M=\sup|\Pi_n|$.
> 3. **Коші.** Для $0<\varepsilon\le M/2$ є $q$ з $|\Pi_n/\Pi_m-1|\le\varepsilon/M$ при $m,n\ge q$. Звідси $|\Pi_m-\Pi_n|\le\frac\varepsilon M|\Pi_m|\le\varepsilon$. Отже, $\Pi_n$ — Коші в $\mathbb C$, і має границю $\Pi$ — *ℂ повний.*
> 4. **$\Pi\ne0$.** Граничний перехід $n\to\infty$: $|\Pi_m-\Pi|\le\frac\varepsilon M|\Pi_m|\le\frac12|\Pi_m|$, тож $|\Pi|\ge\frac12|\Pi_m|>0$.

> [!verify] с. 162–164, означення, теорема 68, критерій Коші
> Звір: означення («сходится к некоторому конечному числу $\ne0$»), позначення $\prod u_n=+\infty$ і $=0$; формулювання й доведення теореми 68 з прикладом $(1)(1/2)(1/3)\dots(1/n)$; зауваження про залишок; критерій Коші — особливо нерівність «$|\Pi_p-\Pi_n|\le|\Pi_p|$» (чи там немає множника ½) і «$|\Pi_m-\Pi_n|\le\frac\varepsilon M|\Pi_m|\le\varepsilon$», «$\le\frac12|\Pi_m|$».

^verify-p163-cauchy

### Добутки і ряди логарифмів (с. 164–167) · *Infinite products and logarithmic series*

Для дійсних $u_n$ логарифми можна брати, щойно всі $u_n>0$. Якщо такого номера немає, то $u_n\not\to1$, і добуток розбіжний. Для комплексних чисел логарифм багатозначний: $\operatorname{Ln}z=\ln r+i\theta$, $\theta$ визначене з точністю до $2k\pi$. У півплощині $\operatorname{Re}z>0$ беремо аргумент у $]-\pi/2,\pi/2[$. Це **головне значення** $\ln$, і воно неперервне. Його можна означити й на доповненні до півпрямої $]-\infty,0]$ з $-\pi<\arg z<\pi$. При $|v|<1$ число $1+v$ лежить у цій півплощині, і
$$\ln(1+v)=\frac v1-\frac{v^2}2+\dots+(-1)^{n-1}\frac{v^n}n+\dots\tag{II, 16; 1}$$

^def-principal-log

> [!thm] Теорема 69 · с. 165 · *Products and series of logarithms*
> Нехай $\operatorname{Re}u_n>0$ для всіх $n$. Добуток $\prod u_n$ збігається ⟺ збігається ряд $\sum\ln u_n$ (головні значення). Тоді $\prod u_n=e^{\sum\ln u_n}$.
>
> *Спирається на:* [[#^def-principal-log|головний логарифм]] · [[#^prop-cauchy-product|критерій Коші]] · [[#^thm-general-term|теорема 68]] · [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|неперервність]]

^thm-log-series

> [!proof]- Доведення
> 1. **⇒, обережність.** Нехай $\Pi_n\to\Pi\ne0$, $S_n=\sum_{k\le n}\ln u_k$. Не обов'язково $\ln\Pi_n=S_n$, і навіть $\operatorname{Re}\Pi_n>0$ не гарантоване: аргументи складаються й можуть вийти за $]-\pi/2,\pi/2[$.
> 2. **Відносні добутки.** За критерієм Коші є $p$ з $|\Pi_n/\Pi_p-1|<1$ при $n\ge p$. Отже, $\operatorname{Re}(\Pi_n/\Pi_p)>0$ і $\operatorname{Re}(\Pi/\Pi_p)>0$. Тоді $\ln(\Pi_n/\Pi_p)=S_n-S_p+2k_ni\pi$ з цілими $k_n$.
> 3. **Збіжність.** $\Pi_n/\Pi_p\to\Pi/\Pi_p$, і $\ln$ неперервний, тож $S_n-S_p+2k_ni\pi$ збігається. Отже, збігається ряд із членами $\ln u_n+2(k_n-k_{n-1})i\pi$, і його члени прямують до 0.
> 4. **Цілі $k_n$ стабілізуються.** $u_n\to1$ — *[[#^thm-general-term|теорема 68]]*, тож $\ln u_n\to0$. Тоді $2(k_n-k_{n-1})i\pi\to0$, а ціле число, що прямує до 0, з деякого місця дорівнює 0. Тому $\sum\ln u_n$ збігається.
> 5. **⇐.** $S_n\to S$, $\Pi_n=e^{S_n}\to e^S\ne0$ — *неперервність експоненти.* Тут і видно, навіщо умова $\Pi\ne0$: для дійсних $u_n>0$ $\Pi_n\to0$ ⟺ $\sum\ln u_n=-\infty$.

![[an.02.16-log-series.svg]]

Добуток називають **абсолютно** (**умовно**) **збіжним**, якщо ряд логарифмів (з деякого місця) абсолютно (умовно) збіжний. Шварц попереджає, що це вільний вжиток слів: «абсолютно збіжний добуток» не означає збіжності $\prod|u_n|$. Адже $\prod|u_n|=|\prod u_n|$ збігається завжди, коли збігається сам добуток. Якщо всі $u_n$ дійсні й $\ge1$ або всі між 0 і 1, збіжність і абсолютна збіжність збігаються (ряд логарифмів знакосталий).

^def-absolute-product

> [!thm] Теорема 70 · с. 166 · *Absolute convergence of $\prod(1+v_n)$*
> Нехай $v_n\ne-1$. Добуток $\prod(1+v_n)$ абсолютно збіжний ⟺ $\sum|v_n|<\infty$.
>
> *Спирається на:* [[#^thm-log-series|теорема 69]] · [[#^def-absolute-product|абсолютна збіжність добутку]]

^thm-absolute-product

> [!proof]- Доведення
> 1. **⇒.** Абсолютно збіжний добуток збігається, тож $1+v_n\to1$ — *[[#^thm-general-term|теорема 68]]*. При $n\ge p$ логарифми визначені, і $\sum_{n\ge p}|\ln(1+v_n)|<\infty$ за означенням.
> 2. **Еквівалентність.** $v_n\to0$ і $\ln(1+v_n)\sim v_n$ — *з (II, 16; 1)*. Для рядів з додатними членами член можна замінити еквівалентним, тож $\sum|v_n|<\infty$.
> 3. **⇐.** $v_n\to0$, тож при $n\ge p$ $\operatorname{Re}(1+v_n)>0$, і $|\ln(1+v_n)|\sim|v_n|$. Отже, $\sum_{n\ge p}|\ln(1+v_n)|<\infty$, і $\sum_{n\ge p}\ln(1+v_n)$ збігається. Тоді $\prod_{n\ge p}(1+v_n)$ збігається — *[[#^thm-log-series|теорема 69]].*
> 4. Множники з $n<p$ ненульові ($v_n\ne-1$), тож збігається весь добуток, і абсолютно.
>
> Lean: `Atlas.An0216.multipliable_of_summable_abs`, `Atlas.An0216.summable_log`.

**Без умови $v_n\ne-1$** $\sum|v_n|$ може бути скінченною, а добуток мати нульовий множник, тобто розбігатися: $v_0=-1$, $v_n=2^{-n}$.

^counterex-zero-factor

**Приклад.** Добутки
$$\prod_{n\ge1}\Bigl(1+\frac1{n^\alpha}\Bigr)\quad\text{і}\quad\prod_{n\ge2}\Bigl(1-\frac1{n^\alpha}\Bigr)\tag{II, 16; 2}$$
збігаються при $\alpha>1$ і розбігаються при $\alpha\le1$. Випадок $\alpha=1$ очевидний напряму, бо часткові добутки телескопічні:
$$\Bigl(1+\frac11\Bigr)\Bigl(1+\frac12\Bigr)\cdots\Bigl(1+\frac1n\Bigr)=n+1,\qquad\Bigl(1-\frac12\Bigr)\Bigl(1-\frac13\Bigr)\cdots\Bigl(1-\frac1n\Bigr)=\frac1n.\tag{II, 16; 3}$$
Шварц зауважує, що розбіжність цих добутків очевидніша за розбіжність гармонічного ряду. Тож теорема 70 дає ще одне доведення того, що $\sum1/n=\infty$.

![[an.02.16-convergence.svg]]

Lean: `Atlas.An0216.harmonic_plus`, `Atlas.An0216.harmonic_minus`.

> [!verify] с. 164–167, (II, 16; 1)–(II, 16; 3), теореми 69–70
> Звір: означення головного значення («аргумент между $-\pi/2$ и $\pi/2$») і виноску про $-\pi<\arg z<\pi$; (II, 16; 1); теорему 69 і доведення (особливо «$\ln(\Pi_n/\Pi_p)=S_n-S_p+2k_ni\pi$», «$\ln u_n+2(k_n-k_{n-1})i\pi$»); абзац про «весьма вольный оборот речи» і $\prod|u_n|=|\prod u_n|$; теорему 70, виноску про $v_n\ne-1$; (II, 16; 2)–(II, 16; 3).

^verify-p165-log

### Добутки функцій (с. 167–168) · *Infinite products of functions*

Добуток функцій $\prod u_n$ на $E$ **поточково збіжний**, якщо $\prod u_n(x)$ збігається для кожного $x$, тобто $\Pi_n$ поточково прямують до **ніде не нульової** функції $\Pi$. **Абсолютно поточково збіжний** — якщо кожен $\prod u_n(x)$ абсолютно збіжний.

^def-function-product

«Рівномірна збіжність» добутку функцій двозначна: можна вимагати $\Pi_n\to\Pi$ рівномірно, а можна $\Pi_n/\Pi\to1$ рівномірно. Ці умови рівносильні, якщо $0<a\le|\Pi(x)|\le b<\infty$ на $E$. Тоді $|\Pi_n-\Pi|\le\varepsilon\Rightarrow|\Pi_n/\Pi-1|\le\varepsilon/a$, і $|\Pi_n/\Pi-1|\le\varepsilon\Rightarrow|\Pi_n-\Pi|\le b\varepsilon$. Лише в такому разі Шварц дозволяє говорити про рівномірну збіжність добутку.

> [!prop] Локально рівномірна збіжність добутку · с. 168 · *Locally uniform convergence of products*
> Нехай $E$ топологічний, $\Pi_n$ неперервні, а $\Pi$ ніде не нульова. Тоді $\Pi_n\to\Pi$ локально рівномірно ⟺ $\Pi_n/\Pi\to1$ локально рівномірно; і в цьому разі $\Pi$ неперервна.
>
> *Спирається на:* [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform|локально рівномірна збіжність]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit|теорема 65]]

^prop-locally-uniform-product

> [!proof]- Доведення
> 1. **⇒.** $\Pi$ неперервна — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit|теорема 65]]* — і ніде не нуль. Тож кожна $a$ має окіл $\mathcal V'_a$, на якому $|\Pi|$ затиснута між додатними сталими. На околі $\mathcal V_a\subset\mathcal V'_a$ з рівномірною збіжністю $\Pi_n/\Pi\to1$ рівномірно (перша оцінка вище).
> 2. **⇐.** Є окіл $\mathcal V'_a$ і $n$ з $|\Pi_n/\Pi-1|\le\frac12$ на $\mathcal V'_a$. Тоді $\frac12\le|\Pi_n/\Pi|\le\frac32$, тобто $\frac23|\Pi_n|\le|\Pi|\le2|\Pi_n|$.
> 3. $\Pi_n$ неперервна і $\Pi_n(a)\ne0$, тож на околі $\mathcal V''_a\subset\mathcal V'_a$ $|\Pi_n|$ затиснута між додатними сталими, а з нею і $|\Pi|$. На $\mathcal V_a\subset\mathcal V''_a$ з рівномірною $\Pi_n/\Pi\to1$ маємо рівномірну $\Pi_n\to\Pi$ (друга оцінка).

**Приклад — добуток Ейлера для синуса:** $\sin\pi x=\pi x\prod_{k\ge1}(1-x^2/k^2)$. За теоремою 70 він абсолютно збіжний при $x\notin\mathbb Z$, бо $\sum x^2/k^2<\infty$. На кожному відрізку $[-A,A]$ збіжність рівномірна, а на всьому $\mathbb R$ — ні. Шварц цього прикладу не наводить; доведення — у гл. про ряди Фур'є або через комплексний аналіз.

![[an.02.16-sine-anim.webp]]

Lean: `Atlas.An0216.euler_sine`, `Atlas.An0216.wallis` (при $x=\frac12$ із синусового добутку виходить формула Валліса).

> [!verify] с. 167–168, добутки функцій
> Звір: означення «просто сходящимся», «абсолютно просто сходящимся»; дві інтерпретації рівномірної збіжності. **На с. 168 умова записана як $0<a\le\Pi(x)\le b<+\infty$ — для комплексних функцій має бути $|\Pi(x)|$.** Також оцінки «$|\Pi_n/\Pi-1|\le\varepsilon/a$», «$|\Pi_n-\Pi|\le b\varepsilon$» і доведення з $\frac12\le|\Pi_n(x)/\Pi(x)|\le\frac32$, $\frac23|\Pi_n(x)|\le|\Pi(x)|\le2|\Pi_n(x)|$.

^verify-p168-functions

### Застосування до функції ζ Рімана (с. 168–173) · *Application to Riemann's ζ function*

$$\zeta(s)=\sum_{n=1}^\infty\frac1{n^s}.\tag{II, 16; 4}$$
Нехай $s=\sigma+i\tau$, $\delta>0$. В області $\sigma\ge1+\delta$ ряд нормально збіжний:
$$\Bigl|\frac1{n^{\sigma+i\tau}}\Bigr|=\frac1{n^\sigma}\le\frac1{n^{1+\delta}}.\tag{II, 16; 5}$$
Функції $s\mapsto n^{-s}$ неперервні, тож $\zeta$ неперервна при $\sigma\ge1+\delta$ — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-m-test|ознака Вейєрштрасса]]*. Оскільки $\delta>0$ довільне, $\zeta$ неперервна на всій півплощині $\sigma>1$.

Нехай $p$ пробігає прості числа:
$$G(s)=\prod_p\Bigl(\frac1{1-1/p^s}\Bigr).\tag{II, 16; 6}$$
При $\sigma>0$ знаменники ненульові, бо $|1/p^s|=1/p^\sigma<1$. Записавши множник як $1+\frac{p^{-s}}{1-p^{-s}}$ із $\bigl|\frac{p^{-s}}{1-p^{-s}}\bigr|\le\frac{p^{-\sigma}}{1-2^{-\sigma}}$, бачимо: за теоремою 70 добуток абсолютно збіжний ⟺ $\sum_p1/p^\sigma<\infty$. Це так при $\sigma>1$ (мажоранта $\sum1/n^\sigma$).

> [!thm] Теорема 71 (Ейлер) · с. 169 · *Euler product*
> При $\sigma>1$ маємо $G(s)=\zeta(s)$.
>
> *Спирається на:* [[#^thm-absolute-product|теорема 70]] · [[an.02.14 Series in normed spaces#^thm-bilinear-series|теорема 61]] · [[an.02.14 Series in normed spaces#^thm-blocks|теорема 59]]

^thm-euler

> [!proof]- Доведення
> 1. **Вибір $m$.** $s$ фіксоване. Для $\varepsilon>0$ є $m$ з (a) $\sum_{n>m}1/n^\sigma\le\varepsilon/2$ і (b) $|G_m(s)-G(s)|\le\varepsilon/2$, де $G_m$ — добуток перших $m$ множників.
> 2. **Геометричні ряди.** Для кожного простого $p$
> $$\frac1{1-1/p^s}=1+\frac1{p^s}+\frac1{p^{2s}}+\dots=\sum_{k\ge0}\frac1{p^{ks}}\tag{II, 16; 7}$$
> — абсолютно збіжний ряд.
> 3. **Перемноження.** Добуток скінченного числа абсолютно збіжних рядів — *[[an.02.14 Series in normed spaces#^thm-bilinear-series|теорема 61]]*:
> $$G_m(s)=\sum_{k_1,\dots,k_m}\Bigl(\frac1{p_1}\Bigr)^{k_1s}\cdots\Bigl(\frac1{p_m}\Bigr)^{k_ms},\tag{II, 16; 8}$$
> де $p_1=2,p_2=3,p_3=5,\dots$ — перші $m$ простих, $k_i\ge0$. За основною теоремою арифметики кожне $\nu=p_1^{k_1}\cdots p_m^{k_m}$ з'являється рівно один раз:
> $$G_m(s)=\sum_\nu\frac1{\nu^s},\tag{II, 16; 9}$$
> де $\nu$ пробігає числа, всі прості дільники яких серед $p_1,\dots,p_m$.
> 4. **Різниця.** Усі $n\le m$ мають прості дільники $\le m\le p_m$, тож входять у (II, 16; 9). Отже, $G_m(s)-\zeta(s)$ — це сума (зі знаком мінус) частини членів $1/n^s$ з $n>m$:
> $$|G_m(s)-\zeta(s)|\le\sum_{n>m}\frac1{n^\sigma}\le\frac\varepsilon2.\tag{II, 16; 10}$$
> 5. **Підсумок:**
> $$|G(s)-\zeta(s)|\le|G(s)-G_m(s)|+|G_m(s)-\zeta(s)|\le\varepsilon.\tag{II, 16; 11}$$
> $\varepsilon$ довільне, тож $G(s)=\zeta(s)$.
>
> Lean: `Atlas.An0216.euler_product`, `Atlas.An0216.zeta_two`.

> [!cor] Наслідок · с. 170 · *$\zeta$ has no zeros for $\sigma>1$*
> При $\sigma>1$ $\zeta(s)\ne0$ — це значення збіжного добутку, а збіжний добуток не дорівнює нулю за означенням.
>
> *Спирається на:* [[#^thm-euler|теорема 71]] · [[#^def-product|збіжний добуток]]

^cor-zeta-nonzero

Lean: `Atlas.An0216.zeta_ne_zero`.

![[an.02.16-euler.svg]]

> [!thm] Теорема 72 · с. 170 · *Divergence of the Euler product at $s=1$*
> Добуток $\prod_p\frac1{1-1/p}$ розбіжний: $G(1)=+\infty$.
>
> *Спирається на:* [[#^thm-euler|доведення теореми 71]] · [[an.02.14 Series in normed spaces#^thm-bilinear-series|теорема 61]]

^thm-euler-divergence

> [!proof]- Доведення
> 1. Для будь-якого $A>0$ є $m$ з
> $$1+\frac12+\dots+\frac1m\ge A\tag{II, 16; 12}$$
> — *гармонічний ряд розбіжний.*
> 2. Розклади в геометричні ряди мають сенс і при $s=1$ ($1/p<1$). Тому $G_m(1)=\sum1/\nu$ по $\nu$ з простими дільниками серед $p_1,\dots,p_m$, і, як вище, всі $n\le m$ серед них:
> $$G_m(1)=\sum\frac1\nu\ge1+\frac12+\dots+\frac1m\ge A.\tag{II, 16; 13}$$
> 3. $A$ довільне, і множники $>1$, тож $G(1)=+\infty$.

> [!cor] Наслідок · с. 171 · *Infinitely many primes; $\sum1/p=\infty$*
> Простих чисел нескінченно багато, і ряд $\sum_p1/p$ розбіжний.
>
> *Спирається на:* [[#^thm-euler-divergence|теорема 72]] · [[#^thm-absolute-product|теорема 70]]

^cor-primes

Якби простих було скінченно, $G(1)$ було б скінченним добутком. Розбіжність $\sum1/p$ рівносильна розбіжності $\prod_p(1-1/p)=1/G(1)=0$ за теоремою 70 з $v_p=-1/p$.

Lean: `Atlas.An0216.primes_infinite`, `Atlas.An0216.primes_reciprocal_diverges`.

![[an.02.16-primes.svg]]

**Зауваження: продовження $\zeta$ на $\sigma>0$.** Знакозмінний ряд
$$\zeta_a(s)=\frac1{1^s}-\frac1{2^s}+\dots+(-1)^{n-1}\frac1{n^s}+\dots\tag{II, 16; 14}$$
збігається при $\sigma>0$, і навіть рівномірно на кожному компакті $K$ відкритої півплощини. На $K$ маємо $|s|\le S$ і $\sigma\ge\delta>0$ — *[[an.02.08 Continuous functions on compact spaces#^thm-extreme-value|теорема 29]]*. Застосуємо [[an.02.14 Series in normed spaces#^thm-abel|теорему Абеля 63]] з $v_n=(-1)^{n-1}$ ($|\sigma_{m,n}|\le1$) і $u_n=1/n^s$. Обмежена варіація випливає з
$$\frac1{n^s}-\frac1{(n+1)^s}=s\int_n^{n+1}\frac{dx}{x^{s+1}},\tag{II, 16; 15}$$
$$\Bigl|\frac1{n^s}-\frac1{(n+1)^s}\Bigr|\le|s|\int_n^{n+1}\frac{dx}{x^{\sigma+1}},\tag{II, 16; 16}$$
$$\Bigl|\frac1{n^s}-\frac1{(n+1)^s}\Bigr|+\Bigl|\frac1{(n+1)^s}-\frac1{(n+2)^s}\Bigr|+\dots\le|s|\int_n^{+\infty}\frac{dx}{x^{\sigma+1}}=\frac{|s|}{\sigma n^\sigma}.\tag{II, 16; 17}$$
Це загальний прийом: $f(n+1)-f(n)=\int_n^{n+1}f'(t)\,dt$. За (II, 14; 31)
$$\Bigl|\sum_{n\ge m+1}\frac{(-1)^{n-1}}{n^s}\Bigr|\le\frac{|s|}{\sigma(m+1)^\sigma}\le\frac S{\delta(m+1)^\delta}\to0,\tag{II, 16; 18}$$
рівномірно на $K$. При $\sigma>1$ маємо $\zeta_a(s)=\zeta(s)-2\sum(1/(2n))^s$, тож
$$\zeta_a(s)=\zeta(s)\Bigl(1-\frac1{2^{s-1}}\Bigr),\qquad\zeta(s)=\frac{\zeta_a(s)}{1-\frac1{2^{s-1}}}.\tag{II, 16; 19}$$
$\zeta_a$ неперервна на $\sigma>0$ — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit|теорема 65]]*, і $\zeta_a(1)=\ln2$ — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-abel-power|(II, 15; 29)]]*. Тому при $s\to1$
$$\zeta(s)\sim\frac{\ln2}{1-e^{(1-s)\ln2}}\sim\frac{\ln2}{(s-1)\ln2}=\frac1{s-1}.$$
Права частина (II, 16; 19) продовжує $\zeta$ на $\sigma>0$. Шварц підкреслює, що продовження нічого спільного не має з сумою ряду $\sum1/n^s$, який при $s\le1$ не має сенсу.

^prop-eta

> [!gap] Нулі знаменника в (II, 16; 19)
> Знаменник $1-2^{1-s}$ перетворюється на нуль не лише при $s=1$, а й при $s=1+2\pi ik/\ln2$, $k\in\mathbb Z\setminus\{0\}$, на прямій $\sigma=1$. Тож формула (II, 16; 19) дає продовження на $\{\sigma>0\}$ без цих точок. Насправді $\zeta_a$ має там нулі ($\zeta_a(s)=\zeta(s)(1-2^{1-s})$ при $\sigma>1$, і за неперервністю обидві частини прямують до границь). Те, що $\zeta$ продовжується в ці точки неперервно (і навіть голоморфно), потребує додаткового аргументу. Наприклад, аналогічна формула з $3^{1-s}$ має знаменник з іншими нулями, або можна вийти через комплексний аналіз.

^gap-eta-zeros

Далі Шварц лише згадує, що $\zeta$ продовжується на всю площину і є **голоморфною** (неперервна з неперервною комплексною похідною) скрізь, крім полюса $s=1$. Тривіальні нулі $\zeta$ лежать у точках $-2,-4,-6,\dots$ **Гіпотеза Рімана**: решта нулів лежить на прямій $\sigma=1/2$. З відомих уже властивостей $\zeta$ випливає, що $n$-те просте $p_n\sim n\ln n$ і кількість простих до $N$ $\pi(N)\sim N/\ln N$.

![[an.02.16-zeta.svg]]

> [!verify] с. 168–173, (II, 16; 4)–(II, 16; 19), теореми 71–72
> Звір: (II, 16; 4)–(II, 16; 6); фразу «знаменатель $1-1/p^s\ne0$ для $\sigma>0$ ... применима теорема 70»; формулювання теореми 71, умови (a), (b); (II, 16; 7)–(II, 16; 11); наслідок; теорему 72, (II, 16; 12)–(II, 16; 13); наслідок про прості; (II, 16; 14)–(II, 16; 19), виноску «общий метод для оценки разности»; асимптотику $\zeta(s)\sim1/(s-1)$; виноску «Это продолжение ... не имеет больше ничего общего с суммой ряда»; останній абзац ($n\ln n$, $N/\ln N$).

^verify-p169-zeta

## Приклади й контрприклади

**Умовно збіжний ряд, розбіжний добуток.** $v_k=(-1)^k/\sqrt k$ ($k\ge2$): $\sum v_k$ збігається (Лейбніц), але $\prod(1+v_k)\to0$. Причина: $\ln(1+v)=v-\frac{v^2}2+O(|v|^3)$, а $\sum v_k^2/2=\sum\frac1{2k}=\infty$. Тому теорема 70 вимагає саме $\sum|v_n|$ (або хоча б $\sum|v_n|^2<\infty$ разом зі збіжністю $\sum v_n$).

^counterex-conditional

**Телескопічні добутки.** $\prod_{n\ge2}(1-1/n^2)=\prod\frac{(n-1)(n+1)}{n\cdot n}=\frac12$ (частковий добуток $\frac{N+1}{2N}$). $\prod_{n\ge1}(1+1/n^2)=\frac{\sinh\pi}\pi$ — із синусового добутку при $x=i$.

**Валліс:** $\frac\pi2=\prod_{n\ge1}\frac{4n^2}{4n^2-1}$ — синусовий добуток при $x=\frac12$.

## Застосування

### Ймовірність і надійність: виживання

Якщо на кроці $n$ подія «відмова» стається з імовірністю $p_n$ незалежно, то ймовірність ніколи не відмовити — $\prod(1-p_n)$. За теоремою 70 вона додатна ⟺ $\sum p_n<\infty$. Це «добуткова» половина леми Бореля–Кантеллі. Оцінка Каплана–Маєра в аналізі виживання — емпіричний добуток $\prod(1-d_i/n_i)$, і її стабільність при великій кількості подій спирається на ту саму логіку.

![[an.02.16-survival.svg]]

### Глибоке навчання: добутки якобіанів

Градієнт глибокої мережі — добуток якобіанів шарів. Для залишкових мереж (ResNet) це $\prod(I+W_k)$, і матрична версія теореми 70 стверджує: якщо $\sum\|W_k\|<\infty$, добуток збігається до оборотної матриці. Градієнти тоді не вибухають і не згасають, бо $\|\prod\|\le e^{\sum\|W_k\|}$, а обернений добуток обмежений так само. Звідси масштабування залишкових гілок $1/L$ або $1/\sqrt L$ у глибоких трансформерах і зв'язок ResNet → нейронні ОДР: при $W_k=hA(t_k)$ добуток стає розв'язком $\dot x=A(t)x$, і $\sum\|W_k\|\to\int\|A\|$.

![[an.02.16-resnet.svg]]

### Чисельні методи: добутки й логарифми

Правдоподібність $n$ незалежних спостережень — добуток густин, і в машинній арифметиці він швидко дає нуль (underflow). Тому скрізь працюють із сумою логарифмів (log-likelihood, log-sum-exp) — практична форма теореми 69. Для довгих добутків близьких до 1 множників (складні відсотки $\prod(1+r_n)$, накопичення похибок) рахують $\sum\operatorname{log1p}(r_n)$, щоб не втрачати точність.

### Теорія чисел і криптографія

Добуток Ейлера — аналітична форма основної теореми арифметики. З нього (через нулі $\zeta$) виростає теорема про розподіл простих $\pi(N)\sim N/\ln N$. Генерація ключів RSA спирається саме на неї: випадкове $k$-бітове число просте з імовірністю $\approx1/(k\ln2)$, тож для 2048-бітового ключа треба перевірити в середньому ~700 кандидатів (~350 непарних).

### Фізика: статистичні суми

Велика статистична сума ідеального бозе-газу — добуток $\prod_k(1-e^{-\beta(\varepsilon_k-\mu)})^{-1}$ по модах. Кожен множник — геометричний ряд за числами заповнення, як (II, 16; 7). Добуток Ейлера $\prod_p(1-p^{-s})^{-1}$ формально є статистичною сумою «газу простих чисел» з енергіями $\ln p$ при оберненій температурі $s$ (примон-газ Джулії). Тоді полюс $\zeta$ при $s=1$ — фазовий перехід (гагедорнівська температура).

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| нескінченний добуток | infinite product | бесконечное произведение | produit infini |
| частковий добуток | partial product | частное произведение | produit partiel |
| розбіжний добуток | divergent product | расходящееся произведение | produit divergent |
| головне значення логарифма | principal value of the logarithm | главное значение логарифма | détermination principale du logarithme |
| абсолютно збіжний добуток | absolutely convergent product | абсолютно сходящееся произведение | produit absolument convergent |
| дзета-функція Рімана | Riemann zeta function | функция ζ Римана | fonction zêta de Riemann |
| добуток Ейлера | Euler product | — | produit eulérien |
| голоморфна функція | holomorphic function | голоморфная функция | fonction holomorphe |

> [!verify] Терміни
> Російські зі скану: «бесконечное произведение», «частных произведений», «расходящимся», «главным значением логарифма», «абсолютно сходится», «функция ζ Римана», «голоморфная». «Добуток Ейлера» в тексті не названо.

^verify-terms-products

## Код і тести

- Математика: `src/mathkit/core/infinite_products.py`:
  - добутки: `partial_products`, `log_partial_sums`, `p_series_product`, `survival`, `alternating_sqrt_product`;
  - функції: `sine_product`, `wallis`;
  - Ейлер: `primes_up_to`, `euler_partial`, `zeta_partial`, `smooth_numbers_sum`, `prime_reciprocal_sum`, `MERTENS`;
  - продовження: `eta_partial`, `eta_remainder_bound`, `eta_averaged`, `zeta_via_eta`, `eta_terms_needed`.
- Тести: `tests/theorems/test_an_02_16_infinite_products.py`:
  - теореми 68–70 (hypothesis для $\Pi_n=e^{S_n}$), (II, 16; 3), добутки $\alpha>1$, $\sinh\pi/\pi$, $\frac12$, умовний контрприклад;
  - синус (локально рівномірно, не рівномірно на ℝ), Валліс;
  - теорема 71 при $s=2,3,1{,}5+2i$; (II, 16; 9), (II, 16; 13); теорема 72 і Мертенс; $\sum1/p$;
  - оцінка (II, 16; 18), $\zeta(\frac12)$, $\zeta_a(1)=\ln2$, $\zeta(s)-\frac1{s-1}\to\gamma$;
  - задачі.
- Рисунки: `src/mathkit/figures/analysis/an_02_topology_products.py` — 8 SVG і анімація синусового добутку.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch02/InfiniteProducts.lean`
> - (II, 16; 3): `Atlas.An0216.harmonic_plus`, `Atlas.An0216.harmonic_minus`;
> - теорема 70: `Atlas.An0216.multipliable_of_summable_abs`, `Atlas.An0216.summable_log`;
> - теорема 71 і наслідок: `Atlas.An0216.euler_product`, `Atlas.An0216.zeta_ne_zero`, `Atlas.An0216.zeta_two`;
> - наслідки теореми 72: `Atlas.An0216.primes_infinite`, `Atlas.An0216.primes_reciprocal_diverges`;
> - добутки функцій: `Atlas.An0216.euler_sine`, `Atlas.An0216.wallis`.
>
> У mathlib `Multipliable` дозволяє границю 0, тож «збіжність» у сенсі Шварца там — `Multipliable` плюс `∏' ≠ 0`.

## Вправи

**1.** Доведіть, що для $u_n\in]0,1[$ добуток $\prod u_n$ збігається ⟺ $\sum(1-u_n)<\infty$, а для $u_n\ge1$ — ⟺ $\sum(u_n-1)<\infty$.

> [!solution]-
> 1. Пишемо $u_n=1+v_n$ з $v_n$ одного знака. Ряд логарифмів знакосталий, тож збіжність добутку = абсолютна збіжність — *[[#^def-absolute-product|зауваження Шварца]].*
> 2. За [[#^thm-absolute-product|теоремою 70]] це рівносильно $\sum|v_n|<\infty$ (умова $v_n\ne-1$ виконана, бо $u_n>0$).

**2.** Доведіть, що $\prod_{k\ge2}(1+(-1)^k/\sqrt k)$ розбіжний (до 0), хоча $\sum(-1)^k/\sqrt k$ збігається.

> [!solution]-
> 1. $\ln(1+v)=v-\frac{v^2}2+r(v)$ з $|r(v)|\le|v|^3$ при $|v|\le\frac12$ — *(II, 16; 1).*
> 2. $\sum v_k$ збігається (Лейбніц), $\sum|r(v_k)|\le\sum k^{-3/2}<\infty$, а $\sum v_k^2/2=\sum\frac1{2k}=+\infty$.
> 3. Отже, $\sum\ln(1+v_k)=-\infty$, і $\Pi_n\to0$, тобто добуток розбіжний — *[[#^thm-log-series|теорема 69]].* Тест: `test_conditional_series_product_to_zero`.

**3.** Доведіть, що $\zeta_a(1)=\ln2$ і $\zeta(s)-\frac1{s-1}$ має скінченну границю при $s\to1^+$.

> [!solution]-
> 1. $\zeta_a(1)=1-\frac12+\frac13-\dots=\ln2$ — *(II, 15; 29).*
> 2. Для дійсних $s>1$: $\frac1{n^s}\le\int_{n-1}^n\frac{dx}{x^s}$ і $\frac1{n^s}\ge\int_n^{n+1}\frac{dx}{x^s}$. Сумуючи, $\frac1{s-1}\le\zeta(s)\le1+\frac1{s-1}$.
> 3. Різниця $\zeta(s)-\frac1{s-1}=\sum_n\bigl(\frac1{n^s}-\int_n^{n+1}\frac{dx}{x^s}\bigr)$ — ряд невід'ємних членів, кожен $\le\frac1{n^s}-\frac1{(n+1)^s}$. Ряд мажорується телескопічною сумою $\le1$, тож рівномірно збіжний на $[1,2]$. Границя при $s\to1$ — $\sum(\frac1n-\ln\frac{n+1}n)=\gamma$ (стала Ейлера) — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange|теорема 66]].*

**4.** Доведіть: якщо $\sum|v_n|<\infty$, $v_n\ne-1$, то $\prod(1+v_n)$ не змінюється від перестановки множників.

> [!solution]-
> 1. З деякого $p$ визначені логарифми, і $\sum_{n\ge p}|\ln(1+v_n)|<\infty$ — *доведення [[#^thm-absolute-product|теореми 70]].*
> 2. Абсолютно збіжний ряд логарифмів не залежить від перестановки — *[[an.02.14 Series in normed spaces#^thm-rearrangement|теорема 57]]*. Скінченна кількість множників до $p$ теж переставна.
> 3. $\prod=e^{\sum\ln}$ — *теорема 69*, тож і добуток не змінюється.

**5.** Виведіть з теореми 70 розбіжність $\sum_p1/p$, знаючи лише, що $G(1)=+\infty$ (теорема 72).

> [!solution]-
> 1. $\prod_p(1-1/p)=1/G(1)=0$, тобто добуток $\prod(1+v_p)$ з $v_p=-1/p$ розбіжний.
> 2. $v_p\ne-1$ (бо $p\ge2$). Якби $\sum1/p<\infty$, добуток був би абсолютно збіжним — *[[#^thm-absolute-product|теорема 70]]*, тобто збіжним до ненульового числа. Суперечність.

## Задачі

*Практичні задачі: обчислити, оцінити, побудувати контрприклад. Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Виживання з ризиками, що спадають

Пристрій на $n$-му циклі ($n\ge1$) відмовляє з імовірністю $p_n$ незалежно. Знайдіть імовірність ніколи не відмовити при $p_n=1/(n+1)^2$ і при $p_n=1/(n+1)$.

> [!solution]- Розв'язок
> 1. **$p_n=1/(n+1)^2$.** $\prod_{n=1}^N\bigl(1-\frac1{(n+1)^2}\bigr)=\prod_{k=2}^{N+1}\frac{(k-1)(k+1)}{k^2}=\frac12\cdot\frac{N+2}{N+1}\to\frac12$ (телескопія).
> 2. **$p_n=1/(n+1)$.** $\prod_{k=2}^{N+1}\frac{k-1}k=\frac1{N+1}\to0$ — (II, 16; 3).
> 3. **Загальне правило.** Ймовірність додатна ⟺ $\sum p_n<\infty$ — *[[#^thm-absolute-product|теорема 70]].* У першому випадку $\sum p_n=\frac{\pi^2}6-1<\infty$, у другому — гармонічний ряд.
>
> **Відповідь:** $\frac12$ і $0$. Тест: `test_problem_survival`.
>
> ![[an.02.16-survival.svg]]

### Задача 2. ζ(2) з простих до 100

Обчисліть $G(2)$ за простими $p\le100$ і оцініть похибку відносно $\zeta(2)=\pi^2/6$.

> [!solution]- Розв'язок
> 1. Простих $\le100$ — 25. $G_{25}(2)=\prod_{p\le97}(1-p^{-2})^{-1}\approx1{,}64195$.
> 2. Похибка: $\zeta(2)-G_{25}(2)\approx0{,}00299$. Знак завжди «−», бо в $G_m$ (II, 16; 9) пропущено частину членів ряду.
> 3. **Оцінка зверху.** (II, 16; 10): пропущені $n>m$, тож похибка $\le\sum_{n>25}1/n^2\approx\frac1{25}=0{,}04$. Насправді пропущені лише числа з простим дільником $>97$, тому похибка $\le\sum_{n\ge101}1/n^2\approx0{,}0099$. Фактична ще менша: пропущені лише кратні великим простим, тобто $\approx\sum_{p>100}p^{-2}\cdot\zeta(2)$.
>
> **Відповідь:** $G\approx1{,}64195$, похибка $\approx3\cdot10^{-3}$. Тест: `test_problem_euler_primes_100`, `test_euler_product`.
>
> ![[an.02.16-euler.svg]]

### Задача 3. Формула Валліса

Скільки множників $\prod_{n\le N}\frac{4n^2}{4n^2-1}$ треба, щоб відносна похибка наближення $\pi/2$ не перевищувала $10^{-3}$?

> [!solution]- Розв'язок
> 1. **Залишок.** $\prod_{n>N}\frac{4n^2}{4n^2-1}=\exp\sum_{n>N}-\ln\bigl(1-\frac1{4n^2}\bigr)\approx\exp\sum_{n>N}\frac1{4n^2}\approx\exp\frac1{4N}$.
> 2. Відносна похибка $W_N/(\pi/2)-1\approx-\frac1{4N}$. Умова $\frac1{4N}\le10^{-3}$ дає $N\ge250$.
> 3. **Перевірка числом:** при $N=250$ похибка $-9{,}975\cdot10^{-4}$, при $N=249$ — $-1{,}0015\cdot10^{-3}$.
>
> **Відповідь:** $N=250$. Тест: `test_wallis`, `test_problem_wallis_terms`.

### Задача 4. Сума обернених простих

Оцініть $\sum_{p\le10^6}1/p$. Наскільки повільно розбігається цей ряд?

> [!solution]- Розв'язок
> 1. З теореми 72 і наслідку: $\sum_{p\le x}1/p=\ln\ln x+M+o(1)$, $M\approx0{,}2615$ (Мертенс). Ідея: $\ln G_m(1)=\sum_p-\ln(1-1/p)=\sum_p1/p+O(1)$, а $G_m(1)\asymp\ln p_m$.
> 2. $\ln\ln10^6=\ln13{,}8155=2{,}6258$; плюс $M$: $\approx2{,}8873$. Точне значення 2,88733.
> 3. Щоб сума перевищила 4, потрібно $\ln\ln x\approx3{,}74$, тобто $x\approx e^{42}\approx1{,}7\cdot10^{18}$.
>
> **Відповідь:** $\approx2{,}887$; до 4 — лише при $x\sim10^{18}$. Тест: `test_prime_reciprocals`.
>
> ![[an.02.16-primes.svg]]

### Задача 5. ζ(1/2) через ζ_a

За оцінкою (II, 16; 18) знайдіть, скільки членів ряду $\zeta_a(\frac12)$ гарантують $\zeta(\frac12)$ з точністю $10^{-3}$. Порівняйте з усередненням двох сусідніх часткових сум.

> [!solution]- Розв'язок
> 1. $\zeta=\zeta_a/(1-2^{1/2})$, $|1-\sqrt2|\approx0{,}4142$. Похибку в $\zeta_a$ потрібно $\le0{,}4142\cdot10^{-3}$.
> 2. (II, 16; 18) при $s=\sigma=\frac12$: $|R_m|\le\frac{1/2}{\frac12(m+1)^{1/2}}=\frac1{\sqrt{m+1}}$. Умова: $m+1\ge(1/0{,}000414)^2\approx5{,}83\cdot10^6$, тобто $m=5\,828\,427$.
> 3. **Усереднення.** Для знакозмінного ряду з гладкими монотонними членами сусідні часткові суми лежать по різні боки від границі майже симетрично, і їх середнє має похибку $O(m^{-3/2})$. Досить ~100 членів: $\zeta(\frac12)\approx-1{,}46035$.
>
> **Відповідь:** гарантія — 5,8 млн членів; на практиці — ~100 з усередненням. Тест: `test_problem_eta_terms`, `test_eta_remainder`, `test_zeta_continuation`.
>
> ![[an.02.16-eta.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p163-cauchy|означення й критерій Коші]], [[#^verify-p165-log|теореми 69–70]], [[#^verify-p168-functions|добутки функцій]], [[#^verify-p169-zeta|ζ, теореми 71–72]], [[#^verify-terms-products|терміни]].
- [ ] Ймовірна неточність на с. 168: $\Pi(x)$ замість $|\Pi(x)|$ в оцінці $0<a\le\Pi(x)\le b$.
- [ ] [[#^gap-eta-zeros|Нулі знаменника в (II, 16; 19)]] — чи згоден, що Шварц їх обходить.
- [ ] Теорема 71 до добутку $G$: моя перевірка умови теореми 70 через $|p^{-s}/(1-p^{-s})|\le p^{-\sigma}/(1-2^{-\sigma})$ (у Шварца — одним реченням).

## Відкриті питання

- #q Чи доводить Шварц десь далі формулу $\sin\pi x=\pi x\prod(1-x^2/k^2)$ (гл. про ряди Фур'є чи про голоморфні функції)? Тоді варто прив'язати анімацію до того вузла.
- #q На цьому закінчується гл. II. Чи потрібна окрема підсумкова нотатка-карта «Топологія: що з чого випливає» з графом теорем 1–72?
