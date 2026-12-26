---
type: section
node: an.04.10
src: "schwartz-1 с. 742–777"
created: 2026-12-26
tags: [section]
---

# §04.10 Кратні інтеграли в ℝⁿ. Довжини, площі, об'єми. Заміна змінних

*Multiple integrals in ℝⁿ. Lengths, areas, volumes. Change of variables* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.09 Radon measures on the real line|§04.09]]

Джерело: Шварц, «Анализ», т. 1, с. 742–777. Сторінки: `uv run mathkit pages schwartz-1 742 777`. Книжковий параграф довгий, тож розбір поділено надвоє: **частина 1** (с. 742–759) — заміна змінних і об'єми в евклідовому просторі; **частина 2** (с. 760–777) — площа кривих поверхонь, тілесний кут, інтегрування за рівнями функції.

> [!en] In a nutshell
> Lebesgue measure on $\mathbb R^n$ transforms by the **absolute value of the Jacobian determinant**.
> - **Theorem 102:** for a $C^1$-diffeomorphism $\xi\colon\Omega\to\mathcal O$, $\int_{\mathcal O}\vec f(x)\,dx=\int_\Omega\vec f(\xi(t))\,|\det\xi'(t)|\,dt$. The proof factors $\xi$ locally into maps that keep one coordinate, then uses Fubini and induction on $n$.
> - Consequences: $\operatorname{mes}\xi(A)=|\Delta|\operatorname{mes}A$ for linear $\xi$. So $|\det|$ **is** a volume ratio, and $|\det\xi'(a)|$ is the local one. Polar and spherical coordinates give $r\,dr\,d\varphi$ and $r^2\sin\theta\,dr\,d\theta\,d\varphi$.
> - **Theorem 102₂** (easy Sard): the image of the critical set $\{\det\xi'=0\}$ is null. Hence $C^1$ images of lower-dimensional manifolds are null. Continuity alone is not enough (Peano, Osgood).
> - Without injectivity each point is counted with its **multiplicity** $\nu(x)=\#\xi^{-1}(x)$: $\int\vec f\,\nu\,dx=\int\vec f(\xi)|\det\xi'|\,dt$ (the area formula).
> - **Theorem 103:** volume in a Euclidean space does not depend on the orthonormal frame, because $\det$ of an orthogonal matrix is $\pm1$. The volume of a parallelepiped is $\sqrt{\det((X_i|X_j))}$ — Gram's determinant, which also measures $n$-areas inside $\mathbb R^N$.
> - Volume = base × height (Theorem 104), hence **Hadamard's inequality** $|\det X|\le\prod\|X_i\|$. Projecting a hyperplane region multiplies its area by $\cos\theta$ (Theorem 105).
> - **Surface area** is $\int\sqrt{\det(\partial_i\Psi|\partial_j\Psi)}\,du$; it is independent of the parametrization (Theorem 106) and defines a measure $dS$ on any $C^1$ manifold (107). Inscribed polyhedra would not work (Schwarz lantern).
> - **Theorem 108 (coarea):** $\int f\,dx=\int dw\int_{h=w}f\,dS/\|\nabla h\|$. For $h=r$ it gives $\int f(r)\,dx=S_N\int_0^\infty f(t)t^{N-1}dt$, the areas of spheres and volumes of balls in every dimension.

## Навіщо цей розділ

На прямій заміна змінної дала множник $|\xi'(t)|$ ([[an.04.09 Radon measures on the real line#^thm-94|теорема 94]]). У $\mathbb R^n$ похідна — вже матриця, і питання в тому, яке **число** її замінить. Відповідь — $|\det\xi'(t)|$. Параграф пояснює чому, причому у двох напрямах.

Перший напрям — обчислювальний. Щоб узяти інтеграл по кругу, кулі чи області, обмеженій гіперболами, вводять координати, у яких область стає прямокутною. Ціна — якобіан.

Другий напрям — геометричний. До цього місця в книзі не було строгого поняття об'єму похилого паралелепіпеда чи навіть куба, повернутого на 45°. Міра Лебега означена через координати, тож треба довести, що вона не залежить від вибору **ортонормованої** системи. Шварц двічі ставить на берегах знак небезпечного повороту: спокусливо довести $\det=\pm1$ для ортогональної матриці «бо поворот зберігає об'єм», але це хибне коло. Об'єм сам означується цією теорією.

Що варто винести:
1. $dx=|\det\xi'(t)|\,dt$ — рівність **мір**: міра Лебега на $\mathcal O$ є образом міри $|\det\xi'|\,dt$.
2. Модуль визначника — це відношення об'ємів. Для нелінійного відображення — локальне відношення.
3. Множини, де якобіан нульовий, на інтеграл не впливають, бо їхній образ має міру нуль. Тому розрізи й полюси в полярних координатах нешкідливі.
4. $n$-площа записується через самі скалярні добутки: $S^2=\det((X_i|X_j))$. З цієї формули виростає площа кривої поверхні (частина 2).
5. Інтеграл по області — це інтеграл за рівнями функції, але з вагою $1/\|\operatorname{grad}h\|$: між крутими рівнями шари тонкі.

## Розбір (частина 1, с. 742–759)

### Теорема про заміну змінних (с. 742–745)

Скрізь $dx=dx_1\,dx_2\cdots dx_n$ — міра Лебега на $\mathbb R^n$, а $\det\xi'(t)$ — [[an.03.03 Derivative of a map between affine spaces#^def-jacobian|якобіан]] відображення $\xi$.

> [!thm] Теорема 102 · с. 742, (IV, 10; 1) · *Change of variables in multiple integrals*
> Нехай $\mathcal O$ і $\Omega$ — відкриті множини в $\mathbb R^n$, $\xi$ — гомеоморфізм $\Omega$ на $\mathcal O$, що разом з оберненим належить класу $C^1$. Нехай $\vec f$ — неперервна на $\mathcal O$ функція з компактним носієм і значеннями в банаховому просторі $\vec F$. Тоді
> $$\int_{\mathcal O}\vec f(x)\,dx=\int_\Omega\vec f(\xi(t))\,|\det\xi'(t)|\,dt.\qquad\text{(IV, 10; 1)}$$
>
> *Спирається на:* [[an.04.09 Radon measures on the real line#^thm-94|теорема 94 ($n=1$)]] · [[an.04.08 Product of measures. Multiple integrals#^thm-77|теорема Фубіні]] · [[an.03.08 Implicit function theorem#^thm-implicit|теорема про неявну функцію]] · [[an.04.02 Radon measures on a locally compact space#^thm-partition|розбиття одиниці]] · [[an.03.04 Chain rule#^cor-jacobian-det|добуток якобіанів]]

^thm-102

Ідея доведення проста: **міняти координати по одній**. Якщо $\xi$ зберігає якусь координату, можна зафіксувати її, замінити решту за припущенням індукції й проінтегрувати за Фубіні. А довільний дифеоморфізм локально є композицією двох таких відображень.

> [!proof]- Доведення (індукція за $n$)
> 1. **База:** при $n=1$ якобіан — це похідна, і формула вже доведена — *[[an.04.09 Radon measures on the real line#^thm-94|теорема 94]]*. Далі $n\ge2$, і для $n-1$ теорема правильна.
> 2. **Окремий випадок $\xi_i(t)=t_j$; зріз за $x_i$:** за Фубіні
> $$\int_{\mathcal O}\vec f\,dx=\int da\int_{\mathcal O(a)}\vec f(x_1,\dots,x_{i-1},a,x_{i+1},\dots,x_n)\,dx_1\cdots\widehat{dx_i}\cdots dx_n,\qquad\text{(IV, 10; 2)}$$
> де $\mathcal O(a)$ — зріз гіперплощиною $x_i=a$ — *[[an.04.08 Product of measures. Multiple integrals#^thm-77|теорема 77]]; $\mathcal O(a)$ відкрита в $\mathbb R^{n-1}$, а носій зрізу функції компактний, бо це перетин компакта з гіперплощиною*.
> 3. **Заміна на зрізі:** $\xi$ переводить зріз $\Omega(a)=\{t_j=a\}$ на $\mathcal O(a)$ — *бо $x_i=t_j$*. Це $C^1$-дифеоморфізм відкритих множин $\mathbb R^{n-1}$ — *звуження $\xi$ і $\xi^{-1}$*. За припущенням індукції внутрішній інтеграл дорівнює
> $$\int_{\Omega(a)}\vec f(\xi(t))\left|\frac{D(x_1,\dots,\widehat{x_i},\dots,x_n)}{D(t_1,\dots,\widehat{t_j},\dots,t_n)}\right|dt_1\cdots\widehat{dt_j}\cdots dt_n.\qquad\text{(IV, 10; 3)}$$
> 4. **Мінор = якобіан з точністю до знака:** $i$-й рядок матриці $\xi'$ — це $(0,\dots,1,\dots,0)$ з одиницею на місці $j$. Розклад за цим рядком дає множник $(-1)^{i+j}$ (IV, 10; 4), тож модулі однакові.
> 5. **Збираємо:** підставляємо в (2) і ще раз застосовуємо Фубіні, тепер у $\Omega$: виходить (1) — *(IV, 10; 5)*.
> 6. **Загальний випадок, локальний розклад:** нехай $\tau\in\Omega$. Оскільки $\det\xi'(\tau)\ne0$, якась $\partial\xi_i/\partial t_j(\tau)\ne0$ — *інакше матриця нульова*. Розглянемо
> $$\theta_\tau\colon\quad y_l=t_l\ (l\ne j),\qquad y_j=\xi_i(t_1,\dots,t_n).\qquad\text{(IV, 10; 6)}$$
> Її якобіан у $\tau$ дорівнює $\partial\xi_i/\partial t_j(\tau)\ne0$. Тому $\theta_\tau$ — $C^1$-дифеоморфізм якогось відкритого $\Omega_\tau\ni\tau$ на відкриту $\mathcal U_\tau$ — *[[an.03.08 Implicit function theorem#^thm-implicit|теорема про неявну функцію]]*.
> 7. **Обидва множники окремого вигляду:** $\xi=\zeta\circ\theta_\tau$, де $\zeta=\xi\circ\theta_\tau^{-1}$. Відображення $\zeta$ має $x_i=y_j$ (IV, 10; 8), а $\theta_\tau$ зберігає всі координати, крім $j$-ї — *при $n\ge2$ така координата є*. До обох застосовні кроки 2–5.
> 8. **Скінченне покриття:** множини $\mathcal O_\tau=\xi(\Omega_\tau)$ покривають компакт $K=\operatorname{supp}\vec f$. Вибираємо скінченну кількість $\mathcal O_{\tau_k}$ і підпорядковане розбиття одиниці $\gamma_k$, $\sum\gamma_k=1$ на $K$ — *[[an.04.02 Radon measures on a locally compact space#^thm-partition|теорема 11]]*. Тоді $\int\vec f\,dx=\sum_k\int_{\mathcal O_{\tau_k}}\gamma_k\vec f\,dx$ (IV, 10; 7).
> 9. **Дві заміни поспіль:** для кожного $k$ спершу $x=\zeta_k(y)$, потім $y=\theta_{\tau_k}(t)$. Якобіани множаться: $|\det\zeta_k'(\theta(t))|\cdot|\det\theta'(t)|=|\det\xi'(t)|$ — *[[an.03.04 Chain rule#^cor-jacobian-det|наслідок 3 теореми 11 гл. III]]*. Сума за $k$ дає (1). ∎ Тести `test_thm102_polar_gaussian_moment`, `test_thm102_random_diffeo`.

^proof-102

![[an.04.10-jacobian-grid.webp]]

Розклад із кроку 7 — не лише технічний прийом. Саме так будують нейромережі з простим якобіаном: шар *coupling* зберігає частину координат і міняє решту (див. застосування).

**Бієктивність потрібна** (зауваження, с. 745). Відображення $t\mapsto t^2$ переводить $]-1,1[$ на $[0,1[$, але не взаємно однозначно:
$$\int_{]-1,1[}2|t|\,dt=2\ne1=\int_{[0,1[}dx.\qquad\text{(IV, 10; 12)}$$
Кожну точку $x\in\,]0,1[$ пораховано двічі. В орієнтованій одновимірній формулі ([[an.04.09 Radon measures on the real line#^thm-93|теорема 93]]) бієктивність не вимагалася: там $\int_{-1}^12t\,dt=\int_1^1dx=0$ (IV, 10; 13), бо внески двох гілок мають різні знаки. Тест `test_remark_bijectivity_needed`.

![[an.04.10-square-map.svg]]

> [!verify] с. 742–745, (IV, 10; 1)–(13)
> Звірте: умови теореми 102 (обидва відображення класу $C^1$, носій компактний); індекси $i,j$ у (2)–(6); множник $(-1)^{i+j}$ у (4); (8) — $x_k=\xi_k(y_1,\dots,y_{j-1},\eta_j(y),y_{j+1},\dots,y_n)$ при $k\ne i$ і $x_i=y_j$; (12) і (13).

^verify-p742

### Наслідки: міра як образ, вимірні множини, лінійні відображення (с. 745–749)

Перший наслідок — та сама формула, прочитана мовою [[an.04.06 Image (push-forward) of a measure|§04.06]].

> [!thm] Наслідок 1 · с. 745 · *Lebesgue measure as an image*
> За умов теореми 102 образ міри $|\det\xi'(t)|\,dt$ при відображенні $\xi$ множини $\Omega$ — це міра $dx$ на $\mathcal O$. Пишуть $dx=d(\xi(t))=|\det\xi'(t)|\,dt$.
>
> *Спирається на:* [[#^thm-102|теорема 102]] · [[an.04.06 Image (push-forward) of a measure#^def-image|образ міри]] · [[an.04.06 Image (push-forward) of a measure#^def-notation|позначення d(ξ(t))]]

^cor-102-1

Доведення — одне речення: (1) для скалярних неперервних $f$ з компактним носієм і є означенням образу. Так само образ $dt$ при $\xi$ дорівнює $|\det(\xi^{-1})'(x)|\,dx$. Це формула густини перетвореної випадкової величини.

> [!thm] Наслідок 2 · с. 746 · *Change of variables for integrable functions*
> Нехай $\vec f$ — функція на $\mathcal O$ зі значеннями в банаховому $\vec F$. Вона $dx$-інтегровна тоді й лише тоді, коли $t\mapsto\vec f(\xi(t))|\det\xi'(t)|$ є $dt$-інтегровною, і тоді правильна (1).
>
> *Спирається на:* [[#^cor-102-1|наслідок 1]] · [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]

^cor-102-2

> [!proof]- Доведення
> 1. **Інтегровність щодо образу:** $\vec f$ інтегровна за $dx=\xi(|\det\xi'|dt)$ ⇔ $\vec f\circ\xi$ інтегровна за $|\det\xi'|\,dt$ — *наслідок 1 і [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]]*.
> 2. **Інтегровність щодо міри з густиною:** це рівносильно $dt$-інтегровності добутку $\vec f(\xi(t))|\det\xi'(t)|$ — *[[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]*. Обидві теореми дають і рівність інтегралів. ∎

^proof-cor-102-2

> [!thm] Наслідки 3–4 · с. 746–747 · *Measure of an image; translation invariance*
> **3.** Якщо $A\subset\Omega$ вимірна за Лебегом, то $\xi(A)$ вимірна і $\operatorname{mes}\xi(A)=\int_A|\det\xi'(t)|\,dt$. **4.** Міра Лебега на $\mathbb R^n$ інваріантна щодо всіх зсувів: $\tau_{\vec a}(dx)=dx$.
>
> *Спирається на:* [[#^cor-102-2|наслідок 2]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable|вимірна множина]]

^cor-102-3

Наслідок 3 — це (1) для характеристичної функції $\xi(A)$, а наслідок 4 — випадок якобіана 1. Шварц обіцяє далі, що інваріантність **характеризує** $dx$: кожна комплексна міра Радона на $\mathbb R^n$, інваріантна щодо зсувів, має вигляд $c\,dx$.

> [!thm] Наслідок 5 · с. 747 · *Determinant = volume ratio*
> Нехай $\xi\colon\mathbb R^n\to\mathbb R^n$ лінійне з визначником $\Delta$, а $A$ вимірна за Лебегом. Тоді $\xi(A)$ вимірна і $\operatorname{mes}\xi(A)=|\Delta|\operatorname{mes}A$. Зокрема, для гомотетії $\operatorname{mes}kA=|k|^n\operatorname{mes}A$.
>
> *Спирається на:* [[#^cor-102-3|наслідок 3]] · [[an.04.08 Product of measures. Multiple integrals#^cor-78-3|нульові множини через зрізи]]

^cor-102-5

> [!proof]- Доведення
> 1. **$\Delta\ne0$:** $\xi$ — дифеоморфізм зі сталим якобіаном $\Delta$ — *наслідок 3*.
> 2. **$\Delta=0$:** $\xi(A)$ лежить у власному підпросторі, тобто в гіперплощині $H=\{\sum c_ix_i=0\}$ з якимсь $c_k\ne0$. Кожна пряма, паралельна осі $x_k$, перетинає $H$ в одній точці, тож $\operatorname{mes}H=0$ — *[[an.04.08 Product of measures. Multiple integrals#^cor-78-3|наслідок 3 теореми 78]]*. Підмножина нульової множини вимірна й нульова. ∎ Тести `test_cor5_linear_image`, `test_cor5_degenerate_and_homothety`.

^proof-cor-102-5

> [!gap] Випадок $\Delta=0$ у Шварца
> Шварц відсилає тут уперед — до наслідку 1 теореми 102₂, доведення якого спирається на твердження, «прийняті без доведення». Крок 2 вище обходиться самою теоремою Фубіні, тож кола не виникає.

^gap-cor-5

> [!thm] Наслідок 5₂ · с. 748 · *Volume of a parallelepiped*
> Міра Лебега $n$-паралелепіпеда $\{a+t_1\vec X_1+\dots+t_n\vec X_n:\ t_i\in[0,1]\}$ у $\mathbb R^n$ дорівнює модулю визначника векторів $\vec X_1,\dots,\vec X_n$.
>
> *Спирається на:* [[#^cor-102-5|наслідок 5]]

^cor-102-5-2

Справді, це (зсунутий) образ одиничного куба під лінійним відображенням $\vec e_i\mapsto\vec X_i$, а міра куба — добуток мір відрізків, тобто 1. Залежні вектори дають міру 0. Тест `test_cor5_2_parallelepiped`.

Для нелінійного $\xi$ те саме правильне «в малому».

> [!thm] Наслідок 6 · с. 748–749, (IV, 10; 14)–(15) · *The Jacobian as a local volume ratio*
> Нехай $a\in\Omega$, а $A\subset\Omega$ — вимірна множина додатної скінченної міри. Тоді $\dfrac{\operatorname{mes}\xi(A)}{\operatorname{mes}A}\to|\det\xi'(a)|$, коли $A$ рівномірно стягується до $a$, тобто $\sup_{t\in A}\|t-a\|\to0$.
>
> *Спирається на:* [[#^cor-102-3|наслідок 3]]

^cor-102-6

> [!proof]- Доведення
> 1. **Різниця як середнє:** $\varepsilon=\dfrac{\operatorname{mes}\xi(A)}{\operatorname{mes}A}-|\det\xi'(a)|=\dfrac{1}{\operatorname{mes}A}\displaystyle\int_A\big(|\det\xi'(t)|-|\det\xi'(a)|\big)dt$ — *наслідок 3, (IV, 10; 14)*.
> 2. **Оцінка:** $|\varepsilon|\le\sup_{t\in A}\big||\det\xi'(t)|-|\det\xi'(a)|\big|\to0$ — *(IV, 10; 15); $\det\xi'$ неперервний, бо $\xi\in C^1$*. ∎ Тест `test_cor6_ratio_tends_to_jacobian`.

^proof-cor-102-6

Наочно: малий куб з ребрами $k\vec e_i$ переходить майже в паралелепіпед з ребрами $k\,\partial\vec\xi/\partial t_i(a)$, і відношення об'ємів — модуль визначника цих векторів. Шварц застерігає, що від цієї картинки до доведення дуже далеко. Умова $\operatorname{mes}A>0$ у нього мовчазна.

### Полярні й сферичні координати (с. 749–751)

Полярні координати $P(r,\varphi)=(r\cos\varphi,\,r\sin\varphi)$ (IV, 10; 16) мають якобіан $r$. На $\Omega=\{r>0,\ 0<\varphi<2\pi\}$ це $C^1$-дифеоморфізм на площину без півпрямої $\{y=0,\ x\ge0\}$. Півпряма має міру нуль, тож інтеграл по $\mathbb R^2$ її не помічає.

> [!thm] Полярні координати · с. 750, (IV, 10; 17) · *Polar coordinates*
> Функція $\vec f$ інтегровна на $\mathbb R^2$ тоді й лише тоді, коли $(r,\varphi)\mapsto\vec f(r\cos\varphi,r\sin\varphi)\,r$ інтегровна на $\Omega$, і
> $$\iint_{\mathbb R^2}\vec f(x,y)\,dx\,dy=\iint_\Omega\vec f(r\cos\varphi,r\sin\varphi)\,r\,dr\,d\varphi.\qquad\text{(IV, 10; 17)}$$
> Замість $\Omega$ можна взяти замикання $r\ge0$, $0\le\varphi\le2\pi$: межа має міру нуль.
>
> *Спирається на:* [[#^cor-102-2|наслідок 2]]

^thm-polar

![[an.04.10-polar.svg]]

Найвідоміше застосування: $\big(\int_{\mathbb R}e^{-x^2}dx\big)^2=\int_0^{2\pi}\!\int_0^\infty e^{-r^2}r\,dr\,d\varphi=\pi$. Порівняйте з доведенням без полярних координат у [[an.04.08 Product of measures. Multiple integrals#^task-gauss|задачі §04.08]].

Для сферичних координат
$$x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta,\qquad \Omega=\{r>0,\ 0<\theta<\pi,\ 0<\varphi<2\pi\},$$
Шварц радить рахувати якобіан **геометрично**, а не розкривати визначник. Коли змінюється лише $r$, точка рухається по радіусу зі швидкістю 1. Коли лише $\theta$ — по меридіану радіуса $r$. Коли лише $\varphi$ — по паралелі радіуса $r\sin\theta$:
$$\overrightarrow{dM}=\vec i\,dr+r\,\vec j\,d\theta+r\sin\theta\,\vec k\,d\varphi,\qquad\text{(IV, 10; 19)}$$
де $\vec i,\vec j,\vec k$ — ортонормований репер у точці $M$.

> [!thm] Сферичні координати · с. 751, (IV, 10; 20) · *Spherical coordinates*
> $|\det P'(r,\theta,\varphi)|=r^2\sin\theta$, і
> $$\iiint_{\mathbb R^3}\vec f\,dx\,dy\,dz=\iiint_{\overline\Omega}\vec f(r\sin\theta\cos\varphi,\,r\sin\theta\sin\varphi,\,r\cos\theta)\,r^2\sin\theta\,dr\,d\theta\,d\varphi.\qquad\text{(IV, 10; 20)}$$
>
> *Спирається на:* [[#^cor-102-2|наслідок 2]] · [[al.05.05 Euclidean space#^def-orthonormal|ортонормований базис]]

^thm-spherical

> [!proof]- Доведення
> 1. **Стовпці матриці $P'$:** $\vec i$, $r\vec j$, $r\sin\theta\,\vec k$ — *(19)*. За лінійністю визначника за стовпцями $\det P'=r^2\sin\theta\cdot\det(\vec i,\vec j,\vec k)$.
> 2. **Ортонормована трійка:** $\det(\vec i,\vec j,\vec k)=\pm1$ — *$M\,{}^tM=I$ дає $(\det M)^2=1$; це алгебра, об'єм тут не потрібен*.
> 3. **Нульові множини:** образ $\Omega$ — доповнення півплощини $\{y=0,\ x\ge0\}$ міри нуль, межа $\Omega$ теж має міру нуль. Далі наслідок 2. ∎ Тести `test_eq19_20_spherical_geometric_jacobian`, `test_eq20_ball_volume_spherical`.

^proof-spherical

![[an.04.10-spherical.webp]]

> [!verify] с. 748–751, (IV, 10; 14)–(20)
> Дві ймовірні друкарські помилки. У (17) стоїть «$r\,dr\,d\theta$», хоча кут позначено $\varphi$. Формули сферичних координат на с. 750 мають номер (IV, 10; 13), уже зайнятий на с. 745, — мало бути 18. Ще звірте на с. 749 слова «утверждение леммы» (ідеться про наслідок 6).

^verify-p750

### Де якобіан дорівнює нулю (с. 751–753)

На с. 751 Шварц повідомляє **без доведення**, що теорема 102 і наслідки 1–3 правильні для $C^1$-гомеоморфізму, навіть якщо якобіан десь нульовий, а наслідок 6 — для будь-якого відображення класу $C^1$. З останнього він виводить теорему 102₂.

> [!thm] Теорема 102₂ · с. 751–752 · *The image of the critical set is null (easy Sard)*
> Нехай $\xi$ — відображення класу $C^1$ відкритої множини $\Omega\subset\mathbb R^n$ у $\mathbb R^n$, $A=\{t:\det\xi'(t)=0\}$. Тоді $\xi(A)$ має міру Лебега нуль.
>
> *Спирається на:* [[#^cor-102-5|наслідок 5]]

^thm-102-2

> [!proof]- Доведення Шварца ($\Omega=\mathbb R^n$)
> 1. **Локальна оцінка:** для $a\in A$ і $\varepsilon>0$ є куля $B_a$ з центром $a$, у якій $\operatorname{mes}\xi(B)\le\varepsilon\operatorname{mes}B$ для кожної вимірної $B\subset B_a$ (IV, 10; 21) — *наслідок 6, поширений на довільні $C^1$-відображення (прийнято без доведення)*.
> 2. **Компактна частина:** компакт $K\subset A$ покриваємо скінченною кількістю куль $B_1,\dots,B_N$ і робимо покриття диз'юнктним: $B_i'=K\cap B_i\setminus(B_1'\cup\dots\cup B_{i-1}')$. Тоді
> $$\operatorname{mes}\xi(K)\le\sum_i\operatorname{mes}\xi(B_i')\le\varepsilon\sum_i\operatorname{mes}B_i'=\varepsilon\operatorname{mes}K,\qquad\text{(IV, 10; 22)}$$
> тож $\operatorname{mes}\xi(K)=0$ — *$\varepsilon$ довільне*.
> 3. **Уся $A$:** $A$ замкнена — *прообраз $\{0\}$ при неперервному $\det\xi'$*. Тому $A=\bigcup_mK_m$, $K_m=A\cap\{\|t\|\le m\}$ — компакти, і $\xi(A)=\bigcup\xi(K_m)$ — зліченне об'єднання нульових множин. ∎

^proof-102-2

> [!gap] Доведення без «прийнятого без доведення»
> Оцінку кроку 1 можна замінити прямим аргументом. Нехай $K\subset A$ — компакт, $\varepsilon\in\,]0,1[$.
> 1. **Рівномірна диференційовність:** у компактному околі $K$ похідна $\xi'$ рівномірно неперервна, $\|\xi'\|\le M$. Тому є $\delta>0$ таке, що $\|\xi(t)-\xi(a)-\xi'(a)(t-a)\|\le\varepsilon\|t-a\|$ при $a\in K$, $\|t-a\|\le\delta$ — *теорема про скінченні прирости для $t\mapsto\xi(t)-\xi'(a)t$*.
> 2. **Образ сплющений:** якщо $\det\xi'(a)=0$, образ $\xi'(a)$ лежить у гіперплощині $H$. Отже, образ кулі радіуса $r\le\delta$ лежить у шарі $\{\operatorname{dist}(x,\xi(a)+H)\le\varepsilon r\}$ і в кулі радіуса $(M+1)r$ навколо $\xi(a)$.
> 3. **Об'єм шару:** в ортонормованих координатах, узгоджених з $H$, це паралелепіпед об'єму $\le2\varepsilon r\,(2(M+1)r)^{n-1}=C\varepsilon r^n$ — *поворот не змінює міри: наслідок 5 з $|\Delta|=1$*.
> 4. **Підсумок:** розіб'ємо куб, що містить $K$, на кубики діаметра $r$. Їх $\le C'r^{-n}$, а кожен, що перетинає $K$, лежить у кулі радіуса $r$ з центром у точці $K$. Тому $\operatorname{mes}^*\xi(K)\le CC'\varepsilon$. Сталі не залежать від $\varepsilon$, отже $\operatorname{mes}\xi(K)=0$. Довільна $\Omega$ — зліченне об'єднання компактів, тож $A$ теж.
>
> Звідси випливає і поширення теореми 102 на $C^1$-гомеоморфізми: на $\Omega\setminus A$ відображення $\xi$ — дифеоморфізм на відкриту множину ([[an.03.08 Implicit function theorem#^thm-inverse-function|теорема про обернену функцію]]), а $A$ дає нуль в обох частинах (1): справа нульовий якобіан, зліва нульова міра $\xi(A)$.

^gap-102-2

Приклад — **збірка Вітні** $\xi(x,y)=(x,\,y^3+xy)$ з якобіаном $3y^2+x$. Критична множина — ціла парабола, а її образ — крива з вістрям, міра якої нуль. Тест `test_thm102_2_critical_image_null`.

![[an.04.10-cusp.svg]]

> [!thm] Наслідок 1 теореми 102₂ · с. 752–753 · *Images of low-dimensional manifolds are null*
> Нехай $V$ — многовид класу $C^1$, зліченний на нескінченності, $H\colon V\to\mathbb R^n$ — відображення класу $C^1$. Якщо $\dim V\le n-1$, то $H(V)$ має міру нуль. Зокрема, нульову міру має кожен $C^1$-многовид у $\mathbb R^n$ розмірності $\le n-1$.
>
> *Спирається на:* [[#^thm-102-2|теорема 102₂]] · [[an.03.09 Differentiable manifolds#^def-abstract|многовид]] · [[an.03.09 Differentiable manifolds#^def-ck-map|відображення класу $C^k$]]

^cor-102-2-1

> [!proof]- Доведення
> 1. **У карті:** нехай $l=\dim V$, $\Phi\colon\mathcal O\to V$ — карта. Відображення $H\circ\Phi$ продовжимо сталим за новими змінними: $\xi(t,u)=(H\circ\Phi)(t)$, $t\in\mathcal O$, $u\in\mathbb R^{n-l}$ (IV, 10; 23).
> 2. **Якобіан нульовий:** $\partial\xi/\partial u\equiv0$, а $n-l\ge1$, тож у матриці $\xi'$ є нульовий стовпець. За теоремою $H(\Phi(\mathcal O))=\xi(\mathcal O\times\mathbb R^{n-l})$ — нульова.
> 3. **Глобально:** компакт у $V$ покривається скінченною кількістю карт, а $V$ — зліченне об'єднання компактів. ∎

^proof-cor-102-2-1

Для кривих ми вже мали сильніший результат: досить спрямлюваності ([[an.04.09 Radon measures on the real line#^thm-88-2|теорема 88₂]]). Але сама **неперервність** недостатня: крива Жордана на площині може мати додатну міру (крива Осгуда), а неперервний шлях — заповнити весь куб (крива Пеано). Тест `test_thm102_2_needs_c1_peano_remark` перевіряє це на наближеннях Гільберта.

> [!thm] Наслідок 2 теореми 102₂ · с. 753, (IV, 10; 23₂) · *Area formula with multiplicity*
> Нехай $\xi$ — відображення класу $C^1$ відкритої $\Omega\subset\mathbb R^n$ у відкриту $\mathcal O\subset\mathbb R^n$, $\nu(x)$ — кількість точок $\xi^{-1}(\{x\})$. Відображення $\xi$ власне щодо міри $|\det\xi'(t)|\,dt$ тоді й лише тоді, коли $\nu$ локально $dx$-інтегровна, і тоді образ цієї міри — $\nu(x)\,dx$. Функція $\nu\vec f$ інтегровна за $dx$ тоді й лише тоді, коли $\vec f(\xi(t))|\det\xi'(t)|$ інтегровна за $dt$, і
> $$\int_{\mathcal O}\vec f(x)\,\nu(x)\,dx=\int_\Omega\vec f(\xi(t))\,|\det\xi'(t)|\,dt.\qquad\text{(IV, 10; 23}_2)$$
>
> *Спирається на:* [[#^thm-102-2|теорема 102₂]] · [[#^cor-102-2|наслідок 2]] · [[an.04.06 Image (push-forward) of a measure#^def-proper|власне відображення]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|монотонна збіжність]]

^cor-102-2-2

> [!gap] Доведення (у Шварца його немає)
> 1. **Відкидаємо критичні точки:** на $A$ права частина нульова, а $\xi(A)$ — нульова множина — *теорема 102₂*. Тож можна вважати $\det\xi'\ne0$.
> 2. **Ділимо на листи:** кожна точка має окіл, де $\xi$ — дифеоморфізм — *[[an.03.08 Implicit function theorem#^thm-inverse-function|теорема про обернену функцію]]*. Вибираємо зліченне підпокриття і з нього — диз'юнктні борелівські $E_1,E_2,\dots$, на яких $\xi$ ін'єктивне.
> 3. **Додаємо:** для $f\ge0$ за наслідком 2 $\int_{E_k}f(\xi)|\det\xi'|\,dt=\int f\,1_{\xi(E_k)}\,dx$. Сума за $k$ дає (23₂), бо $\sum_k1_{\xi(E_k)}=\nu$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36]]*. Для векторних $\vec f$ спершу беремо $\|\vec f\|$, потім домінуючу збіжність.
> 4. **Власність:** для $f=1_K$, $K$ — компакт: $\int_K\nu\,dx=\int_{\xi^{-1}(K)}|\det\xi'|\,dt$, тож обидві умови кажуть те саме. ∎ Тести `test_cor2_23_area_formula_with_multiplicity`, `test_exercise3_square_of_complex_number`.

^gap-23-2

> [!verify] с. 751–753, (IV, 10; 21)–(23₂)
> Звірте: обсяг узагальнення на с. 751 (теорема 102 і наслідки 1–3 для $C^1$-гомеоморфізму; наслідок 6 для довільного відображення класу $C^1$); (21), (22); «счетное в бесконечности»; формулювання наслідку 2 з $\nu$ («собственным относительно меры»).

^verify-p751

### Об'єм в евклідовому просторі (с. 754–755)

Нехай $E$ — [[al.07.04 Euclidean affine spaces|афінний евклідів простір]] розмірності $N$. Ортонормована система координат ототожнює його з $\mathbb R^N$ і переносить туди $dx_1\cdots dx_N$. Чи не залежить ця міра від вибору системи?

> [!thm] Теорема 103 · с. 754–755 · *Volume does not depend on the orthonormal frame*
> Міра, означена в ортонормованій системі координат формулою $dx=dx_1\,dx_2\cdots dx_N$, не залежить від вибору цієї системи.
>
> *Спирається на:* [[#^cor-102-1|наслідок 1]] · [[al.05.05 Euclidean space#^def-orthonormal|ортонормований базис]]

^thm-103

> [!proof]- Доведення
> 1. **Перехід:** для систем $(a;\vec e_j)$ і $(b;\vec f_i)$ координати однієї точки пов'язані формулами
> $$y_i=a_i+\sum_{j=1}^Nm_{ij}x_j,\qquad a_i=(\overrightarrow{ba}\,|\,\vec f_i),\quad m_{ij}=(\vec e_j|\vec f_i).\qquad\text{(IV, 10; 24)}$$
> 2. **Заміна змінних:** $dy=|\Delta|\,dx$, $\Delta=\det(m_{ij})$ — *наслідок 1*.
> 3. **Ортогональність:** $\mathcal M\,{}^t\mathcal M=I$ — *обидва базиси ортонормовані*, звідки $\Delta^2=1$, $|\Delta|=1$ і $dy=dx$. ∎ Тест `test_thm103_volume_independent_of_frame`.

^proof-103

Отже, в $E$ є канонічна міра $dx$, інваріантна щодо зсувів і взагалі всіх рухів. **Об'єм** вимірної множини — її міра. Для неортонормованої системи твердження хибне: розтяг осі вдвічі множить «об'єм» на 2.

> [!thm] Теорема 103₂ · с. 755, (IV, 10; 25) · *Gram determinant*
> Об'єм $V$ паралелепіпеда, побудованого на векторах $\vec X_1,\dots,\vec X_N$ зі спільним початком, задається формулою $V^2=\det\big((\vec X_i|\vec X_j)\big)_{i,j=1}^N$.
>
> *Спирається на:* [[#^cor-102-5-2|наслідок 5₂]] · [[#^thm-103|теорема 103]]

^thm-103-2

Доведення: в ортонормованій системі $V=|\det X|$, а $(\det X)^2=\det(X\,{}^tX)$, і елементи $X\,{}^tX$ — скалярні добутки рядків. Перевага формули — у ній немає координат. Вінберг ішов у зворотному напрямі: **означив** об'єм індукцією «основа на висоту» і вивів визначник Грама ([[al.05.05 Euclidean space#^def-volume|означення]], [[al.05.05 Euclidean space#^thm-4-5|теорема]]). Тепер видно, що це об'єм у сенсі міри Лебега.

### Довжини й $n$-площі (с. 756–757)

Довжина $C^1$-кривої вже відома ([[an.04.09 Radon measures on the real line#^cor-89-2|формула (IV, 9; 40₂)]]): $\int\|\overrightarrow{M'}(t)\|\,dt=\int\sqrt{\sum x_i'(t)^2}\,dt$. Між довжиною ($n=1$) і об'ємом ($n=N$) є проміжні величини. Почнемо з плоских множин.

> [!def] $n$-мірна площа в лінійному многовиді · с. 756 · *$n$-dimensional area*
> Нехай $F$ — лінійний (афінний) підмноговид розмірності $n$ евклідового простору $E$. Він сам є афінним евклідовим простором. Його міра об'єму називається **$n$-мірною площею** ($n$-площею).
>
> *Спирається на:* [[#^thm-103|теорема 103]]

^def-n-area

Рухи зберігають $n$-площі, подібність з коефіцієнтом $k$ множить їх на $|k|^n$. Для паралелепіпеда на векторах $\vec X_1,\dots,\vec X_n\in\vec F$
$$S^2=\det\big((\vec X_i|\vec X_j)\big)_{i,j=1}^n.\qquad\text{(IV, 10; 26)}$$
Тут $n$ векторів живуть у просторі більшої розмірності $N$, і визначника самих векторів не існує — а визначник Грама є.

Для двох векторів формула (26) — це $S^2=(\vec X|\vec X)(\vec Y|\vec Y)-(\vec X|\vec Y)^2$ (IV, 10; 27), і за **тотожністю Лагранжа**
$$S^2=\sum_{i<j}(X_iY_j-X_jY_i)^2.\qquad\text{(IV, 10; 28)}$$
Квадрат площі паралелограма дорівнює сумі квадратів площ його проєкцій на координатні площини — «теорема Піфагора для площ». Для $n$ векторів те саме дає [[al.05.05 Euclidean space#^gap-binet-cauchy|формула Біне — Коші]]. Тести `test_eq27_28_lagrange_identity`, `test_eq25_26_gram_and_cauchy_binet`.

> [!verify] с. 757, (IV, 10; 28)
> У скані сума записана за $i,j$ без обмеження. Якщо брати всі пари, вийде $2S^2$: кожна пара врахована двічі. Правильно — за $i<j$. Звірте, чи нема в скані цієї умови.

^verify-p757

### Основа на висоту, нерівність Адамара, проєкції (с. 757–759)

> [!thm] Теорема 104 · с. 757–758 · *Area = base × height*
> $n$-площа $n$-паралелепіпеда дорівнює добутку $(n-1)$-площі будь-якої його основи на довжину відповідної висоти.
>
> *Спирається на:* [[#^def-n-area|$n$-площа]] · [[#^cor-102-5-2|наслідок 5₂]]

^thm-104

> [!proof]- Доведення
> 1. **Залежні вектори:** площа 0. Або залежні вже $\vec X_1,\dots,\vec X_{n-1}$ (основа нульова), або $\vec X_n$ лежить в їхній оболонці $\vec F_{n-1}$ (висота нульова).
> 2. **Базис:** інакше беремо ортонормований базис $\vec F$, у якому перші $n-1$ векторів лежать у $\vec F_{n-1}$, а $\vec e_n\perp\vec F_{n-1}$.
> 3. **Відкидаємо проєкцію:** $\vec X_n=\vec\xi_n+\vec Y_n$, де $\vec\xi_n\in\vec F_{n-1}$, $\vec Y_n=(\vec X_n|\vec e_n)\vec e_n$ — висота. Визначник не зміниться, якщо замінити $\vec X_n$ на $\vec Y_n$ — *$\vec\xi_n$ — лінійна комбінація інших рядків*.
> 4. **Розклад за останнім рядком** $(0,\dots,0,(\vec X_n|\vec e_n))$: модуль визначника — це $(n-1)$-площа основи на $|(\vec X_n|\vec e_n)|=\|\vec Y_n\|$. ∎ Тест `test_thm104_base_times_height`.

^proof-104

![[an.04.10-parallelepiped.webp]]

> [!thm] Наслідки 1–2 (нерівність Адамара) · с. 758–759, (IV, 10; 28₂) · *Hadamard's inequality*
> $n$-площа паралелепіпеда не перевищує добутку довжин його ребер. Якщо ребра ненульові, рівність є лише для попарно ортогональних. Для дійсної матриці $(X_{ij})$ порядку $n$ з визначником $\Delta$:
> $$|\Delta|\le\sqrt{X_{11}^2+\dots+X_{1n}^2}\cdots\sqrt{X_{n1}^2+\dots+X_{nn}^2}.\qquad\text{(IV, 10; 28}_2)$$
>
> *Спирається на:* [[#^thm-104|теорема 104]]

^cor-hadamard

> [!proof]- Доведення (індукція за $n$)
> 1. **База:** $n=1$ — рівність.
> 2. **Крок:** площа = (площа основи) · $\|\vec Y_n\|$ — *теорема 104*. Перший множник $\le\|\vec X_1\|\cdots\|\vec X_{n-1}\|$ — *припущення індукції*. Другий $\le\|\vec X_n\|$, бо $\|\vec X_n\|^2=\|\vec\xi_n\|^2+\|\vec Y_n\|^2$ — *Піфагор*.
> 3. **Рівність:** при ненульових ребрах обидві оцінки мусять бути рівностями. Тож $\vec X_1,\dots,\vec X_{n-1}$ попарно ортогональні, а $\vec\xi_n=0$, тобто $\vec X_n$ ортогональний до них. ∎ Тест `test_cor104_hadamard`.

^proof-hadamard

> [!gap] Два уточнення до Шварца
> **Нульове ребро.** Шварц пише, що нерівність строга, «крім випадку, коли всі вектори попарно ортогональні», без умови про ненульовість. Але $\vec X_1=0$, $\vec X_2=(1,0,0)$, $\vec X_3=(1,1,0)$ дають рівність $0=0$, хоча $\vec X_2\not\perp\vec X_3$. Тест `test_hadamard_equality_needs_nonzero_vectors`.
>
> **Комплексний випадок.** У зауваженні сказано, що для комплексних матриць (з $|X_{ij}|^2$) доведення значно складніше. Складніше лише геометрично: $|\Delta|$ уже не є $n$-об'ємом. Алгебраїчне доведення не змінюється: унітарне перетворення не змінює $|\Delta|$, а в базисі, узгодженому з рядками (Грам — Шмідт в ермітовому просторі), матриця трикутна з діагоналлю $\|\vec Y_k\|\le\|\vec X_k\|$.

^gap-hadamard

![[an.04.10-hadamard.svg]]

> [!thm] Теорема 105 · с. 759 · *Projection multiplies area by cos θ*
> Нехай $F$ і $G$ — гіперплощини евклідового афінного простору $E$ розмірності $N$. Тоді $(N-1)$-площа ортогональної проєкції на $G$ вимірної множини $A\subset F$ дорівнює площі $A$, помноженій на косинус гострого кута між $F$ і $G$.
>
> *Спирається на:* [[#^cor-102-5|наслідок 5]] · [[#^def-n-area|$n$-площа]]

^thm-105

> [!proof]- Доведення
> 1. **Паралельні:** проєкція — зсув, $\cos\theta=1$. Далі $F\nparallel G$, $H=F\cap G$ має розмірність $N-2$.
> 2. **Узгоджені репери:** $\vec h_1,\dots,\vec h_{N-2}$ — ортонормований базис $\vec H$; $\vec f\in\vec F$, $\vec g\in\vec G$ — одиничні вектори, ортогональні до $\vec H$, з $(\vec f|\vec g)=\cos\theta\ge0$. Це кут і між нормалями.
> 3. **Матриця проєкції:** $\vec h_i\mapsto\vec h_i$, $\vec f\mapsto\cos\theta\,\vec g$, тобто $\operatorname{diag}(1,\dots,1,\cos\theta)$ — *вектор $\vec f-\cos\theta\,\vec g$ ортогональний до $\vec g$ і до $\vec H$, отже до $\vec G$*.
> 4. **Визначник** дорівнює $\cos\theta$ — *наслідок 5*. ∎ Тести `test_thm105_projection_area`, `test_thm105_parallel_and_perpendicular`.

^proof-105

![[an.04.10-projection.webp]]

> [!verify] с. 754–759, (IV, 10; 24)–(28₂)
> Звірте: (24) — знаки й порядок у $a_i$ та $m_{ij}$; (25), (26); формулювання наслідку 1 про строгу нерівність (чи нема умови ненульовості); (28₂); зауваження про комплексний випадок і Фредгольма; теорему 105 — «косинус острого угла».

^verify-p754

## Розбір (частина 2, с. 760–777)

### $n$-площа параметричного многовиду (с. 760–765)

Для довжини Шварц будував загальну теорію: ламані, супремум, спрямлюваність. Для $n$-площі він одразу обмежується класом $C^1$ і означує площу інтегралом. Причина серйозна, і до неї ми повернемося на прикладі «чобота».

> [!def] Площа параметричного многовиду · с. 760, (IV, 10; 29)–(30) · *Area of a parametrized manifold*
> Нехай $\Psi\colon\mathcal O\to E$ — відображення класу $C^1$ відкритої $\mathcal O\subset\mathbb R^n$ у евклідів афінний простір. Його **густина площі** — це $n$-площа паралелепіпеда на частинних похідних:
> $$D(u)=\sqrt{\det_{i,j}\left(\frac{\overrightarrow{\partial\Psi}}{\partial u_i}(u)\,\Big|\,\frac{\overrightarrow{\partial\Psi}}{\partial u_j}(u)\right)}.\qquad\text{(IV, 10; 29)}$$
> **$n$-площа** — інтеграл $S=\displaystyle\int_{\mathcal O}D(u)\,du$ (IV, 10; 30).
>
> *Спирається на:* [[#^def-n-area|$n$-площа паралелепіпеда]] · [[an.03.09 Differentiable manifolds#^def-parametric-manifold|параметричний многовид]]

^def-surface-area

Малий паралелепіпед зі сторонами $du_i$ переходить «майже» в паралелепіпед на векторах $\partial\vec\Psi/\partial u_i\,du_i$. Його площа — $D(u)\,du_1\cdots du_n$, а інтеграл — «сума елементарних площ». Якобіан тут замінено визначником Грама, бо матриця $\Psi'$ не квадратна.

![[an.04.10-surface-tiles.webp]]

> [!thm] Теорема 106 · с. 760–761, (IV, 10; 31) · *Area does not depend on the parametrization*
> Якщо $\Psi_1=\Psi_2\circ H$, де $H$ — $C^1$-дифеоморфізм $\mathcal O_1$ на $\mathcal O_2$, то $\int_{\mathcal O_1}D_1(u)\,du=\int_{\mathcal O_2}D_2(u)\,du$.
>
> *Спирається на:* [[#^def-surface-area|густина площі]] · [[#^cor-102-2|наслідок 2 теореми 102]] · [[an.03.04 Chain rule#^cor-jacobian-det|добуток якобіанів]]

^thm-106

> [!proof]- Доведення
> 1. **Спільний підпростір:** нехай $\alpha_2=H(\alpha_1)$. За правилом ланцюга $\Psi_1'(\alpha_1)=\Psi_2'(\alpha_2)\circ H'(\alpha_1)$, а $H'(\alpha_1)$ бієктивне. Тому образи $\Psi_1'(\alpha_1)$ і $\Psi_2'(\alpha_2)$ збігаються. Візьмемо $n$-вимірний підпростір $\vec F$, що їх містить.
> 2. **Звичайні визначники:** в ортонормованому базисі $\vec F$ маємо $D_i(\alpha_i)=|\det\Psi_i'(\alpha_i)|$ — *(26) усередині $\vec F$*.
> 3. **Добуток:** $D_1(\alpha_1)=|\det H'(\alpha_1)|\,D_2(H(\alpha_1))$ (IV, 10; 32).
> 4. **Заміна змінних** $\alpha_2=H(\alpha_1)$: $\int_{\mathcal O_2}D_2\,d\alpha_2=\int_{\mathcal O_1}D_2(H(\alpha_1))|\det H'(\alpha_1)|\,d\alpha_1=\int_{\mathcal O_1}D_1\,d\alpha_1$ — *(IV, 10; 33)*. ∎ Тести `test_thm106_reparametrization`, `test_thm106_needs_injective_h`.

^proof-106

**Поверхні в $\mathbb R^3$.** Параметри — $u,v$. Позначимо через $A,B,C$ мінори $\frac{D(y,z)}{D(u,v)},\frac{D(z,x)}{D(u,v)},\frac{D(x,y)}{D(u,v)}$ (34) — координати векторного добутку $\frac{\partial\vec\Psi}{\partial u}\times\frac{\partial\vec\Psi}{\partial v}$. Нехай $E=\|\frac{\partial\vec\Psi}{\partial u}\|^2$, $F=(\frac{\partial\vec\Psi}{\partial u}|\frac{\partial\vec\Psi}{\partial v})$, $G=\|\frac{\partial\vec\Psi}{\partial v}\|^2$ (35). Тоді за (27) і (28)
$$D=\sqrt{EG-F^2}=\sqrt{A^2+B^2+C^2}.\qquad\text{(IV, 10; 36), (IV, 10; 37)}$$
Тест `test_eq34_37_two_formulas_for_density`.

**Поверхневий інтеграл.** Міра $dS=D(u)\,du$ на $\mathcal O$ — міра Радона, і для $\vec f$ на $E$ за означенням
$$\int\vec f\,dS=\int_{\mathcal O}\vec f(\Psi(u))\,D(u)\,du.\qquad\text{(IV, 10; 38)}$$
Якщо $\Psi$ власне щодо $dS$, це інтеграл за образом $\Psi(dS)$ на $E$. Для еквівалентних $\Psi_1,\Psi_2$ образи збігаються: $\Psi_1(dS_1)=\Psi_2(H(dS_1))=\Psi_2(dS_2)$.

Для многовиду, який не покривається однією картою, міри з карт треба склеїти.

> [!thm] Теорема 107 · с. 764–765 · *The area measure on a manifold*
> Нехай $H\colon V\to E$ — відображення класу $C^1$ многовиду $V$ розмірності $n$ і класу $C^1$ у евклідів афінний простір. Для карти $\Phi\colon\mathcal O\to\Phi(\mathcal O)\subset V$ нехай $dS_\Phi=D(u)\,du$ — міра (29) для $H\circ\Phi$. Тоді на $V$ існує єдина міра $dS\ge0$, що збігається з $\Phi(dS_\Phi)$ на кожній $\Phi(\mathcal O)$. Вона зветься **мірою $n$-площі**; площа $A\subset V$ — це $\int_AdS$. Зокрема, це стосується многовиду $V\subset E$ з $H=\mathrm{id}$.
>
> *Спирається на:* [[#^thm-106|теорема 106]] · [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures|склеювання мір (теорема 17)]] · [[an.03.09 Differentiable manifolds#^cor-transition|переходи між картами]] · [[an.03.09 Differentiable manifolds#^def-abstract|абстрактний многовид]]

^thm-107

> [!proof]- Доведення
> 1. **Перетин карт:** на $\Omega=\Phi_1(\mathcal O_1)\cap\Phi_2(\mathcal O_2)$ перехід $H_{1,2}=\Phi_2^{-1}\circ\Phi_1$ — $C^1$-дифеоморфізм — *[[an.03.09 Differentiable manifolds#^cor-transition|наслідок 1 теореми 33 гл. III]]*.
> 2. **Узгодженість:** за (32) і наслідком 1 теореми 102 $H_{1,2}(dS_{\Phi_1})=dS_{\Phi_2}$, тож $\Phi_1(dS_{\Phi_1})=\Phi_2(dS_{\Phi_2})$ на $\Omega$.
> 3. **Склеювання:** узгоджені міри на відкритому покритті визначають єдину міру Радона на $V$ — *[[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures|теорема 17]]*. ∎

^proof-107

**Зауваження Шварца.** При $n=1$ маємо $D(t)=\|\overrightarrow{M'}(t)\|$ — знову довжина. Але довжина має сенс у довільному метричному просторі, а $n$-площа при $n>1$ у цій теорії — лише в евклідовому, бо потрібен скалярний добуток. При $n=N$ і $H=\mathrm{id}$ виходить об'єм. При $n=0$ многовид — множина ізольованих точок, а 0-площа — їхня кількість.

Якщо $\xi\colon\Omega\to E$ не ін'єктивне і $n=N$, площа частини $A$ — це об'єм образу з урахуванням кратності:
$$\int_A|\det\xi'(t)|\,dt=\int_{\xi(A)}\nu(x)\,dx.\qquad\text{(IV, 10; 38}_2)$$

> [!verify] с. 760–766, (IV, 10; 29)–(38₂)
> У (38₂) за текстом $\nu(x)$ — кількість точок **$\Omega$** з образом $x$. Для $A\ne\Omega$ це дає забагато: при $\xi(t)=t^2$ на $]-1,1[$ і $A=\,]0,1[$ ліворуч 1, а праворуч було б 2. Рахувати треба прообрази в $A$, тобто застосувати (23₂) до $\vec f(\xi)1_A$. Звірте формулювання; тест `test_remark_38_2_multiplicity_counts_preimages_in_a`. Ще звірте знаки в (34).

^verify-p760

### Чому не вписані многогранники: «чобіт» Шварца

Чому площу не означити як довжину — через вписані многогранники? У нашій книзі це лише натяк («не будемо будувати загальну теорію»), а приклад належить іншому Шварцу — Герману Амандусу.

> [!counterex] «Чобіт» (*Schwarz lantern*)
> У циліндр радіуса 1 і висоти 1 впишемо $2mn$ трикутників: $m$ поясів, на кожному колі $n$ вершин, сусідні кола повернуто на $\pi/n$. Площа многогранника —
> $$S_{m,n}=2mn\sin\frac\pi n\,\sqrt{\frac1{m^2}+\left(1-\cos\frac\pi n\right)^2}.$$
> При $m=n\to\infty$ маємо $S\to2\pi$, правильну площу. При $m=n^2$ границя $2\pi\sqrt{1+\pi^4/4}\approx31{,}6$, а при $m=n^3$ — нескінченність. Супремум площ вписаних многогранників нескінченний.

^ex-lantern

![[an.04.10-lantern.webp]]

Для кривої хорда між близькими точками близька за напрямом до дотичної. А трикутник із трьома близькими вершинами на поверхні може бути майже **перпендикулярним** до дотичної площини, якщо він дуже тупий. Площа наближає правильну, лише коли сходяться й нормалі. Тест `test_lantern_formula_and_limits`.

### Наслідки теореми 107 (с. 766–767)

> [!thm] Наслідки 1–3 теореми 107 · с. 766–767 · *Scaling; finiteness; null submanifolds*
> **1.** Подібність з коефіцієнтом $k$ множить $n$-площі на $|k|^n$. **2.** Якщо многовид $V\subset E$ класу $C^1$ замкнений в $E$, то $n$-площа кожної обмеженої $dS$-вимірної частини скінченна; зокрема, замкнений обмежений многовид має скінченну площу. **3.** Якщо $V$ зліченний на нескінченності, а $W$ — його підмноговид класу $C^1$ розмірності $<n$, то $n$-площа $W$ дорівнює нулю.
>
> *Спирається на:* [[#^thm-107|теорема 107]] · [[#^cor-102-2-1|наслідок 1 теореми 102₂]] · [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact|теорема 23 гл. II]]

^cor-107

> [!proof]- Доведення
> 1. **Подібність** множить скалярні добутки на $k^2$, тому визначник Грама — на $k^{2n}$, а $D$ — на $|k|^n$.
> 2. **Скінченність:** замикання $\bar A$ у $V$ замкнене і в $E$, бо $V$ замкнений. Воно обмежене, отже компактне — *[[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact|теорема 23 гл. II]]*. Міра Радона компакта скінченна.
> 3. **Підмноговид:** у карті $\Phi^{-1}(W)$ — підмноговид $\mathbb R^n$ розмірності $<n$, нульовий за $du$, а отже й за $D\,du$ — *[[#^cor-102-2-1|наслідок 1 теореми 102₂]]*. Далі — зліченне об'єднання карт. ∎ Тест `test_cor1_similarity`.

^proof-cor-107

Замкненість у наслідку 2 потрібна. Графік $y=\sin(1/x)$, $0<x<1$ — обмежений $C^\infty$-многовид нескінченної довжини; він не замкнений біля осі $y$.

### Приклад 1: площа сфери (с. 767–768)

Карта $\Phi(\theta,\varphi)$ — сферичні координати при $r=R$ (39). Вона пропускає півмеридіан. Це об'єднання півкола (розмірність 1) і двох полюсів (розмірність 0), тож за наслідком 3 його площа нульова: одна карта «майже вся» сфера. Вектори $\partial\vec\Phi/\partial\theta$ і $\partial\vec\Phi/\partial\varphi$ ортогональні, з довжинами $R$ і $R\sin\theta$, тому
$$S(A)=\iint_{\Phi^{-1}(A)}R^2\sin\theta\,d\theta\,d\varphi,\qquad S=4\pi R^2.\qquad\text{(IV, 10; 40), (IV, 10; 41)}$$

Підстановка $z=R\cos\theta$ дає більше, ніж Шварц пише: $dS=R\,dz\,d\varphi$. Це **теорема Архімеда**: площа поясу між двома паралельними площинами дорівнює $2\pi Rh$ і залежить лише від висоти. Тести `test_eq40_41_sphere`, `test_archimedes_zone`.

![[an.04.10-archimedes.webp]]

### Приклад 2: тілесний кут (с. 768–770)

Під яким кутом із точки $O$ видно гіперповерхню? Нехай $\xi(M)=m$ — точка, в якій півпряма $OM$ перетинає одиничну сферу з центром $O$.

> [!def] Тілесний кут · с. 768–769 · *Solid angle*
> Нехай $H\colon V\to E$ — параметрична гіперповерхня класу $C^1$, образ якої не містить $O$. **Тілесний кут**, під яким її видно з $O$, — це $(N-1)$-площа параметричного многовиду $\xi\circ H$. Відповідна міра на $V$ позначається $d\omega$.
>
> *Спирається на:* [[#^thm-107|теорема 107]]

^def-solid-angle

Кут **абсолютний**: частини поверхні, що закривають одна одну, додаються, а не взаємно знищуються.

> [!thm] Формула тілесного кута · с. 769–770, (IV, 10; 47)–(48) · *Solid angle formula*
> $$d\omega=\frac{\cos\theta}{r^{N-1}}\,dS,\qquad\Omega=\int_V\frac{\cos\theta}{r^{N-1}}\,dS,$$
> де $r=OM$, а $\theta$ — гострий кут між $OM$ і нормаллю до гіперповерхні в точці $M$.
>
> *Спирається на:* [[#^def-solid-angle|тілесний кут]] · [[#^thm-105|теорема 105]] · [[#^cor-107|наслідок 1 теореми 107]]

^thm-solid-angle

> [!proof]- Доведення
> 1. **Зручна система координат:** вісь $x_N$ напрямлена вздовж $OM_0$. Формули $y_i=x_i/r$ (42) дають $dy_i=\dfrac{dx_i}r-\dfrac{x_i}{r^2}dr$, $dr=\sum\dfrac{x_j}rdx_j$ (43).
> 2. **Похідна в $M_0$:** тут $x_1=\dots=x_{N-1}=0$, $x_N=r_0$, $dr=dx_N$. Тому $dy_i=dx_i/r_0$ для $i<N$ і $dy_N=0$ (44). Отже, $\xi'(M_0)$ — ортогональна проєкція на гіперплощину, перпендикулярну до $OM_0$, а потім гомотетія з коефіцієнтом $1/r_0$.
> 3. **Множники площі:** проєкція множить $(N-1)$-площу дотичного паралелепіпеда на $\cos\theta_0$ — *[[#^thm-105|теорема 105]]*, гомотетія — на $1/r_0^{N-1}$ — *[[#^cor-107|наслідок 1]]*.
> 4. **Інтеграл:** $\Delta(u)=\dfrac{\cos\theta}{r^{N-1}}D(u)$ (45). Переносимо з карт на $V$ — *(46)–(48)*. ∎ Тести `test_eq44_derivative_of_central_projection`, `test_eq48_solid_angle_two_ways`, `test_solid_angle_cube_face`.

^proof-solid-angle

![[an.04.10-solid-angle.webp]]

Кулю радіуса 1 з точки на відстані $d>1$ видно під «кутом диска» $2\pi\left(1-\sqrt{1-1/d^2}\right)$. Але для **сфери** як поверхні формула (48) дає вдвічі більше: промінь перетинає її двічі. Зі знаком (алгебраїчний кут) вийшов би нуль — це закон Гауса для заряду поза поверхнею. Тест `test_solid_angle_absolute_vs_signed`.

### Об'єми через поверхневі інтеграли. Теорема 108 (с. 770–774)

Розріжемо область гіперповерхнями $\Sigma_w$ і проінтегруємо спершу по кожній з них, потім за $w$. Нехай $\Phi\colon\mathcal O\to\Omega$ — $C^1$-дифеоморфізм, $u=(v,w)$, $w=u_N$, а $\Sigma_w=\{\Phi(v,w)\}$. Якобіан — об'єм паралелепіпеда на $\partial\vec\Phi/\partial u_i$. За [[#^thm-104|теоремою 104]] це площа основи $D(v,w)$ на висоту, тобто на проєкцію $\partial\vec\Phi/\partial w$ на нормаль $\vec\nu$:
$$\int_\Omega\vec f\,dx=\int dw\int_{\Sigma_w}\vec f(x)\left|\Big(\frac{\overrightarrow{\partial\Phi}}{\partial w}\Big|\vec\nu\Big)\right|dS.\qquad\text{(IV, 10; 50)–(52)}$$

> [!thm] Теорема 108 · с. 773–774, (IV, 10; 56) · *Integration over level sets (coarea formula)*
> Нехай $\Omega$ — відкрита множина евклідового афінного простору, $h\colon\Omega\to\mathbb R$ класу $C^1$ і $h'\ne0$ у кожній точці, $\Sigma_w=\{h=w\}$. Якщо $\vec f$ зі значеннями в банаховому $\vec F$ інтегровна за $dx$, то для майже всіх $w$ функція $\vec f/\|\overrightarrow{\operatorname{grad}}h\|$ інтегровна на $\Sigma_w$ за $dS$, цей інтеграл інтегровний за $w$ і
> $$\int_\Omega\vec f(x)\,dx=\int dw\int_{\Sigma_w}\frac{\vec f(x)}{\|\overrightarrow{\operatorname{grad}}h(x)\|}\,dS.\qquad\text{(IV, 10; 56)}$$
> Для вимірної $f\ge0$ обидві частини рівні завжди (можливо, $+\infty$).
>
> *Спирається на:* [[#^thm-104|теорема 104]] · [[#^cor-102-2|наслідок 2 теореми 102]] · [[an.04.08 Product of measures. Multiple integrals#^thm-77|теорема Фубіні]] · [[an.03.08 Implicit function theorem#^thm-implicit|теорема про неявну функцію]] · [[an.04.02 Radon measures on a locally compact space#^thm-partition|розбиття одиниці]]

^thm-108

> [!proof]- Доведення
> 1. **Локальні координати:** нехай $\partial h/\partial x_N(a)\ne0$. В околі $\Omega_a$ рівняння $h(x)=w$ розв'язується: $x_N=g(x_1,\dots,x_{N-1},w)$, $\dfrac{\partial g}{\partial w}=\dfrac1{\partial h/\partial x_N}$ — *[[an.03.08 Implicit function theorem#^thm-implicit|теорема 28 гл. III]]*. Відображення $\Phi(v,w)=(v,g(v,w))$ (53) — $C^1$-дифеоморфізм, а його поверхні $w=\text{const}$ — рівні $h$.
> 2. **Висота:** $\partial\vec\Phi/\partial w=\dfrac{\partial g}{\partial w}\vec e_N$, а $\vec\nu=\pm\overrightarrow{\operatorname{grad}}h/\|\overrightarrow{\operatorname{grad}}h\|$ — *[[an.03.09 Differentiable manifolds#^thm-tangent|градієнт нормальний до рівня]]*. Тому
> $$\left|\Big(\frac{\overrightarrow{\partial\Phi}}{\partial w}\Big|\vec\nu\Big)\right|=\frac1{|\partial h/\partial x_N|}\cdot\frac{|\partial h/\partial x_N|}{\|\overrightarrow{\operatorname{grad}}h\|}=\frac1{\|\overrightarrow{\operatorname{grad}}h\|}.\qquad\text{(IV, 10; 54)}$$
> 3. **Локальна формула (55):** підставляємо в (52). Відповідь уже не залежить від вибраних координат.
> 4. **Глобально:** компактний носій покриваємо скінченною кількістю $\Omega_a$ і додаємо з [[an.04.02 Radon measures on a locally compact space#^thm-partition|розбиттям одиниці]]. Для інтегровних і для невід'ємних вимірних функцій — перехід до границі, як у теоремі Фубіні. ∎ Тести `test_thm108_coarea_quadratic`, `test_thm108_without_gradient_factor_fails`.

^proof-108

Наочно: відстань по нормалі між рівнями $w$ і $w+dw$ — це $d\nu=dw/\|\overrightarrow{\operatorname{grad}}h\|$, і $dx=dS\,d\nu$. Де функція крута, там шари тонкі.

![[an.04.10-coarea.svg]]

> [!gap] Де тут пастки
> **Нулі градієнта.** Умова $h'\ne0$ суттєва: для сталої $h$ ліва частина додатна, а праворуч $w$ пробігає одну точку. Якщо ж критичні точки утворюють нульову множину, її можна викинути з $\Omega$ — так роблять із центром кулі в наслідку 1.
>
> **Перехід до границі** в кроці 4 Шварц лише згадує. Зручний шлях: обидві частини (56) для $f\ge0$ — це міри на $\Omega$ як функції $f$. Вони збігаються на неперервних функціях з компактним носієм, отже, рівні.
>
> **Сучасна назва** — *coarea formula* (Кронрод, Федерер): $\int f\,\|\nabla h\|\,dx=\int dw\int_{\{h=w\}}f\,dS$. У такому записі ділення немає, і формула правильна для будь-якої ліпшицевої $h$.

^gap-108

### Радіальні функції, площа сфери й об'єм кулі в $\mathbb R^N$ (с. 774–777)

Для $h=r=\|x-O\|$ градієнт — одиничний вектор уздовж радіуса, і множник зникає.

> [!thm] Наслідки 1–2 теореми 108 · с. 774–775, (IV, 10; 57)–(58) · *Integration in spherical shells; radial functions*
> **1.** Для інтегровної $\vec f$ на $E$: $\displaystyle\int_E\vec f\,dx=\int_0^{\infty}dr\int_{\Sigma_r}\vec f\,dS$, де $\Sigma_r$ — сфера радіуса $r$ з центром $O$. **2.** Нехай $S_N$ — площа одиничної сфери в $E$. Функція $x\mapsto\vec f(r(x))$ інтегровна на $E$ тоді й лише тоді, коли $t^{N-1}\vec f(t)$ інтегровна на $\mathbb R_+$, і
> $$\int_E\vec f(r)\,dx=S_N\int_0^\infty\vec f(t)\,t^{N-1}\,dt.\qquad\text{(IV, 10; 58)}$$
> Образ міри $dx$ при відображенні $r$ — це міра $S_N\,t^{N-1}\,dt$.
>
> *Спирається на:* [[#^thm-108|теорема 108]] · [[#^cor-107|наслідок 1 теореми 107]] · [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]

^cor-108-2

> [!proof]- Доведення
> 1. **Наслідок 1:** теорема 108 для $\Omega=E\setminus\{O\}$, $h=r$, $\|\overrightarrow{\operatorname{grad}}r\|=1$; точка $O$ має міру нуль.
> 2. **Радіальна неперервна $f$ з компактним носієм:** на $\Sigma_r$ вона стала, а площа $\Sigma_r$ — це $S_Nr^{N-1}$ — *[[#^cor-107|подібність]]*. Маємо (58) для таких $f$, тобто твердження про образ міри.
> 3. **Довільна $\vec f$:** інтегровність щодо образу й щодо міри з густиною — *[[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]*. ∎

^proof-cor-108-2

Формула (58) працює і в зворотному напрямі. Якщо для однієї функції відомі обидва інтеграли, з них знаходять $S_N$. Для $f(t)=e^{-t^2}$ ліва частина — $\pi^{N/2}$ (добуток одновимірних), тож
$$S_N=\frac{\pi^{N/2}}{\int_0^\infty e^{-t^2}t^{N-1}dt}=\frac{2\pi^{N/2}}{\Gamma(N/2)}:\qquad 2,\ 2\pi,\ 4\pi,\ 2\pi^2,\ \tfrac83\pi^2,\ \pi^3,\dots$$
Тест `test_cor2_sphere_areas_from_gaussian`.

> [!thm] Наслідки 3–4 теореми 108 · с. 776–777 · *Volume of a ball; power singularities*
> **3.** Об'єм кулі радіуса $R$ дорівнює $S_N\dfrac{R^N}N$. **4.** $\displaystyle\int_{r\le1}\frac{dx}{r^\alpha}<\infty$ ⇔ $\alpha<N$; $\displaystyle\int_{r\ge1}\frac{dx}{r^\alpha}<\infty$ ⇔ $\alpha>N$.
>
> *Спирається на:* [[#^cor-108-2|наслідок 2]] · [[an.04.09 Radon measures on the real line#^cor-97|наслідок 1 теореми 97]]

^cor-108-4

Обидва виводяться з (58): у третьому $f$ — характеристична функція $[0,R]$, у четвертому інтеграл зводиться до $\int t^{N-1-\alpha}\,dt$, і поріг $\alpha-N+1=1$ уже відомий ([[an.04.09 Radon measures on the real line#^cor-97|наслідок 1 теореми 97]]). Геометрично об'єм кулі — первісна площі сфери: $\frac{d}{dR}\operatorname{vol}=S_NR^{N-1}$. Тести `test_cor3_ball_volumes`, `test_cor4_power_singularity`.

> [!verify] с. 768–777, (IV, 10; 42)–(58)
> Звірте: (45)–(48) — степінь $r^{N-1}$; (49) — у тексті формула заміни позначена «(IV, 9; 76)», хоча це (IV, 10; 1); (54); умови теореми 108. На с. 776 ліворуч надруковано «$\int\!\!\int\dots\int\vec f(r)\,dr$» по $E$ — мало бути $dx$. Список $S_4=2\pi^2$, $S_5=\tfrac83\pi^2$, $S_6=\pi^3$ і об'ємів $\tfrac12\pi^2R^4$, $\tfrac8{15}\pi^2R^5$, $\tfrac16\pi^3R^6$ ми перевірили тестом.

^verify-p770

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| теорема 102 | $\xi$ ін'єктивне | $t\mapsto t^2$ на $]-1,1[$: $2\ne1$ (12); правильно — з кратністю $\nu$ (23₂) |
| теорема 102 | модуль якобіана | $\xi(t)=-t$: без модуля $\int f\,dx=-\int f(-t)\,dt$ |
| наслідок 5 | лінійність | $\xi(t)=t^3$ на $]0,1[$: відношення мір залежить від множини, а не одне й те саме |
| наслідок 6 | $A$ стягується до $a$ | для $t\mapsto t^3$ і $A=\,]0,1[$ відношення 1, а $\xi'(0)=0$ |
| наслідок 1 до 102₂ | клас $C^1$ | крива Пеано лише неперервна, а її образ — цілий квадрат |
| той самий наслідок | $\dim V\le n-1$ | $V=\mathbb R^n$, $H=\mathrm{id}$ — образ нескінченної міри |
| теорема 103 | система **ортонормована** | $y_i=ix_i$: «об'єм» множиться на $n!$ |
| (28) | сума за $i<j$ | за всіма парами — $2S^2$ |
| рівність Адамара | ребра ненульові | $0,\ (1,0,0),\ (1,1,0)$: $0=0$ без ортогональності |
| (30), теорема 106 | $H$ бієктивне | $u\mapsto u^2$ на $]-1,1[$: площу пораховано двічі |
| означення площі | інтеграл, а не многогранники | [[#^ex-lantern|«чобіт» Шварца]]: $S_{m,n}\to\infty$ |
| наслідок 2 до 107 | $V$ замкнений | $y=\sin(1/x)$ на $]0,1[$: обмежена крива нескінченної довжини |
| теорема 108 | $h'\ne0$ | $h=\text{const}$: ліворуч об'єм, праворуч 0 |
| теорема 108 | множник $1/\|\operatorname{grad}h\|$ | $h=2x$ на $[0,1]^2$: без нього 2 замість 1 |
| (48) | кут абсолютний | сфера ззовні: подвійний кут диска, а не 0 |
| теорема 105 | плоска множина | півсфера радіуса 1: площа $2\pi$, проєкція $\pi$, єдиного $\theta$ немає |

## Застосування

### ML і глибоке навчання

> [!app] Нормалізуючі потоки (*normalizing flows*)
> Модель перетворює простий шум $z\sim p_Z$ оборотною мережею $x=\xi(z)$. За наслідком 1 густина виходу
> $$\log p_X(x)=\log p_Z(z)-\log|\det\xi'(z)|.$$
> Навчання — максимізація цього виразу, тож архітектуру добирають так, щоб якобіан рахувався дешево. Шар *coupling* (RealNVP) лишає частину координат без змін і масштабує решту. Його матриця Якобі трикутна, визначник — добуток діагоналі. Це той самий прийом, що в доведенні теореми 102: складний дифеоморфізм розкладають на відображення, які зберігають частину координат.

> [!app] Визначник як міра різноманітності
> *Determinantal point process* вибирає підмножину $S$ з імовірністю, пропорційною $\det((X_i|X_j))_{i,j\in S}$. За (26) це квадрат $|S|$-мірного об'єму на векторах ознак. Схожі об'єкти дають сплющений паралелепіпед і малу ймовірність. За Адамаром при фіксованих довжинах найімовірніші ортогональні, тобто найрізноманітніші набори. D-оптимальний план експерименту так само максимізує $\det X^\top X$.

### Scientific ML і чисельні методи

> [!app] Скінченні елементи
> Інтеграли по криволінійному елементу сітки рахують на еталонному трикутнику чи квадраті: $\int_{\xi(\hat T)}f\,dx=\int_{\hat T}f(\xi(t))\,|\det\xi'(t)|\,dt$. Знак і величина якобіана у вузлах квадратури — стандартний контроль якості сітки. Якщо $\det\xi'$ міняє знак, елемент «вивернутий», відображення не ін'єктивне, і формула (1) рахує частину області кілька разів — саме про це (23₂).

### Ймовірність і статистика

> [!app] Концентрація міри у високій розмірності
> Гомотетія множить об'єм на $k^n$ (наслідок 5). Тому частка об'єму кулі в шарі $0{,}9\le r\le1$ дорівнює $1-0{,}9^n$, і вже при $n=50$ це понад 99 %. Звідси «прокляття розмірності»: рівномірно вибрані точки майже всі лежать біля поверхні, а гауссовий вектор — біля сфери радіуса $\sqrt n$, бо густина його довжини пропорційна $r^{n-1}e^{-r^2/2}$ (множник $r^{n-1}$ — якобіан).

> [!app] Перепараметризація в баєсівському виведенні
> Семплери працюють без обмежень, тож дисперсію $\sigma>0$ замінюють на $u=\ln\sigma$. Густина при цьому множиться на $|d\sigma/du|=e^u$. Забути цей доданок $u$ у логарифмі густини — типова помилка: семплер сходиться, але до іншого розподілу.

### Фізика

> [!app] Елемент об'єму й кутова густина
> Множник $r^2\sin\theta$ з (20) стоїть у кожному інтегралі зі сферичною симетрією. Імовірність знайти електрон атома водню на відстані $r$ — це $4\pi r^2|\psi(r)|^2$, а не $|\psi|^2$. Через це найімовірніша відстань в основному стані — борівський радіус, хоча $|\psi|^2$ найбільша в ядрі.

### Комп'ютерна графіка

> [!app] Закон косинусів Ламберта
> Пучок світла, що освітлює похилу площадку, «бачить» лише її проєкцію, площа якої множиться на $\cos\theta$ (теорема 105). Тому освітленість пропорційна $(\vec n|\vec l)$ — перший рядок будь-якого шейдера. А площу трикутника сітки рахують через (28): половина довжини векторного добутку — це і є $\tfrac12\sqrt{\det}$ Грама.

> [!app] Рендеринг і тілесний кут
> Рівняння рендерингу інтегрує світло за напрямами $d\omega$, а площадки світильників задано на поверхнях. Перехід між ними — формула (47): $d\omega=\cos\theta\,dS/r^2$. Без цього множника метод Монте-Карло дає зміщену яскравість. А рівномірну точку на сфері отримують за Архімедом: $z$ рівномірне на $[-1,1]$, $\varphi$ — на $[0,2\pi]$.

### Статистична фізика

> [!app] Мікроканонічний ансамбль
> Ізольована система з енергією $H(x)=E$ живе на поверхні рівня у фазовому просторі. Кількість станів у шарі $E\le H\le E+dE$ за теоремою 108 дорівнює $dE\int_{H=E}\dfrac{dS}{\|\nabla H\|}$. Тому інваріантна міра на поверхні енергії — не площа $dS$, а $dS/\|\nabla H\|$: там, де градієнт малий, система проводить більше часу.

### Обробка зображень

> [!app] Повна варіація
> Формула коплощі з $f=\|\nabla h\|$ каже: $\int\|\nabla h\|\,dx=\int\operatorname{length}\{h=w\}\,dw$. Ліворуч — повна варіація зображення $h$, праворуч — сумарна довжина його ліній рівня. Тому згладжування з TV-штрафом (Рудін — Ошер — Фатемі) прибирає шум, що має безліч дрібних контурів, але зберігає різкі краї.

### Аналіз

> [!app] Особливості ядер
> Наслідок 4 — перша перевірка для інтегральних операторів. Ньютонів потенціал $1/r$ у $\mathbb R^3$ локально інтегровний ($1<3$), поле $1/r^2$ — теж, а другі похідні $\sim1/r^3$ — уже ні: там потрібне [[an.04.09 Radon measures on the real line#^def-pv|головне значення]]. Той самий поріг визначає, коли дискретизація нейрооператора з сингулярним ядром має границю.


> [!app] Інтегральні рівняння Фредгольма
> Розв'язок $u-\lambda\int K(x,y)u(y)\,dy=f$ Фредгольм записав часткою двох рядів, коефіцієнти яких — інтеграли визначників порядку $n$ з $K(x_i,x_j)$, поділені на $n!$. Нерівність Адамара дає $|\det|\le n^{n/2}\|K\|_\infty^n$, а $n^{n/2}/n!$ спадає швидше за будь-яку геометричну прогресію. Тому ряди збігаються при всіх $\lambda$.

## Термінологія

| uk | en | ru (переклад Шварца) | fr |
|---|---|---|---|
| заміна змінних | change of variables | замена переменных | changement de variables |
| якобіан | Jacobian (determinant) | якобиан | jacobien |
| кратний інтеграл | multiple integral | кратный интеграл | intégrale multiple |
| $n$-паралелепіпед | $n$-parallelepiped | $n$-параллелепипед | $n$-parallélépipède |
| рівномірно стягуватися до точки | shrink uniformly to a point | равномерно стягиваться | tendre uniformément vers un point |
| полярні координати (також у просторі) | polar, spherical coordinates | полярные координаты | coordonnées polaires, sphériques |
| кратність, кількість прообразів | multiplicity (Banach indicatrix) | число точек прообраза | multiplicité |
| основна теорема вимірювання об'ємів | fundamental theorem of volume measurement | основная теорема измерения объемов | théorème fondamental de la mesure des volumes |
| $n$-мірна площа | $n$-dimensional area | $n$-мерная площадь | aire $n$-dimensionnelle |
| визначник Грама | Gram determinant | (без назви) | déterminant de Gram |
| нерівність Адамара | Hadamard's inequality | неравенство Адамара | inégalité d'Hadamard |
| параметричний многовид | parametrized manifold | параметрическое многообразие | variété paramétrée |
| поверхневий інтеграл | surface integral | поверхностный интеграл | intégrale de surface |
| тілесний кут | solid angle | телесный угол | angle solide |
| формула коплощі | coarea formula | (без назви) | formule de la co-aire |

> [!verify] Термінологія
> Зі скану: «замена переменных в кратных интегралах», «равномерно стягивающимся», «полярных координат в трехмерном пространстве», «основная теорема измерения объемов», «$n$-мерная площадь, или $n$-площадь», «тождества Лагранжа». «параметрического многообразия», «телесный угол», «поверхностных интегралов». Назви «визначник Грама», «кратність», «збірка Вітні», «коплоща» — наші. Французькі терміни теж наші, без звірки з оригіналом.

^verify-terms

## Код і тести

- `src/mathkit/core/change_of_variables.py`:
  - теорема 102: `jac_det`, `integral_box`, `pulled_back`, `change_of_variables`;
  - координати: `polar`, `spherical`, `spherical_frame`, `spherical_partials` ((19)), `hyperspherical`, `hyperspherical_jacobian`;
  - кратність: `square_counterexample`, `oriented_square`, `multiplicity_1d`, `area_formula_1d` ((23₂));
  - наслідки 5–6: `mc_measure`, `linear_image_indicator`, `parallelepiped_volume`, `ratio_to_jacobian`, `ratio_error_bound`;
  - теорема 102₂: `cusp_map`, `cusp_jacobian`, `cusp_critical_image`, `cusp_preimage_count`, `image_cover_measure`;
  - теореми 103–105: `frame_change`, `gram_matrix`, `n_area`, `lagrange_sum`, `cauchy_binet_sum`, `base_and_height`, `hadamard_bound`, `projection_area_factor`, `project_onto_hyperplane`;
  - задачі: `ball_volume`, `ball_volume_recursive`, `sphere_area`, `gaussian_integral_polar`, `triangle_area`, `ellipsoid_volume`.
- `src/mathkit/core/surface_integrals.py`:
  - площа: `area_density` (29), `surface_area` (30), `surface_integral` (38), `first_form` (35), `normal_components` (34);
  - карти: `sphere_chart`, `torus_chart`, `graph_chart`;
  - тілесний кут: `solid_angle` (48), `solid_angle_by_projection` (означення), `central_projection_derivative` (44);
  - теорема 108: `coarea_inner`, `radial_integral` (58); «чобіт»: `lantern_triangles`, `lantern_area`.
- Тести: `tests/theorems/test_an_04_10_change_of_variables.py` (32) і `test_an_04_10_surface_integrals.py` (26).
- Рисунки: `src/mathkit/figures/analysis/an_04_change_of_variables.py` (9) і `an_04_surface_integrals.py` (6).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/ChangeOfVariables.lean`
> - теорема 102 у формі наслідку 2: `Atlas.An0410.thm102` — у mathlib досить диференційовності й ін'єктивності на вимірній множині;
> - теорема 102₂: `Atlas.An0410.thm102_2`;
> - наслідки 4 і 5, гомотетія: `Atlas.An0410.cor4`, `Atlas.An0410.cor5`, `Atlas.An0410.homothety`;
> - полярні координати: `Atlas.An0410.polar`;
> - тотожність Лагранжа для $N=2,3$: `Atlas.An0410.lagrange2`, `Atlas.An0410.lagrange3`;
> - нерівність Адамара: `Atlas.An0410.hadamard` (довільне $n$, через форму об'єму) і `Atlas.An0410.hadamard2` ($2\times2$, елементарно).
>
> Частина 2: `Atlas.An0410.radial` — формула (58), де $S_N$ записано як $N\cdot\operatorname{vol}(B_1)$ (наслідок 3), `Atlas.An0410.radial_integrable` — її критерій інтегровності.
>
> Тотожності Лагранжа й Адамара для $2\times2$ доведено тут, решта — обгортки над теоремами mathlib. Загальна нерівність Адамара там зветься `Orientation.abs_volumeForm_apply_le`.

## Вправи

**1.** Обчисліть $\displaystyle\iint_{\mathbb R^2}e^{-(x^2+xy+y^2)}\,dx\,dy$.

> [!solution]-
> 1. **Виділяємо квадрат:** $x^2+xy+y^2=\left(x+\tfrac y2\right)^2+\tfrac34y^2$.
> 2. **Лінійна заміна** $u=x+\tfrac y2$, $v=\tfrac{\sqrt3}2y$ має визначник $\tfrac{\sqrt3}2$, тож $dx\,dy=\tfrac2{\sqrt3}\,du\,dv$ — *[[#^cor-102-5|наслідок 5]]*.
> 3. **Гауссів інтеграл:** $\iint e^{-u^2-v^2}du\,dv=\pi$ — *[[#^thm-polar|полярні координати]]*. Відповідь: $\dfrac{2\pi}{\sqrt3}$. ∎ Тест `test_exercise1_quadratic_form_gaussian`.

**2.** Наскільки великим може бути $|\det|$ матриці порядку $n$ з елементами $\pm1$? Перевірте для $n=4$, що оцінка досягається.

> [!solution]-
> 1. **Оцінка:** довжина кожного рядка $\sqrt n$, тож $|\det|\le n^{n/2}$ — *[[#^cor-hadamard|нерівність Адамара]]*.
> 2. **Рівність** ⇔ рядки попарно ортогональні. Для $n=4$ підходять рядки $(1,1,1,1)$, $(1,-1,1,-1)$, $(1,1,-1,-1)$, $(1,-1,-1,1)$: $|\det|=16=4^{2}$. ∎ Тест `test_exercise_hadamard_equality_orthogonal`.

**3.** Перевірте (23₂) для $\xi(z)=z^2$ на крузі $|z|<1$ ($\mathbb C=\mathbb R^2$) і $f=1$.

> [!solution]-
> 1. **Якобіан:** для голоморфної функції $\det\xi'=|\xi'(z)|^2=4|z|^2$ — *множення на комплексне число $w$ розтягує площі в $|w|^2$ разів*.
> 2. **Права частина:** $\int_0^{2\pi}\!\int_0^14r^2\cdot r\,dr\,d\varphi=2\pi$.
> 3. **Ліва:** кожне $x\ne0$ у крузі має два корені, $\nu=2$, тож $\int\nu\,dx=2\pi$. ∎ Тест `test_exercise3_square_of_complex_number`.

## Задачі

### Задача 1. Півкуля в полярних координатах

Обчисліть $\displaystyle\iint_{x^2+y^2\le1}\sqrt{1-x^2-y^2}\,dx\,dy$.

> [!solution]- Розв'язок
> 1. **Полярні координати:** $\int_0^{2\pi}d\varphi\int_0^1\sqrt{1-r^2}\,r\,dr$ — *[[#^thm-polar|(17)]]*.
> 2. **Внутрішній інтеграл:** $\left[-\tfrac13(1-r^2)^{3/2}\right]_0^1=\tfrac13$.
>
> **Відповідь:** $\dfrac{2\pi}3$ — об'єм півкулі. Тест `test_problem1_hemisphere_polar`.

^task-hemisphere

### Задача 2. Об'єм еліпсоїда

Знайдіть об'єм тіла $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1$.

> [!solution]- Розв'язок
> 1. **Лінійний образ кулі:** еліпсоїд — образ одиничної кулі при $\operatorname{diag}(a,b,c)$, $\Delta=abc$.
> 2. **Куля:** $\int_0^1r^2dr\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\varphi=\tfrac{4\pi}3$ — *[[#^thm-spherical|(20)]]*.
>
> **Відповідь:** $\tfrac43\pi abc$ — *[[#^cor-102-5|наслідок 5]]*. Тест `test_problem2_ellipsoid_volume`.

^task-ellipsoid

### Задача 3. Об'єм кулі в $\mathbb R^n$

Знайдіть об'єм $\omega_n$ одиничної кулі в $\mathbb R^n$. При якому $n$ він найбільший?

> [!solution]- Розв'язок
> 1. **Рекурсія:** зафіксуємо останні дві координати на відстані $r$ від нуля. Зріз — куля в $\mathbb R^{n-2}$ радіуса $\sqrt{1-r^2}$ об'єму $\omega_{n-2}(1-r^2)^{(n-2)/2}$ — *Фубіні й [[#^cor-102-5|гомотетія]]*.
> 2. **Полярні координати в цих двох змінних:** $\omega_n=\omega_{n-2}\cdot2\pi\int_0^1(1-r^2)^{(n-2)/2}r\,dr=\dfrac{2\pi}n\,\omega_{n-2}$, $\omega_0=1$, $\omega_1=2$.
> 3. **Замкнена формула:** $\omega_n=\dfrac{\pi^{n/2}}{\Gamma(n/2+1)}$ — *та сама рекурсія й ті самі початкові значення*.
> 4. **Максимум:** $\omega_n/\omega_{n-2}=2\pi/n>1$ ⇔ $n\le6$. Тож серед парних найбільше $\omega_6\approx5{,}168$, серед непарних — $\omega_5\approx5{,}264$ (бо $2\pi/7<1$).
>
> **Відповідь:** $\omega_n=\pi^{n/2}/\Gamma(n/2+1)$, максимум при $n=5$, далі $\omega_n\to0$. Тест `test_problem3_ball_volume_peak`.
>
> ![[an.04.10-task-ball.svg]]

^task-ball

### Задача 4. Площа трикутника в просторі

Знайдіть площу трикутника з вершинами $(1,0,0)$, $(0,2,0)$, $(0,0,3)$ і площі його проєкцій на координатні площини.

> [!solution]- Розв'язок
> 1. **Ребра:** $\vec X=(-1,2,0)$, $\vec Y=(-1,0,3)$; $(\vec X|\vec X)=5$, $(\vec Y|\vec Y)=10$, $(\vec X|\vec Y)=1$.
> 2. **Площа:** $S=\tfrac12\sqrt{5\cdot10-1}=\tfrac72$ — *(27)*.
> 3. **Проєкції:** прямокутні трикутники з катетами $1,2$; $1,3$; $2,3$ — площі $1$, $\tfrac32$, $3$. Перевірка за (28): $1+\tfrac94+9=\tfrac{49}4=S^2$.
>
> **Відповідь:** $S=\tfrac72$; проєкції $1$, $\tfrac32$, $3$. Тест `test_problem4_triangle_area_3d`.

^task-triangle

### Задача 5. Область між гіперболами

Знайдіть площу області в першому квадранті, обмеженої кривими $xy=1$, $xy=2$, $y=x$, $y=3x$.

> [!solution]- Розв'язок
> 1. **Координати, що випрямляють межу:** $u=xy$, $v=y/x$. Область переходить у прямокутник $1\le u\le2$, $1\le v\le3$. Обернене відображення $x=\sqrt{u/v}$, $y=\sqrt{uv}$ — тож це $C^1$-дифеоморфізм відкритих областей.
> 2. **Якобіан простіше рахувати для прямого відображення:** $\dfrac{D(u,v)}{D(x,y)}=\begin{vmatrix}y&x\\-y/x^2&1/x\end{vmatrix}=\dfrac{2y}x=2v$. Тому $\left|\dfrac{D(x,y)}{D(u,v)}\right|=\dfrac1{2v}$ — *[[an.03.04 Chain rule#^cor-inverse|похідна оберненого]]*.
> 3. **Інтеграл:** $\int_1^2du\int_1^3\dfrac{dv}{2v}=\tfrac12\ln3$ — *[[#^cor-102-3|наслідок 3]]*.
>
> **Відповідь:** $\tfrac12\ln3\approx0{,}549$. Тест `test_problem5_hyperbolic_region`.

^task-hyperbolas

### Задача 6. Площа тора

Знайдіть площу тора, утвореного обертанням кола радіуса $r$ навколо осі, що лежить у його площині на відстані $R>r$ від центра.

> [!solution]- Розв'язок
> 1. **Карта:** $\Psi(a,b)=((R+r\cos b)\cos a,\ (R+r\cos b)\sin a,\ r\sin b)$, $0<a,b<2\pi$. Пропущено два кола — нульова площа — *[[#^cor-107|наслідок 3]]*.
> 2. **Густина:** похідні ортогональні, їхні довжини $R+r\cos b$ і $r$. Отже, $D=r(R+r\cos b)$.
> 3. **Інтеграл:** $2\pi\int_0^{2\pi}r(R+r\cos b)\,db=4\pi^2Rr$.
>
> **Відповідь:** $4\pi^2Rr=(2\pi R)(2\pi r)$ — довжина кола на шлях його центра (теорема Паппа — Гульдіна). Тест `test_problem_torus`.

^task-torus

### Задача 7. Параболічне дзеркало

Знайдіть площу частини параболоїда $z=x^2+y^2$ під площиною $z=1$.

> [!solution]- Розв'язок
> 1. **Полярні координати:** $\Psi(\rho,\varphi)=(\rho\cos\varphi,\rho\sin\varphi,\rho^2)$. Маємо $E=1+4\rho^2$, $F=0$, $G=\rho^2$, тож $D=\rho\sqrt{1+4\rho^2}$ — *(36)*.
> 2. **Інтеграл:** $2\pi\int_0^1\rho\sqrt{1+4\rho^2}\,d\rho=2\pi\left[\tfrac1{12}(1+4\rho^2)^{3/2}\right]_0^1$.
>
> **Відповідь:** $\dfrac\pi6(5\sqrt5-1)\approx5{,}33$. Тест `test_problem_paraboloid`.

^task-paraboloid

### Задача 8. Потенціал сферичної оболонки (Ньютон)

Знайдіть середнє значення $1/\|x-p\|$ по сфері $\|x\|=1$ у $\mathbb R^3$ як функцію від $\|p\|=d$.

> [!solution]- Розв'язок
> 1. **Вісь уздовж $p$:** $\|x-p\|^2=1+d^2-2dz$, а за Архімедом $dS=dz\,d\varphi$ — *(40)*.
> 2. **Інтеграл при $d>0$:** $\dfrac1{4\pi}\cdot2\pi\displaystyle\int_{-1}^1\frac{dz}{\sqrt{1+d^2-2dz}}=\frac{(1+d)-|1-d|}{2d}$.
>
> **Відповідь:** $1/\max(1,d)$. Усередині оболонки потенціал сталий, отже, сила нульова; зовні оболонка притягує так, ніби вся маса в центрі. Тест `test_problem_newton_shell`.

^task-shell

### Задача 9. Вікно Вівіані

Знайдіть площу частини сфери $x^2+y^2+z^2=1$, що лежить усередині циліндра $x^2+y^2\le x$.

> [!solution]- Розв'язок
> 1. **Графік:** $z=\pm\sqrt{1-\rho^2}$. Для графіка $D=\sqrt{1+z_x^2+z_y^2}=\dfrac1{\sqrt{1-\rho^2}}$ — *(37) з $C=1$*.
> 2. **Область у полярних координатах:** $0<\rho<\cos\varphi$, $|\varphi|<\pi/2$. Дві половини $z\gtrless0$ однакові:
> $$S=2\int_{-\pi/2}^{\pi/2}d\varphi\int_0^{\cos\varphi}\frac{\rho\,d\rho}{\sqrt{1-\rho^2}}=2\int_{-\pi/2}^{\pi/2}(1-|\sin\varphi|)\,d\varphi.$$
>
> **Відповідь:** $2\pi-4$. Пастка — модуль: $\sqrt{1-\cos^2\varphi}=|\sin\varphi|$; без нього вийде $2\pi$. Тест `test_problem_viviani`.
>
> ![[an.04.10-task-viviani.webp]]

^task-viviani

## Перевірка

- [ ] Формули й формулювання зі скану: [[#^verify-p742|с. 742–745]], [[#^verify-p750|с. 748–751]], [[#^verify-p751|с. 751–753]], [[#^verify-p757|(28)]], [[#^verify-p754|с. 754–759]], [[#^verify-p760|с. 760–766]], [[#^verify-p770|с. 768–777]], [[#^verify-terms|термінологія]].
- [ ] Кроки доведень: [[#^proof-102|теорема 102]], [[#^proof-102-2|теорема 102₂]], [[#^proof-103|теорема 103]], [[#^proof-104|теорема 104]], [[#^proof-hadamard|Адамар]], [[#^proof-105|теорема 105]], [[#^proof-106|106]], [[#^proof-107|107]], [[#^proof-solid-angle|тілесний кут]], [[#^proof-108|теорема 108]].
- [ ] Наші доповнення до доведень: [[#^gap-cor-5|випадок $\Delta=0$]], [[#^gap-102-2|пряме доведення 102₂]], [[#^gap-23-2|доведення (23₂)]], [[#^gap-hadamard|умова рівності й комплексний випадок]], [[#^gap-108|теорема 108]].
- [ ] Приклад [[#^ex-lantern|«чобіт» Шварца]] (не з книги). Вправи 1–3, задачі 1–9 (наші).

## Відкриті питання

- #q Інваріантність щодо зсувів характеризує $dx$ з точністю до множника. Чи доводить це Шварц далі в курсі, чи варто додати доведення самим (згортка з гладкою функцією)? Загальний випадок — міра Хаара.
- #q Повна теорема Сарда: для $\xi\colon\mathbb R^m\to\mathbb R^n$ при $m>n$ класу $C^1$ вже не досить, потрібно $C^{m-n+1}$ (контрприклад Вітні). Як виглядає цей контрприклад?
- #q Як означити $n$-площу довільної (не гладкої) множини? Міра Гаусдорфа; чи збігається вона з $dS$ на $C^1$-многовиді (*area formula* Федерера)?
