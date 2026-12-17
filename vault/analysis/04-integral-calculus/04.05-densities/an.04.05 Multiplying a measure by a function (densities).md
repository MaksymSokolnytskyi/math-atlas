---
type: section
node: an.04.05
src: "schwartz-1 с. 590–617"
created: 2026-12-17
tags: [section]
---

# §04.05 Множення міри на функцію

*Multiplying a measure by a function (densities)* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.04 Lebesgue convergence theorem. The space L1|§04.04]]

Джерело: Шварц, т. 1, с. 590–617. Сторінки: `uv run mathkit section an.04.05 --render`. Нотатка пишеться частинами. **Частина 1** (с. 590–609): добуток $p\mu$, теорема 51, міри з базою, теореми Лебега — Нікодима і Данфорда — Петтіса (52–54), розклад Лебега, абсолютна неперервність. **Частина 2** (с. 610–617): застосування до продовження векторних мір, інтегровність за кількома мірами, спряженість $L^p$ і $L^{p'}$.

> [!en] In a nutshell
> Multiplying a measure by a function is how densities enter analysis: $p\,dx$, $p\,d\mu$, "the law of $X$ has density $p$".
> - **For continuous $p$**, $(p\mu)(\varphi)=\mu(p\varphi)$ works for any (vector) measure; $p\delta_a=p(a)\delta_a$, and $x\delta=0$ — the support of a product can be smaller than the intersection of supports.
> - **For $\mu\ge0$**, any locally $\mu$-integrable $p$ (even Banach-valued) defines $p\mu(\varphi)=\int p\varphi\,d\mu$, with $\|p\mu\|\le\int\|p\|d\mu$; equality holds for scalar $p$ but fails in dimension $\ge2$ (rotating $p$: $2/\pi<1$).
> - **Theorem 51 (chain rule):** $\int f\,d(p\mu)=\int fp\,d\mu$; hence $p(q\mu)=(pq)\mu$ — that is why one writes $d(p\mu)=p\,d\mu$.
> - **Theorems 52–54 (Lebesgue–Nikodym, Dunford–Pettis):** $\nu\ge0$ has *base* $\mu$ ($\nu=p\mu$) iff $\mu$-null Borel sets are $\nu$-null; $p$ is unique a.e. Schwartz constructs $p$ from the Hahn decompositions of $\nu-\frac{k}{2^n}\mu$ — dyadic staircases $p_n\uparrow p$. A vector measure with base $\ge0$ has a Borel extension and a smallest absolute majorant $\|p\|\mu$; $\nu$ is absolutely majorized by $\mu$ iff $\|p\|\le1$. Finite-dimensional measures always have a base $\ge0$. $\sup(p\mu,q\mu)=\sup(p,q)\mu$.
> - **Remark 2:** physicists' $\delta(x)\,dx$ is not a measure with a density — $\{0\}$ is $dx$-null but not $\delta$-null.
> - **Lebesgue decomposition (Corollaries 1–2):** $\nu=\nu_1+\nu_2$ uniquely, $\nu_1=\sup_n\inf(\nu,n\mu)$ has base $\mu$, $\nu_2\perp\mu$; $|\nu|=|\nu_1|+|\nu_2|$.
> - **Absolute continuity (Corollaries 3–4):** base $\mu$ ⇔ $\varepsilon$–$\delta$: $\mu(A)\le\delta\Rightarrow\|\nu(A)\|\le\varepsilon$ on compacts; the test can be run on continuous $0\le\varphi\le1$ only (the bound $\varphi\le1$ is essential).
> - **Part 2 — applications.** A vector measure with base, $\vec\mu=\vec p\mu_0$, integrates anything: $\int B(d\vec\mu,\vec f)=\int B(\vec p,\vec f)\,d\mu_0$ (IV, 5; 13), independent of the base (Theorem 54₂, via the common base $\mu_1+\mu_2$); for finite-dimensional $\vec E$ every bounded continuous $\vec f$ qualifies. Examples: work $\int(d\vec\ell|\vec F)$, $\oint\vec x\wedge d\vec\ell$; the order of arguments matters. Theorem 54₃: integrable for $\mu$ and $\nu$ ⇒ for $\mu+\nu$, additively (densities $p+q=1$).
> - **Theorem 54₄ (Riesz):** for $1\le p<\infty$, $h\mapsto\int h\,\cdot\,d\mu$ is an isometric bijection $L^{p'}\to(L^p)'$; for $p=\infty$ only an isometric injection $L^1\hookrightarrow(L^\infty)'$. Proof: the form restricted to $\mathscr C$ is a Radon measure $\nu$, which has base $\mu$ (Lebesgue–Nikodym); its density $h$ is in $L^{p'}$ by testing on $|h_{M,K}|^{p'-2}\bar h_{M,K}$.

## Навіщо цей розділ

Щільність — найпрактичніший об'єкт теорії міри. Закон розподілу з густиною $p$, відношення правдоподібності, вага в квадратурі, маса з густиною $\rho$ — це все $p\mu$. Параграф відповідає на три питання. Як множити міру на функцію (для неперервних функцій — завжди, для довільних — коли базова міра додатна)? Як інтегрувати за $p\mu$ (теорема 51: $d(p\mu)=p\,d\mu$)? Коли міра взагалі має щільність (Лебег — Нікодим) і що залишається, коли не має (розклад Лебега)?

Для прикладного читача це фундамент усього, що пов'язано з «зміною міри». Сюди належать вибірка за значущістю, KL-дивергенція, теорема Гірсанова, нормалізаційні потоки, перезважування даних. Скрізь потрібна похідна Радона — Нікодима $d\nu/d\mu$ — і впевненість, що вона існує. Шварц доводить це конструктивно: щільність будується сходинками з розкладів Гана, які ми щойно отримали в [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5|§04.04]].

Що варто винести:
1. $p\mu$ для неперервної $p$ і будь-якої міри; для $\mu\ge0$ — для будь-якої локально інтегровної $p$, $\|p\mu\|\le\int\|p\|d\mu$.
2. Теорема 51: $\int f\,d(p\mu)=\int fp\,d\mu$ — формула, якою користуються, «не помічаючи».
3. Лебег — Нікодим: $\nu=p\mu$ ⇔ $\mu$-нульові множини $\nu$-нульові; $p$ єдина м. с.; будується як границя сходинок $p_n=k/2^n$ на множинах Гана.
4. Найменша абсолютна мажоранта $p\mu$ — це $\|p\|\mu$; для дійсних $|p\mu|=|p|\mu$, $(p\mu)^+=p^+\mu$.
5. Розклад Лебега $\nu=\nu_1+\nu_2$, $\nu_1=\sup_n\inf(\nu,n\mu)$; сингулярна частина буває без атомів (Кантор).
6. $\varepsilon$–$\delta$-критерій абсолютної неперервності; без умови $\varphi\le1$ він хибний.
7. Частина 2: інтеграл $\int B(d\vec\mu,\vec f)$ за векторною мірою з базою; незалежність від бази (54₂); $\int f\,d(\mu+\nu)=\int f\,d\mu+\int f\,d\nu$ (54₃).
8. Теорема Ріса 54₄: $(L^p)'=L^{p'}$ ізометрично при $p<\infty$; $(L^\infty)'\supsetneq L^1$. Екстремальна функція $|h|^{p'-2}\bar h$ — рівність у Гельдері.

## Розбір (частина 1, с. 590–609)

### Добуток міри на неперервну функцію (с. 590–591)

> [!def] Означення · с. 590 · *Product of a measure by a continuous function*
> Нехай $\vec\mu$ — міра на локально компактному $X$ зі значеннями в нормованому $\vec E$, $p$ — неперервна скалярна функція. **Добуток** $p\vec\mu$ (позначення $p\,d\vec\mu$) — міра
> $$(p\vec\mu)(\varphi)=\vec\mu(p\varphi),\qquad\varphi\in\mathscr C(X).\qquad(IV,5;1)$$
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона]] · [[an.04.02 Radon measures on a locally compact space#^def-vector-measure|векторна міра]]

^def-product-cont

> [!proof]- Чому це міра (с. 590)
> 1. **Коректність:** $p\varphi\in\mathscr C(X)$ і $\operatorname{supp}p\varphi\subset\operatorname{supp}\varphi$ — *добуток неперервних, носій*.
> 2. **Лінійність** за $\varphi$ — *лінійність $\vec\mu$*.
> 3. **Неперервність на $\mathscr C_K$:** для $\operatorname{supp}\varphi\subset K$
> $$\|(p\vec\mu)(\varphi)\|=\|\vec\mu(p\varphi)\|\le\|\vec\mu\|_K\sup_K|p|\;|||\varphi|||,\qquad(IV,5;2)$$
> тож $\|p\vec\mu\|_K\le\|\vec\mu\|_K\sup_K|p|$ (IV, 5; 3) — *означення $\|\vec\mu\|_K$, [[an.04.02 Radon measures on a locally compact space#^def-ck|$\mathscr C_K$]]*. ∎

^proof-product-cont

Неперервність $p$ тут суттєва: для розривної $p$ добуток $p\varphi$ випадає з $\mathscr C(X)$, і міра «не вміє» його виміряти. Приклади Шварца:
$$p\Bigl(\sum_\nu\vec c_\nu\delta_{(a_\nu)}\Bigr)=\sum_\nu\vec c_\nu\,p(a_\nu)\,\delta_{(a_\nu)},\qquad p\delta_{(a)}=p(a)\delta_{(a)};\qquad(IV,5;4)$$
$q(\vec p\,dx)=(q\vec p)\,dx$, тобто міра $p\,dx$ з §04.02 справді є добутком $p$ на $dx$.

> [!thm] Елементарні властивості · с. 591
> 1. $\operatorname{supp}(p\vec\mu)\subset\operatorname{supp}p\cap\operatorname{supp}\vec\mu$, і включення може бути строгим: $x\delta=0$ на $\mathbb R$.
> 2. $(p,\vec\mu)\mapsto p\vec\mu$ білінійне.
> 3. Асоціативність: $p(q\vec\mu)=(pq)\vec\mu$ (IV, 5; 5).
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-support|носій міри]] · [[#^def-product-cont|означення]]

^thm-elementary

Строгість у пункті 1: $\operatorname{supp}x=\mathbb R$, $\operatorname{supp}\delta=\{0\}$, перетин $\{0\}$, але $(x\delta)(\varphi)=0\cdot\varphi(0)=0$ — добуток нульовий, носій порожній. Асоціативність: $(p(q\mu))(\varphi)=(q\mu)(p\varphi)=\mu(qp\varphi)=((pq)\mu)(\varphi)$.

![[an.04.05-product-measure.svg]]

### Добуток на локально інтегровну функцію, $\mu\ge0$ (с. 591–593)

Якщо $\mu\ge0$, то її вже вміють інтегрувати на розривних функціях (§04.03), і добуток можна означити ширше — навіть з векторнозначною $\vec p$.

> [!def] Означення · с. 592 · *Product by a locally integrable function*
> Нехай $\mu\ge0$ — міра Радона на локально компактному зліченному на нескінченності $X$, $\vec p$ — функція, визначена $\mu$-м. с., зі значеннями в банаховому $\vec E$, **локально $\mu$-інтегровна** (інтегровна на кожному компакті; рівносильно: $\mu$-вимірна і $\int_K^*\|\vec p\|d\mu<\infty$ для кожного компакта $K$). Тоді
> $$(\vec p\mu)(\varphi)=\int\vec p\varphi\,d\mu\in\vec E.\qquad(IV,5;6)$$
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровна функція]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]

^def-product

> [!proof]- Чому це міра (с. 592)
> 1. **Інтегровність $\vec p\varphi$:** $\varphi\in\mathscr C(X)$ $\mu$-вимірна, обмежена, з носієм у компакті $K$; $\vec p\varphi$ вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 2 теореми 23₂]]*, і $\int^*\|\vec p\varphi\|d\mu\le|||\varphi|||\int_K\|\vec p\|d\mu<\infty$. Отже, $\vec p\varphi$ інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*.
> 2. **Лінійність** за $\varphi$ — *лінійність інтеграла*.
> 3. **Неперервність:** з тієї ж оцінки
> $$\|\vec p\mu\|_K\le\int_K\|\vec p\|d\mu,\qquad(IV,5;7)\qquad\|\vec p\mu\|\le\int\|\vec p\|d\mu.\qquad(IV,5;7_2)\ ∎$$

^proof-product

Шварц зауважує, що в (7₂) рівність для скалярної $p$ (або значень в одновимірному просторі) і, загалом, нерівність при $\dim\vec E\ge2$. Ось явний приклад. Для $\vec p(x)=(\cos2\pi x,\sin2\pi x)$ на $[0,1]$ норма міри як функціонала дорівнює $\sup_{|u|=1}\int|\langle\vec p,u\rangle|dx=\int_0^1|\cos2\pi x|\,dx=2/\pi$, а $\int\|\vec p\|=1$ (тест `test_72_strict_in_dimension_two`). Причина — у $\vec p\mu(\varphi)$ множник $\varphi$ скалярний: він не може «повернути» кожен вектор $\vec p(x)$ у спільний напрямок. Дійсна чи комплексна $p$ дає дійсну чи комплексну міру, $p\ge0$ — додатну; носій $p\mu$ лежить у $\operatorname{supp}p\cap\operatorname{supp}\mu$. Позначення $p\,dx$ отримало повне обґрунтування.

