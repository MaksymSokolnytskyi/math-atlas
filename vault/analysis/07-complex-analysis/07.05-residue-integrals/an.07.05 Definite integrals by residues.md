---
type: section
node: an.07.05
src: "schwartz-2 с. 427–455"
created: 2026-12-27
tags: [section]
---

# §07.05 Обчислення визначених інтегралів лишками

*Definite integrals by residues* · Гл. VII. Функції комплексних змінних · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.07.04 Meromorphic functions. Poles, essential singularities, residues|§07.04]]

Джерело: Шварц, «Анализ», т. 2, гл. VII, §5, с. 427–455. Сторінки: `uv run mathkit pages schwartz-2 427 432`.

> [!en] In a nutshell
> - A real integral becomes a contour integral once we **close the path** where the integrand is negligible. What remains is a finite sum over poles.
> - **Rational functions on $\mathbb R$**: poles above the axis count fully, poles below not at all, poles *on* the axis count half (principal value).
> - **Fourier factor $e^{i\alpha x}$**: the sign of $\alpha$ tells which half-plane is quiet. The height of a pole is the rate of decay.
> - **Powers $x^\alpha$ on the half-line**: go around the branch cut (keyhole contour). This gives $\Gamma(z)\Gamma(1-z)=\pi/\sin\pi z$.
> - **Rotating the ray** in Euler's integral gives $\int r^{\alpha-1}\cos r\,dr$ and the Fresnel integrals.
> - Applications: a train faster than the waves in its rail; the hill on which every ball arrives at once; the range of nuclear forces; when fireflies start to flash together.

## Навіщо цей розділ

Інтеграл $\int_{-\infty}^\infty\frac{\cos x}{1+x^2}dx$ не взяти через первісну: її немає серед елементарних функцій. А відповідь — $\pi/e$. Лишки дають її в один рядок.

Та для застосувань важливіше інше. Відгук лінійної системи — це майже завжди інтеграл $\int\frac{e^{ikx}}{D(k)}dk$. Теорема 34 каже, що він є сумою по нулях $D$, і кожен нуль $k=a+ib$ дає доданок $e^{iax}e^{-bx}$: **дійсна частина — хвиля, уявна — згасання**. Тому інженер чи фізик рідко рахує сам інтеграл. Він дивиться, де лежать полюси. Усі чотири задачі параграфа — про це.

## Розбір

### Приклад 1. Тригонометричні функції (с. 427–428)

> [!thm] Приклад 1 · с. 427–428, (VII, 5; 1)–(VII, 5; 5) · *Trigonometric integrals*
> Нехай $R$ — раціональна функція двох змінних. Заміна $z=e^{i\theta}$ дає
> $$\int_0^{2\pi}R(\cos\theta,\sin\theta)\,d\theta=\int_{|z|=1}R\Bigl(\tfrac12\bigl(z+\tfrac1z\bigr),\tfrac1{2i}\bigl(z-\tfrac1z\bigr)\Bigr)\frac{dz}{iz},$$
> тобто $2\pi$, помножене на суму лишків у крузі. Зокрема, для $a\in\mathbb C\setminus[-1,1]$
> $$\int_0^{2\pi}\frac{d\theta}{a+\cos\theta}=\frac{2\pi}{\sqrt{a^2-1}} .$$
>
> *Спирається на:* [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-19|теорема про лишки]]

^ex-1

> [!proof]- Доведення формули для $a+\cos\theta$
> 1. Після заміни: $\frac2i\int\frac{dz}{z^2+2az+1}$.
> 2. Добуток коренів — $1$, тож у крузі рівно один, $z_1=-a+\sqrt{a^2-1}$ — *на самому колі кореня немає, бо $a\notin[-1,1]$*. Цим і вибрано знак кореня: $|z_1|<1$.
> 3. Лишок: $\frac2i\cdot\frac1{2z_1+2a}=\frac1{i\sqrt{a^2-1}}$. Множимо на $2\pi i$. ∎ Тест `test_example_1_trigonometric`.

^proof-ex-1

![[an.07.05-orbit.svg]]

