---
type: section
node: an.04.03
src: "schwartz-1 с. 489–533"
created: 2026-12-17
tags: [section]
---

# §04.03 Продовження додатної міри. Теорія Лебега

*Extension of a positive measure. Lebesgue theory* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.02 Radon measures on a locally compact space|§04.02]]

Джерело: Шварц, т. 1, с. 489–533. Сторінки: `uv run mathkit section an.04.03 --render`. Параграф довгий (45 с.), тож нотатка написана в трьох частинах. **Частина 1** (с. 489–506): зовнішня й внутрішня міри, псевдовимірні й вимірні множини, теорема 19, неізмірна множина, σ-алгебри і борелівські множини. **Частина 2** (с. 506–519): нуль-множини (теорема 20), канторова множина, «майже всюди» (теорема 21), вимірні функції (теореми 21₂–23), μ-етажні функції (теорема 23₂), борелівські функції. **Частина 3** (с. 520–533): інтеграл етажної функції, верхній інтеграл (теореми 24–26), інтегровні функції й інтеграл Лебега (теореми 27–29), теорема 30 (інтеграл продовжує μ), Ріман ⇒ Лебег (теорема 31), щільність неперервних функцій (теорема 32).

> [!en] In a nutshell
> Schwartz builds Lebesgue theory *from* a Radon measure $\mu\ge0$, a functional on continuous compactly supported functions. Sets come second.
> - The **outer measure of an open set** is $\mu^*(O)=\sup\mu(\varphi)$ over $0\le\varphi\le1$ supported in $O$; the **inner measure of a compact set** is $\mu_*(K)=\inf\mu(\varphi)$ over $\varphi\ge1$ near $K$. For an arbitrary $A$: $\mu^*(A)=\inf_{O\supset A}\mu^*(O)$, $\mu_*(A)=\sup_{K\subset A}\mu_*(K)$.
> - $\mu^*$ is **countably subadditive** (IV, 3; 6); $\mu_*$ is countably **superadditive** on disjoint sets (IV, 3; 7₂). Both proofs use partitions of unity.
> - $A$ is **pseudo-measurable** if $\mu_*(A)=\mu^*(A)=:\mu(A)$, and **measurable** if $A\cap K$ is pseudo-measurable for every compact $K$. The extra condition repairs the defects of sets of infinite measure.
> - **Theorem 19:** measurable sets form a **σ-algebra** containing all open and closed sets, hence all **Borel** sets. $\mu$ is countably additive on it and continuous from below; it is continuous from above only under finiteness ($\{|x|\ge n\}$ is a counterexample).
> - For atomic measures every set is measurable. For $dx$ non-measurable sets exist (**Vitali**, via the axiom of choice), but none can be written down explicitly.
> - **Null sets** (Theorem 20): $\mu^*(A)=0$; countable unions of null sets are null. The Cantor set is a null set of continuum cardinality and carries the *Cantor measure* — neither atomic nor with a density. A property holds **almost everywhere** if it fails on a null set; countably many a.e. properties hold simultaneously a.e. (Theorem 21).
> - A map into a separable metrizable space is **measurable** if preimages of open sets are measurable. Measurability survives a.e. modification, composition with continuous maps and a.e. limits (Theorems 21₂–23). Measurable ⇔ a.e. limit of **step (simple) functions** (Theorem 23₂). Up to a null set every measurable set and function is Borel.
> - **The Lebesgue integral** (pp. 520–533) repeats the Riemann construction of §1 with μ-step functions (constant on measurable sets) instead of step functions. Upper integral of $f\ge0$ via truncations $f_{M,K}=\min(f,M)\mathbf 1_K$; Markov's inequality gives "finite integral ⇒ finite a.e." (Theorem 26). Integrable = approximable by step functions in the upper-integral norm; the integral is absolute (Theorem 29), extends $\mu$ on $\mathcal C(X)$ (Theorem 30), extends the Riemann integral (Theorem 31), and continuous compactly supported functions are dense (Theorem 32).

## Навіщо цей розділ

У §04.02 міра була функціоналом: $\mu(\varphi)$ визначена лише для неперервних $\varphi$ з компактним носієм. Для фізики й ймовірності цього мало: хочеться знати масу *множини*, ймовірність *події*, інтеграл від *розривної* функції — індикатора, сходинки, межі послідовності. Теорія Лебега розширює $\mu$ з неперервних функцій на величезний клас функцій і множин. При цьому зберігаються лінійність і, головне, граничні переходи, яких бракувало інтегралу Рімана.

Шварц іде нестандартним шляхом. Звичайна теорія (Каратеодорі, Халмош, Рудін) починає з міри на σ-алгебрі множин, а функціонал отримує як інтеграл. У Шварца навпаки: міра Радона — первинна, а міру множин **видобуто** з неї двома апроксимаціями. Відкриту множину наближаємо неперервними функціями *зсередини* (sup), компакт — *ззовні* (inf). Обидва рухи — точно ті, що роблять із густиною в чисельному інтегруванні: «ледь менше за індикатор» і «ледь більше за індикатор». Множина вимірна, коли верхня й нижня апроксимації сходяться — це ідея Дарбу, перенесена з функцій на множини.

Що варто винести з частини 1:
1. $\mu^*(O)$ — sup, $\mu_*(K)$ — inf; для $\delta_a$ відкрита множина не бачить атом на межі, а компакт бачить.
2. $\mu^*$ зліченно підадитивна — доведення через розбиття одиниці.
3. Псевдовимірність — «затискання» $K\subset A\subset O$ з малим $\mu(O-K)$; вимірність — те саме локально, на кожному компакті.
4. Теорема 19: σ-алгебра, адитивність, неперервність знизу; неперервність зверху — лише для скінченних мір.
5. Неізмірні множини існують лише завдяки аксіомі вибору.

## Розбір

### Домовленість і кінець §2 (с. 489–490)