> [!thm] Теорема 51 · с. 593 · *Integration against a measure with density*
> Нехай $\mu\ge0$ на локально компактному зліченному на нескінченності $X$, $p\ge0$ дійсна локально $\mu$-інтегровна, $\vec f$ — функція на $X$ зі значеннями в банаховому $\vec E$. Функція $\vec f$ $(p\mu)$-інтегровна тоді й лише тоді, коли $p\vec f$ $\mu$-інтегровна, і
> $$\int\vec f\,d(p\mu)=\int(p\vec f)\,d\mu,\quad\text{тобто}\quad\int\vec f\,(p\,d\mu)=\int(\vec fp)\,d\mu.\qquad(IV,5;8)$$
>
> *Спирається на:* [[#^def-product|означення pμ]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]]

^thm-51

> [!gap] Доведення, яке Шварц пропускає
> Шварц приймає теорему без доведення і вказує, що вона спирається на рівність верхніх інтегралів $\int^*f\,(p\,d\mu)=\int^*(fp)\,d\mu$ для $f\ge0$ (IV, 5; 9). Схема:
> 1. **Неперервні $f\in\mathscr C_+$:** (9) — це означення (6) — *[[#^def-product|означення]]*.
> 2. **Напівнеперервні знизу $f\ge0$:** $f=\sup$ спрямованої сім'ї $\varphi\le f$ з $\mathscr C_+$, а верхній інтеграл комутує зі спрямованими супремумами — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4|теорема 39₄]]*, застосована до обох мір; $fp=\sup\varphi p$, і для $p$ локально інтегровної треба ще [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорему 36]] на зростаючих зрізках $\inf(p,n)$.
> 3. **Довільні $f\ge0$:** $\int^*f=\inf\{\int^*g:g\ge f$ н. н. зн.$\}$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3|теорема 39₃]]*; обидві частини (9) — нижні межі по одній і тій самій сім'ї, але для $fp$ треба перевірити, що $gp$ з $g\ge f$ н. н. зн. «досить багато» — тонке місце, яке вимагає наближати $p$ знизу н. н. зн. функціями.
> 4. **Інтегровність:** вимірність $\vec f$ відносно $\mu$ і $p\mu$ узгоджена (пункт A доведення теорем 52–54 нижче), тож з (9) для $\|\vec f\|$ і теореми 39 маємо «$\vec f$ $p\mu$-інтегровна ⇔ $p\vec f$ $\mu$-інтегровна», а (8) — з густоти ступінчастих функцій. У mathlib це `lintegral_withDensity_eq_lintegral_mul` (див. `[!lean]`).

^gap-thm-51

Шварц підкреслює: теоремою 51 «постійно користуються на практиці, часто цього не помічаючи». Вираз $\int fg\,d\mu$ для $f,g\ge0$ можна читати як інтеграл $fg$ за $d\mu$, $f$ за $g\,d\mu$ або $g$ за $f\,d\mu$. Звідси й позначення $p\,d\mu$ для $d(p\mu)$.

> [!thm] Наслідок · с. 593–594 · *Chain rule for densities*
> Якщо $\vec p$ — функція на $X$ зі значеннями в $\vec E$, $q\ge0$ дійсна локально $\mu$-інтегровна, то $\vec p$ локально $q\mu$-інтегровна ⇔ $\vec pq$ локально $\mu$-інтегровна, і $\vec p(q\mu)=(\vec pq)\mu$. Кажуть, що $\vec p\mu$ **має щільність** $\vec p$ відносно $\mu$.
>
> *Спирається на:* [[#^thm-51|теорема 51]]

^cor-51

### Міри з базою. Теореми Лебега — Нікодима і Данфорда — Петтіса (с. 594–595)

> [!def] Міра з базою · с. 594 · *Measure with base μ*
> Міра $\vec\nu$ на $X$ зі значеннями в банаховому $\vec E$ **має базу** $\mu$ ($\mu\ge0$ дійсна), якщо $\vec\nu=\vec p\mu$ для деякої локально $\mu$-інтегровної $\vec p$. Міра **з базою $\ge0$** — якщо така $\mu\ge0$ існує.
>
> *Спирається на:* [[#^def-product|означення pμ]]

^def-base

Сучасною мовою «$\nu$ має базу $\mu$» — це $\nu\ll\mu$ (абсолютна неперервність), а $p=d\nu/d\mu$ — похідна Радона — Нікодима. Природні питання: скількома способами $\vec\nu=\vec p\mu$ при фіксованій $\mu$, і які міри так записуються.

> [!thm] Теореми 52–53–54 (Лебег — Нікодим, Данфорд — Петтіс) · с. 594–595 · *Radon–Nikodym theorem and its vector form*
> $X$ — локально компактний, зліченний на нескінченності; $\mu\ge0$ — міра Радона на $X$.
>
> **1°** Нехай $\nu\ge0$. Якщо $\nu$ має базу $\mu$, то кожна $\mu$-вимірна функція і множина $\nu$-вимірні, а $\mu$-нульові множини $\nu$-нульові. Навпаки, якщо кожна борелівська множина з компактним замиканням і нульовою $\mu$-мірою має нульову $\nu$-міру, то $\nu=p\mu$, де $p$ визначена однозначно з точністю до $\mu$-нульових множин ($p_1\mu=p_2\mu\Rightarrow p_1=p_2$ $\mu$-м. с.). $\nu\ge0$ мажорується мірою $\mu$ ⇔ $\nu=p\mu$, $p\le1$ $\mu$-м. с.
>
> **2°** Кожна міра $\vec\nu$ з базою $\ge0$ (значення в банаховому $\vec E$) має борелівське продовження, абсолютно мажорується і має найменшу абсолютну мажоранту. Така $\vec\nu$ має базу $\mu$ ⇔ кожна борелівська множина з компактним замиканням і нульовою $\mu$-мірою має нульову $\vec\nu$-міру; тоді $\vec\nu=\vec p\mu$, $\vec p$ однозначна з точністю до $\mu$-нульових множин. $\vec\nu$ абсолютно мажорується мірою $\mu$ ⇔ $\vec\nu=\vec p\mu$ з $\|\vec p\|\le1$ $\mu$-м. с.; тоді для обмеженої борелівської $f$ з компактним носієм
> $$\Bigl\|\int f\,d\vec\nu\Bigr\|\le\int|f|\,d\mu.\qquad(IV,5;9_2)$$
> $\mu$ — **найменша** абсолютна мажоранта ⇔ $\vec\nu=\vec p\mu$, $\|\vec p\|=1$ $\mu$-м. с.
>
> **3°** Якщо $\vec E$ скінченновимірний, кожна міра зі значеннями в $\vec E$ має базу $\ge0$; зокрема кожна скалярна міра.
>
> **4°** Для дійсних локально $\mu$-інтегровних $p,q$: $p\mu\le q\mu$ ⇔ $p\le q$ $\mu$-м. с.; $\sup(p,q)\mu=\sup(p\mu,q\mu)$. Міра $\vec\nu$ з базою $\ge0$ абсолютно мажорується мірою $q\mu$ ⇔ $\vec\nu=\vec p\mu$ і $\|\vec p\|\le q$ $\mu$-м. с.
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5|розклад Гана, теорема 50₅]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3|теорема 50₃ (борелівське продовження)]] · [[an.04.02 Radon measures on a locally compact space#^thm-majorant|найменша абсолютна мажоранта]] · [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|решітка мір, теорема 18]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема Лебега 35]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4|середнє в опуклій множині]]

^thm-52-54

Виноска Шварца: тут зібрано кілька теорем. Пункт 1° належить Лебегу і Нікодиму, пункт 2° — частковий випадок загальнішої теореми Данфорда — Петтіса. Доведення займає вісім сторінок і розбите на пункти A–I. Перекажемо їх з обґрунтуванням кожного кроку.

> [!proof]- A) Пряма частина 1° і побудова щільності (с. 595–598)
> **Пряма частина.** $\nu=p\mu$, $p\ge0$; $A$ — $\mu$-вимірна з компактним замиканням.
> 1. **Борелівські оболонки:** відкриті $\mathcal O_n\supset A$ з $\mu(\mathcal O_n)\le\mu(A)+1/n$ і компакти $K_n\subset A$ з $\mu(K_n)\ge\mu(A)-1/n$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable|означення вимірності]]*. $A^*=\bigcap\mathcal O_n$, $A_*=\bigcup K_n$ — борелівські, $A_*\subset A\subset A^*$, $\mu(A^*-A_*)=0$.
> 2. **$\nu$-маса прошарку:** $\nu(A^*-A_*)=\int_{A^*-A_*}p\,d\mu=0$ — *(IV, 5; 8) для індикатора*.
> 3. **Вимірність:** $\nu(A_*)\le\nu_*(A)\le\nu^*(A)\le\nu(A^*)$, і крайні рівні — *крок 2*. Отже, $A$ $\nu$-вимірна; без компактного замикання — через перетини з компактами. Якщо $\mu(A)=0$, то $\nu(A)=\int_Ap\,d\mu=0$. Вимірність функцій зводиться до вимірності множин.
>
> **Обернена частина: побудова $p$.** Нехай борелівські $\mu$-нульові множини з компактним замиканням $\nu$-нульові.
> 4. **Множини Гана:** для цілих $k,n\ge0$ розкладемо $X=X^+_{k,n}\sqcup X^-_{k,n}$ так, що на першій міра $\nu-\frac k{2^n}\mu$ цілком додатна, на другій — цілком від'ємна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5|теорема 50₅]]*; $X^+_{0,n}=X$, $X^-_{0,n}=\emptyset$.
> 5. **Смуги:** $A_{k,n}=X^+_{k,n}\cap X^-_{k+1,n}$. Не можна стверджувати, що $X^-_{h,n}\subset X^-_{k,n}$ при $h<k$, але $N_{h,k,n}=X^-_{h,n}\cap X^+_{k,n}$ $\mu$-нульова: для борелівської $B$ з компактним замиканням у ній $\nu(B)\le\frac h{2^n}\mu(B)$ і $\nu(B)\ge\frac k{2^n}\mu(B)$, звідки $\mu(B)=0$ — *$h<k$, внутрішня регулярність*. $N_n=\bigcup_{h<k}N_{h,k,n}$ $\mu$-нульова, і $A_{h,n}\cap A_{k,n}\subset N_n$ при $h\ne k$.
> 6. **Смуги покривають майже все:** якщо $x\in X^-_{h,n}$ для деякого $h$, то для першого такого $h\ge1$ маємо $x\in X^+_{h-1,n}$, тож $x\in A_{h-1,n}$. Решта — $M_n=\bigcap_kX^+_{k,n}$; на ній $\nu(B)\ge\frac k{2^n}\mu(B)$ для всіх $k$, тож $\mu(M_n)=0$.
> 7. **Сходинки:** $p_n=k/2^n$ на $A_{k,n}$, $p_n=0$ на $N_n\cup M_n$. Функція $p_n$ борелівська і локально інтегровна: $\int^*_Kp_n\,d\mu=\sum_k\int_{K\cap A_{k,n}}\frac k{2^n}d\mu\le\sum_k\nu(K\cap A_{k,n})\le\nu(K)<\infty$ — *на $A_{k,n}\subset X^+_{k,n}$ маємо $\frac k{2^n}\mu\le\nu$*.
> 8. **Вилка:** на кожній $A_{k,n}$, а отже й на $\bigcup_kA_{k,n}$, маємо $p_n\mu\le\nu\le(p_n+2^{-n})\mu$ — *означення $X^\pm$*. $M_n$ $\mu$-нульова, а тому (**лише тут** використано припущення) $\nu$-нульова. Отже, вилка правильна на всьому $X$.
> 9. **Узгодженість рівнів:** $X^\pm_{2k,n+1}=X^\pm_{k,n}$ — *ті самі нерівності $\nu-\frac k{2^n}\mu=\nu-\frac{2k}{2^{n+1}}\mu$*. Тоді $A_{2k,n+1}\sqcup A_{2k+1,n+1}=A_{k,n}$ з точністю до нульових множин, і $p_n\le p_{n+1}\le p_n+2^{-n-1}$ $\mu$-м. с. Поклавши всі $p_n=0$ на борелівській нульовій $M\cup N$ ($M=\bigcup M_n$, $N=\bigcup N_n$), отримаємо ці нерівності всюди.
> 10. **Границя:** $p_n\uparrow p$, $p_n\le p\le p_n+2^{-n}$; $p$ борелівська і локально інтегровна. Для $\varphi\in\mathscr C_+(X)$ числа $\int\varphi\,d\nu$ і $\int p\varphi\,d\mu$ лежать між $\int p_n\varphi\,d\mu$ і $\int p_n\varphi\,d\mu+2^{-n}\int\varphi\,d\mu$, тож
> $$\Bigl|\int p\varphi\,d\mu-\int\varphi\,d\nu\Bigr|\le2^{-n}\int\varphi\,d\mu\to0.$$
> Отже, $p\mu=\nu$ на $\mathscr C_+$, а тому на $\mathscr C$. Якщо $\nu\le\mu$, то $X^-_{2^n,n}=X$ і $p_n\le1$, $p\le1$. ∎ Тест `test_schwartz_construction_brackets_density`.

^proof-52-a

![[an.04.05-dyadic-density.svg]]

![[an.04.05-dyadic-anim.webp]]

> [!proof]- B) Міра з базою ≥ 0 має борелівське продовження (с. 598–599)
> $\vec\nu=\vec q\lambda$, $\lambda\ge0$, $\vec q$ локально $\lambda$-інтегровна.
> 1. **Мажоранта:** $\vec\nu$ абсолютно мажорується мірою $\|\vec q\|\lambda\ge0$ — *(IV, 5; 7)*, отже, має найменшу абсолютну мажоранту — *[[an.04.02 Radon measures on a locally compact space#^thm-majorant|теорема 18 і с. 488]]*.
> 2. **Кандидат на продовження:** $\int f\,d\vec\nu=\int f\vec q\,d\lambda$ (IV, 5; 9₃) для $f\in\Gamma(X)$: $f$ борелівська ⇒ $f\vec q$ $\lambda$-вимірна; $|f|\le M$, носій у $K$ ⇒ $\|f\vec q\|\le M\chi_K\|\vec q\|$ інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*.
> 3. **$L$-неперервність:** $f_n\to f$ поточково, $|f_n|\le M$, носії в $K$ ⇒ $f_n\vec q\to f\vec q$ з мажорантою $M\chi_K\|\vec q\|$ ⇒ $\int f_n\vec q\,d\lambda\to\int f\vec q\,d\lambda$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема Лебега 35]]*.
> 4. **Умова 3°** (с. 579): для відкритої $\mathcal O$ з компактним замиканням виберемо $M$ з $\int_{\mathcal O}(\|\vec q\|-\|\vec q\|_M)d\lambda\le\varepsilon/2$, де $\|\vec q\|_M=\inf(\|\vec q\|,M)$, і компакт $K\subset\mathcal O$ з $\lambda(\mathcal O-K)\le\varepsilon/2M$. Для $\varphi$ між $\chi_K$ і $\chi_{\mathcal O}$: $\|\vec\nu(\varphi)-\vec\nu(\mathcal O)\|\le\int_{\mathcal O-K}\|\vec q\|_Md\lambda+\int(\|\vec q\|-\|\vec q\|_M)d\lambda\le\varepsilon$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous|означення $L$-неперервності]]*. За [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3|теоремою 50₃]] це борелівське продовження. ∎