Рисунок — застосування цієї формули ([[#^ex-orbit|вправа 1]]).

### Приклад 2. Раціональна дріб на прямій (с. 428–434)

> [!thm] Лема · с. 433 · *Estimate on a large or small arc*
> Якщо на дузі кола радіуса $R$ маємо $\|f(z)\|\le\mathrm{const}/R^\alpha$, то інтеграл по дузі не більший за $\mathrm{const}/R^{\alpha-1}$. Він прямує до нуля при $R\to\infty$, якщо $\alpha>1$, і при $R\to0$, якщо $\alpha<1$.
>
> *Спирається на:* [[an.06.06 Integration of forms on an oriented manifold#^thm-36|криволінійний інтеграл]]

^lem-arc

> [!thm] Теорема 32 · с. 434, (VII, 5; 19) · *Rational functions on the line*
> Нехай $\deg Q\ge\deg P+1$, а дійсні нулі $Q$ прості. Тоді
> $$\mathrm{v.p.}\int_{-\infty}^\infty\frac PQdx=2\pi i\Bigl(\sum_{\operatorname{Im}a>0}\operatorname{Res}_a+\tfrac12\sum_{\operatorname{Im}a=0}\operatorname{Res}_a+\tfrac12\operatorname{Res}_\infty\Bigr)=\pi i\Bigl(\sum_{\operatorname{Im}a>0}\operatorname{Res}_a-\sum_{\operatorname{Im}a<0}\operatorname{Res}_a\Bigr).$$
> Якщо $\deg Q\ge\deg P+2$ і дійсних нулів немає, то інтеграл звичайний і дорівнює $2\pi i\sum_{\operatorname{Im}a>0}\operatorname{Res}_a$. Символ v.p. — [[an.04.09 Radon measures on the real line#^def-pv|головне значення]] і в полюсах, і на нескінченності.
>
> *Спирається на:* [[#^lem-arc|лема]] · [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-19|теорема 19]] · [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-19-2|сума всіх лишків — нуль]]

^thm-32

> [!proof]- Доведення
> 1. **Замикаємо контур** півколом $|z|=A$ у верхній півплощині й обходимо кожен дійсний полюс малим півколом зверху. Усередині — полюси з $\operatorname{Im}a>0$, теорема 19 дає $2\pi i\sum\operatorname{Res}$.
> 2. **Мале півколо** навколо дійсного $a$: $\frac PQ=\frac{c}{z-a}+g$, $g$ обмежена. Внесок $g$ зникає — *лема*. Внесок $\frac c{z-a}$ — пів оберту за годинниковою стрілкою, $-\pi ic$. Переносимо: $+\pi i\operatorname{Res}_a$.
> 3. **Велике півколо**: $\frac PQ=\frac{c_\infty}z+O(1/z^2)$. Другий доданок зникає — *лема*. Перший дає $\pi ic_\infty=-\pi i\operatorname{Res}_\infty$. Переносимо.
> 4. **Симетрична форма.** Півколо внизу дає таку саму формулу зі знаком мінус. Середнє двох формул — остання рівність. Узгодженість гарантує нульова сума всіх лишків. ∎ Тест `test_thm32_principal_values`; Lean: `Atlas.An0705.lorentz_total`.
>
> Шварц спершу виводить те саме без лишків: розкладає на прості дроби й бере $\int\frac{dx}{x-a}$ через логарифм. Результат — $\pm\pi i$ залежно від знака $\operatorname{Im}a$: це кут, на який повертається вектор $x-a$, коли $x$ пробігає пряму.

^proof-thm-32

Дійсні полюси й нескінченність ділять свій лишок навпіл між двома півплощинами.

![[an.07.05-halves.svg]]

### Згортки (с. 434–438)

> [!thm] Теорема 33 і наслідки 1–3 · с. 435–438, (VII, 5; 20)–(VII, 5; 31) · *Convolutions of simple fractions*
> Для недійсних $a,b$:
> $$\frac1{x-a}*\frac1{x-b}=\frac{2\pi i\,\varepsilon}{x-a-b},\qquad\varepsilon=\begin{cases}+1,&\operatorname{Im}a,\operatorname{Im}b>0,\\-1,&\operatorname{Im}a,\operatorname{Im}b<0,\\0,&\text{знаки різні.}\end{cases}$$
> 1. Диференціюванням: $\frac{m!}{(x-a)^{m+1}}*\frac{n!}{(x-b)^{n+1}}=2\pi i\,\varepsilon\,\frac{(m+n)!}{(x-a-b)^{m+n+1}}$.
> 2. **Закон Коші:** $\frac a\pi\frac1{x^2+a^2}*\frac b\pi\frac1{x^2+b^2}=\frac{a+b}\pi\frac1{x^2+(a+b)^2}$ для $a,b>0$.
> 3. Для дійсного $a$: $\mathrm{v.p.}\frac1{x-a}*\frac1{x-b}=\pm\frac{\pi i}{x-a-b}$ за знаком $\operatorname{Im}b$. Для обох дійсних $\mathrm{v.p.}\frac1{x-a}*\mathrm{v.p.}\frac1{x-b}=-\pi^2\delta_{(a+b)}$.
>
> *Спирається на:* [[#^thm-32|теорема 32]] · [[an.04.09 Radon measures on the real line#^thm-101|формула Сохоцького]]

^thm-33

> [!proof]- Доведення
> 1. $\int\frac{dt}{(t-a)(x-t-b)}$: полюси $t=a$ і $t=x-b$ з лишками $\pm\frac1{x-a-b}$. Знаки уявних частин полюсів: $\operatorname{Im}a$ і $-\operatorname{Im}b$. Якщо $\operatorname{Im}a$ і $\operatorname{Im}b$ різних знаків, обидва полюси по один бік — *сума лишків нуль*. Інакше лишається один.
> 2. Наслідок 2: $\frac a\pi\frac1{x^2+a^2}=\frac1{2\pi i}\bigl(\frac1{x-ia}-\frac1{x+ia}\bigr)$, з чотирьох згорток дві нульові.
> 3. Наслідок 3: $\mathrm{v.p.}\frac1{x-a}=\lim\frac1{x-a+i\varepsilon}+i\pi\delta_{(a)}$ — *формула Сохоцького*. Для $\operatorname{Im}b>0$ перша згортка нульова, друга дає $\frac{i\pi}{x-a-b}$. Для двох дійсних застосовуємо це ще раз. ∎ Тести `test_thm33_convolution`, `test_cauchy_laws_add_their_widths`; Lean: `Atlas.An0705.convolution_fraction`.

^proof-thm-33

Наслідок 2 означає, що **середнє** $n$ незалежних величин Коші розподілене так само, як одна: ширини додаються, потім діляться на $n$. Усереднення не допомагає.

### Експоненціальний множник (с. 438–444)

> [!thm] Теорема 34 · с. 438–441, (VII, 5; 33)–(VII, 5; 38) · *Fourier integrals of rational functions*
> За умов теореми 32 і дійсного $\alpha$, з лишками функції $\frac{P}{Q}e^{i\alpha z}$:
> $$\mathrm{v.p.}\int_{-\infty}^\infty\frac PQe^{i\alpha x}dx=\begin{cases}\;\;\,2\pi i\bigl(\sum_{\operatorname{Im}a>0}+\frac12\sum_{\operatorname{Im}a=0}\bigr)\operatorname{Res}_a,&\alpha>0,\\-2\pi i\bigl(\sum_{\operatorname{Im}a<0}+\frac12\sum_{\operatorname{Im}a=0}\bigr)\operatorname{Res}_a,&\alpha<0.\end{cases}$$
>
> *Спирається на:* [[#^thm-32|теорема 32]] · [[#^lem-arc|лема]] · [[an.04.09 Radon measures on the real line#^cor-98|критерій Абеля]]

^thm-34

> [!proof]- Доведення
> 1. **Куди замикати.** $|e^{i\alpha z}|=e^{-\alpha\operatorname{Im}z}$. При $\alpha>0$ множник малий угорі й величезний унизу. Отже, для $\alpha>0$ — лише верхнє півколо.
> 2. Якщо $\deg Q\ge\deg P+2$, велика дуга зникає за лемою, бо $|e^{i\alpha z}|\le1$.
> 3. Якщо $\deg Q=\deg P+1$, лишається $c\int\frac{e^{i\alpha z}}zdz$. Інтегруємо частинами: $\frac{e^{i\alpha z}}{i\alpha z}$ на кінцях дуги — порядку $1/A$, а $\int\frac{e^{i\alpha z}}{i\alpha z^2}dz$ зникає за лемою.
> 4. Дійсні полюси обходимо, як у теоремі 32. Для $\alpha<0$ — те саме знизу. ∎ Тест `test_thm34_exponential_factor`.

^proof-thm-34

![[an.07.05-closing.webp]]

На нескінченності $e^{i\alpha z}$ має істотну особливість. Її лишок усе одно існує. Різниця з теоремою 32 така: при $\alpha=0$ нескінченність ділиться навпіл між півплощинами, а при $\alpha>0$ вся належить нижній.

> [!thm] Наслідки 1–4 · с. 442–444, (VII, 5; 39)–(VII, 5; 45) · *Table*
> 1. $\int\frac{e^{i\alpha x}}{x-a}dx=2\pi ie^{i\alpha a}$ при $\operatorname{Im}a,\alpha>0$; $-2\pi ie^{i\alpha a}$ при $\operatorname{Im}a,\alpha<0$; $0$ при різних знаках.
> 2. $m!\int\frac{e^{i\alpha x}}{(x-a)^{m+1}}dx$ — те саме, помножене на $(i\alpha)^m$.
> 3. Для $a>0$: $\frac1\pi\int e^{\pm2\pi i\lambda x}\frac{a\,dx}{a^2+x^2}=e^{-2\pi a|\lambda|}$; $\int\frac{e^{\pm isx}}{1+x^2}dx=\pi e^{-|s|}$.
> 4. $\int_0^\infty\frac{\sin x}xdx=\frac\pi2$.
>
> *Спирається на:* [[#^thm-34|теорема 34]] · [[an.04.11 Functions defined by series or integrals#^thm-111|диференціювання границі]]

^cor-34

> [!proof]- Доведення
> 1. Один полюс, лишок $e^{i\alpha a}$.
> 2. Диференціюємо за $a$: на скінченному відрізку можна — *особливостей немає*; інтеграл похідної збігається абсолютно й рівномірно за $a$ на компактах — *теорема 111*.
> 3. Теорема 34 для $\frac1{1+x^2}$. Заміна $s\to-s$ дає спряжене, тобто те саме дійсне число.
> 4. $\sin x=\frac{e^{ix}-e^{-ix}}{2i}$, $\mathrm{v.p.}\int\frac{e^{\pm ix}}xdx=\pm\pi i$. Половина від $\frac{\pi i+\pi i}{2i}=\pi$. ∎

^proof-cor-34

### Приклад 3. Півпряма й степені (с. 444–451)

> [!thm] Теорема 35 · с. 444–448, (VII, 5; 46)–(VII, 5; 50) · *Keyhole contour*
> Нехай $R=P/Q$ не має полюсів на $[0,\infty)$, $\alpha$ неціле, $\operatorname{Re}\alpha>-1$ і $\operatorname{Re}\alpha+\deg P-\deg Q<-1$. Тоді
> $$\int_0^\infty R(x)x^\alpha dx=\frac{2\pi i}{1-e^{2\pi i\alpha}}\sum_a\operatorname{Res}_a\bigl(R(z)z^\alpha\bigr),\qquad z^\alpha=e^{\alpha\ln z},\ 0<\arg z<2\pi .$$
>
> *Спирається на:* [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-8|вітка логарифма]] · [[#^lem-arc|лема]] · [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-19|теорема 19]]

^thm-35

> [!proof]- Доведення
> 1. **Контур** — замкова щілина: відрізок трохи вище осі праворуч, велике коло, відрізок трохи нижче осі назад, мале коло навколо нуля. Функція $z^\alpha$ голоморфна поза $[0,\infty)$.
> 2. **Кола зникають** — *лема і дві умови на $\operatorname{Re}\alpha$*: перша для малого, друга для великого.
> 3. **Верхній берег** прямує до $I$ — *мажорована збіжність; Шварц виписує мажоранту $\mathrm{const}\,x^{\operatorname{Re}\alpha}(1+x^{\deg P-\deg Q})$*.
> 4. **Нижній берег**: $\arg z\to2\pi$, тож $z^\alpha\to x^\alpha e^{2\pi i\alpha}$, напрям протилежний. Внесок $-e^{2\pi i\alpha}I$.
> 5. Разом $(1-e^{2\pi i\alpha})I=2\pi i\sum\operatorname{Res}$, а дужка не нуль для нецілого $\alpha$. ∎ Тест `test_thm35_36_half_line`.
>
> Шварц не радить казати «один відрізок лежить на верхньому березі осі, другий на нижньому»: тоді довелося б розглядати функції з двома значеннями в точці. Відступ $\varepsilon$ і граничний перехід усе узаконюють.

^proof-thm-35

![[an.07.05-keyhole.svg]]

> [!thm] Наслідок: формула доповнення · с. 448, (VII, 5; 51)–(VII, 5; 52) · *Euler's reflection formula*
> $$\Gamma(z)\Gamma(1-z)=\int_0^\infty\frac{x^{z-1}}{1+x}dx=\frac\pi{\sin\pi z}\qquad(0<\operatorname{Re}z<1).$$
> Далі рівність крайніх частин поширюється на всі нецілі $z$.
>
> *Спирається на:* [[#^thm-35|теорема 35]]

^cor-reflection

> [!proof]- Доведення
> $\alpha=z-1$, один полюс $-1$, де $\arg=\pi$; лишок $e^{i\pi(z-1)}=-e^{i\pi z}$. Маємо $\frac{-2\pi ie^{i\pi z}}{1-e^{2\pi iz}}=\frac{2\pi i}{e^{i\pi z}-e^{-i\pi z}}=\frac\pi{\sin\pi z}$. Обидві частини змінюють знак при $z\to z+1$ — звідси всі інші $z$. ∎ Lean: `Atlas.An0705.reflection`.

^proof-reflection

При $z=\frac12$: $\Gamma(\frac12)^2=\pi$ — гаусів інтеграл. Саме це число $\pi$ працює в [[#^task-hill|задачі 2]].

> [!thm] Теорема 36 · с. 448–451, (VII, 5; 53)–(VII, 5; 64) · *Integer exponents and logarithms*
> Для цілого $\alpha$ за решти умов теореми 35:
> $$\int_0^\infty Rx^\alpha dx=-\sum\operatorname{Res}\bigl(Rz^\alpha\ln z\bigr),$$
> $$\int_0^\infty Rx^\alpha\ln x\,dx=-\tfrac12\sum\operatorname{Res}\bigl(Rz^\alpha\ln^2z\bigr)+\pi i\sum\operatorname{Res}\bigl(Rz^\alpha\ln z\bigr).$$
> Для будь-якого $\alpha$ степені логарифма додають диференціюванням: $\int_0^\infty Rx^\alpha\ln^mx\,dx=\frac{d^m}{d\alpha^m}\int_0^\infty Rx^\alpha dx$.
>
> *Спирається на:* [[#^thm-35|теорема 35]] · [[an.04.11 Functions defined by series or integrals#^thm-115|диференціювання під знаком інтеграла]]

^thm-36

> [!proof]- Доведення
> 1. Інтегруємо по тому самому контуру $Rz^\alpha\ln^{m+1}z$. На нижньому березі логарифм — $\ln x+2\pi i$:
> $$2\pi i\sum\operatorname{Res}=\int_0^\infty Rx^\alpha\bigl(\ln^{m+1}x-(\ln x+2\pi i)^{m+1}\bigr)dx .$$
> 2. $m=0$: дужка дорівнює $-2\pi i$ — перша формула. $m=1$: дужка $-4\pi i\ln x+4\pi^2$. Підставляємо першу формулу — друга.
> 3. Перевірка знака: $R=\frac1{(1+x)^2}$, $\alpha=0$. Лишки в $-1$: $-1$ і $-2\pi i$. Отже, $\pi i-\pi i=0$, і справді $\int_0^\infty\frac{\ln x}{(1+x)^2}dx=0$ — *заміна $x\to1/x$*. ∎ Тест `test_sign_in_60`.

^proof-thm-36

### Приклад 4. Поворот променя (с. 451–455)

> [!thm] Теорема 37 і наслідок · с. 451–455, (VII, 5; 65)–(VII, 5; 76) · *Rotating the ray in Euler's integral*
> 1. Для $\operatorname{Re}\alpha>0$, $|\theta|<\frac\pi2$: $\Gamma(\alpha)=\int_0^\infty e^{-re^{i\theta}}r^{\alpha-1}e^{i\theta\alpha}dr$.
> 2. При $0<\operatorname{Re}\alpha<1$ це вірно й для $\theta=\pm\frac\pi2$. Тому
> $$\int_0^\infty r^{\alpha-1}\cos r\,dr=\Gamma(\alpha)\cos\tfrac{\alpha\pi}2,\qquad\int_0^\infty r^{\alpha-1}\sin r\,dr=\Gamma(\alpha)\sin\tfrac{\alpha\pi}2 .$$
>    Друга формула справджується навіть при $-1<\operatorname{Re}\alpha<1$.
> 3. Зокрема $\int_0^\infty\cos t^2dt=\int_0^\infty\sin t^2dt=\frac{\sqrt\pi}{2\sqrt2}$ ([[an.04.09 Radon measures on the real line#^ex-fresnel|інтеграли Френеля]]).
>
> *Спирається на:* [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6|теорема Коші]] · [[#^lem-arc|лема]] · [[an.04.11 Functions defined by series or integrals#^thm-116-117|неперервність невласного інтеграла]]

^thm-37

> [!proof]- Доведення
> 1. Функція $e^{-z}z^{\alpha-1}$ голоморфна в секторі. Інтеграл по межі секторної дуги нульовий. Велика дуга гасне, бо $|e^{-z}|\le e^{-A\cos\theta}$; мала — бо $\operatorname{Re}\alpha>0$.
> 2. При $\theta=\frac\pi2$ загасання вже немає, збіжність лише умовна. Шварц доводить, що вона **рівномірна** за $\theta\in[0,\frac\pi2]$: біля нуля кутів — абсолютна оцінка, далі — критерій Абеля з оцінкою $\frac{2}{\sin\theta_0}A^{\operatorname{Re}\alpha-1}$. Тому інтеграл неперервний за $\theta$, а він сталий при $\theta<\frac\pi2$.
> 3. Беремо $\theta=\pm\frac\pi2$, пів суми й пів різниці. Для синуса обидві частини голоморфні в смузі $-1<\operatorname{Re}\alpha<1$ — *полюс $\Gamma$ у нулі знищує нуль синуса* — і збігаються на її половині.
> 4. $\alpha=\frac12$, $r=t^2$ — інтеграли Френеля. $\alpha=0$ — знову $\int\frac{\sin r}r=\frac\pi2$. ∎ Тест `test_thm37_euler_integrals`; Lean: `Atlas.An0705.rotated_ray` (лише $\alpha=\frac12$, $|\theta|<\frac\pi2$).

^proof-thm-37

![[an.07.05-ray.webp]]

У фізиці цей прийом зветься поворотом Віка: коливний інтеграл обертають у згасний, рахують, обертають назад.

> [!verify] с. 436–453
> - С. 436, (24): перед першим дробом надруковано $-\frac1{4\pi}$, має бути $-\frac1{4\pi^2}$, як перед другим.
> - С. 440: формулу вигляду (18) «з (VII, 5; 39)» — мало б бути (34).
> - С. 442: «ліва й права частини (VII, 5; 46)» — мало б бути (41).
> - С. 445: оцінка при $|z|\to0$ надрукована з показником $\alpha$, має бути $\operatorname{Re}\alpha$.
> - **С. 450, (60):** у другій формулі перед $i\pi\sum\operatorname{Res}$ надруковано мінус; має бути плюс. Перевірка — $R=(1+x)^{-2}$. Також пропущено знак суми перед першим $\operatorname{Res}$.
> - С. 450, (63): у знаменнику $2^{2i\pi\alpha}$ замість $e^{2i\pi\alpha}$.
> - С. 452: теорема 38 — з гл. VI, а не IV.

^verify-formulas

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| дуга зникає | $\deg Q\ge\deg P+2$ або $\alpha\ne0$ | $\int\frac{dz}z$ по півколу — $\pi i$ |
| замикаємо вгору | $\alpha>0$ | при $\alpha<0$ множник зростає як $e^{\lvert\alpha\rvert A}$ |
| половина лишку | полюс простий | $\frac1{x^2}$: головне значення нескінченне |
| теорема 35 | $\alpha$ неціле | $0\cdot I=0$, формула порожня |
| теорема 35 | $\operatorname{Re}\alpha>-1$ | розбіжність у нулі |
| поворот до $\theta=\frac\pi2$ | $\operatorname{Re}\alpha<1$ | $\int\cos r\,dr$ розбіжний |

## Застосування

### Фізика

> [!app] Полюс і згасання
> Функція Гріна середовища — $\int\frac{e^{ikx}}{D(k)}dk$. Найближчий до дійсної осі полюс визначає, як далеко сягає дія. [[#^task-train|Задача 1]] — механічна, [[#^task-yukawa|задача 3]] — про ядерні сили.

> [!app] Чому $i\varepsilon$
> У хвильових задачах полюси лежать **на** осі, і відповідь залежить від того, з якого боку їх обійти: одна хвиля йде від джерела, інша до нього. Мале тертя зсуває полюс убік і робить вибір за нас. У квантовій теорії поля це правило записують множником $+i\varepsilon$ у знаменнику.

> [!app] Форма спектральної лінії
> Згасне випромінювання атома $e^{-\gamma t/2-i\omega_0t}$ має спектр Лоренца, тобто закон Коші (наслідок 3). Коли кілька незалежних причин розширюють лінію, їхні ширини додаються — [[#^thm-33|наслідок 2]].

### Ймовірність і статистика

> [!app] Важкі хвости
> Для даних Коші середнє не точніше за одне вимірювання, а медіана працює. На цьому стоять стійкі (робастні) методи оцінювання й розподіл Стьюдента з одним ступенем вільності.

### Інженерія та Scientific ML

> [!app] Обернені задачі типу Абеля
> З проєкцій круглого об'єкта відновлюють його переріз: температуру полум'я, густину плазми, показник заломлення атмосфери за сигналом супутника. Формула та сама, що в [[#^task-hill|задачі 2]].

> [!app] Пам'ять рекурентних мереж
> Ядро лінійного шару пам'яті — сума $\sum c_je^{a_jt}$, а його перетворення Фур'є — раціональна дріб з полюсами $a_j$. Навчати можна прямо положення полюсів (S4D, фільтри з нескінченним відгуком). Відстань полюса до осі — тривалість пам'яті.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| головне значення | principal value | главное значение | valeur principale |
| згортка | convolution | свертка | convolution |
| замкова щілина (контур) | keyhole contour | — | — |
| розріз | branch cut | разрез | coupure |
| формула доповнення | reflection formula | формула дополнения | formule des compléments |
| закон Коші | Cauchy distribution | закон Коши | loi de Cauchy |
| інтеграли Френеля | Fresnel integrals | формулы Френеля | intégrales de Fresnel |

> [!verify] Термінологія
> С. 427–455. Шварц номерує теорему на с. 434 як 32 — той самий номер, що й теорема Адамара на с. 425. «Поворот Віка», «задача Абеля», «замкова щілина» — назви наші.

^verify-terms

## Код і тести

- `src/mathkit/core/contours.py`:
  - `line_integral` (теореми 32 і 34), `half_line_integral`, `power` (35 і 36);
  - `beam_poles`, `deflection`; `descent_time`, `arc_from_times`; `exchange`;
  - `cauchy_sample`, `kuramoto`, `order_steady`, `order_reduced`; `orbit`.
- Тести: `tests/theorems/test_an_07_05_residue_integrals.py`.
- Рисунки: `src/mathkit/figures/analysis/an_07_contours.py` (9, з них 6 анімацій).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch07/Contours.lean`
> - `Atlas.An0705.lorentz_total`, `Atlas.An0705.reflection`, `Atlas.An0705.scaled_ray` (будь-яке $\alpha$, але розтяг лише дійсний), `Atlas.An0705.rotated_ray` (поворот, але лише $\alpha=\frac12$ після заміни $r=t^2$), `Atlas.An0705.convolution_fraction`. Теорема 37 для довільного $\alpha$ у Lean не доведена.
> - Задачі: `Atlas.An0705.beam_poles`, `Atlas.An0705.order_steady`.

## Вправи

**1.** Планета рухається еліпсом з великою піввіссю $a$ й ексцентриситетом $e$. Скільки енергії від зорі вона отримує за рік порівняно з коловою орбітою того самого періоду?

> [!solution]-
> Потік $\propto1/r^2$. Момент імпульсу сталий: $r^2\dot\theta=L$. Тому $\int_0^T\frac{dt}{r^2}=\int_0^{2\pi}\frac{d\theta}L=\frac{2\pi}L$, і інтеграл навіть не потрібен. Він потрібен, щоб знайти $L$: з $r=\frac{p}{1+e\cos\theta}$, $p=a(1-e^2)$, маємо $LT=\int r^2d\theta=p^2\int_0^{2\pi}\frac{d\theta}{(1+e\cos\theta)^2}$. Диференціюємо формулу прикладу 1 за $a$: $\int\frac{d\theta}{(A+\cos\theta)^2}=\frac{2\pi A}{(A^2-1)^{3/2}}$. При $A=1/e$ виходить $LT=\frac{2\pi p^2}{(1-e^2)^{3/2}}=2\pi a^2\sqrt{1-e^2}$. Середній потік $\frac1{a^2\sqrt{1-e^2}}$. ∎ Для Землі ($e=0{,}017$) різниця — соті частки відсотка, для планети HD 80606 b ($e\approx0{,}93$) — у $2{,}7$ раза. Тест `test_orbit_mean_flux`.

^ex-orbit

**2.** $\int_{-\infty}^\infty\frac{dx}{1+x^4}$.

> [!solution]-
> Полюси вгорі: $e^{i\pi/4},e^{3i\pi/4}$, лишок у $a$ — $\frac1{4a^3}=-\frac a4$. Сума $-\frac14\cdot i\sqrt2$. Відповідь $2\pi i\cdot\bigl(-\frac{i\sqrt2}4\bigr)=\frac\pi{\sqrt2}$. ∎

**3.** Доведіть, що $\int_0^\infty\frac{dx}{1+x^n}=\frac{\pi/n}{\sin(\pi/n)}$ для $n\ge2$. Що буде при $n\to\infty$?

> [!solution]-
> $x^n=t$: $\frac1n\int_0^\infty\frac{t^{1/n-1}}{1+t}dt$ — *формула доповнення з $z=\frac1n$*. При $n\to\infty$ маємо $1$: функція прямує до сходинки на $[0,1]$. ∎

**4.** $\int_0^\infty\frac{\ln x}{1+x^2}dx$ — двома способами.

> [!solution]-
> Заміна $x\to1/x$ змінює знак: нуль. Лишками: за теоремою 36, $\sum\operatorname{Res}\frac{\ln z}{1+z^2}$ у $\pm i$: $\frac{i\pi/2}{2i}-\frac{3i\pi/2}{2i}=-\frac\pi2$. Для $\ln^2$: $\frac{-\pi^2/4+9\pi^2/4}{2i}=-i\pi^2$. Разом $\frac{i\pi^2}2-\frac{i\pi^2}2=0$. ∎

**5.** Величини $X_1,\dots,X_n$ незалежні з законом Коші ширини $1$. Знайдіть закон їхнього середнього.

> [!solution]-
> Наслідок 2: сума має ширину $n$, поділена на $n$ — ширину $1$. Те саме з наслідку 3: характеристична функція $e^{-|s|}$, $\bigl(e^{-|s|/n}\bigr)^n=e^{-|s|}$. ∎

## Задачі

### Задача 1. Поїзд, швидший за хвилю в рейці

Рейка — пружна балка на пружній основі. Її прогин $w(x,t)$ під поїздом, що давить у точці $x=Vt$ із силою $P$:
$$EI\,w_{xxxx}+m\,w_{tt}+\varkappa\,w=P\,\delta(x-Vt).$$
$EI$ — жорсткість на згин, $m$ — маса метра, $\varkappa$ — жорсткість основи. Знайдіть усталений прогин. Що відбувається зі зростанням $V$?

> [!solution]- Розв'язок
> 1. **Система поїзда:** $w=W(x-Vt)$, $EI\,W''''+mV^2W''+\varkappa W=P\delta$. У безрозмірних довжинах $W''''+2c^2W''+W=\delta$, де
> $$c=\frac V{V_*},\qquad V_*=\Bigl(\frac{4\varkappa EI}{m^2}\Bigr)^{1/4}.$$
> 2. **Фур'є:** $W(x)=\frac1{2\pi}\int\frac{e^{ikx}}{k^4-2c^2k^2+1}dk$ — теорема 34.
> 3. **Полюси при $c<1$:** $k=\pm a\pm ib$, $a=\sqrt{\frac{1+c^2}2}$, $b=\sqrt{\frac{1-c^2}2}$. Два верхні дають
> $$W(x)=\frac{e^{-b|x|}}{4b}\Bigl(\cos ax+\frac ba\sin a|x|\Bigr).$$
>    Прогин місцевий, під вантажем $\frac1{4b}$.
> 4. **$c\to1$:** полюси сідають на вісь, $b\to0$. Амплітуда росте необмежено, ділянка прогину розповзається.
> 5. **$c>1$:** полюси дійсні, $k^2=c^2\pm\sqrt{c^4-1}$. Інтеграл без додаткової умови не має змісту. Додаємо мале тертя: у знаменнику з'являється $-2i\gamma ck$. Полюси з $|k|>c$ зсуваються **вгору**, з $|k|<c$ — **униз**. Отже, попереду ($x>0$) біжить коротка хвиля, позаду тягнеться довга. Причина та сама, що й у руху енергії: згинні хвилі тим швидші, що коротші.
> 6. **Що таке $V_*$:** найменша швидкість, з якою хвиля взагалі може бігти балкою. Повільнішому поїзду нічого збуджувати.
>
> **Відповідь:** критична швидкість $V_*=\sqrt[4]{4\varkappa EI/m^2}$. На твердому ґрунті вона недосяжна: для рейки з $EI=6{,}4\cdot10^6$ Н·м², $m=60$ кг/м, $\varkappa=5\cdot10^7$ Н/м² це понад $700$ м/с. На м'якому торфі коливається й сам насип — $m$ зростає в десятки разів, $\varkappa$ падає. Наприкінці 1990-х у шведському Ледсгорді швидкі поїзди помітно розгойдували полотно вже при близько $200$ км/год, і ґрунт довелося зміцнювати. З тієї ж причини на льодових переправах обмежують швидкість вантажівок. Тест `test_task_train`; Lean: `Atlas.An0705.beam_poles`.
>
> ![[an.07.05-train.webp]]

^task-train

### Задача 2. Гірка, на якій усі приходять одночасно

Кульку без тертя відпускають на гірці з висоти $h$. Відомий час спуску $T(h)$ для кожної висоти. Відновіть форму гірки. Якою вона є, якщо $T$ не залежить від $h$?

> [!solution]- Розв'язок
> 1. **Пряма задача.** Нехай $s(y)$ — довжина гірки від дна до висоти $y$. Швидкість на висоті $y$ — $\sqrt{2g(h-y)}$ — *збереження енергії*. Отже,
> $$\sqrt{2g}\,T(h)=\int_0^h\frac{s'(y)\,dy}{\sqrt{h-y}} .$$
> 2. **Ідея Абеля:** множимо на $\frac1{\sqrt{H-h}}$ та інтегруємо за $h$ від $0$ до $H$. Порядок інтегрування міняємо — *усе додатне*:
> $$\sqrt{2g}\int_0^H\frac{T(h)\,dh}{\sqrt{H-h}}=\int_0^Hs'(y)\underbrace{\int_y^H\frac{dh}{\sqrt{(H-h)(h-y)}}}_{J}dy .$$
> 3. **$J$ не залежить ні від $y$, ні від $H$.** Заміна $x=\frac{h-y}{H-h}$ дає $J=\int_0^\infty\frac{x^{-1/2}}{1+x}dx=\frac\pi{\sin(\pi/2)}=\pi$ — *формула доповнення*.
> 4. **Обернена формула:** $s(H)=\frac{\sqrt{2g}}\pi\int_0^H\frac{T(h)\,dh}{\sqrt{H-h}}$.
> 5. **Сталий час:** $s(H)=\frac{2\sqrt{2gH}}\pi T$, тобто $s^2=8rH$, де $r=\frac{gT^2}{\pi^2}$. Це циклоїда: для $x=r(\varphi+\sin\varphi)$, $y=r(1-\cos\varphi)$ маємо $s=4r\sin\frac\varphi2$ і $s^2=8ry$.
> 6. **Чому так вийшло.** Уздовж дуги $\ddot s=-g\frac{dy}{ds}=-\frac g{4r}s$ — **точний** гармонічний осцилятор, а його період не залежить від розмаху.
>
> **Відповідь:** $T=\pi\sqrt{r/g}$; гірка — дуга циклоїди. Гюйгенс зробив на цьому годинник, у якого хід не залежить від розмаху маятника. А формулу кроку 4 Абель знайшов 1823 року; тепер її застосовують до проєкцій полум'я й плазми. Тест `test_task_hill`.
>
> ![[an.07.05-hill.webp]]

^task-hill

### Задача 3. Чому ядерні сили короткі

Нерухоме джерело створює поле $\varphi$, переносник якого має масу $m$: $-\Delta\varphi+\mu^2\varphi=\delta$ у $\mathbb R^3$, де $\mu=mc/\hbar$. Знайдіть $\varphi$. Протони й нейтрони притягуються лише на відстанях $1$–$2$ фм ($10^{-15}$ м). Якої маси переносник?

> [!solution]- Розв'язок
> 1. **Фур'є:** $\varphi(x)=\frac1{(2\pi)^3}\int\frac{e^{ik\cdot x}}{k^2+\mu^2}d^3k$.
> 2. **Кути:** інтеграл за напрямками $k$ дає $4\pi\frac{\sin kr}{kr}$. Лишається
> $$\varphi(r)=\frac1{2\pi^2r}\int_0^\infty\frac{k\sin kr}{k^2+\mu^2}dk=\frac1{4\pi^2r}\operatorname{Im}\int_{-\infty}^\infty\frac{k\,e^{ikr}}{k^2+\mu^2}dk .$$
> 3. **Теорема 34** ($\deg Q=\deg P+1$, $r>0$): полюс $i\mu$, лишок $\frac{i\mu e^{-\mu r}}{2i\mu}=\frac12e^{-\mu r}$. Інтеграл — $\pi ie^{-\mu r}$.
> $$\varphi(r)=\frac{e^{-\mu r}}{4\pi r}.$$
> 4. **Маса нуль** — кулонове $\frac1{4\pi r}$: електричні сили й тяжіння далекосяжні. **Маса не нуль** — дальність $\frac1\mu=\frac\hbar{mc}$.
> 5. **Число:** $\hbar c\approx197$ МеВ·фм. Дальність $1{,}4$ фм — це $mc^2\approx140$ МеВ, десь $270$ мас електрона.
>
> **Відповідь:** Юкава 1935 року саме так передбачив нову частинку, а 1947 року знайшли піон із $mc^2=139{,}6$ МеВ. Те саме рівняння описує поле заряду в електроліті чи плазмі: там $1/\mu$ — довжина Дебая, відстань, на якій заряд затуляють сусіди. Тест `test_task_yukawa`.
>
> ![[an.07.05-yukawa.webp]]

^task-yukawa

### Задача 4. Коли світлячки починають блимати разом

$N$ світлячків, кожен зі своєю природною частотою $\omega_j$, підлаштовуються до середнього ритму:
$$\dot\theta_j=\omega_j+\frac KN\sum_{l}\sin(\theta_l-\theta_j).$$
Частоти розподілені за законом Коші ширини $\gamma$. За якого зв'язку $K$ зграя почне блимати узгоджено, і наскільки?

> [!solution]- Розв'язок
> 1. **Середнє поле.** Нехай $z=\frac1N\sum e^{i\theta_l}=re^{i\psi}$. Тоді $\dot\theta=\omega+Kr\sin(\psi-\theta)$; $r$ — злагодженість, від $0$ до $1$.
> 2. **Багато світлячків.** Для кожної частоти $\omega$ — густина фаз. Шукаємо її з коефіцієнтами Фур'є, що є степенями одного числа $\alpha(\omega,t)$ (підстановка Отта — Антонсена). Рівняння неперервності тоді зводиться до одного:
> $$\dot\alpha=i\omega\alpha+\frac K2\bigl(z-\bar z\alpha^2\bigr),\qquad z(t)=\int\alpha(\omega,t)\,\frac\gamma\pi\frac{d\omega}{\omega^2+\gamma^2}.$$
> 3. **Лишок.** $\alpha$ голоморфна за $\omega$ і обмежена у **верхній** півплощині — *множник $i\omega\alpha$ там дає згасання*. Замикаємо вгору, полюс $\omega=i\gamma$, лишок $\frac{\gamma}{\pi}\cdot\frac1{2i\gamma}$:
> $$z(t)=\alpha(i\gamma,t).$$
>    Інтеграл за всією зграєю — це значення в **одній** уявній частоті.
> 4. **Одне рівняння замість $N$:** підставляємо $\omega=i\gamma$:
> $$\dot r=-\gamma r+\frac K2r(1-r^2).$$
> 5. **Рівноваги.** $r=0$ стійка при $K<2\gamma$. При $K>2\gamma$ вона нестійка, а стійка
> $$r=\sqrt{1-\frac{2\gamma}K}.$$
>
> **Відповідь:** поріг $K_*=2\gamma$; далі злагодженість зростає як корінь — так само, як намагніченість нижче точки Кюрі. Без зв'язку $r$ згасає як $e^{-\gamma t}$, хоча жоден світлячок не втрачає енергії: вони просто розходяться по фазах. У плазмі це явище — загасання Ландау. Застереження: крок 2 — фізичне міркування; те, що інші початкові розподіли теж приходять до цього вигляду, доведено окремо (Отт — Антонсен, 2009). Тест `test_task_fireflies` перевіряє відповідь прямим моделюванням; Lean: `Atlas.An0705.order_steady`.
>
> ![[an.07.05-fireflies.webp]]

^task-fireflies

## Перевірка

- [ ] Звірка зі сканом: [[#^verify-formulas|формули]] (особливо знак у (60)), [[#^verify-terms|термінологія]].
- [ ] Пряма: [[#^proof-thm-32|теорема 32]], [[#^proof-thm-33|33]], [[#^proof-thm-34|34]].
- [ ] Півпряма: [[#^proof-thm-35|теорема 35]], [[#^proof-reflection|доповнення]], [[#^proof-thm-36|36]].
- [ ] Поворот променя: [[#^proof-thm-37|теорема 37]].
- [ ] Вправи 1–5, задачі 1–4 (наші).

## Відкриті питання

- #q Згортка узагальнених функцій (наслідок 3) у Шварца введена «за означенням»; повна теорія — у розділі про розподіли, якого в книзі немає.
- #q Рівномірна збіжність у теоремі 37 біля $\theta=\frac\pi2$ для комплексного $\alpha$: множник $e^{-\theta\operatorname{Im}\alpha}$ обмежений, але Шварц про нього не згадує.
