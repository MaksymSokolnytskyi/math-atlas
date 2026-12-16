---
type: section
node: an.03.11
src: "schwartz-1 с. 369–415"
created: 2026-12-16
tags: [section]
---

# §03.11 Варіаційне числення

*Calculus of variations* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.10 Constrained extrema|§03.10]]

Джерело: Шварц, т. 1, с. 369–415. Сторінки: `uv run mathkit section an.03.11 --render`. Останній параграф глави III; далі — глава IV (інтегральне числення).

> [!en] In a nutshell
> The functional $J(f)=\int_a^bL(x,f(x),f'(x))\,dx$ lives on an open set $\Omega$ of the **infinite-dimensional** Banach space $C^1([a,b];F)$; Schwartz stresses this. The structure of the section:
> - $\Omega$ is open (Theorem 37), and $J$ is $C^1$ with $\delta J=\int(\partial_yL\cdot\delta f+\partial_{y'}L\cdot\delta f')$ (Theorem 38, via uniform continuity on a compact set).
> - For $L,f\in C^2$, integration by parts gives a boundary term plus $\int(\partial_yL-\frac{d}{dx}\partial_{y'}L)\delta f$ (Theorem 39).
> - Fermat (Theorem 23) together with **Haar's lemma** (a bump-function argument) gives the **Euler equation** $\partial_yL-\frac{d}{dx}\partial_{y'}L=0$ (Theorem 40). First integrals: $\partial_{y'}L=$const if $L$ is free of $y$, and Beltrami's $L-y'\partial_{y'}L=$const if $L$ is free of $x$.
>
> Worked examples:
> - the **brachistochrone** is a cycloid; it shows almost every difficulty: a singular Lagrangian, possible non-existence, a solution that is not a graph;
> - **geodesics** on a surface: principal normal $\perp$ surface; cylinder; Clairaut's relation; the obstacle example where no geodesic exists;
> - **isoperimetric** problems with integral constraints via Lagrange multipliers (Theorem 41), leading to circles and constant geodesic curvature;
> - change of variables (Theorem 42);
> - **variable endpoints and transversality** (Theorems 43–44); the first variation of a geodesic's length is $(t|\delta B)-(t|\delta A)$;
> - **Hamilton's canonical equations** (Theorem 45); for mechanics $H=T+U$ is the conserved energy;
> - multiple integrals (Theorem 46): minimal surfaces and the **Dirichlet principle**, including Riemann's gap (the unit ball of an infinite-dimensional space is not compact).

## Навіщо цей розділ

Усе диференціальне числення глави III — похідна у нормованому просторі, теорема Ферма, множники Лагранжа — тут уперше працює там, заради чого Шварц будував його в загальному вигляді: у **нескінченновимірному** просторі функцій. Навіть якщо $F=\mathbb R$, простір $C^1([a,b])$ нескінченновимірний. Рівняння Ейлера — це просто «$J'(f_0)=0$ на $\vec E_0$», а лема Хаара — перехід від «інтеграл нуль для всіх $\eta$» до «підінтегральна функція нуль».

Прикладне значення важко переоцінити: принцип найменшої дії (уся класична механіка й теорія поля), оптика (принцип Ферма), геодезичні (навігація, загальна відносність), мінімальні поверхні (мильні плівки, архітектура), задача Діріхле (електростатика, тепло), теорія керування (принцип максимуму Понтрягіна — нащадок рівнянь Гамільтона). У ML це adjoint-метод Neural ODE, Hamiltonian/Lagrangian NN, Deep Ritz і варіаційні PINN, оптимальний транспорт, регуляризація повної варіації в обробці зображень.

Не менш важливий і **негативний урок** Шварца. Рівняння Ейлера — лише необхідна умова. Мінімуму може не існувати. Мінімізатор може не бути $C^2$ або взагалі не бути графіком. Крайова задача може мати 0, 1 чи нескінченно багато розв'язків. Ріман «довів» принцип Діріхле, вважаючи одиничну кулю нескінченновимірного простору компактною, і помилився.

## Розбір

### Постановка (с. 369–372)

Брахістохрона: намистинка без тертя ковзає з $A$ у $B$ з нульовою початковою швидкістю. За законом збереження енергії $v^2=2g(z-a)$ (III, 11; 1), де вісь $z$ направлена вниз. Тоді $dt=ds/\sqrt{2g(z-a)}$, і час — інтеграл
$$t=\int_a^b\frac{\sqrt{1+f'^2(z)}}{\sqrt{2g(z-a)}}\,dz,\qquad x=f(z).\tag{III, 11; 2}$$

> [!def] Функціонал $J$ · с. 370–371 · *functional*
> $[a,b]\subset\mathbb R$, $F$ — дійсний нормований афінний простір, $\mathscr U\subset F\times\vec F$ відкрита, $L:[a,b]\times\mathscr U\to\mathbb R$ неперервна. Для $f\in C^1([a,b];F)$ з $(f(x),f'(x))\in\mathscr U$
> $$J(f)=\int_a^bL\big(x,f(x),f'(x)\big)\,dx.\tag{III, 11; 3}$$
> Простір $E=C^1([a,b];F)$ з відстанню $|||f-g|||_1=\sup_x\max(\|f(x)-g(x)\|,\|f'(x)-g'(x)\|)$ (III, 11; 5). Задача: знайти екстремуми $J$ на $E_0=\{f(a)=\alpha,\ f(b)=\beta\}$ — афінному підпросторі з напрямним $\vec E_0=\{\eta:\eta(a)=\eta(b)=0\}$.
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-c1-space|простір $C^1$ з нормою (III, 3; 41)]]

^def-functional

> [!thm] Теорема 37 · с. 371 · *$\Omega$ is open*
> $\Omega=\{f\in E:\ (f(x),f'(x))\in\mathscr U\ \forall x\in[a,b]\}$ відкрита в $E$.
>
> *Спирається на:* [[an.02.08 Continuous functions on compact spaces#^thm-image-compact|теорема 28 гл. II]] · [[an.02.08 Continuous functions on compact spaces#^prop-set-distance|відстань від компакта до замкненої множини]]

^thm-omega-open

> [!proof]- Доведення (с. 372)
> 1. $K=\{(f_0(x),f_0'(x))\}$ — неперервний образ компакта $[a,b]$, отже компакт у $\mathscr U$ — *[[an.02.08 Continuous functions on compact spaces#^thm-image-compact|теорема 28 гл. II]]*.
> 2. Відстань від $K$ до замкненої $\complement\mathscr U$ — деяке $\delta>0$ — *[[an.02.08 Continuous functions on compact spaces#^prop-set-distance|с. 84]]*.
> 3. Якщо $|||f-f_0|||_1<\delta$, то $(f(x),f'(x))$ лежить у $\delta$-околі $K$, тобто в $\mathscr U$. Отже куля радіуса $\delta$ лежить в $\Omega$.

Ось чому потрібна саме норма $|||\cdot|||_1$, а не $\sup|f|$: з $\sup|f-f_0|$ малим $f'$ може бути довільною, і $L(x,f,f')$ — неконтрольованим.

### Диференційовність $J$ (с. 372–378)

> [!thm] Теорема 38 · с. 373 · *$J$ is $C^1$; first variation*
> $J$ неперервно диференційовна на $\Omega$, і
> $$\delta J=J'(f_0)\cdot\delta f=\int_a^b\Big(\partial_2L(x,f_0,f_0')\cdot\delta f(x)+\partial_3L(x,f_0,f_0')\cdot\delta f'(x)\Big)dx,\tag{III, 11; 6}$$
> де $\partial_2L=\partial L/\partial y\in\vec F'$, $\partial_3L=\partial L/\partial y'\in\vec F'$ — частинні похідні $L$ за змінними $y$ і $Y$, які вважаються **незалежними**. Лише після диференціювання підставляємо $y=f_0(x)$, $Y=f_0'(x)$.
>
> *Спирається на:* [[an.03.05 Mean value inequality#^thm-mvt|теорема 13]] · [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|теорема 31 гл. II (посилена)]] · [[#^thm-omega-open|теорема 37]]

^thm-first-variation

> [!proof]- Доведення (с. 374–376)
> 1. $\Delta J=\int[L(x,f_0+\delta f,f_0'+\delta f')-L(x,f_0,f_0')]dx$ (III, 11; 7).
> 2. Для фіксованого $x$ підінтегральний вираз дорівнює $\partial_2L\cdot\delta f+\partial_3L\cdot\delta f'+R(x)$, де $|R(x)|\le\sup_{\|\xi\|\le\|\delta f\|,\|\xi'\|\le\|\delta f'\|}\|L'(x,f_0+\xi,f_0'+\xi')-L'(x,f_0,f_0')\|\cdot|||\delta f|||_1$ (III, 11; 8–9) — *[[an.03.05 Mean value inequality#^thm-mvt|теорема 13]]*.
> 3. **Ключовий крок.** $L'$ неперервна, а точки $(x,f_0(x),f_0'(x))$ лежать у компакті $[a,b]\times K$. Посилена теорема Гейне — Кантора: для неперервної $g$ і компакта $K$ при будь-якому $\varepsilon$ існує $\eta$, що з $d(x',x'')\le\eta$, $x'\in K$ (а $x''$ — **довільне**) випливає $d(g(x'),g(x''))\le\varepsilon$. Отже $\|L'(\dots+\xi)-L'(\dots)\|\le\frac{\varepsilon}{b-a}$ рівномірно по $x$ (III, 11; 10) — *[[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|теорема 31 гл. II]], виноска с. 374*.
> 4. Звідси $|\int R|\le\varepsilon|||\delta f|||_1$ при $|||\delta f|||_1\le\eta$ — нескінченно мале вищого порядку (III, 11; 11).
> 5. Головна частина — лінійна неперервна форма: $|\int L'\cdot(0,\delta f,\delta f')|\le(b-a)M|||\delta f|||_1$ (III, 11; 11₃).
> 6. **Неперервність $J'$.** $(J'(f)-J'(f_0))\cdot\delta f=\int(L'(x,f,f')-L'(x,f_0,f_0'))\cdot(0,\delta f,\delta f')dx$ (III, 11; 11₄). За тим самим кроком 3 це не більше $\varepsilon|||\delta f|||_1$, тож $\|J'(f)-J'(f_0)\|\le\varepsilon$ (III, 11; 12–12₂).

> [!gap] Посилена теорема Гейне — Кантора
> Шварц доводить її у виносці с. 374. Звичайна теорема 31 вимагає, щоб обидві точки лежали в компакті. Тут же $x''=(x,f_0+\xi,f_0'+\xi')$ може вийти за $[a,b]\times K$. Доведення те саме, від супротивного: $x_n'\in K$, $d(x_n',x_n'')\le1/n$, $d(g(x_n'),g(x_n''))>\varepsilon$. З $x_n'$ вибираємо підпослідовність $\to c\in K$, тоді й $x_n''\to c$, і неперервність у $c$ дає суперечність.

^gap-uniform-continuity

> [!thm] Теорема 39 · с. 377 · *Integration by parts*
> Якщо $L\in C^2$ і $f_0\in C^2$, то
> $$\delta J=\Big[\partial_3L(x,f_0,f_0')\cdot\delta f(x)\Big]_{x=a}^{x=b}+\int_a^b\Big[\partial_2L-\frac{d}{dx}\partial_3L\Big]\cdot\delta f(x)\,dx.\tag{III, 11; 13}$$
> $\frac{d}{dx}$ — **повна** похідна відображення $x\mapsto\partial_3L(x,f_0(x),f_0'(x))$ з $[a,b]$ у $\vec F'$, а не $\partial_1L$.
>
> *Спирається на:* [[#^thm-first-variation|теорема 38]] · [[an.03.04 Chain rule#^thm-bilinear-comp|теорема 12]] · [[an.03.04 Chain rule#^cor-c1|наслідок 5 теореми 11]]

^thm-by-parts

Інтегрування частинами тут загальніше за шкільне: $\int B(u,v')=[B(u,v)]-\int B(u',v)$ (III, 11; 14) для неперервної білінійної $B$, у нас — спарювання $\vec F'\times\vec F\to\mathbb R$. Для нього потрібно $u=\partial_3L(x,f_0,f_0')\in C^1$, звідси вимога $f_0\in C^2$.

### Рівняння Ейлера і лема Хаара (с. 378–383)

> [!thm] Теорема 40 (рівняння Ейлера) · с. 378 · *Euler–Lagrange equation*
> Якщо $L\in C^2$ і $f_0\in\Omega_0$ класу $C^2$ — точка екстремуму (або, загальніше, **стаціонарна** точка) $J$ на $\Omega_0$, то
> $$\partial_2L(x,f_0,f_0')-\frac{d}{dx}\Big(\partial_3L(x,f_0,f_0')\Big)=0,\qquad\text{або}\qquad\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}=0.\tag{III, 11; 15–16}$$
> Розв'язки — **екстремалі** $J$ (або $L$).
>
> *Спирається на:* [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat|теорема 23]] · [[#^thm-by-parts|теорема 39]] · [[#^lem-haar|лема Хаара]]

^thm-euler

> [!proof]- Доведення (с. 378–379)
> 1. $\Omega_0$ відкрита в $E_0$, тож у точці екстремуму $J'(f_0)=0$ на $\vec E_0$ — *[[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat|теорема 23]]*.
> 2. Для $\delta f\in\vec E_0$ маємо $\delta f(a)=\delta f(b)=0$, тож дужка в (III, 11; 13) зникає — *[[#^thm-by-parts|теорема 39]]*.
> 3. Отже $\int\langle\Phi,\delta f\rangle=0$ для всіх $\delta f\in\vec E_0$, де $\Phi=\partial_2L-\frac d{dx}\partial_3L$ (III, 11; 17) неперервна. За лемою Хаара $\Phi\equiv0$ — *[[#^lem-haar|лема Хаара]]*.

> [!thm] Лема Хаара · с. 379 · *Fundamental lemma of the calculus of variations (Haar / du Bois-Reymond)*
> Якщо $\Phi:[a,b]\to\vec F'$ неперервна і $\int_a^b\langle\Phi(x),\eta(x)\rangle dx=0$ (III, 11; 18) для кожної $\eta\in C^1([a,b];\vec F)$ з $\eta(a)=\eta(b)=0$, то $\Phi\equiv0$.
>
> *Спирається на:* [[Continuous map|неперервність Φ]] (лише в точці $x_0$)

^lem-haar

> [!proof]- Доведення (с. 379–380)
> 1. Нехай $\Phi(x_0)\ne0$. Можна вважати $x_0\in]a,b[$: якби $\Phi=0$ на $]a,b[$, то за неперервністю й на $[a,b]$.
> 2. Ненульова форма $\Phi(x_0)$ має $e\in\vec F$ з $\langle\Phi(x_0),e\rangle>0$ (замінимо $e$ на $-e$ за потреби).
> 3. За неперервністю $\langle\Phi(x),e\rangle>0$ на $[x_0-\alpha,x_0+\alpha]\subset[a,b]$.
> 4. Шапочка $\varphi=(\alpha^2-(x-x_0)^2)^2$ на інтервалі й 0 поза ним (III, 11; 19) — класу $C^1$. Беремо $\eta=e\varphi$.
> 5. $\langle\Phi,\eta\rangle=\varphi\langle\Phi,e\rangle$ неперервна, $>0$ на інтервалі і $=0$ поза ним. Інтеграл $>0$ — суперечність.

![[an.03.11-haar-bump.svg]]

**Контрприклад на умову неперервності.** $\Phi$, що дорівнює 1 в одній точці й 0 деінде, дає $\int\Phi\eta=0$ для всіх $\eta$, хоча $\Phi\not\equiv0$. Тому сучасна форма (mathlib, `[!lean]` нижче) стверджує $\Phi=0$ **майже скрізь** для локально інтегровних $\Phi$. Тест `test_haar_lemma_needs_continuity`.

> [!thm] Наслідок · с. 380–381 · *Restriction to a subinterval*
> Стаціонарна для $J$ на $[a,b]$ функція $f_0$ стаціонарна і для $J_1=\int_{a_1}^{b_1}L$ на будь-якому $[a_1,b_1]\subset[a,b]$ (з кінцями $f_0(a_1)$, $f_0(b_1)$) (III, 11; 19₂). Причина: рівняння Ейлера не знає про кінці.
>
> *Спирається на:* [[#^thm-euler|теорема 40]]

^cor-subinterval

> [!gap] Чому «очевидний» шлях не працює
> Шварц зауважує, що навіть для **абсолютного** мінімуму це не тривіально. Природна спроба: продовжити довільне $f$ на $[a_1,b_1]$ функцією $f_0$ поза ним. Але отримана $\tilde f$ має злам у $a_1,b_1$ і не належить $C^1$. Тому $J(\tilde f)\ge J(f_0)$ використати не можна без апроксимації гладкими функціями й граничного переходу.

^gap-subinterval

**Зауваження 1°–4° (с. 381–383)** — суть варіаційного числення:
1. Мінімум може не існувати: $\Omega_0$ відкрита й некомпактна.
2. Навіть якщо мінімізатор існує, ми не знаємо, чи він $C^2$. Його гладкість доводять окремо (регулярність — «у більшості випадків» $C^1$-екстремаль автоматично $C^2$).
3. Крайова задача $f(a)=\alpha$, $f(b)=\beta$ для рівняння 2-го порядку **не є** задачею Коші: ні існування, ні єдиність не гарантовані.
4. Перша варіація не відрізняє max, min і сідло.

![[an.03.11-variation-curve.svg]]

Для $F=\mathbb R^m$ рівняння Ейлера — система $m$ рівнянь $\frac{\partial L}{\partial y_i}-\frac{d}{dx}\frac{\partial L}{\partial y_i'}=0$ (III, 11; 20). Розгорнуто:
$$\frac{\partial L}{\partial y_i}-\frac{\partial^2L}{\partial y_i'\partial x}-\sum_j\frac{\partial^2L}{\partial y_i'\partial y_j}y_j'-\sum_j\frac{\partial^2L}{\partial y_i'\partial y_j'}y_j''=0.\tag{III, 11; 21}$$
Це система 2-го порядку з $2m$ сталими.

> [!thm] Перші інтеграли · с. 383 · *First integrals*
> 1. $L$ не залежить від $y$ ⇒ $\partial L/\partial y'=c$ (III, 11; 21₃) — «імпульс» зберігається.
> 2. $L$ не залежить від $x$ ⇒ $L-\sum_j\frac{\partial L}{\partial y_j'}y_j'=c$ (III, 11; 21₇), при $m=1$: $L-y'\partial L/\partial y'=c$ (III, 11; 22) — тотожність Бельтрамі, «енергія» зберігається.
>
> *Спирається на:* [[#^thm-euler|теорема 40]]

^thm-first-integrals

Для 2: множимо $i$-те рівняння (III, 11; 21₄) на $y_i'$ і сумуємо. Виходить $\frac{d}{dx}(L-\sum y_j'\partial L/\partial y_j')=0$ (III, 11; 21₆). Множення на $y'$ додає сторонній розв'язок $y=$const. Це нетеровські закони збереження: трансляційна симетрія за $y$ дає імпульс, за $x$ — енергію.

### Брахістохрона (с. 384–389)

> [!example] Брахістохрона — циклоїда · с. 384–385
> $L=\frac{\sqrt{1+x'^2}}{\sqrt{2g(z-a)}}$ не залежить від $x$, тож за першим інтегралом
> $$\frac{x'}{\sqrt{1+x'^2}}\cdot\frac1{\sqrt{2g(z-a)}}=\frac{\pm1}{\sqrt{4gc}}\tag{III, 11; 23}$$
> (стала 0 дає вертикальний відрізок). Звідси $x'^2\big(1-\frac{z-a}{2c}\big)=\frac{z-a}{2c}$ (III, 11; 24). Заміна $z=a+c(1-\cos u)$ (III, 11; 25) дає $dx/du=\pm c(1-\cos u)$ (III, 11; 26), отже
> $$z=a+c(1-\cos u),\qquad x=c(u-\sin u)+\text{const}.\tag{III, 11; 27}$$
> **Брахістохрона — циклоїда з точкою звороту у $A$ і вертикальною дотичною.** Сталу $c$ підбирає гомотетія: промінь $AB$ перетинає першу арку $\Gamma_1$ у точці $C$, коефіцієнт — $|AB|/|AC|$ (рис. 10).
>
> *Спирається на:* [[#^thm-first-integrals|перший інтеграл]]

^ex-brachistochrone

![[an.03.11-brachistochrone-race.webp]]

![[an.03.11-cycloid-family.svg]]

Шварц пише, що «в цьому прикладі зосереджені майже всі труднощі варіаційного числення», і розбирає їх.
1. **Плоскість кривої.** Для просторової кривої (III, 11; 28) два з трьох рівнянь Ейлера дають $\lambda x'+\mu y'=0$ (III, 11; 29), тобто криву у вертикальній площині. Те саме видно і без рівнянь: проєкція кривої на площину $xz$ дає строго менший час, якщо $y\not\equiv$const.
2. **Хибне припущення $x=f(z)$.** Для пологого $B$ точка $C$ лежить на висхідній частині арки, і розв'язок — не графік над $z$. Параметричний підхід дає два рівняння (III, 11; 30), які **залежні**: $L$ однорідна першого степеня по $(x',z')$, тож за тотожністю Ейлера $x'X+z'Z\equiv0$. Фізично це означає, що важлива крива, а не параметризація. Обравши параметром довжину дуги екстремалі, отримуємо (III, 11; 31), тобто знову циклоїди. Хибне припущення не зіпсувало відповідь: заміна (III, 11; 25) «відновила» розв'язки.
3. **Існування.** Якщо жодна циклоїда через $B$ не є графіком $x(z)$, то в класі графіків мінімуму немає: є лише точна нижня грань $>0$.
4. **Єдиність** не гарантована: 0, скінченна кількість або нескінченно багато розв'язків (горизонтальне $AB$).
5. **Теорема 40 формально не застосовна**: $L$ має особливість при $z=a$, тобто на кінці інтервалу!
6. Екстремаль для будь-яких $[a_1,b_1]$, але з **тим самим** $a$ у $\sqrt{2g(z-a)}$. Тобто вона мінімізує час для намистинки, що стартує з $A_1$ зі швидкістю $\sqrt{2g(a_1-a)}$.

> [!verify] с. 384, (III, 11; 23)–(III, 11; 26)
> Перевірте: з (III, 11; 23) $\frac{x'^2}{1+x'^2}=\frac{2g(z-a)}{4gc}=\frac{z-a}{2c}$, звідки (III, 11; 24). Далі $\frac{dx}{dz}=\pm\sqrt{\frac{z-a}{2c-(z-a)}}=\pm\sqrt{\frac{1-\cos u}{1+\cos u}}$, і $\frac{dx}{du}=\frac{dx}{dz}\cdot c\sin u=\pm2c\sin^2\frac u2$. Lean `cycloid_euler` перевіряє (III, 11; 24) на циклоїді.

^verify-p384-cycloid

### Геодезичні (с. 389–393)

> [!def] Геодезична · с. 389 · *geodesic*
> Крива $\mathscr C$ класу $C^1$ на многовиді $V\subset E_N$ (евклідовому) — **геодезична** між $A$ і $B$, якщо довжина дуги $AB$ мінімальна або хоча б стаціонарна серед $C^1$-кривих на $V$, що з'єднують $A$ і $B$. За наслідком теореми 40 вона геодезична між будь-якими двома своїми точками. У карті $u\mapsto M(u)$: $ds^2=\sum g_{ij}(u)du_idu_j$, $g_{ij}=\big(\frac{\partial M}{\partial u_i}\big|\frac{\partial M}{\partial u_j}\big)$ (III, 11; 34–35), і рівняння Ейлера — (III, 11; 36).
>
> *Спирається на:* [[an.03.09 Differentiable manifolds#^def-chart|карта]] · [[#^thm-euler|теорема 40]] · [[#^cor-subinterval|наслідок]]

^def-geodesic

Максимуму довжини немає (sup $=+\infty$), тому «стаціонарна» — правильне слово. Для поверхні в $\mathbb R^3$ $ds^2=E\,du^2+2F\,du\,dv+G\,dv^2$ (III, 11; 37), і для $v=v(u)$ рівняння Ейлера — (III, 11; 38).

> [!example] Геодезичних може не бути · с. 390–391
> $V=\{x^2+y^2>1\}\subset\mathbb R^2$, $A=(2,0)$, $B=(-2,0)$. Геодезичні $V$ — прямі, а пряма $AB$ проходить крізь виколотий круг. Отже геодезичної немає. У замиканні $\bar V$ мінімум довжини досягається, і таких шляхів два: дотичний відрізок, дуга кола, дотичний відрізок. Але $\bar V$ — не многовид, і дуга рівнянню Ейлера не задовольняє.

^ex-obstacle

![[an.03.11-obstacle.svg]]

Шварц згадує без доведення, що на **компактному або повному** многовиді будь-які дві точки з'єднує геодезична, яка реалізує абсолютний мінімум (теорема Гопфа — Рінова), а решта геодезичних дають відносні мінімуми.

**Циліндр** (III, 11; 39–40). Розгортка $H(u,v)=(a\cos\frac ua,a\sin\frac ua,v)$ зберігає $ds^2=du^2+dv^2$. Тож геодезичні — образи прямих, тобто гвинтові лінії, і з $A$ в $B$ їх зліченна кількість (образи $A_0B_n$). Мінімальна одна (або дві симетричні). Геодезичні з $A$ в $A$ мають довжини $2\pi a|n|$, де $n$ — число обертів, топологічний інваріант. Кожна з них — абсолютний мінімум у своєму **гомотопічному класі**.

![[an.03.11-cylinder-geodesics.svg]]

> [!thm] Теорема Клеро · с. 392 · *Clairaut's relation*
> На поверхні обертання $Z=F(r)$, $ds^2=dr^2+r^2d\varphi^2+F'^2dr^2$ (III, 11; 41), $L$ не залежить від $\varphi$, і перший інтеграл дає
> $$\frac{r^2\varphi'}{\sqrt{1+F'^2+r^2\varphi'^2}}=k,\qquad r^2\frac{d\varphi}{ds}=k,\qquad r\cos\Phi=k,\tag{III, 11; 43, 45}$$
> де $\Phi$ — кут між геодезичною і паралеллю. Розв'язок — у квадратурах (III, 11; 44).
>
> *Спирається на:* [[#^thm-first-integrals|перший інтеграл 1]]

^thm-clairaut

Механічний сенс: точка, що рухається по геодезичній з одиничною швидкістю, має прискорення вздовж головної нормалі, тобто нормально до поверхні (нижче, (III, 11; 65)). Воно перетинає вісь $Oz$, тож момент швидкості відносно осі стала. Наслідок: геодезична не опускається нижче паралелі $r=|k|$.

![[an.03.11-clairaut.svg]]

### Ізопериметричні задачі (с. 393–394)

> [!thm] Теорема 41 · с. 393 · *Isoperimetric problems*
> $K_i(f)=\int_a^bM_i(x,f,f')dx$ (III, 11; 46), $M_i$ — як $L$, $K_i'(f_0)$ незалежні, $K_i(f_0)=k_i$. Якщо $f_0$ — екстремум $J$ на $\{f\in\Omega_0:K_i(f)=k_i\}$, то існують $\lambda_i\in\mathbb R$ з
> $$\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}=\sum_i\lambda_i\Big(\frac{\partial M_i}{\partial y}-\frac{d}{dx}\frac{\partial M_i}{\partial y'}\Big).\tag{III, 11; 47}$$
>
> *Спирається на:* [[an.03.10 Constrained extrema#^thm-lagrange|теорема 34]] · [[#^thm-euler|теорема 40]]

^thm-isoperimetric

> [!verify] с. 393, «необхідно і достатньо»
> У скані теорема 41 сформульована як «необходимо и достаточно». Достатність тут хибна: як і в теоремі 34, це лише необхідна умова (наприклад, екстремаль може бути сідлом). Найімовірніше, це огріх формулювання. Перевірте за оригіналом.

^verify-p393-iff

Загальний розв'язок залежить від $2n+m$ сталих: $2n$ від рівнянь і $m$ множників. Вони визначаються з $2n$ крайових умов і $m$ умов $K_i=k_i$.

> [!example] Задача Дідони · с. 393–394
> Серед кривих довжини $l$ з кінцями $A,B$ максимізуємо площу $S=\int y\,dx$ (III, 11; 49) при $l=\int\sqrt{1+y'^2}dx$ (III, 11; 48). Рівняння (III, 11; 47):
> $$-\lambda\frac{d}{dx}\frac{y'}{\sqrt{1+y'^2}}=1\iff-\frac{\lambda y''}{(1+y'^2)^{3/2}}=1,\tag{III, 11; 50}$$
> тобто кривина стала, і крива — дуга кола. При $A=B$ отримуємо **ізопериметричну нерівність**:
> $$S\le\frac{l^2}{4\pi},\qquad l\ge2\sqrt{\pi S},\tag{III, 11; 51–52}$$
> рівність — лише для кола. Шварц прямо застерігає, що це не строге доведення: існування максимуму не встановлено, і при $l>\frac\pi2|AB|$ дуга не є графіком.
>
> *Спирається на:* [[#^thm-isoperimetric|теорема 41]]

^ex-dido

![[an.03.11-isoperimetric.svg]]

### Заміна змінних і геодезична кривина (с. 394–400)

> [!thm] Теорема 42 · с. 395 · *Superposition operator is differentiable*
> $h:[a,b]\times F_1\to F$ класу $C^2$. Відображення $f_1\mapsto f$, $f(x)=h(x,f_1(x))$ (III, 11; 53), простору $C^1([a,b];F_1)$ в $C^1([a,b];F)$ диференційовне, і
> $$\delta f(x)=\partial_2h(x,f_1(x))\cdot\delta f_1(x).\tag{III, 11; 54}$$
> Узагальнення: $h\in C^{m+k}$ ⇒ $f_1\mapsto f$ класу $C^k$ з $C^m$ у $C^m$.
>
> *Спирається на:* [[an.03.04 Chain rule#^cor-c1|наслідок 5 теореми 11]] · [[an.03.04 Chain rule#^thm-bilinear-comp|теорема 12]] · [[#^gap-uniform-continuity|посилена теорема 31 гл. II]]

^thm-superposition

> [!gap] Втрата похідної
> Для $C^1$-диференційовності оператора $f_1\mapsto h(\cdot,f_1)$ у $C^1$ потрібно $h\in C^2$, на одну похідну більше. Це типово для операторів суперпозиції (Немицького): у $C^m$ потрібна $C^{m+1}$-гладкість $h$. У просторах $L^p$ ситуація ще гірша — там оператор Немицького диференційовний лише для лінійних по $y$ функцій $h$.

^gap-nemytskii

**Застосування до геодезичних (с. 396–399).** Для кривої $w\mapsto M(w)$ довжина $l=\int\sqrt{\sum x_i'^2}dw$ (III, 11; 58), і за теоремою 39 $\delta l=-\int\big(\frac{d\vec t}{dw}\big|\delta\vec M\big)dw$ (III, 11; 60). Формула Френе $\frac{d\vec t}{ds}=\frac{\vec n}R$ (III, 11; 61) ($\vec n$ — головна нормаль, $R$ — радіус кривини, площина $(\vec t,\vec n)$ — стичну) дає
$$\delta l=-\int\Big(\frac{\vec n}R\Big|\delta\vec M\Big)ds.\tag{III, 11; 62}$$
На многовиді $\delta\vec M=\sum_j\frac{\partial\vec M}{\partial u_j}\delta u_j$ (III, 11; 63) за теоремою 42, з довільними $\delta u_j$. Тоді лема Хаара дає

> [!thm] Рівняння геодезичних · с. 398 · *Geodesic equation*
> Геодезична класу $C^2$ на $V$ характеризується рівняннями
> $$\Big(\vec n\Big|\frac{\partial\vec M}{\partial u_j}\Big)=0,\qquad j=1,\dots,n,\tag{III, 11; 65}$$
> тобто **головна нормаль геодезичної нормальна до многовиду** (стична площина перпендикулярна до $V$). Еквівалентно, геодезична кривина $1/R_\gamma=\sin\gamma/R$ дорівнює нулю. Тут $R_\gamma$ — радіус кривини проєкції кривої на дотичну площину, і загалом $\delta l=-\int(\vec n_\gamma/R_\gamma|\delta\vec M)ds$ (III, 11; 66).
>
> *Спирається на:* [[#^thm-superposition|теорема 42]] · [[#^lem-haar|лема Хаара]] · [[an.03.09 Differentiable manifolds#^thm-tangent|дотичний простір]]

^thm-geodesic-eq

Задача Дідони на поверхні (с. 399–400): максимізуємо площу $\delta S=\int\pm(\vec n_\gamma|\delta\vec M)ds$ (III, 11; 67) при сталій довжині. Множник Лагранжа дає $\pm1-\lambda/R_\gamma=0$ (III, 11; 71). Відповідь: **крива сталої геодезичної кривини**.

> [!verify] с. 399, знак у (III, 11; 68)
> З (III, 11; 66) $\delta l=-\int(\vec n_\gamma/R_\gamma|\delta\vec M)ds$, тому $\delta S-\lambda\delta l=\int(\pm1+\lambda/R_\gamma)(\vec n_\gamma|\delta\vec M)ds$. У скані — «$\pm1-\lambda/R_\gamma$». На висновок (стала $R_\gamma$) знак не впливає: $\lambda$ — довільна стала.

^verify-p399-sign

### Змінні кінці, трансверсальність (с. 400–406)

> [!thm] Теорема 43 і наслідок 1 · с. 400–404 · *Variable endpoints*
> Нехай кінці $a,b$ змінюються в компактному відрізку $\mathbb R_1$. Тоді $J(f,a,b)$ неперервно диференційовна на $\Omega\times\mathbb R_1\times\mathbb R_1$, і з $\alpha=f(a)$, $\beta=f(b)$
> $$\delta J=\int_a^b\Big[\frac{\partial L}{\partial y}-\frac d{dx}\frac{\partial L}{\partial y'}\Big]\cdot\delta f\,dx+\Big[\frac{\partial L}{\partial y'}\cdot(\delta\beta-f_0'(b)\delta b)+L\,\delta b\Big]_{x=b}-\Big[\frac{\partial L}{\partial y'}\cdot(\delta\alpha-f_0'(a)\delta a)+L\,\delta a\Big]_{x=a}.\tag{III, 11; 84}$$
>
> *Спирається на:* [[#^thm-by-parts|теорема 39]] · [[an.03.05 Mean value inequality#^thm-c1-partials|теорема 15]] · [[#^thm-evaluation|теорема 44]]

^thm-variable-ends

Перехід від $\delta f(b)$ до $\delta\beta$ дає

> [!thm] Теорема 44 · с. 402 · *Evaluation map is $C^1$*
> $\xi(f,x)=f(x)$ — $C^1$-відображення $C^1(\mathbb R_1;F)\times\mathbb R_1\to F$ з $\xi'(f_0,x_0)(\delta f,\delta x)=\delta f(x_0)+f_0'(x_0)\delta x$ (III, 11; 78). Звідси $\delta f(b)=\delta\beta-f_0'(b)\delta b$.
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv|теорема 8₂]] · [[an.03.05 Mean value inequality#^thm-mvt|теорема 13]] · [[an.03.05 Mean value inequality#^thm-c1-partials|теорема 15]]

^thm-evaluation

Зауважимо: відображення обчислення $(f,x)\mapsto f(x)$ на $C^0\times\mathbb R$ **не** диференційовне по $x$. Тому потрібна саме норма $C^1$ — ще один аргумент на її користь.

> [!thm] Наслідок 2 (умови трансверсальності) · с. 404 · *Transversality conditions*
> Якщо $a,b,\alpha,\beta$ — задані функції параметра $t\in T$ і $(f_0,t_0)$ дає екстремум $J(f,a(t),b(t))$ при $f(a(t))=\alpha(t)$, $f(b(t))=\beta(t)$, то:
> - $f_0$ — екстремаль (рівняння Ейлера);
> - в $t_0$ обидві квадратні дужки (III, 11; 84) зникають для диференціалів $\delta a,\delta b,\delta\alpha,\delta\beta$ при довільному $\delta t$ (**умови трансверсальності**).
>
> *Спирається на:* [[#^thm-variable-ends|теорема 43]] · [[#^thm-euler|теорема 40]]

^cor-transversality

Шварц прямо називає доведення «побіжним нестрогим міркуванням». Залежність $f$ від $t$ через в'язі він обробляє, оголосивши $t$ незалежною змінною.

> [!thm] Варіація довжини геодезичної · с. 405–406 · *First variation of length*
> Для сім'ї кривих $\mathscr C_t$ на $V$
> $$\delta l=-\int\Big(\frac{\vec n_\gamma}{R_\gamma}\Big|\delta\vec M\Big)ds+(\vec t(B)|\delta\vec B)-(\vec t(A)|\delta\vec A),\tag{III, 11; 86}$$
> і якщо $\mathscr C_{t_0}$ — геодезична, то
> $$\delta l=(\vec t(B)|\delta\vec B)-(\vec t(A)|\delta\vec A),\tag{III, 11; 87}$$
> як для відрізка прямої в евклідовому просторі. Отже **найкоротша крива між підмноговидами $\mathscr A$ і $\mathscr B$ — геодезична, нормальна до $\mathscr A$ в $A$ і до $\mathscr B$ у $B$**.
>
> *Спирається на:* [[#^cor-transversality|наслідок 2]] · [[#^thm-geodesic-eq|рівняння геодезичних]]

^thm-length-variation

![[an.03.11-transversality.svg]]

### Канонічні рівняння Гамільтона (с. 406–410)

> [!thm] Теорема 45 · с. 407 · *Hamilton's canonical equations*
> $F=\mathbb R^m$. Заміна $(x,y_i,z_i=y_i')\mapsto(x,q_i,p_i)$ з $q_i=y_i$, $p_i=\partial L/\partial z_i$ (III, 11; 89), за умови, що вона оборотна (з неї $z_i$ виражається через $x,q,p$). Функція Гамільтона $H(x,q,p)=\sum p_iz_i-L$ (III, 11; 90). Тоді рівняння Ейлера рівносильні
> $$q_i'=\frac{\partial H}{\partial p_i},\qquad p_i'=-\frac{\partial H}{\partial q_i}.\tag{III, 11; 93}$$
> Безкоординатно (III, 11; 94–95): $p\in\vec F'$ — **спряжений імпульс**, $H(x,q,p)=\langle p,z\rangle-L$.
>
> *Спирається на:* [[#^thm-euler|теорема 40]] · [[an.03.08 Implicit function theorem#^thm-inverse-function|теорема 29 (оборотність заміни)]]

^thm-hamilton

> [!proof]- Доведення (с. 407)
> 1. $dH=\sum(p_idz_i+z_idp_i)-\frac{\partial L}{\partial x}dx-\sum\frac{\partial L}{\partial y_i}dy_i-\sum\frac{\partial L}{\partial z_i}dz_i$ — *правило диференціювання*.
> 2. Члени з $dz_i$ скорочуються, бо $p_i=\partial L/\partial z_i$: $dH=\sum z_idp_i-\sum\frac{\partial L}{\partial y_i}dq_i-\frac{\partial L}{\partial x}dx$ (III, 11; 91). Формула правильна в обох системах змінних — *інваріантність диференціала*.
> 3. Звідси $\frac{\partial H}{\partial p_i}=z_i$, $\frac{\partial H}{\partial q_i}=-\frac{\partial L}{\partial y_i}$, $\frac{\partial H}{\partial x}=-\frac{\partial L}{\partial x}$ (III, 11; 92).
> 4. Рівняння Ейлера $\frac{d}{dx}\frac{\partial L}{\partial z_i}=\frac{\partial L}{\partial y_i}$ стає $p_i'=-\partial H/\partial q_i$, а $y_i'=z_i$ — це $q_i'=\partial H/\partial p_i$.

> [!gap] Що таке «оборотна заміна»
> Шварц просто припускає, що (III, 11; 89) розв'язне щодо $z$. За теоремою 29 локально це так, якщо $\det\big(\frac{\partial^2L}{\partial z_i\partial z_j}\big)\ne0$ (**умова Лежандра / регулярність лагранжиана**). Глобально — якщо $L$ строго опукла по $z$. Тоді $H$ — **перетворення Лежандра** $L$ по $z$. Для $L=\sqrt{1+z^2}$ (довжина) $\partial^2L/\partial z^2>0$, але $p=z/\sqrt{1+z^2}\in(-1,1)$, тож $H$ визначена лише на $|p|<1$. Для однорідної першого степеня $L$ (параметричні задачі, як брахістохрона в (III, 11; 30)) гессіан вироджений, і перетворення Лежандра немає.

^gap-legendre

Якщо $L$ не залежить від $x$, то $H$ — перший інтеграл: $dH/dx=\sum\frac{\partial H}{\partial q_i}q_i'+\sum\frac{\partial H}{\partial p_i}p_i'=0$ (III, 11; 96). Це те саме, що (III, 11; 21₇).

**Механіка (с. 409–410).** Голономна система з потенціальними силами: $L=T-U$, де $T$ — квадратична форма від $q'$. **Принцип найменшої (стаціонарної) дії**: справжня траєкторія робить $\int_{t_1}^{t_2}(T-U)dt$ (III, 11; 97) стаціонарним. Рівняння Ейлера — рівняння Лагранжа $\frac{\partial T}{\partial q_i}-\frac{d}{dt}\frac{\partial T}{\partial q_i'}=\frac{\partial U}{\partial q_i}$ (III, 11; 98). Тотожність Ейлера $\sum q_i'\frac{\partial T}{\partial q_i'}=2T$ (III, 11; 101) дає
$$H=2T-(T-U)=T+U,\tag{III, 11; 102}$$
тобто **енергію**, і вона зберігається.

![[an.03.11-hamilton-phase.svg]]

### Кратні інтеграли (с. 410–415)

> [!thm] Теорема 46 · с. 412 · *Euler equation for multiple integrals*
> $J(f)=\int_{\mathcal O}L(x_1,\dots,x_n,f,p_1,\dots,p_n)\,dx$, $p_i=\partial f/\partial x_i$ (III, 11; 104). $J\in C^1$ і $\delta J=\int(\partial_zL\cdot\delta f+\sum\partial_{p_i}L\cdot\partial_i\delta f)dx$ (III, 11; 105). Для $L,f_0\in C^2$ і $\delta f=0$ на межі $\Gamma$:
> $$\frac{\partial L}{\partial z}-\sum_{i=1}^n\frac{d}{dx_i}\frac{\partial L}{\partial p_i}=0.\tag{III, 11; 107}$$
>
> *Спирається на:* [[#^thm-first-variation|теорема 38 (те саме міркування)]] · [[#^lem-haar|лема Хаара (багатовимірна)]] · формула Остроградського (VI, 7; 53) — *посилання вперед*

^thm-multiple

Єдине нове місце в доведенні — інтегрування частинами. Воно потребує формули Остроградського — Гаусса (гл. VI): $\int\sum\frac{d}{dx_i}(\partial_{p_i}L\cdot\delta f)dx=\int_\Gamma\sum\partial_{p_i}L\cdot\delta f\cos\alpha_i\,dS=0$ (III, 11; 107₃–107₄).

> [!example] Мінімальні поверхні і задача Плато · с. 410–414
> Площа графіка $S=\iint\sqrt{1+p^2+q^2}\,dxdy$ (III, 11; 103). Рівняння Ейлера:
> $$(r+t)(1+p^2+q^2)-(rp^2+2spq+tq^2)=0,\tag{III, 11; 110}$$
> де $r,s,t$ — другі похідні. Це **нульова середня кривина**: головні радіуси кривини протилежні. Задача Плато (мінімальна поверхня з заданим контуром) розв'язана Дугласом; Шварц її не розбирає.

^ex-minimal

> [!verify] с. 413, «$R_1+R_2=0$»
> У скані: рівняння (III, 11; 110) еквівалентне «$R_1+R_2=0$». Середня кривина — це $\frac12(\frac1{R_1}+\frac1{R_2})$, і її нуль означає $\frac1{R_1}+\frac1{R_2}=0$, тобто $R_1=-R_2$. Наступне речення Шварца («головні радіуси мають протилежні значення») це й каже. Для ненульових радіусів $R_1+R_2=0\iff\frac1{R_1}+\frac1{R_2}=0$, тож формула правильна, хоч і нестандартна.

^verify-p413-mean

![[an.03.11-minimal-surfaces.svg]]

> [!example] Принцип Діріхле · с. 414–415
> Мінімум інтеграла Діріхле $\int\sum p_i^2\,dx$ (III, 11; 111) при заданих значеннях на $\Gamma$ задовольняє $\sum\partial p_i/\partial x_i=0$ (III, 11; 112), тобто рівняння Лапласа $\Delta f=0$ (III, 11; 113). $f$ — **гармонічна**, і це **задача Діріхле**. Ріман у XIX ст. розв'язував її саме так, але з помилками: існування мінімуму не гарантоване (зауваження 1°), і навіть якщо мінімум є, він не обов'язково $C^2$ (зауваження 2°). Ріман спирався на «компактність» одиничної кулі банахового простору, а вона хибна (теорема 45₂ гл. II).
>
> *Спирається на:* [[#^thm-multiple|теорема 46]] · [[an.02.11 Complete metric spaces#^thm-riesz|теорема 45₂ гл. II (Рісс)]]

^ex-dirichlet

![[an.03.11-dirichlet.svg]]

> [!gap] Як рятують принцип Діріхле
> Сучасний шлях (Гільберт, Соболєв) — **прямий метод**:
> 1. Розширити простір до $H^1_0$, тобто поповнити $C^1$ за нормою $\|\nabla f\|_{L^2}$, щоб він став повним гільбертовим.
> 2. Обмежена мінімізуюча послідовність має **слабко** збіжну підпослідовність. Компактності тут немає, але є слабка компактність куль у рефлексивних просторах.
> 3. Функціонал Діріхле опуклий і неперервний, отже слабко напівнеперервний знизу, і границя — мінімізатор.
> 4. Гладкість мінімізатора доводить окрема **теорія регулярності** (лема Вейля).
>
> Саме це Шварц має на увазі під «потужними методами, теорією гільбертових просторів» (с. 389). У ML на тому ж стоїть Deep Ritz.

^gap-direct-method

## Приклади й контрприклади

| Твердження | Умова | Що буде без неї |
|---|---|---|
| лема Хаара | $\Phi$ неперервна | $\Phi=\mathbf 1_{\{x_0\}}$: усі інтеграли нуль, $\Phi\ne0$ (лише м.с.) |
| теорема 40 | $L\in C^2$ на замкненому $[a,b]$ | брахістохрона: $L$ сингулярна при $z=a$ — теорема формально не застосовна |
| теорема 40 | $\Omega_0$ відкрита в $E_0$ (многовид без краю) | перешкода $x^2+y^2\ge1$: мінімум на краю, дуга кола не екстремаль |
| існування мінімуму | компактність / повнота | брахістохрона в класі графіків $x(z)$; катеноїд при $h/R>0.663$ |
| екстремаль — мінімум | друга варіація $>0$ | $L=y^2-y'^2$: екстремаль $\sin x/\sin1$ — максимум уздовж $\sin2\pi x$ |
| єдиність | — | циліндр: зліченно багато геодезичних з $A$ в $B$; катеноїд: дві екстремалі |
| теорема 45 | гессіан $\partial^2L/\partial z^2$ невироджений | $L$ однорідна 1-го степеня (параметрична довжина): $H\equiv0$, Лежандра немає |

## Застосування

### ML/DL

> [!ml] Adjoint-метод, Neural ODE, оптимальне керування
> Градієнт втрат за параметрами Neural ODE обчислюють через **спряжений стан** $a(t)=\partial\mathcal L/\partial z(t)$, що задовольняє $a'=-a\,\partial f/\partial z$. Це рівняння Гамільтона (теорема 45) для гамільтоніана $H=a\cdot f(z,\theta)$, тобто принцип максимуму Понтрягіна. Умови трансверсальності (наслідок 2) дають крайову умову $a(T)=\partial\mathcal L/\partial z(T)$. Backprop — дискретна версія цього.

> [!ml] Hamiltonian / Lagrangian Neural Networks, симплектичні інтегратори
> HNN вчать скаляр $H_\theta(q,p)$ і інтегрують (III, 11; 93), LNN — $L_\theta(q,q')$ і рівняння Ейлера — Лагранжа. Закони збереження (перші інтеграли, (III, 11; 96)) тоді виконуються за побудовою, і довгі прогнози не «накачують» енергію (рисунок фазового портрета). Симплектичні інтегратори (leapfrog, Verlet) у HMC-семплюванні — та сама ідея: HMC працює, бо гамільтонів потік зберігає $H$ і об'єм.

> [!ml] Deep Ritz, варіаційні PINN, FEM
> Замість розв'язування $\Delta u=f$ мінімізують енергію $\int(\frac12|\nabla u|^2-fu)$ на нейромережах $u_\theta$ (Deep Ritz) або на скінченних елементах. Це прямий метод Рітца з задачі 3, і його обґрунтування — [[#^gap-direct-method|прямий метод]]. Застереження Шварца про існування мінімуму тут цілком практичні. Без коерцитивності чи з неправильним простором навчання «сходиться» до нісенітниці.

> [!ml] Оптимальний транспорт і геодезичні
> Формула Бенаму — Бреньє: $W_2^2(\mu_0,\mu_1)=\min\int_0^1\int|v|^2\rho\,dx\,dt$ при рівнянні неперервності. Це варіаційна задача, а оптимальні шляхи — геодезичні у просторі мір. Flow matching і rectified flows вчать саме прямолінійні (геодезичні) поля. Відстані на многовидах і мешах (heat method) обчислюють, розв'язуючи рівняння геодезичних.

### Фізика, інженерія, зображення

> [!ml] Принципи найменшої дії
> Класична механіка ($L=T-U$), оптика (принцип Ферма: час — це $J$ з $L=n(x,y)\sqrt{1+y'^2}$, звідси закон Снелліуса з трансверсальності на межі середовищ), загальна відносність (геодезичні метрики простору-часу), теорія поля (теорема 46: рівняння поля — Ейлер для густини лагранжиана). Теорема Нетер узагальнює перші інтеграли (III, 11; 21₃, 21₇).

> [!ml] Обробка зображень і графіка
> Повна варіація (Rudin — Osher — Fatemi): $\min\int|\nabla u|+\frac\lambda2\int(u-f)^2$, і рівняння Ейлера $-\operatorname{div}\frac{\nabla u}{|\nabla u|}+\lambda(u-f)=0$ — це теорема 46. Активні контури (snakes) й геодезичні активні контури — варіаційні задачі для кривих. Мінімальні поверхні й рівняння (III, 11; 110) — в архітектурі мембран і в обчислювальній геометрії.

> [!ml] Робототехніка: оптимізація траєкторій
> CHOMP, TrajOpt і iLQR мінімізують функціонал гладкості $\int|\ddot q|^2$ плюс штраф за перешкоди. Перешкоди дають задачі з краєм, як у прикладі с. 390, і там рівняння Ейлера на межі не діють — потрібні умови ККТ або штрафи.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| варіаційне числення | calculus of variations | вариационное исчисление | calcul des variations |
| функціонал | functional | функционал | fonctionnelle |
| перша варіація | first variation | вариация, главная часть приращения | variation première |
| рівняння Ейлера (— Лагранжа) | Euler–Lagrange equation | уравнение Эйлера | équation d'Euler(-Lagrange) |
| екстремаль | extremal | экстремаль | extrémale |
| лема Хаара (основна лема) | fundamental lemma (du Bois-Reymond) | лемма Хаара | lemme fondamental |
| брахістохрона | brachistochrone | брахистохрона | brachistochrone |
| циклоїда | cycloid | циклоида | cycloïde |
| геодезична | geodesic | геодезическая | géodésique |
| геодезична кривина | geodesic curvature | геодезическая кривизна | courbure géodésique |
| головна нормаль, стична площина | principal normal, osculating plane | главная нормаль, соприкасающаяся плоскость | normale principale, plan osculateur |
| ізопериметрична задача | isoperimetric problem | относительный экстремум | problème isopérimétrique |
| умови трансверсальності | transversality conditions | условия трансверсальности | conditions de transversalité |
| функція Гамільтона, спряжений імпульс | Hamiltonian, conjugate momentum | функция Гамильтона, сопряжённый момент | hamiltonien, moment conjugué |
| канонічні рівняння | canonical equations | канонические уравнения Гамильтона | équations canoniques |
| мінімальна поверхня | minimal surface | минимальная поверхность | surface minimale |
| інтеграл Діріхле, гармонічна функція | Dirichlet integral, harmonic function | интеграл Дирихле, гармоническая функция | intégrale de Dirichlet, fonction harmonique |

> [!verify] Терміни
> Зі скану: «брахистохроной», «экстремалью», «лемма Хаара», «геодезической», «радиусом геодезической кривизны», «соприкасающейся», «Относительный экстремум» (заголовок с. 393 — для ізопериметричних задач), «условиям трансверсальности», «сопряженным моментом», «функцией Гамильтона», «функцией Лагранжа», «задачей Плато», «интегралом Дирихле», «гармонической функцией». «Теорема Клеро» і «тотожність Бельтрамі» Шварц не називає, це наші назви.

^verify-terms-variations

## Код і тести

- Математика (`src/mathkit/core/variations.py`):
  - функціонал і варіації: `functional`, `first_variation`, `first_variation_by_parts`, `euler_residual`, `bump`, `beltrami`;
  - метод Рітца: `ritz_minimize`;
  - брахістохрона: `cycloid`, `brachistochrone_through`, `cycloid_time`, `descent_time`;
  - геодезичні: `christoffel`, `geodesic`, `revolution_metric`, `clairaut_invariant`, `cylinder_geodesic_lengths`;
  - ізопериметрія: `polygon_area`, `isoperimetric_ratio`, `maximize_polygon_area`;
  - Гамільтон: `legendre`, `leapfrog`;
  - кратні інтеграли: `dirichlet_solve`, `dirichlet_energy`, `minimal_surface_residual`, `scherk`, `catenoid_params`, `catenoid_area`.
- Тести: `tests/theorems/test_an_03_11_variations.py` — 20 тестів.
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_variations.py`.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/CalculusOfVariations.lean`
> - лема Хаара (майже скрізь, через `ae_eq_zero_of_integral_contDiff_smul_eq_zero`): `Atlas.An0311.haar_lemma`;
> - брахістохрона (III, 11; 24) на циклоїді: `Atlas.An0311.cycloid_euler`;
> - поверхня Шерка мінімальна (III, 11; 110): `Atlas.An0311.scherk_minimal`;
> - $H=T+U$ (III, 11; 102) і тотожність Ейлера (III, 11; 101): `Atlas.An0311.hamiltonian_is_energy`, `Atlas.An0311.euler_identity_quadratic`;
> - збереження енергії осцилятора: `Atlas.An0311.oscillator_energy`.

## Вправи

**1.** Виведіть рівняння Ейлера для $L=\frac12y'^2-V(y)$ і перший інтеграл. Що це фізично?

> [!solution]-
> $\partial L/\partial y=-V'(y)$, $\partial L/\partial y'=y'$, тож рівняння Ейлера — $y''=-V'(y)$ (Ньютон) — *[[#^thm-euler|теорема 40]]*. $L$ не залежить від $x$, тому $L-y'\partial_{y'}L=-\frac12y'^2-V=c$, тобто $\frac12y'^2+V=$const — збереження енергії — *[[#^thm-first-integrals|перший інтеграл 2]]*.

**2.** Знайдіть екстремалі $J=\int_0^1(y'^2+y^2)dx$, $y(0)=0$, $y(1)=1$, і доведіть, що це мінімум.

> [!solution]-
> $y''=y$, $y=\frac{\operatorname{sh}x}{\operatorname{sh}1}$. Для $\eta\in\vec E_0$: $J(y+\eta)-J(y)=\delta J+\int(\eta'^2+\eta^2)=\int(\eta'^2+\eta^2)>0$ при $\eta\ne0$, бо $\delta J=0$ — *[[#^thm-euler|теорема 40]]*. Значення: $J=[yy']_0^1=\operatorname{cth}1$ (інтегрування частинами з $y''=y$). Тести `test_theorem40_euler_extremal`, `test_extremal_is_minimum_here`.

**3.** Покажіть, що на сфері великі кола — геодезичні, використавши (III, 11; 65).

> [!solution]-
> Велике коло радіуса $R$ має головну нормаль $\vec n$, спрямовану до центру кола, тобто до центру сфери. Отже $\vec n$ колінеарна радіусу, тобто нормалі до сфери, і $(\vec n|\partial\vec M/\partial u_j)=0$ — *[[#^thm-geodesic-eq|рівняння геодезичних]]*. Мале коло має нормаль до свого центру, не до центру сфери, і геодезична кривина $\ne0$.

**4.** Чому для $L=\sqrt{1+y'^2}$ (довжина графіка) перший інтеграл 2 дає прямі?

> [!solution]-
> $L-y'\partial_{y'}L=\sqrt{1+y'^2}-\frac{y'^2}{\sqrt{1+y'^2}}=\frac1{\sqrt{1+y'^2}}=c$, тож $y'=$const — *[[#^thm-first-integrals|перший інтеграл]]*. Те саме дає й перший інтеграл 1, бо $L$ не залежить і від $y$.

**5.** Перевірте (III, 11; 87) на площині: $l=|B-A|$, $\delta l=?$

> [!solution]-
> $\delta l=\frac{(B-A|\delta B-\delta A)}{|B-A|}=(\vec t|\delta B)-(\vec t|\delta A)$, де $\vec t=\frac{B-A}{|B-A|}$ — і в $A$, і в $B$ одна й та сама дотична — *[[#^thm-length-variation|варіація довжини]]*. Тест `test_first_variation_of_length` перевіряє формулу для дуги великого кола.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Мильна плівка між двома кільцями

Два кільця радіуса $R$ перпендикулярні до осі $x$ в $x=\pm h$. Знайдіть поверхню обертання $y=y(x)$ найменшої площі $S=2\pi\int_{-h}^hy\sqrt{1+y'^2}dx$ і дослідіть існування.

> [!solution]- Розв'язок
> 1. $L=y\sqrt{1+y'^2}$ не залежить від $x$. Перший інтеграл: $L-y'\partial_{y'}L=\frac{y}{\sqrt{1+y'^2}}=c$ — *[[#^thm-first-integrals|перший інтеграл 2]]*.
> 2. $y'=\sqrt{y^2/c^2-1}$, тож $y=c\operatorname{ch}\frac{x-x_0}c$ — ланцюгова лінія. За симетрією $x_0=0$, а катеноїд — поверхня її обертання.
> 3. Крайова умова $R=c\operatorname{ch}(h/c)$. Позначимо $t=h/c$: $\frac hR=\frac{t}{\operatorname{ch}t}$. Права частина має максимум $0.6627$ при $t\approx1.2$ (з $t\operatorname{th}t=1$). Звідси два розв'язки при $h/R<0.6627$ і жодного при $h/R>0.6627$ — *зауваження 3° с. 382*.
> 4. Площа $\pi c(2h+c\operatorname{sh}(2h/c))$. Пологий катеноїд (більше $c$) — локальний мінімум, глибокий — сідло. При $h/R>0.528$ площа пологого більша за $2\pi R^2$ (два диски — розв'язок Гольдшмідта, не гладкий).
>
> **Відповідь:** катеноїд $y=c\operatorname{ch}(x/c)$, $R=c\operatorname{ch}(h/c)$. Існує лише при $h/R\le0.6627$, а глобальний мінімум він дає лише при $h/R<0.528$. Тест `test_problem1_catenoid`.
>
> ![[an.03.11-catenoid.svg]]

### Задача 2. Геодезичні на конусі

Конус з півкутом $\alpha$ при вершині. Точки на відстанях $\rho_1,\rho_2$ від вершини з різницею азимутів $\varphi$. Знайдіть довжину найкоротшої геодезичної.

> [!solution]- Розв'язок
> 1. У координатах $(\rho,\varphi)$ ($\rho$ — відстань до вершини) $ds^2=d\rho^2+\rho^2\sin^2\alpha\,d\varphi^2$ — метрика площини в полярних координатах $(\rho,\theta)$ з $\theta=\varphi\sin\alpha$.
> 2. Отже «розгортка» $(\rho,\varphi)\mapsto(\rho\cos(\varphi\sin\alpha),\rho\sin(\varphi\sin\alpha))$ зберігає довжини, як $H$ для циліндра (III, 11; 40), і геодезичні — образи прямих.
> 3. Відрізок між $(\rho_1,0)$ і $(\rho_2,\varphi\sin\alpha)$ має довжину $\sqrt{\rho_1^2+\rho_2^2-2\rho_1\rho_2\cos(\varphi\sin\alpha)}$ за теоремою косинусів. Це правильно, якщо $\varphi\sin\alpha<\pi$; інакше найкоротший шлях іде через вершину і має довжину $\rho_1+\rho_2$.
> 4. Як і на циліндрі, є й інші геодезичні: $\varphi\to\varphi+2\pi n$.
>
> **Відповідь:** $l=\sqrt{\rho_1^2+\rho_2^2-2\rho_1\rho_2\cos(\varphi\sin\alpha)}$. Тест `test_problem2_cone_geodesic` порівнює з прямою мінімізацією довжини методом Рітца.

### Задача 3. Метод Рітца

Для $J=\int_0^1(y'^2+y^2)dx$, $y(0)=0$, $y(1)=1$ розв'яжіть дискретну задачу на сітці з $n$ відрізків (ламана, $L$ у серединах) і оцініть похибку.

> [!solution]- Розв'язок
> 1. Дискретний функціонал $J_h(y_1,\dots,y_{n-1})=h\sum_k\big[(\frac{y_{k+1}-y_k}h)^2+(\frac{y_k+y_{k+1}}2)^2\big]$ — опукла квадратична форма. Мінімум — єдиний розв'язок тридіагональної системи $\nabla J_h=0$, тобто дискретного рівняння Ейлера.
> 2. Ця схема — центральна різниця для $y''=y$ з похибкою апроксимації $O(h^2)$. Стійкість (оборотність з рівномірно обмеженою оберненою) дає похибку розв'язку $O(h^2)$.
> 3. Чисельно похибка спадає вчетверо при подвоєнні $n$, а $J_h\to\operatorname{cth}1$.
>
> **Відповідь:** $\max|y_h-\operatorname{sh}x/\operatorname{sh}1|=O(h^2)$. Тест `test_problem3_ritz_convergence`.
>
> ![[an.03.11-ritz.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p384-cycloid|брахістохрона]], [[#^verify-p393-iff|«необхідно і достатньо»]], [[#^verify-p399-sign|знак у (III, 11; 68)]], [[#^verify-p413-mean|$R_1+R_2=0$]], [[#^verify-terms-variations|терміни]].
- [ ] Наші доповнення: [[#^gap-uniform-continuity|посилена Гейне — Кантора]], [[#^gap-subinterval|наслідок про підінтервал]], [[#^gap-nemytskii|втрата похідної]], [[#^gap-legendre|умова Лежандра]], [[#^gap-direct-method|прямий метод]].
- [ ] Задача 1: критичне $h/R=0.6627$ і поріг Гольдшмідта $0.528$.

## Відкриті питання

- #q Шварц обіцяє (зауваження 2°, с. 381–382) довести, що $C^1$-мінімізатор «у більшості випадків» автоматично $C^2$ (лема дю Буа-Реймона в інтегральній формі $\partial_{y'}L=\int\partial_yL+c$). Чи повертається він до цього в томі 2?
- #q Друга варіація (умови Лежандра і Якобі, спряжені точки) у §11 відсутня. Чи зустрінеться вона далі?
- #q Теорема 41 у скані сформульована як «необхідно і достатньо» — помилка перекладу чи оригіналу?
