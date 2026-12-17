---
type: section
node: an.04.08
src: "schwartz-1 с. 657–682"
created: 2026-12-17
tags: [section]
---

# §04.08 Тензорний добуток мір. Кратні інтеграли

*Product of measures. Multiple integrals* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.07 Narrow convergence of Radon measures|§04.07]]

Джерело: Шварц, «Анализ», т. 1, с. 657–682. Сторінки: `uv run mathkit pages schwartz-1 657 682`. Нотатка в трьох частинах. **Частина 1** (с. 657–664): постановка задачі, існування і єдиність $\mu\otimes\nu$ (теореми 73–75), приклади, елементарні властивості, носій (теорема 76). **Частина 2** (с. 664–673): теореми Фубіні — Лебега (77) і Фубіні — Фату (78), наслідки 1–4, принцип Кавальєрі. **Частина 3** (с. 673–682): добуток $B(\vec f(x),\vec g(y))$ (теорема 79), міра прямокутника, кратні інтеграли й об'єми, широка збіжність тензорних добутків (теорема 80) і теорема Вейєрштрасса в $\mathbb R^n$ (80₂).

> [!en] In a nutshell
> Given Radon measures $\mu$ on $X$ and $\nu$ on $Y$ (locally compact, countable at infinity), there is a **unique** Radon measure $\lambda=\mu\otimes\nu$ on $X\times Y$ with $\lambda(u\otimes v)=\mu(u)\,\nu(v)$ for $u\in\mathscr C(X)$, $v\in\mathscr C(Y)$, where $(u\otimes v)(x,y)=u(x)v(y)$ (Theorem 73).
> - **Uniqueness** comes from a **density theorem** (Theorem 74): finite sums $\sum u_i\otimes v_i$ with supports in $H\times K$ are uniformly dense in $\mathscr C_{H_0\times K_0}(X\times Y)$. The proof uses partitions of unity: $\Phi=\sum\alpha_i(x)\beta_j(y)\varphi(x_i,y_j)$. With hat functions this is exactly bilinear interpolation.
> - **Existence** (Theorem 75): $\psi(x)=\int\varphi(x,y)\,d\nu(y)$ is continuous with compact support (by Theorem 66), and $\lambda(\varphi)=\int\psi\,d\mu$ is a Radon measure with $\|\lambda\|_{H\times K}\le\|\mu\|_H\|\nu\|_K$. Integrating in the other order gives a measure with the same values on $u\otimes v$, so by uniqueness the two orders agree for $\varphi\in\mathscr C(X\times Y)$ (IV, 8; 16).
> - **Examples and properties:** $\delta_{(a)}\otimes\delta_{(b)}=\delta_{(a,b)}$; atomic measures multiply atom by atom; $(\mu,\nu)\mapsto\mu\otimes\nu$ is bilinear (hence "tensor product"), preserves reality and positivity, and $\|\mu\otimes\nu\|\le\|\mu\|\|\nu\|$. **Theorem 76:** $\operatorname{supp}(\mu\otimes\nu)=\operatorname{supp}\mu\times\operatorname{supp}\nu$.
> - **Fubini–Lebesgue** (Theorem 77): for positive $\mu,\nu$ and a $(\mu\otimes\nu)$-integrable Banach-valued $\vec f$, the section $\vec f_x$ is $\nu$-integrable for $\mu$-a.e. $x$, $x\mapsto\int\vec f_x\,d\nu$ is $\mu$-integrable, and the double integral equals the iterated one, in either order. Integrability is essential: $(x^2-y^2)/(x^2+y^2)^2$ on $[0,1]^2$ has iterated integrals $\pm\pi/4$.
> - **Fubini–Tonelli** (Schwartz: *Fubini–Fatou*, Theorem 78): for measurable $f\ge0$ the iterated and double integrals agree in $[0,+\infty]$ with no integrability assumption. Corollaries: integrability can be tested on $\iint\|\vec f\|$ in any order; Cavalieri's principle $(\mu\otimes\nu)(A)=\int\nu(A(x))\,d\mu(x)$; a measurable set is null iff almost all its sections are null; sections of measurable functions are measurable.
> - **Theorem 79:** $\iint B(\vec f(x),\vec g(y))=B(\int\vec f,\int\vec g)$ for integrable $\vec f,\vec g$; $(\mu\otimes\nu)(A\times B)=\mu(A)\nu(B)$ with $0\cdot\infty=0$. The product is associative, which gives multiple integrals and Lebesgue measure on $\mathbb R^n$.
> - **Theorem 80:** $\mu_n\to\mu$, $\nu_n\to\nu$ narrowly ⇒ $\mu_n\otimes\nu_n\to\mu\otimes\nu$. With Landau polynomials this gives the **Weierstrass theorem** in $\mathbb R^n$ (80₂): continuous Banach-valued functions are uniform limits of polynomials on compacts, simultaneously with derivatives for $C^m$ functions.

## Навіщо цей розділ

Кратні інтеграли в курсах аналізу зазвичай будують «знизу»: площа прямокутника, суми Рімана на сітці, а потім довга технічна теорія вимірних множин на площині. Шварц іде іншим шляхом, у дусі всього розділу IV. Міра — це лінійна форма на неперервних функціях з компактним носієм. Тому [[Product measure|*тензорний добуток мір*]] $\mu\otimes\nu$ — це лінійна форма на $\mathscr C(X\times Y)$, однозначно визначена своїми значеннями на найпростіших функціях $u(x)v(y)$. «Площа прямокутника $=$ добуток довжин» стає окремим випадком формули $(\mu\otimes\nu)(u\otimes v)=\mu(u)\nu(v)$. Так само міра Лебега в $\mathbb R^n$ є тензорним добутком $dx_1\otimes\dots\otimes dx_n$.

Конструкція працює одразу для всіх мір Радона: атомарних, з густиною, змішаних, знакозмінних, комплексних. Ця загальність потрібна. У теорії ймовірностей $\mu\otimes\nu$ — закон пари *незалежних* величин. У фізиці добуток мір описує незалежні підсистеми і стани без кореляцій. У чисельному аналізі добуток квадратурних формул — двовимірна квадратура на сітці. В операторному навчанні (DeepONet) ідея «функція двох змінних ≈ сума добутків функцій однієї змінної» — це теорема густини 74.

Що варто винести:
1. $\mu\otimes\nu$ визначається значеннями на розкладних функціях $u\otimes v$. Їхні скінченні суми рівномірно щільні серед неперервних функцій з компактним носієм (теорема 74).
2. Побудова — повторним інтегруванням (теорема 75). Для $\varphi\in\mathscr C(X\times Y)$ порядок інтегрування не важливий: обидва порядки дають ту саму міру, бо вона єдина.
3. $\mu\otimes\nu$ білінійна за $(\mu,\nu)$, зберігає дійсність і додатність, $\|\mu\otimes\nu\|\le\|\mu\|\|\nu\|$, а носій — добуток носіїв.
4. Для *інтегровних* функцій порядок інтегрування можна переставляти (Фубіні — Лебег), для *невід'ємних вимірних* — завжди (Фубіні — Фату). Робочий рецепт: спершу порахуй повторний інтеграл від $|f|$.
5. Добуток асоціативний, тож $dx_1\otimes\dots\otimes dx_n$ — міра Лебега на $\mathbb R^n$, а об'єми рахуються перерізами. Широка збіжність переходить на добутки — і з одновимірного ядра Ландау виходить теорема Вейєрштрасса в $\mathbb R^n$.

## Розбір (частина 1, с. 657–664)

### Постановка задачі (с. 657–658)

Нехай $X$, $Y$ — локально компактні простори. Тоді $X\times Y$ теж локально компактний: добуток компактних околів — компактний окіл. Якщо $X$ і $Y$ зліченні на нескінченності, то таким є й $X\times Y$: якщо $X=\bigcup H_n$, $Y=\bigcup K_n$ — зростаючі послідовності компактів, то $X\times Y=\bigcup H_n\times K_n$. Шварц обмежується скалярними мірами Радона (дійсними чи комплексними).

> [!gap] Чому лише скалярні міри
> У виносці Шварц зауважує: для мір зі значеннями в скінченновимірних векторних просторах результати аналогічні, але для нескінченновимірних нормованих просторів вони хибні. Причина вже була в §04.02: векторна міра зі значеннями в нескінченновимірному $\vec F$ не мусить мати скінченну повну варіацію (там напіварація і варіація розходяться). Тоді оцінка (IV, 8; 13) нижче, яка спирається на $\|\mu\|_H<\infty$ і $\|\nu\|_K<\infty$, перестає працювати для «векторного» множника. Добуток векторних мір — тема тензорних добутків банахових просторів (проєктивний / ін'єктивний, Гротендік). Інтегрувати *векторні функції* $\vec f$ відносно скалярної $\mu\otimes\nu$ можна (IV, 8; 1).

^gap-scalar

Шукаємо міру $\mu\otimes\nu$ на $X\times Y$ — **міру-добуток**, або **тензорний добуток** мір. Інтеграл від $\vec f$ відносно неї називається **подвійним інтегралом** і позначається
$$\iint\vec f\,d(\mu\otimes\nu)=\iint\vec f(x,y)\,d\mu(x)\,d\nu(y).\qquad\text{(IV, 8; 1)}$$
Шварц у виносці пояснює своє ставлення до позначень. Запис $d\mu(x)\,d\nu(y)$ *для самої міри* некоректний, бо $x$ і $y$ — не змінні міри. А в (IV, 8; 1) він цілком коректний: $x$ і $y$ входять двічі й можуть бути замінені будь-якими іншими символами.

Для $u\in\mathscr C(X)$, $v\in\mathscr C(Y)$ розглянемо функцію
$$\varphi(x,y)=u(x)\,v(y),\qquad\text{(IV, 8; 2)}$$
яку позначають також $u\otimes v$ — **розкладна функція** (*decomposable*). Вона неперервна: $(x,y)\mapsto x\mapsto u(x)$ — композиція неперервних, так само для $v$, а добуток неперервних неперервний. Її носій — рівно $H\times K$, де $H=\operatorname{supp}u$, $K=\operatorname{supp}v$. Справді, $\varphi\ne0$ рівно на $A\times B$, де $A=\{u\ne0\}$, $B=\{v\ne0\}$, а замикання добутку — добуток замикань: $\overline{A\times B}=\bar A\times\bar B$.

Природно вимагати, щоб подвійний інтеграл розкладної функції розпадався на добуток:
$$\iint u(x)v(y)\,d\mu(x)\,d\nu(y)=\Big(\int u\,d\mu\Big)\Big(\int v\,d\nu\Big),\qquad\text{(IV, 8; 3)}$$
тобто
$$(\mu\otimes\nu)(u\otimes v)=\mu(u)\,\nu(v).\qquad\text{(IV, 8; 4)}$$
Цього вже досить, щоб однозначно визначити $\mu\otimes\nu$ (тест `test_decomposable_support_is_product`).

![[an.04.08-decomposable.svg]]

### Існування і єдиність (с. 658–662)

> [!thm] Теорема 73 · с. 658 · *Existence and uniqueness of the tensor product*
> Нехай $X$, $Y$ — локально компактні простори, $\mu$, $\nu$ — міри Радона (дійсні або комплексні) на $X$ і $Y$. Тоді існує, і притому єдина, міра Радона $\lambda$ на $X\times Y$ така, що
> $$\lambda(u\otimes v)=\mu(u)\,\nu(v)\quad\text{для всіх }u\in\mathscr C(X),\ v\in\mathscr C(Y).\qquad\text{(IV, 8; 5)}$$
> Вона називається **тензорним добутком** мір $\mu$ і $\nu$ і позначається $\mu\otimes\nu$.
>
> *Спирається на:* [[#^thm-74|теорема 74 (єдиність)]] · [[#^thm-75|теорема 75 (існування)]] · [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона]]

^thm-73

Доведення розбите на два незалежні етапи: єдиність (теорема 74 і наслідок) та існування (теорема 75 і наслідок).

**Перший етап: єдиність.** Нехай $H\subset X$, $K\subset Y$ — компакти. Розглянемо скінченні суми розкладних функцій
$$\varphi(x,y)=\sum_{i\in I}u_i(x)\,v_i(y),\qquad u_i\in\mathscr C_H(X),\ v_i\in\mathscr C_K(Y),\qquad\text{(IV, 8; 6)}$$
($I$ скінченна, але її розмір заздалегідь не обмежений). Вони утворюють векторний підпростір $\Gamma_{H\times K}\subset\mathscr C(X\times Y)$.

> [!thm] Теорема 74 (теорема про густину) · с. 659 · *Density of decomposable sums*
> Нехай $H_0$, $K_0$ — компакти в $X$ і $Y$, а $H$, $K$ — компактні околи $H_0$ і $K_0$. Тоді замикання $\Gamma_{H\times K}$ у просторі $\mathscr C_{H\times K}(X\times Y)$ (з нормою $\sup$) містить $\mathscr C_{H_0\times K_0}(X\times Y)$.
>
> Тобто кожна неперервна $\varphi$ з носієм у $H_0\times K_0$ — рівномірна границя функцій вигляду (IV, 8; 6) з носіями $u_i$ у $H$ і $v_i$ у $K$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^thm-partition|розбиття одиниці (теорема 11)]] · [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|рівномірна неперервність на компакті]]

^thm-74