На с. 489 Шварц завершує §2: векторна міра зі значеннями в нескінченновимірному банаховому просторі може не мати абсолютної мажоранти. Це розібрано в [[an.04.02 Radon measures on a locally compact space#^gap-total-variation|§04.02, частина 4]]. Для комплексної міри $|\mu|$ — найменша абсолютна мажоранта, і $\|\mu\|=\||\mu|\|$.

> [!def] Простір з мірою · с. 490 · *Space with a measure*
> Раз і назавжди $X$ — **локально компактний і зліченний на нескінченності** простір (об'єднання зліченної кількості компактів), і на ньому задано міру Радона $\mu\ge0$. Таку пару називають **простором з мірою**.
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локально компактний простір]] · [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона]] · [[an.04.02 Radon measures on a locally compact space#^def-positive|додатна міра]]

^def-measure-space

> [!gap] Навіщо зліченність на нескінченності і $\mu\ge0$
> Шварц каже, що зліченність потрібна «лише для кількох фундаментальних теорем». У частині 1 вона працює в одному місці: вимірна множина $A=\bigcup(A\cap K_n)$ — зліченне об'єднання псевдовимірних. Без неї вимірність не тягне псевдовимірність, і загальна теорія (Бурбакі) вимагає «локально вимірних» множин. Знак $\mu\ge0$ суттєвий скрізь: sup і inf по $0\le\varphi\le1$ мають сенс лише для монотонного функціонала. Комплексні міри обробляють через $|\mu|$.

^gap-assumptions

### Зовнішня міра відкритої множини (с. 490–492)

> [!def] Зовнішня міра відкритої множини · с. 490 · *Outer measure of an open set*
> $$\mu^*(O)=\|\mu\|_O=\sup\{\mu(\varphi):\ \varphi\in\mathscr C(X),\ \operatorname{supp}\varphi\subset O,\ 0\le\varphi\le1\}\in[0,+\infty].$$
> Очевидно: $O_1\subset O_2\Rightarrow\mu^*(O_1)\le\mu^*(O_2)$; $\mu^*(\varnothing)=0$; $\mu^*(X)=\|\mu\|$.
>
> *Спирається на:* [[#^def-measure-space|простір з мірою]] · [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates|норма додатної міри — sup по 0 ≤ φ ≤ 1]]

^def-outer-open

> [!thm] Властивості 1°, 2° · с. 491 · *Continuity from below; countable subadditivity*
> 1°. Для зростаючої послідовності відкритих $O_n$:
> $$\mu^*\Bigl(\bigcup_nO_n\Bigr)=\lim_{n\to\infty}\mu^*(O_n).\tag{IV, 3; 1}$$
> 2°. Для будь-яких відкритих $O_n$:
> $$\mu^*\Bigl(\bigcup_nO_n\Bigr)\le\sum_{n=0}^\infty\mu^*(O_n).\tag{IV, 3; 2}$$
>
> *Спирається на:* [[#^def-outer-open|μ*(O)]] · [[an.04.02 Radon measures on a locally compact space#^thm-partition|теорема 11 (розбиття одиниці)]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]]

^thm-open-props

> [!proof]- Доведення (с. 491)
> **1°.** Нехай $O=\bigcup O_n$.
> 1. **$\mu^*(O)\ge\mu^*(O_n)$** — *монотонність: $O_n\subset O$*. Отже, $\lim\mu^*(O_n)\le\mu^*(O)$; ліміт існує, бо послідовність зростає.
> 2. **Беремо $M<\mu^*(O)$ і свідка** $\varphi$ з $\operatorname{supp}\varphi=K\subset O$, $0\le\varphi\le1$, $\mu(\varphi)\ge M$ — *означення sup*.
> 3. **$K\subset O_n$ для деякого $n$.** $O_n$ — відкрите покриття компакта $K$, тож скінченна кількість їх покриває $K$. Вони зростають, отже, досить найбільшого — *[[an.02.07 Compact spaces. Elementary properties#^def-compact|Борель — Лебег]]*.
> 4. **Тоді $\varphi$ допустима для $\mu^*(O_n)$**: $M\le\mu(\varphi)\le\mu^*(O_n)$ — *означення*. $M$ довільне, тож $\lim\mu^*(O_n)\ge\mu^*(O)$.
>
> **2°.**
> 1. **Свідок** $\varphi$, $0\le\varphi\le1$, з носієм $K\subset\bigcup O_n$.
> 2. **Скінченне підпокриття** $(O_i)_{i\in I}$ компакта $K$ — *компактність*.
> 3. **Розбиття одиниці** $(\alpha_i)_{i\in I}$ на $K$, підпорядковане $(O_i)$: $\sum\alpha_i=1$ на $K$, $\operatorname{supp}\alpha_i\subset O_i$ — *[[an.04.02 Radon measures on a locally compact space#^thm-partition|теорема 11]]*.
> 4. **Кожен шматок $\alpha_i\varphi$ допустимий для $\mu^*(O_i)$**: $\alpha_i\varphi\in\mathscr C(X)$, $0\le\alpha_i\varphi\le1$, носій в $O_i$. Тому
> $$\mu(\varphi)=\sum_{i\in I}\mu(\alpha_i\varphi)\le\sum_{i\in I}\mu^*(O_i)\le\sum_{n=0}^\infty\mu^*(O_n).\tag{IV, 3; 3}$$
> *Перша рівність — лінійність $\mu$ і $\varphi=\sum\alpha_i\varphi$; остання — бо $\mu^*\ge0$.*
> 5. **sup по $\varphi$** дає (IV, 3; 2). ∎

^proof-open-props

![[an.04.03-subadditivity.webp]]

> [!example] Приклади 1°–4° · с. 492 · *Computing μ\*(O)*
> 1°. Атомарна міра $\mu=\sum c_\nu\delta_{(a_\nu)}$, $c_\nu\ge0$:
> $$\mu^*(O)=\|\mu\|_O=\sum_{a_\nu\in O}c_\nu\le+\infty.\tag{IV, 3; 4}$$
> 2°. $X=\mathbb R$, $\mu=p\,dx$, $p\ge0$ локально інтегровна за Ріманом, $O=\,]a,b[$ обмежений:
> $$\mu^*(]a,b[)=\int_{[a,b]}p(x)\,dx.\tag{IV, 3; 5}$$
> 3°. $\mu$ дорівнює нулю на $O$ ⇔ $\mu^*(O)=0$. Доповнення носія — найбільша така множина.
> 4°. Якщо $\bar O$ компактне, то $\mu^*(O)<\infty$.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^thm-summary|теорема 15]] · [[an.04.02 Radon measures on a locally compact space#^def-zero-on-open|міра, нульова на відкритій множині]] · [[an.04.02 Radon measures on a locally compact space#^cor-urysohn|наслідок 1 теореми 11]]

^ex-open

> [!proof]- Доведення 2° і 4°
> **2°.**
> 1. **$\le$**: для $0\le\varphi\le1$ з носієм у $]a,b[$: $\mu(\varphi)=\int p\varphi\le\int_a^bp$ — *$p\ge0$, $\varphi\le1$*.
> 2. **$\ge$**: оберемо $a<a'<b'<b$ так, щоб $\int_{[a,a']}p+\int_{[b',b]}p\le((a'-a)+(b-b'))\sup_{[a,b]}|p|\le\varepsilon$ — *$p$ інтегровна за Ріманом, отже обмежена на $[a,b]$*.
> 3. **Свідок**: $\varphi=1$ на $[a',b']$, $0$ поза $]a'',b''[$, де $a''=\frac{a+a'}2$, $b''=\frac{b+b'}2$, афінна між ними. Тоді $\mu(\varphi)\ge\int_{[a',b']}p\ge\int_{[a,b]}p-\varepsilon$ — *$\varphi\ge\mathbf 1_{[a',b']}$*.
>
> **4°.** Візьмемо $\theta\in\mathscr C(X)$, $\theta\ge0$, $\theta=1$ на $\bar O$ — *[[an.04.02 Radon measures on a locally compact space#^cor-urysohn|наслідок 1 теореми 11]]*. Кожна допустима $\varphi$ задовольняє $\varphi\le\theta$, тож $\mu(\varphi)\le\mu(\theta)$ — *додатність $\mu$*. ∎

^proof-ex-open

### Внутрішня міра компакта (с. 492–494)

> [!def] Внутрішня міра компакта · с. 492 · *Inner measure of a compact set*
> $$\mu_*(K)=\inf\{\mu(\varphi):\ \varphi\in\mathscr C(X),\ \varphi\ge0,\ \varphi\ge1\text{ в деякому околі }K\}.$$
> Вона завжди скінченна, бо такі $\varphi$ існують — *[[an.04.02 Radon measures on a locally compact space#^cor-urysohn|наслідок 1 теореми 11]]*. Якщо $K\subset O$ ($O$ відкрита), то $\mu_*(K)\le\mu^*(O)$.
>
> *Спирається на:* [[#^def-outer-open|μ*(O)]] · [[an.04.02 Radon measures on a locally compact space#^cor-urysohn|функція Урисона]]

^def-inner-compact

> [!proof]- Доведення $\mu_*(K)\le\mu^*(O)$ (с. 493)
> Беремо $\varphi\in\mathscr C(X)$, $0\le\varphi\le1$, $\varphi=1$ в околі $K$, $\operatorname{supp}\varphi\subset O$ — *наслідок 1 теореми 11*. Ця $\varphi$ допустима і для inf у $\mu_*(K)$, і для sup у $\mu^*(O)$: $\mu_*(K)\le\mu(\varphi)\le\mu^*(O)$. ∎

^proof-inner-le-outer

> [!example] Приклади · с. 493–494 · *Computing μ\*(K)*
> 1°. Атомарна міра: $\mu_*(K)=\sum_{a_\nu\in K}c_\nu$. $\quad$(IV, 3; 5₂)
> 2°. $\mu=p\,dx$, $K=[a,b]$: $\mu_*([a,b])=\int_{[a,b]}p(x)\,dx$. $\quad$(IV, 3; 5₄)
>
> *Спирається на:* [[#^def-inner-compact|μ_*(K)]] · [[#^ex-open|приклади для μ*(O)]]

^ex-compact

> [!proof]- Доведення 1° (с. 493)
> 1. **$\ge$**: для $\varphi\ge0$, $\varphi\ge1$ біля $K$: $\sum c_\nu\varphi(a_\nu)\ge\sum_{a_\nu\in K}c_\nu$ — *відкидаємо доданки поза $K$, $\varphi\ge0$*.
> 2. **Хвіст малий.** Візьмемо окіл $O\supset K$ з компактним замиканням, тоді $\sum_{a_\nu\in O}c_\nu<\infty$ — *4°*. Отже, є скінченна $J$ з $\sum_{\nu\notin J,\,a_\nu\in O}c_\nu\le\varepsilon$.
> 3. **Викидаємо скінченну кількість атомів поза $K$**: $O'=O\setminus\{a_\nu:\nu\in J,\,a_\nu\notin K\}$ — відкрита (вилучили скінченну замкнену множину) і містить $K$. Тоді
> $$\mu_*(K)\le\mu^*(O')=\sum_{a_\nu\in O'}c_\nu\le\sum_{a_\nu\in K}c_\nu+\varepsilon.\tag{IV, 3; 5₃}$$
> *Перша нерівність — [[#^def-inner-compact|μ_*(K) ≤ μ*(O)]]; друга — у $O'$ поза $K$ лишилися атоми лише з $\nu\notin J$.* ∎

^proof-ex-compact

![[an.04.03-outer-inner.svg]]

Рисунок показує головну асиметрію. Для $\mu=\delta_0$ маємо $\mu^*(]0,1[)=0$, а $\mu_*([0,1])=1$. Свідки для $\mu^*$ підходять до межі, але не торкаються її; свідки для $\mu_*$ мусять накрити межу. Тому для $dx$ (атомів немає) обидва числа рівні $\int p$, а для атомарної частини — ні. Звідси й потреба в двох числах для довільної множини.

> [!verify] с. 489–494: кінець §2, означення μ*(O), 1°–2°, приклади, μ_*(K)
> Звірте: приклад векторної міри без абсолютної мажоранти ($\vec E=\mathscr C(X)$, $n\le\lambda(1)$) і зауваження про $|\vec\mu|$; домовленість «локально компактний, зліченний на нескінченності, $\mu\ge0$» і виноски; означення $\mu^*(O)=\|\mu\|_O$; (IV, 3; 1)–(IV, 3; 3) з доведеннями; (IV, 3; 4), (IV, 3; 5) (точки $a''=(a+a')/2$, $b''=(b+b')/2$), 3°–4°; означення $\mu_*(K)$; (IV, 3; 5₂)–(IV, 3; 5₄).

^verify-p489-open

### Зовнішня і внутрішня міри довільної множини (с. 494–496)

> [!def] Зовнішня і внутрішня міри · с. 494 · *Outer and inner measure*
> $$\mu^*(A)=\inf_{O\supset A,\ O\text{ відкр.}}\mu^*(O),\qquad\mu_*(A)=\sup_{K\subset A,\ K\text{ компакт}}\mu_*(K).$$
> Маємо $\mu_*(A)\le\mu^*(A)$, і обидві монотонні: $A\subset B\Rightarrow\mu^*(A)\le\mu^*(B)$, $\mu_*(A)\le\mu_*(B)$.
>
> *Спирається на:* [[#^def-outer-open|μ*(O)]] · [[#^def-inner-compact|μ_*(K)]]

^def-outer-inner

> [!thm] Зліченна під- і нададитивність · с. 494–496 · *Countable sub- and superadditivity*
> Для $A=\bigcup_nA_n$ (скінченне чи зліченне об'єднання):
> $$\mu^*(A)\le\sum_{n\ge0}\mu^*(A_n).\tag{IV, 3; 6}$$
> Якщо $A_n$ попарно не перетинаються:
> $$\mu_*(A)\ge\sum_{n\ge0}\mu_*(A_n).\tag{IV, 3; 7_2}$$
>
> *Спирається на:* [[#^def-outer-inner|μ*, μ_*]] · [[#^thm-open-props|(IV, 3; 2)]] · [[an.04.02 Radon measures on a locally compact space#^cor-separation|наслідок 6 теореми 11]]

^thm-sub-super

> [!proof]- Доведення (с. 494–496)
> **(IV, 3; 6).** Якщо якась $\mu^*(A_n)=+\infty$, доводити нічого. Інакше:
> 1. **Відкриті надмножини з запасом:** $O_n\supset A_n$, $\mu^*(O_n)\le\mu^*(A_n)+\varepsilon/2^{n+1}$ — *означення inf*.
> 2. **$O=\bigcup O_n\supset A$:**
> $$\mu^*(A)\le\mu^*(O)\le\sum_n\mu^*(O_n)\le\sum_n\mu^*(A_n)+\varepsilon.\tag{IV, 3; 6_2}$$
> *Перша — означення $\mu^*(A)$; друга — [[#^thm-open-props|(IV, 3; 2)]]; третя — $\sum\varepsilon/2^{n+1}=\varepsilon$.*
>
> **(IV, 3; 7₂).** Вважаємо всі $\mu_*(A_n)$ скінченними — інакше очевидно.
> 1. **Компакти з запасом:** $K_n\subset A_n$, $\mu_*(K_n)\ge\mu_*(A_n)-\varepsilon/2^{n+2}$ — *означення sup*.
> 2. **Розділяємо $K_0,\dots,K_N$.** Вони попарно не перетинаються (бо $A_n$ не перетинаються), тож існують попарно неперетинні відкриті $\mathscr U_i\supset K_i$ — *[[an.04.02 Radon measures on a locally compact space#^cor-separation|наслідок 6 теореми 11]]*. У кожному будуємо $\alpha_i$: $0\le\alpha_i\le1$, $\alpha_i=1$ біля $K_i$, носій в $\mathscr U_i$ — *наслідок 1*. Носії $\alpha_i$ попарно не перетинаються.
> 3. **Свідок для $K_0\cup\dots\cup K_N$:** $\varphi\ge0$, $\varphi=1$ біля об'єднання, $\mu(\varphi)\le\mu_*(\bigcup K_n)+\varepsilon/2$ — *означення inf*.
> 4. **Кожен $\alpha_n\varphi$ — допустима для $\mu_*(K_n)$**: $\alpha_n\varphi\ge0$ і $=1$ біля $K_n$. Тому $\mu(\alpha_n\varphi)\ge\mu_*(K_n)$.
> 5. **$\varphi\ge\sum\alpha_n\varphi$** — *носії $\alpha_n$ не перетинаються, $0\le\alpha_n\le1$*. Звідси $\mu(\varphi)\ge\sum\mu(\alpha_n\varphi)\ge\sum\mu_*(K_n)$, тобто $\mu_*(\bigcup_0^NK_n)\ge\sum_0^N\mu_*(K_n)-\varepsilon/2$.
> 6. **Збираємо:**
> $$\mu_*(A)\ge\mu_*\Bigl(\bigcup_0^NA_n\Bigr)\ge\mu_*\Bigl(\bigcup_0^NK_n\Bigr)\ge\sum_0^N\mu_*(K_n)-\frac\varepsilon2\ge\sum_0^N\mu_*(A_n)-\varepsilon.\tag{IV, 3; 7}$$
> *Монотонність $\mu_*$ двічі, крок 5, крок 1.* $\varepsilon$ і $N$ довільні. ∎

^proof-sub-super

Зверніть увагу на симетрію доведень. Зовнішня міра «розрізає» функцію-свідка розбиттям одиниці, а внутрішня — «склеює» свідків з неперетинними носіями. Для зовнішньої міри рівності на неперетинних множинах загалом немає: вона буде лише для вимірних. Рівність є також для множин із попарно неперетинними *замиканнями*. Шварц доводить це вже після теореми 19: досить розділити $\bar A_0,\dots,\bar A_N$ відкритими множинами $O_n$, і тоді для будь-якої відкритої $O\supset A$ маємо $\mu(O)\ge\sum\mu(O\cap O_n)\ge\sum\mu^*(A_n)$.

> [!verify] с. 494–496: означення μ*(A), μ_*(A), (IV, 3; 6)–(IV, 3; 7₂)
> Звірте: означення через inf по відкритих і sup по компактах; (IV, 3; 6), (IV, 3; 6₂) з $\varepsilon/2^{n+1}$; зауваження про рівність для неперетинних замикань; (IV, 3; 7) з $\varepsilon/2^{n+2}$ і кроком $\mu_*(\bigcup K_n)\ge\sum\mu_*(K_n)-\varepsilon/2$; (IV, 3; 7₂).

^verify-p494-sets

### Псевдовимірні множини (с. 496–500)

> [!def] Псевдовимірна множина; міра множини · с. 496 · *Pseudo-measurable set*
> $A\subset X$ **псевдовимірна**, якщо $\mu_*(A)=\mu^*(A)$ (скінченні чи ні). Спільне значення — **міра** $\mu(A)$.
>
> *Спирається на:* [[#^def-outer-inner|μ*, μ_*]]

^def-pseudo

Шварц сам пояснює дивну назву: це означення «занадто широке». Вимірними хочемо назвати ті множини, на яких міра адитивна, а псевдовимірні множини нескінченної міри цю адитивність порушують (див. 4° і 7° нижче).

> [!thm] Властивості 1°–8° · с. 496–500 · *Properties of pseudo-measurable sets*
> 1°. Відкриті множини псевдовимірні. 2°. Компакти псевдовимірні.
> 3°. Скінченне чи зліченне об'єднання попарно неперетинних псевдовимірних $A_n$ псевдовимірне, і
> $$\mu(A)=\sum_{n\ge0}\mu(A_n).\tag{IV, 3; 7_3}$$
> 4°. Для неперетинних $C,D$:
> $$\mu^*(C\cup D)\ge\mu_*(C)+\mu^*(D),\qquad\mu_*(C\cup D)\le\mu_*(C)+\mu^*(D).\tag{IV, 3; 7_5, 7_8}$$
> Якщо $C$ псевдовимірна, то
> $$\mu^*(C\cup D)=\mu(C)+\mu^*(D),\qquad\mu_*(C\cup D)=\mu(C)+\mu_*(D).\tag{IV, 3; 7_6, 7_9}$$
> Тому якщо $A\supset B$ псевдовимірні і $\mu(B)<\infty$, то $A-B$ псевдовимірна і $\mu(A-B)=\mu(A)-\mu(B)$.
> 5°. Скінченне об'єднання псевдовимірних (не обов'язково неперетинних) псевдовимірне.
> 6°. Зліченне об'єднання псевдовимірних псевдовимірне; для зростаючих $B_n$ маємо $\mu(\bigcup B_n)=\lim\mu(B_n)$.
> 7°. Скінченний перетин псевдовимірних **скінченної міри** псевдовимірний.
> 8°. Зліченний перетин псевдовимірних скінченної міри псевдовимірний; для спадних $B_n$ скінченної міри $\mu(\bigcap B_n)=\lim\mu(B_n)$.
>
> *Спирається на:* [[#^def-pseudo|псевдовимірність]] · [[#^thm-sub-super|(IV, 3; 6), (IV, 3; 7₂)]] · [[#^def-inner-compact|μ_*(K) ≤ μ*(O)]]

^thm-pseudo

> [!proof]- Доведення 1°–4° (с. 496–498)
> **1°.** Нехай $M<\mu^*(O)$ і $\varphi$ — свідок: $0\le\varphi\le1$, носій $K\subset O$, $\mu(\varphi)\ge M$.
> 1. **Будь-яка $\psi\ge0$, $\psi\ge1$ біля $K$, мажорує $\varphi$**, тож $\mu(\psi)\ge\mu(\varphi)\ge M$ — *додатність*. Отже, $\mu_*(K)\ge M$.
> 2. **$\mu_*(O)=\sup_{K\subset O}\mu_*(K)\ge M$**; $M$ довільне, тож $\mu_*(O)\ge\mu^*(O)$. Обернена нерівність завжди. 
>
> **2°.**
> 1. **Свідок inf:** $\varphi\ge0$, $\varphi\ge1$ біля $K$, $\mu(\varphi)\le\mu_*(K)+\varepsilon$. Нехай $O\supset K$ — відкрита множина, де $\varphi\ge1$.
> 2. **Кожна допустима для $\mu^*(O)$ $\psi$ ($0\le\psi\le1$, носій в $O$) задовольняє $\psi\le\varphi$**, тож $\mu^*(O)\le\mu(\varphi)\le\mu_*(K)+\varepsilon$.
> 3. **$\mu^*(K)=\inf_{O\supset K}\mu^*(O)\le\mu_*(K)$**. ∎ (2°)
>
> **3°.** $\mu^*(A)\le\sum\mu^*(A_n)=\sum\mu(A_n)=\sum\mu_*(A_n)\le\mu_*(A)$ — *[[#^thm-sub-super|(IV, 3; 6) і (IV, 3; 7₂)]]*; а $\mu_*\le\mu^*$ завжди.
>
> **4°**, (IV, 3; 7₅). Нехай $O\supset C\cup D$ відкрита, $K\subset C$ — компакт.
> 1. **$O-K$ відкрита й містить $D$** — *$K$ замкнений, $K\cap D=\varnothing$*. Тому $\mu(O-K)\ge\mu^*(D)$.
> 2. **$O=K\sqcup(O-K)$ — неперетинні псевдовимірні** (2° і 1°), тож за 3° $\mu(O)=\mu(K)+\mu(O-K)\ge\mu(K)+\mu^*(D)$.
> 3. **sup по $K$, потім inf по $O$** дає (IV, 3; 7₅). Разом із (IV, 3; 6) для псевдовимірної $C$ маємо рівність (IV, 3; 7₆).
>
> (IV, 3; 7₈). Нехай $K\subset C\cup D$ — компакт, $O\supset D$ — відкрита.
> 1. **$K\cap\complement O\subset C$ — компакт**, тож $\mu(K\cap\complement O)\le\mu_*(C)$.
> 2. **$K\cup O=O\sqcup(K\cap\complement O)$** — неперетинні псевдовимірні, тож $\mu(K)\le\mu(K\cup O)=\mu(O)+\mu(K\cap\complement O)\le\mu(O)+\mu_*(C)$ — *монотонність і 3°*.
> 3. **sup по $K$, inf по $O$** дає (IV, 3; 7₈); разом із (IV, 3; 7₇) $\mu_*(C\cup D)\ge\mu_*(C)+\mu_*(D)$ — рівність (IV, 3; 7₉).
>
> **Різниця.** Для $C$, $C\cup D$ псевдовимірних і $\mu(C)<\infty$: $\mu^*(D)=\mu(C\cup D)-\mu(C)=\mu_*(D)$ — *(IV, 3; 7₆), (IV, 3; 7₉), віднімання скінченного числа*. Покладіть $A=C\cup D$, $B=C$. ∎

^proof-pseudo-1-4

> [!proof]- Доведення 5°–8° (с. 498–500)
> **5°.** Вважаємо всі $\mu(A_n)$ скінченними (інакше $\mu(A)=+\infty=\mu_*(A)$ тривіально).
> 1. **Затискання кожного:** $K_n\subset A_n\subset O_n$, $\mu(O_n)-\mu(K_n)\le\varepsilon/(N+1)$ — *означення $\mu^*$, $\mu_*$, псевдовимірність*.
> 2. **$O=\bigcup O_n\supset A\supset K=\bigcup K_n$**, $K$ — компакт.
> 3. **Зазор:** $O-K\subset\bigcup(O_n-K_n)$, тож
> $$\mu^*(A)-\mu_*(A)\le\mu(O)-\mu(K)=\mu(O-K)\le\sum_0^N\mu(O_n-K_n)=\sum_0^N(\mu(O_n)-\mu(K_n))\le\varepsilon.$$
> *Рівність $\mu(O)-\mu(K)=\mu(O-K)$ — 4°, бо $\mu(K)<\infty$; нерівність — (IV, 3; 6) для відкритих $O_n-K_n$; далі знову 4°.*
>
> **6°.** $B_n=A_0\cup\dots\cup A_n$ псевдовимірні (5°). Якщо всі $\mu(B_n)<\infty$, то $C_n=B_n-B_{n-1}$ псевдовимірні (4°), і $A=B_0\sqcup C_1\sqcup C_2\sqcup\dots$ — неперетинне об'єднання (3°). Тоді $\mu(A)=\mu(B_0)+\sum\mu(C_n)=\lim\mu(B_n)$, бо $\mu(C_n)=\mu(B_n)-\mu(B_{n-1})$. Якщо якась $\mu(B_n)=\infty$ — тривіально.
>
> **7°.** Як у 5°, але $O=\bigcap O_n$, $K=\bigcap K_n$: тоді $O-K\subset\bigcup(O_n-K_n)$ і та сама оцінка. Скінченність потрібна в кроці 1.
>
> **8°.** $B_n=A_0\cap\dots\cap A_n$ псевдовимірні (7°), спадні, $\bigcap B_n=A$. Множини $B_0-B_n$ зростають до $B_0-A$, тож за 6° $B_0-A$ псевдовимірна і $\mu(B_0-A)=\lim\mu(B_0-B_n)$. За 4° $A=B_0-(B_0-A)$ псевдовимірна, і $\mu(A)=\lim\mu(B_n)$. ∎

^proof-pseudo-5-8

![[an.04.03-squeeze.svg]]

> [!gap] Де псевдовимірність ламається
> Контрприклади Шварца використовують неізмірну $D\subset[a,b]$ (с. 503). (а) $C=\complement[a,b]$ відкрита, $\mu(C)=+\infty$. $C\cup D\supset C$ має $\mu_*(C\cup D)\ge\mu(C)=+\infty$, тож псевдовимірна. Але $D=(C\cup D)-C$ — ні: формула 4° потребує $\mu(B)<\infty$. (б) $A=[a,b]$ і $B=D\cup\complement[a,b]$ обидві псевдовимірні, а $A\cap B=D$ — ні: 7° потребує скінченності. Обидва дефекти — одне явище: на множині нескінченної міри $\mu^*=\mu_*=+\infty$ «не помічають» локальної поганості.

^gap-pseudo-defects

> [!verify] с. 496–500: псевдовимірність, 1°–8°
> Звірте: означення й пояснення назви; 1°, 2° з доведеннями; (IV, 3; 7₃)–(IV, 3; 7₉); формулювання для $A-B$ і $\complement B$; 5° з $\varepsilon/[2(N+1)]$ (у нас $\varepsilon/(N+1)$ для зазору — те саме); 6°; 7° з контрприкладом $A=[a,b]$, $B=D\cup\complement[a,b]$; 8°.

^verify-p496-pseudo

### Вимірні множини. Теорема 19 (с. 500–502)

> [!def] Вимірна множина · с. 500 · *Measurable set*
> $A$ **вимірна**, якщо для кожного компакта $K$ множина $A\cap K$ псевдовимірна (тоді вона має скінченну міру).
>
> *Спирається на:* [[#^def-pseudo|псевдовимірність]] · [[#^def-measure-space|X зліченний на нескінченності]]

^def-measurable

Вимірна ⇒ псевдовимірна: $X=\bigcup K_n$, тож $A=\bigcup(A\cap K_n)$ — зліченне об'єднання псевдовимірних (6°). Псевдовимірна скінченної міри ⇒ вимірна: $A\cap K$ — перетин двох псевдовимірних скінченної міри (7°). Псевдовимірна нескінченної міри — не обов'язково: $D\cup\complement[a,b]$.

> [!thm] Теорема 19 · с. 501–502 · *σ-algebra of measurable sets*
> 1°. Усі відкриті й замкнені множини вимірні.
> 2°. Якщо $A\supset B$ вимірні, то $A-B$ вимірна, і $\mu(A-B)=\mu(A)-\mu(B)$, якщо $\mu(A)$, $\mu(B)$ не обидві $+\infty$. Зокрема, $\complement A$ вимірна.
> 3°. Скінченне чи зліченне об'єднання вимірних вимірне, і
> $$\mu\Bigl(\bigcup_nA_n\Bigr)\le\sum_n\mu(A_n),\tag{IV, 3; 8}$$
> з рівністю для попарно неперетинних $A_n$. 3₂°. Скінченний чи зліченний перетин вимірних вимірний.
> 4°. Для зростаючих вимірних $A_n$: $\bigcup A_n$ вимірна і
> $$\mu\Bigl(\bigcup_nA_n\Bigr)=\lim_{n\to\infty}\mu(A_n).\tag{IV, 3; 9}$$
> 5°. Для спадних вимірних $A_n$: $\bigcap A_n$ вимірна. Якщо всі $\mu(A_n)<\infty$, то $\mu(\bigcap A_n)=\lim\mu(A_n)$. Без скінченності це хибно.
>
> *Спирається на:* [[#^thm-pseudo|властивості 1°–8°]] · [[#^def-measurable|вимірність]]

^thm-19

> [!proof]- Доведення (с. 500–501, зібране)
> 1. **Відкриті й замкнені.** Для замкненої $F$ і компакта $K$ множина $F\cap K$ — компакт, псевдовимірна (2°). Відкрита $O=\complement F$: $O\cap K=K-(F\cap K)$ — різниця псевдовимірних скінченної міри (4°). — *Шварц виводить другу частину через доповнення, після п. 2.*
> 2. **Різниця:** $(A-B)\cap K=(A\cap K)-(B\cap K)$ — різниця псевдовимірних скінченної міри, отже псевдовимірна (4°). Оскільки $A\supset B$, умова «$\mu(A)$, $\mu(B)$ не обидві $+\infty$» рівносильна $\mu(B)<\infty$. Тоді $\mu(A)=\mu(A-B)+\mu(B)$ — *3° для неперетинних $A-B$ і $B$* — і віднімаємо скінченне $\mu(B)$.
> 3. **Об'єднання й перетин:** $(\bigcup A_n)\cap K=\bigcup(A_n\cap K)$ — 6°; $(\bigcap A_n)\cap K=\bigcap(A_n\cap K)$ — 8° (усі скінченної міри). Нерівність (IV, 3; 8) — це (IV, 3; 6), рівність — (IV, 3; 7₃).
> 4. **4°** — 6° для псевдовимірних. **5°** — 8°.
> 5. **Контрприклад до 5°:** $B_n=\{|x|\ge n\}$ для $dx$: спадні, $\mu(B_n)=+\infty$, $\bigcap B_n=\varnothing$. ∎

^proof-19

![[an.04.03-continuity.svg]]

> [!thm] Зауваження 1 · с. 502 · *Outer measure is inner regular on compacts*
> Для будь-якої $A\subset X$: $\mu^*(A)=\sup_K\mu^*(A\cap K)$ по компактах $K$. (Загальніше, для зростаючих довільних $A_n$ $\mu^*(\bigcup A_n)=\lim\mu^*(A_n)$ — наслідок 0 теореми 36, пізніше.)
>
> *Спирається на:* [[#^thm-19|теорема 19, 5°]] · [[#^thm-sub-super|(IV, 3; 6)]]

^rem-sup-compact

> [!proof]- Доведення (с. 502)
> Нехай $X=\bigcup K_n$, $K_n$ зростають.
>
> **Випадок $\mu^*(A)<\infty$.**
> 1. **Відкрита $O\supset A$ зі скінченною мірою** — *означення inf*.
> 2. **$O\cap\complement K_n$ — спадні вимірні скінченної міри з порожнім перетином**, тож $\mu(O\cap\complement K_n)\to0$ — *теорема 19, 5°*.
> 3. **$\mu^*(A\cap\complement K_n)\to0$** — *монотонність*.
> 4. **$\mu^*(A)\le\mu^*(A\cap K_n)+\mu^*(A\cap\complement K_n)$** — *(IV, 3; 6)*; отже, $\mu^*(A\cap K_n)\to\mu^*(A)$.
>
> **Випадок $\mu^*(A)=+\infty$** (для простоти $X$ метризовний із компактними замкненими кулями).
> 1. **Кільця:** $A_n=A\cap\{n\le d(x,a)\le n+1\}$, $B_0=A_0\cup A_2\cup\dots$, $B_1=A_1\cup A_3\cup\dots$. $A=B_0\cup B_1$, тож одна з них, скажімо $B_0$, має $\mu^*=+\infty$ — *(IV, 3; 6)*.
> 2. **Парні кільця мають попарно неперетинні замикання** (відстань між ними $\ge1$), тож $+\infty=\mu^*(B_0)=\mu^*(A_0)+\mu^*(A_2)+\dots$ — *рівність для неперетинних замикань, с. 494–495*.
> 3. **Тоді** $\mu^*(A\cap\{d\le2N+1\})\ge\mu^*(A_0)+\dots+\mu^*(A_{2N})\to+\infty$, а кулі компактні. ∎

^proof-sup-compact

> [!gap] Шварц і Каратеодорі
> Сучасне означення: $A$ вимірна за Каратеодорі, якщо $\mu^*(E)=\mu^*(E\cap A)+\mu^*(E-A)$ для всіх $E$. Для міри Радона на $\sigma$-компактному $X$ це рівносильно означенню Шварца. Справді, (IV, 3; 7₆) — це критерій Каратеодорі для $E\supset A$, а локалізація на компактах — стандартна «локальна вимірність». Тест «затисканням» $K\subset A\subset O$ — це регулярність міри Радона: зовнішня (через відкриті) і внутрішня (через компакти, для множин скінченної міри). У mathlib це `MeasureTheory.Measure.Regular`. Теорема Ріса — Маркова — Какутані — звідси і йде: функціонал на $\mathscr C_c(X)$ ⇔ регулярна борелівська міра.

^gap-caratheodory

> [!verify] с. 500–502: вимірність, теорема 19, зауваження 1–2
> Звірте: означення вимірності; «вимірна ⇒ псевдовимірна» і «псевдовимірна скінченної міри ⇒ вимірна»; приклад $B_n=\{|x|\ge n\}$; формулювання теореми 19, 1°–5° (особливо умову «не обидві $+\infty$» у 2° і «скінченні міри» в 5°); зауваження 1 (обидва випадки, кільця $n\le d(x,a)\le n+1$); зауваження 2 (незліченне об'єднання точок).

^verify-p500-thm19

Зауваження 2 у Шварца коротке, але принципове. Теорему 19 не можна поширити на незліченні сім'ї: будь-яка $A\subset\mathbb R$ — об'єднання своїх точок, а точки вимірні й мають міру 0. «Зліченність» — не технічна деталь, а суть σ-адитивності.

### Приклади: атомарні міри і множина Віталі (с. 503–505)

> [!example] Приклад 1° · с. 503 · *Atomic measures: everything is measurable*
> Для $\mu=\sum c_\nu\delta_{(a_\nu)}$, $c_\nu\ge0$, **усі** підмножини $X$ вимірні і
> $$\mu(A)=\sum_{a_\nu\in A}c_\nu\le+\infty.\tag{IV, 3; 10}$$
>
> *Спирається на:* [[#^ex-open|(IV, 3; 4)]] · [[#^ex-compact|(IV, 3; 5₂)]]

^ex-atomic-all

> [!proof]- Чому
> 1. **$\mu^*(A)\le\sum_{a_\nu\in A}c_\nu=s$.** Якщо $s=\infty$, доводити нічого. Інакше візьмемо вичерпання $X=\bigcup K_n$, $K_n\subset\mathring K_{n+1}$, і відкриті «оболонки» $U_n=\mathring K_{n+1}\setminus K_{n-1}$ з компактними замиканнями; вони покривають $X$ — *[[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion|лема про вичерпання]]*.
> 2. **У кожній $U_n$ маса атомів поза $A$ скінченна** (*[[#^ex-open|4°]]*), тож є скінченна $J_n$ таких атомів, поза якою їх маса в $U_n$ не більша за $\varepsilon/2^n$. Покладемо $O=\bigcup_n(U_n\setminus J_n)$ — відкрита (з відкритої множини вилучено скінченну кількість точок) і містить $A$ (вилучено лише точки поза $A$).
> 3. **Тоді** $\mu^*(O)=\sum_{a_\nu\in O}c_\nu\le s+\sum_n\varepsilon/2^n=s+2\varepsilon$ — *(IV, 3; 4); кожен атом поза $A$, що лишився в $O$, лежить у якійсь $U_n$ поза $J_n$*.
> 4. **$\mu_*(A)\ge\sum_{a_\nu\in A}c_\nu$** — *скінченні множини атомів з $A$ — компакти, $\mu_*$ на них — (IV, 3; 5₂)*.
> 5. Отже, $\mu^*(A)=\mu_*(A)$; те саме для $A\cap K$, тож $A$ вимірна. ∎

^proof-atomic-all

> [!thm] Приклад 2°: неізмірна множина (Віталі) · с. 503–505 · *A non-measurable set*
> На колі $X=\mathbb R/2\pi\mathbb Z$ з кутовою мірою $d\theta$, $\mu(\varphi)=\int_{[a,a+2\pi]}\varphi(x)\,dx$ (IV, 3; 11), існує неізмірна множина $A$. Більше того, $\mu_*(A)=0<\mu^*(A)$.
>
> *Спирається на:* [[an.01.02 Maps. Functions#^ax-choice|аксіома вибору]] · [[#^thm-19|теорема 19, 3°]] · [[#^thm-sub-super|(IV, 3; 7₂)]] · [[an.01.05 Cardinality. Countable sets#^thm-absorption|теорема 5 гл. I]]

^thm-vitali

> [!proof]- Доведення (с. 503–505)
> 1. **Інваріантність щодо поворотів:** $\mu(\varphi(x))=\mu(\varphi(x-\alpha))$ (IV, 3; 12) — *заміна змінної в інтегралі Рімана по періоду*. Тому $\mu^*$, $\mu_*$ і вимірність не змінюються при повороті $A\mapsto A_\alpha$.
> 2. **Еквівалентність:** зафіксуємо $\alpha$, несумірне з $\pi$; $x\sim y$, якщо $y-x\in\alpha\mathbb Z$ (mod $2\pi$). Класи — орбіти повороту на $\alpha$, кожна зліченна.
> 3. **Класів континуум.** $X\to\dot X$ сюр'єктивне, тож $\operatorname{card}X\ge\operatorname{card}\dot X$; кожен клас зліченний, тож $\operatorname{card}X\le\nu\cdot\operatorname{card}\dot X$, і $\operatorname{card}\dot X\ge\nu$ (інакше $X$ зліченне). За [[an.01.05 Cardinality. Countable sets#^thm-absorption|теоремою 5 гл. I]] $\nu\cdot\operatorname{card}\dot X=\operatorname{card}\dot X$.
> 4. **Множина вибору:** $A$ містить рівно одну точку з кожного класу — *[[an.01.02 Maps. Functions#^ax-choice|аксіома вибору]] (Цермело), континуум виборів без правила*.
> 5. **Повороти $A_{n\alpha}$, $n\in\mathbb Z$, попарно не перетинаються і покривають $X$** — *у кожному класі рівно одна точка $A$, а клас — орбіта*.
> 6. **Якби $A$ була вимірна:** $2\pi=\mu(X)=\sum_{n\in\mathbb Z}\mu(A_{n\alpha})=\mu(A)\sum_{n\in\mathbb Z}1$ — *теорема 19, 3°, і крок 1*. Права частина — $0$ або $+\infty$. Суперечність.
> 7. **Внутрішня міра:** $2\pi=\mu_*(X)\ge\sum\mu_*(A_{n\alpha})=\mu_*(A)\sum1$ — *(IV, 3; 7₂)* — отже, $\mu_*(A)=0$. Тоді $\mu^*(A)>0$, бо $A$ неізмірна. ∎

^proof-vitali

![[an.04.03-vitali.webp]]

> [!gap] Неізмірні множини і аксіома вибору
> Шварц підкреслює: невідомо, як *явно* побудувати неізмірну множину для ненульової $p\,dx$; можна лише довести її існування з аксіомою вибору. Сучасний факт сильніший (Соловей, 1970): у моделі ZF + «залежний вибір» без повного вибору *всі* підмножини $\mathbb R$ вимірні за Лебегом. Тому в прикладній математиці неізмірних множин не трапляється. Інтервал $|a,b|$ будь-якого типу вимірний, з мірою $\int_{[a,b]}p\,dx$. Проте в ймовірності σ-алгебра потрібна з іншої причини: як модель *інформації*, а не як захист від Віталі (задача 2).

^gap-choice

> [!verify] с. 503–505: приклади 1°, 2°
> Звірте: (IV, 3; 10); означення $d\theta$ через $\mathscr P_{2\pi}(\mathbb R)$, (IV, 3; 11), (IV, 3; 12), виноску про Рімана на колі; міркування про потужність $\dot X$ (сюр'єкція, $\operatorname{card}X\le\nu\operatorname{card}\dot X$, теорема 5 гл. I); посилання на с. 28 (Цермело); обидві рівності $2\pi=\dots\sum1$; висновок $\mu_*(A)=0$; фразу про явну побудову.

^verify-p503-vitali

### σ-алгебри і борелівські множини (с. 505–506)

> [!def] σ-алгебра; борелівська σ-алгебра · с. 505 · *σ-algebra (tribu); Borel σ-algebra*
> **σ-алгебра** частин $X$ — сукупність $\mathscr T$ з властивостями: (a) $A\in\mathscr T\Rightarrow\complement A\in\mathscr T$; (b) скінченне чи зліченне об'єднання й перетин елементів $\mathscr T$ належать $\mathscr T$. Перетин будь-якої сім'ї σ-алгебр — σ-алгебра; тому для будь-якої сукупності $\mathscr S$ існує **найменша σ-алгебра**, що її містить. Для топологічного $X$ **борелівська** σ-алгебра — найменша, що містить відкриті множини. Її елементи — **борелівські множини**.
>
> *Спирається на:* [[#^thm-19|теорема 19]]

^def-sigma

> [!thm] Борелівські множини універсально вимірні · с. 505–506 · *Borel sets are universally measurable*
> Для будь-якої міри Радона $\mu$ на $X$ $\mu$-вимірні множини утворюють σ-алгебру, що містить відкриті. Отже, кожна борелівська множина $\mu$-вимірна для всіх $\mu$ одночасно.
>
> *Спирається на:* [[#^thm-19|теорема 19, 1°–3₂°]] · [[#^def-sigma|σ-алгебра]]

^thm-borel

![[an.04.03-hierarchy.svg]]

> [!gap] Порожня «σ-алгебра»
> Шварц серед прикладів наводить «порожню σ-алгебру, що не містить жодної множини». Формально вона задовольняє (a), (b) — тест `test_empty_family_vacuous_sigma_algebra_gap`. Сучасне означення вимагає $X\in\mathscr T$ (або $\varnothing\in\mathscr T$), і тоді найменша σ-алгебра — $\{\varnothing,X\}$. Для борелівської σ-алгебри різниці немає. Але в теорії ймовірностей $\Omega\in\mathscr F$ потрібна, щоб $P(\Omega)=1$ мало сенс.

^gap-sigma-empty

Для скінченної $X$ σ-алгебра — те саме, що розбиття на **атоми**: мінімальні непорожні множини. Кожен елемент — об'єднання атомів, тож σ-алгебр на $X$ стільки ж, скільки розбиттів (число Белла), а елементів у σ-алгебрі з $k$ атомами $2^k$. Атоми σ-алгебри, породженої множинами $S_1,\dots,S_m$, — непорожні перетини $S_1^{\pm}\cap\dots\cap S_m^{\pm}$, де $S^+=S$, $S^-=\complement S$.

![[an.04.03-sigma-lattice.svg]]

> [!verify] с. 505–506: σ-алгебри, борелівські множини
> Звірте: означення (a), (b) і виноску «tribu»; приклади (порожня, $\{A,\complement A\}$ і т. д., усі частини); перетин σ-алгебр; борелівська σ-алгебра; приклади ($G_\delta$, $F_\sigma$); «універсально вимірні»; фразу про інші універсально вимірні множини.

^verify-p505-sigma

### Множини нульової міри (с. 506–508)

> [!thm] Теорема 20 · с. 506 · *Null sets*
> $A$ має міру нуль ⇔ для кожного $\varepsilon>0$ існує відкрита $O\supset A$ з $\mu(O)\le\varepsilon$. Скінченне чи зліченне об'єднання множин міри нуль має міру нуль. **Наслідок:** кожна зліченна $A\subset\mathbb R$ має $dx$-міру нуль.
>
> *Спирається на:* [[#^def-outer-inner|μ*(A)]] · [[#^thm-19|теорема 19, 3°]]

^thm-20

> [!proof]- Доведення (с. 506)
> 1. **Умова — це $\mu^*(A)=0$** — *означення $\mu^*$ як inf по відкритих $O\supset A$*.
> 2. **Тоді й $\mu_*(A)=0$** — *$0\le\mu_*\le\mu^*$*. Отже, $A$ псевдовимірна з $\mu(A)=0$. Те саме для $A\cap K\subset A$ (монотонність), тож $A$ вимірна.
> 3. **Об'єднання:** $\mu(\bigcup A_n)\le\sum\mu(A_n)=0$ — *[[#^thm-19|(IV, 3; 8)]]*.
> 4. **Наслідок:** точка $\{x\}$ має міру 0 ($\{x\}\subset\,]x-\varepsilon,x+\varepsilon[$, міра $2\varepsilon$), а зліченна множина — зліченне об'єднання точок. ∎

^proof-20

Звідси ще одне доведення незліченності $\mathbb R$ і будь-якого відрізка $[a,b]$, $a<b$: їхня $dx$-міра ненульова. А незліченне об'єднання нуль-множин (точок) — не обов'язково нуль-множина.

> [!example] Канторова множина · с. 506–508 · *Cantor set*
> $E_1=[0,\frac13]\cup[\frac23,1]$; $E_{n+1}$ отримуємо, викидаючи з кожного відрізка $E_n$ відкриту середню третину. $E=\bigcap E_n$ замкнена, $\mu(E_n)=(\frac23)^n\to0$, тож $\mu(E)=0$. Водночас
> $$x=\sum_{n\ge1}\frac{b_n}{3^n},\qquad b_n\in\{0,2\},$$
> — бієкція $\{0,2\}^{\mathbb N}\to E$, тож $\operatorname{card}E=2^\nu=\gamma$ (континуум). $E$ — множина точок, що мають трійковий розклад без цифри 1. Вона **досконала**: замкнена й без ізольованих точок.
>
> *Спирається на:* [[#^thm-20|теорема 20]] · [[an.01.05 Cardinality. Countable sets#^def-continuum|γ = 2^ν]]

^ex-cantor

![[an.01.05-cantor-set.svg]]

Рисунок — з [[an.01.05 Cardinality. Countable sets#^def-continuum|§01.05]], де канторова множина з'явилась як приклад «потужність ≠ розмір». Тепер «розмір» має точний сенс — міру.

> [!proof]- Чому $x\mapsto(b_n)$ — бієкція
> 1. **Адреса:** точка $x\in E$ лежить у першому або другому відрізку $E_1$ ($a_1$), далі в першому чи другому підвідрізку $E_2$ всередині нього ($a_2$) і т. д. Відрізки рівня $n$ мають довжину $3^{-n}\to0$, тож адреса визначає $x$ однозначно — *вкладені відрізки*.
> 2. **Формула:** лівий кінець відрізка з адресою $(b_1,\dots,b_n)$ дорівнює $\sum_{k\le n}b_k/3^k$, тож $x=\lim=\sum b_k/3^k$.
> 3. **Ін'єктивність:** дві різні адреси першою розбіжністю на кроці $n$ ведуть у різні відрізки рівня $n$, а між ними — викинутий інтервал довжини $3^{-n}$. Тест `test_address_map_is_injective_and_order_preserving`.
> 4. **Досконалість:** для $x$ з адресою $(b_k)$ точка з адресою, що відрізняється лише в $k$-му біті, лежить в $E$ на відстані $\le3^{-k+1}$. Тож $x$ — границя інших точок $E$. ∎

^proof-cantor

Канторова множина дає ще й міру нового типу. Розподілимо одиничну масу рівномірно по адресах: кожен біт — 0 чи 2 з імовірністю ½. Отримаємо **канторову міру** — міру Радона без атомів (кожна точка має міру 0) і без густини (вона зосереджена на нуль-множині $E$). Її функція розподілу — «чортові сходи» Кантора. Це третій «чистий» тип міри на прямій поряд з атомарними мірами і мірами з густиною. Теорема Лебега про розклад каже, що інших немає: кожна міра — сума атомарної, абсолютно неперервної і сингулярно неперервної частин.

![[an.04.03-devil-staircase.svg]]

> [!example] Щільна нуль-множина · с. 508 · *A dense null set*
> Нехай $(a_n)$ — щільна в $\mathbb R$ послідовність (наприклад, раціональні числа), $c_n>0$, $\sum c_n<\infty$. Множина $E_\varepsilon=\bigcup_n\{x:|x-a_n|<\varepsilon c_n\}$ відкрита й щільна, $\mu(E_\varepsilon)\le2\varepsilon\sum c_n$. Тому $E=\bigcap_{\varepsilon>0}E_\varepsilon$ має міру нуль, хоча містить усі $a_n$. Шварц пропонує «здивованому читачеві» довести, що $E$ має потужність континууму (вправа 3).
>
> *Спирається на:* [[#^thm-20|теорема 20]]

^ex-dense-null

![[an.04.03-dense-null.webp]]

Ще два крайні приклади. Для $\delta_{(a)}$ множина $\complement\{a\}$ має міру нуль. Для нульової міри будь-яка множина — нуль-множина. Для $dx_1\dots dx_n$ на $\mathbb R^n$ міра — об'єм, і диференційовний многовид вимірності $<n$ матиме міру нуль (буде доведено пізніше).

> [!verify] с. 506–508: теорема 20, наслідок, канторова множина, щільна нуль-множина
> Звірте: формулювання й доведення теореми 20; наслідок про зліченні множини; зауваження 1° (нове доведення незліченності); побудову $E_1$, $E_2$ (4 відрізки $[0,\frac19],[\frac29,\frac39],[\frac69,\frac79],[\frac89,1]$), $\mu(E_n)=(\frac23)^n$; бієкцію з $\{0,2\}^{\mathbb N}$ і $\operatorname{card}=2^\nu=\gamma$; трійкову характеристику (точки з двома розкладами); «досконала»; $E_\varepsilon$ з оцінкою $2\varepsilon\sum c_n$; приклади 3°, 4°.

^verify-p506-null

### Властивості, що виконуються майже всюди (с. 508–509)

> [!def] Майже всюди · с. 508–509 · *Almost everywhere*
> Властивість $P$ точок $X$ (тобто множина $A$ точок, що нею володіють) виконується **μ-майже всюди** (μ-м. в.), якщо $\complement A$ має міру нуль. Відображення $f:X\to F$ метричних просторів **майже всюди неперервне**, якщо
> $$(\exists A\subset X,\ \mu(\complement A)=0)(\forall a\in A)(\forall\varepsilon>0)(\exists\eta>0)(\forall x\in X,\ d(a,x)\le\eta):\ d(f(a),f(x))\le\varepsilon,$$
> тобто множина точок розриву $f$ має міру нуль. $\vec f=0$ м. в. — якщо $\{x:\vec f(x)\ne\vec0\}$ має міру нуль.
>
> *Спирається на:* [[#^thm-20|нуль-множини]]

^def-ae

Квантор $\forall x\in X$ (а не $\forall x\in A$) — суттєвий. Йдеться про неперервність $f$ як функції на всьому $X$ у точках $a\in A$, а не про неперервність звуження $f|_A$. Функція Діріхле $\mathbf 1_{\mathbb Q}$ на ірраціональних (множині повної міри) звужується до нуля — неперервної функції. Проте $\mathbf 1_{\mathbb Q}$ розривна всюди, тож не є «майже всюди неперервною». Функція Томе, навпаки, розривна лише на $\mathbb Q$. Саме «м. в. неперервність» у сенсі Шварца — критерій інтегровності за Ріманом (Лебег, див. §04.01).

![[an.04.03-thomae-dirichlet.svg]]

Для $dx$ «майже всюди» відповідає інтуїції: майже всі числа ірраціональні й навіть трансцендентні. Для $\delta_{(a)}$ властивість виконується м. в. ⇔ вона виконується в точці $a$. Для нульової міри м. в. виконуються і властивість, і її заперечення.

> [!thm] Теорема 21 · с. 509 · *Countably many a.e. properties hold simultaneously a.e.*
> Якщо кожна з властивостей $P_0,P_1,P_2,\dots$ (скінченна чи зліченна сукупність) виконується м. в., то їх кон'юнкція $P=P_0\wedge P_1\wedge\dots$ виконується м. в.
>
> *Спирається на:* [[#^thm-20|теорема 20]]

^thm-21

> [!proof]- Доведення (с. 509)
> $A_n$ — множина точок з $P_n$; $P$ задає $A=\bigcap A_n$, а $\complement A=\bigcup\complement A_n$ — зліченне об'єднання нуль-множин, отже нуль-множина — *[[#^thm-20|теорема 20]]*. ∎ Для незліченних сімей хибно: $P_a$ = «$x\ne a$» виконується $dx$-м. в. для кожного $a$, а $\bigwedge_aP_a$ = «$x$ не дорівнює жодній точці» — не виконується ніде.

^proof-21

Шварц називає теорему 21 «фундаментальною теоремою теорії ймовірностей». Йдеться про те, що зліченна кількість подій ймовірності 1 відбувається одночасно з ймовірністю 1. На цьому стоять закони великих чисел і «майже напевна» збіжність.

> [!verify] с. 508–509: майже всюди, теорема 21
> Звірте: виноску «властивість — відображення $X\to\{\text{да},\text{нет}\}$»; означення м. в.; приклади для $dx$, $\delta_{(a)}$, нульової міри; формулу з кванторами для «м. в. неперервна» (зокрема $\forall x\in X$, $d(a,x)\le\eta$); «$\vec f=0$ м. в.»; ірраціональні й трансцендентні; теорему 21 і контрприклад $P_a$; фразу «фундаментальна теорема теорії ймовірностей».

^verify-p508-ae

### Вимірні функції (с. 510–513)

> [!def] μ-вимірне відображення · с. 510 · *Measurable map*
> Метризовний $F$ **сепарабельний**, якщо має зліченну щільну множину. $f:X\to F$ (метризовний сепарабельний) **μ-вимірне** (просто **вимірне**), якщо прообраз кожної відкритої $O\subset F$ μ-вимірний.
>
> *Спирається на:* [[#^def-measurable|вимірні множини]] · [[#^thm-19|теорема 19]]

^def-meas-fn

Що випливає одразу. Неперервне відображення вимірне: прообраз відкритої множини відкритий, а відкриті множини вимірні (теорема 19, 1°). Можна замінити «відкриті» на «замкнені»: множини $B\subset F$ з вимірним $f^{-1}(B)$ утворюють σ-алгебру. Якщо вона містить відкриті, то містить і всі борелівські. Отже, для вимірної $f$ прообраз будь-якої борелівської множини вимірний. Характеристична функція $\mathbf 1_A:X\to\mathbb R$ (або $\to\{0,1\}$) вимірна ⇔ $A$ вимірна: прообрази — $\varnothing$, $X$, $A$, $\complement A$.

> [!gap] Навіщо сепарабельність
> Шварц пише: «причина не видна безпосередньо». Вона з'являється в теоремі 23₂ і наслідку 1: щоб наблизити $f$ етажними функціями, потрібна зліченна щільна множина центрів $a_n$. Приклад, де без сепарабельності все ламається: $f:[0,1]\to\ell^\infty([0,1])$, $f(t)=\mathbf 1_{[0,t]}$. Різні значення стоять на відстані 1, тож (і) $f$ — не м. в. границя етажних функцій: етажна $g$ має скінченну кількість значень $v$, а для кожного $v$ є не більше одного $t$ з $\|f(t)-v\|<\frac12$; (іі) $f$ не вимірна і за прообразами: об'єднання куль $B(f(t),\frac12)$, $t\in S$, відкрите, а його прообраз — довільна $S\subset[0,1]$, зокрема множина Віталі. Сучасна назва для «правильного» поняття — **сильна вимірність** (теорема Петтіса: сильно вимірна ⇔ слабко вимірна і майже сепарабельнозначна).
>
^gap-separable

> [!thm] Теореми 21₂, 22 · с. 510–511 · *A.e. equality; composition*
> 21₂. Якщо $f=g$ м. в. і $f$ вимірна, то $g$ вимірна.
> 22. $F$, $G$ метризовні; $f:X\to F$ вимірне, $g:F\to G$ неперервне ⇒ $g\circ f$ вимірне.
>
> *Спирається на:* [[#^def-meas-fn|вимірне відображення]] · [[#^thm-20|нуль-множини]]

^thm-21-22

> [!proof]- Доведення (с. 510–511)
> **21₂.**
> 1. $A=\{f=g\}$, $\mu(\complement A)=0$; кожна підмножина $\complement A$ — нуль-множина, отже вимірна — *[[#^thm-20|теорема 20]] і монотонність $\mu^*$*.
> 2. **$g^{-1}(O)=\bigl(f^{-1}(O)\cup S_1\bigr)\setminus S_2$**, де $S_1=g^{-1}(O)\setminus f^{-1}(O)$, $S_2=f^{-1}(O)\setminus g^{-1}(O)$ — обидві в $\complement A$, вимірні. Отже, $g^{-1}(O)$ вимірна — *теорема 19*.
>
> **22.** $(g\circ f)^{-1}(O)=f^{-1}(g^{-1}(O))$, а $g^{-1}(O)$ відкрита — *неперервність $g$*. ∎

^proof-21-22

> [!thm] Теорема 23 · с. 511–513 · *A.e. limits of measurable maps are measurable*
> $F$ метризовний. Якщо $f:X\to F$ — μ-м. в. границя послідовності μ-вимірних $f_n$, то $f$ вимірне. Зокрема, м. в. границя неперервних відображень вимірна.
>
> *Спирається на:* [[#^thm-21-22|теорема 21₂]] · [[#^thm-19|теорема 19]]

^thm-23

> [!proof]- Доведення (с. 511–513)
> **Крок A: $f_n\to f$ усюди.** Для $B\subset F$ покладемо $A_n=f_n^{-1}(B)$, $\mathscr A_m=\bigcap_{n\ge m}A_n$ (точки, де всі $f_n$, $n\ge m$, лежать у $B$), $\mathscr A=\bigcup_m\mathscr A_m$ (зростаюче об'єднання).
> 1. **Для відкритого чи замкненого $B$ множини $A_n$, $\mathscr A_m$, $\mathscr A$ вимірні** — *вимірність $f_n$, теорема 19, 3°–3₂°*.
> 2. **Сендвіч для відкритого $B$:**
> $$f^{-1}(B)\subset\mathscr A\subset f^{-1}(\bar B).\tag{IV, 3; 13}$$
> Праве: $x\in\mathscr A_m$ ⇒ $f_n(x)\in B$ для $n\ge m$ ⇒ $f(x)=\lim f_n(x)\in\bar B$ — *замикання містить границі*. Ліве: $f(x)\in B$ відкрита ⇒ $f_n(x)\in B$ для $n\ge m$ ⇒ $x\in\mathscr A_m$ — *означення границі*.
> 3. **Замкнений $B$:** $B_k=\bigcup_{b\in B}B(b,1/k)$ відкриті й спадні, $\bigcap B_k=B$ і $\bigcap\bar B_k=B$ — *$B$ замкнений, $d(x,B)$ неперервна*. Для кожного $k$ маємо вимірну $\mathscr A^{(k)}$ між $f^{-1}(B_k)$ і $f^{-1}(\bar B_k)$. Тоді $f^{-1}(B)=\bigcap_kf^{-1}(B_k)\subset\bigcap_k\mathscr A^{(k)}\subset\bigcap_kf^{-1}(\bar B_k)=f^{-1}(B)$. Отже, $f^{-1}(B)=\bigcap\mathscr A^{(k)}$ вимірна.
>
> **Крок B: загальний випадок.** $A$ — множина збіжності, $\mu(\complement A)=0$. Змінимо $f_n$ на $\complement A$: $\tilde f_n=c$ (стала). $\tilde f_n=f_n$ м. в., тож вимірні — *теорема 21₂*. $\tilde f_n\to\tilde f$ усюди, де $\tilde f=f$ на $A$, $c$ на $\complement A$. За кроком A $\tilde f$ вимірна, а $f=\tilde f$ м. в. — знову 21₂. ∎

^proof-23

![[an.04.03-sandwich.svg]]

Ми не знаємо, чи вимірні $f^{-1}(B)$ і $f^{-1}(\bar B)$ для відкритого $B$, — але між ними завжди є вимірна множина. Цього досить, бо замкнені множини «перехоплюються» спадними відкритими околами.

> [!verify] с. 510–513: вимірні функції, теореми 21₂–23
> Звірте: означення сепарабельності й вимірності; виноску про наслідок теореми 33; приклад $\mathbf 1_A$ (виноска: $\mathbb R$ сепарабельний); теореми 21₂, 22 з доведеннями; формулювання теореми 23; позначення $A_n$, $\mathscr A_m$, $\mathscr A$; (IV, 3; 13) і посилання «теорема 15 гл. II»; кулі $B_k$ радіуса $1/k$ (виноска про вибір метрики), $\bigcap\bar B_k=B$; перехід до загального випадку зі сталою $c$.

^verify-p510-meas

### μ-етажні функції (с. 513–516)

> [!def] μ-етажна функція · с. 513 · *μ-step (simple) function*
> $f:X\to F$ ($F$ — довільна множина) **μ-етажна** (просто **етажна**), якщо існує розбиття $X$ на скінченну кількість попарно неперетинних μ-вимірних $X_1,\dots,X_n$, на кожній з яких $f$ стала. Таке розбиття — **допустиме**. Етажні функції зі значеннями у векторному просторі $\vec F$ утворюють векторний підпростір $\vec F^X$: для $\vec f+\vec g$ допустиме розбиття $\{X_i\cap X'_j\}$.
>
> *Спирається на:* [[#^def-measurable|вимірні множини]] · [[an.04.01 Riemann integral on the line|ступінчасті функції (§04.01)]]

^def-step

> [!thm] Теорема 23₂ · с. 514–515 · *Measurable ⇔ a.e. limit of step functions*
> $X$ локально компактний і зліченний на нескінченності, $F$ метризовний (сепарабельний). $f:X\to F$ μ-вимірне ⇔ $f$ — μ-м. в. границя послідовності μ-етажних функцій.
>
> *Спирається на:* [[#^thm-23|теорема 23]] · [[#^def-step|етажні функції]] · [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion|вичерпання компактами]]

^thm-23-2

> [!proof]- Доведення (с. 514–515)
> **⇐.** Етажна функція вимірна: прообраз будь-якої частини — об'єднання кількох вимірних $X_i$. Далі — теорема 23.
>
> **⇒.**
> 1. **Диз'юнктні кулі.** $(a_n)$ щільна в $F$; при $\varepsilon>0$ кулі $B(a_n,\varepsilon)$ покривають $F$. Покладемо $C_{n,\varepsilon}=B(a_n,\varepsilon)\cap\complement B(a_0,\varepsilon)\cap\dots\cap\complement B(a_{n-1},\varepsilon)$. Вони попарно не перетинаються, у сумі дають $F$ і є борелівськими.
> 2. **Прообрази.** $D_{n,\varepsilon}=f^{-1}(C_{n,\varepsilon})$ — попарно неперетинні вимірні множини, що покривають $X$ — *прообраз борелівської множини вимірний*.
> 3. **Хвіст малий на компакті.** Для компакта $K$: $\sum_n\mu(D_{n,\varepsilon}\cap K)=\mu(K)<\infty$ — *σ-адитивність*. Тож є $N(\varepsilon,K,\delta)$ з $\mu(E(\varepsilon,K,\delta)\cap K)\le\delta$, де $E(\varepsilon,K,\delta)=\bigcup_{k>N}D_{k,\varepsilon}$.
> 4. **Етажні наближення.** $K_n$ зростають, $X=\bigcup\mathring K_n$. Покладемо $f_n(x)=a_k$ при $x\in D_{k,1/n}$, $k\le N(1/n,K_n,2^{-n-1})$, і $f_n(x)=a$ (стала) інакше — етажна функція.
> 5. **Оцінка.** Якщо $x\in D_{k,1/n}$ з малим $k$, то $f(x)\in C_{k,1/n}\subset B(a_k,1/n)$, тобто $d(f(x),f_n(x))<1/n$. Збіжність може зламатися лише для $x$, що потрапляє в $E(1/n,K_n,2^{-n-1})$ для нескінченної кількості $n$: множина розбіжності $E\subset\bigcup_{n\ge m}E(1/n,K_n,2^{-n-1})$ для кожного $m$.
> 6. **Нуль-множина.** Для компакта $K\subset K_m$: $\mu(E\cap K)\le\sum_{n\ge m}2^{-n-1}=2^{-m}$ — *$K\subset K_n$ при $n\ge m$*. $m$ довільне ⇒ $\mu(E\cap K)=0$ для всіх $K$ ⇒ $\mu(E)=0$. ∎

^proof-23-2

![[an.04.03-step-approx.webp]]

> [!thm] Наслідки 1–3 · с. 515–516 · *Products, sums, bilinear maps*
> 1. $f=(f_1,\dots,f_m):X\to F_1\times\dots\times F_m$ (метричні) вимірне ⇔ кожна $f_i$ вимірна. Зокрема, відображення в $\mathbb R^n$ вимірне ⇔ вимірні координати.
> 2. $\vec F$ нормований: $\vec f,\vec g$ вимірні, $k$ — скалярна вимірна ⇒ $\vec f+\vec g$, $k\vec f$ вимірні; вимірні функції утворюють векторний простір.
> 3. $B:\vec F\times\vec G\to\vec H$ білінійне неперервне, $\vec f,\vec g$ вимірні ⇒ $x\mapsto B(\vec f(x),\vec g(x))$ вимірне. (Білінійність зайва — досить неперервності.)
>
> *Спирається на:* [[#^thm-23-2|теорема 23₂]] · [[#^thm-21-22|теорема 22]] · [[#^thm-21|теорема 21]]

^cor-23-2

> [!proof]- Доведення
> **1, ⇒:** $f_i=\mathrm{pr}_i\circ f$ — *теорема 22, проєкція неперервна*. **⇐** — глибше: за 23₂ $(f_i)_n\to f_i$ поза нуль-множиною $B_i$; поза $B=\bigcup B_i$ (нуль-множина) етажні $((f_1)_n,\dots,(f_m)_n)\to f$ — *збіжність у добутку покоординатна*. За 23₂ $f$ вимірна. Тут сепарабельність і потрібна: прообраз відкритої множини добутку — не скінченне об'єднання «прямокутників».
>
> **2:** $x\mapsto(\vec f(x),\vec g(x))$ вимірне (1), а $(u,v)\mapsto u+v$ неперервне — теорема 22. Так само $(k,u)\mapsto ku$. **3:** те саме з $B$. ∎

^proof-cor-23-2

Висновок Шварца: усі функції, що трапляються на практиці, вимірні. Для $X=\mathbb R$, $\mu=dx$ ніхто не може явно навести невимірну дійсну функцію. З аксіомою вибору таку легко отримати: індикатор множини Віталі.

> [!verify] с. 513–516: етажні функції, теорема 23₂, наслідки
> Звірте: означення етажної функції й допустимого розбиття; лінійний простір етажних функцій; формулювання теореми 23₂; $C_{n,\varepsilon}$, $D_{n,\varepsilon}$, $N(\varepsilon,K,\delta)$, $E(\varepsilon,K,\delta)$; $f_n$ з $N(1/n,K_n,1/2^{n+1})$; оцінку $\mu(E\cap K)\le1/2^m$; наслідки 1–3 і виноску про білінійність; фразу про явну невимірну функцію.

^verify-p513-step

### Борелівські функції (с. 517–519)

> [!def] Борелівське відображення · с. 517 · *Borel map*
> $f:X\to F$ (топологічні простори) **борелівське**, якщо прообраз кожної відкритої (рівносильно: замкненої, борелівської) множини борелівський. Поняття залежить лише від топологій. Для локально компактного, зліченного на нескінченності $X$ і метризовного сепарабельного $F$ борелівська функція **універсально вимірна**.
>
> *Спирається на:* [[#^def-sigma|борелівська σ-алгебра]] · [[#^thm-borel|універсальна вимірність]]

^def-borel-fn

> [!thm] Властивості 1°–4° і зауваження · с. 517–519 · *Borel functions; measurable = Borel a.e.*
> 1°. Композиція борелівських — борелівська. 2°. Границя послідовності борелівських відображень у метризовний $F$ — борелівська. 3°. Борелівська $f$ зі значеннями в метризовному сепарабельному $F$ — рівномірна границя борелівських $u_n$ (зі зліченною кількістю значень), кожна з яких — поточкова границя етажно-борелівських $v_{n,m}$. 4°. $f:X\to\prod F_i$ (метричні сепарабельні) борелівське ⇔ борелівські компоненти.
>
> **Зауваження.** (а) Для кожної вимірної $A$ є борелівські $A_*\subset A\subset A^*$ з $\mu(A^*-A_*)=0$: з точністю до нуль-множини кожна вимірна множина борелівська. σ-алгебра μ-вимірних множин — найменша, що містить борелівські множини й підмножини нуль-множин. (б) У теоремі 23₂ можна взяти $f_n$ зі значеннями в $f(X)$. (в) Кожна вимірна $f$ дорівнює м. в. борелівській функції зі значеннями в $f(X)$. (г) Якщо $f(X)$ лежить у компакті, етажні $f_n$ збігаються до $f$ **усюди й рівномірно**.
>
> *Спирається на:* [[#^thm-23-2|теорема 23₂]] · [[#^thm-23|теорема 23]] · [[#^thm-19|теорема 19]]

^thm-borel-fn

> [!proof]- Доведення ключових кроків (с. 517–519)
> **1°.** $(g\circ f)^{-1}(B)=f^{-1}(g^{-1}(B))$, а $g^{-1}(B)$ борелівська. **2°** — доведення теореми 23 зі словом «борелівський» замість «вимірний».
>
> **3°.** У позначеннях 23₂: $u_n=a_k$ на $D_{k,1/n}$ — борелівська (множини $C_{k,1/n}$, $D_{k,1/n}$ борелівські), $d(f,u_n)\le1/n$. Але етажів зліченно, тож $u_n$ не етажна. $u_n=\lim_mv_{n,m}$, де $v_{n,m}=a_k$ на $D_{k,1/n}$ при $k\le m$ і $a$ інакше.
>
> **Зауваження (а).** Для $\mu(A)<\infty$: відкриті $O_n\supset A$ з $\mu(O_n)\le\mu(A)+1/n$, спадні; $A^*=\bigcap O_n$ — множина $G_\delta$, $\mu(A^*-A)=0$. Аналогічно компакти $K_n\subset A$ дають $A_*=\bigcup K_n$ ($F_\sigma$). Для $\mu(A)=\infty$ — по шматках $A\cap K_n$.
>
> **(г).** Якщо $f(X)$ лежить у компакті, скінченна кількість куль $B(a_k,1/n)$ покриває $f(X)$, тож замість $N(\dots)$ беремо всі ці кулі, і $d(f_n,f)\le1/n$ усюди. ∎

^proof-borel-fn

> [!gap] «Повна» σ-алгебра і чому це важливо
> Зауваження (а) — це **поповнення** (*completion*) борелівської σ-алгебри мірою $\mu$. Сучасна теорія часто працює лише з борелівськими множинами, бо поповнення залежить від міри. Наприклад, образ борелівської множини при неперервному відображенні може не бути борелівським (Суслін) — але він універсально вимірний. А композиція лебег-вимірних функцій $g\circ f$ може бути невимірною, якщо вимірна лише $g$ (а не борелівська). Тому теорема 22 вимагає неперервної (або борелівської) $g$.

^gap-completion

> [!verify] с. 517–519: борелівські функції, зауваження
> Звірте: означення борелівської функції; універсальну вимірність; 1°–4° (у 3° — побудову $u_n$, $v_{n,m}$ і висновок «рівномірна границя … поточкових границь»); зауваження 1° ($A^*=\bigcap O_n$, $\mu(O_n)\le\mu(A)+1/n$, «з точністю до множини нульової міри»; найменша σ-алгебра); 2° ($b_k\in B(a_k,1/n)\cap f(X)$); 3° ($B_{i,n}$, $N^*$, висновок курсивом); 4° (компакт, рівномірна збіжність; приклад $F=\mathbb C$, обмежена борелівська з компактним носієм).

^verify-p517-borel

### Інтеграл етажної функції (с. 520)

Тепер у Шварца є все, щоб повторити §1 «слово в слово»: замість ступінчастих функцій (сталі на інтервалах) — μ-етажні (сталі на вимірних множинах), замість довжини $b-a$ — міра $\mu(X_i)$. Сама побудова інтеграла (верхній інтеграл → апроксимуюча послідовність → границя) не змінюється. Змінюється лише запас «цеглин», і цього досить, щоб інтегровних функцій стало незрівнянно більше. Підсумок — у понятті [[Lebesgue integral]].

> [!def] Інтеграл етажної функції · с. 520 · *Integral of a step function*
> Для μ-етажної $\vec f$ з компактним носієм і допустимого розбиття $(X_i)$, на якому $\vec f=\vec f_i$:
> $$\int\vec f\,d\mu=\sum_i\vec f_i\,\mu(X_i).\qquad(IV, 3; 14)$$
> Значення не залежить від розбиття (як для ступінчастих функцій). $\int\chi_A\,d\mu=\mu(A)$ для вимірної $A$ з компактним замиканням. Інтеграл — лінійне відображення простору етажних функцій з компактним носієм у $\vec F$. Якщо $\vec f=0$ поза вимірною $A$, то
> $$\Bigl\|\int\vec f\,d\mu\Bigr\|\le\int\|\vec f\|\,d\mu\le\|\vec f\|\,\mu(A).\qquad(IV, 3; 15)$$
> Етажні функції, рівні м. в., мають рівні інтеграли.
>
> *Спирається на:* [[#^def-step|μ-етажні функції]] · [[#^thm-19|теорема 19 (адитивність μ)]] · [[an.04.01 Riemann integral on the line#^def-step-integral|інтеграл ступінчастої функції]]

^def-step-integral

> [!proof]- Чому від розбиття не залежить
> 1. **Спільне подрібнення.** Для двох допустимих розбиттів $(X_i)$ і $(X'_j)$ розбиття $(X_i\cap X'_j)$ теж допустиме — *перетин вимірних вимірний ([[#^thm-19|теорема 19]])*.
> 2. **Подрібнення не змінює суму.** $\sum_i\vec f_i\mu(X_i)=\sum_i\vec f_i\sum_j\mu(X_i\cap X'_j)$ — *скінченна адитивність μ на вимірних множинах*. Те саме для $(X'_j)$, а значення на $X_i\cap X'_j$ однакові.
> 3. **(IV, 3; 15)** — нерівність трикутника для скінченної суми і $\mu(X_i)\le\mu(A)$ у сумі, бо $X_i\subset A$ там, де $\vec f_i\ne0$.
> 4. **М. в. рівні.** Якщо $\vec f=\vec g$ поза нуль-множиною $N$, то на спільному розбитті кожен шматок, де значення різні, лежить у $N$ і має міру 0.

^proof-step-integral

Ось де Лебег виграє в Рімана. Множини $X_i$ — довільні вимірні, а не інтервали. Тому етажна функція «ріже» не вісь $x$, а вісь значень: шар $\{t_k\le f<t_{k+1}\}$ може бути як завгодно розкиданою множиною — йому досить бути вимірним. Сумі Лебега байдуже, наскільки «перемішана» функція. Для функції Діріхле вже два шари дають точну відповідь, а суми Рімана не сходяться ніколи.

![[an.04.03-riemann-vs-lebesgue.svg]]

### Верхній інтеграл від функції ≥ 0 (с. 520–523)

> [!def] Верхній інтеграл · с. 520–521 · *Upper integral*
> $X$ локально компактний, зліченний на нескінченності; $\mu\ge0$ — міра Радона; $f:X\to[0,+\infty]$.
> 1. Якщо $f$ обмежена й має компактний носій: $\int^*f\,d\mu=\inf\int g\,d\mu$ по етажних $g\ge f$ з компактним носієм.
> 2. Довільна $f$: $\int^*f\,d\mu=\sup\int^*f'\,d\mu$ (скінченний або $+\infty$) по обмежених $0\le f'\le f$ з компактним носієм.
>
> **Зауваження.** Нехай $f_{M,K}=\min(f,M)$ на компакті $K$ і $0$ поза $K$. Друга частина означення рівносильна $\int^*f=\sup_{M,K}\int^*f_{M,K}$. Якщо $M_n\uparrow+\infty$, а компакти $K_n$ зростають і $\bigcup K_n=X$, то $\int^*f=\lim_n\int^*f_{M_n,K_n}$.
>
> *Спирається на:* [[#^def-step-integral|(IV, 3; 14)]] · [[an.04.01 Riemann integral on the line#^def-upper|верхній інтеграл Рімана]] · [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion|вичерпання компактами]]

^def-upper

> [!proof]- Доведення зауваження
> 1. **$f_{M,K}$ — кандидат.** Вона обмежена ($\le M$), має компактний носій ($\subset K$) і $\le f$. Тож $\sup_{M,K}\int^*f_{M,K}\le\int^*f$.
> 2. **Кожен кандидат мажорується зрізкою.** Якщо $0\le f'\le f$, $f'\le M$, носій у $K$, то $f'\le f_{M,K}$ — *на $K$: $f'\le\min(f,M)$; поза $K$: $f'=0$*. Отже $\int^*f'\le\int^*f_{M,K}$ — *монотонність $\int^*$ на обмежених функціях: мажоранта більшої — мажоранта меншої*.
> 3. **Послідовність.** $\int^*f_{M_n,K_n}$ не спадає — *$f_{M,K}$ росте з $M$ і $K$*. Для довільних $M,K$: $K$ компактний, а $\mathring K_n$ покривають $X$ (вибираємо $K_n$ так, що $K_n\subset\mathring K_{n+1}$). Тож $K\subset K_n$ і $M\le M_n$ для великих $n$, і $f_{M,K}\le f_{M_n,K_n}$. Отже межа дорівнює супремуму.

^proof-upper

Двоступенева побудова потрібна через дві різні причини нескінченності. Функція може бути необмеженою ($x^{-1/2}$ біля нуля) або мати некомпактний носій ($e^{-|x|}$ на $\mathbb R$). Обидві зрізаємо — зверху рівнем $M$, по ширині компактом $K$ — і переходимо до межі. Для $x^{-1/2}$ на $]0,1]$: $\int f_{M,[0,1]}=2-1/M\to2$. Для $1/x$: $1+\ln M\to\infty$, хоча $1/x$ скінченна в кожній точці. Тест `test_truncations_increase_to_upper_integral`.

![[an.04.03-truncation.webp]]

> [!thm] Теорема 24 · с. 521–522 · *A.e. equal functions have equal upper integrals*
> Якщо $f=g$ м. в. ($f,g\ge0$), то $\int^*f=\int^*g$.
>
> **Наслідок.** $f\ge0$, $f=0$ м. в. ⇒ $\int^*f=0$.
>
> *Спирається на:* [[#^def-upper|верхній інтеграл]] · [[#^def-ae|майже всюди]] · [[#^def-step-integral|етажні м. в. рівні — рівні інтеграли]]

^thm-24

> [!proof]- Доведення (с. 521–522)
> **Обмежені з компактним носієм.** $f,g\le M$, носії в компакті $K$, $B=\{f\ne g\}$ — нуль-множина ($B\subset K$).
> 1. **Мажоранта для $g$ з мажоранти для $f$.** Нехай $f_1\ge f$ етажна з компактним носієм. Покладемо $g_1=\sup(f_1,M\varphi_B)$. Вона етажна — *$B$ вимірна (нуль-множина) — [[#^thm-20|теорема 20]]*.
> 2. **$g_1\ge g$:** на $B$: $g\le M\le g_1$; поза $B$: $g=f\le f_1\le g_1$.
> 3. **$\int g_1=\int f_1$** — *$g_1=f_1$ поза $B$, а етажні м. в. рівні мають рівні інтеграли ([[#^def-step-integral|(IV, 3; 14)]])*. Отже $\int^*g\le\int f_1$.
> 4. **Інфімум** по $f_1$: $\int^*g\le\int^*f$. Симетрично $\int^*f\le\int^*g$.
>
> **Загальний випадок.**
> 5. Нехай $0\le f_2\le f$ обмежена з компактним носієм; $g_2=\inf(g,f_2)$. Тоді $g_2\le g$, $g_2$ обмежена з компактним носієм і $g_2=f_2$ м. в. — *поза $B$ маємо $g=f\ge f_2$*.
> 6. За обмеженим випадком $\int^*g\ge\int^*g_2=\int^*f_2$ — *монотонність і крок 4*. Супремум по $f_2$: $\int^*g\ge\int^*f$. Симетрично — рівність. ∎

^proof-24

> [!thm] Теорема 25 · с. 522–523 · *Monotonicity and convexity*
> Для $f,g\ge0$ і сталої $k\ge0$: якщо $f\le g$, то $\int^*f\le\int^*g$. Крім того,
> $$\int^*(f+g)\le\int^*f+\int^*g,\qquad\int^*kf=k\int^*f.\qquad(IV, 3; 16)$$
> Перша формула — **нерівність опуклості**. На відміну від Рімана, вона пошириться на **зліченні** суми (наслідок 3 теореми 36). У цьому Шварц бачить суттєву перевагу інтеграла Лебега.
>
> Для характеристичної функції: $\int^*\varphi_A=\mu^*(A)$ (IV, 3; 18); зокрема $\int^*1=\mu(X)=\|\mu\|$.
>
> *Спирається на:* [[#^def-upper|верхній інтеграл]] · [[an.04.01 Riemann integral on the line#^thm-upper|теорема 2 (Ріман)]] · [[#^rem-sup-compact|$\mu^*(A)=\sup_K\mu^*(A\cap K)$]]

^thm-25

> [!proof]- Доведення (с. 522–523)
> 1. **Обмежені з компактним носієм** — дослівно теорема 2 §1: мажоранти $f_1\ge f$, $g_1\ge g$ дають мажоранту $f_1+g_1\ge f+g$, і $\int(f_1+g_1)=\int f_1+\int g_1$ — *лінійність (IV, 3; 14)*.
> 2. **Загальний випадок.** $(f+g)_{M,K}\le f_{M,K}+g_{M,K}$ (IV, 3; 17) — *якщо $f+g\ge M$, ліва частина $M$, а права $\ge\min(f+g,M)$; інакше обидві частини дорівнюють $f+g$*.
> 3. **Звідси** $\int^*(f+g)_{M,K}\le\int^*f_{M,K}+\int^*g_{M,K}\le\int^*f+\int^*g$ — *крок 1, монотонність, [[#^def-upper|зауваження про $f_{M,K}$]]*. Супремум по $M,K$ дає (IV, 3; 16).
> 4. **(IV, 3; 18).** Якщо $\bar A$ компактне: мажоранти $\varphi_A$ — це $\ge\varphi_O$ для відкритих $O\supset A$ (з точністю до малого), тож $\int^*\varphi_A=\inf\mu(O)=\mu^*(A)$. Загальний випадок — через $\mu^*(A)=\sup_K\mu^*(A\cap K)$ — *[[#^rem-sup-compact|зауваження до теореми 19]]*. ∎

^proof-25

> [!gap] Опуклість буває строгою — навіть для індикаторів
> Рівності $\int^*(f+g)=\int^*f+\int^*g$ загалом немає. Нехай $V\subset[0,1]$ — множина Віталі, $f=\varphi_V$, $g=\varphi_{[0,1]\setminus V}$. Тоді $f+g=\varphi_{[0,1]}$ і $\int^*(f+g)=1$. Але $\int^*f=\mu^*(V)>0$ і $\int^*g=\mu^*([0,1]\setminus V)=1-\mu_*(V)=1$ — *(IV, 3; 18) і [[#^thm-sub-super|зв'язок зовнішньої та внутрішньої мір]]; $\mu_*(V)=0$, бо кожен компакт у $V$ нульовий*. Отже $\int^*f+\int^*g=1+\mu^*(V)>1$. Рівність з'явиться для **вимірних** $f,g$ — і саме тому Шварц так ретельно будував вимірність.

^gap-strict-convexity

> [!thm] Теорема 26 · с. 523 · *Finite integral ⇒ finite a.e.; zero integral ⇒ zero a.e.*
> Якщо $\int^*f<+\infty$ ($f\ge0$), то $f$ скінченна м. в. Якщо $\int^*f=0$, то $f=0$ м. в.
>
> *Спирається на:* [[#^thm-25|теорема 25, (IV, 3; 18)]] · [[#^thm-20|теорема 20]] · [[#^def-ae|майже всюди]]

^thm-26

> [!proof]- Доведення (с. 523)
> 1. **Нерівність Маркова.** $A_n=\{f\ge n\}$, $\varphi_n$ — її індикатор. $f\ge n\varphi_n$, тож
> $$\int^*f\ge n\,\mu^*(A_n)\qquad(IV, 3; 19)$$
> — *монотонність і однорідність ([[#^thm-25|теорема 25]]), $\int^*\varphi_{A_n}=\mu^*(A_n)$ (IV, 3; 18)*.
> 2. **Нескінченні значення.** $A=\{f=+\infty\}\subset A_n$ для кожного $n$, тож $\int^*f\ge n\mu^*(A)$ (IV, 3; 20). Ліва частина скінченна, $n$ довільне ⇒ $\mu^*(A)=0$.
> 3. **Нульовий інтеграл.** $B_k=\{f\ge1/k\}$: $0=\int^*f\ge\frac1k\mu^*(B_k)$ (IV, 3; 21) ⇒ $\mu^*(B_k)=0$.
> 4. **Зліченне об'єднання.** $\{f>0\}=\bigcup_kB_k$ — нуль-множина — *[[#^thm-20|теорема 20]]*. ∎

^proof-26

![[an.04.03-markov.svg]]

> [!verify] с. 520–523: етажний інтеграл, верхній інтеграл, теореми 24–26
> Звірте (IV, 3; 14) і (IV, 3; 15) — у середній частині $\int\|\vec f\|\,d\mu$, у правій $\|\vec f\|\,\mu(A)$ (норма — sup). Означення верхнього інтеграла (дві частини; виноска про $\overline{\mathbb R}$); виноску 1 с. 521 (Ріман — один граничний перехід, Лебег — два; верхній Рімана $\ge$ верхній Лебега). Позначення $f_{M,K}$ (значення $f$ там, де $f\le M$; $M$, де $f>M$; 0 поза $K$). Доведення теореми 24 ($g_1=\sup(f_1,M\varphi_B)$, $g_2=\inf(g,f_2)$). (IV, 3; 16), (IV, 3; 17), (IV, 3; 18) з виноскою; (IV, 3; 19)–(IV, 3; 21).

^verify-p520-upper

### Інтегровні функції і інтеграл Лебега (с. 524–527)

> [!def] Інтегровність · с. 524 · *μ-integrable function*
> $\vec F$ — нормований простір над $\mathbb R$ або $\mathbb C$. $\vec f:X\to\vec F$ **μ-інтегровна** (*сумовна*), якщо для кожного $\varepsilon>0$ є етажна $\vec g$ з компактним носієм, для якої
> $$\int^*\|\vec f-\vec g\|\,d\mu\le\varepsilon.\qquad(IV, 3; 22)$$
> Рівносильно: є **апроксимуюча послідовність** етажних $\vec f_n$ з компактними носіями, $\int^*\|\vec f-\vec f_n\|\to0$. Якщо $\vec f$ інтегровна і $\vec g=\vec f$ м. в., то $\vec g$ інтегровна з тією самою апроксимуючою послідовністю — *[[#^thm-24|теорема 24]]*.
>
> Зауваження 1°–3° §1 (с. 424–425) переносяться дослівно із заміною «ступінчаста» → «μ-етажна». Обмеження «з компактним носієм» у 1° не потрібне.
>
> *Спирається на:* [[#^def-upper|верхній інтеграл]] · [[an.04.01 Riemann integral on the line#^def-integrable|інтегровність за Ріманом]]

^def-integrable

> [!thm] Теорема 27 і означення інтеграла · с. 524–525 · *The Lebesgue integral*
> $\vec F$ банахів, $\vec f$ інтегровна, $\vec f_n$ — апроксимуюча послідовність. Тоді $\int\vec f_n$ має границю, що не залежить від вибору послідовності. Ця границя — **інтеграл** $\int\vec f\,d\mu=\int\vec f\mu=\int\vec f(x)\,d\mu(x)=\int\vec f$ (IV, 3; 23). Інтегровні функції, рівні м. в., мають рівні інтеграли.
>
> $\vec f$ **інтегровна на $Y\subset X$**, якщо інтегровне її продовження нулем $\tilde f$; тоді $\int_Y\vec f=\int\tilde f$ (IV, 3; 24). Кожна етажна функція з компактним носієм інтегровна, і її інтеграл — (IV, 3; 14).
>
> *Спирається на:* [[#^def-integrable|інтегровність]] · [[an.04.01 Riemann integral on the line#^thm-integral|теорема 3 (Ріман)]] · [[an.02.11 Complete metric spaces#^def-complete|повнота]]

^thm-27

> [!proof]- Доведення (як теорема 3)
> 1. **Коші.** $\|\int\vec f_m-\int\vec f_n\|\le\int\|\vec f_m-\vec f_n\|\le\int^*\|\vec f-\vec f_m\|+\int^*\|\vec f-\vec f_n\|\to0$ — *(IV, 3; 15), нерівність трикутника, [[#^thm-25|монотонність і опуклість $\int^*$]]; для етажної $h\ge0$ $\int^*h=\int h$ (вона сама — найменша мажоранта)*.
> 2. **Границя** існує — *$\vec F$ повний*.
> 3. **Незалежність** — перемежовуємо дві апроксимуючі послідовності; перемежована теж апроксимуюча, її інтеграли збігаються, тож границі однакові.
> 4. **М. в. рівні** мають спільні апроксимуючі послідовності (означення вище). ∎

^proof-27

> [!thm] Теорема 28 і наслідки · с. 525–526 · *Linearity; additivity over sets; finite-measure step functions*
> $\vec f,\vec g$ інтегровні, $k$ — скаляр ⇒ $\vec f+\vec g$, $k\vec f$ інтегровні і $\int k\vec f=k\int\vec f$, $\int(\vec f+\vec g)=\int\vec f+\int\vec g$ (IV, 3; 25). μ-інтегровні функції утворюють векторний простір, а інтеграл — лінійне відображення в $\vec F$.
>
> **Наслідок 1.** $\vec f$ інтегровна на $Y\cup Z$ ⇔ інтегровна на $Y$ і на $Z$; тоді $\int_{Y\cup Z}\vec f=\int_Y\vec f+\int_Z\vec f$ (IV, 3; 26). *Потрібні умови — див. прогалину нижче.*
>
> **Наслідок 2.** Етажна $\vec f=\sum\vec f_i\varphi_{X_i}$ з $\mu(X_i)<\infty$ (замикання **не обов'язково** компактні) інтегровна, і (IV, 3; 14) справджується. Зокрема $\int\varphi_A=\mu(A)$ для вимірної $A$ скінченної міри.
>
> *Спирається на:* [[#^thm-27|теорема 27]] · [[an.04.01 Riemann integral on the line#^thm-linear|теорема 4 (Ріман)]] · [[#^thm-19|теорема 19]]

^thm-28

> [!proof]- Доведення
> **Лінійність.** Якщо $\vec f_n\to\vec f$, $\vec g_n\to\vec g$ в сенсі (IV, 3; 22), то $\int^*\|(\vec f+\vec g)-(\vec f_n+\vec g_n)\|\le\int^*\|\vec f-\vec f_n\|+\int^*\|\vec g-\vec g_n\|\to0$ — *[[#^thm-25|опуклість]]*. Далі — лінійність на етажних.
>
> **Наслідок 2.** Досить $\varphi_A$ (далі лінійність).
> 1. $K_n$ — зростаючі компакти, $\bigcup K_n=X$. За [[#^thm-19|теоремою 19]] $\mu(A)=\lim\mu(A\cap K_n)$ і $\mu(A-A\cap K_n)\to0$ — *неперервність знизу/зверху; тут потрібно $\mu(A)<\infty$*.
> 2. $\varphi_{A\cap K_n}$ — етажна з компактним носієм, $\int\varphi_{A\cap K_n}=\mu(A\cap K_n)$.
> 3. $\int^*(\varphi_A-\varphi_{A\cap K_n})=\mu^*(A-A\cap K_n)\to0$ — *(IV, 3; 18)*. Отже $\varphi_{A\cap K_n}$ — апроксимуюча послідовність, і $\int\varphi_A=\lim\mu(A\cap K_n)=\mu(A)$. ∎

^proof-28

> [!gap] Наслідок 1: потрібні вимірність і неперетинність
> Шварц формулює (IV, 3; 26) для «двох підмножин» $Y,Z$ і відсилає до доведення для $[a,b]\cup[b,c]$. Там відрізки перетинаються в точці, тобто в нуль-множині. Загалом потрібні дві умови:
> - **$\mu(Y\cap Z)=0$** для формули. Для $Y=Z=[0,1]$, $f=1$ ліва частина 1, права 2. Загальна формула — $\int_{Y\cup Z}=\int_Y+\int_Z-\int_{Y\cap Z}$.
> - **$Y,Z$ вимірні** для «⇒». $f=1$ інтегровна на $[0,1]=V\cup([0,1]\setminus V)$ ($V$ — Віталі). Але $\varphi_V$ не інтегровна: інтегровна функція вимірна (§4). «⇐» правильне завжди, якщо $Y\cap Z=\varnothing$: $\tilde f_{Y\cup Z}=\tilde f_Y+\tilde f_Z$.

^gap-cor-additivity

> [!thm] Теорема 29 · с. 526–527 · *‖∫f‖ ≤ ∫‖f‖*
> $\vec f$ інтегровна ⇒ $\|\vec f\|$ інтегровна і $\|\int\vec f\|\le\int\|\vec f\|$ (IV, 3; 27). Наслідки 1–5 теореми 5 переносяться; у 3 і 3₂ відрізок $[a,b]$ замінюємо вимірною $Y$, а $b-a$ — на $\mu(Y)$: $\|\int_Y\vec f\|\le\mu(Y)\sup_Y\|\vec f\|$.
>
> *Спирається на:* [[an.04.01 Riemann integral on the line#^thm-norm|теорема 5 (Ріман)]] · [[#^thm-27|теорема 27]]

^thm-29

Інтеграл Лебега **абсолютний**: разом з $\vec f$ інтегровна $\|\vec f\|$. Тому $\sin x/x$ на $[0,\infty[$, у якої невласний інтеграл Рімана дорівнює $\pi/2$, за Лебегом не інтегровна: $\int_0^{n\pi}|\sin x|/x\sim\frac2\pi\ln n$. Тест `test_sinc_improper_riemann_but_not_lebesgue`.

![[an.04.03-sinc.svg]]

> [!verify] с. 524–527: інтегровність, теореми 27–29
> Звірте (IV, 3; 22); «сумовна» як синонім; курсивне твердження про м. в. рівні функції; зауваження про 1°–3° (с. 424–425) і «обмеження з компактним носієм не потрібне для 1°». Теорема 27 — $\vec F$ **банахів**. (IV, 3; 23) з виноскою про позначення; (IV, 3; 24) з виноскою $\vec f\varphi_Y$; (IV, 3; 25); наслідок 1 — точне формулювання (чи є там «непересічні»?); наслідок 2 — «не обов'язково з компактним замиканням», доведення з $K_n$; (IV, 3; 27); заміну $[a,b]$ на $Y$ і $b-a$ на $\mu(Y)$ у наслідках 3, 3₂.

^verify-p524-int

### Теорема 30: інтеграл продовжує μ (с. 527–531)

Досі ми ніде не перевірили головного: що інтеграл Лебега **продовжує** вихідну лінійну форму. Міра Радона $\mu$ була задана як функціонал $\varphi\mapsto\mu(\varphi)$ на $\mathcal C(X)$. Потім ми побудували міри множин, етажні функції, верхні інтеграли — і новий функціонал $\varphi\mapsto\int\varphi\,d\mu$. Чи збігаються вони на $\mathcal C(X)$? Шварц називає цю теорему «вельми суттєвою». Доведення технічне, і сам автор з іронією зауважує, що це плата за обраний виклад (виноска на с. 490).

> [!thm] Теорема 30 · с. 527 · *The Lebesgue integral extends μ*
> Кожна $\varphi\in\mathcal C(X)$ (комплексна) μ-інтегровна, і $\int\varphi\,d\mu=\mu(\varphi)$.
>
> *Спирається на:* [[#^thm-27|теорема 27]] · [[#^def-outer-open|$\mu(O)=\sup\mu(\varphi)$]] · [[#^def-inner-compact|$\mu(K)=\inf\mu(\varphi)$]] · [[an.04.02 Radon measures on a locally compact space#^cor-urysohn|Урисон]] · [[an.04.02 Radon measures on a locally compact space#^cor-decomposable|розкладні функції]]

^thm-30

> [!proof]- Крок 1: неперервні з компактним носієм інтегровні (с. 527)
> $\vec f:X\to\vec F$ неперервна, носій — компакт $K$; $\mathscr V$ — компактний окіл $K$; $\varepsilon>0$.
> 1. **Околи.** Для кожного $a\in K$ є окіл $\mathscr V_a\subset\mathscr V$, на якому $\|\vec f(x)-\vec f(a)\|\le\varepsilon/\mu(\mathscr V)$ — *неперервність у $a$*.
> 2. **Скінченне покриття** $\mathscr V_{a_1},\dots,\mathscr V_{a_n}$ множини $K$ — *компактність*.
> 3. **Диз'юнктизація.** $C_1=\mathscr V_{a_1}$, $C_i=\mathscr V_{a_i}\cap\complement(\mathscr V_{a_1}\cup\dots\cup\mathscr V_{a_{i-1}})$ — борелівські, отже вимірні — *[[#^thm-borel|теорема про борелівські множини]]*.
> 4. **Етажна** $\vec f_\varepsilon=\vec f(a_i)$ на $C_i$ і $0$ поза $\bigcup\mathscr V_{a_i}$. Вона має компактний носій і $\|\vec f-\vec f_\varepsilon\|\le\varepsilon/\mu(\mathscr V)$ всюди. Поза $\mathscr V$ обидві нульові — *$K\subset\bigcup\mathscr V_{a_i}\subset\mathscr V$*.
> 5. **Оцінка.** $\int^*\|\vec f-\vec f_\varepsilon\|\le\frac{\varepsilon}{\mu(\mathscr V)}\mu(\mathscr V)=\varepsilon$ — *(IV, 3; 15) для мажоранти $\frac{\varepsilon}{\mu(\mathscr V)}\varphi_{\mathscr V}$*.

^proof-30-integrable

![[an.04.03-thm30-cover.webp]]

> [!thm] Лема 1 · с. 527–528
> $A$ вимірна, $\varphi\in\mathcal C(X)$ дійсна, $\varphi\le\chi_A$ ⇒ $\mu(\varphi)\le\mu(A)$.
>
> *Спирається на:* [[#^def-outer-open|міра відкритої множини]] · [[#^def-outer-inner|$\mu^*(A)=\inf_{O\supset A}\mu(O)$]] · [[an.04.02 Radon measures on a locally compact space#^cor-urysohn|наслідок 1 теореми 11]]

^lemma-30-1

> [!proof]- Доведення леми 1 (с. 528)
> «Очевидно» $\int\varphi\le\int\chi_A=\mu(A)$. Але нам треба $\mu(\varphi)$, а рівність $\mu(\varphi)=\int\varphi$ ще не доведена.
> 1. **Досить $\mu(\varphi)\le\mu(O)$** для кожної відкритої $O\supset A$ — *тоді беремо inf по $O$: $\mu(A)=\inf\mu(O)$ ([[#^def-outer-inner|означення]])*.
> 2. **Спрощення.** Можна вважати $\bar O$ компактним: замінимо $O$ на $O\cap\mathring{\mathscr V}$, де $\mathscr V$ — компактний окіл носія $\varphi$. Можна вважати $\varphi\ge0$: замінимо на $\varphi^+$ — *$\mu(\varphi)\le\mu(\varphi^+)$ для $\mu\ge0$*.
> 3. **Компакти** $K_n=\{\varphi\ge1/n\}$ — замкнені частини носія. До того ж $K_n\subset A\subset O$ — *$\varphi\le\chi_A$ і $\varphi\ge1/n>0$ ⇒ $x\in A$*.
> 4. **Зрізання.** $\alpha_n$ неперервна, $0\le\alpha_n\le1$, носій в $O$, $\alpha_n=1$ на $K_n$ — *[[an.04.02 Radon measures on a locally compact space#^cor-urysohn|Урисон]]*. $\varphi_n=\alpha_n\varphi$: носій в $O$, $0\le\varphi_n\le1$ ⇒ $\mu(\varphi_n)\le\mu(O)$ — *[[#^def-outer-open|$\mu(O)=\sup\mu(\psi)$ по таких $\psi$]]*.
> 5. **Похибка.** $|\varphi-\varphi_n|=(1-\alpha_n)\varphi\le1/n$ — *де $\alpha_n<1$, там $x\notin K_n$, тобто $\varphi<1/n$*. Носій у $\bar O$ (компакт), тож $\mu(\varphi-\varphi_n)\le\frac1n\|\mu\|_{\bar O}$.
> 6. **Разом:** $\mu(\varphi)\le\mu(O)+\frac1n\|\mu\|_{\bar O}$ для всіх $n$. ∎

^proof-lemma-30-1

> [!thm] Лема 2 · с. 528–529
> $\vec g$ — етажна з компактним носієм, $\|\vec g\|\le M$, $N$ — кількість етажів. Для кожного $\delta>0$ є розкладна неперервна $\vec\gamma$ з компактним носієм:
> 1. $\|\vec g-\vec\gamma\|\le NM$;
> 2. $\vec\gamma=\vec g$ поза множиною міри $\le\delta$;
> 3. якщо $\vec g$ скалярна (тож $\gamma\in\mathcal C(X)$): $|\int\gamma-\mu(\gamma)|\le\delta$;
> 4. $\vec g\ge0$ ⇒ $\vec\gamma\ge0$.
>
> Із 1° і 2°: $\int\|\vec g-\vec\gamma\|\le\delta NM$.
>
> *Спирається на:* [[#^thm-19|теорема 19 (регулярність)]] · [[an.04.02 Radon measures on a locally compact space#^cor-urysohn|Урисон]] · [[#^proof-30-integrable|крок 1]]

^lemma-30-2

> [!proof]- Доведення леми 2 (с. 528–529)
> $\vec g=\sum_{i=1}^N\vec g_i\chi_{A_i}$, $\vec g_i\ne0$.
> 1. **Компакт усередині, відкрита назовні.** $K_i\subset A_i\subset O_i$ з $\mu(O_i)-\mu(K_i)\le\delta/(NM')$, $M'=\max(M,1)$ — *$A_i$ вимірна скінченної міри: [[#^thm-19|теорема 19]]*.
> 2. **Шапочки.** $\gamma_i$ неперервна, $0\le\gamma_i\le1$, носій в $O_i$, $\gamma_i=1$ в околі $K_i$ — *Урисон*. $\vec\gamma=\sum\vec g_i\gamma_i$.
> 3. **1°.** $|\gamma_i-\chi_{A_i}|\le1$ ⇒ $\|\vec g-\vec\gamma\|\le\sum\|\vec g_i\|\,|\chi_{A_i}-\gamma_i|\le NM$.
> 4. **2°.** На $K_i$ $\gamma_i=\chi_{A_i}=1$; на $\complement O_i$ обидві 0. Тож $\gamma_i\ne\chi_{A_i}$ лише на $O_i-K_i$, міра $\le\delta/N$. Поза $\bigcup(O_i-K_i)$ (міра $\le\delta$) $\vec\gamma=\vec g$ — *для кожного $i$ точка або в $K_i$, або поза $O_i$; при цьому $K_i$ попарно не перетинаються*.
> 5. **3°.** $\chi_{K_i}\le\gamma_i\le\chi_{O_i}$, тож і $\int\gamma_i$, і $\mu(\gamma_i)$ лежать між $\mu(K_i)$ і $\mu(O_i)$ — *для $\int$: монотонність; для $\mu$: [[#^def-inner-compact|означення $\mu(K)$]] і [[#^def-outer-open|$\mu(O)$]]*. Тому $|\int\gamma_i-\mu(\gamma_i)|\le\delta/(NM)$ і
> $$\Bigl|\int\gamma-\mu(\gamma)\Bigr|\le\sum_{i=1}^N|g_i|\,\Bigl|\int\gamma_i-\mu(\gamma_i)\Bigr|\le M\frac{\delta}{NM}N=\delta.\qquad(IV, 3; 28)$$
> 6. **4°:** $\vec g_i\ge0$, $\gamma_i\ge0$. ∎

^proof-lemma-30-2

![[an.04.03-lemma2-ramps.svg]]

> [!proof]- Крок 2: $\int\varphi=\mu(\varphi)$ (с. 529–530)
> $\varphi\in\mathcal C(X)$, $\varepsilon>0$.
> 1. **Етажна пара.** Є етажні $g$ і $h\ge0$ з компактними носіями, для яких $|\varphi-g|\le h$ і $\int h\le\varepsilon/2$ — *зауваження 2° с. 524 (аналог с. 424)*. $M$ — максимум модулів $1,\varphi,g,h$; $N$ — максимальна кількість етажів $g$ і $h$.
> 2. **Лема 2** для $g$ і $h$ з $\delta=\varepsilon/[2(1+5MN)]$ дає неперервні $\alpha,\beta$ з компактними носіями і властивостями 1°–4°. Розкладемо
> $$\Bigl|\int\varphi-\mu(\varphi)\Bigr|\le\Bigl|\int\varphi-\int\alpha\Bigr|+\Bigl|\int\alpha-\mu(\alpha)\Bigr|+|\mu(\alpha)-\mu(\varphi)|.\qquad(IV, 3; 29)$$
> 3. **Перший доданок.** $|\varphi-\alpha|\le h+|g-\alpha|$, а $|g-\alpha|\le NM$ лише на множині міри $\le\delta$ (і 0 поза нею). Отже $|\int\varphi-\int\alpha|\le\varepsilon/2+\delta NM$ (IV, 3; 30).
> 4. **Другий:** $|\int\alpha-\mu(\alpha)|\le\delta$ (IV, 3; 31) — *лема 2, 3°*.
> 5. **Третій.** $|\mu(\alpha)-\mu(\varphi)|\le\mu(|\alpha-\varphi|)$ — *$\mu\ge0$*. Оцінимо $|\alpha-\varphi|\le\beta+|h-\beta|+|g-\alpha|$. Функція $\psi=(|\alpha-\varphi|-\beta)^+$ неперервна з компактним носієм. Вона нульова поза вимірною множиною міри $\le2\delta$, а на ній $\le2NM$. Лема 1 для $\psi/(2NM)$: $\mu(\psi)\le4NM\delta$ (IV, 3; 32).
> 6. **Підсумок Шварца:** $|\int\varphi-\mu(\varphi)|\le\varepsilon/2+\delta NM+\delta+4\delta NM\le\varepsilon$ (IV, 3; 33). $\varepsilon$ довільне ⇒ рівність. ∎ *(Але див. прогалину.)*

^proof-30

> [!gap] У кроці 5 загубився доданок $\mu(\beta)$
> З $|\alpha-\varphi|\le\beta+\psi$ і $\mu\ge0$ випливає $\mu(|\alpha-\varphi|)\le\mu(\beta)+\mu(\psi)$, а не $\le\mu(\psi)$. Доданок $\mu(\beta)$ малий, але не нульовий: $\mu(\beta)\le\int\beta+\delta\le\int h+\int|h-\beta|+\delta\le\varepsilon/2+\delta NM+\delta$ — *лема 2, 3° і 1°–2° для $h$*. Повна оцінка: $\varepsilon+6\delta NM+2\delta$, що трохи більше $\varepsilon$. Виправлення — інші сталі: беремо $\int h\le\varepsilon/4$ і $\delta=\varepsilon/[4(1+3NM)]$. Тоді сума $\le\varepsilon/2+2\delta(1+3NM)\le\varepsilon$. Висновок теореми не змінюється.

^gap-thm30

> [!thm] Наслідки теореми 30 і зауваження · с. 530–531 · *A Radon measure is determined by open sets*
> **Наслідок 1.** Міра Радона $\mu\ge0$ визначена мірами відкритих множин (або компактів): дві міри $\ge0$, рівні на відкритих множинах, збігаються. (Довільно задавати міри відкритих множин не можна.)
>
> **Наслідок 2.** Міра Радона $\mu\ge0$ на $\mathbb R$ визначена мірами відкритих інтервалів (або відрізків). Зокрема, $dx$ — єдина міра з $\mu(]a,b[)=b-a$.
>
> **Зауваження.** Нехай $\varphi$ неперервна скалярна з некомпактним носієм, але носій $\mu$ перетинає носій $\varphi$ по компакту $K$. Тоді $\mu(\varphi)$ визначено [[an.04.02 Radon measures on a locally compact space#^thm-extension|теоремою 16]]. Якщо $\mu\ge0$, то $\varphi$ μ-інтегровна і $\int\varphi\,d\mu=\mu(\varphi)$.
>
> *Спирається на:* [[#^thm-30|теорема 30]] · [[#^def-outer-inner|зовнішня і внутрішня міри]] · [[an.04.02 Radon measures on a locally compact space#^def-support|носій міри]]

^cor-30

> [!proof]- Доведення
> **Наслідок 1.** $\mu(K)=\inf_{O\supset K}\mu(O)$, $\mu(O)=\sup_{K\subset O}\mu(K)$ — відомі одні, відомі й інші. Тоді відомі зовнішні й внутрішні міри всіх множин, отже, вимірність, міри, етажні інтеграли, верхні інтеграли й інтеграли всіх функцій. Зокрема відоме $\int\varphi\,d\mu=\mu(\varphi)$ для $\varphi\in\mathcal C(X)$ — *теорема 30*. А це і є $\mu$.
>
> **Наслідок 2.** $\mu([a,b])=\lim_{\varepsilon\to0}\mu(]a-\varepsilon,b+\varepsilon[)$, $\mu(]a,b[)=\lim\mu([a+\varepsilon,b-\varepsilon])$ — *неперервність зверху/знизу ([[#^thm-19|теорема 19]])*. Кожна відкрита $O\subset\mathbb R$ — зліченне диз'юнктне об'єднання інтервалів (компоненти зв'язності) — *σ-адитивність*. Далі — наслідок 1.
>
> **Зауваження.** $\alpha\in\mathcal C(X)$, $\alpha=1$ в околі $K$; за означенням $\mu(\varphi)=\mu(\alpha\varphi)=\int\alpha\varphi\,d\mu$ — *теорема 30*. На носії $\mu$ $\alpha\varphi=\varphi$: там або $\alpha=1$, або $\varphi=0$. А доповнення носія — нуль-множина — *зауваження 3° с. 492*. Отже $\varphi=\alpha\varphi$ μ-м. в., і $\int\varphi=\int\alpha\varphi=\mu(\varphi)$. ∎

^proof-cor-30

> [!verify] с. 527–531: теорема 30, леми 1–2, наслідки
> Звірте: побудову $C_i$ і $\vec f_\varepsilon$ (оцінка $\varepsilon/\mu(\mathscr V)$); лему 1 (заміна $O$ на $O\cap\mathring{\mathscr V}$, $\varphi^+$, $K_n=\{\varphi\ge1/n\}$, оцінка $\frac1n\|\mu\|_{\bar O}$); лему 2 ($M'=\max(M,1)$, $\delta/NM'$, (IV, 3; 28), виноска про розкладні функції — наслідок 8 теореми 11); доведення теореми: $\delta=\varepsilon/[2(1+5MN)]$, (IV, 3; 29)–(IV, 3; 33), особливо (IV, 3; 32) — «$\le2\delta\cdot2NM$» без $\mu(\beta)$; іронічне зауваження; наслідки 1–2 з виноскою; зауваження про некомпактний носій з виноскою.

^verify-p527-thm30

### Ріман проти Лебега; теорема 32 (с. 531–533)

> [!thm] Теорема 31 · с. 531–532 · *Riemann ⇒ Lebesgue*
> 1°. $f\ge0$ обмежена з компактним носієм на $\mathbb R$ ⇒ верхній інтеграл Рімана $\ge$ верхнього інтеграла Лебега (за $dx$).
> 2°. $\vec f:\mathbb R\to\vec F$ інтегровна за Ріманом ⇒ інтегровна за Лебегом, і інтеграли рівні.
>
> Обернене хибне: $\chi_{\mathbb Q\cap[0,1]}$ має верхній інтеграл Рімана 1 і Лебега 0. Вона інтегровна за Лебегом (м. в. нуль), але не за Ріманом.
>
> *Спирається на:* [[an.04.01 Riemann integral on the line#^def-upper|верхній інтеграл Рімана]] · [[#^def-upper|верхній інтеграл Лебега]] · [[#^thm-27|теорема 27]]

^thm-31

> [!proof]- Доведення (с. 531–532)
> 1. **1°.** Кожна ступінчаста функція (сталі на інтервалах) етажна — *інтервали вимірні*. Тож інфімум для Лебега береться по ширшій множині мажорант, і $\int^{*L}f\le\int^{*R}f$.
> 2. **Строгість.** Для $\chi_{\mathbb Q\cap[0,1]}$: $\int^{*R}=1$ (кожна ступінчаста мажоранта $\ge1$ на $[0,1]$ поза скінченною кількістю точок). А $\int^{*L}=\mu^*(\mathbb Q\cap[0,1])=0$ — *(IV, 3; 18), [[#^thm-20|теорема 20]]*.
> 3. **2°.** Апроксимуюча послідовність Рімана $\vec f_n$ (ступінчасті з компактними носіями — отже етажні): $\int^{*L}\|\vec f-\vec f_n\|\le\int^{*R}\|\vec f-\vec f_n\|\to0$ — *1°*. Тож вона апроксимуюча і для Лебега, і $\int^L\vec f=\lim\int^L\vec f_n=\lim\int^R\vec f_n=\int^R\vec f$ — *на ступінчастих (IV, 3; 14) = (IV, 1; 4)*. ∎

^proof-31

> [!thm] Теорема 32 · с. 532–533 · *Continuous functions are dense*
> Кожна неперервна $\vec f:X\to\vec F$ з компактним носієм інтегровна. $\vec f$ інтегровна ⇔ для кожного $\varepsilon>0$ є неперервна $\vec g$ з компактним носієм, $\int^*\|\vec f-\vec g\|\le\varepsilon$ ⇔ є апроксимуюча послідовність з неперервних функцій з компактним носієм. Їх можна вибрати розкладними.
>
> **Зауваження.** Для $\vec F=\mathbb C$ це особливо зручно: $\int f=\lim\mu(g_n)$ — інтеграл виражається безпосередньо через лінійну форму $\mu$ на $\mathcal C(X)$.
>
> *Спирається на:* [[#^proof-30-integrable|теорема 30, крок 1]] · [[#^lemma-30-2|лема 2]]

^thm-32

> [!proof]- Доведення (с. 533)
> 1. **⇐.** Нехай $\vec\gamma$ неперервна з компактним носієм і $\int^*\|\vec f-\vec\gamma\|\le\varepsilon/2$. $\vec\gamma$ інтегровна (крок 1 теореми 30): є етажна $\vec g$ з $\int^*\|\vec\gamma-\vec g\|\le\varepsilon/2$. Тоді $\int^*\|\vec f-\vec g\|\le\varepsilon$ — *[[#^thm-25|опуклість]]*. (У Шварца цей крок названо «отже».)
> 2. **⇒.** Етажна $\vec g$ з компактним носієм, $\int^*\|\vec f-\vec g\|\le\varepsilon/2$. Лема 2 дає розкладну неперервну $\vec\gamma$ з $\int\|\vec g-\vec\gamma\|\le\delta NM$. При $\delta=\varepsilon/(2NM)$ маємо $\int^*\|\vec f-\vec\gamma\|\le\varepsilon$. ∎

^proof-32

![[an.04.03-l1-vs-sup.svg]]

Наприкінці Шварц прибирає ще одну незручність: **функції, визначені майже всюди**. Якщо $f\ge0$ визначена поза нуль-множиною, продовжимо її як завгодно до $\tilde f\ge0$ на $X$. Будь-які два продовження рівні м. в., тож $\int^*\tilde f$ від продовження не залежить ([[#^thm-24|теорема 24]]). Це число і є $\int^*f$. Так само для $\vec f$ зі значеннями в $\vec F$: інтегровність і $\int\vec f$ не залежать від продовження. Тому можна інтегрувати $1/x$ (не визначена в 0), похідну ліпшицевої функції (існує м. в.), границю м. в. збіжної послідовності.

^def-ae-defined

> [!verify] с. 531–533: теореми 31–32, функції, визначені м. в.
> Звірте: 1° і 2° теореми 31 (у 1° — обмежена $f\ge0$ з компактним носієм, «Римана ≥ Лебега»); посилання «на с. 492 ми бачили, що $\int^{*R}f=1$» (чи с. 492?); формулювання теореми 32 з виноскою про розкладні функції; доведення з $\delta=\varepsilon/2NM$; зауваження про $\vec F=\mathbb C$; означення інтеграла функції, визначеної м. в.

^verify-p531-thm31

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $\mu^*(]a,b[)=\mu_*([a,b])$ | немає атомів на кінцях | $\delta_0$: $\mu^*(]0,1[)=0$, $\mu_*([0,1])=1$ |
| $\mu^*$ адитивна на неперетинних | множини вимірні | Віталі: $\sum\mu^*(A_{n\alpha})=+\infty\ne2\pi$ |
| $\mu(A-B)=\mu(A)-\mu(B)$ | $\mu(B)<\infty$ | $C\cup D$ і $C=\complement[a,b]$: різниця $D$ неізмірна |
| перетин псевдовимірних псевдовимірний | скінченні міри | $[a,b]\cap(D\cup\complement[a,b])=D$ |
| $\mu(\bigcap A_n)=\lim\mu(A_n)$ | $\mu(A_n)<\infty$ | $\{|x|\ge n\}$: $+\infty\not\to0$ |
| σ-адитивність | зліченна сім'я | $[0,1]=\bigcup_{x}\{x\}$, $1\ne\sum0$ |
| вимірна ⇒ псевдовимірна | $X$ зліченний на нескінченності | загалом потрібна «локальна вимірність» |
| скінченне покриття бачить міру | — | жорданів об'єм $\mathbb Q\cap[0,1]$ дорівнює 1, лебегова міра — 0 |
| нуль-множина «мала» | — | канторова множина: міра 0, потужність континууму |
| кон'юнкція м. в. властивостей м. в. | зліченна сім'я | $P_a$=«$x\ne a$», $a\in\mathbb R$ |
| м. в. рівна неперервній ⇒ м. в. неперервна | — | $\mathbf 1_{\mathbb Q}$ (вправа 8) |
| вимірна ⇔ м. в. границя етажних | $F$ сепарабельний | $t\mapsto\mathbf 1_{[0,t]}\in\ell^\infty$ |
| $g\circ f$ вимірна | $g$ неперервна (борелівська) | лебег-вимірна $g$ може зіпсувати вимірність |
| етажні наближення рівномірні | $f(X)$ у компакті | $f(x)=1/x$ на $]0,1]$: лише поточково |
| $\int^*(f+g)=\int^*f+\int^*g$ | $f,g$ вимірні | $\varphi_V$, $\varphi_{[0,1]\setminus V}$: $1<1+\mu^*(V)$ |
| $f$ скінченна всюди ⇒ $\int^*f<\infty$ | — | $1/x$ на $]0,1]$: $\int^*=\infty$ |
| невласно інтегровна ⇒ інтегровна за Лебегом | $\int|f|<\infty$ | $\sin x/x$ на $[0,\infty[$ |
| інтегровна за Лебегом ⇒ за Ріманом | — | $\chi_{\mathbb Q\cap[0,1]}$ |
| (IV, 3; 26) | $\mu(Y\cap Z)=0$, $Y,Z$ вимірні | $Y=Z=[0,1]$; $Y=V$ (Віталі) |
| $\int\varphi_A=\mu(A)$ | $\mu(A)<\infty$ | $\varphi_{[0,\infty[}$ не інтегровна |
| $L^1$-наближення ⇒ рівномірне | — | $\mathbf 1_{[0,1]}$ і трапеції |

Тести: `test_atom_on_boundary_open_vs_compact_iv_3_4_and_52`, `test_continuity_from_above_fails_infinite_measure`, `test_rationals_lebesgue_zero_but_jordan_one`, `test_difference_formula_needs_finite_measure`, `test_countable_conjunction_of_ae_properties_thm21`, `test_sandwich_iv_3_13_strict_on_both_sides`.

![[an.04.03-rational-cover.svg]]

## Застосування

Міра множин — це те, що робить можливими ймовірність як теорію, граничні переходи під інтегралом і всю статистику неперервних величин. Частина 1 дає фундамент: які множини «можна міряти» і чому міра поводиться добре на зліченних операціях.

### Ймовірність і статистика

> [!app] Події, ймовірність і σ-алгебри
> Модель Колмогорова — це $(\Omega,\mathscr F,P)$, де $\mathscr F$ — σ-алгебра, а $P$ — міра з $P(\Omega)=1$. Теорема 19 — список того, що з подіями можна робити: доповнення, зліченні об'єднання й перетини. Неперервність знизу дає $P(\exists n:A_n)=\lim P(A_1\cup\dots\cup A_n)$. Неперервність зверху (скінченна міра — завжди!) дає праву неперервність функції розподілу (задача 1). У ймовірності 5° працює без застережень саме тому, що $P\le1$. Різниця між $P(X<x)$ і $P(X\le x)$ — та сама, що між $\mu^*(]-\infty,x[)$ і $\mu_*(]-\infty,x])$ для атома в $x$.

> [!app] Фільтрації: σ-алгебра як інформація
> У стохастичних процесах σ-алгебра $\mathscr F_t$ — «що відомо до моменту $t$». Подія належить $\mathscr F_t$, якщо до моменту $t$ уже ясно, сталась вона чи ні. Фільтрація $\mathscr F_0\subset\mathscr F_1\subset\dots$ — зростання знань. Мартингали, зупинки (stopping times), умовне сподівання $E[X\mid\mathscr F_t]$ в RL, фінансах (хеджування без «зазирання в майбутнє») і фільтрі Калмана визначаються через вимірність відносно $\mathscr F_t$. На скінченній $\Omega$ це просто розбиття на атоми (задача 2).

### Machine learning / deep learning

> [!ml] Чому «майже напевно» і чому щільності
> Неперервний розподіл (нормальний, нормалізуючий потік, дифузійна модель) приписує кожній *точці* ймовірність 0. Говорити можна лише про ймовірності вимірних множин. Тому лог-правдоподібність — це густина $p=dP/dx$, а не ймовірність точки, і вона може бути $>1$. Mixed-розподіли (атоми + густина) — квантовані дані, ReLU-активації ($P(\text{вихід}=0)>0$), «zero-inflated» моделі. У них функція втрат мусить рахувати атомну частину окремо. Це і є наша пара $\mu^*$/$\mu_*$: атом на межі змінює відповідь.

> [!ml] Зліченна підадитивність як union bound
> (IV, 3; 6) у ймовірності — **union bound** $P(\bigcup A_n)\le\sum P(A_n)$. На ньому стоять PAC-оцінки узагальнення для скінченних класів гіпотез, оцінки «найгіршого випадку» в adversarial robustness, поправка Бонфероні для множинних тестів і аналіз схем на кшталт Bloom filter. Задача 3 показує, коли union bound грубий: множини сильно перекриваються.

### Scientific ML і чисельні методи

> [!app] Монте-Карло і міра множини
> Міра множини $A\subset[0,1]^d$ дорівнює $\int\mathbf 1_A$, і Монте-Карло оцінює її як частку випадкових точок в $A$ — з похибкою $O(N^{-1/2})$ незалежно від $d$. Але це працює лише для вимірних $A$, і лише міра (а не «жорданів об'єм») узгоджена з такою оцінкою. Для $A=\mathbb Q\cap[0,1]$ ймовірність влучити — 0, хоча на будь-якій скінченній сітці множина виглядає «повною» (рисунок вище). Для PINN і операторних мереж це означає: залишок, що дорівнює нулю на множині колокаційних точок нульової міри, ще нічого не гарантує. Потрібен контроль на множинах додатної міри (або гладкість).

### Фізика й сигнали

> [!app] Маса, заряд, енергія як міри
> Розподіл маси в тілі — міра; маса області $A$ — $\mu(A)$. Внутрішня міра компакта — «скільки маси напевно всередині» (з урахуванням точкових мас на межі). Зовнішня міра відкритої області — «скільки маси строго всередині». Для точкових зарядів на поверхні провідника (атоми на межі) це не педантизм: потік через замкнену поверхню за теоремою Гаусса залежить від того, чи зараховано заряд на ній. Спектральна міра сигналу розкладається на дискретну частину (лінії спектра) і неперервну (шум): атоми — синусоїди, густина — широкосмуговий фон.

### Частина 2: нуль-множини, «майже всюди», вимірні функції

> [!app] Ймовірність: «майже напевно»
> Теорема 21 — причина, чому в ймовірності можна безкарно вимагати зліченну кількість подій «майже напевно». Посилений закон великих чисел (вибіркове середнє $\to EX$ м. н.), збіжність SGD «майже напевно» за умов Роббінса — Монро, теорема Бореля про нормальні числа — усі вони зводяться до зліченного перетину подій ймовірності 1. Ці події часто визначено через раціональні $\varepsilon=1/k$, щоб сім'я була зліченною. Контрприклад з незліченною сім'єю показує, чому «для всіх $\varepsilon>0$» не можна залишити як є.

> [!ml] Вимірність робить випадкові величини випадковими
> Випадкова величина — це вимірна функція $X:\Omega\to\mathbb R$. Лише для вимірних функцій визначені розподіли, сподівання, втрати. Наслідки 1–3 теореми 23₂ гарантують, що все, що ми будуємо з вимірних «цеглин», вимірне: суми, добутки, композиції з неперервними (активаціями), поточкові границі (теорема 23: навчання до збіжності). Тому вихід нейромережі з вимірним входом — випадкова величина, і $E[\text{loss}]$ має сенс. Борелівські функції потрібні, коли композиція лише вимірна (гілки `if`, `argmax`): композиція лебег-вимірних функцій може бути невимірною, а борелівських — завжди борелівська.

> [!ml] Похідна «майже всюди»
> ReLU, max-pooling, $|x|$, hinge loss недиференційовні на нуль-множинах. За теоремою Радемахера ліпшицева функція диференційовна м. в. Autodiff повертає якусь конвенцію в точках розриву похідної. Математично це коректно, якщо вхід має розподіл без атомів у цих точках: нуль-множина не впливає на очікуваний градієнт. Але атоми бувають (dropout, вихід попереднього ReLU, квантування), і тоді конвенція має значення (задача 6).

> [!app] Сигнали: квантування й АЦП
> Квантування — етажна функція сигналу: скінченна кількість рівнів на вимірних множинах часу. Зауваження 4° (значення в компакті ⇒ рівномірна збіжність етажних наближень) — це теорема про те, що АЦП з $b$ бітами наближає обмежений сигнал з похибкою $\le\Delta/2=2^{-b}$ рівномірно. Відношення сигнал/шум квантування $\approx6{,}02b+1{,}76$ дБ — звідси (задача 4).

> [!app] Фізика: сингулярні спектри і фрактали
> Сингулярно неперервні міри, як канторова, — не лише курйоз. Спектральна міра гамільтоніана Фібоначчі (одновимірний квазікристал) сингулярно неперервна: енергетичний спектр — канторова множина нульової міри Лебега. Фрактальна вимірність канторової множини — $\log2/\log3\approx0{,}63$. Міри на фракталах (гаусдорфові) потрібні в динамічних системах: дивні атрактори несуть природну інваріантну міру, сингулярну відносно об'єму.

### Частина 3: інтеграл Лебега

> [!app] Ймовірність: сподівання — це інтеграл Лебега
> $E[X]=\int X\,dP$ — інтеграл за мірою $P$ на просторі $\Omega$, де немає ні інтервалів, ні сум Рімана. Побудова через етажні функції («прості випадкові величини») — та сама, що в Шварца. Теорема 26 у мові ймовірностей — **нерівність Маркова** $P(X\ge t)\le E X/t$. З неї випливають Чебишов ($P(|X-EX|\ge t)\le\operatorname{Var}X/t^2$) і Чернов ($P(X\ge t)\le e^{-\lambda t}Ee^{\lambda X}$) — основа PAC-оцінок і концентрації міри. Формула «пирога шарів» $E X=\int_0^\infty P(X>t)\,dt$ — це сума Лебега з нескінченно тонкими шарами (задача 7).

> [!ml] L¹ і функції втрат
> Теорема 32 — щільність $C_c$ в $L^1$ — пояснює, чому нейромережі (неперервні функції) можуть наближати **розривні** цільові функції в середньому: класифікатор з розривною межею класів наближається неперервним $\sigma(\text{logit})$ у нормі $L^1(P)$, але ніколи рівномірно (рисунок до теореми 32). Абсолютність інтеграла (теорема 29) — причина, чому $E|\text{loss}|<\infty$ є умовою коректності ризику, а не технічною деталлю.

> [!ml] Gradient clipping як зрізка $f_{M,K}$
> Зрізка $\min(f,M)$ з означення верхнього інтеграла — це рівно обрізання градієнтів або винагород у RL. Для важкохвостих величин ($E f^2=\infty$) обрізання міняє нескінченну дисперсію на скінченний зсув $\int(f-M)^+$. Оптимальний рівень балансує зсув і дисперсію; для $f=x^{-1/2}$ він дорівнює $M^*\approx\sqrt n$ (задача 9).

> [!app] Scientific ML: слабкі формулювання
> Слабка форма PDE $\int\nabla u\cdot\nabla v\,dx=\int fv\,dx$ (FEM, PINN з варіаційними втратами, Deep Ritz) потребує лише інтегровності $f$ і $|\nabla u|^2$ — інтегралів Лебега. Розривні коефіцієнти (композитні матеріали) і джерела, визначені м. в., законні саме тому, що інтеграл не бачить нуль-множин (функції, визначені м. в.). Теорема 30 гарантує, що для неперервних даних нічого не змінюється порівняно з класичним інтегралом.

> [!app] Бази даних і обчислення: сума Лебега — це GROUP BY
> Сума Рімана обходить рядки по порядку ключа. Сума Лебега групує їх за **значенням**: `SELECT value, SUM(weight) GROUP BY value`, а потім $\sum v\cdot\mu\{f=v\}$. Так працюють гістограми в оптимізаторах запитів, квантильні скетчі й обчислення моментів за стиснутими (dictionary-encoded) стовпцями. Кількість різних значень там мала, навіть коли рядків мільярди.

> [!app] Фізика: міра визначається відкритими множинами
> Наслідки 1–2 теореми 30 кажуть, що міру на $\mathbb R$ досить знати на інтервалах. У фізиці це принцип вимірювання: спектр, розподіл заряду чи ймовірність детектування повністю визначаються відповідями «скільки потрапило у вікно $]a,b[$». На цьому побудована спектральна теорема: спектральна міра оператора задана на інтервалах через $\langle E(]a,b[)\psi,\psi\rangle$.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| простір з мірою | measure space (Radon) | пространство с мерой | espace mesuré |
| зовнішня міра | outer measure | внешняя мера | mesure extérieure |
| внутрішня міра | inner measure | внутренняя мера | mesure intérieure |
| псевдовимірна множина | pseudo-measurable set | псевдоизмеримое множество | ensemble pseudo-mesurable |
| вимірна множина | measurable set | измеримое множество | ensemble mesurable |
| міра множини | measure of a set | мера множества | mesure d'un ensemble |
| σ-алгебра | σ-algebra, σ-field | σ-алгебра | tribu |
| борелівська множина | Borel set | борелевское множество | borélien |
| універсально вимірна | universally measurable | универсально измеримая | universellement mesurable |
| неперервність знизу / зверху | continuity from below / above | — | continuité croissante / décroissante |
| кутова міра | angular (arc-length) measure | угловая мера | mesure angulaire |
| атом σ-алгебри | atom of a σ-algebra | атом σ-алгебры | atome |
| множина нульової міри, нуль-множина | null set | множество нулевой меры | ensemble négligeable |
| майже всюди | almost everywhere (a.e.) | почти всюду | presque partout |
| досконала множина | perfect set | совершенное множество | ensemble parfait |
| сепарабельний простір | separable space | сепарабельное пространство | espace séparable |
| μ-вимірна функція | μ-measurable function | μ-измеримая функция | fonction μ-mesurable |
| μ-етажна функція | μ-step (simple) function | μ-этажная функция | fonction étagée |
| допустиме розбиття | admissible partition | допустимое разбиение | partition admissible |
| борелівська функція | Borel function | борелевская функция | fonction borélienne |
| канторова міра | Cantor measure | — | mesure de Cantor |
| верхній інтеграл | upper integral | верхний интеграл | intégrale supérieure |
| μ-інтегровна, сумовна | μ-integrable, summable | μ-интегрируемая, суммируемая | μ-intégrable, sommable |
| апроксимуюча послідовність | approximating sequence | аппроксимирующая последовательность | suite approximante |
| інтеграл Лебега | Lebesgue integral | интеграл Лебега | intégrale de Lebesgue |
| нерівність опуклості | convexity inequality | неравенство выпуклости | inégalité de convexité |
| нерівність Маркова | Markov's inequality | неравенство Маркова (Чебышёва) | inégalité de Markov |
| розкладна функція | decomposable function | разложимая функция | fonction décomposable |

> [!verify] Терміни
> Зі скану: «внешней мерой», «внутренней мерой», «псевдоизмеримо», «измеримым», «мерой множества», «σ-алгеброй частей», «tribu» (у виносці редактора), «борелевской», «универсально измерима», «угловой мерой», «пространством с мерой», «нулевую меру», «почти всюду», «совершенно», «сепарабельно», «μ-измеримо», «μ-этажным», «допустимым разбиением», «борелевским». «Атом σ-алгебри», «неперервність знизу/зверху», «канторова міра» — наші доповнення. *Étagée* — французький оригінал Шварца; звідси «этажная». Частина 3: «верхним интегралом», «интегрируема», «суммируемая», «аппроксимирующей последовательностью», «неравенством выпуклости», «разложимой». «Нерівність Маркова» — наша назва: Шварц формулу (IV, 3; 19) не називає.

^verify-terms-sets

## Код і тести

- Математика: `src/mathkit/core/measure_sets.py` (поняття «міра множин»):
  - $\mu^*(O)$ і $\mu_*(K)$ для мір $p\,dx+\sum c_\nu\delta$ на прямій: `outer_open`, `inner_compact`;
  - свідки sup/inf: `inside_plateau`, `outside_plateau`, `outer_open_approx`, `inner_compact_approx`;
  - доведення (IV, 3; 2): `subadditivity_split`;
  - покриття: `merge_intervals`, `union_length`, `rationals`, `countable_cover`, `jordan_outer`;
  - функція розподілу: `cdf_from_measure`, `cdf_left`;
  - орбіти повороту: `rotation_orbit`, `min_gap`;
  - σ-алгебри: `sigma_algebra`, `atoms`, `is_sigma_algebra`, `borel_finite`, `finite_measure_of`.
- Частина 2 — `src/mathkit/core/measurable.py` (поняття «вимірна функція»):
  - канторова міра: `cantor_measure_level`, `cantor_point`, `ternary_digits`, `cantor_sample` (сама множина й драбина — `cardinality.cantor_intervals`, `in_cantor`, `cantor_function` з §01.05; функція Томе — `logic.thomae`);
  - щільна нуль-множина: `dense_null_cover`;
  - сендвіч (IV, 3; 13): `sandwich_sets`;
  - теорема 23₂: `ball_index`, `step_approx`, щільна послідовність `van_der_corput`; стандартне наближення `dyadic_simple`.
- Частина 3 — `src/mathkit/core/lebesgue_integral.py` (поняття «інтеграл Лебега»):
  - (IV, 3; 14): `step_integral`, `half_open_measure`;
  - верхній інтеграл: `truncation`, `truncated_integrals`, `sqrt_truncated_exact`, `harmonic_truncated_exact`;
  - теорема 26: `markov_check`, `markov_extremal`; суми Лебега: `lebesgue_sums`, `layer_cake`;
  - лема 2: `ramp_continuous`, `step_eval`; теорема 30: `cover_step`, `cover_step_integral`;
  - теорема 32 і контрприклади: `l1_distance`, `indicator`, `sinc_integral`, `sinc_abs_integral`;
  - задача 9: `clipped_moments`, `clipped_mse`, `best_clip`.
- Тести: `tests/theorems/test_an_04_03_measure_sets.py` (20 тестів; hypothesis — підадитивність на випадкових об'єднаннях інтервалів і нульова зовнішня міра зліченних множин) і `tests/theorems/test_an_04_03_measurable.py` (18 тестів; hypothesis — адреси канторової множини й похибка етажних наближень), `tests/theorems/test_an_04_03_lebesgue_integral.py` (23 тести; hypothesis — (IV, 3; 15), теорема 25 на етажних, Маркова, лема 2).
- Рисунки: `src/mathkit/figures/analysis/an_04_lebesgue_sets.py` (11; підадитивність і орбіти — анімації) і `src/mathkit/figures/analysis/an_04_measurable_functions.py` (8; щільна нуль-множина й теорема 23₂ — анімації), `src/mathkit/figures/analysis/an_04_lebesgue_integral.py` (10; зрізки й теорема 30 — анімації).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/LebesgueExtension.lean`
> У mathlib міра — функція множин; зв'язок із функціоналом — теорема Ріса — Маркова — Какутані.
> - (IV, 3; 6): `Atlas.An0403.outer_mono`, `Atlas.An0403.outer_iUnion_le`;
> - теорема 19, 3°: `Atlas.An0403.additive_disjoint`; 4°: `Atlas.An0403.from_below`; 5°: `Atlas.An0403.from_above`;
> - контрприклад до 5°: `Atlas.An0403.tails_infinite`, `Atlas.An0403.tails_empty`;
> - теорема 19, 1°: `Atlas.An0403.open_meas`, `Atlas.An0403.closed_meas`;
> - (IV, 3; 5): `Atlas.An0403.volume_open_interval`; зліченні множини: `Atlas.An0403.rationals_null`;
> - теорема 20: `Atlas.An0403.null_iUnion`; теорема 21: `Atlas.An0403.ae_countable_and`; теорема 22: `Atlas.An0403.comp_continuous`;
> - теорема 23: `Atlas.An0403.limit_measurable`, `Atlas.An0403.limit_ae_measurable`;
> - частина 3: теорема 24 — `Atlas.An0403.upper_congr_ae`; теорема 25 — `Atlas.An0403.upper_mono`, `Atlas.An0403.upper_add` (для вимірної $f$ — рівність), `Atlas.An0403.upper_const_mul`; (IV, 3; 18) — `Atlas.An0403.upper_indicator`;
> - теорема 26: `Atlas.An0403.markov`, `Atlas.An0403.finite_ae`, `Atlas.An0403.zero_ae`; теореми 27–29: `Atlas.An0403.integral_ae`, `Atlas.An0403.integral_additive`, `Atlas.An0403.integral_indicator`, `Atlas.An0403.norm_integral`;
> - теореми 30, 32: `Atlas.An0403.continuous_compact_integrable`, `Atlas.An0403.dense_continuous`; наслідок 2 теореми 30: `Atlas.An0403.ext_by_intervals`. У mathlib `∫⁻` — аналог верхнього інтеграла для вимірних $f\ge0$, `∫` — інтеграл Бохнера (векторний інтеграл Лебега);
> - теорема 23₂: `Atlas.An0403.step_approx_tendsto` — у mathlib `SimpleFunc.approxOn` будує наближення тією самою ідеєю, що Шварц: найближча точка з перших $n$ членів щільної послідовності.

## Вправи

**1.** Доведіть, що для $\mu=dx$ і будь-якого проміжку $|a,b|$ (відкритого, замкненого, напіввідкритого) $\mu(|a,b|)=b-a$.

> [!solution]-
> 1. **$]a,b[\subset|a,b|\subset[a,b]$**, і $\mu(]a,b[)=\mu_*(]a,b[)$, $\mu([a,b])=\mu^*([a,b])$ — *відкриті й компакти псевдовимірні (1°, 2°)*.
> 2. **$\mu(]a,b[)=b-a=\mu([a,b])$** — *(IV, 3; 5) і (IV, 3; 5₄) з $p=1$*.
> 3. **Затискання:** $b-a=\mu_*(]a,b[)\le\mu_*(|a,b|)\le\mu^*(|a,b|)\le\mu^*([a,b])=b-a$ — *монотонність*. Отже, $|a,b|$ псевдовимірний, і скінченної міри, тож вимірний.

**2.** Доведіть, що зліченна множина $A\subset\mathbb R$ має $dx$-міру 0, а для атомарної міри $\mu=\sum_n2^{-n}\delta_{(q_n)}$ ($q_n$ — нумерація $\mathbb Q$) кожен непорожній інтервал має додатну міру, хоча $\mu(\mathbb R\setminus\mathbb Q)=0$.

> [!solution]-
> 1. **$dx$:** накриваємо $a_n$ інтервалами $]a_n-\varepsilon2^{-n-2},a_n+\varepsilon2^{-n-2}[$; $\mu^*(A)\le\sum\varepsilon2^{-n-1}=\varepsilon$ — *(IV, 3; 6)*. Отже, $\mu^*(A)=0$, і $0\le\mu_*\le\mu^*$ — вимірна, міри 0. Тест `test_countable_set_has_outer_measure_below_eps`.
> 2. **Атомарна:** $\mu(]a,b[)=\sum_{q_n\in]a,b[}2^{-n}>0$ — *(IV, 3; 10), у кожному інтервалі є раціональне*. $\mu(\mathbb R\setminus\mathbb Q)=0$ — *(IV, 3; 10): жоден атом не ірраціональний, сума порожня*. Носій $\mu$ — уся пряма ([[an.04.02 Radon measures on a locally compact space#^gap-dense-atoms|§04.02]]), а сама міра зосереджена на множині $dx$-міри нуль. Дві міри «живуть» на неперетинних множинах — це сингулярність, з якої починається розклад Лебега.

**3.** Доведіть: $A$ вимірна ⇔ для кожного $\varepsilon>0$ і компакта $K$ існують компакт $K'$ і відкрита $O$ з $K'\subset A\cap K\subset O$, $\mu(O-K')<\varepsilon$.

> [!solution]-
> 1. **⇒.** $A\cap K$ псевдовимірна і скінченної міри, тож $\mu_*(A\cap K)=\mu^*(A\cap K)<\infty$. Беремо $K'$ з $\mu(K')>\mu(A\cap K)-\varepsilon/2$ і $O$ з $\mu(O)<\mu(A\cap K)+\varepsilon/2$ — *означення sup/inf*. $\mu(O-K')=\mu(O)-\mu(K')<\varepsilon$ — *4°, $\mu(K')<\infty$*.
> 2. **⇐.** $\mu^*(A\cap K)-\mu_*(A\cap K)\le\mu(O)-\mu(K')=\mu(O-K')<\varepsilon$ — *монотонність*. $\varepsilon$ довільне, тож $A\cap K$ псевдовимірна.

**4.** Для яких мір $\mu$ на $\mathbb R$ функція $F(x)=\mu(]-\infty,x])$ неперервна? Доведіть праву неперервність $F$ для скінченної $\mu$.

> [!solution]-
> 1. **Права неперервність:** $]-\infty,x+1/n]$ спадають до $]-\infty,x]$ і мають скінченну міру. За теоремою 19, 5°, $F(x+1/n)\to F(x)$. Монотонність $F$ дає границю справа по всіх $h\downarrow0$.
> 2. **Ліва границя:** $]-\infty,x-1/n]$ зростають до $]-\infty,x[$, тож $F(x-)=\mu(]-\infty,x[)$ — *4°*.
> 3. **Стрибок** $F(x)-F(x-)=\mu(\{x\})$ — *2°, різниця*. Отже, $F$ неперервна ⇔ $\mu$ не має атомів. Тест `test_cdf_jumps_are_atoms_and_right_continuity`.

**5.** Скільки елементів у σ-алгебрі на $\{1,\dots,10\}$, породженій множинами $\{1,\dots,5\}$, $\{4,\dots,8\}$ і $\{2,4,6,8,10\}$?

> [!solution]-
> 1. **Атоми — непорожні перетини $S_1^\pm\cap S_2^\pm\cap S_3^\pm$:** $S_1\cap S_2\cap S_3=\{4\}$, $S_1\cap S_2\cap\complement S_3=\{5\}$, $S_1\cap\complement S_2\cap S_3=\{2\}$, $S_1\cap\complement S_2\cap\complement S_3=\{1,3\}$, $\complement S_1\cap S_2\cap S_3=\{6,8\}$, $\complement S_1\cap S_2\cap\complement S_3=\{7\}$, $\complement S_1\cap\complement S_2\cap S_3=\{10\}$, $\complement S_1\cap\complement S_2\cap\complement S_3=\{9\}$.
> 2. **8 атомів** ⇒ $2^8=256$ множин. Перевірка: `M.sigma_algebra(range(1, 11), …)`.

**6.** Доведіть, що $\frac14$ і $\frac34$ належать канторовій множині, але не є кінцями жодного з відрізків $E_n$.

> [!solution]-
> 1. **Трійковий розклад:** $\frac14=0{,}0202\ldots_3$, бо $\sum_{k\ge1}2\cdot9^{-k}=2/8=\frac14$. Цифр 1 немає — $\frac14\in E$ — *[[#^ex-cantor|трійкова характеристика]]*.
> 2. **$\frac34=1-\frac14$** — симетрія $x\mapsto1-x$ переводить $E$ в себе (цифри $0\leftrightarrow2$): $\frac34=0{,}2020\ldots_3$.
> 3. **Не кінці:** кінці відрізків $E_n$ мають скінченний трійковий розклад (або закінчуються на $0222\ldots$/$2000\ldots$), тобто є дробами зі знаменником $3^n$. А $\frac14$ має знаменник 4. Тест `test_in_cantor_membership_examples`.

**7.** (Задача Шварца, с. 508.) Доведіть, що щільна нуль-множина $E=\bigcap_{\varepsilon>0}E_\varepsilon$ має потужність континууму.

> [!solution]-
> 1. **$E=\bigcap_kE_{1/k}$** — *$E_\varepsilon$ зростають з $\varepsilon$*. Кожна $E_{1/k}$ відкрита й щільна (містить щільну послідовність $a_n$).
> 2. **Будуємо дерево відрізків.** Покладемо $I_\varnothing=[0,1]$. Маючи невироджений відрізок $I_s$ (адреса $s\in\{0,1\}^k$), оберемо в його внутрішності дві точки $a_n$, $a_m$ і довкола них два неперетинні невироджені відрізки $I_{s0},I_{s1}\subset\mathring I_s\cap E_{1/(k+1)}$ довжини $<2^{-k}$ — *$E_{1/(k+1)}$ відкрита й щільна*.
> 3. **Кожна гілка дає точку $E$:** для $b\in\{0,1\}^{\mathbb N}$ вкладені відрізки $I_{b_1}\supset I_{b_1b_2}\supset\dots$ мають єдину спільну точку $x_b$ (довжини $\to0$). Вона лежить у кожній $E_{1/k}$, тож $x_b\in E$.
> 4. **Ін'єктивність:** різні гілки на першій розбіжності йдуть у неперетинні відрізки. Отже, $\operatorname{card}E\ge2^\nu=\gamma$, а $E\subset\mathbb R$ дає $\le\gamma$ — *[[an.01.05 Cardinality. Countable sets#^thm-bernstein|Бернштейн]]*. Це частковий випадок теореми Бера: щільна $G_\delta$ у повному метричному просторі незліченна.

**8.** Порівняйте: (а) $f$ м. в. дорівнює неперервній функції; (б) $f$ м. в. неперервна. Покажіть, що жодне не випливає з іншого.

> [!solution]-
> 1. **(а) ⇏ (б):** $\mathbf 1_{\mathbb Q}=0$ м. в., а $0$ неперервна. Але $\mathbf 1_{\mathbb Q}$ розривна всюди — *в кожному околі є і раціональні, і ірраціональні*.
> 2. **(б) ⇏ (а):** функція Хевісайда $H=\mathbf 1_{[0,\infty[}$ неперервна всюди, крім 0. Нехай $H=g$ м. в. для неперервної $g$. Тоді $g=0$ м. в. на $]-\infty,0[$, а неперервна функція, що дорівнює 0 на щільній підмножині інтервалу, дорівнює 0 на всьому інтервалі. Отже, $g(0)=\lim_{x\uparrow0}g(x)=0$. Так само $g=1$ на $]0,\infty[$ і $g(0)=1$. Суперечність.
> 3. **Висновок:** означення Шварца з $\forall x\in X$ — саме (б), і саме воно — критерій Рімана (§04.01).

**9.** Доведіть, що $f:\mathbb R\to\mathbb R$, $f=\lim_nf_n$ поточково, де $f_n$ неперервні (функції першого класу Бера), — борелівська, і що $\mathbf 1_{\mathbb Q}=\lim_m\lim_n(\cos m!\pi x)^{2n}$ — борелівська, хоча не є поточковою границею неперервних.

> [!solution]-
> 1. **Перше** — властивість 2° борелівських функцій: неперервні — борелівські, границя борелівських — борелівська.
> 2. **Формула:** для фіксованого $m$, $(\cos m!\pi x)^{2n}\to1$, якщо $m!x\in\mathbb Z$, і $\to0$ інакше. При $m\to\infty$ $m!x\in\mathbb Z$ для раціонального $x=p/q$ (з $m\ge q$) і ніколи для ірраціонального. Подвійна границя — $\mathbf 1_{\mathbb Q}$, борелівська за 2° двічі.
> 3. **Не перший клас:** множина точок неперервності функції першого класу Бера щільна (теорема Бера). У $\mathbf 1_{\mathbb Q}$ точок неперервності немає. Це ілюструє зауваження 3°: «рівномірна границя поточкових границь» — дві границі потрібні.

**10.** Доведіть, що $\int^*f_{M,K}\to\int^*f$ не залежить від того, як ростуть $M_n$ і $K_n$. Перевірте на $f(x)=e^{-|x|}|x|^{-1/2}$ на $\mathbb R$: $\int f=2\sqrt\pi$.

> [!solution]-
> 1. **Монотонність за $(M,K)$:** $M\le M'$, $K\subset K'$ ⇒ $f_{M,K}\le f_{M',K'}$, отже $\int^*f_{M,K}\le\int^*f_{M',K'}$.
> 2. **Межа = супремум** для кожної вичерпної послідовності: кожна пара $(M,K)$ рано чи пізно мажорується парою $(M_n,K_n)$ — *крок 3 доведення зауваження ([[#^proof-upper|вище]])*. Супремум один — від послідовності не залежить.
> 3. **Чисельно:** $\int_{\mathbb R}e^{-|x|}|x|^{-1/2}dx=2\int_0^\infty x^{-1/2}e^{-x}dx=2\Gamma(\tfrac12)=2\sqrt\pi\approx3{,}545$. Дві різні послідовності зрізок дають те саме. Тест `test_truncation_order_independent_of_M_K_sequence`.

**11.** Для $V$ — множини Віталі в $[0,1]$ — знайдіть $\int^*\varphi_V$ і $\int^*\varphi_{[0,1]\setminus V}$. Поясніть, чому з цього випливає, що $\varphi_V$ не інтегровна.

> [!solution]-
> 1. **$\int^*\varphi_V=\mu^*(V)=:c>0$** — *(IV, 3; 18); $c>0$, бо інакше $V$ — нуль-множина, отже вимірна ([[#^thm-vitali|теорема Віталі]])*.
> 2. **$\int^*\varphi_{[0,1]\setminus V}=1-\mu_*(V)=1$** — *кожен компакт у $V$ нульовий: зсуви $K+q$ ($q\in\mathbb Q\cap[-1,1]$) не перетинаються і лежать у $[-1,2]$*.
> 3. **Неінтегровність.** Якщо $\varphi_V$ інтегровна, то $1-\varphi_V=\varphi_{[0,1]\setminus V}$ теж (лінійність, $\varphi_{[0,1]}$ інтегровна). Для інтегровних $f\ge0$ інтеграл дорівнює верхньому інтегралу — *аналог наслідку 4 теореми 5*. Тоді $\int^*\varphi_V+\int^*\varphi_{[0,1]\setminus V}=\int\varphi_{[0,1]}=1$, а ми отримали $1+c$. Суперечність.

**12.** Доведіть, що $f(x)=\sin x/x$ ($f(0)=1$) не μ-інтегровна на $[0,\infty[$ за $dx$, хоча $\lim_{R\to\infty}\int_0^Rf=\pi/2$.

> [!solution]-
> 1. **Якби $f$ була інтегровна**, то й $|f|$ — *[[#^thm-29|теорема 29]]*. Тоді $\int_0^{n\pi}|f|\le\int|f|<\infty$ для всіх $n$ — *монотонність*.
> 2. **Оцінка знизу.** На $[k\pi,(k+1)\pi]$ $|\sin x|/x\ge|\sin x|/((k+1)\pi)$, а $\int_{k\pi}^{(k+1)\pi}|\sin x|=2$. Отже $\int_0^{n\pi}|f|\ge\frac2\pi\sum_{k=1}^n\frac1k\to\infty$. Суперечність.
> 3. **Невласний інтеграл** існує завдяки чергуванню знаків: $\sum(-1)^k a_k$ з $a_k\downarrow0$ — *ознака Лейбніца*. Тест `test_sinc_improper_riemann_but_not_lebesgue`.

**13.** Нехай $A=\bigcup_{k\ge0}[k,k+2^{-k}]\subset\mathbb R$. Доведіть, що $\varphi_A$ інтегровна за $dx$ і $\int\varphi_A=2$, хоча $\bar A$ не компактне. Чи інтегровна $\varphi_{[0,\infty[}$?

> [!solution]-
> 1. **$A$ вимірна**, $\mu(A)=\sum2^{-k}=2<\infty$ — *σ-адитивність: відрізки не перетинаються*.
> 2. **[[#^thm-28|Наслідок 2 теореми 28]]:** $\varphi_A$ інтегровна, $\int\varphi_A=\mu(A)=2$. Апроксимуюча послідовність — $\varphi_{A\cap[-n,n]}$ з $\int^*(\varphi_A-\varphi_{A\cap[-n,n]})=\sum_{k>n}2^{-k}\to0$.
> 3. **$\varphi_{[0,\infty[}$ — ні.** Для етажної $g$ з компактним носієм у $[-R,R]$: $\int^*|\varphi_{[0,\infty[}-g|\ge\int^*\varphi_{[R,\infty[}=\infty$. Тест `test_cor2_indicator_without_compact_closure`.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Змішаний розподіл: відкриті й замкнені інтервали

Випадкова величина $X$ з імовірністю $\frac12$ рівномірна на $[0,1]$, з імовірністю $\frac14$ дорівнює $0{,}5$ і з імовірністю $\frac14$ дорівнює $1$. Знайдіть $F(x)=P(X\le x)$, $P(0{,}5<X<1)$, $P(0{,}5\le X\le1)$ і $P(X\in\mathbb Q)$. Поясніть різницю через $\mu^*$ відкритих і $\mu_*$ компактних множин.

> [!solution]- Розв'язок
> 1. **Міра:** $\mu=\frac12\mathbf 1_{[0,1]}dx+\frac14\delta_{0,5}+\frac14\delta_1$.
> 2. **$F$:** $F(x)=0$ при $x<0$; $\frac x2$ при $0\le x<0{,}5$; $\frac x2+\frac14$ при $0{,}5\le x<1$; $1$ при $x\ge1$. Стрибки $\frac14$ у точках $0{,}5$ і $1$ — *вправа 4*.
> 3. **$P(0{,}5<X<1)=\mu^*(]0{,}5;1[)=\frac12\cdot\frac12=\frac14$** — *(IV, 3; 4)–(IV, 3; 5): атоми на кінцях відкритого інтервалу не враховуються*.
> 4. **$P(0{,}5\le X\le1)=\mu_*([0{,}5;1])=\frac14+\frac14+\frac14=\frac34$** — *(IV, 3; 5₂)–(IV, 3; 5₄)*.
> 5. **$P(X\in\mathbb Q)=\frac12\cdot0+\frac14+\frac14=\frac12$** — *раціональні мають $dx$-міру 0 (вправа 2), обидва атоми раціональні*.
>
> **Відповідь:** $\frac14$, $\frac34$, $\frac12$. Тест `test_cdf_jumps_are_atoms_and_right_continuity`.
>
> ![[an.04.03-task-cdf.svg]]

### Задача 2. Інформація після $k$ підкидань

Монету підкидають тричі, $\Omega=\{0,1\}^3$. Нехай $\mathscr F_k$ — σ-алгебра, породжена подіями «$i$-те підкидання — герб», $i\le k$. Знайдіть атоми й кількість подій у $\mathscr F_0,\dots,\mathscr F_3$. Чи належить $\mathscr F_2$ подія $E=$«гербів не менше двох»? Яку найкращу «оцінку» $E$ можна дати після двох підкидань?

> [!solution]- Розв'язок
> 1. **Атоми $\mathscr F_k$** — множини результатів, що збігаються в перших $k$ координатах: $2^k$ атомів, отже $|\mathscr F_k|=2^{2^k}$: 2, 4, 16, 256 — *атоми — перетини $S_1^\pm\cap\dots\cap S_k^\pm$, вправа 5*.
> 2. **$E\notin\mathscr F_2$**: атом $\{010,011\}$ (перші два: 0, 1) містить $011\in E$ і $010\notin E$. Подія з $\mathscr F_2$ — об'єднання атомів, тож або містить обидва, або жодного.
> 3. **Найкраща оцінка** — умовна ймовірність на атомах $\mathscr F_2$: $P(E\mid00\cdot)=0$, $P(E\mid01\cdot)=P(E\mid10\cdot)=\frac12$, $P(E\mid11\cdot)=1$. Це $E[\mathbf 1_E\mid\mathscr F_2]$ — функція, стала на атомах.
>
> **Відповідь:** 2, 4, 16, 256 подій; $E\in\mathscr F_3\setminus\mathscr F_2$. Тест `test_generated_sigma_algebra_has_2_to_atoms_sets`.
>
> ![[an.04.03-task-filtration.svg]]

### Задача 3. Вікна детектора: union bound проти точної міри

Детектор спрацьовує в моменти $t_i\in\{0{,}8;\ 1{,}1;\ 1{,}25;\ 2{,}4;\ 3{,}3;\ 3{,}45;\ 3{,}6\}$. Кожне спрацювання «закриває» вікно $]t_i-0{,}25;\ t_i+0{,}25[$. Події надходять з інтенсивністю $p(t)=1+0{,}8\sin t$. Знайдіть очікувану кількість подій, що потрапили у вікна, і порівняйте з union bound $\sum_i\mu^*(O_i)$.

> [!solution]- Розв'язок
> 1. **Модель:** очікувана кількість подій пуассонівського потоку в множині $A$ — $\mu(A)=\int_Ap$ — *міра з густиною*.
> 2. **Об'єднання вікон** — відкрита множина; після злиття: $]0{,}55;\ 1{,}5[\ \cup\ ]2{,}15;\ 2{,}65[\ \cup\ ]3{,}05;\ 3{,}85[$ — `merge_intervals`.
> 3. **$\mu^*(\bigcup O_i)=\sum$ інтегралів по трьох компонентах** $\approx2{,}954$ — *(IV, 3; 5), відкриті компоненти не перетинаються*.
> 4. **Union bound** $\sum_i\mu^*(O_i)\approx4{,}422$ — *(IV, 3; 2)*. Він завищує на $\approx50\%$, бо перекриття ($0{,}8/1{,}1/1{,}25$ і $3{,}3/3{,}45/3{,}6$) пораховано кілька разів.
>
> **Відповідь:** $\approx2{,}95$ проти $\approx4{,}42$. Тест `test_countable_subadditivity_open_iv_3_2`.
>
> ![[an.04.03-task-windows.svg]]

### Задача 4. Квантування як етажна функція

Сигнал $s(t)=0{,}35\sin6\pi t+0{,}12\sin22\pi t$ на $[0,1]$ квантують $b$-бітним рівномірним квантувачем на $[-\frac12,\frac12]$: $Q(s)=(\lfloor s/\Delta\rfloor+\frac12)\Delta$, $\Delta=2^{-b}$. Доведіть, що $Q\circ s$ — $dt$-етажна функція, оцініть $\sup|s-Q\circ s|$ і середню потужність похибки. Для $b=3$ порівняйте з чисельним значенням.

> [!solution]- Розв'язок
> 1. **Етажність:** $Q$ набуває $2^b$ значень $q_k$; множини $\{t:Q(s(t))=q_k\}=s^{-1}([k\Delta,(k+1)\Delta[)$ вимірні — *$s$ неперервна, прообраз борелівської множини вимірний*. Їх скінченно, вони не перетинаються.
> 2. **Рівномірна оцінка:** $s(t)$ і $Q(s(t))$ лежать в одній клітинці довжини $\Delta$, а $Q$ — її центр, тож $|s-Q\circ s|\le\Delta/2$ — *зауваження 4°: значення в компакті*.
> 3. **Потужність похибки:** якщо похибка $e=s-Q(s)$ «розподілена рівномірно» на $[-\frac\Delta2,\frac\Delta2]$ (сигнал перетинає багато клітинок), то $\overline{e^2}\approx\Delta^2/12$. Звідси SQNR $=\overline{s^2}/(\Delta^2/12)$: кожен біт дає $\times4$, тобто $\approx6{,}02$ дБ.
> 4. **Чисельно для $b=3$:** $\Delta=\frac18$, $\max|e|\le0{,}0625$; $\overline{e^2}\approx\frac{1}{768}\approx0{,}0013$.
>
> **Відповідь:** $\sup|e|\le2^{-b-1}$, $\overline{e^2}\approx4^{-b}/12$. Тест `test_task4_quantizer_is_step_function`.
>
> ![[an.04.03-task-quantize.svg]]

### Задача 5. Моменти канторової міри

Знайдіть $EX$ і $\operatorname{Var}X$ для $X$, розподіленої за канторовою мірою, не обчислюючи жодного інтеграла. Перевірте Монте-Карло.

> [!solution]- Розв'язок
> 1. **Самоподібність:** $X=\frac{2B+X'}3$, де $B$ — біт ($P(B=1)=\frac12$), $X'$ — незалежна копія $X$ — *перший трійковий знак — $2B$, решта — знову канторова величина, стиснута втричі*.
> 2. **Середнє:** $EX=\frac{2EB+EX}3=\frac{1+EX}3$ ⇒ $EX=\frac12$.
> 3. **Дисперсія:** $\operatorname{Var}X=\frac{4\operatorname{Var}B+\operatorname{Var}X}9=\frac{1+\operatorname{Var}X}9$ ⇒ $\operatorname{Var}X=\frac18$ — *незалежність, $\operatorname{Var}B=\frac14$*.
> 4. **Порівняння:** рівномірний на $[0,1]$ розподіл має дисперсію $\frac1{12}<\frac18$ — канторова маса «відсунута» до країв.
>
> **Відповідь:** $\frac12$ і $\frac18$. Тест `test_cantor_measure_moments_and_support`.
>
> ![[an.04.03-task-cantor-moments.svg]]

### Задача 6. ReLU′(0): коли конвенція важлива

Нехай autodiff використовує $\mathrm{ReLU}'(0)=c$. Знайдіть $E[\mathrm{ReLU}'(X)]$ для (а) $X\sim N(0,1)$; (б) $X=\mathrm{ReLU}(Z)\cdot D$, де $Z\sim N(0,1)$, $D\sim\mathrm{Bernoulli}(0{,}8)$ незалежні (dropout після ReLU). Для якої з них відповідь не залежить від $c$?

> [!solution]- Розв'язок
> 1. **$\mathrm{ReLU}'(x)=\mathbf 1_{x>0}+c\,\mathbf 1_{x=0}$** — вимірна функція (етажна).
> 2. **(а)** $P(X=0)=0$ — *$\{0\}$ — нуль-множина, розподіл має густину*. Отже, $E=P(X>0)=\frac12$ для будь-якого $c$.
> 3. **(б)** $X=0$, коли $Z\le0$ або $D=0$: $P(X=0)=1-0{,}5\cdot0{,}8=0{,}6$ — атом. $E=P(X>0)+c\cdot0{,}6=0{,}4+0{,}6c$.
> 4. **Висновок:** «похідна м. в.» безпечна лише відносно міри, з якою ми інтегруємо. Атоми з'являються природно (dropout, ReLU, клипінг), і тоді субградієнтна конвенція змінює очікуваний градієнт.
>
> **Відповідь:** (а) $\frac12$; (б) $0{,}4+0{,}6c$. Тест `test_task6_relu_convention_matters_only_with_atom`.
>
> ![[an.04.03-task-relu.svg]]

### Задача 7. «Пиріг шарів» і $E\,\mathrm{ReLU}(Z)$

Доведіть для етажної $f\ge0$ формулу $\int f\,d\mu=\int_0^\infty\mu\{f>t\}\,dt$. За її допомогою знайдіть $E\,\mathrm{ReLU}(Z)$ для $Z\sim N(0,1)$, не обчислюючи $\int z\,\phi(z)\,dz$ напряму.

> [!solution]- Розв'язок
> 1. **Етажна $f=\sum_{i=1}^n v_i\varphi_{X_i}$**, $0<v_1<\dots<v_n$. Функція $t\mapsto\mu\{f>t\}$ ступінчаста: на $[v_{k-1},v_k[$ вона дорівнює $\sum_{i\ge k}\mu(X_i)$ ($v_0=0$).
> 2. **Інтеграл по $t$:** $\sum_k(v_k-v_{k-1})\sum_{i\ge k}\mu(X_i)=\sum_i\mu(X_i)\sum_{k\le i}(v_k-v_{k-1})=\sum_iv_i\mu(X_i)$ — *перестановка скінченних сум; телескоп*. Це (IV, 3; 14).
> 3. **Для $\mathrm{ReLU}(Z)$:** $P(\mathrm{ReLU}(Z)>t)=P(Z>t)$ при $t\ge0$. Тож $E\,\mathrm{ReLU}(Z)=\int_0^\infty P(Z>t)\,dt=\int_0^\infty\int_t^\infty\phi(z)\,dz\,dt=\int_0^\infty z\,\phi(z)\,dz=\phi(0)=1/\sqrt{2\pi}$ — *Фубіні (буде пізніше) або чисельно*.
>
> **Відповідь:** $1/\sqrt{2\pi}\approx0{,}3989$. Тест `test_layer_cake_relu_gaussian`.
>
> ![[an.04.03-task-layer-cake.svg]]

### Задача 8. Викиди градієнтів: межа Маркова точна

Норми градієнтів по батчах — випадкова величина $G\ge0$ з $EG=1$. (а) Доведіть, що частка батчів з $G\ge t$ не перевищує $1/t$. (б) Покажіть, що межу не можна покращити: для кожного $t\ge1$ є розподіл, на якому вона досягається. (в) Перевірте на експоненційному розподілі й обрізаному Коші.

> [!solution]- Розв'язок
> 1. **(а)** — [[#^thm-26|теорема 26]], крок 1, для міри $P$: $tP(G\ge t)\le EG=1$.
> 2. **(б)** $G=t$ з імовірністю $1/t$ і $G=0$ інакше: $EG=1$, $P(G\ge t)=1/t$. Рівність у Маркові можлива лише тоді, коли $G\in\{0\}\cup[t,\infty[$ і $G=t$ на $\{G\ge t\}$ м. н. — *рівність у $f\ge t\varphi_{\{f\ge t\}}$*.
> 3. **(в)** Для експоненційного $P(G\ge t)=e^{-t}\ll1/t$. Для важкого хвоста (Коші) межа $1/t$ ближча, але все одно не порушується.
>
> **Висновок для практики:** поріг кліпінгу $t\cdot\overline{\|g\|}$ зачіпає не більше $1/t$ батчів — незалежно від розподілу. Тест `test_task8_markov_gradient_outliers`.
>
> ![[an.04.03-task-markov-outliers.svg]]

### Задача 9. Обрізання важкого хвоста: $M^*\approx\sqrt n$

Оцінюємо $\int_0^1x^{-1/2}dx=2$ середнім $\frac1n\sum\min(X_i^{-1/2},M)$, $X_i\sim U(0,1)$. Знайдіть зсув, дисперсію й оптимальне $M$.

> [!solution]- Розв'язок
> 1. **Без обрізання дисперсія нескінченна:** $E f^2=\int_0^1x^{-1}dx=\infty$ — *[[#^def-upper|верхній інтеграл]] $1+\ln M\to\infty$*.
> 2. **Моменти зрізки** $f_{M,[0,1]}$: $E\min(f,M)=2-1/M$ (зсув $1/M$), $E\min(f,M)^2=\int_0^{M^{-2}}M^2+\int_{M^{-2}}^1x^{-1}=1+2\ln M$.
> 3. **MSE** $=M^{-2}+\bigl(1+2\ln M-(2-1/M)^2\bigr)/n$. Похідна: $-2M^{-3}+\bigl(2/M-2(2-1/M)M^{-2}\bigr)/n$. Для великих $M$ головні члени $-2M^{-3}+2/(Mn)=0$ ⇒ $M^*\approx\sqrt n$.
> 4. **Мінімальна MSE** $\approx(\ln n-2)/n$ — трохи гірше за «нормальну» швидкість $1/n$. Ціна важкого хвоста — логарифм.
>
> **Відповідь:** $M^*\approx\sqrt n$, MSE $\approx(\ln n-2)/n$. Тести `test_task9_clipping_optimal_level_sqrt_n`, `test_task9_clipped_moments_monte_carlo`.
>
> ![[an.04.03-task-clipping.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p489-open|с. 489–494]], [[#^verify-p494-sets|с. 494–496]], [[#^verify-p496-pseudo|с. 496–500]], [[#^verify-p500-thm19|теорема 19]], [[#^verify-p503-vitali|Віталі]], [[#^verify-p505-sigma|σ-алгебри]], [[#^verify-terms-sets|терміни]].
- [ ] Доведення: [[#^proof-open-props|(IV, 3; 1)–(IV, 3; 3)]], [[#^proof-ex-open|(IV, 3; 5)]], [[#^proof-ex-compact|(IV, 3; 5₂)]], [[#^proof-sub-super|(IV, 3; 6)–(IV, 3; 7₂)]], [[#^proof-pseudo-1-4|1°–4°]], [[#^proof-pseudo-5-8|5°–8°]], [[#^proof-19|теорема 19]], [[#^proof-sup-compact|зауваження 1]], [[#^proof-vitali|Віталі]].
- [ ] Прогалини: [[#^gap-assumptions|домовленість]], [[#^gap-pseudo-defects|дефекти псевдовимірності]], [[#^gap-caratheodory|Каратеодорі]], [[#^gap-choice|вибір]], [[#^gap-sigma-empty|порожня σ-алгебра]].
- [ ] Частина 2, звірка: [[#^verify-p506-null|с. 506–508]], [[#^verify-p508-ae|с. 508–509]], [[#^verify-p510-meas|с. 510–513]], [[#^verify-p513-step|с. 513–516]], [[#^verify-p517-borel|с. 517–519]].
- [ ] Частина 2, доведення: [[#^proof-20|теорема 20]], [[#^proof-cantor|канторова множина]], [[#^proof-21|теорема 21]], [[#^proof-21-22|21₂, 22]], [[#^proof-23|теорема 23]], [[#^proof-23-2|теорема 23₂]], [[#^proof-cor-23-2|наслідки]], [[#^proof-borel-fn|борелівські функції]].
- [ ] Частина 2, прогалини: [[#^gap-separable|сепарабельність]], [[#^gap-completion|поповнення]].
- [ ] Частина 3, звірка: [[#^verify-p520-upper|с. 520–523]], [[#^verify-p524-int|с. 524–527]], [[#^verify-p527-thm30|с. 527–531]], [[#^verify-p531-thm31|с. 531–533]].
- [ ] Частина 3, доведення: [[#^proof-upper|зрізки]], [[#^proof-24|теорема 24]], [[#^proof-25|теорема 25]], [[#^proof-26|теорема 26]], [[#^proof-27|теорема 27]], [[#^proof-28|теорема 28]], [[#^proof-lemma-30-1|лема 1]], [[#^proof-lemma-30-2|лема 2]], [[#^proof-30|теорема 30]], [[#^proof-cor-30|наслідки]], [[#^proof-31|теорема 31]], [[#^proof-32|теорема 32]].
- [ ] Частина 3, прогалини: [[#^gap-strict-convexity|строга опуклість]], [[#^gap-cor-additivity|(IV, 3; 26)]], [[#^gap-thm30|загублений μ(β)]].
- [ ] Наші доповнення: вправи 1–13, задачі 1–9, застосування.

## Відкриті питання

- #q Теорема 19, 2°, сформульована як «$\mu(A)$ і $\mu(B)$ не обидві $+\infty$». Для $A\supset B$ це те саме, що $\mu(B)<\infty$ (див. [[#^proof-19|доведення]]). Чи немає тут у Шварца ширшого задуму — наприклад, для $A\not\supset B$ з $\mu(A-B)=\mu(A)-\mu(A\cap B)$?
- #q Зауваження 1 доведено для метризовного $X$ з компактними кулями, а для загального — «аналогічно с. 457». Як саме? Мабуть, через вичерпання компактними «оболонками» з [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion|леми про вичерпання]] замість кілець.
- #q Чи варто завести поняття `vault/concepts/Measurable set.md` (σ-алгебра, борелівські, вимірні за Лебегом) і `Measurable function.md` — вони житимуть в ймовірності й функціональному аналізі?
- #q У теоремі 23 Шварц вимагає лише метризовний $F$, а в означенні вимірності — сепарабельний. Чи працює доведення теореми 23 (крок A) без сепарабельності? Здається, так: воно не використовує щільної послідовності — лише кулі $B_k$ навколо замкненої $B$.
- #q Прогалина в (IV, 3; 32): чи справді Шварц загубив $\mu(\beta)$, чи я неправильно прочитав, до якої функції застосовано лему 1? Звірити зі сканом с. 530.
- #q Зауваження 3° про борелівські функції каже «не ясно», чи кожна борелівська функція — границя етажно-борелівських. Насправді так (для метризовного сепарабельного $F$ — тією ж побудовою зі скінченною кількістю куль на кожному кроці і стандартним діагональним аргументом)? Варто звірити з Бурбакі.