^proof-52-b

**Зауваження Шварца** (с. 599). На с. 489, 583 була міра, яка не абсолютно мажорується і не має борелівського продовження («тотожна міра»). Тепер видно, що вона не має бази $\ge0$. Є й абсолютно мажоровані міри (отже, з найменшою мажорантою) без бази $\ge0$. Два поняття не рівносильні, перше сильніше.

> [!proof]- C) Абсолютна мажорованість мірою μ ⇒ ‖p‖ ≤ 1 (с. 599–601)
> Розглянемо випадок сепарабельного $\vec E$. Міра $\vec p\mu$ з $\|\vec p\|\le1$ очевидно абсолютно мажорується мірою $\mu$. Доводимо обернене: нехай $\vec p\mu$ абсолютно мажорується мірою $\mu$.
> 1. **Від супротивного:** якщо $\mu\{\|\vec p\|>1\}>0$, то для деякого $\varepsilon<1/2$ множина $A_\varepsilon=\{\|\vec p(x)\|\ge1+2\varepsilon\}$ має додатну міру — *$\{\|\vec p\|>1\}=\bigcup_\varepsilon A_\varepsilon$ по $\varepsilon=1,\frac12,\frac13,\dots$*.
> 2. **Конуси:** для $a$ з одиничної сфери $S$ і кулі $B(a,\varepsilon)$ нехай $K(a,\varepsilon)=\bigcup_{k\ge1}kB(a,\varepsilon)$. Ця множина опукла: для $\alpha x,\beta y$ ($\alpha,\beta\ge1$, $x,y\in B$) $t\alpha x+(1-t)\beta y=\gamma(sx+(1-s)y)$ з $\gamma=t\alpha+(1-t)\beta\ge1$, $s=t\alpha/\gamma$ — *опуклість кулі*. Замкнена: якщо $k_nx_n\to y$, то $k_n$ обмежені ($\|x_n\|\ge1-\varepsilon$), підпослідовність $k_n\to k\ge1$ і $x_n\to y/k\in B$ — *компактність відрізка, замкненість кулі*.
> 3. **Зліченне покриття:** у сепарабельному $\vec E$ є $a_1,a_2,\dots\in S$ з $\bigcup B(a_n,\varepsilon)\supset S$ (виноска: підмножина сепарабельного метричного простору сепарабельна). Тоді $(1+2\varepsilon)K(a_n,\varepsilon)$ покривають $\{\|x\|\ge1+2\varepsilon\}$.
> 4. **Компакт додатної міри:** $A_\varepsilon=\bigcup_nA_n$, $A_n=A_\varepsilon\cap\vec p^{-1}((1+2\varepsilon)K(a_n,\varepsilon))$, і деяка $A_1$ має додатну міру; компакт $K_1\subset A_1$ з $\mu(K_1)>0$ — *внутрішня регулярність*.
> 5. **Середнє в опуклій множині:** $\vec p(K_1)\subset(1+2\varepsilon)K(a_1,\varepsilon)$ ⇒ $\int_{K_1}\vec p\,d\mu\in\mu(K_1)(1+2\varepsilon)K(a_1,\varepsilon)$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4|наслідок 4 теореми 39]]*. Звідси $\|\int_{K_1}\vec p\,d\mu\|\ge\mu(K_1)(1+2\varepsilon)(1-\varepsilon)>\mu(K_1)$ — *$\varepsilon<1/2$*.
> 6. **Суперечність:** абсолютна мажорованість дає $\|\int\varphi\vec p\,d\mu\|\le\mu(\varphi)$ для $\varphi\in\mathscr C_+$, і за умовою 3₂° $L$-неперервності — $\|\int\chi_{K_1}\vec p\,d\mu\|\le\mu(K_1)$. ∎

^proof-52-c

![[an.04.05-cone.svg]]

> [!proof]- D–E) Єдиність щільності; μ — найменша мажоранта ⇔ ‖p‖ = 1 (с. 601–602)
> **D.** Якщо $\vec p\mu=0$, то для кожного $k>0$ міра $k\vec p\mu=0$ абсолютно мажорується мірою $\mu$, і за C $k\|\vec p\|\le1$ м. с. При $k\to\infty$ маємо $\|\vec p\|=0$ м. с. Застосувавши це до $\vec p_1-\vec p_2$, отримуємо єдиність щільності в 1° і 2°; пункт 1° доведено повністю.
>
> **E.** Нехай $\mu$ — найменша абсолютна мажоранта $\vec p\mu$. За C $\|\vec p\|\le1$, а $\vec p\mu$ завжди мажорується мірою $\|\vec p\|\mu\le\mu$; з мінімальності $\|\vec p\|\mu=\mu$, тобто $\|\vec p\|=1$ м. с. — *D для скалярних*. Навпаки, нехай $\|\vec p\|=1$ м. с. і $\lambda\le\mu$ — найменша мажоранта.
> 1. **Якщо $\lambda\ne\mu$**, знайдуться $0<\varepsilon\le1/2$ і борелівська $A$ з компактним замиканням, $\mu(A)>(1+2\varepsilon)\lambda(A)$. Інакше $\mu\le(1+2\varepsilon)\lambda$ для всіх $\varepsilon$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^cor-50-2|наслідок 2 теореми 50₂]]*, тобто $\mu\le\lambda$.
> 2. **Кулі:** одинична сфера покрита зліченною кількістю куль $B(a_n,\varepsilon)$; для деякого $n=1$ маємо $\mu(A_1)>(1+2\varepsilon)\lambda(A_1)$, $A_1=A\cap\vec p^{-1}(B(a_1,\varepsilon))$, і компакт $K_1\subset A_1$ з тією ж нерівністю.
> 3. **Опуклість:** $\int_{K_1}\vec p\,d\mu\in\mu(K_1)B(a_1,\varepsilon)$, тож $\|\int_{K_1}\vec p\,d\mu\|\ge(1-\varepsilon)\mu(K_1)>(1-\varepsilon)(1+2\varepsilon)\lambda(K_1)\ge\lambda(K_1)$ — суперечність з мажорованістю мірою $\lambda$. ∎
>
> **Висновок E:** $\vec p\mu=\frac{\vec p}{\|\vec p\|}(\|\vec p\|\mu)$ і $\bigl\|\frac{\vec p}{\|\vec p\|}\bigr\|=1$ (на нульовій множині $\{\vec p=0\}$ доозначимо вектором норми 1). Отже, **найменша абсолютна мажоранта $\vec p\mu$ — це $\|\vec p\|\mu$**.

^proof-52-de

![[an.04.05-vector-density.svg]]