> [!proof]- Доведення (с. 659–660; Шварц обмежується метричними $X$, $Y$)
> 1. **Рівномірна неперервність:** на $X\times Y$ беремо одну з природних метрик добутку. Функція $\varphi\in\mathscr C_{H_0\times K_0}$ рівномірно неперервна — *неперервна з компактним носієм; [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor|Гейне — Кантор]]*. Тож для $\varepsilon>0$ є $\eta>0$: $d(x',x'')\le\eta$, $d(y',y'')\le\eta$ ⇒ $|\varphi(x',y')-\varphi(x'',y'')|\le\varepsilon$.
> 2. **Покриття кулями:** кожна точка $H_0$ — центр відкритої кулі радіуса $\le\eta/2$, що лежить в $H$ — *$H$ — окіл $H_0$*. Зі скінченного підпокриття — кулі $U_i$, $i\in I$. Аналогічно $K_0$ покривається кулями $V_j\subset K$, $j\in J$. Тоді $U_i\times V_j$ — скінченне покриття $H_0\times K_0$, що лежить у $H\times K$.
> 3. **Розбиття одиниці:** $I'=I\cup\{0\}$, $J'=J\cup\{0\}$, $U_0=\complement H_0$, $V_0=\complement K_0$. Беремо розбиття одиниці $(\alpha_i)_{i\in I'}$ на $X$ і $(\beta_j)_{j\in J'}$ на $Y$, підпорядковані цим покриттям — *[[an.04.02 Radon measures on a locally compact space#^thm-partition|теорема 11]]; тут потрібна зліченність на нескінченності, хоч Шварц зауважує, що можна обійтися без неї*.
> 4. **Апроксимант:** у кожній $U_i$ виберемо точку $x_i$, у кожній $V_j$ — точку $y_j$ і покладемо
> $$\Phi(x,y)=\sum_{i\in I',\,j\in J'}\alpha_i(x)\beta_j(y)\varphi(x_i,y_j).\qquad\text{(IV, 8; 7)}$$
> При $i=0$ або $j=0$ маємо $\varphi(x_i,y_j)=0$ — *$x_0\notin H_0$ або $y_0\notin K_0$*. Тому сума йде по $I\times J$, і $\Phi$ має вигляд (IV, 8; 6) з $u_{ij}=\alpha_i$ (носій в $U_i\subset H$) і $v_{ij}=\varphi(x_i,y_j)\beta_j$ (носій у $V_j\subset K$).
> 5. **Розбиття одиниці на добутку:** $\alpha_i\otimes\beta_j$, $(i,j)\in I'\times J'$ — розбиття одиниці на $X\times Y$, підпорядковане покриттю $U_i\times V_j$ — *$\sum_{i,j}\alpha_i(x)\beta_j(y)=\big(\sum\alpha_i\big)\big(\sum\beta_j\big)=1$*. Тому $\varphi(x,y)=\sum_{i,j}\alpha_i(x)\beta_j(y)\varphi(x,y)$ і
> $$|\Phi(x,y)-\varphi(x,y)|\le\sum_{i,j}\alpha_i(x)\beta_j(y)\,|\varphi(x_i,y_j)-\varphi(x,y)|.\qquad\text{(IV, 8; 8)}$$
> 6. **Оцінка:** доданок ненульовий лише при $i,j\ne0$ і $(x,y)\in U_i\times V_j$. Тоді $d(x,x_i)\le\eta$, $d(y,y_j)\le\eta$ — *діаметр куль $\le\eta$* — і $|\varphi(x_i,y_j)-\varphi(x,y)|\le\varepsilon$. Права частина $\le\varepsilon\sum\alpha_i\beta_j=\varepsilon$. ∎ Тести `test_thm74_tents_are_partition_of_unity`, `test_thm74_density_error_bound`, `test_thm74_error_goes_to_zero`.

^proof-74

Доведення конструктивне, і з ним легко працювати чисельно. На прямій розбиття одиниці «шапочками» з вершинами у вузлах сітки дає $\alpha_i(x_k)=\delta_{ik}$. Тоді (IV, 8; 7) — це **кусково-білінійна інтерполяція** $\varphi$ за значеннями у вузлах, а оцінка (IV, 8; 8) — звичайна оцінка похибки інтерполяції через модуль неперервності: $\|\Phi-\varphi\|_\infty\le\omega(\eta)$ (функція `partition_approx`).

![[an.04.08-density.svg]]

> [!gap] Загальний (неметричний) випадок
> Шварц доводить теорему 74 лише для метричних $X$, $Y$. Для загальних локально компактних просторів крок 1 замінюється рівномірною неперервністю відносно рівномірної структури компакта, а кулі — околами з «малим коливанням» $\varphi$. Найкоротший шлях — **теорема Стоуна — Вейєрштрасса**: алгебра $\Gamma$ розкладних сум розділяє точки $H\times K$ і містить функцію, що дорівнює 1 на $H_0\times K_0$. Отже, вона щільна в $\mathscr C(H\times K)$, а «обрізання» множником $\alpha\otimes\beta$ ($\alpha=1$ на $H_0$, $\beta=1$ на $K_0$) зберігає носії в $H\times K$.

^gap-nonmetric

> [!thm] Наслідок (єдиність) · с. 660–661 · *Uniqueness of the tensor product*
> Для заданих $\mu$ і $\nu$ існує щонайбільше одна міра $\lambda$, що задовольняє (IV, 8; 5). Більше того (виноска): дві міри $\lambda_1$, $\lambda_2$ на $X\times Y$, що збігаються на всіх $u\otimes v$, рівні.
>
> *Спирається на:* [[#^thm-74|теорема 74]] · [[an.04.02 Radon measures on a locally compact space#^def-radon|неперервність міри на $\mathscr C_{H\times K}$]]

^cor-74

> [!proof]- Доведення
> 1. **Наближення:** для $\varphi\in\mathscr C_{H_0\times K_0}(X\times Y)$ є послідовність $\psi_n\in\Gamma_{H\times K}$, $\psi_n\to\varphi$ рівномірно — *[[#^thm-74|теорема 74]]*.
> 2. **Неперервність:** $\lambda(\varphi)=\lim\lambda(\psi_n)$ — *міра Радона неперервна на $\mathscr C_{H\times K}$ з нормою $\sup$*.
> 3. **Значення на $\psi_n$:** $\lambda(\psi_n)=\sum\mu(u_i)\nu(v_i)$ однозначно визначене умовою (IV, 8; 5) — *лінійність*. Отже, $\lambda(\varphi)$ однозначно визначене для всіх $\varphi\in\mathscr C(X\times Y)$ (кожна має компактний носій в якомусь $H_0\times K_0$). ∎ Lean `Atlas.An0408.thm73_unique` (версія mathlib: міра на $X\times Y$, що на прямокутниках дорівнює $\mu(A)\nu(B)$, — це `μ.prod ν`).

^proof-cor-74

Шварц зауважує, що ситуація схожа на теорему 49 гл. II ([[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear|продовження неперервних лінійних відображень зі щільної підмножини]]). Але $\mathscr C(X\times Y)$ тут не розглядався як топологічний простір: міра неперервна лише на кожному $\mathscr C_{H\times K}$ окремо, і наближати треба «всередині» фіксованого $\mathscr C_{H\times K}$. Звідси й запас $H\supset H_0$ у теоремі 74. Кулі навколо точок $H_0$, а з ними й носії $\alpha_i$, вилазять за $H_0$, тож наближення живе у трохи більшому $\mathscr C_{H\times K}$. На цьому просторі міра неперервна, і граничний перехід законний.

**Другий етап: існування.**

> [!thm] Теорема 75 · с. 661 · *Construction by iterated integration*
> Нехай $\varphi\in\mathscr C(X\times Y)$. Тоді для кожного фіксованого $x\in X$ можна обчислити інтеграл
> $$\psi(x)=\int\varphi(x,y)\,d\nu(y).\qquad\text{(IV, 8; 9)}$$
> Функція $\psi\colon x\mapsto\psi(x)$ неперервна і має компактний носій у $X$. Отже, можна обчислити
> $$\lambda(\varphi)=\int\psi(x)\,d\mu(x)=\int\Big[\int\varphi(x,y)\,d\nu(y)\Big]d\mu(x).\qquad\text{(IV, 8; 10)}$$
> Лінійна форма $\varphi\mapsto\lambda(\varphi)$ — міра Радона на $X\times Y$, що задовольняє (IV, 8; 5).
>
> *Спирається на:* [[an.04.07 Narrow convergence of Radon measures#^thm-66|теорема 66]] · [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона]] · [[an.04.02 Radon measures on a locally compact space#^def-ck|$\mathscr C_K$]]

^thm-75

> [!proof]- Доведення (с. 661–662)
> 1. **Носії:** нехай $H$, $K$ — проєкції носія $\varphi$ на $X$ і $Y$. Вони компактні — *неперервні образи компакта*. Частинна функція $\varphi_x\colon y\mapsto\varphi(x,y)$ має носій у $K$, і $\varphi_x\equiv0$ при $x\notin H$.
> 2. **Неперервність $x\mapsto\varphi_x$:** при $x\to a$ частинна функція $\varphi_x\to\varphi_a$ рівномірно на компакті $K$, а отже, рівномірно на $Y$ (поза $K$ обидві нульові) — *[[an.04.07 Narrow convergence of Radon measures#^thm-66|теорема 66]]*. Тобто $\varphi_x\to\varphi_a$ у нормованому просторі $\mathscr C_K(Y)$.
> 3. **Неперервність $\psi$:** звуження $\nu$ на $\mathscr C_K(Y)$ — неперервна лінійна форма — *означення міри Радона*. Тому $\psi(x)=\nu(\varphi_x)\to\nu(\varphi_a)=\psi(a)$.
> 4. **Компактний носій:** при $x\notin H$ маємо $\varphi_x\equiv0$ і $\psi(x)=0$. Отже, $\psi\in\mathscr C_H(X)$, і вираз (IV, 8; 10) має сенс. Лінійність $\lambda$ за $\varphi$ очевидна.
> 5. **Оцінки:** якщо $\operatorname{supp}\varphi\subset H\times K$ для фіксованого компакта $H\times K$, то $\operatorname{supp}\psi\subset H$ і
> $$|\psi(x)|\le|||\varphi|||\,\|\nu\|_K,\qquad\text{(IV, 8; 11)}$$
> $$|\lambda(\varphi)|\le\|\mu\|_H\,|||\psi|||\le\|\mu\|_H\,\|\nu\|_K\,|||\varphi|||.\qquad\text{(IV, 8; 12)}$$
> Тому $\lambda$ неперервна на кожному $\mathscr C_{H\times K}$, тобто є мірою Радона, і
> $$\|\lambda\|_{H\times K}\le\|\mu\|_H\,\|\nu\|_K.\qquad\text{(IV, 8; 13)}$$
> 6. **Умова (IV, 8; 5):** для $\varphi=u\otimes v$ маємо $\psi(x)=u(x)\int v\,d\nu=u(x)\nu(v)$, тож $\lambda(\varphi)=\nu(v)\int u\,d\mu=\mu(u)\nu(v)$. ∎ Тести `test_thm75_formula5_on_decomposables`, `test_thm75_psi_continuous_and_bounds`; Lean `Atlas.An0408.formula5`, `Atlas.An0408.rect`.

^proof-75

> [!verify] с. 657–662
> Звірте: постановку (локально компактні, «счетны в бесконечности», $H_n\times K_n$); виноску про векторні міри; (IV, 8; 1) і виноску про позначення $d\mu(x)d\nu(y)$; (IV, 8; 2)–(4) і доведення $\operatorname{supp}(u\otimes v)=H\times K$; теорему 73 і (IV, 8; 5); (IV, 8; 6), $\Gamma_{H\times K}$; теорему 74 («теорема о плотности», $H$, $K$ — компактні околи $H_0$, $K_0$; виноска про існування околів, с. 457); доведення: кулі радіуса $\le\eta/2$, $U_0=\complement H_0$, $V_0=\complement K_0$, (IV, 8; 7), $u_{ij}=\alpha_i$, $v_{ij}=\varphi(x_i,y_j)\beta_j$, (IV, 8; 8); наслідок і виноску 1 на с. 661; зауваження про теорему 49 гл. II; теорему 75, (IV, 8; 9)–(10); доведення (теорема 66, (IV, 8; 11)–(13)); наслідок про існування.

^verify-p657

Шварц підсумовує: теорема 73 доведена двома незалежними твердженнями — існуванням і єдиністю.

> [!thm] Зауваження: інший порядок інтегрування · с. 662 · *Order of integration for continuous compactly supported functions*
> Можна спочатку зафіксувати $y$ і обчислити $\theta(y)=\int\varphi(x,y)\,d\mu(x)$ (IV, 8; 14). Тоді $\lambda'(\varphi)=\int\theta\,d\nu$ (IV, 8; 15) — теж міра Радона, що задовольняє (IV, 8; 5). За єдиністю $\lambda'=\lambda$:
> $$\int\Big[\int\varphi(x,y)\,d\nu(y)\Big]d\mu(x)=\int\Big[\int\varphi(x,y)\,d\mu(x)\Big]d\nu(y),\quad\varphi\in\mathscr C(X\times Y).\qquad\text{(IV, 8; 16)}$$
> Це — **теорема про перестановку порядку інтегрування** для неперервних функцій з компактним носієм.
>
> *Спирається на:* [[#^thm-75|теорема 75]] (симетрично за $X\leftrightarrow Y$) · [[#^cor-74|єдиність]]

^thm-16

Тут видно силу «абстрактної» єдиності. Ми не порівнюємо два повторні інтеграли напряму — порівнюємо *дві міри*, які збігаються на розкладних функціях, а отже, всюди (тест `test_16_order_of_integration` — на нерозкладній $\varphi$ і змішаних знакозмінних мірах; Lean `Atlas.An0408.swap` — у загальній версії mathlib для інтегровних функцій). Умова «неперервна з компактним носієм» суттєва. Функція $(x^2-y^2)/(x^2+y^2)^2$ неперервна на $]0,1]^2$, але її повторні інтеграли дорівнюють $\pi/4$ і $-\pi/4$ (тест `test_counterexample_order_matters_without_compact_support`). Шварц розбирає цей приклад у зауваженні 2° після теореми Фубіні — Лебега, формули (IV, 8; 26)–(30). Загальні умови перестановки — у теоремі Фубіні — Лебега (частина 2).

![[an.04.08-iterated.svg]]

### Приклади, елементарні властивості, носій (с. 662–664)

**Міри Дірака.** Для $a\in X$, $b\in Y$
$$\delta_{(a)}\otimes\delta_{(b)}=\delta_{(a,b)},\quad\text{або}\quad d\delta_{(a)}(x)\,d\delta_{(b)}(y)=d\delta_{(a,b)}(x,y).\qquad\text{(IV, 8; 17)}$$
Це очевидно: права частина задовольяє (IV, 8; 5), бо $(u\otimes v)(a,b)=u(a)v(b)$ (тест `test_17_dirac_product`; Lean `Atlas.An0408.dirac_prod`). Звідси для атомарних мір $\mu=\sum c_i\delta_{(a_i)}$, $\nu=\sum d_j\delta_{(b_j)}$ (з білінійністю нижче)
$$\sum_ic_i\delta_{(a_i)}\otimes\sum_jd_j\delta_{(b_j)}=\sum_{i,j}c_id_j\,\delta_{(a_i,b_j)}\qquad\text{(IV, 8; 18)}$$
(тест `test_18_atomic_products`). Атоми добутку стоять у вузлах «решітки» $\{a_i\}\times\{b_j\}$. Окремий випадок — добуток двох мір Коші — Рімана $\frac{b-a}n\sum\delta$: це двовимірна сума Рімана на сітці $n\times n$ (задача 2).

![[an.04.08-atomic-mixed.svg]]

**Елементарні властивості.** Відображення $(\mu,\nu)\mapsto\mu\otimes\nu$ з $\mathscr C'(X)\times\mathscr C'(Y)$ в $\mathscr C'(X\times Y)$ **білінійне**:
$$(\mu_1+\mu_2)\otimes(\nu_1+\nu_2)=\mu_1\otimes\nu_1+\mu_1\otimes\nu_2+\mu_2\otimes\nu_1+\mu_2\otimes\nu_2,\qquad h\mu\otimes k\nu=hk(\mu\otimes\nu).\qquad\text{(IV, 8; 19)}$$
Обидві частини кожної рівності — міри, що збігаються на $u\otimes v$, тож рівні за єдиністю. Саме цим, пише Шварц у виносці, пояснюється назва «тензорний *добуток*». Далі:
- якщо $\mu$, $\nu$ дійсні, то $\mu\otimes\nu$ дійсна; якщо $\mu,\nu\ge0$, то $\mu\otimes\nu\ge0$. Для $\varphi\ge0$ у (IV, 8; 10) $\psi\ge0$, тож $\lambda(\varphi)\ge0$;
- якщо $\mu$ і $\nu$ мають скінченні норми, то $\mu\otimes\nu$ теж, і
$$\|\mu\otimes\nu\|\le\|\mu\|\,\|\nu\|\qquad\text{(IV, 8; 19}_2)$$
— граничний перехід у (IV, 8; 13) по $H\uparrow X$, $K\uparrow Y$.

Тести `test_19_bilinear`, `test_positivity_and_norm`, `test_positivity_needs_both`; Lean `Atlas.An0408.add_left`, `Atlas.An0408.add_right`, `Atlas.An0408.smul_left`, `Atlas.An0408.total_mass`.

> [!gap] У (IV, 8; 19₂) насправді рівність
> Шварц доводить лише нерівність, але для скалярних мір $\|\mu\otimes\nu\|=\|\mu\|\|\nu\|$. Для мір $\ge0$ норма — повна маса, і $(\mu\otimes\nu)(1)=\mu(1)\nu(1)$ (Lean `Atlas.An0408.total_mass`). У загальному випадку $|\mu\otimes\nu|=|\mu|\otimes|\nu|$. Це видно з полярного розкладу $\mu=h|\mu|$, $\nu=k|\nu|$ з $|h|=|k|=1$ (міри з густиною — §04.05): $\mu\otimes\nu=(h\otimes k)\cdot|\mu|\otimes|\nu|$ і $|h\otimes k|=1$. Для атомарних мір рівність перевіряє тест: $\sum|c_id_j|=\sum|c_i|\sum|d_j|$.

^gap-norm-equality

> [!thm] Теорема 76 · с. 663–664 · *Support of a tensor product*
> Якщо $A$ — носій міри $\mu$, а $B$ — носій міри $\nu$, то носій $\mu\otimes\nu$ — множина $A\times B$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^thm-local-zero|теорема 13]] · [[an.04.02 Radon measures on a locally compact space#^thm-support-local|теорема 14]] · [[an.04.02 Radon measures on a locally compact space#^def-support|носій міри]]

^thm-76

> [!proof]- Доведення
> 1. **Носій у $A\times B$:** $\mu=0$ у $\complement A$, тож $\mu\otimes\nu=0$ у відкритій множині $\complement A\times Y$ — *для $\varphi$ з носієм там $\varphi_x\equiv0$ при $x\in A$, і $\psi=0$ на $A$, отже $\mu(\psi)=0$*. Так само $\mu\otimes\nu=0$ у $X\times\complement B$. Отже, міра нульова в об'єднанні цих відкритих множин — *[[an.04.02 Radon measures on a locally compact space#^thm-local-zero|теорема 13]]* — тобто в $\complement(A\times B)$.
> 2. **Кожна точка $A\times B$ у носії:** нехай $(a,b)\in A\times B$, а $\mathscr A\ni a$, $\mathscr B\ni b$ — відкриті околи. Є $u\in\mathscr C(X)$ з носієм в $\mathscr A$ і $\mu(u)\ne0$ — *$a\in\operatorname{supp}\mu$, [[an.04.02 Radon measures on a locally compact space#^thm-support-local|теорема 14]]*. Аналогічно є $v$ з носієм у $\mathscr B$ і $\nu(v)\ne0$.
> 3. **Висновок:** $(\mu\otimes\nu)(u\otimes v)=\mu(u)\nu(v)\ne0$, а $\operatorname{supp}(u\otimes v)\subset\mathscr A\times\mathscr B$. Отже, жоден окіл $(a,b)$ не є нульовим для $\mu\otimes\nu$. Околи вигляду $\mathscr A\times\mathscr B$ утворюють базу околів, тому $(a,b)\in\operatorname{supp}(\mu\otimes\nu)$. ∎ Тести `test_thm76_support_atomic`, `test_thm76_support_mixed`.

^proof-76

![[an.04.08-support.svg]]

> [!verify] с. 662–664
> Звірте: (IV, 8; 14)–(16) і зауваження; «Примеры тензорных произведений», (IV, 8; 17)–(18); «Элементарные свойства»: «билинейным отображением», (IV, 8; 19) і виноску про назву; дійсність і додатність; (IV, 8; 19₂); теорему 76 і доведення (теореми 13 і 14, $\complement A\times Y$, $X\times\complement B$).

^verify-p662

## Розбір (частина 2, с. 664–673): теореми Фубіні

### Подвійний інтеграл як два послідовні прості (с. 664–670)

Теорема 75 обчислює подвійний інтеграл двома послідовними інтегруваннями, але лише для $\varphi\in\mathscr C(X\times Y)$. Для мір $\ge0$ є значно сильніше твердження: досить, щоб функція була $(\mu\otimes\nu)$-інтегровною. Ціна за загальність одна: частинна функція $\vec f_x$ інтегровна вже не для всіх $x$, а лише для майже всіх.

> [!thm] Теорема 77 (Фубіні — Лебег) · с. 664–665 · *Fubini–Lebesgue theorem*
> Нехай $X$, $Y$ — локально компактні простори, зліченні на нескінченності, $\mu$, $\nu$ — міри $\ge0$ на $X$ і $Y$, $\vec F$ — банахів простір, $\vec f\colon X\times Y\to\vec F$ — $(\mu\otimes\nu)$-інтегровна (відповідно, вимірна) функція. Тоді для фіксованого $x$ частинна функція $\vec f_x\colon y\mapsto\vec f(x,y)$ не завжди $\nu$-інтегровна (вимірна), але вона така для $\mu$-майже всіх $x$. Для $\mu$-майже всіх $x$ визначено
> $$\vec g(x)=\int\vec f(x,y)\,d\nu(y)\in\vec F,\qquad\text{(IV, 8; 20)}$$
> функція $\vec g$ (визначена $\mu$-майже всюди) $\mu$-інтегровна, і
> $$\iint\vec f(x,y)\,d\mu(x)\,d\nu(y)=\int\vec g\,d\mu=\int\Big[\int\vec f(x,y)\,d\nu(y)\Big]d\mu(x).\qquad\text{(IV, 8; 21)}$$
> Зазвичай пишуть
> $$\iint\vec f(x,y)\,d\mu(x)\,d\nu(y)=\int d\mu(x)\int\vec f(x,y)\,d\nu(y).\qquad\text{(IV, 8; 22)}$$
>
> *Спирається на:* [[#^lem-77-1|лема 1]] · [[#^lem-77-2|лема 2]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38|теорема 38]] · [[#^thm-75|теорема 75]]

^thm-77

Шварц у виносці уточнює, що доводить лише інтегровний випадок; «вимірний» варіант — наслідок 4 нижче. Запис (IV, 8; 22), де $d\mu(x)$ стоїть *перед* внутрішнім інтегралом, — це просто спосіб уникнути дужок: $\int\vec g(x)\,d\mu(x)$ пишуть як $\int d\mu(x)\,\vec g(x)$. До нього варто звикнути — так пишуть фізики.

Доведення спирається на дві леми про верхні інтеграли $\int^*$ невід'ємних функцій (зі значеннями в $[0,+\infty]$).

> [!thm] Лема 1 · с. 665–666 · *Iterated upper integrals of an lsc function*
> Нехай $f\ge0$ (зі скінченними чи нескінченними значеннями) напівнеперервна знизу на $X\times Y$. Тоді
> $$\int^*d\mu(x)\int^*f(x,y)\,d\nu(y)=\iint^*f(x,y)\,d\mu(x)\,d\nu(y).\qquad\text{(IV, 8; 22}_2)$$
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4|теорема 39₄]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc|властивості напівнеперервних]] · [[#^thm-75|теорема 75]]

^lem-77-1

> [!proof]- Доведення
> 1. **Мінорантна сім'я:** $\mathscr C_+(X\times Y;f)$ — множина функцій $\varphi\in\mathscr C(X\times Y)$, $0\le\varphi\le f$. Вона спрямована вгору ($\sup(\varphi,\psi)$ теж у ній) — *умова зростання теореми 39₄*.
> 2. **Верхня огинаюча — це $f$:** очевидно, $\sup\varphi\le f$. Навпаки, для $a$ і $\varepsilon>0$ є відкритий окіл $\mathscr V\ni a$ з $f>(f(a)-\varepsilon)^+$ на $\mathscr V$ — *напівнеперервність знизу*. Візьмемо компактний окіл $\mathscr W\subset\mathscr V$ і неперервну $0\le\psi\le1$ з носієм у $\mathscr V$, $\psi=1$ на $\mathscr W$ — *[[an.04.02 Radon measures on a locally compact space#^cor-urysohn|лема Урисона]]*. Тоді $(f(a)-\varepsilon)^+\psi\in\mathscr C_+(X\times Y;f)$ і в точці $a$ дорівнює $(f(a)-\varepsilon)^+$.
> 3. **Подвійний інтеграл:** $\iint^*f\,d(\mu\otimes\nu)=\sup_\varphi(\mu\otimes\nu)(\varphi)$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4|теорема 39₄]] (по суті 39₂)*.
> 4. **Внутрішній інтеграл:** для кожного $x$ частинні функції $\varphi_x$ — спрямована вгору сім'я неперервних $\ge0$ з огинаючою $f_x$. Отже, $\int^*f(x,y)\,d\nu(y)=\sup_\varphi\int\varphi(x,y)\,d\nu(y)$ — *теорема 39₄ на $Y$*.
> 5. **Зовнішній інтеграл:** $J_\varphi(x)=\int\varphi(x,y)\,d\nu(y)$ неперервна, $\ge0$, з компактним носієм — *[[#^thm-75|теорема 75]]*. Тому $F(x)=\int^*f(x,y)\,d\nu(y)=\sup J_\varphi$ напівнеперервна знизу. Сім'я $J_\varphi$ спрямована: $\sup(J_\varphi,J_\psi)\le J_{\varphi+\psi}$ — *лінійність і $\varphi,\psi\ge0$*. Ще раз теорема 39₄: $\int^*F\,d\mu=\sup_\varphi\int J_\varphi\,d\mu=\sup_\varphi(\mu\otimes\nu)(\varphi)$ — *(IV, 8; 10)*. Порівнюючи з кроком 3, отримуємо (IV, 8; 22₂). ∎

^proof-lem-77-1

> [!thm] Лема 2 · с. 666 · *Iterated upper integral ≤ double upper integral*
> Для довільної $f\ge0$ на $X\times Y$
> $$\int^*d\mu(x)\int^*f(x,y)\,d\nu(y)\le\iint^*f(x,y)\,d\mu(x)\,d\nu(y).\qquad\text{(IV, 8; 23)}$$
>
> *Спирається на:* [[#^lem-77-1|лема 1]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3|теорема 39₃]]

^lem-77-2

> [!proof]- Доведення
> 1. **Мажоранта:** нехай $g\ge f$ напівнеперервна знизу. Тоді $\int^*d\mu\int^*f\,d\nu\le\int^*d\mu\int^*g\,d\nu=\iint^*g$ — *монотонність $\int^*$ і [[#^lem-77-1|лема 1]]*.
> 2. **Інфімум:** беремо точну нижню грань по всіх таких $g$. Вона дорівнює $\iint^*f$ — *верхній інтеграл — інфімум інтегралів напівнеперервних знизу мажорант, [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3|теорема 39₃]]* (у Шварца — «теорема 50₃», див. verify). ∎

^proof-lem-77-2

Шварц у виносці зауважує: лема 1 може навести на думку, що напівнеперервні знизу функції особливі. Насправді рівність має місце для всіх $(\mu\otimes\nu)$-вимірних $f\ge0$ — це теорема 78 нижче. Для довільних (невимірних) $f$ нерівність (IV, 8; 23) буває строгою — це видно з зауваження до наслідку 3.

> [!proof]- Доведення теореми 77 (с. 666–667)
> 1. **Апроксимуюча послідовність:** $\vec f$ інтегровна, тож є послідовність $\vec f_n\in\mathscr C(X\times Y;\vec F)$ — скінченних сум $\sum_ig_{in}\vec\varphi_{in}$, $g_{in}\in\mathscr C(X\times Y)$ — з $\iint^*\|\vec f-\vec f_n\|\to0$ — *означення інтегровності; для таких $\vec f_n$ теорема очевидна, бо зводиться до скалярних $g_{in}$ і [[#^thm-75|теореми 75]]*.
> 2. **Лема 2:** $\int^*d\mu(x)\int^*\|\vec f-\vec f_n\|\,d\nu(y)\le\iint^*\|\vec f-\vec f_n\|\to0$ — *[[#^lem-77-2|лема 2]] для $\|\vec f-\vec f_n\|\ge0$*.
> 3. **Підпослідовність:** функції $x\mapsto\int^*\|\vec f-\vec f_n\|\,d\nu(y)$ прямують до 0 у середньому, тож деяка підпослідовність (позначаємо її так само) прямує до 0 для $\mu$-майже всіх $x$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38|теорема 38]]*. Отже, є $\mu$-нуль-множина $A$, поза якою $\int^*\|\vec f_x-(\vec f_n)_x\|\,d\nu\to0$.
> 4. **Частинні функції:** при $x\notin A$ функції $(\vec f_n)_x$ неперервні з компактним носієм, отже, $\nu$-інтегровні, і вони апроксимують $\vec f_x$ у середньому. Тому $\vec f_x$ $\nu$-інтегровна і $\vec g(x)=\int\vec f_x\,d\nu=\lim\vec g_n(x)$, де $\vec g_n(x)=\int\vec f_n(x,y)\,d\nu(y)$ — *означення інтегровності як $L^1$-границі*.
> 5. **Зовнішній інтеграл:** $\vec g_n$ неперервні з компактним носієм — *[[#^thm-75|теорема 75]]* — і $\int\vec g_n\,d\mu=\iint\vec f_n\,d(\mu\otimes\nu)$. Далі
> $$\int^*\|\vec g-\vec g_n\|\,d\mu\le\int^*d\mu(x)\int^*\|\vec f-\vec f_n\|\,d\nu(y)\le\iint^*\|\vec f-\vec f_n\|\to0$$
> — *$\|\int\vec h\|\le\int\|\vec h\|$ ([[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]) і лема 2*. Отже, $\vec g$ $\mu$-інтегровна, а $\vec g_n\to\vec g$ в $L^1(\mu)$.
> 6. **Граничний перехід:** $\int\vec g\,d\mu=\lim\int\vec g_n\,d\mu=\lim\iint\vec f_n\,d(\mu\otimes\nu)=\iint\vec f\,d(\mu\otimes\nu)$ — *неперервність інтеграла в $L^1$*. ∎ Тести `test_thm77_integrable_both_orders`, `test_thm77_vector_valued`; Lean `Atlas.An0408.thm77`, `Atlas.An0408.thm77_sections`.

^proof-77

**Зауваження після теореми 77.**

1°. Можна йти у зворотному порядку й отримати
$$\iint\vec f(x,y)\,d\mu(x)\,d\nu(y)=\int d\nu(y)\int\vec f(x,y)\,d\mu(x).\qquad\text{(IV, 8; 24)}$$
Отже, якщо *заздалегідь відомо*, що $\vec f$ інтегровна за $\mu\otimes\nu$, то порядок інтегрування можна змінювати:
$$\int d\mu(x)\int\vec f(x,y)\,d\nu(y)=\int d\nu(y)\int\vec f(x,y)\,d\mu(x).\qquad\text{(IV, 8; 25)}$$

2°. Якщо $\vec f$ *не* інтегровна, може статися, що одна частина (IV, 8; 25) має сенс, а інша — ні. Може навіть статися, що обидві мають сенс, але різні. Класичний приклад — на $[0,1]^2$ з мірою $dx\otimes dy$:
$$f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2},\qquad(x,y)\ne(0,0).\qquad\text{(IV, 8; 26)}$$
Значення в $(0,0)$ не важливе: при фіксованому $x$ функція не визначена лише в одній точці $y$, а точка має $dy$-міру нуль. Для $x\ne0$ первісна за $y$ — це $y/(x^2+y^2)$, тож
$$\int_{[0,1]}\frac{x^2-y^2}{(x^2+y^2)^2}\,dy=\frac1{x^2+1},\qquad\text{(IV, 8; 28)}$$
і (точка $x=0$ має $dx$-міру нуль)
$$\int_{[0,1]}dx\int_{[0,1]}\frac{x^2-y^2}{(x^2+y^2)^2}\,dy=\int_0^1\frac{dx}{1+x^2}=\frac\pi4.\qquad\text{(IV, 8; 27), (29)}$$
В іншому порядку (IV, 8; 30), після перейменування $x\leftrightarrow y$, отримуємо інтеграл (IV, 8; 31) від $-f$, тобто $-\pi/4$. Отже, $f$ не інтегровна за $dx\otimes dy$. Шварц пропонує перевірити це пізніше полярними координатами. Ми робимо це одразу: $|f|=|\cos2\theta|/r^2$, $d(dx\otimes dy)=r\,dr\,d\theta$, і по чверті кільця $\varepsilon<r<1$ маємо $\iint|f|=\ln(1/\varepsilon)\to\infty$ (тест `test_remark2_polar_mass_diverges`).

![[an.04.08-fubini-counter.svg]]

3°. *Не можна сподіватися, що $\vec f_x$ інтегровна за $y$ для всіх $x$.* Пряма $x=a$ має $dx\otimes dy$-міру нуль. Тому $\vec f$ можна змінити на ній довільно — наприклад, на неінтегровну $y\mapsto1/|y|$ — не змінивши ні інтегровності, ні подвійного інтеграла. Але це, пише Шварц, *не відіграє жодної ролі*: досить, що $\vec g$ визначена майже всюди й інтегровна. Це навіть зручно: якщо для «поганих» $x$ (з множини міри нуль) внутрішній інтеграл не існує або важко обчислюється, ними можна не займатися (тест `test_remark3_values_on_a_null_line_do_not_matter`).

4°. Теорему Фубіні корисно порівняти з [[an.02.14 Series in normed spaces#^thm-blocks|теоремою 59 гл. II]] про сумування блоками безумовно збіжних рядів. Там теж *спершу треба знати*, що ряд безумовно збігається, а потім можна сумувати блоками. Є, однак, випадок, коли знати заздалегідь не потрібно, — ряди з дійсними членами $\ge0$. Те саме тут — це теорема 78. Дискретний аналог прикладу 2° — лічильні міри на $\mathbb N\times\mathbb N$ і подвійний ряд $a_{ii}=1$, $a_{i,i+1}=-1$: суми рядків нульові, а суми стовпців — $(1,0,0,\dots)$ (тест `test_remark2_discrete_double_series`).

![[an.04.08-non-integrable.svg]]

> [!verify] с. 664–670
> Звірте: заголовок «Вычисление двойного интеграла путем двух последовательных простых интегрирований»; теорему 77 («Фубини — Лебега», «соответственно измерима», «по крайней мере для μ-почти всех»), виноску 1 і (IV, 8; 20)–(22); лему 1 і (IV, 8; 22₂), $\mathscr C_+(X\times Y;f)$, $(f(a)-\varepsilon)^+$, $\mathscr V$, $\mathscr W$, наслідок 1 теореми 11, теореми 39₄, 39₂, 50₄; $J_\varphi$, $\sup(J_\varphi,J_\psi)\le J_{\varphi+\psi}$; лему 2 і (IV, 8; 23); **«согласно теореме 50₃»** у доведенні леми 2 — за змістом це наша теорема 39₃ (верхній інтеграл — інфімум по напівнеперервних знизу мажорантах; теорема 50₃ у §04.04 — про борелівське продовження векторних мір), тож імовірно друкарська помилка; виноску 2 на с. 666; доведення теореми 77 (теорема 38, множина $A$, $\vec g_n$); зауваження 1°–4°, (IV, 8; 24)–(31), «теорема 59 гл. II», «формула (IV, 9; 92)», «следствие 4 из теоремы 108 при α = 2».

^verify-p664

### Фубіні — Фату: невід'ємні функції (с. 670–673)

> [!thm] Теорема 78 (Фубіні — Фату) · с. 670 · *Fubini–Tonelli theorem*
> Нехай $X$, $Y$ — локально компактні, зліченні на нескінченності, $f\ge0$ (зі скінченними чи нескінченними значеннями) — $(\mu\otimes\nu)$-вимірна функція на $X\times Y$. Тоді
> $$0\le\int^*d\mu(x)\int^*f(x,y)\,d\nu(y)=\iint^*f(x,y)\,d\mu(x)\,d\nu(y)\le+\infty.\qquad\text{(IV, 8; 32)}$$
>
> *Спирається на:* [[#^thm-77|теорема 77]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36 (Фату)]]

^thm-78

> [!proof]- Доведення
> 1. **Зростаюча апроксимація:** вимірна $f\ge0$ — границя зростаючої послідовності вимірних обмежених $f_n\ge0$ з компактними носіями (наприклад, функцій $f_{M,K}=\min(f,M)\cdot1_K$ з с. 521 при $M\uparrow\infty$, $K\uparrow X\times Y$) — *зліченність на нескінченності*. Кожна $f_n$ інтегровна — *обмежена вимірна з компактним носієм, [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*.
> 2. **Фубіні для $f_n$:** $\int d\mu(x)\int f_n(x,y)\,d\nu(y)=\iint f_n\,d(\mu\otimes\nu)$, де внутрішній інтеграл має сенс для $\mu$-майже всіх $x$ — *[[#^thm-77|теорема 77]]*. Те саме вірно, якщо всюди замість $\int$ писати $\int^*$ — *для інтегровних функцій вони рівні*.
> 3. **Граничний перехід:** спрямовуємо $n\to\infty$ і застосовуємо теорему Фату про монотонну збіжність двічі зліва (внутрішній і зовнішній інтеграли) й один раз справа — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36]]: для зростаючих $f_n\ge0$ маємо $\int^*f_n\uparrow\int^*\lim f_n$*. ∎ Тести `test_thm78_tonelli_discontinuous`, `test_thm78_frullani`; Lean `Atlas.An0408.thm78`.

^proof-78

Шварц додає: можна сказати більше. Нехай $A_n$ — $\mu$-нуль-множина тих $x$, для яких $(f_n)_x$ не $\nu$-інтегровна, і $A=\bigcup A_n$ — теж нуль-множина. Для $x\notin A$ усі $(f_n)_x$ вимірні, тож вимірна і їхня границя $f_x$. Функції $g_n(x)=\int f_n(x,y)\,d\nu(y)$ визначені на $\complement A_n$ і $\mu$-вимірні, тож $g(x)=\int^*f(x,y)\,d\nu(y)$ визначена на $\complement A$ і $\mu$-вимірна. Для вимірних $f\ge0$ замість $\int^*$ можна писати $\int$ навіть з нескінченними значеннями, тож
$$0\le\int d\mu(x)\int f(x,y)\,d\nu(y)=\iint f(x,y)\,d\mu(x)\,d\nu(y)\le+\infty.\qquad\text{(IV, 8; 33)}$$

![[an.04.08-frullani.svg]]

> [!thm] Наслідок 1 · с. 671 · *Integrability from iterated integrals*
> Нехай $\mu,\nu\ge0$, $f\ge0$ — дійсна $(\mu\otimes\nu)$-вимірна функція. Якщо для $\mu$-майже всіх $x$ частинна $f_x$ $\nu$-інтегровна, а функція
> $$g(x)=\int f(x,y)\,d\nu(y)\qquad\text{(IV, 8; 33}_2)$$
> $\mu$-інтегровна, то $f$ інтегровна за $\mu\otimes\nu$ і справджується (IV, 8; 22).
>
> *Спирається на:* [[#^thm-78|теорема 78]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]

^cor-78-1

> [!proof]- Доведення
> Ліва частина (IV, 8; 33) скінченна — *умова*. Отже, скінченна й права, тобто $\iint^*f<\infty$. Функція $f$ вимірна з скінченним верхнім інтегралом, тому інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*. ∎

> [!thm] Наслідок 2 · с. 671–672 · *Fubini for vector functions via the norm*
> Якщо $\vec f\colon X\times Y\to\vec F$ (банахів $\vec F$) $(\mu\otimes\nu)$-вимірна і хоча б один із трьох інтегралів
> $$\iint^*\|\vec f(x,y)\|\,d\mu(x)\,d\nu(y),\quad\int^*d\mu(x)\int^*\|\vec f(x,y)\|\,d\nu(y),\quad\int^*d\nu(y)\int^*\|\vec f(x,y)\|\,d\mu(x)\qquad\text{(IV, 8; 34)}$$
> скінченний, то $\vec f$ інтегровна за $\mu\otimes\nu$, і справджуються (IV, 8; 22) і (IV, 8; 24).
>
> *Спирається на:* [[#^thm-78|теорема 78]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]] · [[#^thm-77|теорема 77]]

^cor-78-2

> [!proof]- Доведення
> 1. **Норма:** $\|\vec f\|\ge0$ вимірна — *композиція вимірної з неперервною*. За теоремою 78 (в обох порядках) всі три інтеграли (IV, 8; 34) рівні. Отже, якщо один скінченний, скінченні всі, зокрема $\iint^*\|\vec f\|$.
> 2. **Інтегровність:** вимірна $\vec f$ зі скінченним $\iint^*\|\vec f\|$ інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*. Далі працює теорема 77. ∎

^proof-cor-78-2

Це і є робочий рецепт для практики. Порахуй (будь-яким порядком) повторний інтеграл від $|f|$; якщо він скінченний — переставляй як завгодно. Саме так, а не через (IV, 8; 25) «навмання», обходять приклад 2°.

**Інтеграли по множинах.** Теорему Фубіні можна застосовувати до $\iint_A\vec f$, де $A$ — $(\mu\otimes\nu)$-вимірна множина, якщо $\vec f$ інтегровна на $A$ (або вимірна й $\ge0$ на ній): досить продовжити $\vec f$ нулем поза $A$. Нехай $A(x)=\{y\colon(x,y)\in A\}$ — вертикальний переріз $A$ з абсцисою $x$. Тоді
$$\iint_A\vec f(x,y)\,d\mu(x)\,d\nu(y)=\int_Xd\mu(x)\int_{A(x)}\vec f(x,y)\,d\nu(y).\qquad\text{(IV, 8; 35)}$$
Зокрема, при $f=1$ на $A$
$$(\mu\otimes\nu)(A)=\int\nu(A(x))\,d\mu(x),\qquad\text{(IV, 8; 35}_2)$$
де $\nu(A(x))$ визначена для $\mu$-майже всіх $x$ (скінченна чи нескінченна). Це **принцип Кавальєрі**: дві фігури з рівними площами перерізів мають рівні об'єми (тест `test_35_2_cavalieri`; Lean `Atlas.An0408.cavalieri`).

![[an.04.08-cavalieri.webp]]

> [!thm] Наслідок 3 · с. 672 · *Null sets via sections*
> $(\mu\otimes\nu)$-вимірна множина $A\subset X\times Y$ має $(\mu\otimes\nu)$-міру нуль тоді й лише тоді, коли для $\mu$-майже всіх $x$ переріз $A(x)$ має $\nu$-міру нуль.
>
> *Спирається на:* (IV, 8; 35₂) · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]

^cor-78-3

> [!proof]- Доведення
> $(\mu\otimes\nu)(A)=\int\nu(A(x))\,d\mu(x)$ — *(IV, 8; 35₂)*. Інтеграл невід'ємної функції дорівнює нулю тоді й лише тоді, коли вона дорівнює нулю $\mu$-майже всюди — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. ∎ Тест `test_cor3_graph_is_null`; Lean `Atlas.An0408.cor3`.

Вимірність $A$ тут суттєва. Шварц зауважує: за допомогою аксіоми Церемело (вибору) можна побудувати $A\subset\mathbb R^2$, що перетинає кожну вертикаль $x=\mathrm{const}$ в одній точці, але не має $dx\otimes dy$-міри нуль — бо вона не вимірна. Це множина Серпінського. У класичній конструкції потрібна ще й гіпотеза континууму. Вона ж показує, що нерівність леми 2 може бути строгою: для $f=1_A$ ліва частина (IV, 8; 23) дорівнює 0, а права — ні.

![[an.04.08-sections.svg]]

> [!thm] Наслідок 4 · с. 673 · *Sections of measurable functions are measurable*
> Нехай $f$ — функція зі значеннями в метризовному сепарабельному просторі $F$. Якщо $f$ $(\mu\otimes\nu)$-вимірна, то для $\mu$-майже всіх $x\in X$ частинна функція $f_x\colon y\mapsto f(x,y)$ $\nu$-вимірна.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂ і зауваження]] · [[#^cor-78-3|наслідок 3]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel|борелівські множини]]

^cor-78-4

> [!proof]- Доведення
> 1. **Перерізи борелівських множин борелівські:** множини $A\subset X\times Y$, у яких переріз $A(x)$ (при фіксованому $x$) борелівський, утворюють σ-алгебру — *переріз сумісний з $\complement$ і зліченними $\bigcup$*. Вона містить усі відкриті множини — *переріз відкритої відкритий*. Отже, містить усі борелівські.
> 2. **Борелівські функції:** якщо $f$ борелівська, то для відкритої $\mathscr O\subset F$ маємо $f_x^{-1}(\mathscr O)=\big(f^{-1}(\mathscr O)\big)(x)$ — переріз борелівської множини, тобто борелівський. Отже, $f_x$ борелівська.
> 3. **Вимірні функції:** вимірна $f$ збігається з борелівською $g$ поза $(\mu\otimes\nu)$-нуль-множиною $A$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|зауваження після теореми 23₂]]; тут потрібна сепарабельність $F$*. Для $\mu$-майже всіх $x$ переріз $A(x)$ має $\nu$-міру нуль — *[[#^cor-78-3|наслідок 3]]*, і $f_x=g_x$ поза $A(x)$. Отже, $f_x$ вимірна. ∎

^proof-cor-78-4

> [!gap] Де потрібна «зліченність на нескінченності»
> Умова в теоремах 77 і 78 не декоративна: вона робить міри Радона **σ-скінченними** ($X=\bigcup H_n$, $\mu(H_n)<\infty$). Без неї Тонеллі хибна. Візьмемо $X=[0,1]$ зі звичайною топологією і $\mu=dx$, а $Y=[0,1]$ з *дискретною* топологією (локально компактний, але незліченний на нескінченності) і $\nu$ — лічильну міру. Для діагоналі $\Delta$ маємо $\int\nu(\Delta(x))\,dx=\int1\,dx=1$, але $\int\mu(\Delta^y)\,d\nu(y)=\sum_y0=0$. Шварц у першому доведенні (крок 1 теореми 78) використовує цю умову, щоб наблизити $f$ функціями з компактним носієм; mathlib натомість вимагає `SFinite`.

^gap-sigma-finite

> [!verify] с. 670–673
> Звірте: теорему 78 («Фубини — Фату») і (IV, 8; 32); доведення (функції $f_{M,K}$ «на стр. 521», теорема 36 Фату «два раза слева и один раз справа»); зауваження ($A_n$, «обобщение следствия 4»), (IV, 8; 33) і посилання на «замечание 2 после следствия 3 теоремы 39»; наслідок 1 і (IV, 8; 33₂); наслідок 2 і (IV, 8; 34); зауваження про $\iint_A$, (IV, 8; 35), (35₂); наслідок 3; зауваження про аксіому Церемело; наслідок 4 і доведення (σ-алгебра перерізів, «замечание после теоремы 23₂»).

^verify-p670

## Розбір (частина 3, с. 673–682): добутки функцій, кратні інтеграли, Вейєрштрасс

### Коли підінтегральна функція — добуток функції від $x$ і функції від $y$ (с. 673–677)

> [!thm] Теорема 79 · с. 673–674 · *Integral of $B(\vec f(x),\vec g(y))$*
> Нехай $\mu,\nu\ge0$ — міри на локально компактних, зліченних на нескінченності $X$ і $Y$; $\vec f\colon X\to\vec F$, $\vec g\colon Y\to\vec G$ ($\vec F$, $\vec G$, $\vec H$ — банахові), $B\colon\vec F\times\vec G\to\vec H$ — неперервне білінійне. Якщо $\vec f$ $\mu$-інтегровна (відповідно, вимірна), а $\vec g$ $\nu$-інтегровна (вимірна), то $B(\vec f,\vec g)\colon(x,y)\mapsto B(\vec f(x),\vec g(y))$ $(\mu\otimes\nu)$-інтегровна (вимірна), і
> $$\iint B(\vec f,\vec g)\,d(\mu\otimes\nu)=B\Big(\int\vec f\,d\mu,\int\vec g\,d\nu\Big).\qquad\text{(IV, 8; 36)}$$
> Навпаки, якщо $\vec F=\vec G=\vec H$ — скалярне поле, $B$ — звичайний добуток, функція $fg$ $(\mu\otimes\nu)$-інтегровна і жодна з $f$, $g$ не дорівнює нулю майже всюди, то $f$ $\mu$-інтегровна, а $g$ $\nu$-інтегровна.
>
> *Спирається на:* [[#^lem-79|лема]] · [[#^thm-77|теорема 77]] · [[#^thm-78|теорема 78]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45|теорема 45]]

^thm-79

У скалярному випадку (IV, 8; 36) — це
$$\iint f(x)g(y)\,d\mu(x)\,d\nu(y)=\Big(\int f\,d\mu\Big)\Big(\int g\,d\nu\Big).\qquad\text{(IV, 8; 37)}$$
Шварц підкреслює: з означення (IV, 8; 4) це *не* випливає, бо $f$ і $g$ — не неперервні функції з компактним носієм. Теорема 79 відрізняється від теорем Фубіні напрямком: там вимірність за $\mu\otimes\nu$ була дана, а тут її треба *вивести* з вимірності за $\mu$ і за $\nu$ (виноска Шварца). Тести `test_thm79_37_product_of_integrable` (для $e^{-|x|}$ і $1/(1+y^2)$ на необмежених проміжках) і `test_thm79_36_bilinear_matrix_product` ($B$ — множення матриць); Lean `Atlas.An0408.thm79`.

**Обернене твердження** доводять одразу. Якщо $fg$ інтегровна, то за теоремою Фубіні — Лебега для $\mu$-майже всіх $x$ функція $y\mapsto f(x)g(y)$ $\nu$-інтегровна. Оскільки $f$ не нуль майже всюди, знайдеться хоча б одне таке $x$ з $f(x)\ne0$ — тоді $g$ інтегровна. Так само для $f$. Шварц у виносці зауважує, що без умови «не нуль майже всюди» це хибно: при $g=0$ функція $f(x)g(y)=0$ інтегровна для будь-якої $f$ (тест `test_thm79_converse_needs_nonnull_factor`).

> [!thm] Лема · с. 674–675 · *$A\times Y$ is null if $A$ is*
> Якщо $A\subset X$ має $\mu$-міру нуль, то $A\times Y$ має $(\mu\otimes\nu)$-міру нуль.
>
> *Спирається на:* (IV, 8; 33) · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open|зовнішня міра через відкриті множини]]

^lem-79

Лема важлива тому, що при $\mu(A)=0$ міра $\nu(Y)$ може бути нескінченною. Ми вже бачили, що на площині пряма, паралельна осі, має $dx\,dy$-міру нуль.

> [!proof]- Доведення
> 1. **Компакт у $Y$:** нехай $\varepsilon>0$ і $K\subset Y$ — компакт. Він має скінченну міру, і є відкрите $\mathscr O'\supset K$ з $\nu(\mathscr O')\le\nu(K)+1$ — *зовнішня регулярність, §04.03*.
> 2. **Окіл $A$:** є відкрите $\mathscr O\supset A$ з $\mu(\mathscr O)\le\varepsilon/(\nu(K)+1)$ — *$\mu(A)=0$ і означення зовнішньої міри*.
> 3. **Добуток відкритих:** $\mathscr O\times\mathscr O'$ відкрите в $X\times Y$, а отже, $(\mu\otimes\nu)$-вимірне. Формула (IV, 8; 33) для його індикатора дає
> $$(\mu\otimes\nu)(\mathscr O\times\mathscr O')=\mu(\mathscr O)\,\nu(\mathscr O')\le\varepsilon.\qquad\text{(IV, 8; 38)}$$
> Тому $(\mu\otimes\nu)^*(A\times K)\le\varepsilon$, і, оскільки $\varepsilon$ довільне, $(\mu\otimes\nu)(A\times K)=0$.
> 4. **Вичерпання:** $Y=\bigcup K_n$ — *зліченність на нескінченності*, тож $A\times Y=\bigcup A\times K_n$ — зліченне об'єднання нуль-множин. ∎ Тест `test_lemma_null_times_infinite`; Lean `Atlas.An0408.null_times_univ`.

^proof-lem-79

![[an.04.08-null-strip.svg]]

> [!proof]- Доведення прямого твердження теореми 79 (с. 675–676)
> 1. **Вимірність:** $\vec f$ (відповідно $\vec g$) вимірна, тож має апроксимуючу послідовність неперервних функцій — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]*. З неї можна виділити підпослідовність $\vec f_n$ ($\vec g_n$), що збігається до $\vec f$ ($\vec g$) поза $\mu$-нуль-множиною $\complement A$ ($\nu$-нуль-множиною $\complement B$) — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38|теорема 38]]*. Функції $B(\vec f_n,\vec g_n)$ неперервні й збігаються до $B(\vec f,\vec g)$ на $A\times B$. Доповнення $\complement(A\times B)=(\complement A\times Y)\cup(X\times\complement B)$ — нуль-множина — *[[#^lem-79|лема]]*. Отже, $B(\vec f,\vec g)$ вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]*.
> 2. **Оцінка норми:**
> $$\iint^*\|B(\vec f,\vec g)\|\,d(\mu\otimes\nu)\le\|B\|\iint^*\|\vec f(x)\|\,\|\vec g(y)\|\,d\mu(x)\,d\nu(y).\qquad\text{(IV, 8; 39)}$$
> 3. **Фубіні — Фату для норм:** $(x,y)\mapsto\|\vec f(x)\|\|\vec g(y)\|\ge0$ вимірна, тож
> $$\iint\|\vec f(x)\|\|\vec g(y)\|\,d\mu\,d\nu=\int d\mu(x)\int\|\vec f(x)\|\|\vec g(y)\|\,d\nu(y)\qquad\text{(IV, 8; 40)}$$
> — *[[#^thm-78|теорема 78]]*. Внутрішній інтеграл дорівнює $\|\vec f(x)\|\int\|\vec g\|\,d\nu$, і весь вираз — $\big(\int\|\vec f\|d\mu\big)\big(\int\|\vec g\|d\nu\big)<\infty$. Вимірна функція зі скінченним верхнім інтегралом норми інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*.
> 4. **Фубіні — Лебег:** $\iint B(\vec f,\vec g)\,d(\mu\otimes\nu)=\int d\mu(x)\int B(\vec f(x),\vec g(y))\,d\nu(y)$ (IV, 8; 41) — *[[#^thm-77|теорема 77]]*.
> 5. **Лінійні неперервні відображення виносимо:** при фіксованому $x$ відображення $\vec g\mapsto B(\vec f(x),\vec g)$ лінійне неперервне з $\vec G$ в $\vec H$, тож $\int B(\vec f(x),\vec g(y))\,d\nu(y)=B\big(\vec f(x),\int\vec g\,d\nu\big)$ (IV, 8; 42) — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45|теорема 45]]*. Звідси (IV, 8; 43). Ще раз теорема 45 для $\vec f\mapsto B\big(\vec f,\int\vec g\,d\nu\big)$ дає (IV, 8; 44), тобто (IV, 8; 36). ∎

^proof-79

У скалярному випадку кінець доведення простіший (IV, 8; 44₂): досить знати, що $f(x)g(y)$ інтегровна, і тоді $\iint fg=\int d\mu(x)\int f(x)g(y)\,d\nu(y)=\int f\,d\mu\int g\,d\nu$.

> [!thm] Наслідок 1 · с. 676–677, (IV, 8; 45) · *Measure of a rectangle*
> Якщо $A\subset X$ $\mu$-вимірна, а $B\subset Y$ $\nu$-вимірна (з конечними чи нескінченними мірами), то $A\times B$ $(\mu\otimes\nu)$-вимірна і
> $$(\mu\otimes\nu)(A\times B)=\mu(A)\,\nu(B)\le+\infty,\qquad\text{(IV, 8; 45)}$$
> де добуток вважається нулем, якщо один з множників нуль, навіть коли другий $+\infty$. Зокрема, $(\mu\otimes\nu)(X\times Y)=\mu(X)\nu(Y)$. Навпаки, якщо $A\times B$ вимірна і жодна з $A$, $B$ не має міри нуль, то $A$ $\mu$-вимірна, а $B$ $\nu$-вимірна.
>
> *Спирається на:* [[#^thm-79|теорема 79]] для $f=1_A$, $g=1_B$

^cor-79-1

Тест `test_cor1_45_rectangles`; Lean `Atlas.An0408.rect`. Умова $0\cdot\infty=0$ — це лема вище.

> [!thm] Наслідок 2 · с. 677 · *Product of densities*
> Нехай $\mu,\nu\ge0$, $p$ — комплексна функція на $X$, локально $\mu$-інтегровна, $q$ — на $Y$, локально $\nu$-інтегровна. Тоді $p\otimes q\colon(x,y)\mapsto p(x)q(y)$ локально $(\mu\otimes\nu)$-інтегровна, і міра $(p\otimes q)(\mu\otimes\nu)$ збігається з $p\mu\otimes q\nu$.
>
> *Спирається на:* [[#^thm-79|теорема 79]] · [[an.04.05 Multiplying a measure by a function (densities)#^def-product|міра з густиною]] · [[#^cor-74|єдиність]]

^cor-79-2

Обидві міри мають на $u\otimes v$ одне й те саме значення $\big(\int pu\,d\mu\big)\big(\int qv\,d\nu\big)$ — далі єдиність (примітка на с. 661). Наприклад, закон пари незалежних величин з густинами $p_X$, $p_Y$ має густину $p_X(x)p_Y(y)$ (тест `test_cor2_density_products`).

### Кратні інтеграли довільної кратності (с. 677–679)

Для трьох локально компактних $X$, $Y$, $Z$ з мірами $\lambda$, $\mu$, $\nu$ теорема, аналогічна теоремі 73, одразу дає міру $\lambda\otimes\mu\otimes\nu$ на $X\times Y\times Z$ з
$$(\lambda\otimes\mu\otimes\nu)(u\otimes v\otimes w)=\lambda(u)\mu(v)\nu(w).\qquad\text{(IV, 8; 46)}$$
Інтеграли за нею — **потрійні**; так само означуються інтеграли будь-якої скінченної кратності. Можна також спершу побудувати $\lambda\otimes\mu$ на $X\times Y$, потім $(\lambda\otimes\mu)\otimes\nu$ на $(X\times Y)\times Z=X\times Y\times Z$. З (IV, 8; 46) і (IV, 8; 4) обидві міри збігаються на $u\otimes v\otimes w$, тож рівні — це **асоціативність тензорного добутку** (Lean `Atlas.An0408.assoc`).

Метод теореми 75 і теореми Фубіні переносяться. Наприклад, якщо $\vec f$ інтегровна за $\lambda\otimes\mu\otimes\nu$ (або вимірна і $\ge0$), то інтеграл (IV, 8; 47) можна обчислити як
$$\int d\mu(y)\iint\vec f\,d\lambda(x)\,d\nu(z),\qquad\iint d\mu(y)\,d\nu(z)\int\vec f\,d\lambda(x),\qquad\int d\mu(y)\int d\lambda(x)\int\vec f\,d\nu(z)\qquad\text{(IV, 8; 48–50)}$$
— кожен внутрішній інтеграл має сенс майже всюди за рештою змінних, і **всі три результати збігаються** (тест `test_48_50_triple_orders`).

**Об'єми.** Якщо $X=Y=Z=\mathbb R$ з мірою Лебега, то $dx\otimes dy\otimes dz$ — міра об'ємів у $\mathbb R^3$. Для вимірної $A\subset\mathbb R^3$ за (IV, 8; 35) і теоремою Фубіні — Фату
$$V(A)=\int S(z)\,dz\le+\infty,\qquad S(z)=\iint_{A(z)}dx\,dy,\qquad\text{(IV, 8; 51–52)}$$
де $S(z)$ — площа перерізу $A(z)$ площиною, перпендикулярною до осі $z$. Ту саму величину дає
$$V(A)=\iint l(x,y)\,dx\,dy,\qquad l(x,y)=\int_{A(x,y)}dz,\qquad\text{(IV, 8; 53–54)}$$
де $l(x,y)$ — «довжина» перерізу прямою, паралельною осі $z$. Нарешті, $\mathbb R^n$ — добуток $n$ екземплярів $\mathbb R$, і $dx_1\otimes\dots\otimes dx_n$ — **канонічна міра**, або **міра Лебега**, на $\mathbb R^n$; позначення $dx$ або $dx_1\dots dx_n$. Шварц у виносці зауважує, що запис $dx_1\otimes dx_2\otimes\dots$ некоректний: усі множники — та сама міра на тому самому $\mathbb R$. Правильно було б писати $1(x_1)dx_1$ тощо.

![[an.04.08-cone.webp]]

### Широка збіжність тензорних добутків і теорема Вейєрштрасса (с. 679–682)

> [!thm] Теорема 80 · с. 679 · *Narrow convergence of tensor products*
> Якщо $\mu_n\to\mu$ широко на $X$ і $\nu_n\to\nu$ широко на $Y$, то $\mu_n\otimes\nu_n\to\mu\otimes\nu$ широко на $X\times Y$.
>
> *Спирається на:* [[#^thm-75|теорема 75]] · [[an.04.07 Narrow convergence of Radon measures#^cor-66|наслідок 3 теореми 66]] · [[an.04.07 Narrow convergence of Radon measures#^cor-65|наслідок 2 теореми 65]]

^thm-80

> [!proof]- Доведення
> 1. **Внутрішні інтеграли:** нехай $\varphi\in\mathscr C(X\times Y)$ з носієм у $H\times K$. Тоді $\psi_n(x)=\int\varphi(x,y)\,d\nu_n(y)\to\psi(x)=\int\varphi(x,y)\,d\nu(y)$ для кожного $x$ — *широка збіжність $\nu_n$*.
> 2. **Рівномірність:** ця збіжність рівномірна за $x$ з компакта — *[[an.04.07 Narrow convergence of Radon measures#^cor-66|наслідок 3 теореми 66]]: частинні функції $\varphi_x$ утворюють компактну сім'ю в $\mathscr C_K(Y)$*. При $x\notin H$ усі $\psi_n(x)=0$. Отже, $\psi_n\to\psi$ рівномірно на $H$ з носіями в $H$.
> 3. **Зовнішній інтеграл:** $\mu_n\to\mu$ широко, $\psi_n\to\psi$ рівномірно з носіями в одному компакті, тож $\mu_n(\psi_n)\to\mu(\psi)$ — *[[an.04.07 Narrow convergence of Radon measures#^cor-65|наслідок 2 теореми 65]] (рухомі пробні функції)*. Ліва частина — $(\mu_n\otimes\nu_n)(\varphi)$, права — $(\mu\otimes\nu)(\varphi)$ — *(IV, 8; 10)*. ∎ Тест `test_thm80_narrow_convergence_of_products`.

^proof-80

Приклад: суми Рімана $\rho_n=\frac1n\sum_k\delta_{(k/n)}\to dx$ на $[0,1]$, а гаусові $\nu_n=N(\frac12,n^{-2})\to\delta_{(1/2)}$. Тоді $\rho_n\otimes\nu_n\to dx\otimes\delta_{(1/2)}$ — рівномірна маса на відрізку $[0,1]\times\{\frac12\}$. Задача 2 вище — частинний випадок $\nu_n=\rho_n$.

![[an.04.08-tensor-narrow.svg]]

> [!thm] Наслідок · с. 679–680 · *Polynomial approximate identity in ℝⁿ*
> Існує послідовність многочленів $P_l\ge0$ на $\mathbb R^n$, для якої $P_l\,dx\to\delta$ широко ($dx=dx_1\otimes\dots\otimes dx_n$).
>
> *Спирається на:* [[an.04.07 Narrow convergence of Radon measures#^thm-68|теорема 68]] · [[#^thm-80|теорема 80]]

^cor-80

Доведення: за [[an.04.07 Narrow convergence of Radon measures#^thm-68|теоремою 68]] є многочлени $Q_l\ge0$ на $\mathbb R$ з $Q_l\,dx\to\delta$. Тоді $P_l(x_1,\dots,x_n)=Q_l(x_1)\cdots Q_l(x_n)\ge0$ — многочлени, і $P_l\,dx=Q_l\,dx_1\otimes\dots\otimes Q_l\,dx_n\to\delta\otimes\dots\otimes\delta=\delta$ — *теорема 80 ($n-1$ разів) і (IV, 8; 17)* (тест `test_cor80_landau_products_to_dirac`).

> [!thm] Теорема 80₂ (Вейєрштрасс) · с. 680 · *Weierstrass polynomial approximation*
> Нехай $K$ — компакт у $\mathbb R^n$, $\vec f$ — неперервна функція на $K$ зі значеннями в банаховому $\vec F$. Тоді для кожного $\varepsilon>0$ є многочлен $\vec Q$ на $\mathbb R^n$ зі значеннями в $\vec F$ з $\max_{x\in K}\|\vec f(x)-\vec Q(x)\|\le\varepsilon$. Інакше: є послідовність многочленів $\vec Q_k$, що збігається до $\vec f$ рівномірно на $K$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^cor-decomposable|наслідок 8 теореми 11]] · [[#^cor-80|наслідок теореми 80]] · [[an.04.07 Narrow convergence of Radon measures#^cor-66|наслідок 3 теореми 66]]

^thm-80-2

> [!proof]- Доведення (с. 680–681)
> 1. **Розкладне наближення:** є неперервна розкладна функція з компактним носієм $\vec g=\sum_{i=1}^N\vec g_i\alpha_i$, $\alpha_i\in\mathscr C(\mathbb R^n)$, $\vec g_i\in\vec F$, з $\|\vec f-\vec g\|\le\varepsilon/2$ на $K$ — *[[an.04.02 Radon measures on a locally compact space#^cor-decomposable|наслідок 8 теореми 11]]* (виноска: там $\vec f$ була задана на всьому $X$ з компактним носієм, але важливі лише значення на $K$).
> 2. **Згортка з ядром:** нехай $P_l$ — многочлени з [[#^cor-80|наслідку]]. Покладемо
> $$\vec Q_l(x)=\int_{\mathbb R^n}\vec g(x-t)P_l(t)\,dt=\int_{\mathbb R^n}P_l(x-t)\vec g(t)\,dt\qquad\text{(IV, 8; 55)}$$
> — інтеграли від неперервних функцій з компактним носієм.
> 3. **$\vec Q_l$ — многочлен:** $P_l=\sum_pc_px^p$ (мультиіндекси $p\in\mathbb N^n$, $x^p=x_1^{p_1}\cdots x_n^{p_n}$). Біном дає $(x-t)^p=\sum_{q\le p}\binom pqx^q(-t)^{p-q}$, тож
> $$\vec Q_l(x)=\sum_{p,q\le p}c_p\binom pqx^q\int(-t)^{p-q}\vec g(t)\,dt=\sum_q\vec d_qx^q\qquad\text{(IV, 8; 56)}$$
> — *лінійність інтеграла*.
> 4. **Рівномірна збіжність на $K$:** через розкладність $\vec g$ досить показати, що $\int\alpha_i(x-t)P_l(t)\,dt\to\alpha_i(x)=\int\alpha_i(x-t)\,d\delta(t)$ рівномірно за $x\in K$. Функція $(x,t)\mapsto\alpha_i(x-t)$ неперервна на $K\times\mathbb R^n$, і при $x\in K$ частинні функції $t\mapsto\alpha_i(x-t)$ мають носій у фіксованому компакті $K-T_i$ ($T_i=\operatorname{supp}\alpha_i$) — *[[an.04.07 Narrow convergence of Radon measures#^cor-66|наслідок 3 теореми 66]] з ролями $x$ і $t$ навпаки*. Тож $\|\vec Q_l-\vec g\|\le\varepsilon/2$ на $K$ при великих $l$, і $\|\vec Q_l-\vec f\|\le\varepsilon$. ∎ Тест `test_thm80_2_weierstrass_is_polynomial_and_converges` (коефіцієнти з (56) дають ту саму функцію, що й пряма згортка, і похибка на $K$ спадає).

^proof-80-2

![[an.04.08-weierstrass.svg]]

Шварц зауважує, що є інші доведення теореми Вейєрштрасса, але це дає значно сильніші результати. Якщо $\vec f$ неперервна на всьому $\mathbb R^n$, то $\vec g$ з компактним носієм будується простіше: $\vec g=\alpha\vec f$, де $\alpha\in\mathscr C^\infty$ з компактним носієм і $\alpha=1$ в околі $K$. Тоді $\vec g=\vec f$ поблизу $K$, і $\vec Q_l\to\vec f$ рівномірно на $K$. Правда, тепер $\vec g$ не розкладна, і наслідок 3 теореми 66 напряму не застосувати. Легко перевірити, що розкладність потрібна була лише для векторних мір; для скалярних мір доведення працює й для векторних функцій.

> [!thm] Наслідок: одночасне наближення похідних · с. 682 · *Simultaneous approximation of derivatives*
> Якщо в околі компакта $K$ функція $\vec f$ класу $C^m$, а $\alpha\in C^m$ з носієм у цьому околі, то $\vec g=\alpha\vec f\in C^m(\mathbb R^n)$ і для кожного $|p|\le m$ похідні $D^p\vec Q_l\to D^p\vec f$ рівномірно на $K$. Тобто многочленне наближення можна здійснити **одночасно для $\vec f$ і її похідних**.
>
> *Спирається на:* [[#^thm-80-2|теорема 80₂]] · диференціювання під знаком інтеграла (наслідок теореми 115, §04.11)

^cor-80-2

Справді, $D^p\vec Q_l(x)=\int D^p\vec g(x-t)P_l(t)\,dt$ (IV, 8; 57) — найпростіший випадок диференціювання під знаком інтеграла, і ми повертаємося до вихідної задачі з $D^p\vec g$ замість $\vec g$.

> [!verify] с. 673–682
> Звірте: теорему 79 і (IV, 8; 36), виноску про вимірність; обернене твердження, (IV, 8; 37), виноску про $B=0$, $f=0$; доведення оберненого; лему і доведення ($\mathscr O'\supset K$, $\nu(\mathscr O')\le\nu(K)+1$, $\mu(\mathscr O)\le\varepsilon/(\nu(K)+1)$, (IV, 8; 38)); «Окончание доказательства прямого утверждения теоремы» (теореми 32, 38, 23, лема, (39)–(44), теорема 45; у номері (42) на скані «(VI, 8; 42)» — описка); зауваження (44₂); наслідок 1, (IV, 8; 45), «0·∞»; наслідок 2 і «примечание на стр. 661»; «Обобщение на произвольные кратные интегралы», (46)–(54), «ассоциативность тензорного произведения», виноску про $dx_1\otimes dx_2$; «Широкая сходимость тензорных произведений», теорему 80 і доведення (наслідок 3 теореми 66, наслідок 2 теореми 65); наслідок; теорему 80₂ («теорема Вейерштрасса о полиномиальной аппроксимации»), доведення, (55)–(56), «следствии 8 из теоремы 11», виноску; зауваження; абзац про $C^m$ і (57).

^verify-p673

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| (IV, 8; 16) — перестановка | $\varphi$ неперервна з компактним носієм | $(x^2-y^2)/(x^2+y^2)^2$ на $]0,1]^2$: повторні інтеграли $\pm\pi/4$ |
| теорема 77 | $\vec f$ інтегровна за $\mu\otimes\nu$ | (IV, 8; 26): обидва повторні інтеграли існують, але $\pi/4\ne-\pi/4$; дискретно — $a_{ii}=1$, $a_{i,i+1}=-1$ |
| теореми 77–78 | $X$, $Y$ зліченні на нескінченності (σ-скінченність) | $dx\otimes$ лічильна міра на $[0,1]^2$, діагональ: повторні інтеграли 1 і 0 |
| теорема 78 | $f\ge0$ | див. (IV, 8; 26): знакозмінна $f$ — повторні інтеграли різні |
| теорема 79, обернене | жодна з $f$, $g$ не нуль майже всюди | $g=0$: $f(x)\cdot0$ інтегровна для будь-якої $f$, навіть $f=1$ на $\mathbb R$ |
| (IV, 8; 45) | — | $0\cdot\infty=0$ — не домовленість, а лема: $\{0\}\times\mathbb R$ має площу 0 |
| (IV, 8; 37) з (IV, 8; 4) | $f$, $g$ неперервні з компактним носієм | для $e^{-|x|}$, $1/(1+y^2)$ потрібна теорема 79, а не означення |
| теорема 80₂ | $K$ компактний | на $\mathbb R$ многочлен не наближає $\sin x$ рівномірно: $|Q(x)-\sin x|\to\infty$ при $\deg Q\ge1$ |
| теорема 78, наслідок 3 | $f$ (множина $A$) вимірна | множина Серпінського: кожен вертикальний переріз — точка, але $A$ не нуль-множина |
| теорема 77: $\vec f_x$ інтегровна | лише для майже всіх $x$ | $\vec f$, змінена на прямій $x=a$ на $1/|y|$ — інтеграл той самий |
| $\mu\otimes\nu\ge0$ | обидві міри $\ge0$ | $\delta_{(0)}\otimes(-\delta_{(0)})=-\delta_{(0,0)}$ на $\varphi\ge0$ від'ємна |
| теорема 73 (єдиність) | значення на *всіх* $u\otimes v$ | лише «діагональні» $u\otimes u$ не визначають міру: $\delta_{(0,1)}$ і $\delta_{(1,0)}$ обидві дають $u(0)u(1)$ (вправа 3) |
| скалярні міри | $\dim\vec F<\infty$ для векторних | векторні міри в нескінченновимірних $\vec F$ можуть мати нескінченну варіацію — (IV, 8; 13) не працює |

## Застосування

### Ймовірність і статистика

> [!app] Незалежність = тензорний добуток законів
> Величини $X$, $Y$ незалежні ⇔ закон пари $P_{(X,Y)}=P_X\otimes P_Y$ ⇔ $E[u(X)v(Y)]=E[u(X)]E[v(Y)]$ для всіх неперервних обмежених $u$, $v$. Остання умова — це (IV, 8; 5), а «досить перевірити на розкладних функціях» — теорема 74. Добуток $N(0,1)\otimes N(0,1)$ ізотропний (густина залежить лише від $x^2+y^2$). За теоремою Гершеля — Максвелла (вправа 4) це характеризує гаусів закон, і так Максвелл вивів розподіл швидкостей молекул. У статистиці $\mu^{\otimes n}$ — закон вибірки з $n$ незалежних спостережень, а функція правдоподібності — густина цього добутку.

![[an.04.08-gaussian-product.webp]]

### Machine learning і Scientific ML

> [!ml] Розкладні наближення: від DeepONet до тензорних мереж
> - Теорема 74 — прототип теорем універсальної апроксимації для операторного навчання. DeepONet подає $G(u)(y)\approx\sum_{k=1}^pb_k(u)\,t_k(y)$ — сума розкладних функцій «вхід ⊗ точка». Густина таких сум (Чень — Чень, 1995) доводиться саме як тут: розбиттям одиниці або Стоуном — Вейєрштрассом.
> - Скільки доданків потрібно? На сітці найкраще наближення рангу $r$ дає SVD з похибкою $\sigma_{r+1}$ (Еккарт — Янг). Для гладких ядер $\sigma_k$ спадає експоненціально, для ядер зі зламом — степенево (задача 3). На цьому побудовані low-rank апроксимації ядер (Найстрем), розділювані згортки (Gaussian blur = 1D ⊗ 1D), LoRA ($W+AB$ — сума $r$ розкладних матриць) і тензорні мережі (tensor train) для багатовимірних функцій і квантових станів.
> - Факторизовані (середньопольові) апроксимації в варіаційному виведенні: $q(z_1,\dots,z_n)=q_1\otimes\dots\otimes q_n$ — тензорний добуток мір. Він не бачить кореляцій, і саме тому mean-field недооцінює дисперсію.

> [!app] Фубіні в теорії ймовірностей
> - Формула $E[X]=\int_0^\infty P(X>t)\,dt$ для $X\ge0$ — це Тонеллі для $1_{\{0<t<X(\omega)\}}$ на $\Omega\times[0,\infty[$.
> - Ймовірність «перегонів» $P(X<Y)=\iint_{x<y}p_X\otimes p_Y$ (задача 8) і згортка $p_{X+Y}=p_X*p_Y$ — подвійні інтеграли по перерізах, тобто (IV, 8; 35).
> - Повна ймовірність $P(A)=\int P(A\mid X=x)\,dP_X(x)$ — принцип Кавальєрі (IV, 8; 35₂) для марковських ядер.
> - Обмін $E$ і $\int dt$ у стохастичному аналізі ($E\int_0^TX_t\,dt=\int_0^TE X_t\,dt$) — Фубіні на $\Omega\times[0,T]$, і саме тому процеси вимагають *спільної* вимірності за $(\omega,t)$ (наслідок 4).

> [!ml] Фубіні в ML: репараметризація, ELBO, Monte Carlo
> - Градієнт очікування $\nabla_\theta E_{z\sim q}[f_\theta(z)]=E[\nabla_\theta f_\theta(z)]$ і reparametrization trick спираються на обмін інтегралів (або похідної й інтеграла) з домінуванням — умова «$\iint|f|<\infty$» з наслідку 2.
> - Мінібатчевий SGD: $E_{\text{batch}}E_{\text{data}}$ переставляються, бо функція втрат обмежена знизу (Тонеллі) або інтегровна.
> - Подвійна сума $\sum_{i,j}$ у ядерних методах (MMD, $\sum_{i,j}k(x_i,y_j)$) — інтеграл за добутком емпіричних мір; незміщені оцінки будуються на перестановці сум.

> [!app] Теорема Вейєрштрасса в $\mathbb R^n$ і універсальна апроксимація
> Теорема 80₂ — прародичка теорем універсальної апроксимації: щільність многочленів у $\mathscr C(K)$ для $K\subset\mathbb R^n$ (а для $C^m$ — разом з похідними, наслідок). Звідси — поліноміальний хаос (UQ), спектральні методи і PINN-аргументи «мережа може наблизити розв'язок разом з похідними, що входять у рівняння». Конструкція через ядро Ландау — та сама, що згладжування згорткою (mollifier) у теорії розподілів і в доведеннях щільності для нейромереж.

### Фізика: моменти інерції і повторні інтеграли

> [!app] Маса, центр мас, момент інерції
> Маса тіла $\iiint\rho\,dx\,dy\,dz$ обчислюється «шарами» — принцип Кавальєрі з густиною. Момент інерції кулі $\frac25MR^2$ — інтеграл $\int(x^2+y^2)\,dm$ по перерізах. Ці обчислення законні, бо $\rho\ge0$ (Тонеллі): жодної перевірки інтегровності не потрібно.

### Чисельні методи

> [!app] Квадратури на добутках
> Добуток квадратурних формул $\sum w_i\delta_{(x_i)}\otimes\sum w_j\delta_{(y_j)}=\sum w_iw_j\delta_{(x_i,y_j)}$ (IV, 8; 18) — тензорна квадратура (Гаусс × Гаусс на квадраті). Вона точна на $P_n\otimes P_n$, але вимагає $n^d$ вузлів — «прокляття вимірності». Розріджені сітки Смоляка беруть лише частину тензорних доданків. Метод Монте-Карло замінює $\mu^{\otimes d}$ емпіричною мірою, і там похибка від $d$ не залежить.

### Фізика

> [!app] Незалежні підсистеми й сепарабельні стани
> Класичний стан двох незалежних систем — добуток мір у фазовому просторі $\Gamma_1\times\Gamma_2$. Ентропія і вільна енергія адитивні, бо $\log(p\otimes q)=\log p+\log q$. Квантовий аналог — тензорний добуток гільбертових просторів. Змішаний стан, що є опуклою комбінацією добутків $\rho_A\otimes\rho_B$, — сепарабельний, інакше — заплутаний. Сепарабельні стани утворюють замикання опуклих комбінацій добутків — пряма аналогія з $\Gamma_{H\times K}$.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| тензорний добуток мір | product (tensor product) of measures | тензорное произведение мер | produit tensoriel de mesures |
| міра-добуток | product measure | мера-произведение | mesure produit |
| подвійний (кратний) інтеграл | double (multiple) integral | двойной (кратный) интеграл | intégrale double (multiple) |
| розкладна функція | decomposable function, elementary tensor | разложимая функция | fonction décomposable |
| теорема про густину | density theorem | теорема о плотности | théorème de densité |
| повторне інтегрування | iterated integration | последовательные простые интегрирования | intégrations successives |
| перестановка порядку інтегрування | interchange of the order of integration | перестановка знаков интегрирования | interversion des intégrations |
| теорема Фубіні — Лебега | Fubini's theorem | теорема Фубини — Лебега | théorème de Fubini–Lebesgue |
| теорема Фубіні — Фату (Тонеллі) | Tonelli's theorem, Fubini–Tonelli | теорема Фубини — Фату | théorème de Fubini–Tonelli |
| частинна функція | section, partial function | частная функция | fonction partielle |
| переріз множини | section (slice) of a set | сечение множества | coupe d'un ensemble |
| принцип Кавальєрі | Cavalieri's principle | — | principe de Cavalieri |
| потрійний (кратний) інтеграл | triple (multiple) integral | тройной (кратный) интеграл | intégrale triple (multiple) |
| асоціативність тензорного добутку | associativity of the product measure | ассоциативность тензорного произведения | associativité du produit tensoriel |
| канонічна міра, міра Лебега на $\mathbb R^n$ | Lebesgue measure on $\mathbb R^n$ | каноническая мера, мера Лебега | mesure de Lebesgue |
| теорема Вейєрштрасса | Weierstrass approximation theorem | теорема Вейерштрасса о полиномиальной аппроксимации | théorème d'approximation de Weierstrass |
| білінійне відображення | bilinear map | билинейное отображение | application bilinéaire |
| зліченний на нескінченності | countable at infinity, σ-compact | счетный в бесконечности | dénombrable à l'infini |

> [!verify] Термінологія
> Зі скану: «Тензорное произведение мер», «мера-произведение», «двойным интегралом», «кратных интегралов», «теорема о плотности», «последовательных простых интегрирований», «перестановке знаков интегрирования», «билинейным отображением», «счетны в бесконечности». «Розкладна функція» — Шварц пише «“разложимые” функции» (у лапках), с. 658. Також «теорема Фубини — Лебега», «Фубини — Фату», «частная функция», «сечение множества A вертикалью». Французькі — наші; «принцип Кавальєрі» — наш термін, у Шварца формула (IV, 8; 35₂) без назви.

^verify-terms

## Код і тести

- `src/mathkit/core/product_measures.py` (новий модуль; міри на прямій — з `core/radon.py`):
  - розкладні функції й густина: `tensor`, `support_box`, `tent_partition`, `partition_approx` (IV, 8; 7), `sup_error`, `modulus_of_continuity`;
  - побудова: `partial_integral` (IV, 8; 9), `tensor_apply` (обидва порядки, (IV, 8; 10), (15)), `tensor_atoms` (IV, 8; 18), `apply_atoms2`, `atomic_support`, `total_mass_abs`;
  - контрприклад і застосування: `fubini_counter_f`, `fubini_counter_inner_y`, `fubini_counter_iterated`, `separable_svd`, `separable_rank_r`, `gaussian`, `laplace`, `isotropy_defect`;
  - частина 2: `iterated` (повторний інтеграл у заданому порядку), `polar_abs_mass`, `double_series_counter`, `frullani`, `cavalieri`, `graph_cover_area`, `laplace_gaussian_trick`;
  - частина 3: `product_integral` ((IV, 8; 37)), `null_strip_cover` (лема), `rectangle_measure` ((45)), `triple_orders` ((48)–(50)), `volume_by_slices`, `volume_by_sticks` ((51)–(54)), `landau_coeffs`, `weierstrass_2d` ((56) у $\mathbb R^2$), `poly2_eval`, `convolve_2d_direct`.
- Тести: `tests/theorems/test_an_04_08_product_measures.py` (48; hypothesis генерує змішані знакозмінні міри $\sum c\delta+p\,dx$ і нерозкладні пробні функції).
- Рисунки: `src/mathkit/figures/analysis/an_04_product_measures.py` (16; обертові webp — поверхні $N\otimes N$ і Лаплас ⊗ Лаплас, перерізи кулі й тіла Штейнмеца, об'єм конуса двома способами).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/ProductMeasures.lean`
> - (IV, 8; 4–5): `Atlas.An0408.formula5`, `Atlas.An0408.rect`;
> - єдиність: `Atlas.An0408.thm73_unique`;
> - (IV, 8; 16): `Atlas.An0408.swap`;
> - (IV, 8; 17): `Atlas.An0408.dirac_prod`;
> - (IV, 8; 19), (19₂): `Atlas.An0408.add_left`, `Atlas.An0408.add_right`, `Atlas.An0408.smul_left`, `Atlas.An0408.total_mass`;
> - теорема 77: `Atlas.An0408.thm77`, `Atlas.An0408.thm77_sections`; теорема 78: `Atlas.An0408.thm78`;
> - (IV, 8; 35₂): `Atlas.An0408.cavalieri`; наслідок 3: `Atlas.An0408.cor3`;
> - теорема 79: `Atlas.An0408.thm79`; лема с. 674: `Atlas.An0408.null_times_univ`; асоціативність: `Atlas.An0408.assoc`.
>
> У mathlib добуток мір будується через міри множин (Measure.prod), а не через лінійні форми на $\mathscr C(X\times Y)$. Зв'язок між двома підходами дає теорема Ріса — Маркова — Какутані.

## Вправи

**1.** Доведіть, що $\Gamma_{H\times K}$ — підалгебра $\mathscr C(X\times Y)$ (замкнена щодо множення), і виведіть теорему 74 для компактних $X$, $Y$ зі Стоуна — Вейєрштрасса.

> [!solution]-
> 1. **Алгебра:** $(u\otimes v)(u'\otimes v')=(uu')\otimes(vv')$, а носії $uu'$, $vv'$ лежать у $H$, $K$. Добуток сум — сума добутків.
> 2. **Розділення точок:** для $(x,y)\ne(x',y')$, скажімо $x\ne x'$, візьмемо $u$ з $u(x)\ne u(x')$ і $v$ з $v(y)=v(y')=1$ — *[[an.04.02 Radon measures on a locally compact space#^cor-urysohn|лема Урисона]]*. Тоді $u\otimes v$ розділяє точки.
> 3. **Стоун — Вейєрштрасс:** при $X=H$, $Y=K$ компактних алгебра містить $1\otimes1$ і розділяє точки, тому щільна в $\mathscr C(X\times Y)$ (для комплексних — ще й замкнена щодо спряження: $\overline{u\otimes v}=\bar u\otimes\bar v$). ∎

**2.** Обчисліть $(dx\otimes dy)(u\otimes v)$ для трапецій $u$, $v$ і покажіть, що при звуженні трапецій до індикаторів $[0,a]$, $[0,b]$ значення прямує до $ab$ — площі прямокутника.

> [!solution]-
> $(dx\otimes dy)(u\otimes v)=\int u\,dx\int v\,dy$ — *(IV, 8; 5)*. Для трапеції з плато $[\delta,a-\delta]$ і висотою 1 маємо $\int u=a-\delta$. Тому значення $(a-\delta)(b-\delta)\to ab$. Тест `test_lebesgue_product_area` ($a=2$, $b=1$, $\delta=0.01$: $1.99\cdot0.99$). ∎

**3.** Чи визначається міра $\lambda$ на $X\times X$ своїми значеннями на «діагональних» функціях $u\otimes u$?

> [!solution]-
> Ні для загальних $\lambda$, але так для *симетричних*. Значення на $u\otimes u$ визначають значення на $u\otimes v+v\otimes u$ за поляризацією: $(u+v)\otimes(u+v)-(u-v)\otimes(u-v)=2(u\otimes v+v\otimes u)$. Отже, вони визначають симетризацію $\frac12(\lambda+\lambda^\sigma)$, де $\sigma(x,y)=(y,x)$, і більше нічого. Приклад: $\delta_{(0,1)}$ і $\delta_{(1,0)}$ — різні міри, але на $u\otimes u$ обидві дають $u(0)u(1)$. ∎

**4.** (Гершель — Максвелл.) Нехай $p>0$ неперервна на $\mathbb R$, і $p(x)p(y)$ залежить лише від $x^2+y^2$. Доведіть, що $p$ — гаусова густина.

> [!solution]-
> 1. **Рівняння:** $p(x)p(y)=g(x^2+y^2)$. При $y=0$: $g(x^2)=p(x)p(0)$. Тож $f(t)=\log\big(p(\sqrt t)/p(0)\big)$ задовольняє $f(s)+f(t)=f(s+t)$ для $s,t\ge0$.
> 2. **Коші:** неперервний розв'язок рівняння Коші — лінійна функція, $f(t)=-ct$. Отже, $p(x)=p(0)e^{-cx^2}$.
> 3. **Нормування:** $c>0$ (інтегровність) і $p(0)=\sqrt{c/\pi}$. ∎ Тест `test_gaussian_product_isotropic` перевіряє ізотропію Гаусса і її відсутність у Лапласа.

## Задачі

### Задача 1. Обидва порядки інтегрування

$\mu=\delta_{(0)}+dx$, $\nu=2\delta_{(1)}-\delta_{(-1)}$, $\varphi(x,y)=(4-x^2-y^2)_+$. Обчисліть $(\mu\otimes\nu)(\varphi)$ двома способами.

> [!solution]- Розв'язок
> 1. **Спершу за $y$:** $\psi(x)=2\varphi(x,1)-\varphi(x,-1)=\varphi(x,1)=(3-x^2)_+$ — *$\varphi$ парна за $y$*. Тоді $\mu(\psi)=\psi(0)+\int_{-\sqrt3}^{\sqrt3}(3-x^2)\,dx=3+\big(6\sqrt3-2\sqrt3\big)=3+4\sqrt3$.
> 2. **Спершу за $x$:** $\theta(y)=\varphi(0,y)+\int(4-y^2-x^2)_+dx=(4-y^2)+\frac43(4-y^2)^{3/2}$ при $|y|<2$. Тоді $\nu(\theta)=2\theta(1)-\theta(-1)=\theta(1)=3+\frac43\cdot3\sqrt3=3+4\sqrt3$.
>
> **Відповідь:** $3+4\sqrt3\approx9.928$ — збігається, як і має бути за (IV, 8; 16). Тест `test_task_two_orders`.

^task-orders

### Задача 2. Двовимірні суми Рімана як добуток мір

Нехай $\rho_n=\frac1n\sum_{k=0}^{n-1}\delta_{(k/n)}$ — міра Коші — Рімана на $[0,1]$. Доведіть, що $\rho_n\otimes\rho_n$ — сума Рімана на сітці $n\times n$, і що $(\rho_n\otimes\rho_n)(\varphi)\to\iint\varphi\,dx\,dy$ для $\varphi\in\mathscr C([0,1]^2)$.

> [!solution]- Розв'язок
> 1. **Формула:** за (IV, 8; 18) $\rho_n\otimes\rho_n=\frac1{n^2}\sum_{k,l}\delta_{(k/n,l/n)}$, тож $(\rho_n\otimes\rho_n)(\varphi)=\frac1{n^2}\sum_{k,l}\varphi(k/n,l/n)$.
> 2. **Оцінка:** $\big|\iint\varphi-\frac1{n^2}\sum\varphi(k/n,l/n)\big|\le\sum_{k,l}\iint_{Q_{kl}}|\varphi-\varphi(k/n,l/n)|\le\omega(1/n)$ — *рівномірна неперервність*.
> 3. **Зв'язок з §04.07:** це широка збіжність $\rho_n\otimes\rho_n\to dx\otimes dy$. Загальна теорема про широку збіжність тензорних добутків — частина 3.
>
> **Відповідь:** похибка $\le\omega(1/n)\to0$; для гладкої $\varphi$ це $O(1/n)$. Тест `test_task_riemann_grid`.

^task-riemann

### Задача 3. Скільки розкладних доданків потрібно?

Для ядра $k(x,y)=e^{-(x-y)^2/(2\cdot0.3^2)}$ на $[-1,1]^2$ (сітка $200\times200$) знайдіть найменше $r$, при якому найкраща сума $r$ розкладних функцій має відносну похибку $<10^{-3}$ у спектральній нормі. Те саме для $|x-y|$.

> [!solution]- Розв'язок
> 1. **Еккарт — Янг:** найкраще наближення матриці $K=(k(x_i,y_j))$ рангу $r$ — обрізаний SVD $\sum_{k\le r}\sigma_ku_k\otimes v_k$, похибка в спектральній нормі $\sigma_{r+1}$.
> 2. **Гаусове ядро:** аналітичне в смузі, і $\sigma_k$ спадає приблизно як $e^{-ck}$ (або навіть швидше). Обчислення: $\sigma_{10}/\sigma_1<10^{-3}$, $\sigma_9/\sigma_1>10^{-3}$, тож $r=9$.
> 3. **$|x-y|$:** злам на діагоналі дає степеневий спад $\sigma_k\sim k^{-2}$, і $r=25$.
>
> ![[an.04.08-task-svd.svg]]
>
> **Відповідь:** 9 і 25. Тест `test_task_separable_kernel_rank`.

^task-svd

### Задача 4. Зміна порядку інтегрування

Обчисліть $\int_0^1dx\int_{x^2}^{\sqrt x}xy\,dy$ і запишіть інтеграл у зворотному порядку.

> [!solution]- Розв'язок
> 1. **Множина:** $A=\{(x,y)\colon0\le x\le1,\ x^2\le y\le\sqrt x\}$. Вертикальний переріз $A(x)=[x^2,\sqrt x]$, горизонтальний $A^y=[y^2,\sqrt y]$ — *$y\le\sqrt x\iff x\ge y^2$, $y\ge x^2\iff x\le\sqrt y$*.
> 2. **Право переставляти:** $xy\ge0$ на $A$, отже теорема 78 (або: $xy\le1$ на обмеженій $A$ — інтегровна, теорема 77).
> 3. **Обчислення:** $\int_0^1x\cdot\frac{x-x^4}2\,dx=\frac12\big(\frac13-\frac16\big)=\frac1{12}$; у зворотному порядку $\int_0^1y\cdot\frac{y-y^4}2\,dy$ — та сама формула.
>
> Рисунок — [[#^cor-78-4|біля наслідку 4]] (ліва панель).
>
> **Відповідь:** $1/12$ — тест `test_task_change_order_region`.

^task-change-order

### Задача 5. Інтеграл Фрулані

Обчисліть $\int_0^\infty\frac{e^{-ax}-e^{-bx}}x\,dx$, $0<a<b$.

> [!solution]- Розв'язок
> 1. **Подвійний інтеграл:** $\frac{e^{-ax}-e^{-bx}}x=\int_a^be^{-xy}\,dy$. Отже, шуканий інтеграл — повторний інтеграл від $e^{-xy}$ по $]0,\infty[\times[a,b]$, спершу за $y$.
> 2. **Перестановка:** $e^{-xy}\ge0$ вимірна — *[[#^thm-78|теорема 78]] без жодних перевірок*.
> 3. **Інший порядок:** $\int_0^\infty e^{-xy}\,dx=1/y$, $\int_a^b\frac{dy}y=\ln\frac ba$.
>
> **Відповідь:** $\ln(b/a)$ — тест `test_thm78_frullani`; рисунок [[#^thm-78|до теореми 78]].

^task-frullani

### Задача 6. Інтеграл Гаусса без полярних координат

Доведіть, що $I=\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}2$, використавши лише теорему 78 і заміну $y=xs$.

> [!solution]- Розв'язок
> 1. **Квадрат:** $I^2=\int_0^\infty\int_0^\infty e^{-x^2-y^2}\,dy\,dx$ — *(IV, 8; 37)*, або Тонеллі для добутку.
> 2. **Заміна у внутрішньому:** при фіксованому $x>0$ підставимо $y=xs$, $dy=x\,ds$: $I^2=\int_0^\infty\int_0^\infty xe^{-x^2(1+s^2)}\,ds\,dx$ — *заміна змінної в одновимірному інтегралі*.
> 3. **Перестановка:** підінтегральна функція $\ge0$ — *[[#^thm-78|теорема 78]]*. $\int_0^\infty xe^{-x^2(1+s^2)}dx=\frac1{2(1+s^2)}$.
> 4. **Залишок:** $\int_0^\infty\frac{ds}{2(1+s^2)}=\frac\pi4$.
>
> **Відповідь:** $I^2=\pi/4$, $I=\sqrt\pi/2$ — тест `test_task_gaussian_by_tonelli`.

^task-gauss

### Задача 7. Тіло Штейнмеца

Знайдіть об'єм перетину циліндрів $x^2+y^2\le1$ і $x^2+z^2\le1$.

> [!solution]- Розв'язок
> 1. **Переріз:** при фіксованому $x\in[-1,1]$ маємо $|y|\le\sqrt{1-x^2}$, $|z|\le\sqrt{1-x^2}$ — квадрат площі $4(1-x^2)$.
> 2. **Кавальєрі:** $V=\int_{-1}^14(1-x^2)\,dx=\frac{16}3$ — *(IV, 8; 35₂) з $\mu=dx$, $\nu=dy\otimes dz$*.
> 3. **Порівняння:** куля, вписана в обидва циліндри, має перерізи — круги площі $\pi(1-x^2)$, тож $V_{\text{кулі}}/V=\pi/4$ (це помітив ще Архімед).
>
> **Відповідь:** $16/3$ — тест `test_35_2_cavalieri`; анімація [[#^cor-78-3|біля наслідку 3]].

^task-steinmetz

### Задача 8. Експоненційні перегони

$X\sim\mathrm{Exp}(\lambda)$, $Y\sim\mathrm{Exp}(\mu)$ незалежні. Знайдіть $P(X<Y)$.

> [!solution]- Розв'язок
> 1. **Модель:** закон пари — $p_X\otimes p_Y$ (незалежність), $A=\{x<y\}$ вимірна (відкрита).
> 2. **Перерізи:** $A(x)=]x,\infty[$, $P(Y>x)=e^{-\mu x}$ — *(IV, 8; 35₂)*.
> 3. **Інтеграл:** $\int_0^\infty\lambda e^{-\lambda x}e^{-\mu x}\,dx=\frac\lambda{\lambda+\mu}$.
>
> **Відповідь:** $\lambda/(\lambda+\mu)$ — тест `test_task_exponential_race`. Саме так у моделях виживання (конкуруючі ризики) і в алгоритмі Гіллеспі обирають, яка реакція станеться першою.

^task-race

### Задача 9. Об'єм двома способами

Обчисліть об'єм прямого кругового конуса радіуса $r$ і висоти $h$ за формулами (IV, 8; 51) і (IV, 8; 53).

> [!solution]- Розв'язок
> 1. **Шарами:** переріз на висоті $z$ — круг радіуса $r(1-z/h)$, $S(z)=\pi r^2(1-z/h)^2$; $V=\int_0^h\pi r^2(1-z/h)^2dz=\pi r^2h/3$ — *заміна $u=1-z/h$*.
> 2. **Стовпчиками:** над точкою основи на відстані $\rho$ від осі $l(x,y)=h(1-\rho/r)$; $V=\iint_{\rho<r}h(1-\rho/r)\,dx\,dy=2\pi h\int_0^r(1-\rho/r)\rho\,d\rho=2\pi h\big(\frac{r^2}2-\frac{r^2}3\big)=\pi r^2h/3$ (полярні координати — §04.10).
> 3. **Чому збігається:** обидва — повторні інтеграли індикатора конуса за $dx\otimes dy\otimes dz$, згрупованою по-різному — *асоціативність і [[#^thm-78|теорема 78]]*.
>
> **Відповідь:** $\pi r^2h/3$ — тест `test_51_54_cone_volume_two_ways`; анімація — біля (IV, 8; 54).

^task-cone

## Перевірка

- [ ] Звірка: [[#^verify-p657|с. 657–662]], [[#^verify-p662|с. 662–664]], [[#^verify-p664|с. 664–670]], [[#^verify-p670|с. 670–673]], [[#^verify-p673|с. 673–682]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-74|теорема 74]], [[#^proof-cor-74|єдиність]], [[#^proof-75|теорема 75]], [[#^proof-76|теорема 76]], [[#^proof-lem-77-1|лема 1]], [[#^proof-lem-77-2|лема 2]], [[#^proof-77|теорема 77]], [[#^proof-78|теорема 78]], [[#^proof-cor-78-2|наслідок 2]], [[#^proof-cor-78-4|наслідок 4]], [[#^proof-lem-79|лема с. 674]], [[#^proof-79|теорема 79]], [[#^proof-80|теорема 80]], [[#^proof-80-2|теорема 80₂]].
- [ ] Прогалини: [[#^gap-scalar|чому скалярні міри]], [[#^gap-nonmetric|неметричний випадок]], [[#^gap-norm-equality|рівність норм]], [[#^gap-sigma-finite|σ-скінченність]]; «теорема 50₃» у лемі 2 — описка замість 39₃?
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–4, задачі 1–9.

## Відкриті питання

- #q Теорема 74 дає наближення рангу $\sim(1/\eta)^2$ (кількість клітинок сітки). Для гладких $\varphi$ SVD дає експоненціально менший ранг. Чи можна отримати оцінку рангу через модуль неперервності чи гладкість $\varphi$ без SVD — як у теорії $n$-поперечників Колмогорова?
- #q Теорема 77 вимагає мір $\ge0$. Чи правдива вона для комплексних $\mu$, $\nu$ з $|\mu|\otimes|\nu|$-інтегровною $\vec f$ — через полярний розклад $\mu=h|\mu|$ (див. [[#^gap-norm-equality|прогалину про норми]])? Шварц, здається, повертається до цього пізніше.
- #q Конструкція теореми 80₂ дає похибку порядку $1/e_n^2\sim n^{-0.9}$ при степені $2n$, тобто дуже повільно. Чебишовські наближення дають для гладких $f$ експоненційну збіжність. Чи можна модифікувати ядро (не $\ge0$?) так, щоб доведення Шварца давало оптимальний порядок Джексона?
- #q Добуток $\mu\otimes\nu$ визначений для мір Радона на будь-яких локально компактних (зліченних на нескінченності) $X$, $Y$. Що змінюється для зліченного добутку ймовірнісних мір $\bigotimes_n\mu_n$ на $\prod X_n$ (теорема Колмогорова) — і чому там без $\mu_n(X_n)=1$ не обійтися?