> [!proof]- F–I) Решта: база μ, векторний простір, скінченна вимірність, решітка (с. 602–604)
> **F.** $\vec\nu$ з базою $\ge0$ абсолютно мажорується мірою $\mu$. Тоді $\vec\nu=\vec q\lambda$, найменша мажоранта $\|\vec q\|\lambda\le\mu$, і за A $\|\vec q\|\lambda=g\mu$, $0\le g\le1$. Звідси $\vec\nu=\frac{\vec q}{\|\vec q\|}g\mu=\vec p\mu$ з $\|\vec p\|\le1$ — *E і A*. Якщо $\mu$ — найменша мажоранта, то $\|\vec p\|=1$ за E. Нерівність (9₂), доведена для $f\in\mathscr C$ і індикаторів компактів, тепер правильна для $f\in\Gamma(X)$ — *(9₃) з $\|\vec p\|\le1$*.
>
> **G.** $\vec\nu$ з базою $\ge0$, і борелівські $\mu$-нульові множини $\vec\nu$-нульові. Беремо $\vec\nu=\vec q\lambda$, $\|\vec q\|\equiv1$, $\lambda$ — найменша мажоранта. Для $\mu$-нульової $A$ всі борелівські підмножини $\vec\nu$-нульові, тож $\chi_A\vec q\lambda=0$, і за D $\chi_A\|\vec q\|=\chi_A=0$ $\lambda$-м. с., тобто $\lambda(A)=0$. За A $\lambda$ має базу $\mu$, а тоді й $\vec\nu=\vec q\lambda$ — *[[#^cor-51|наслідок теореми 51]]*. Пункти 1° і 2° доведено.
>
> **H.** Міри з базою $\ge0$ утворюють векторний простір: $\vec\nu_i=\vec q_i\lambda_i$, $\lambda=\lambda_1+\lambda_2$ мажорує $\lambda_i$, тож $\lambda_i=g_i\lambda$ (A), і $\vec\nu_1+\vec\nu_2=(\vec q_1g_1+\vec q_2g_2)\lambda$. Дійсна міра — різниця двох $\ge0$, тому має базу (найменшу мажоранту $|\nu|$); комплексна — $\nu_1+i\nu_2$; для скінченновимірного $\vec E$ з базисом $\vec e_i$ маємо $\vec\nu=\sum\vec e_i\nu_i$. Пункт 3° доведено.
>
> **I.** Пункт 4°. $|p\mu|$ — найменша мажоранта $p\mu$ (с. 488), а за E це $|p|\mu$: $|p\mu|=|p|\mu$. Тоді $(p\mu)^+=\frac{|p\mu|+p\mu}2=p^+\mu$, $(p\mu)^-=p^-\mu$, і
> $$\sup(p\mu,q\mu)=p\mu+((q-p)\mu)^+=(p+(q-p)^+)\mu=\sup(p,q)\mu$$
> — *[[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus|правила решітки]]*. Отже, $p\mu\le q\mu$ ⇔ $\sup(p,q)=q$ м. с. ⇔ $p\le q$ м. с. Векторна частина 4°: найменша мажоранта $\|\vec p\|\mu\le q\mu$ ⇒ $\|\vec p\|\le q$; навпаки, за F $\vec\nu$ має базу $q\mu$, отже, $\mu$. ∎

^proof-52-fi

**Зауваження 1** (с. 604–605). Всі твердження про векторну $\vec\nu$ передбачали, що вона має базу $\ge0$. Контрприклади показують, що без цього не обійтися, крім скінченновимірного $\vec E$. Загальна теорема Данфорда — Петтіса дає широкий клас $\vec E$, де це припущення зайве.

> [!example] Зауваження 2 · с. 605 · *δ(x) dx is not a measure with density*
> Фізики пишуть міру Дірака як $\delta(x)\,dx$, тобто як добуток $dx$ на функцію. Тепер видно, що це неможливо: $\{0\}$ — $dx$-нульова множина, але $\delta(\{0\})=1$. Отже, $\delta$ не має бази $dx$. Правильне прочитання — узагальнена функція (розподіл Шварца), а не функція.
>
> *Спирається на:* [[#^thm-52-54|теорема Лебега — Нікодима, 1°]]

^rem-dirac

### Розклад Лебега (с. 605–607)

> [!thm] Наслідок 1 (розклад Лебега) · с. 605 · *Lebesgue decomposition*
> Нехай $\mu,\nu\ge0$ — міри на $X$. Існують найбільша міра $\nu_1$ з базою $\mu$, мажорована мірою $\nu$, яка дається формулою
> $$\nu_1=\sup_{n\in\mathbb N}\bigl(\inf(\nu,n\mu)\bigr),\qquad(IV,5;9_4)$$
> і найбільша $\mu$-**сингулярна** міра $\nu_2$, мажорована мірою $\nu$ (сингулярна: зосереджена на $\mu$-нульовій множині, тобто диз'юнктна з $\mu$). При цьому $\nu=\nu_1+\nu_2$ — єдине подання $\nu$ сумою мір $\ge0$, з яких перша має базу $\mu$, а друга $\mu$-сингулярна; $\nu_1$ і $\nu_2$ диз'юнктні.
>
> *Спирається на:* [[#^thm-52-54|теореми 52–54, 1° і 4°]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint|диз'юнктні міри]] · [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|супремум мір (IV, 2; 41)]]

^cor-lebesgue

> [!proof]- Доведення (с. 605–606)
> 1. **Зрізки мають базу:** $\inf(\nu,n\mu)\le n\mu$ ⇒ $\inf(\nu,n\mu)=p_n\mu$, $p_n\le n$ — *1°*. Міри зростають з $n$ ⇒ $p_n\le p_{n+1}$ м. с. — *4°*.
> 2. **Границя:** $p_n\uparrow p$ м. с., $p$ вимірна; $\int_Ap_n\,d\mu\le\nu(A)$ ⇒ $\int^*_Ap\,d\mu\le\nu(A)$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36|теорема 36]]*. Отже, $p$ локально інтегровна і $\nu_1:=p\mu\le\nu$ має базу $\mu$.
> 3. **Формула (9₄):** $\int\varphi p\,d\mu=\lim\int\varphi p_n\,d\mu=\sup_n\int\varphi p_n\,d\mu$ для $\varphi\in\mathscr C_+$ — *теорема 36*, тобто $\nu_1=\sup_np_n\mu$ — *[[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|(IV, 2; 41₆)]]*.
> 4. **Максимальність $\nu_1$:** $\lambda=q\mu\le\nu$; $q_n=\inf(q,n)$; $\inf(\lambda,n\mu)=q_n\mu\le\inf(\nu,n\mu)\le\nu_1$ — *4°*. Теорема 36 дає $\int\varphi q\,d\mu\le\nu_1(\varphi)$, тобто $\lambda\le\nu_1$.
> 5. **$\nu_2=\nu-\nu_1$ сингулярна:** $\theta=\inf(\nu_2,\mu)\ge0$; $\nu_1+\theta\le\nu$ і має базу $\mu$ (бо $\theta\le\mu$) ⇒ $\nu_1+\theta\le\nu_1$, $\theta=0$. Отже, $\nu_2$ і $\mu$ диз'юнктні; є $\nu_2$-нульова множина, де зосереджена $\mu$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint|наслідок теореми 50₅]]*, і там же зосереджена $p\mu=\nu_1$. Отже, $\nu_1\perp\nu_2$.
> 6. **Максимальність $\nu_2$:** $\lambda\le\nu$ диз'юнктна з $\mu$ ⇒ диз'юнктна з $\nu_1$ ⇒ $\sup(\lambda,\nu_1)=\lambda+\nu_1\le\nu$ ⇒ $\lambda\le\nu_2$ — *$\inf=0$ ⇒ $\sup$ = сума*.
> 7. **Єдиність:** якщо $\nu=\theta_1+\theta_2$ — інший такий розклад, то $\theta_2\le\nu_2$, $\theta_1\le\nu_1$ — *максимальність*; суми рівні ⇒ $\theta_i=\nu_i$. ∎

^proof-lebesgue

![[an.04.05-sup-inf-n.svg]]

![[an.04.05-lebesgue-decomposition.svg]]

Формула (9₄) пояснює, чому атоми й канторова міра «невидимі» для $dx$: $\inf(\delta_a,n\,dx)=0$ для всіх $n$, бо $\delta_a$ і $dx$ диз'юнктні. Сингулярна частина буває двох сортів — дискретна (атоми) і сингулярно неперервна (міра Кантора). Сучасний розклад $\nu=\nu_{ac}+\nu_{d}+\nu_{sc}$ уточнює наслідок 1 саме так.

> [!def] Зосередженість векторної міри · с. 606–607
> $\vec\nu$ з базою $\ge0$ **зосереджена** на $A$, якщо $\complement A$ нульова для найменшої абсолютної мажоранти $|\vec\nu|$; $\vec\nu$ $\mu$-**сингулярна** (диз'юнктна з $\mu$), якщо зосереджена на $\mu$-нульовій множині.
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^ex-concentrated|зосередженість (§04.04)]]

^def-singular

> [!thm] Наслідок 2 · с. 607 · *Lebesgue decomposition of a vector measure*
> $\mu\ge0$, $\vec\nu$ — векторна міра з базою $\ge0$. Існує єдиний розклад $\vec\nu=\vec\nu_1+\vec\nu_2$, де $\vec\nu_1$ має базу $\mu$, а $\vec\nu_2$ $\mu$-сингулярна; при цьому $|\vec\nu|=|\vec\nu_1|+|\vec\nu_2|$.
>
> *Спирається на:* [[#^cor-lebesgue|наслідок 1]] · [[#^proof-52-de|пункт E: $|\vec q\lambda|=\|\vec q\|\lambda$]]

^cor-vector-lebesgue

> [!proof]- Доведення (с. 607)
> 1. **Існування:** $\vec\nu=\vec q\lambda$, $\lambda=\lambda_1+\lambda_2$ — розклад Лебега $\lambda$ відносно $\mu$ — *наслідок 1*. $\vec q$ локально $\lambda_i$-інтегровна ($\lambda_i\le\lambda$), $\vec q\lambda=\vec q\lambda_1+\vec q\lambda_2$; $\vec q\lambda_1$ має базу $\mu$ — *[[#^cor-51|наслідок теореми 51]]*; $\vec q\lambda_2$ зосереджена там же, де $\lambda_2$, отже $\mu$-сингулярна.
> 2. **Мажоранти:** $|\vec\nu|=\|\vec q\|\lambda$, $|\vec\nu_i|=\|\vec q\|\lambda_i$ — *E*, звідки $|\vec\nu|=|\vec\nu_1|+|\vec\nu_2|$.
> 3. **Єдиність:** нехай $\vec\nu_1+\vec\nu_2=0$, $A$ — $\mu$-нульова множина, де зосереджена $\vec\nu_2$. $|\vec\nu_1|$ має базу $\mu$ ⇒ $A$ $|\vec\nu_1|$-нульова; $\complement A$ $|\vec\nu_2|$-нульова, а $|\vec\nu_2|=|\vec\nu_1|$. Отже, $X$ $|\vec\nu_1|$-нульова і $\vec\nu_1=\vec\nu_2=0$. ∎

^proof-vector-lebesgue

### Абсолютна неперервність: критерії ε–δ (с. 607–609)

> [!thm] Наслідок 3 · с. 607 · *ε–δ absolute continuity*
> $\vec\nu$ з базою $\ge0$, $\mu\ge0$. $\vec\nu$ має базу $\mu$ ⇔ для кожного компакта $K$ і $\varepsilon>0$ є $\delta(K,\varepsilon)>0$ таке, що для кожної борелівської $A\subset K$ з $\mu(A)\le\delta$ маємо $\|\vec\nu(A)\|\le\varepsilon$.
>
> *Спирається на:* [[#^thm-52-54|Лебег — Нікодим]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35|теорема 35]]

^cor-eps-delta

> [!proof]- Доведення (с. 608)
> 1. **⇒:** $\vec\nu=\vec p\mu$; $\vec p$ інтегровна на $K$, тож є $M$ з $\int_K(\|\vec p\|-\|\vec p\|_M)d\mu\le\varepsilon/2$, $\|\vec p\|_M=\inf(\|\vec p\|,M)$ — *теорема 35 для $\|\vec p\|-\|\vec p\|_M\to0$ при $M\to\infty$*. Беремо $\delta=\varepsilon/2M$.
> 2. **Оцінка:** $\mu(A)\le\delta$ ⇒ $\|\vec\nu(A)\|\le\int_A\|\vec p\|_Md\mu+\int_A(\|\vec p\|-\|\vec p\|_M)d\mu\le M\delta+\varepsilon/2=\varepsilon$.
> 3. **⇐:** властивість дає, що борелівські $\mu$-нульові множини з компактним замиканням $\vec\nu$-нульові; за Лебегом — Нікодимом $\vec\nu$ має базу $\mu$. ∎

^proof-eps-delta

![[an.04.05-eps-delta.svg]]

> [!thm] Наслідок 4 · с. 608 · *Absolute continuity tested on continuous functions*
> $\vec\nu$ з базою $\ge0$, $\mu\ge0$. $\vec\nu$ має базу $\mu$ ⇔ для кожної відкритої $\mathcal O$ з компактним замиканням і $\varepsilon>0$ є $\eta(\mathcal O,\varepsilon)>0$ таке, що для $\varphi\in\mathscr C(X)$ з носієм в $\mathcal O$, $0\le\varphi\le1$, з $\mu(\varphi)\le\eta$ випливає $\|\vec\nu(\varphi)\|\le\varepsilon$. (Виноска: без умови $\varphi\le1$ нерівність хибна.)
>
> *Спирається на:* [[#^cor-eps-delta|наслідок 3]] · [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|$\nu^+(\varphi)=\sup_{0\le\psi\le\varphi}\nu(\psi)$]]

^cor-continuous-test

Сенс: перевірити, чи має $\vec\nu$ базу $\mu$, можна без продовження Лебега, розглядаючи обидві міри лише як функціонали на $\mathscr C_+(X)$.

> [!proof]- Доведення (с. 608–609)
> 1. **⇒:** $\delta$, $M$ як у наслідку 3 для $\bar{\mathcal O}$; для $0\le\varphi\le1$ з носієм в $\mathcal O$ і $\mu(\varphi)\le\delta$: $\|\vec\nu(\varphi)\|\le\int\varphi\|\vec p\|_M\,d\mu+\int(\|\vec p\|-\|\vec p\|_M)\varphi\,d\mu\le M\delta+\varepsilon/2$ — *тут і потрібно $\varphi\le1$*. $\eta=\delta$.
> 2. **⇐, $\nu\ge0$:** $A$ з компактним замиканням, $\mu(A)=0$, $\mathcal O\supset A$; відкрита $\mathcal A$, $A\subset\mathcal A\subset\mathcal O$, $\mu(\mathcal A)\le\eta$ — *зовнішня регулярність*. Для $0\le\varphi\le1$ з носієм в $\mathcal A$: $\mu(\varphi)\le\eta$ ⇒ $\nu(\varphi)\le\varepsilon$; супремум по $\varphi$ дає $\nu(\mathcal A)\le\varepsilon$, $\nu^*(A)=0$. За Лебегом — Нікодимом — база $\mu$.
> 3. **⇐, дійсна $\nu$:** для $0\le\psi\le\varphi$ теж $\mu(\psi)\le\eta$ ⇒ $|\nu(\psi)|\le\varepsilon$; супремум (IV, 2; 41) дає $\nu^+(\varphi)\le\varepsilon$, так само $\nu^-$. Отже, $\nu^\pm$ мають базу $\mu$, а з ними $\nu$.
> 4. **⇐, скінченновимірний $\vec E$:** координати $\vec\nu=\sum\nu_i\vec e_i$ — неперервні лінійні функціонали; для $\varepsilon$ є $\varepsilon'$ з $\|\vec\nu(\varphi)\|\le\varepsilon'\Rightarrow|\nu_i(\varphi)|\le\varepsilon$. Кожна $\nu_i$ має базу $\mu$, отже, й $\vec\nu$. Для довільного банахового $\vec E$ Шварц доведення не наводить. ∎

^proof-continuous-test

> [!verify] с. 590–609: означення pμ, теорема 51, теореми 52–54, наслідки 1–4
> Звірте: (IV, 5; 1)–(5), приклади 1–2, $x\delta=0$; означення (6), виноску про локальну інтегровність, (7), (7₂), абзац про рівність для скалярної $p$; теорему 51, (8), (9), виноску про позначення $p\,d\mu$, наслідок; означення «міри з базою», питання 1°–2°; теореми 52–54 1°–4° і виноску про авторство; (9₂); доведення A ($A^*$, $A_*$, $X^\pm_{k,n}$, $A_{k,n}$, $N_{h,k,n}$, $M_n$, $p_n$, $X^\pm_{2k,n+1}=X^\pm_{k,n}$); B, (9₃), умову 3°; зауваження про с. 489, 583; C ($A_\varepsilon$, $K(a,\varepsilon)$, $\gamma$, $s$, виноску про сепарабельність, $(1+2\varepsilon)(1-\varepsilon)$); D; E; F; G; H; I ($(p\mu)^+=p^+\mu$, $\sup(p\mu,q\mu)$); зауваження 1–2; наслідок 1, (9₄), виноску про сингулярність, доведення; наслідки 2–4, виноску «Внимание!».

^verify-p590-densities

## Розбір (частина 2, с. 610–617)

Друга частина — три застосування щойно доведених теорем. Шварц показує, що щільності «працюють» як інструмент. Спершу — продовження інтеграла на векторні міри, які мають базу. Потім — інтегровність за сумою мір. Нарешті — головний результат: опис спряженого до $L^p$. Усі три доведення однотипні: знайти спільну базу, перейти до щільностей і застосувати теорему 51 або Лебега — Нікодима.

### Продовження векторних мір (с. 610–612)

До цього $\int f\,d\mu$ для $f\notin\mathscr C(X)$ мав сенс лише у двох випадках: коли $\mu\ge0$ дійсна, або коли $f$ — борелева обмежена з компактним носієм ([[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext|борелеве продовження]]). Тепер можна інтегрувати за будь-якою мірою, що має базу $\ge0$.

> [!def] Інтеграл за мірою з базою · с. 610–611 · *Integration against a vector measure with base* · (IV, 5; 10)–(13)
> Нехай $\vec\mu=\vec p\mu_0$, де $\mu_0\ge0$ дійсна, а $\vec p$ — локально $\mu_0$-інтегровна зі значеннями в банаховому $\vec E$; $\vec f$ — функція зі значеннями в банаховому $\vec F$; $B:\vec E\times\vec F\to\vec G$ — неперервне білінійне. Тоді за означенням
> $$\int B(d\vec\mu,\vec f)\ \text{має сенс}\iff x\mapsto B(\vec p(x),\vec f(x))\ \text{є }\mu_0\text{-інтегровною},\qquad\int B(d\vec\mu,\vec f)=\int B(\vec p,\vec f)\,d\mu_0.\qquad(13)$$
> Окремі випадки: скалярна $f$ і $B(X,\lambda)=\lambda X$ — $\int f\,d\vec\mu=\int(\vec pf)\,d\mu_0$ (10); скалярна $\mu=p\mu_0$ і векторна $\vec f$ — $\int\vec f\,d\mu=\int(p\vec f)\,d\mu_0$ (11). Для $\vec\mu$-етажних $\vec f=\sum\vec f_i\varphi_{X_i}$: $\int B(d\vec\mu,\vec f)=\sum_iB(\vec\mu(X_i),\vec f_i)$ (12).
>
> *Спирається на:* [[#^thm-51|теорема 51]] · [[#^def-base|міра з базою]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46|теорема 46 ($B(\vec f,\vec g)$ вимірна)]]

^def-ext-vector

Означення коректне з двох причин. По-перше, якщо $\mu\ge0$ сама (база $\mu_0=\mu$, $p=1$), за теоремою 51 нове означення збігається зі старим. По-друге, воно не залежить від вибору бази — це теорема 54₂.

> [!thm] Теорема 54₂ · с. 611 · *Independence of the representation*
> Якщо $\vec\mu=\vec p_1\mu_1=\vec p_2\mu_2$, де $\mu_1,\mu_2\ge0$ і $\vec p_i$ — локально $\mu_i$-інтегровні, то $\int B(\vec p_1,\vec f)\,d\mu_1$ має сенс тоді й лише тоді, коли має сенс $\int B(\vec p_2,\vec f)\,d\mu_2$, і значення рівні.
>
> *Спирається на:* [[#^thm-52-54|теореми 52–53]] · [[#^thm-51|теорема 51 і наслідок]]

^thm-54-2

> [!proof]- Доведення
> 1. **Спільна база:** $\theta=\mu_1+\mu_2\ge0$; $\mu_i\le\theta$, тож $\mu_i=g_i\theta$ з $0\le g_i\le1$ — *[[#^thm-52-54|теорема 53 (4°)]]: мажорована міра має базу*.
> 2. **Перехід до θ:** $\vec p_1\mu_1=\vec p_1(g_1\theta)=(\vec p_1g_1)\theta$ — *[[#^cor-51|наслідок теореми 51]] (асоціативність)*.
> 3. **Інтеграл через θ:** $\int B(\vec p_1,\vec f)\,d\mu_1$ має сенс ⇔ має сенс $\int B(\vec p_1,\vec f)g_1\,d\theta=\int B(\vec p_1g_1,\vec f)\,d\theta$, і тоді вони рівні — *[[#^thm-51|теорема 51]] для $\mu_1=g_1\theta$; $g_1$ скалярна, $B$ білінійне* (14). Аналогічно для другого представлення (15).
> 4. **Єдиність щільності:** $(\vec p_1g_1)\theta=(\vec p_2g_2)\theta$ ⇒ $\vec p_1g_1=\vec p_2g_2$ θ-м. с. — *[[#^thm-52-54|теорема 52 (єдиність)]]*. Тому підінтегральні функції в (14), (15) рівні θ-м. с. ∎ Тест `test_thm54_2_independent_of_representation`.

^proof-54-2

![[an.04.05-two-representations.svg]]

Отже, векторну міру можна «продовжити» на широкий клас функцій щоразу, як вона має базу $\ge0$. За теоремою 54 це завжди так для мір зі значеннями в скінченновимірному просторі.

> [!thm] Наслідок · с. 612 · *Bounded continuous functions are integrable*
> Нехай $\vec E$ скінченновимірний, $\vec\mu$ — міра зі значеннями в $\vec E$ скінченної норми, $\vec f$ — неперервна обмежена зі значеннями в банаховому $\vec F$. Тоді $\int B(d\vec\mu,\vec f)$ має сенс для кожного неперервного білінійного $B:\vec E\times\vec F\to\vec G$.
>
> *Спирається на:* [[#^thm-52-54|теорема 54 ($\vec\mu=\vec q\,|\vec\mu|$, $\|\vec q\|=1$)]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 3 теореми 23₂]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39|наслідок 2 теореми 39]]

^cor-54-2

> [!proof]- Доведення
> 1. **База:** $\vec\mu=\vec q\mu_0$ з $\mu_0=|\vec\mu|$ скінченної норми і $\|\vec q\|=1$ — *[[#^thm-52-54|теорема 54]], скінченновимірність*.
> 2. **Вимірність:** $B(\vec q,\vec f)$ $\mu_0$-вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 3 теореми 23₂]]: неперервне відображення вимірних*.
> 3. **Інтегровність:** $\|B(\vec q,\vec f)\|\le\|B\|\sup\|\vec f\|$ обмежена, а $\mu_0$ має скінченну норму — *[[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39|наслідок 2 теореми 39]]: обмежена вимірна функція інтегровна за мірою скінченної маси*. ∎

^proof-cor-54-2

**Приклад** (с. 613). Нехай $\vec E$ — скінченновимірний евклідів простір, $B$ — скалярний добуток $(X|Y)$. Для $\vec\mu$ і $\vec f$ зі значеннями в $\vec E$ інтеграл $\int(d\vec\mu|\vec f)$ — дійсне число. В ортонормованому базисі $\vec\mu=\sum\mu_i\vec e_i$, $\vec f=\sum f_i\vec e_i$, і $\int(d\vec\mu|\vec f)=\sum_i\int f_i\,d\mu_i$, якщо права частина має сенс. Він має сенс і тоді, коли $\vec\mu$ скінченної норми, а $\vec f$ борелева й обмежена. Фізичний сенс: якщо $\vec\mu=\vec t\,ds$ — дотична одинична на кривій, помножена на довжину, то $\int(d\vec\ell|\vec F)$ — **робота поля** $\vec F$ уздовж кривої (задача 7).

**Зауваження** (с. 613–614) про позначення. Порядок аргументів у $B$ варто зберігати в записі інтеграла. Якщо $\vec E=\vec F=\mathbb R^3$ і $B(X,Y)=X\wedge Y$, то $\int d\vec\mu\wedge\vec f$ і $\int\vec f\wedge d\vec\mu$ — два протилежні вектори. «У фізиці постійно доводиться мати справу з такими інтегралами»: момент імпульсу, закон Біо — Савара, площа $\frac12\oint\vec x\wedge d\vec\ell$.

![[an.04.05-wedge.svg]]

### Інтегровність за кількома мірами (с. 612–613)

> [!thm] Теорема 54₃ · с. 612 · *Integrability with respect to a sum of measures*
> Нехай $\mu,\nu\ge0$. Якщо $\vec f$ (зі значеннями в банаховому $\vec F$) інтегровна і за $\mu$, і за $\nu$, то вона інтегровна за $\mu+\nu$ і
> $$\int\vec f\,d(\mu+\nu)=\int\vec f\,d\mu+\int\vec f\,d\nu.\qquad(IV, 5; 16)$$
>
> *Спирається на:* [[#^thm-52-54|теореми 52–53]] · [[#^thm-51|теорема 51]]

^thm-54-3

> [!proof]- Доведення
> 1. **Щільності відносно суми:** $\mu\le\mu+\nu$, $\nu\le\mu+\nu$ ⇒ $\mu=p(\mu+\nu)$, $\nu=q(\mu+\nu)$, $0\le p,q\le1$ — *[[#^thm-52-54|теорема 53]]*.
> 2. **Сума щільностей:** $(\mu+\nu)=(p+q)(\mu+\nu)$ ⇒ $p+q=1$ $(\mu+\nu)$-м. с. — *[[#^thm-52-54|єдиність у теоремі 52]]*.
> 3. **Перенесення:** $\vec f$ $\mu$-інтегровна ⇒ $\vec fp$ $(\mu+\nu)$-інтегровна і $\int\vec f\,d\mu=\int\vec fp\,d(\mu+\nu)$ (17); так само $\int\vec f\,d\nu=\int\vec fq\,d(\mu+\nu)$ (18) — *[[#^thm-51|теорема 51]]*.
> 4. **Висновок:** $\vec f(p+q)$ $(\mu+\nu)$-інтегровна як сума інтегровних, а вона $=\vec f$ м. с. — *крок 2*. Додаючи (17) і (18), отримуємо (16). ∎ Тест `test_thm54_3_sum_of_measures`.

^proof-54-3

Здавалося б, твердження очевидне. Але в теорії Шварца інтегровність означена через верхні інтеграли й апроксимацію неперервними функціями, і пряма перевірка незручна. Перехід до щільностей робить його дворядковим. Обернене теж правильне і простіше: $\mu\le\mu+\nu$, тож інтегровна за $\mu+\nu$ функція інтегровна за $\mu$. Для знакозмінних мір теорема 54₃ хибна — внески можуть скоротитися (див. таблицю контрприкладів).

![[an.04.05-sum-of-measures.svg]]

### Спряженість просторів $L^p$ і $L^{p'}$ (с. 614–617)

Нехай $X$ локально компактний, $\mu\ge0$ — міра Радона, $L^p=L^p(X,\mu)$, $1\le p\le+\infty$, $p'=p/(p-1)$ — спряжений показник. Клас $\dot h\in L^{p'}$ задає лінійну форму
$$\langle u_{\dot h},\dot f\rangle=\int_Xh(x)f(x)\,d\mu(x),\qquad f\in\dot f.\qquad(IV, 5; 19)$$
За [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46|наслідком 1 теореми 46]] (Гельдер) інтеграл має сенс і
$$\|u_{\dot h}\|=\sup_{\dot f\ne0}\frac{|\langle u_{\dot h},\dot f\rangle|}{N_p(\dot f)}\le N_{p'}(\dot h).\qquad(IV, 5; 20)$$
Отже, $\dot h\mapsto u_{\dot h}$ — неперервне лінійне відображення $L^{p'}\to(L^p)'$.

> [!thm] Теорема 54₄ · с. 614 · *Riesz representation of $(L^p)'$*
> При $1\le p<+\infty$ відображення $\dot h\mapsto u_{\dot h}$ — **ізометрична бієкція** $L^{p'}$ на $(L^p)'$. При $p=+\infty$ воно — ізометрична ін'єкція $L^1$ в $(L^\infty)'$, яка не може бути сюр'єктивною, якщо носій $\mu$ містить нескінченно багато точок.
>
> *Спирається на:* [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46|Гельдер (наслідок 1 теореми 46)]] · [[#^thm-52-54|теореми 52–54]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49|теорема 49 (щільність $\mathscr C$)]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5|борелеве продовження]]

^thm-54-4

Зміст теореми: при $p<\infty$ кожна неперервна лінійна форма на $L^p$ **єдиним чином** записується як $u_{\dot h}$, і $\|u_{\dot h}\|=N_{p'}(\dot h)$. Тому $(L^p)'$ ототожнюють з $L^{p'}$. Зокрема $(L^1)'=L^\infty$, $(L^2)'=L^2$ (тут це [[an.02.11 Complete metric spaces#^thm-riesz|теорема Ріса]] для гільбертового простору), а $(L^\infty)'\ne L^1$ — $L^1$ лише підпростір.

![[an.04.05-holder-duality.svg]]

> [!proof]- Доведення: випадок $p=+\infty$ (ізометрія)
> 1. **Екстремальна функція:** $f=\bar h/|h|$ (і $f=1$ там, де $h=0$); $f\in\mathscr L^\infty$, $|f|\equiv1$, $N_\infty(f)=1$ — *$f$ вимірна як композиція*.
> 2. **Оцінка знизу:** $\|u_{\dot h}\|\ge\frac{|\langle u_{\dot h},\dot f\rangle|}{N_\infty(\dot f)}=\int h\frac{\bar h}{|h|}d\mu=\int|h|\,d\mu=N_1(\dot h)$ — *означення норми форми*.
> 3. **Рівність:** разом з (20) $\|u_{\dot h}\|=N_1(\dot h)$; ізометрія ⇒ ін'єкція. ∎ Тест `test_thm54_4_isometry_and_norming_function`.

^proof-54-4-inf

Для $p<\infty$ Шварц доводить ізометрію і сюр'єктивність разом. Ідея: форму $u$ на $L^p$ звужуємо на $\mathscr C(X)$ і отримуємо міру Радона $\nu$; доводимо, що $\nu$ має базу $\mu$; її щільність $h$ і є шуканим представником.

> [!proof]- Доведення: $1\le p<+\infty$ (сюр'єктивність та ізометрія)
> 1. **Форма → міра:** нехай $u\in(L^p)'$, $|\langle u,\dot f\rangle|\le\|u\|N_p(\dot f)$ (21). Продовжимо $u$ на $\mathscr L^p$ (нулем на м. с. нульових). На кожному $\mathscr C_K(X)$ вона неперервна: $\varphi\to0$ в $\mathscr C_K$ ⇒ $\varphi\to0$ в $\mathscr L^p$. Отже, $u|_{\mathscr C}$ — міра Радона $\nu$ — *означення міри як форми, неперервної на кожному $\mathscr C_K$*.
> 2. **Випадок $p=1$:** $|\nu(\varphi)|\le\|u\|N_1(\varphi)=\|u\|\mu(|\varphi|)$ (22), тобто $\nu$ абсолютно мажорована мірою $\|u\|\mu$. Тому $\nu=h\mu$ з $|h|\le\|u\|$, $N_\infty(h)\le\|u\|$ — *[[#^thm-52-54|теореми 52–54]] (мажорована міра має базу, щільність $\le1$ після нормування)*.
> 3. **Випадок $1<p<\infty$: $u$ і борелеве продовження $\nu$ збігаються на $\Gamma(X)$.** $\nu$ має борелеве продовження на $\Gamma(X)\subset\mathscr L^p$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3|§04.04, с. 584]]*. Досить показати, що $u|_{\Gamma(X)}$ $L$-неперервна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2|теорема 50₂: $L$-неперервне продовження з $\mathscr C$ єдине]]*; перевіряємо умови 2° і 3° [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous|означення]]. (а) Якщо $f_n\in\Gamma(X)$ обмежені, з носіями в одному компакті і $f_n\to0$ поточково, то $f_n\to0$ в $\mathscr L^p$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34|частинна теорема Лебега 34]]* — і $\langle u,f_n\rangle\to0$. (б) Для відкритої $\mathcal O$ з компактним замиканням і $\varepsilon>0$ є компакт $K\subset\mathcal O$ з $\mu(\mathcal O\setminus K)\le(\varepsilon/\|u\|)^p$; для неперервної $0\le\varphi\le1$, $=1$ біля $K$, з носієм в $\mathcal O$
> $$|\langle u,\chi_{\mathcal O}\rangle-\langle u,\varphi\rangle|\le\|u\|N_p(\chi_{\mathcal O}-\varphi)\le\|u\|N_p(\chi_{\mathcal O\setminus K})=\|u\|\mu(\mathcal O\setminus K)^{1/p}\le\varepsilon$$
> — *тут суттєво $p<\infty$: при $p=\infty$ $N_\infty(\chi_{\mathcal O\setminus K})=1$*.
> 4. **База μ:** якщо $A$ борелева з компактним замиканням і $\mu(A)=0$, то $\chi_A=0$ м. с., $\langle u,\chi_A\rangle=0$, отже $\nu(A)=0$ — *крок 3*. За Лебегом — Нікодимом $\nu=h\mu$, $h$ локально $\mu$-інтегровна — *[[#^thm-52-54|теорема 52]]*.
> 5. **Оцінка $N_{p'}(h)$ через зрізки:** для $M\ge0$ і компакта $K$ нехай $h_{M,K}=h$ там, де $x\in K$ і $|h(x)|\le M$, і $0$ деінде; $f=|h_{M,K}|^{p'-2}\bar h_{M,K}$ (нуль, де $h_{M,K}=0$). Тоді $|f|=|h_{M,K}|^{p'-1}$, $hf=|h_{M,K}|^{p'}$, $f$ обмежена, після зміни на нульовій множині борелева — $f\in\Gamma(X)$. Звідси
> $$\|u\|\ge\frac{|\langle u,f\rangle|}{N_p(f)}=\frac{\int|h_{M,K}|^{p'}d\mu}{\bigl(\int|h_{M,K}|^{(p'-1)p}d\mu\bigr)^{1/p}}=\Bigl(\int|h_{M,K}|^{p'}d\mu\Bigr)^{1/p'}=N_{p'}(h_{M,K})\qquad(23)$$
> — *$(p'-1)p=p'$ і $1-\frac1p=\frac1{p'}$*.
> 6. **Супремум:** за $M\to\infty$, $K\uparrow X$ — $N_{p'}(h)\le\|u\|$, тобто $h\in\mathscr L^{p'}$ (24) — *[[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39|наслідок 3 теореми 39]]: верхній інтеграл — супремум за зрізками*. (Для $p=1$ це крок 2.)
> 7. **Збіг форм:** $u$ і $u_{\dot h}$ збігаються на $\mathscr C(X)$ (обидві дорівнюють $\nu$), а $\mathscr C(X)$ щільний у $\mathscr L^p$ при $p<\infty$ — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49|теорема 49]]*; обидві неперервні ⇒ $u=u_{\dot h}$. Це сюр'єктивність; (20) і (24) дають $\|u_{\dot h}\|=N_{p'}(\dot h)$. ∎

^proof-54-4

![[an.04.05-truncation.svg]]

Негативну частину ($L^1\subsetneq(L^\infty)'$ при нескінченному носії) Шварц приймає без доведення. Ідея: форма «значення в точці $a$» на $\mathscr C$ продовжується за Ганом — Банахом на $L^\infty$ з тією ж нормою (для $\mu=dx$ — точніше, «границя середніх біля $a$»). Вона не задається жодною $h\in L^1$, бо $\int_{|x-a|<\varepsilon}|h|\to0$.

![[an.04.05-linf-dual.svg]]

> [!gap] Що Шварц пропускає
> - **Негативна частина** теореми 54₄ — без доведення; потрібна теорема Гана — Банаха (або побудова «граничного» функціонала), якої в книзі ще немає.
> - **Крок 6:** перехід від зрізок до $h$ — верхній інтеграл $\int^*|h|^{p'}$ є супремумом інтегралів зрізок ([[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39|наслідок 3 теореми 39]]); Шварц пише просто «переходячи до супремуму».
> - **Зауваження** (с. 617): для банахового $\vec E$ кожен $\dot h\in L^{p'}(\vec E')$ задає форму $\langle u_{\dot h},\vec f\rangle=\int\langle\vec h,\vec f\rangle d\mu$ (25) на $L^p(\vec E)$ з $\|u_{\dot h}\|\le N_{p'}(\dot h)$; при скінченновимірному $\vec E$ і $p<\infty$ це ізометрична бієкція (без доведення), у нескінченновимірному — загалом ні (потрібна властивість Радона — Нікодима простору $\vec E'$).

^gap-54-4

> [!verify] с. 610–617: продовження векторних мір, теореми 54₂–54₄
> Звірте: (IV, 5; 10)–(13), означення $\vec\mu$-етажних функцій; теорему 54₂ (у формулюванні на с. 611 двічі стоїть $\vec p_2$ — мабуть, у першому інтегралі має бути $\vec p_1$ і міра $\mu_1$), (14), (15); наслідок і посилання на наслідок 3 теореми 23₂, наслідок 2 теореми 39; теорему 54₃, (16)–(18); приклад зі скалярним добутком; зауваження про $\int d\vec\mu\wedge\vec f$; (19), (20); теорему 54₄; доведення при $p=\infty$; (21), (22), посилання на с. 584, 521; оцінку $\mu(\mathcal O-K)\le(\varepsilon/\|u\|)^p$; $h_{M,K}$, $f=|h_{M,K}|^{p'-2}\bar h_{M,K}$, (23), (24); зауваження з (25).

^verify-p610-duality

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| $p\mu$ для будь-якої міри | $p$ неперервна | $p=\chi_{[0,1]}$, $\mu=\delta_0-\delta_1$ на $\mathscr C$: $p\varphi\notin\mathscr C$, добуток не визначений як $\mu(p\varphi)$ |
| $\operatorname{supp}p\mu=\operatorname{supp}p\cap\operatorname{supp}\mu$ | — (лише $\subset$) | $x\delta=0$ |
| рівність у (7₂) | $p$ скалярна | $\vec p=(\cos2\pi x,\sin2\pi x)$: $2/\pi<1$ |
| Лебег — Нікодим | $\mu$-нульові ⇒ $\nu$-нульові | $\delta$ відносно $dx$ (зауваження 2); міра Кантора — без атомів, але без щільності |
| єдиність $p$ | «з точністю до $\mu$-нульових» | $p$ можна змінити на $\{0\}$ для $\mu=dx$ |
| $\nu\le\mu$ ⇔ $p\le1$ м. с. | $\nu$ має базу $\mu$ | атомарно: $\mu=\delta_2/2$, $\nu=\frac34\delta_2$ ⇒ $p(2)=\frac32>1$ і $\nu\not\le\mu$ (тест `test_majorized_iff_density_le_one`) |
| ε–δ (наслідок 3) | $\nu$ має базу $\mu$ | $\delta_0$: $A=[-h,h]$, $|A|\to0$, $\nu(A)=1$ |
| наслідок 4 | $0\le\varphi\le1$ | $\varphi=H\chi_{[0,\eta/H]}$, $\nu=dx/(2\sqrt x)$: $\mu(\varphi)=\eta$, $\nu(\varphi)=\sqrt{H\eta}\to\infty$ |
| C: $\|p\|\le1$ | конус з $k\ge1$ | $\bigcup_{k>0}kB(a,\varepsilon)$ підходить до 0 — норма середнього не обмежена знизу |
| незалежність від бази (54₂) | щільності $\vec p_i$ локально $\mu_i$-інтегровні | — (без бази інтеграл не означений; $\delta$ відносно $dx$ бази не має) |
| наслідок с. 612 | $\vec E$ скінченновимірний, $\vec\mu$ скінченної норми, $\vec f$ обмежена | $\vec f=1$, $\mu=dx$ на $\mathbb R$ (нескінченна маса): $\int1\,dx$ не існує |
| теорема 54₃ і обернена | $\mu,\nu\ge0$ | $\mu=dx$, $\nu=-dx$ на $\mathbb R$: $f=1$ інтегровна за $\mu+\nu=0$, але не за $\mu$ і не за $\nu$ |
| 54₄: сюр'єктивність | $p<\infty$ | $p=\infty$: «значення в нулі» на $L^\infty[0,1]$ (за Ганом — Банахом) не має вигляду $\int h\,\cdot$ |
| 54₄: крок 3 (б) | $p<\infty$ | $N_\infty(\chi_{\mathcal O\setminus K})=1$, як би мало не було $\mu(\mathcal O\setminus K)$ |
| екстремальна $f$ | $p'<\infty$ | $p=1$: $|h|^{p'-2}\bar h$ не має сенсу; на атомарній мірі — атом у точці $\max|h|$, на $dx$ — лише послідовність, що «концентрується» біля $\operatorname{ess\,sup}|h|$ |

## Застосування

### Machine learning і Scientific ML

> [!ml] Зміна міри, KL, потоки
> **Вибірка за значущістю** — теорема 51: $\mathbb E_\nu f=\mathbb E_\mu[f\,\frac{d\nu}{d\mu}]$; ваги $w=d\nu/d\mu$ — щільність Радона — Нікодима, і її існування — теорема Лебега — Нікодима (задача 3). **KL-дивергенція** $\mathrm{KL}(\nu\|\mu)=\int\log\frac{d\nu}{d\mu}d\nu$ визначена лише при $\nu\ll\mu$; інакше $+\infty$ — тому GAN з неперекривними носіями (сингулярні розподіли на многовидах) мають нескінченну KL, і з'явилися Вассерштейн-GAN. **Нормалізаційні потоки:** $d(T_\#\mu)/dx=p\circ T^{-1}|\det DT^{-1}|$ — щільність образу міри. **Дифузійні моделі** і score matching оперують $\nabla\log p$ — логарифмом щільності відносно $dx$. **Off-policy RL:** коефіцієнти важливості $\pi(a|s)/\beta(a|s)$; умова «підтримка $\pi$ ⊂ підтримка $\beta$» — це $\pi\ll\beta$.
>
> **Двоїстість $L^p$ у ML:** двоїста норма $\|u\|=N_{p'}(h)$ — основа оцінок «найгіршого збурення». $\ell^\infty$-атака (FGSM) на лінійну модель $w$ змінює вихід на $\varepsilon\|w\|_1$, а $\ell^2$-атака — на $\varepsilon\|w\|_2$; екстремальне збурення — саме $|w|^{p'-2}\bar w$ (рисунок «двоїстість»). Двоїстість Канторовича — Рубінштейна для $W_1$ і ядрові методи (RKHS, MMD) — варіації тієї ж теми: метрика між мірами як норма в спряженому просторі. У Scientific ML слабкі формулювання PINN/PINO і «тестові функції» VPINN — це трактування рівняння як рівності лінійних форм на $L^p$ чи Соболєві.

### Ймовірність і статистика

> [!app] Щільність, правдоподібність, умовне сподівання
> «Випадкова величина має щільність» означає, що її закон має базу $dx$; дискретні — базу лічильної міри; змішані (як $\max(U,c)$, задача 2) — базу $dx+\delta_c$. Відношення правдоподібності $L=d P_1/dP_0$ — основа леми Неймана — Пірсона й послідовних тестів. Умовне сподівання $\mathbb E[X|\mathcal G]$ означається як щільність Радона — Нікодима міри $A\mapsto\mathbb E[X\chi_A]$ відносно $P|_\mathcal G$. Розклад Лебега функції розподілу — на абсолютно неперервну, дискретну і сингулярно неперервну частини (рисунок вище).
>
> **Суміші й апостеріорні ймовірності:** для суміші $\frac12(P_0+P_1)$ щільності $p=dP_0/d(P_0+P_1)$, $q=1-p$ з теореми 54₃ — апостеріорні ймовірності класів. Для двох гауссіан $p$ — логістична сигмоїда (задача 5): логістична регресія — це оцінка щільності Радона — Нікодима. Двоїстість $L^1$–$L^\infty$: $\sup_{|f|\le1}|\mathbb E_Pf-\mathbb E_Qf|=\|P-Q\|_{TV}$.

### Фізика

> [!app] Густини, δ-функції, спектри
> Маса з густиною $\rho\,dV$, заряд з густиною — міри з базою $dV$; точковий заряд — атом, і зауваження 2 пояснює, чому $\delta(x)$ «не функція». У квантовій механіці спектральна міра оператора розкладається за Лебегом на абсолютно неперервну (розсіяні стани), точкову (зв'язані стани) і сингулярно неперервну частини (квазікристали, оператор майже Матьє). У статистичній фізиці ансамблі Гіббса — міри $\frac1Ze^{-\beta H}d\Gamma$ з базою фазового об'єму.
>
> **Інтеграли з векторними мірами:** робота $\int(d\vec\ell|\vec F)$, потік $\int(d\vec S|\vec F)$, момент $\int\vec x\wedge d\vec m$, закон Біо — Савара $\int d\vec\ell\wedge\vec r/r^3$ — усе це $\int B(d\vec\mu,\vec f)$ (13) з білінійним $B$. Знак залежить від порядку аргументів (рисунок «x ∧ dℓ»). Квантова механіка: стани — $L^2$, а $(L^2)'=L^2$ — це «бра-кет»; узагальнені стани $\delta_x$ живуть поза $L^2$ — у спряженому до меншого простору.

### Сигнали, CS і бази даних

> [!app] Перезважування і зсув розподілу
> Корекція зсуву коваріат (*covariate shift*) у навчанні й перезважування вибірок у базах даних (оцінка селективності запитів, *importance-weighted* агрегати) — це множення емпіричної міри на щільність $w=dP_{\text{target}}/dP_{\text{source}}$. Векторні міри з базою (пункти C–E) — це векторні поля на кривих і поверхнях: $|\vec p\mu|=\|\vec p\|\mu$ — повна довжина/потік, а $\|\vec p\mu\|$ як функціонал менша (задача 4) — сигнал, що «крутиться», має малу проєкцію на будь-який напрямок.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| добуток міри на функцію | product of a measure by a function | произведение меры на функцию | produit d'une mesure par une fonction |
| щільність | density, Radon–Nikodym derivative $d\nu/d\mu$ | плотность | densité |
| міра з базою μ | measure with base μ; absolutely continuous w.r.t. μ ($\nu\ll\mu$) | мера с базой μ | mesure de base μ |
| локально інтегровна | locally integrable | локально интегрируемая | localement intégrable |
| теорема Лебега — Нікодима | Radon–Nikodym theorem | теорема Лебега — Никодима | théorème de Lebesgue–Nikodym |
| теорема Данфорда — Петтіса | Dunford–Pettis theorem | теорема Данфорда — Петтиса | théorème de Dunford–Pettis |
| μ-сингулярна, диз'юнктна з μ | μ-singular, mutually singular ($\nu\perp\mu$) | μ-сингулярная, дизъюнктная с μ | étrangère à μ |
| розклад Лебега | Lebesgue decomposition | (разложение $\nu=\nu_1+\nu_2$) | décomposition de Lebesgue |
| найменша абсолютна мажоранта | least absolute majorant (total variation) | наименьшая абсолютная мажоранта | plus petite majorante absolue |
| зосереджена на множині | concentrated on a set | сосредоточена на множестве | portée par |
| спряжений (двоїстий) простір | dual space $(L^p)'$ | сопряженное пространство | dual |
| спряжені показники | conjugate (Hölder) exponents | сопряженные показатели | exposants conjugués |
| ізометрична бієкція | isometric isomorphism | изометрическая биекция | isomorphisme isométrique |
| теорема Ріса про $(L^p)'$ | Riesz representation theorem for $L^p$ | (теорема 54₄) | théorème de représentation de Riesz |

> [!verify] Термінологія
> Зі скану: «произведением $p\mu$», «имеет плотность $p$ по отношению к», «мерой с базой μ», «мерой с базой ≥0», «Теоремы 52—53—54 (Лебега — Никодима и Данфорда — Петтиса)», «μ-сингулярная», «дизъюнктна», «сосредоточена на», «наименьшей абсолютной мажоранты», «абсолютно мажорируема». Французькі відповідники — за Бурбакі («mesure de base μ», «étrangère»), звірити з оригіналом Шварца. Частина 2: «продолжению меры с векторными значениями», «μ⃗-этажная», «интегрируемости функции по нескольким мерам», «Сопряженность пространств $L^p$ и $L^{p'}$», «изометрической биекцией», «изометрической инъекцией», «сопряженное к пространству».

^verify-terms

## Код і тести

- `src/mathkit/core/densities.py` (нове поняття — щільності):
  - $p\mu$ для неперервної $p$ на `radon.Measure`: `multiply`, `atom_support` (приклади 1–2, $x\delta=0$);
  - атомарні міри: `has_base`, `lebesgue_decomposition` (Лебег — Нікодим + наслідок 1), `product_atomic`, `inf_n`, `nu1_formula` (9₄);
  - побудова Шварца через множини Гана: `schwartz_density`, `schwartz_null_sets` (використовує `measure_sets.hahn_decomposition`);
  - міри $g\,dx$: `dyadic_staircase`, `truncation`, `integral`, `tail_above`, `eps_delta`, `worst_mass`, `tall_test_function` (наслідки 3–4);
  - векторні щільності: `partition_variation`, `measure_norm_2d` (через `radon.vector_semivariation_2d`), `rotating_partition_exact`, `cone_distance`, `in_cone`;
  - задачі: `gauss_pdf`, `likelihood_ratio`, `kl_gauss`, `max_law_parts`.
  - частина 2: `bilinear_integral_atomic` (13), `rebase` (54₂), `split_densities` (54₃), `curve_wedge_integral` (приклад с. 614), `lp_norm_discrete`, `conjugate_exponent`, `norming_function`, `dual_norm_ratio` (54₄, (20)), `truncated_dual_norms` (23)–(24); задачі: `power_functional_norm`, `posterior_split`, `circulation_circle`.
- Тести: `tests/theorems/test_an_04_05_densities.py` (51; hypothesis — випадкові атомарні міри для Лебега — Нікодима, побудови Шварца, (9₄), решітки 4° і конуса $K(a,\varepsilon)$; контрприклади на кожну умову).
- Рисунки: `src/mathkit/figures/analysis/an_04_densities.py` (17; побудова щільності — webp-анімація).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/Densities.lean`
> - (IV, 5; 6): `Atlas.An0405.density_apply`; теорема 51: `Atlas.An0405.thm51`; асоціативність: `Atlas.An0405.assoc`;
> - 1°: `Atlas.An0405.base_abs_cont`, `Atlas.An0405.lebesgue_nikodym`, `Atlas.An0405.density_unique`; 4°: `Atlas.An0405.density_mono`;
> - наслідок 1: `Atlas.An0405.lebesgue_decomposition`, `Atlas.An0405.singular_unique`;
> - наслідок 3: `Atlas.An0405.eps_delta`; зауваження 2: `Atlas.An0405.dirac_not_abs_cont`.
> - частина 2: теорема 54₃ — `Atlas.An0405.thm54_3`; (19) — `Atlas.An0405.pairing_eq_integral`; теорема 54₄ при $p=2$ — `Atlas.An0405.dual_L2`, `Atlas.An0405.dual_L2_isometry`.

## Вправи

**1.** Доведіть асоціативність (IV, 5; 5) і покажіть, що $\operatorname{supp}(p\mu)=\operatorname{supp}\mu$, якщо $p$ ніде не нуль.

> [!solution]-
> 1. **Асоціативність:** $(p(q\mu))(\varphi)=(q\mu)(p\varphi)=\mu(qp\varphi)=((pq)\mu)(\varphi)$ — *(IV, 5; 1) двічі*.
> 2. **Носій:** $\supset$: якщо $p\mu=0$ на відкритій $U$, то $\mu=\frac1p(p\mu)=0$ на $U$ — *$1/p$ неперервна, асоціативність*. $\subset$ — пункт 1 елементарних властивостей. ∎ Тест `test_associativity_and_bilinearity`.

**2.** Для атомарних мір $\nu=\sum\nu_x\delta_x$, $\mu=\sum\mu_x\delta_x\ge0$ знайдіть $\nu_1$, $\nu_2$ і $d\nu_1/d\mu$; перевірте (9₄).

> [!solution]-
> 1. **Щільність:** на $\{\mu_x>0\}$ $p(x)=\nu_x/\mu_x$; $\nu_1=\sum_{\mu_x>0}\nu_x\delta_x$, $\nu_2=\sum_{\mu_x=0}\nu_x\delta_x$ — *$\nu_2$ зосереджена на $\mu$-нульовій множині $\{\mu_x=0\}$*.
> 2. **(9₄):** $\inf(\nu,n\mu)=\sum\min(\nu_x,n\mu_x)\delta_x$; при $n\ge\max p$ це $\nu_1$, а атоми з $\mu_x=0$ дають $\min(\nu_x,0)=0$. ∎ Тест `test_cor1_nu1_is_sup_inf_n`.

**3.** Покажіть, що міра Кантора $\kappa$ на $[0,1]$ не має атомів, але сингулярна відносно $dx$; знайдіть розклад Лебега для $\frac12dx+\frac12\kappa$.

> [!solution]-
> 1. **Без атомів:** функція розподілу (канторова драбина) неперервна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^ex-cantor|канторова множина]]*.
> 2. **Сингулярність:** $\kappa$ зосереджена на $C$, а $|C|=0$ — *означення сингулярності*.
> 3. **Розклад:** $\nu_1=\frac12dx$, $\nu_2=\frac12\kappa$ — *єдиність у наслідку 1*. ∎ Рисунок «розклад Лебега».

**4.** Чому в наслідку 4 потрібна умова $\varphi\le1$? Побудуйте контрприклад.

> [!solution]-
> 1. **Приклад:** $\mu=dx$, $\nu=\frac{dx}{2\sqrt x}$ на $[0,1]$, $\varphi_H=H\chi_{[0,\eta/H]}$ (згладжено).
> 2. **Обчислення:** $\mu(\varphi_H)=\eta$, $\nu(\varphi_H)=H\sqrt{\eta/H}=\sqrt{H\eta}\to\infty$ — *$\int_0^t\frac{dx}{2\sqrt x}=\sqrt t$*.
> 3. **Висновок:** жодне $\eta$ не забезпечує $\nu(\varphi)\le\varepsilon$ для всіх $\varphi\ge0$ з $\mu(\varphi)\le\eta$, хоча $\nu$ має базу $\mu$. Умова $\varphi\le1$ потрібна, щоб оцінка $\int\varphi\|\vec p\|_M\le M\mu(\varphi)$ не «роздувалась». ∎ Тест `test_cor4_footnote_needs_phi_le_one`.

**5.** Доведіть, що для $\vec\mu$-етажної $\vec f$ означення (12) збігається з (13).

> [!solution]-
> 1. **Лінійність:** обидві частини адитивні за $\vec f$ — *$B$ білінійне, інтеграл лінійний* — тож досить $\vec f=\vec f_1\varphi_{X_1}$.
> 2. **Обчислення:** $\int B(\vec p,\vec f_1\varphi_{X_1})\,d\mu_0=B\bigl(\int\varphi_{X_1}\vec p\,d\mu_0,\vec f_1\bigr)=B(\vec\mu(X_1),\vec f_1)$ — *неперервне лінійне $B(\cdot,\vec f_1)$ виноситься з-під інтеграла ([[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49|теорема 48]]); (10)*. ∎

**6.** Покажіть, що теорема 54₄ при $p=2$ — це теорема Ріса для гільбертового простору $L^2$ і що екстремальна функція $f=\bar h$.

> [!solution]-
> 1. **$p=p'=2$:** $\langle u_{\dot h},\dot f\rangle=\int hf\,d\mu=(\bar h|f)$ — скалярний добуток в $L^2$ — *(IV, 4; 58)*.
> 2. **Ріс:** кожна неперервна форма на гільбертовому просторі має вигляд $(g|\cdot)$ — *[[an.02.11 Complete metric spaces#^thm-riesz|теорема Ріса]]*, $L^2$ повний — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-47|теорема 47]]*; беремо $h=\bar g$.
> 3. **Екстремальна:** $|h|^{p'-2}\bar h=\bar h$, $\langle u_h,\bar h\rangle=N_2(h)^2$ — рівність у Коші — Шварці. ∎ Lean: `Atlas.An0405.dual_L2`.

**7.** Доведіть «легку» оцінку $\|u_{\dot h}\|\ge N_{p'}(\dot h)$ для обмеженої $h$ з компактним носієм напряму, без кроків 1–4.

> [!solution]-
> 1. **Тестова функція:** $f=|h|^{p'-2}\bar h$ — обмежена з компактним носієм, тож $f\in\mathscr L^p$ — *$p'>1$*.
> 2. **Обчислення:** $\int hf=\int|h|^{p'}$, $N_p(f)^p=\int|h|^{(p'-1)p}=\int|h|^{p'}$ — *$(p'-1)p=p'$*.
> 3. **Відношення:** $\frac{\int|h|^{p'}}{(\int|h|^{p'})^{1/p}}=(\int|h|^{p'})^{1-1/p}=N_{p'}(h)$. ∎ Це рівно (23); тест `test_thm54_4_isometry_and_norming_function`.

## Задачі

### Задача 1. Точне δ(ε) для щільності 1/(2√x)

Для $\nu=\frac{dx}{2\sqrt x}$ на $[0,1]$ знайдіть за доведенням наслідку 3 $M(\varepsilon)$ і $\delta(\varepsilon)$ і покажіть, що ця оцінка точна.

> [!solution]- Розв'язок
> 1. **Хвіст:** $\int_0^1(g-M)^+dx=\int_0^{1/(4M^2)}\bigl(\frac1{2\sqrt x}-M\bigr)dx=\frac1{2M}-\frac1{4M}=\frac1{4M}$ — *$g\ge M$ ⇔ $x\le\frac1{4M^2}$*.
> 2. **Вибір:** $\frac1{4M}=\frac\varepsilon2$ ⇒ $M=\frac1{2\varepsilon}$, $\delta=\frac\varepsilon{2M}=\varepsilon^2$.
> 3. **Точність:** $g$ спадна, тож серед множин міри $\delta$ найбільшу $\nu$-масу має $[0,\delta]$: $\nu([0,\delta])=\sqrt\delta=\varepsilon$ — *перестановка*. Більше $\delta$ не підходить.
>
> **Відповідь:** $M=1/(2\varepsilon)$, $\delta=\varepsilon^2$, оцінка точна (рисунок «ε–δ»). Тест `test_cor3_eps_delta_sqrt_density`.

### Задача 2. Закон max(U, c) у двох базах

$U$ рівномірна на $[0,1]$, $0<c<1$, $X=\max(U,c)$. Знайдіть розклад Лебега закону $\nu$ відносно $dx$ і щільність $\nu$ відносно $\mu=dx+\delta_c$.

> [!solution]- Розв'язок
> 1. **Закон:** $P(X=c)=P(U\le c)=c$, а на $]c,1]$ $X=U$ має густину 1. Отже, $\nu=c\delta_c+\chi_{]c,1]}dx$.
> 2. **Відносно $dx$:** $\nu_1=\chi_{]c,1]}dx$ — має базу $dx$; $\nu_2=c\delta_c$ — зосереджена на $dx$-нульовій $\{c\}$. За єдиністю (наслідок 1) це розклад Лебега.
> 3. **Відносно $\mu=dx+\delta_c$:** $\mu$-нульові множини — $dx$-нульові без точки $c$, і вони $\nu$-нульові ⇒ $\nu$ має базу $\mu$. Щільність: $p=\chi_{]c,1]}$ поза $c$ і $p(c)=\nu(\{c\})/\mu(\{c\})=c$.
>
> ![[an.04.05-task-max.svg]]
>
> **Відповідь:** відносно $dx$: $\nu_1=\chi_{]c,1]}dx$, $\nu_2=c\delta_c$; відносно $dx+\delta_c$: $p=\chi_{]c,1]}+c\chi_{\{c\}}$, сингулярної частини немає. Тест `test_task2_max_law_two_bases`.

### Задача 3. Відношення правдоподібності двох гауссіан

Знайдіть $\frac{dN(m,1)}{dN(0,1)}$, перевірте теорему 51 для $f=x$, $f=x^2$ і обчисліть $\mathrm{KL}(N(m,1)\|N(0,1))$.

> [!solution]- Розв'язок
> 1. **Щільність:** обидві міри мають базу $dx$ з додатними густинами $\gamma_m,\gamma_0$, тож $\frac{dN(m,1)}{dN(0,1)}=\frac{\gamma_m}{\gamma_0}=e^{mx-m^2/2}$ — *[[#^cor-51|ланцюгове правило]]: $\gamma_m\,dx=\frac{\gamma_m}{\gamma_0}(\gamma_0\,dx)$*.
> 2. **Теорема 51:** $\int x\,dN(m,1)=\int xe^{mx-m^2/2}\gamma_0\,dx=m$, $\int x^2=1+m^2$ — *повне квадратне*.
> 3. **KL:** $\int p\log p\,d\mu=\mathbb E_\nu\log p=\mathbb E_\nu(mX-\frac{m^2}2)=m^2-\frac{m^2}2=\frac{m^2}2$.
>
> ![[an.04.05-task-gauss-rn.svg]]
>
> **Відповідь:** $p=e^{mx-m^2/2}$, $\mathrm{KL}=m^2/2$; середнє $x_ip(x_i)$ по вибірці з $N(0,1)$ оцінює $m$ (вибірка за значущістю). Тест `test_task3_gaussian_likelihood_ratio`.

### Задача 4. Варіація обертової векторної міри

$\vec\nu=\vec p\,dx$, $\vec p=(\cos2\pi kx,\sin2\pi kx)$ на $[0,1]$. Обчисліть $\sum_i\|\vec\nu(I_i)\|$ для розбиття на $n$ рівних відрізків, знайдіть $|\vec\nu|([0,1])$ і $\|\vec\nu\|$.

> [!solution]- Розв'язок
> 1. **Один відрізок:** $\vec\nu(I)$ — комплексно $\int_Ie^{2\pi ikx}dx$, модуль $\frac{|\sin(\pi k/n)|}{\pi k}$ для $|I|=1/n$ — *$|e^{i\alpha}-e^{i\beta}|=2|\sin\frac{\alpha-\beta}2|$*.
> 2. **Сума:** $\sum_i\|\vec\nu(I_i)\|=\frac{n|\sin(\pi k/n)|}{\pi k}\to1$ при $n\to\infty$ ($n=k$ дає 0).
> 3. **Мажоранта:** $|\vec\nu|=\|\vec p\|dx=dx$ — *[[#^proof-52-de|пункт E]]*, $|\vec\nu|([0,1])=1$ — границя сум.
> 4. **Норма функціонала:** $\|\vec\nu\|=\sup_u\int|\langle\vec p,u\rangle|=\int_0^1|\cos2\pi kx|dx=2/\pi$ — строго між $\|\vec\nu([0,1])\|=0$ і $1$.
>
> **Відповідь:** $\frac n{\pi k}|\sin\frac{\pi k}n|\uparrow1=|\vec\nu|([0,1])$; $\|\vec\nu\|=2/\pi$ (рисунок «векторна щільність»). Тести `test_task4_partition_variation`, `test_72_strict_in_dimension_two`.

### Задача 5. Форма $\int x^{-\alpha}f$ на $L^p$

При яких $\alpha\ge0$, $1\le p<\infty$ форма $u(f)=\int_0^1x^{-\alpha}f(x)\,dx$ неперервна на $L^p(]0,1[)$? Знайдіть $\|u\|$.

> [!solution]- Розв'язок
> 1. **Зведення:** $u$ визначена на всьому $L^p$ і неперервна ⇔ $x^{-\alpha}\in L^{p'}$, і тоді $\|u\|=N_{p'}(x^{-\alpha})$ — *[[#^thm-54-4|теорема 54₄]]; «⇒» — з кроку 5–6 доведення: інакше зрізки дають $\|u\|\ge N_{p'}(h_M)\to\infty$*.
> 2. **$p>1$:** $\int_0^1x^{-\alpha p'}dx<\infty$ ⇔ $\alpha p'<1$ ⇔ $\alpha<1-\frac1p$; $\|u\|=(1-\alpha p')^{-1/p'}$.
> 3. **$p=1$:** $p'=\infty$, $x^{-\alpha}\in L^\infty$ ⇔ $\alpha=0$; $\|u\|=1$.
>
> ![[an.04.05-task-power.svg]]
>
> **Відповідь:** неперервна ⇔ $\alpha<1-1/p$; $\|u\|=(1-\alpha p')^{-1/p'}$. Для $\alpha=\frac13$: $p>\frac32$, при $p=2$ $\|u\|=\sqrt3$. Тест `test_task_power_functional`.

### Задача 6. Суміш двох гауссіан і сигмоїда

$\mu=N(0,1)$, $\nu=N(m,1)$. Знайдіть щільності $p=d\mu/d(\mu+\nu)$, $q=d\nu/d(\mu+\nu)$ і перевірте теорему 54₃ для $f(x)=x$.

> [!solution]- Розв'язок
> 1. **Щільності:** $\mu+\nu$ має щільність $\varphi(x)+\varphi(x-m)$ відносно $dx$, тож $p=\frac{\varphi(x)}{\varphi(x)+\varphi(x-m)}=\frac1{1+e^{mx-m^2/2}}$ — *[[#^thm-51|теорема 51]], ланцюгове правило для щільностей*; $q=1-p$.
> 2. **Сенс:** $p(x)=\sigma(-(mx-m^2/2))$ — апостеріорна ймовірність «класу μ» при рівних апріорних; межа рішення $x=m/2$.
> 3. **(16):** $\int x\,d(\mu+\nu)=0+m=m$; а $\int xp\,d(\mu+\nu)=\int x\,d\mu=0$, $\int xq\,d(\mu+\nu)=m$ — *(17), (18)*.
>
> **Відповідь:** $p(x)=1/(1+e^{mx-m^2/2})$ — логістична сигмоїда; $\int x\,d(\mu+\nu)=m$. Тест `test_task_posterior_is_sigmoid`.

### Задача 7. Робота поля як $\int(d\vec\ell|\vec F)$

Обчисліть $\int(d\vec\ell|\vec F)$ для $\vec F=(-y,x)$ по колу радіуса $r$ (проти годинникової стрілки) і $\oint\vec x\wedge d\vec\ell$; поясніть, чому відповіді збігаються.

> [!solution]- Розв'язок
> 1. **Міра:** $d\vec\ell=\vec t\,ds$, база — довжина дуги $ds$, щільність $\vec t=(-\sin s/r,\cos s/r)$ — *[[#^def-ext-vector|означення (13)]]*.
> 2. **Робота:** $(\vec t|\vec F)=r$ на колі, $\int r\,ds=2\pi r\cdot r=2\pi r^2$.
> 3. **Векторний добуток:** $(\vec x\wedge\vec t)_z=x t_y-yt_x=r$, отже $\oint\vec x\wedge d\vec\ell=2\pi r^2e_z$ — *приклад с. 614*. Збіг не випадковий: $(\vec F|\vec t)=(\vec x\wedge\vec t)_z$ для $\vec F=e_z\wedge\vec x$; обидва дорівнюють подвоєній площі (формула Гріна).
>
> **Відповідь:** $2\pi r^2$ в обох випадках (для кардіоїди — $3\pi a^2$, рисунок «x ∧ dℓ»). Тести `test_task_circulation`, `test_example_wedge_integral`.

## Перевірка

- [ ] Звірка: [[#^verify-p590-densities|с. 590–609]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-product-cont|pμ — міра]], [[#^proof-product|pμ для μ ≥ 0]], [[#^proof-52-a|A]], [[#^proof-52-b|B]], [[#^proof-52-c|C]], [[#^proof-52-de|D–E]], [[#^proof-52-fi|F–I]], [[#^proof-lebesgue|наслідок 1]], [[#^proof-vector-lebesgue|наслідок 2]], [[#^proof-eps-delta|наслідок 3]], [[#^proof-continuous-test|наслідок 4]].
- [ ] Прогалини: [[#^gap-thm-51|доведення теореми 51]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–4, задачі 1–4, застосування.
- [ ] Частина 2 — звірка: [[#^verify-p610-duality|с. 610–617]]; доведення: [[#^proof-54-2|54₂]], [[#^proof-cor-54-2|наслідок]], [[#^proof-54-3|54₃]], [[#^proof-54-4-inf|54₄ при p = ∞]], [[#^proof-54-4|54₄ при p < ∞]]; прогалини: [[#^gap-54-4|54₄]]; вправи 5–7, задачі 5–7.

## Відкриті питання

- #q Шварц не доводить теорему 51 і наслідок 4 для довільного банахового $\vec E$. Чи варто дописати повне доведення (9) через напівнеперервні знизу функції, як у нашій схемі `[!gap]`?
- #q Побудова щільності через множини Гана дає $p$ як границю «рівнів». Чи пов'язати її з мартингальним доведенням Радона — Нікодима (щільності на діадичних розбиттях) — воно ближче до чисельних методів?
- #q Негативна частина 54₄ спирається на Гана — Банаха. Чи довести її для $\mu=dx$ явно — через банахову границю, без аксіоми вибору в повній силі (це неможливо: потрібна принаймні теорема про ультрафільтр)?
