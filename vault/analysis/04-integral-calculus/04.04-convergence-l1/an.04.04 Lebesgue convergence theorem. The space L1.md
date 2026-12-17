---
type: section
node: an.04.04
src: "schwartz-1 с. 534–590"
created: 2026-12-17
tags: [section]
---

# §04.04 Теорема Лебега про збіжність. Простір L¹

*Lebesgue convergence theorem. The space L¹* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.03 Extension of a positive measure. Lebesgue theory|§04.03]]

Джерело: Шварц, т. 1, с. 534–590. Сторінки: `uv run mathkit section an.04.04 --render`. Параграф довгий (57 с.), тож нотатка пишеться частинами. **Частина 1** (с. 534–551) — граничні теореми: Єгоров, Лузін, Лебег, «Фату» (монотонна збіжність), ряди, підпослідовності. **Частина 2** (с. 551–561) — характеристика інтегровних функцій (теорема 39), середнє в опуклій множині, теорія через напівнеперервні знизу функції (теореми 39₂–39₄). **Частина 3** (с. 561–572) — простори $\mathscr L^p$: Мінковський, Гельдер, вкладення. **Частина 4** (с. 572–578) — фактор-простори $L^p$, повнота (Фішер — Рісс), $L^\infty$, $N_p$ як функція від $p$. **Частина 5** (с. 578–590) — продовження мір без додатності: борелівське продовження, монотонний клас, розклад Гана, диз'юнктні міри.

> [!en] In a nutshell
> The payoff of Lebesgue theory: **limits commute with integrals** under mild conditions.
> - **Egorov (Theorem 33):** a.e. convergence on a compact $K$ is uniform off a set of arbitrarily small measure. "Null" is not enough ($\mathbf 1_{]0,1/n[}$), and compactness is needed ($\mathbf 1_{[n,\infty[}$).
> - **Lusin property (corollary):** $f$ into a metrizable separable space is measurable ⇔ on each compact $K$ it is continuous off a set of measure $\le\delta$. Schwartz makes this the *definitive* definition of measurability for arbitrary topological targets.
> - **Lebesgue (Theorems 34–35, dominated convergence):** $f_n\to f$ a.e., $\|f_n\|\le g$ with $g$ integrable ⇒ $f$ integrable, $\int f_n\to\int f$, even $\int\|f-f_n\|\to0$. The majorant cannot be dropped: spikes $n^\alpha\mathbf 1_{]0,1/n]}$ with $\alpha=1$.
> - **"Fatou" (Theorem 36) = today's monotone convergence (Beppo Levi):** for increasing $f_n\ge0$, $\lim\int^*f_n=\int^*f$ — for *upper* integrals, no measurability needed. Corollaries: continuity from below of outer measure for *arbitrary* sets, monotone sequences of integrable functions, $\int^*\sum u_n\le\sum\int^*u_n$, and $\int\sum u_n=\sum\int u_n$ for $u_n\ge0$.
> - **Theorem 37:** if $\sum\int^*\|u_n\|<\infty$, the series converges absolutely a.e. and can be integrated term by term (Banach-valued).
> - **Theorem 38:** an approximating ($L^1$-convergent) sequence has a subsequence converging a.e.; the whole sequence need not converge anywhere (the "typewriter").
> - **Theorem 39:** $f$ is integrable ⇔ measurable and $\int^*\|f\|<\infty$. Corollary 4: the mean $\frac1{\mu(A)}\int_Af$ lies in any closed convex set containing $f(A)$ — Jensen's inequality in geometric form.
> - **Lower semicontinuous functions (39₂–39₄):** for lsc $f\ge0$, $\int^*f=\sup\{\mu(\varphi):\varphi\in\mathscr C,\ 0\le\varphi\le f\}$; for any $f\ge0$, $\int^*f=\inf\{\int^*g: g\ge f$ lsc$\}$; the integral commutes with *directed* suprema of lsc functions, even uncountable ones. This gives a set-free construction of the integral (Bourbaki), and it breaks down when $X$ is not countable at infinity.
> - **$\mathscr L^p$ (Theorems 40–46):** Minkowski makes $N_p=(\int^*\|f\|^p)^{1/p}$ a seminorm; Hölder $\int|fg|\le N_pN_{p'}$; inclusions only for finite measure; the set of $p$ with $f\in\mathscr L^p$ is an interval and $\ln N_{1/\xi}$ is convex.
> - **$L^p$ and Riesz–Fischer (Theorems 47–49):** the quotient by a.e.-null functions is a Banach space; $\int$ is a norm-one functional on $L^1$; continuous compactly supported functions are dense for $p<\infty$ — so $(\mathcal C[0,1],N_p)$ is not complete.
> - **$L^\infty$ and Theorem 50:** essential supremum; $L^\infty$-convergence is uniform off a null set; continuous functions are not dense. $p\mapsto N_p(f)$ is continuous, and increasing to $N_\infty$ when $\|\mu\|=1$.
> - **Measures without positivity (Theorems 50₂–50₅):** the Borel extension of a real or vector measure is characterized by L-continuity on $\Gamma(X)$ and is unique (a monotone class / π-λ argument). It exists for finite-dimensional targets but not for the "identity measure". $\mu^+(A)=\sup_{B\subset A}\mu(B)$; the **Hahn decomposition** $X=X^+\sqcup X^-$; $\mu\perp\nu$ ⇔ they live on disjoint sets.

## Навіщо цей розділ

Інтеграл Рімана погано дружить із границями. Щоб написати $\lim\int f_n=\int\lim f_n$, потрібна рівномірна збіжність, а її в живих задачах майже ніколи немає. $x^n$ на $[0,1]$ збігається до нуля всюди, крім однієї точки, але не рівномірно. Перестановка похідної й інтеграла, почленне інтегрування ряду, неперервність перетворення Фур'є — усе це граничні переходи під знаком інтеграла.

Теорія Лебега будувалася саме заради цього. Єгоров каже, що поточкова збіжність «майже рівномірна». Звідси теорема Лебега: досить поточкової збіжності майже скрізь і однієї інтегровної мажоранти. Для монотонних послідовностей не треба навіть мажоранти. Сьогодні це звичайні інструменти ймовірності (математичне сподівання — інтеграл), Фур'є-аналізу і ML (градієнт від сподівання втрат).

Що варто винести:
1. Єгоров: на компакті м. в. збіжність = рівномірна поза множиною малої міри (але не нульової).
2. Лебег: м. в. збіжність + інтегровна мажоранта ⇒ $\int\|f-f_n\|\to0$.
3. Монотонна збіжність працює без мажоранти і навіть для верхніх інтегралів. Для спадних послідовностей вона хибна.
4. $\sum\int\|u_n\|<\infty$ ⇒ ряд можна інтегрувати почленно.
5. Збіжність у середньому не дає поточкової, лише підпослідовність, що збігається м. в.
6. Інтегровна ⇔ вимірна і $\int^*\|f\|<\infty$ — так інтегровність і перевіряють. Середнє лежить в опуклій замкненій оболонці значень (Єнсен).
7. Н. н. знизу функції — «відкриті множини» серед функцій: інтеграл від них наближається неперервними знизу і комутує з напрямленими супремумами.
8. $\mathscr L^p$ — напівнормовані (Мінковський), $L^p$ — банахові (Фішер — Рісс); це головна перевага Лебега над Ріманом.
9. $L^\infty$ — інший світ: збіжність рівномірна поза нуль-множиною, неперервні функції не щільні.
10. Знакова міра розкладається на додатну й від'ємну частини множинно (Ган), а продовження з $\mathscr C(X)$ на борелівські функції єдине (монотонний клас).

## Розбір (частина 1, с. 534–551)

### Теорема Єгорова (с. 534–535)

> [!thm] Теорема 33 (Єгоров) · с. 534 · *Egorov's theorem*
> $X$ — локально компактний простір з мірою Радона $\mu\ge0$; $F$ — метричний простір. Нехай $f_n:X\to F$ μ-вимірні і $f_n\to f$ м. в. Тоді для кожного компакта $K\subset X$ і кожного $\delta>0$ є компакт $K_\delta\subset K$ з $\mu(K-K_\delta)\le\delta$, на якому $f_n\to f$ **рівномірно**.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19|теорема 19, 5°]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform|рівномірна збіжність]]

^thm-33

> [!proof]- Доведення (с. 534–535)
> 1. **Погані множини.** Фіксуємо $\varepsilon'>0$ і покладемо $A_{n,\varepsilon'}=\{x\in K:d(f_n(x),f(x))>\varepsilon'\}$. Вона вимірна. $f$ вимірна як м. в. границя вимірних — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]*. Тоді $x\mapsto(f_n(x),f(x))$ вимірне в $F\times F$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 1 теореми 23₂]]*. Метрика неперервна на $F\times F$, тож $x\mapsto d(f_n(x),f(x))$ вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]]*. $A_{n,\varepsilon'}$ — перетин $K$ з прообразом відкритого $]\varepsilon',+\infty[$.
> 2. **Хвости.** $\mathscr A_{m,\varepsilon'}=\bigcup_{n\ge m}A_{n,\varepsilon'}$ вимірні й спадають по $m$. Якщо $x\in\bigcap_m\mathscr A_{m,\varepsilon'}$, то $d(f_n(x),f(x))>\varepsilon'$ для нескінченної кількості $n$, тож $f_n(x)\not\to f(x)$. Отже, перетин — нуль-множина.
> 3. **Хвіст малий.** Спадні вимірні множини скінченної міри (усі $\subset K$) ⇒ $\mu(\mathscr A_{m,\varepsilon'})\to\mu(\bigcap)=0$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19|теорема 19, 5°]]; лише тут потрібна компактність $K$ — щоб міри були скінченні*. Для $\delta'>0$ є $m'=m'(\delta',\varepsilon')$ з $\mu(\mathscr A_{m',\varepsilon'})\le\delta'$. Поза $\mathscr A_{\delta',\varepsilon'}:=\mathscr A_{m',\varepsilon'}$: $d(f_n,f)\le\varepsilon'$ для всіх $n\ge m'$.
> 4. **Діагональ.** Беремо $\delta'=\delta/2^{\nu+1}$, $\varepsilon'=1/2^\nu$, $\nu=1,2,\dots$; $\mathscr A_\delta=\bigcup_\nu\mathscr A_\nu$ має міру $\le\sum\delta/2^{\nu+1}=\delta/2$. Для $x\in K'_\delta=K-\mathscr A_\delta$ і $n\ge m_\nu$: $d(f_n(x),f(x))\le1/2^\nu$ — це рівномірна збіжність на $K'_\delta$.
> 5. **Компакт усередині.** $\mu(K'_\delta)\ge\mu(K)-\delta/2$, і за означенням міри ([[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable|внутрішня міра — sup по компактах]]) є компакт $K_\delta\subset K'_\delta$ з $\mu(K_\delta)\ge\mu(K)-\delta$. На підмножині рівномірна збіжність зберігається. ∎

^proof-33

![[an.04.04-egorov.webp]]

Шварц одразу пояснює, чому формулювання саме таке.

> [!example] Зауваження 1°–2° · с. 535–536 · *Why "small" and why "compact"*
> 1°. **Нуль-множини мало.** $f_n=\mathbf 1_{]0,1/n[}$ (IV, 4; 1) прямують до 0 у кожній точці. Але для $0<\varepsilon<1$ і кожного $n$ множина $\{|f_n|>\varepsilon\}$ має міру $1/n>0$. Множина $K_\delta$ повної міри в $[0,1]$ щільна, тож перетинає кожен $]0,1/n[$, і $\sup_{K_\delta}f_n=1$.
> 2°. **Компакт не замінити на $X$.** $f_n=\mathbf 1_{[n,\infty[}$ (IV, 4; 2): $f_n\to0$ поточково, але $\{|f_n|>\varepsilon\}$ має нескінченну міру для кожного $n$.
>
> *Спирається на:* [[#^thm-33|теорема 33]]

^rem-33

![[an.04.04-egorov-remarks.svg]]

Зауваження 2° показує, що заважає саме нескінченна міра, а не некомпактність як така. Якщо $\mu(X)<\infty$, теорема 33 справджується з $K=X$ (вправа 4). Саме так вона записана в mathlib.

> [!verify] с. 534–536: теорема 33 і зауваження
> Звірте: умови теореми (μ-вимірні, $F$ метричний, «просто сходятся почти всюду»); означення $A_{n,\varepsilon'}$ і $\mathscr A_{m,\varepsilon'}$; виноску 1 на с. 535 (компактність потрібна лише тут); вибір $\delta'=\delta/2^{\nu+1}$, $\varepsilon'=1/2^\nu$; $\mu(K_\delta)\ge\mu(K)-\delta$; формули (IV, 4; 1), (IV, 4; 2).

^verify-p534-egorov

### Властивість Лузіна (с. 536–538)

> [!thm] Наслідок (властивість Лузіна) · с. 536 · *Lusin's property*
> $F$ — метризовний сепарабельний простір. $f:X\to F$ μ-вимірна ⇔ для кожного компакта $K\subset X$ і кожного $\delta>0$ є компакт $K_\delta\subset K$ з $\mu(K-K_\delta)\le\delta$, на якому звуження $f|_{K_\delta}$ неперервне.
>
> *Спирається на:* [[#^thm-33|теорема 33]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn|вимірне відображення]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit|рівномірна границя неперервних]]

^cor-lusin

> [!proof]- Доведення (с. 536–537)
> **⇒, етажна $f$.** $f=f_i$ на неперетинних вимірних $A_i$, $i=1,\dots,N$, $\bigcup A_i=X$.
> 1. **Компакти всередині шматків.** $K_i\subset A_i\cap K$ з $\mu(K_i)\ge\mu(A_i\cap K)-\delta/N$ — *означення міри вимірної множини через компакти*.
> 2. **$K_\delta=\bigcup K_i$** — компакт, $\mu(K-K_\delta)\le N\cdot\delta/N=\delta$.
> 3. **Неперервність.** Прообраз будь-якої множини при $f|_{K_\delta}$ — об'єднання деяких $K_i$, тобто замкнений. Отже, $f|_{K_\delta}$ неперервне.
>
> **⇒, довільна вимірна $f$.**
> 4. **Етажні наближення.** Є етажні $f_n\to f$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂]]; тут потрібні метризовність і сепарабельність $F$*.
> 5. **Єгоров** (обираємо на $F$ метрику): компакт $K'_\delta\subset K$, $\mu(K-K'_\delta)\le\delta/2$, $f_n\to f$ рівномірно на $K'_\delta$ — *[[#^thm-33|теорема 33]]*.
> 6. **Кожна $f_n$** неперервна на компакті $K_n\subset K'_\delta$ з $\mu(K'_\delta-K_n)\le\delta/2^{n+2}$ — *крок 1–3*.
> 7. **$K_\delta=\bigcap_nK_n$** — компакт. Оскільки $K-K_\delta\subset(K-K'_\delta)\cup\bigcup_n(K'_\delta-K_n)$, маємо $\mu(K-K_\delta)\le\delta/2+\sum_{n\ge0}\delta/2^{n+2}=\delta$.
> 8. **На $K_\delta$** усі $f_n$ неперервні й рівномірно збігаються до $f$ ⇒ $f$ неперервна — *[[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit|теорема 65]]*. Метрика була допоміжною: неперервність від неї не залежить.
>
> **⇐.** Нехай $O\subset F$ відкрита, $B=f^{-1}(O)$, $K$ — компакт.
> 9. **$B\cap K_\delta$ вимірна:** вона відкрита в $K_\delta$ (неперервність $f|_{K_\delta}$), тобто є перетином відкритої множини з $X$ і компакта.
> 10. **Сендвіч:**
> $$\mu(B\cap K_\delta)\le\mu_*(B\cap K)\le\mu^*(B\cap K)\le\mu(B\cap K_\delta)+\mu^*(B\cap(K-K_\delta))\le\mu(B\cap K_\delta)+\delta$$
> — *монотонність $\mu_*$, $\mu^*$ і [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super|субадитивність $\mu^*$]]*. Отже, $\mu^*(B\cap K)-\mu_*(B\cap K)\le\delta$ для кожного $\delta$, тобто $B\cap K$ вимірна.
> 11. **$X$ — зліченне об'єднання компактів** ⇒ $B$ вимірна ⇒ $f$ вимірна. ∎

^proof-lusin

![[an.04.04-lusin.svg]]

> [!gap] Остаточне означення вимірності
> Напрям ⇐ працює для **будь-якого** топологічного $F$. Напрям ⇒ використав і Єгорова (потрібна метрика), і теорему 23₂ (метризовність і сепарабельність). Тому Шварц приймає **остаточне означення**: $f:X\to F$ (будь-який топологічний $F$) вимірна, якщо має властивість Лузіна. Попереднє означення з с. 510 («прообрази відкритих вимірні») для метризовних сепарабельних $F$ йому рівносильне ([[an.04.03 Extension of a positive measure. Lebesgue theory#^gap-separable|див. прогалину §04.03]]). Що тоді лишається правдою:
> - теореми 21, 22 і наслідки 1–3 теореми 23₂ — без умов на $F$;
> - теореми 23, 23₂ — лише для метризовного $F$;
> - теорема Єгорова — для метричного $F$.
>
> Прообраз борелівської множини при вимірному $f$ вимірний. Обернене («прообрази борелівських вимірні ⇒ Лузін») правильне лише для метризовного сепарабельного $F$. Сучасні курси роблять навпаки: вимірність означають через прообрази, а Лузіна доводять як теорему (у mathlib її у такому вигляді немає).

^gap-lusin-def

> [!verify] с. 536–538: властивість Лузіна і зауваження
> Звірте: формулювання наслідку («метризуемое сепарабельное»; «и обратно»); $\mu(K_i)\ge\mu(A_i\cap K)-\delta/N$; $\mu(K'_\delta-K_n)\le\delta/2^{n+2}$; ланцюжок нерівностей у п. 2°; перелік теорем у зауваженні («теоремы 21, 22 и следствия 1, 2, 3 теоремы 23₂ верны без каких-либо условий…»).

^verify-p536-lusin

### Теореми Лебега (с. 538–540)

> [!thm] Теорема 34 (часткова теорема Лебега) · с. 538 · *Bounded convergence theorem*
> $F$ — банахів. Нехай $f_n:X\to F$ інтегровні й вимірні, усі мають носії в одному компакті $K$ і $\|f_n\|\le M$. Якщо $f_n\to f$ м. в., то $f$ інтегровна й вимірна, $\int f_n\to\int f$ і навіть $\int\|f-f_n\|\to0$.
>
> *Спирається на:* [[#^thm-33|теорема 33]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровність]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27|теорема 27]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24|теорема 24]]

^thm-34

> [!proof]- Доведення (с. 538)
> 1. **Єгоров** з $\delta=\varepsilon/4M$: компакт $K_\delta\subset K$, $\mu(K-K_\delta)\le\delta$, рівномірна збіжність на $K_\delta$ — *[[#^thm-33|теорема 33]]*.
> 2. **Рівномірна оцінка.** Є $p$ з
> $$\|f(x)-f_n(x)\|\le\frac{\varepsilon}{2\mu(K)}\quad(n\ge p,\ x\in K_\delta).\qquad(IV, 4; 3)$$
> 3. **Мажоранта різниці.** При $n\ge p$ $\|f-f_n\|$ не перевищує функції, що дорівнює $\varepsilon/2\mu(K)$ на $K_\delta$, $2M$ на $K-K_\delta$ і $0$ поза $K$ — *м. в., див. прогалину нижче*.
> 4. **Верхній інтеграл:**
> $$\int^*\|f-f_n\|\le\frac{\varepsilon}{2\mu(K)}\mu(K)+2M\delta=\varepsilon.\qquad(IV, 4; 4)$$
> 5. **Висновок.** $f_n$ — інтегровні функції, що наближають $f$ у сенсі $\int^*\|f-f_n\|\to0$. Тоді $f$ інтегровна — *[[an.04.01 Riemann integral on the line#^rem-criteria|зауваження 1° §1: досить наближення інтегровними]]*. $\int f_n\to\int f$ — *$\|\int f-\int f_n\|\le\int\|f-f_n\|$, [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]*. $f$ вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]*. ∎

^proof-34

> [!gap] Що в кроці 3 відбувається «майже всюди»
> Шварц пише оцінку так, ніби вона виконується скрізь. Насправді:
> - $\|f\|\le M$ і $f=0$ поза $K$ лише **м. в.**: це границя $\|f_n\|\le M$ і $f_n=0$ поза $K$ на множині збіжності;
> - оцінка (IV, 4; 3) на $K_\delta$ — скрізь, бо $K_\delta$ можна взяти всередині множини збіжності.
>
> Верхній інтеграл не бачить нуль-множин — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24|теорема 24]]* — тож (IV, 4; 4) правильна. Крім того, якщо $\mu(K)=0$, ділити на $\mu(K)$ не можна. Але тоді все тривіально: $f_n=f=0$ м. в.
>
> Виноска Шварца: вимога «вимірні» зайва. Обмежена функція з компактним носієм інтегровна ⇔ вимірна (теорема 39, частина 2).

^gap-thm34

> [!thm] Теорема 35 (загальна теорема Лебега) · с. 539 · *Dominated convergence theorem*
> $F$ банахів. Нехай $f_n$ інтегровні й вимірні, $f_n\to f$ м. в., і є **дійсна інтегровна $g\ge0$** з $\|f_n\|\le g$ для всіх $n$. Тоді $f$ інтегровна й вимірна, $\int f_n\to\int f$ і $\int\|f-f_n\|\to0$.
>
> Теорема 34 — окремий випадок $g=M\varphi_K$.
>
> *Спирається на:* [[#^thm-33|теорема 33]] · [[#^thm-34|теорема 34]] (та сама схема) · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровність]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|теорема 25]]

^thm-35

> [!proof]- Доведення (с. 539–540)
> 1. **Мажоранту зрізаємо.** $g$ інтегровна ⇒ є обмежена числом $M$ функція $\gamma\ge0$ з компактним носієм $K$ і
> $$\int^*|g-\gamma|\le\varepsilon/8\qquad(IV, 4; 5)$$
> — *означення інтегровності: етажна з компактним носієм; можна взяти $\gamma=|h|$ для наближуючої етажної $h$, бо $||g|-|h||\le|g-h|$*.
> 2. **Єгоров** на $K$ з $\delta=\varepsilon/8M$: $\mu(K-K_\delta)\le\delta$ і $p$ з
> $$\|f-f_n\|\le\frac{\varepsilon}{2\mu(K)}\ \text{на } K_\delta,\ n\ge p.\qquad(IV, 4; 6)$$
> 3. **Ділимо інтеграл** — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|опуклість $\int^*$]]*:
> $$\int^*\|f-f_n\|\le\int^*_{K_\delta}\|f-f_n\|+\int^*_{\complement K_\delta}\|f-f_n\|.\qquad(IV, 4; 7)$$
> 4. **На $K_\delta$** перший доданок $\le\varepsilon/2$ — *(IV, 4; 6)*.
> 5. **Поза $K_\delta$:** $\|f\|\le g$ м. в. (границя $\|f_n\|\le g$), тож $\|f-f_n\|\le2g$ м. в. і
> $$\int^*_{\complement K_\delta}2g\le\int_{\complement K_\delta}2\gamma+\int^*2|g-\gamma|=\int_{K-K_\delta}2\gamma+\int^*2|g-\gamma|\le2M\delta+\frac{2\varepsilon}8=\frac\varepsilon2\qquad(IV, 4; 8)$$
> — *$\gamma=0$ поза $K$, $\gamma\le M$*.
> 6. **Разом** $\int^*\|f-f_n\|\le\varepsilon$ при $n\ge p$ (IV, 4; 9). Далі — як у теоремі 34. ∎

^proof-35

![[an.04.04-spikes.svg]]

> [!example] Приклади застосувань 1°–2° · с. 540–541 · *Powers and spikes*
> 1°. $\int_{[0,1]}x^n\,dx=\frac1{n+1}\to0$ (IV, 4; 10). Це передбачає теорема 34: $x^n\to0$ на $[0,1[$, тобто м. в., і $|x^n|\le1$. Рівномірної збіжності немає.
> 2°. $f_n=n^\alpha$ на $]0,1/n]$, $0$ поза ним (IV, 4; 11). $f_n\to0$ скрізь, а $\int f_n=n^{\alpha-1}\to0$ ⇔ $\alpha<1$. Найменша спільна мажоранта
> $$g(x)=[1/x]^\alpha\ \text{на } ]0,1],\quad 0\ \text{поза ним}\qquad(IV, 4; 12)$$
> ($[\cdot]$ — ціла частина). При $\alpha<1$ $g\le x^{-\alpha}$ інтегровна, і теорема Лебега застосовна. При $\alpha\ge1$ $g\ge x^{-\alpha}-1$ не інтегровна, і $\int f_n\not\to0$. Обмеження в теоремі Лебега **неминучі**.
>
> *Спирається на:* [[#^thm-34|теорема 34]] · [[#^thm-35|теорема 35]]

^ex-spikes

Нерівність $[1/x]^\alpha\ge x^{-\alpha}-1$ при $\alpha\ge1$ випливає з $(a-1)^\alpha+1\le a^\alpha$ для $a\ge1$ (функція $t^\alpha$ нададитивна на $[0,\infty[$ при $\alpha\ge1$). Шварц лише згадує її, а інтегровність $x^{-\alpha}$ на $[0,1]$ ⇔ $\alpha<1$ відсилає до звичайних підручників.

> [!example] Зауваження: сім'ї з параметром · с. 541–542 · *Families indexed by a metrizable parameter*
> $T$ — топологічний простір, $A\subset T$, $a\in\bar A$. Нехай $f_t$ ($t\in A$) інтегровні, $f_t\to f$ м. в. при $t\to a$, $t\in A$, і $\|f_t\|\le g$ з інтегровною $g$. **Якщо $T$ метризовний**, то $f$ інтегровна і $\int f_t\to\int f$.
>
> *Доведення від супротивного.* Інакше є $\varepsilon>0$ і для $\eta=1/n$ точки $a_n\in A$ з $d(a_n,a)\le1/n$ і $\|\int f_{a_n}-\int f\|>\varepsilon$. Але $f_{a_n}\to f$ м. в. і $\|f_{a_n}\|\le g$, тож $\int f_{a_n}\to\int f$ — *[[#^thm-35|теорема 35]]*. Суперечність. ∎
>
> *Спирається на:* [[#^thm-35|теорема 35]] · [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences|теорема 15 гл. II]]

^rem-families

> [!gap] Яке саме «м. в.» у сім'ї
> Умова «$f_t\to f$ м. в. при $t\to a$» тут означає: є **одна** нуль-множина $N$, поза якою $f_t(x)\to f(x)$. Тоді для кожної послідовності $a_n\to a$ збіжність є поза тим самим $N$. Для незліченної сім'ї слабша умова «для кожної послідовності — м. в.» дає ту саму відповідь для інтегралів (саме вона використана в доведенні), але не дає однієї нуль-множини. Типове застосування: неперервність і диференційовність інтегралів з параметром (задача 1).

^gap-families

> [!verify] с. 538–542: теореми 34, 35, приклади
> Звірте: умови теореми 34 (носії в одному компакті, $\|f_n\|\le M$) і виноску; (IV, 4; 3)–(IV, 4; 4) з $\delta=\varepsilon/4M$; умови теореми 35 і виноску (теорема 39, 2°); (IV, 4; 5) $\le\varepsilon/8$, $\delta=\varepsilon/8M$, (IV, 4; 6)–(IV, 4; 9); (IV, 4; 10)–(IV, 4; 12) і виноски на с. 541; зауваження про сім'ї (метризовний $T$).

^verify-p538-lebesgue

### Теорема 36 («теорема Фату» Шварца) і наслідки (с. 542–547)

> [!thm] Теорема 36 · с. 542 · *Monotone convergence theorem (Schwartz: «Fatou's theorem»)*
> Нехай $0\le f_0\le f_1\le f_2\le\dots$ на $X$ (значення скінченні або $+\infty$) і $f=\lim f_n$. Тоді
> $$\lim_{n\to\infty}\int^*f_n=\int^*f\le+\infty.\qquad(IV, 4; 13)$$
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]] · [[#^thm-34|теорема 34]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|монотонність]]

^thm-36

> [!gap] Назва
> У Шварца «теорема Фату» — це те, що сьогодні називають **теоремою про монотонну збіжність** (Беппо Леві, 1906). **Лемою Фату** сьогодні звуть $\int\liminf f_n\le\liminf\int f_n$ для $f_n\ge0$ (вправа 3 — вона випливає з теореми 36). У Шварца теорема сильніша за звичайну: вона для **верхніх** інтегралів довільних (не обов'язково вимірних) функцій. У mathlib аналог — `lintegral_iSup'` для AE-вимірних.

^gap-fatou-name

> [!thm] Лема · с. 542 · *Upper envelopes of almost-optimal majorants*
> $f_0\le f_1\le\dots$ — невід'ємні, $g_0,g_1,\dots$ — інтегровні (не обов'язково зростаючі), $g_n\ge f_n$ і
> $$\int g_n\le\int^*f_n+\frac{\varepsilon}{2^{n+1}}.\qquad(IV, 4; 14)$$
> Тоді для верхньої обвідної $\gamma_n=\sup(g_0,\dots,g_n)$
> $$\int\gamma_n\le\int^*f_n+\varepsilon\Bigl(1-\frac1{2^{n+1}}\Bigr).\qquad(IV, 4; 15)$$
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28|лінійність]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]] (sup і inf інтегровних інтегровні)

^lemma-36

> [!proof]- Доведення (с. 542–543)
> Індукція; $n=0$ — це (IV, 4; 14).
> 1. **Тотожність** $u+v=\sup(u,v)+\inf(u,v)$ (IV, 4; 16) дає
> $$\int\gamma_n=\int\sup(\gamma_{n-1},g_n)=\int\gamma_{n-1}+\int g_n-\int\inf(\gamma_{n-1},g_n).\qquad(IV, 4; 17)$$
> *$\sup$, $\inf$ інтегровних дійсних функцій інтегровні: $\sup(u,v)=\frac12(u+v+|u-v|)$ — [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]*.
> 2. **Перший доданок** $\le\int^*f_{n-1}+\varepsilon(1-1/2^n)$ — *припущення індукції*. **Другий** $\le\int^*f_n+\varepsilon/2^{n+1}$ — *(IV, 4; 14)*.
> 3. **Третій.** $\gamma_{n-1}\ge f_{n-1}$ і $g_n\ge f_n\ge f_{n-1}$ ⇒ $\inf(\gamma_{n-1},g_n)\ge f_{n-1}$ ⇒
> $$\int\inf(\gamma_{n-1},g_n)\ge\int^*f_{n-1}.\qquad(IV, 4; 18)$$
> 4. **Разом:**
> $$\int\gamma_n\le\int^*f_{n-1}+\varepsilon\Bigl(1-\frac1{2^n}\Bigr)+\int^*f_n+\frac\varepsilon{2^{n+1}}-\int^*f_{n-1}=\int^*f_n+\varepsilon\Bigl(1-\frac1{2^{n+1}}\Bigr).\qquad(IV, 4; 19)$$
> Скорочення $\int^*f_{n-1}$ законне, бо він скінченний: у доведенні теореми 36 лема застосовується до обмежених функцій з компактним носієм. ∎

^proof-lemma-36

> [!proof]- Доведення теореми 36 (с. 543–544)
> $\lim\int^*f_n\le\int^*f$ — *монотонність $\int^*$*. Доводимо $\ge$.
>
> **1°. $f\le M$, носій у компакті $K$.**
> 1. **Мажоранти.** Для кожного $f_n$ є етажна $g_n\ge f_n$ з компактним носієм і (IV, 4; 14) — *означення [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхнього інтеграла]] для обмеженої функції з компактним носієм*. Можна вважати $g_n\le M$ і $g_n=0$ поза $K$: заміна $g_n$ на $\min(g_n,M)\varphi_K$ лишає її етажною, мажорантою $f_n$, і (IV, 4; 14) лише покращується.
> 2. **Обвідні** $\gamma_n=\sup(g_0,\dots,g_n)$ — зростаючі етажні, $0\le\gamma_n\le M$, носій у $K$. Їх границя $\gamma$ теж $\le M$ з носієм у $K$.
> 3. **Часткова теорема Лебега** ⇒ $\gamma$ інтегровна, $\int\gamma_n\to\int\gamma$ — *[[#^thm-34|теорема 34]]*.
> 4. **Лема** ⇒ $\int\gamma\le\lim\int^*f_n+\varepsilon$ (IV, 4; 20). Границя існує — зростаюча послідовність.
> 5. **$\gamma\ge\gamma_n\ge f_n$** ⇒ $\gamma\ge f$ ⇒ $\int^*f\le\int\gamma\le\lim\int^*f_n+\varepsilon$ (IV, 4; 21). $\varepsilon$ довільне ⇒ (IV, 4; 22).
>
> **2°. Довільна $f\ge0$.**
> 6. **Зрізки.** $f_{M,K}=\min(f,M)\varphi_K$; $(f_n)_{M,K}$ зростають до $f_{M,K}$. За 1°
> $$\int^*f_{M,K}=\lim\int^*(f_n)_{M,K}\le\lim\int^*f_n.\qquad(IV, 4; 23)$$
> 7. **Sup по $M,K$** дає $\int^*f$ ліворуч — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|означення верхнього інтеграла через зрізки]]*. ∎

^proof-36

![[an.04.04-monotone.svg]]

> [!thm] Наслідки 0–2 · с. 544–546 · *Outer measure from below; monotone sequences of integrable functions*
> **Наслідок 0.** Для зростаючих $A_0\subset A_1\subset\dots$ **довільних** множин з $\bigcup A_n=A$:
> $$\mu^*(A)=\lim\mu^*(A_n).\qquad(IV, 4; 23_2)$$
> **Наслідок 1.** $f_n$ — інтегровні дійсні функції довільного знаку, монотонні ($f_n\ge f_{n-1}$ для всіх $n$ або $f_n\le f_{n-1}$ для всіх $n$), $f_n\to f$.
> 1°. Якщо $\int^*|f|<\infty$, то $f$ інтегровна і $\int f_n\to\int f$.
> 2°. Якщо $\int^*|f|=+\infty$, то $f$ не інтегровна і $\int f_n\to\pm\infty$.
>
> **Наслідок 2.** За тих самих умов: $|\int f_n|$ обмежені ⇒ $f$ інтегровна і $\int f_n\to\int f$; не обмежені ⇒ $f$ не інтегровна і $\int f_n\to\pm\infty$.
>
> *Спирається на:* [[#^thm-36|теорема 36]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровність]]

^cor-36

> [!proof]- Доведення (с. 544–546)
> **Наслідок 0.** Теорема 36 для $f_n=\varphi_{A_n}\uparrow\varphi_A$ — *$\int^*\varphi_A=\mu^*(A)$, (IV, 3; 18)*.
>
> **Наслідок 1, 1°.** Нехай $f_n$ зростають (спадний випадок — заміною знаку).
> 1. **Обмеженість.** $f_0\le f_n\le f$ ⇒ $|f_n|\le|f_0|+|f|$ ⇒ $|\int f_n|\le\int^*|f|+\int|f_0|$ (IV, 4; 24).
> 2. **Коші.** Зростаюча обмежена послідовність чисел має границю: для $\varepsilon>0$ є $p$ з $\int(f_m-f_n)\le\varepsilon$ при $m\ge n\ge p$ (IV, 4; 24₂). Різниця не визначена там, де $f_m=f_n=\pm\infty$, але це нуль-множина.
> 3. **Фату для різниць.** При фіксованому $n$ $f_m-f_n\uparrow f-f_n\ge0$ ⇒ $\int^*(f-f_n)=\lim_m\int(f_m-f_n)\le\varepsilon$ (IV, 4; 25) — *[[#^thm-36|теорема 36]]*.
> 4. **$f_n$ — апроксимуюча послідовність** інтегровних функцій ⇒ $f$ інтегровна — *[[an.04.01 Riemann integral on the line#^rem-criteria|зауваження 1° §1]]*.
>
> **Наслідок 1, 2°.** Якщо $f$ інтегровна, то $|f|$ інтегровна, і $\int^*|f|<\infty$ — суперечність. Для зростаючих: $\int^*(f-f_0)=\lim\int f_n-\int f_0$ (IV, 4; 26), а $|f|\le|f_0|+|f-f_0|$ ⇒ $\int^*|f-f_0|=+\infty$ (IV, 4; 27), тож $\int f_n\to+\infty$.
>
> **Наслідок 2** — переформулювання: $|\int f_n|$ обмежені ⇔ $\int^*|f|<\infty$ (з (IV, 4; 24) і (IV, 4; 26)). ∎

^proof-cor-36

Наслідок 0 — несподівано сильний. Неперервність знизу для **вимірних** множин була в теоремі 19, 4°. Тут вона для **довільних** множин і зовнішньої міри. Для неперервності зверху аналога немає навіть для вимірних множин скінченної міри без умови $\mu(A_0)<\infty$ (контрприклад $B_n=\{|x|\ge n\}$ з §04.03).

> [!thm] Наслідки 3–4 · с. 546–547 · *Countable convexity; integrating positive series*
> **Наслідок 3 (нерівність зліченної опуклості).** Для невід'ємних $u_n$ (скінченних або ні)
> $$\int^*\Bigl(\sum_{n=0}^\infty u_n\Bigr)\le\sum_{n=0}^\infty\int^*u_n\le+\infty.\qquad(IV, 4; 28)$$
> Зокрема, якщо $\sum\int^*u_n<\infty$, то $\sum u_n$ збігається м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*.
>
> **Наслідок 4 (перестановка $\sum$ і $\int$).** Для невід'ємних **інтегровних** $u_n$
> $$\int^*\Bigl(\sum u_n\Bigr)=\sum\int u_n\le+\infty.\qquad(IV, 4; 29)$$
> Якщо одна сторона скінченна, то $S=\sum u_n$ інтегровна і $\int\sum u_n=\sum\int u_n$ (IV, 4; 30).
>
> *Спирається на:* [[#^thm-36|теорема 36]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|теорема 25]] · [[#^cor-36|наслідки 1, 2]]

^cor-36-series

> [!proof]- Доведення
> **3.** Для скінченних сум — опуклість $\int^*$ (*[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|теорема 25]]*). Часткові суми зростають до $\sum u_n$ ⇒ ліва частина для $\sum_{n\le m}$ прямує до лівої частини (IV, 4; 28) — *теорема 36*. Права частина прямує до правої.
>
> **4.** Для скінченних сум $\int S_m=\sum_{n\le m}\int u_n$ — *лінійність*. $S_m\uparrow S$ ⇒ теорема 36 і наслідки 1, 2 дають рівність у границі. ∎

^proof-cor-36-series

> [!verify] с. 542–547: теорема 36, лема, наслідки 0–4
> Звірте: формулювання теореми 36 («с конечными или бесконечными значениями»; (IV, 4; 13)); леми (IV, 4; 14)–(IV, 4; 15); (IV, 4; 16)–(IV, 4; 19); п. 1° доведення (заміна $g_n$ на 0 поза $K$ і на $M$, де $g_n>M$), (IV, 4; 20)–(IV, 4; 23); наслідок 0 (IV, 4; 23₂) з посиланням на (IV, 3; 18); наслідки 1, 2 і (IV, 4; 24)–(IV, 4; 27); наслідки 3, 4 і (IV, 4; 28)–(IV, 4; 30).

^verify-p542-fatou

### Ряди і підпослідовності (с. 547–551)

Шварц зауважує, що теорема 35 сама по собі погано підходить для рядів. Щоб написати (IV, 4; 30) для векторних $u_n$, потрібно мажорувати залишки $\|S-S_n\|$ однією інтегровною $g$, а це зазвичай важко. Замість цього — умова на суму норм.

> [!thm] Теорема 37 · с. 548 · *Term-by-term integration of absolutely convergent series*
> $u_n$ визначені μ-м. в. на $X$ зі значеннями в банаховому $F$. Якщо $\sum\int^*\|u_n\|<\infty$, то $\sum u_n(x)$ збігається абсолютно м. в. і визначає м. в. функцію $S$. Якщо $u_n$ інтегровні, то $S$ інтегровна і
> $$\int S=\sum\int u_n,\qquad(IV, 4; 31)$$
> $$\Bigl\|\int S\Bigr\|\le\int\|S\|\le\sum\int\|u_n\|,\qquad(IV, 4; 32)$$
> $$\lim_{m\to\infty}\int\|R_m\|=0,\quad R_m=\sum_{n>m}u_n.\qquad(IV, 4; 33)$$
>
> *Спирається на:* [[#^cor-36-series|наслідок 3]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]] · [[an.02.14 Series in normed spaces#^thm-absolute|теорема 55 гл. II]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27|теорема 27]]

^thm-37

> [!proof]- Доведення (с. 548–549)
> 1. **Довизначаємо** $u_n$ (наприклад, нулем) там, де вони не визначені — *нуль-множини нічого не змінюють, [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24|теорема 24]]*.
> 2. **Сума норм** $f(x)=\sum\|u_n(x)\|\le+\infty$ (IV, 4; 33₂) має $\int^*f\le\sum\int^*\|u_n\|<\infty$ — *[[#^cor-36-series|наслідок 3]]*.
> 3. **$f<\infty$ м. в.** — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. Там, де $f(x)<\infty$, ряд $\sum u_n(x)$ збігається абсолютно, отже й просто — *[[an.02.14 Series in normed spaces#^thm-absolute|теорема 55]], $F$ банахів*.
> 4. **Залишки:**
> $$\int^*\|R_m\|\le\int^*\Bigl(\sum_{n>m}\|u_n\|\Bigr)\le\sum_{n>m}\int^*\|u_n\|\xrightarrow[m\to\infty]{}0\qquad(IV, 4; 34)$$
> — *нерівність трикутника для ряду, потім наслідок 3; у Шварца в середині стоїть «=», див. прогалину*.
> 5. **Апроксимуюча послідовність.** Якщо $u_n$ інтегровні, то $S_m=\sum_{n\le m}u_n$ інтегровні і $\int^*\|S-S_m\|=\int^*\|R_m\|\to0$. Отже, $S$ інтегровна, $\int S_m\to\int S$, тобто (IV, 4; 31), і (IV, 4; 33).
> 6. **(IV, 4; 32)** — (IV, 4; 34) для $S$ замість $R_m$ (тобто з $m=-1$) плюс [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]. ∎

^proof-37

> [!gap] «=» чи «≤» у (IV, 4; 34)
> Шварц пише $\int^*(\sum_{n>m}\|u_n\|)=\sum_{n>m}\int^*\|u_n\|$. Рівність — це наслідок 4, і він вимагає, щоб $\|u_n\|$ були **інтегровні**. У першій частині теореми $u_n$ довільні, тож чесно лише «≤» з наслідку 3. Для доведення цього досить.

^gap-thm37

![[an.04.04-series.svg]]

Без умови $\sum\int\|u_n\|<\infty$ почленне інтегрування може дати неправильну відповідь. Візьмемо $u_n=\mathbf 1_{[n,n+1[}-\mathbf 1_{[n+1,n+2[}$ на $\mathbb R$. Ряд «телескопічний»: $\sum u_n=\mathbf 1_{[0,1[}$, і $\int\sum u_n=1$. Але $\int u_n=0$ для кожного $n$, тож $\sum\int u_n=0$. Тут $\int|u_n|=2$, і ряд норм розбігається.

> [!thm] Теорема 38 · с. 549 · *A subsequence of an approximating sequence converges a.e.*
> $f$ визначена м. в. зі значеннями в $F$, $(f_n)$ — апроксимуюча послідовність: $\int^*\|f-f_n\|\to0$. Тоді є підпослідовність $f_{p_n}\to f$ м. в.
>
> Виноска Шварца: $f_n$ і $f$ не припускаються інтегровними, і саме цей випадок найцікавіший.
>
> *Спирається на:* [[#^thm-37|теорема 37]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]

^thm-38

> [!proof]- Доведення (с. 549–550)
> 1. **Швидка підпослідовність.** Обираємо $p_0<p_1<\dots$ з
> $$\int^*\|f-f_{p_n}\|\le\frac1{2^n}.\qquad(IV, 4; 35)$$
> 2. **Сусідні різниці:** $\int^*\|f_{p_{n+1}}-f_{p_n}\|\le\frac1{2^{n+1}}+\frac1{2^n}\le\frac1{2^{n-1}}$ (IV, 4; 36) — *нерівність трикутника і [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25|опуклість $\int^*$]]*.
> 3. **Ряд** $u_n=f_{p_{n+1}}-f_{p_n}$ має $\sum\int^*\|u_n\|<\infty$ ⇒ збігається м. в. — *[[#^thm-37|теорема 37]]*, перша частина. Часткові суми телескопічні: $f_{p_0}+\sum_{n<m}u_n=f_{p_m}$. Отже, $f_{p_n}\to g$ м. в. для деякої $g$.
> 4. **$g=f$ м. в.** З доведення теореми 37 $\int^*\|f_{p_n}-g\|\to0$, а $\int^*\|f_{p_n}-f\|\to0$ за побудовою. Тоді $\int^*\|f-g\|\le\int^*\|f-f_{p_n}\|+\int^*\|f_{p_n}-g\|\to0$, тобто $\int^*\|f-g\|=0$ і $f=g$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. ∎

^proof-38

> [!example] Зауваження: «друкарська машинка» · с. 550–551 · *The typewriter sequence*
> Уся послідовність може **ніде** не збігатися. $X$ — коло, $\mu=d\theta$. $a_n=1+\frac12+\dots+\frac1n$; $f_n$ — індикатор дуги $[a_n,a_{n+1}]$. $\int f_n=\frac1{n+1}\to0$, тож $(f_n)$ — апроксимуюча послідовність для $0$. Але $\sum\frac1n=\infty$, тож дуги обходять коло безліч разів. Кожна точка $x$ лежить у $[a_n,a_{n+1}]$ для нескінченної кількості $n$, і $f_n(x)=1$ нескінченно часто.
>
> Підпослідовність з теореми 38: беремо $p_n$, для яких дуга $[a_{p_n},a_{p_n+1}]$ містить фіксовану точку $c$. Довжини дуг $\to0$, тож $f_{p_n}(x)\to0$ для кожного $x\ne c$, тобто м. в.
>
> *Спирається на:* [[#^thm-38|теорема 38]]

^ex-typewriter

![[an.04.04-typewriter.webp]]

Це той самий приклад, обіцяний у виносці §04.01: [[an.04.01 Riemann integral on the line|апроксимуюча послідовність не мусить збігатися поточково]]. Тут маємо обидва дефекти одночасно. Без переходу до підпослідовності немає поточкової збіжності. Без мажоранти (дуги без спільної інтегровної межі — тут вона є, $\mathbf 1$) не було б і переходу до границі в інтегралі.

> [!verify] с. 547–551: теореми 37, 38, «друкарська машинка»
> Звірте: зауваження після наслідку 3; формулювання теореми 37 і (IV, 4; 31)–(IV, 4; 34), зокрема знак «=» в (IV, 4; 34); теорему 38 і виноску; (IV, 4; 35)–(IV, 4; 36); приклад: $a_n=1+1/2+\dots+1/n$, $\int f_n=1/(n+1)$, міра $d\theta$ (коло довжини $2\pi$; у коді й на рисунку — нормоване коло довжини 1).

^verify-p547-series

## Розбір (частина 2, с. 551–561)

### Характеристика інтегровних функцій (с. 551–555)

Досі інтегровність означалася через апроксимуючі послідовності, і перевіряти її було незручно. Теорема 39 дає робочий критерій. Він закриває і дві виноски Шварца з частини 1 ([[#^gap-thm34|«вимірність зайва»]]).

> [!thm] Теорема 39 · с. 551 · *Integrable ⇔ measurable with finite upper integral of the norm*
> $X$ — локально компактний з мірою Радона $\mu\ge0$, $F$ — банахів, $f:X\to F$.
> 1. Якщо $f$ обмежена і має компактний носій, то $f$ інтегровна ⇔ $f$ вимірна.
> 2. Для довільної $f$: інтегровна ⇔ вимірна і $\int^*\|f\|<\infty$.
>
> *Спирається на:* [[#^thm-38|теорема 38]] · [[#^thm-34|теорема 34]] · [[#^thm-35|теорема 35]] · [[#^cor-36|наслідок 1 теореми 36]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]

^thm-39

> [!proof]- Доведення (с. 551–552)
> Частина 1 — окремий випадок частини 2: для обмеженої $f$ з компактним носієм $K$ маємо $\int^*\|f\|\le M\mu(K)<\infty$.
>
> **⇒.**
> 1. **Норма інтегровна:** $\|f\|$ інтегровна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]* — тож $\int^*\|f\|=\int\|f\|<\infty$ (наслідок 4 теореми 29).
> 2. **Вимірність.** Етажна апроксимуюча послідовність $f_n$ має підпослідовність, що збігається до $f$ м. в. — *[[#^thm-38|теорема 38]]*. Отже, $f$ — м. в. границя вимірних — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23|теорема 23]]*.
>
> **⇐, 1°: $\|f\|\le M$, носій у компакті $K$.**
> 3. **Етажні наближення:** $f_n\to f$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂]]*.
> 4. **Обрізаємо:** на сходинках, де $\|f_n\|>M$, замінюємо $f_n$ на $f_n\cdot M/\|f_n\|$. Збіжність м. в. до $f$ не порушується, бо $\|f\|\le M$. Множимо на $\varphi_K$, щоб носії лежали в $K$.
> 5. **Часткова теорема Лебега** ⇒ $f$ інтегровна, $f_n$ — її апроксимуюча послідовність — *[[#^thm-34|теорема 34]]*.
>
> **⇐, 2°: загальний випадок.**
> 6. **Зрізки.** $K_0\subset K_1\subset\dots$ — компакти, $\bigcup K_n=X$. $H_n=\{x\in K_n:\|f(x)\|\le n\}=K_n\cap\|f\|^{-1}([0,n])$ вимірна — *$\|f\|$ вимірна як композиція, [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]]*.
> 7. **$f_n=f\varphi_{H_n}$** вимірна (наслідок 3 теореми 23₂), обмежена, з компактним носієм ⇒ інтегровна за 1°.
> 8. **Мажоранта.** $\|f_n\|$ зростають до $\|f\|$, $\int^*\|f\|<\infty$ ⇒ $\|f\|$ інтегровна — *[[#^cor-36|наслідок 1 теореми 36]]*.
> 9. **Лебег:** $f_n\to f$, $\|f_n\|\le\|f\|$ ⇒ $f$ інтегровна — *[[#^thm-35|теорема 35]]*. ∎

^proof-39

![[an.04.04-thm39-truncation.svg]]

> [!thm] Наслідки 1–3 · с. 552–553 · *Bounded measurable functions; truncations*
> 1. Обмежена вимірна $f$, що дорівнює нулю поза множиною $Y$ скінченної зовнішньої міри, інтегровна: $\int^*\|f\|\le\|f\|_\infty\,\mu^*(Y)<\infty$.
> 2. Якщо $\|\mu\|<+\infty$ (скінченна повна маса), то кожна обмежена вимірна $f$ — зокрема неперервна обмежена — інтегровна: $\int^*\|f\|\le\|f\|_\infty\|\mu\|$.
> 3. $f$ інтегровна ⇔ вимірна і верхні інтеграли зрізок $\|f\|_{M,K}$ обмежені незалежно від $M$, $K$. Досить навіть обмеженості для $M_n\to\infty$ і зростаючих $K_n$ з $\bigcup K_n=X$: тоді $\int^*\|f\|=\lim\int^*\|f\|_{M_n,K_n}$.
>
> *Спирається на:* [[#^thm-39|теорема 39]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|зрізки]] · [[#^thm-36|теорема 36]]

^cor-39

> [!thm] Наслідок 4 (опуклість і середнє) · с. 553 · *Mean value lies in a closed convex set*
> $C\subset F$ — опукла замкнена. Якщо $f$ інтегровна на вимірній $A$, $0<\mu(A)<\infty$, і $f(A)\subset C$, то
> $$\frac1{\mu(A)}\int_Af\,d\mu\in C.$$
> Без умови $\mu(A)\ne0$: $\int_Af\,d\mu\in\mu(A)\,C$.
>
> *Спирається на:* [[#^thm-39|теорема 39]] (будова апроксимуючих послідовностей) · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2|теорема 23₂ і зауваження 2°]]

^cor-39-4

> [!proof]- Доведення (с. 553–554)
> **Спершу $0\in C$.** Продовжимо $f$ нулем поза $A$, тоді $f(X)\subset C$.
> 1. **Етажна $f$.** $f=\sum_{i=0}^Ng_i\chi_{A_i}$ з $g_i\in C$, неперетинними $A_i$ і $\bigcup A_i=X$ (доданок $0\cdot\chi_{A_0}$ — там, де $f=0$). Тоді
> $$\frac1{\mu(A)}\int_Af\,d\mu=\sum_i\frac{\mu(A_i\cap A)}{\mu(A)}g_i$$
> — опукла комбінація точок $C$, бо $\sum_i\mu(A_i\cap A)=\mu(A)$ (барицентрична властивість опуклості).
> 2. **Обмежена з компактним носієм.** Частина 1° доведення теореми 39 дає апроксимуючу послідовність етажних $f_n$ зі значеннями в $C$. Теорема 23₂ (зауваження 2°) дає значення в $f(X)\subset C$, а обрізання $f_n\cdot M/\|f_n\|$ — множення на число з $[0,1]$ — лишає в $C$, бо $0\in C$ і $C$ опукла. Середні $f_n$ лежать у $C$ (крок 1), і їх границя — середнє $f$ — теж: $C$ замкнена, а $\|\int_Af_n-\int_Af\|\le\int\|f_n-f\|\to0$.
> 3. **Довільна $f$.** Частина 2° дає апроксимуючі $f_n=f\varphi_{H_n}$ зі значеннями в $C\cup\{0\}=C$. Знову переходимо до границі.
>
> **Довільна $C$.** Візьмемо $c\in C$; $C-c$ опукла замкнена і містить $0$. Тоді
> $$\frac1{\mu(A)}\int_Af\,d\mu=c+\frac1{\mu(A)}\int_A(f-c)\,d\mu\in c+(C-c)=C.\ ∎$$

^proof-cor-39-4

![[an.04.04-mean-convex.svg]]

Найважливіший окремий випадок — **нерівність Єнсена**. Нехай $\varphi:\mathbb R\to\mathbb R$ опукла, а $\mu(A)=1$. Застосуємо наслідок 4 до $x\mapsto(f(x),\varphi(f(x)))$ зі значеннями в надграфіку $\{(u,v):v\ge\varphi(u)\}$. Він опуклий і замкнений. Отже, $\bigl(\int f,\int\varphi(f)\bigr)$ лежить у надграфіку: $\varphi(\int f)\le\int\varphi(f)$ (вправа 6).

> [!example] Зауваження 1°–2° · с. 554–555 · *Measurable non-negative functions*
> 1°. Функції, що трапляються на практиці, вимірні. Для них інтегровність рівносильна $\int^*\|f\|<\infty$.
> 2°. Для вимірної $f\ge0$: якщо $\int^*f<\infty$, то $f$ інтегровна і $\int^*f=\int f$. Якщо $\int^*f=+\infty$, домовляються писати $\int f=\int^*f=+\infty$, хоча $f$ **не** інтегровна. Отже, для вимірних $f\ge0$ завжди $\int^*f=\int f$. Те саме ми робили з мірою: $\mu(A)=+\infty$ для вимірної $A$ з $\mu^*(A)=+\infty$.
>
> *Спирається на:* [[#^thm-39|теорема 39]]

^rem-39

> [!verify] с. 551–555: теорема 39, наслідки 1–4, зауваження
> Звірте: формулювання 1°, 2° теореми 39; заміну $f_n\to f_n\frac M{\|f_n\|}$; множину $H_n$ і посилання на теорему 22 і наслідок 3 теореми 23₂; наслідки 1, 2 з оцінками $\int^*\|f\|\le\|f\|_\infty\mu^*(Y)$, $\le\|f\|_\infty\|\mu\|$; наслідок 3 ($\|f\|_{M,K}$, с. 521); наслідок 4 і його доведення (доданок $0\cdot\chi_{A_0}$; $C-c$); зауваження про $\mu(A)\ne0$; зауваження 1°, 2°.

^verify-p551-thm39

### Теорія через напівнеперервні функції (с. 555–561)

Шварц будував інтеграл через міру множин і етажні функції. Він зауважує, що цього можна повністю уникнути, якщо працювати з напівнеперервними знизу функціями ([[an.02.08 Continuous functions on compact spaces#^def-semicontinuous|означення, с. 85]]). Так зроблено в Бурбакі. Спершу — потрібні властивості.

> [!thm] Властивості напівнеперервних функцій · с. 555–556 · *Envelopes, indicators, sums, Borel measurability*
> - Верхня й нижня обвідні **скінченної** кількості н. н. знизу функцій — н. н. знизу. Верхня обвідна **довільної** сім'ї н. н. знизу функцій — н. н. знизу (нижня — ні). Зокрема, верхня обвідна неперервних функцій н. н. знизу. Для н. н. зверху — дзеркально; $f$ н. н. зверху ⇔ $-f$ н. н. знизу.
> - $\chi_A$ н. н. знизу (зверху) ⇔ $A$ відкрита (замкнена). Властивості об'єднань і перетинів відкритих і замкнених множин — це властивості обвідних.
> - Сума скінченної кількості н. н. знизу (зверху) невід'ємних функцій зі значеннями в $\mathbb R$ має ту саму властивість. Сума будь-якої сім'ї н. н. знизу невід'ємних функцій н. н. знизу — як верхня обвідна скінченних частинних сум.
> - Н. н. знизу (зверху) функція — **борелівська**, отже вимірна для кожної міри Радона $\mu\ge0$.
>
> *Спирається на:* [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous|напівнеперервність]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-borel-fn|борелівське відображення]]

^prop-lsc

> [!proof]- Чому н. н. знизу функція борелівська (с. 556)
> 1. **$f^{-1}(]a,+\infty])$ відкрита** для кожного $a$ — *означення н. н. знизу*.
> 2. **Різниці:** $f^{-1}(]a,b])=f^{-1}(]a,+\infty])-f^{-1}(]b,+\infty])$ — борелівська.
> 3. **Інтервали:** $f^{-1}(]a,b[)=\bigcup_{n\ge1}f^{-1}(]a,b-1/n])$ — зліченне об'єднання.
> 4. **Відкриті** $O\subset\mathbb R$ — зліченні об'єднання неперетинних інтервалів ⇒ $f^{-1}(O)$ борелівська. ∎

^proof-lsc-borel

> [!thm] Теорема 39₂ · с. 556 · *Upper integral of an lsc function from inside*
> Для н. н. знизу $f\ge0$ (зі скінченними чи нескінченними значеннями)
> $$\int^*f=\sup\{\mu(\varphi):\varphi\in\mathscr C(X),\ 0\le\varphi\le f\}.$$
>
> *Спирається на:* [[#^prop-lsc|властивості н. н. знизу]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open|зовнішня міра відкритої множини]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform|рівномірна збіжність]]

^thm-39-2

> [!proof]- Доведення (с. 556–557)
> «≥»: $\mu(\varphi)=\int\varphi\le\int^*f$ для $0\le\varphi\le f$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30|теорема 30]] і монотонність*. Доводимо: для $A<\int^*f$ є $\varphi\in\mathscr C(X)$, $0\le\varphi\le f$, $\mu(\varphi)\ge A$.
> 1. **Зрізка.** Для $A<B<\int^*f$ є $M\ge0$ і компакт $K$ з $\int^*f_{M,K}\ge B$ — *означення верхнього інтеграла через зрізки*.
> 2. **Відкритий окіл.** $\mathscr V\supset K$ — відкритий відносно компактний окіл; $g=\inf(f,M\chi_{\mathscr V})$. Тоді $f_{M,K}\le g\le f$, тож $\int^*g\ge B$. $g$ н. н. знизу (нижня обвідна двох), обмежена, з носієм у $\bar{\mathscr V}$.
> 3. **Сходинки.** $O_{k,n}=g^{-1}(]kM/n,M])$ — відкриті, бо $g$ н. н. знизу. $g_n=\sum_{k=1}^{n-1}\frac Mn\chi_{O_{k,n}}$ — етажна, дорівнює $kM/n$ на $g^{-1}(]kM/n,(k+1)M/n])$ і $0$ поза цими множинами. $g_n\le g$, $g-g_n\le M/n$.
> 4. **Рівномірна збіжність** $g_n\to g$ з носіями у фіксованому компакті $\bar{\mathscr V}$ ⇒ $\int g_n\to\int g\ge B>A$. Беремо $n$ з $\int g_n>A$; $\delta=\int g_n-A>0$.
> 5. **Неперервні всередині відкритих.** Для кожного $k$ є неперервна $0\le\varphi_k\le\chi_{O_{k,n}}$ з компактним носієм у $O_{k,n}$ і $\mu(\varphi_k)\ge\mu(O_{k,n})-\delta/M$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open|означення міри відкритої множини]]; $\mu(O_{k,n})<\infty$, бо $O_{k,n}\subset\mathscr V$*.
> 6. **Збираємо:** $\varphi=\sum_{k=1}^{n-1}\frac Mn\varphi_k$ — неперервна, з компактним носієм, $0\le\varphi\le g_n\le g\le f$, і
> $$\mu(\varphi)\ge\sum_{k=1}^{n-1}\frac Mn\mu(O_{k,n})-\sum_{k=1}^{n-1}\frac Mn\frac\delta M=\int g_n-\frac{n-1}n\delta>A.\ ∎$$

^proof-39-2

![[an.04.04-thm39-2.svg]]

> [!gap] Що Шварц пропускає в кроці 5
> Потрібно $\varphi_k\le\chi_{O_{k,n}}$, тобто $\varphi_k\le1$. Інакше оцінка $\varphi\le g_n$ не випливає. Саме такі $\varphi$ стоять в означенні зовнішньої міри відкритої множини (§04.03), тож це не помилка, а невимовлена умова. Також важливо, що $O_{k,n}$ мають скінченну міру. Для цього Шварц і вводить відносно компактний окіл $\mathscr V$, хоча не каже, що він відносно компактний.

^gap-39-2

Теорема працює лише для н. н. знизу функцій. Для $f=\chi_{\mathbb R\setminus\mathbb Q}$ на $\mathbb R$ маємо $\int^*f=+\infty$. Але кожна неперервна $0\le\varphi\le f$ дорівнює нулю на щільній множині $\mathbb Q$, отже скрізь, і $\mu(\varphi)=0$.

> [!thm] Теорема 39₃ · с. 557 · *Upper integral from outside by lsc functions*
> Для будь-якої $f\ge0$
> $$\int^*f=\inf\Bigl\{\int^*g:\ g\ge f,\ g\ \text{н. н. знизу}\Bigr\}.$$
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]] · [[#^lemma-36|лема до теореми 36]] · [[#^thm-36|теорема 36]] · [[#^prop-lsc|властивості н. н. знизу]]

^thm-39-3

> [!proof]- Доведення (с. 557–558)
> «≤» — монотонність. Доводимо, що для $\varepsilon>0$ є н. н. знизу $h\ge f$ з $\int^*h\le\int^*f+\varepsilon$.
>
> **1. $f$ обмежена з компактним носієм.**
> 1. **Етажна мажоранта** $g=\sum_{i=1}^Ng_i\chi_{A_i}\ge f$ з компактним носієм, $\int g\le\int^*f+\varepsilon/2$; $g_i>0$, $A_i$ вимірні скінченної міри — *означення верхнього інтеграла; можна вважати $g\ge0$*.
> 2. **Відкриті розширення.** $M=\max|g_i|$; відкриті $O_i\supset A_i$ з $\mu(O_i)\le\mu(A_i)+\varepsilon/(2NM)$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner|зовнішня міра — inf по відкритих]]*.
> 3. **$h=\sum g_i\chi_{O_i}$** н. н. знизу (сума н. н. знизу невід'ємних) і
> $$f\le g\le h,\qquad\int h\le\sum_ig_i\Bigl(\mu(A_i)+\frac\varepsilon{2NM}\Bigr)\le\int g+\frac\varepsilon2\le\int^*f+\varepsilon.$$
>
> **2. Довільна $f$.**
> 4. **Зрізки** $f_{n,K_n}$ (зростаючі компакти $K_n$, $\bigcup K_n=X$) обмежені з компактними носіями. За п. 1 є н. н. знизу $g_n\ge f_{n,K_n}$ з $\int g_n\le\int^*f_{n,K_n}+\varepsilon/2^{n+1}$.
> 5. **Обвідні** $\gamma_n=\sup(g_0,\dots,g_n)$: $\int\gamma_n\le\int^*f_{n,K_n}+\varepsilon(1-1/2^{n+1})$ — *[[#^lemma-36|лема до теореми 36]]; $g_n$ інтегровні: етажні на відкритих множинах скінченної міри*.
> 6. **Границя** $\gamma=\lim\gamma_n=\sup_n\gamma_n$ н. н. знизу (верхня обвідна), $\gamma\ge f_{n,K_n}$ для всіх $n$ ⇒ $\gamma\ge f$.
> 7. **Монотонна збіжність:** $\int^*\gamma=\lim\int^*\gamma_n\le\lim\int^*f_{n,K_n}+\varepsilon=\int^*f+\varepsilon$ — *[[#^thm-36|теорема 36]]*. ∎

^proof-39-3

![[an.04.04-thm39-3.svg]]

> [!example] Зауваження 1°–2° · с. 558–559 · *Why lsc and not continuous; an alternative construction*
> 1°. Н. н. знизу функції не замінити неперервними. Для $f=\chi_{\mathbb Q}$ на $\mathbb R$ $\int^*f=0$, але кожна неперервна мажоранта $\ge1$ на щільній $\mathbb Q$, отже скрізь, і її інтеграл нескінченний.
> 2°. Разом теореми 39₂ і 39₃ дають верхній інтеграл двома граничними переходами просто з функціонала $\mu$:
> $$\int^*f=\inf_{g\ge f,\ g\ \text{н. н. знизу}}\Bigl(\sup_{0\le\varphi\le g,\ \varphi\in\mathscr C(X)}\mu(\varphi)\Bigr).\qquad(IV, 4; 40)$$
> Цю формулу можна взяти **за означення**. Тоді інтегровні функції означаються як $L^1$-границі функцій з $\mathscr C(X)$ (як у теоремі 32), і $\int\varphi=\mu(\varphi)$ стає означенням — не потрібна «ідіотська» (за словами Шварца) теорема 30. Міру множини означають потім як інтеграл індикатора. Для векторних функцій беруть $\mathscr C(X)\otimes F$ — функції $\sum g_i\varphi_i$, $g_i\in F$, $\varphi_i\in\mathscr C(X)$ — з $\int\sum g_i\varphi_i=\sum g_i\mu(\varphi_i)$. Інтегровні функції й інтеграл виходять ті самі. Шварц вважає цей шлях коротшим, але абстрактнішим; доведення деяких теорем стають складнішими.
>
> *Спирається на:* [[#^thm-39-2|теорема 39₂]] · [[#^thm-39-3|теорема 39₃]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]

^rem-39-3

> [!thm] Теорема 39₄ · с. 559 · *Directed families of lsc functions*
> $(f_i)_{i\in I}$ — **довільна** сім'я н. н. знизу функцій $f_i\ge0$, $f$ — її верхня обвідна. Нехай сім'я **напрямлена вгору**: для будь-яких $i,j\in I$ є $k$ з $f_k\ge\sup(f_i,f_j)$. Тоді
> $$\int^*f=\sup_{i\in I}\int^*f_i.$$
>
> *Спирається на:* [[#^thm-39-2|теорема 39₂]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]]

^thm-39-4

> [!proof]- Доведення (с. 559–560)
> «≥» очевидне. Нехай $A<\int^*f$.
> 1. **Неперервна міноранта** $\varphi\in\mathscr C(X)$, $0\le\varphi\le f$, $\int\varphi>A$ — *[[#^thm-39-2|теорема 39₂]]; $f$ н. н. знизу як верхня обвідна*. $K$ — носій $\varphi$, $\delta=(\int\varphi-A)/\mu(K)$.
> 2. **Поточково.** Для $a\in K$ є $i_a$ з $f_{i_a}(a)\ge\varphi(a)-\delta/2$ — *$\sup_if_i(a)=f(a)\ge\varphi(a)$; Шварц пише $f(a)-\delta/2$, що не має сенсу при $f(a)=+\infty$*.
> 3. **Локально.** $\varphi$ неперервна, $f_{i_a}$ н. н. знизу ⇒ є відкритий окіл $\mathscr V_a$, на якому $f_{i_a}\ge\varphi-\delta$.
> 4. **Компактність:** $K\subset\mathscr V_{a_1}\cup\dots\cup\mathscr V_{a_n}$. Напрямленість дає $k$ з $f_k\ge\sup(f_{i_{a_1}},\dots,f_{i_{a_n}})$.
> 5. **Тоді** $f_k\ge\varphi-\delta$ на $K$, а отже скрізь $f_k\ge(\varphi-\delta)\chi_K$ — поза $K$ права частина $0\le f_k$. Звідси $\int^*f_k\ge\int\varphi-\delta\mu(K)=A$. (Якщо $\mu(K)=0$, то $\int\varphi=0$ і $A<0$ — тривіально.) ∎

^proof-39-4

![[an.04.04-thm39-4.svg]]

Це майже єдина властивість інтеграла, що працює для границь **незліченних** сімей. Без напівнеперервності вона хибна: для $f=1$ на $\mathbb R$, $\mu=dx$ і $f_i$ — індикаторів скінченних множин $\int^*f_i=0$, а $\int^*f=+\infty$.

> [!gap] Простори, не зліченні на нескінченності
> Шварц завжди припускав, що $X$ — **зліченне на нескінченності** (зліченне об'єднання компактів). Його контрприклад без цього припущення: $X$ — диз'юнктне об'єднання незліченної кількості прямих $\mathbb R_i$, множина відкрита ⇔ відкриті всі її перетини з $\mathbb R_i$. На кожній прямій — $dx$; $\mu(\varphi)=\sum_i\int\varphi_i\,dx$ (сума скінченна, бо компактний носій лежить у скінченній кількості прямих).
> - $A$ — множина нулів усіх $\mathbb R_i$. Вона замкнена, але **невимірна** в сенсі с. 501: кожна відкрита $O\supset A$ містить непорожні відкриті множини на всіх $\mathbb R_i$, тож $\mu^*(A)=+\infty$; кожен компакт у $A$ скінченний, тож $\mu_*(A)=0$.
> - $\chi_A$ має властивість Лузіна, але не вимірна в сенсі с. 510.
> - Верхній інтеграл з с. 520 дає $\int^*\chi_A=0\ne\mu^*(A)$, а через н. н. знизу функції (IV, 4; 40) — $\int^*\chi_A=+\infty$.
>
> Отже, різні побудови теорії тут **не еквівалентні**. Для таких $X$ треба брати (IV, 4; 40) за означення, міру множини — як інтеграл індикатора, вимірність — за Лузіним. Більшість теорем зберігається, але не всі. Шварц радить кожному, хто має елементарну обережність, не думати про такі простори без крайньої потреби.

^gap-sigma-compact

> [!verify] с. 555–561: напівнеперервні функції, теореми 39₂–39₄
> Звірте: перелік властивостей н. н. знизу функцій і доведення борелівості (с. 555–556); теорему 39₂ і доведення: $g=\inf(f,M\chi_{\mathscr V})$, $O_{k,n}=g^{-1}(]kM/n,M])$, $g_n=\sum\frac Mn\chi_{k,n}$, $\mu(\varphi_k)\ge\mu(O_{k,n})-\delta/M$, підсумкову оцінку; зауваження про ірраціональні; теорему 39₃ ($\mu(O_i)\le\mu(A_i)+\varepsilon/(2NM)$); зауваження 1° ($\chi_{\mathbb Q}$), 2° і формулу (IV, 4; 40); означення через $\mathscr C(X)\otimes F$; теорему 39₄, її доведення і контрприклад зі скінченними множинами; приклад з незліченною кількістю прямих.

^verify-p555-lsc

## Розбір (частина 3, с. 561–572)

### Норма порядку p і нерівність Мінковського (с. 561–563)

Простір $\mathscr L^1$ — це функції зі скінченним $\int^*\|f\|$. Природне узагальнення — вимагати скінченності $\int^*\|f\|^p$. Чому саме степені? $\|f\|^p$ при $p>1$ сильніше «штрафує» великі значення і слабше — малі. Тому $\mathscr L^p$ при різних $p$ контролюють різні речі: висоту піків і товщину хвостів. Для $p=2$ з'являється ще й скалярний добуток.

> [!def] Норма порядку $p$ · с. 561 · *$p$-norm of a non-negative function*
> Для $f\ge0$ (скінченні або нескінченні значення, означена $\mu$-м. в.) і дійсного $p\ge1$
> $$N_p(f)=N_p(X,\mu;f)=\Bigl(\int^*f^p\Bigr)^{1/p}.\qquad(IV, 4; 41)$$
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]] · [[an.03.10 Constrained extrema#^def-p-norm|$p$-норма вектора]]

^def-np

> [!thm] Теорема 40 · с. 562 · *Minkowski's inequality for functions*
> $f\le g$ ⇒ $N_p(f)\le N_p(g)$; $N_p(f+g)\le N_p(f)+N_p(g)$, $N_p(kf)=|k|N_p(f)$ (IV, 4; 42) — **нерівність Мінковського** (опуклості). Загальніше, для $u_n\ge0$ на $X$ — **нерівність зліченної опуклості**
> $$N_p\Bigl(\sum_{n=0}^\infty u_n\Bigr)\le\sum_{n=0}^\infty N_p(u_n).\qquad(IV, 4; 43)$$
>
> *Спирається на:* [[an.03.10 Constrained extrema#^thm-minkowski|Мінковський для скінченних сум]] · [[#^thm-36|теорема 36]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл і зрізки]]

^thm-40

> [!proof]- Доведення (с. 562–563)
> Для $kf$ — очевидно. Монотонність — з монотонності верхнього інтеграла.
> 1. **Етажні з компактним носієм:** $f=\sum f_i\varphi_{X_i}$, $g=\sum g_i\varphi_{X_i}$ зі спільним розбиттям (IV, 4; 44). Тоді $N_p(f)=\|\vec Z\|_p$ — зважена $p$-норма вектора $(f_1,\dots,f_n)$ з вагами $c_i=\mu(X_i)$. Нерівність — це Мінковський для скінченних сум — *[[an.03.10 Constrained extrema#^thm-minkowski|теорема 35 гл. III]]*.
> 2. **Обмежені з компактним носієм.** Для етажних мажорант $f_1\ge f$, $g_1\ge g$ з компактним носієм: $N_p(f+g)\le N_p(f_1+g_1)\le N_p(f_1)+N_p(g_1)$ (IV, 4; 45). Беремо інфімум праворуч — *для обмеженої $f$ з компактним носієм $\int^*f^p=\inf\int f_1^p$ по етажних мажорантах, а $f_1^p$ — мажоранта $f^p$ і навпаки*.
> 3. **Довільні $f,g\ge0$:** $(f+g)_{M,K}\le f_{M,K}+g_{M,K}$ (IV, 4; 46) — *$\min(f+g,M)\le\min(f,M)+\min(g,M)$*. Звідси за кроком 2 $N_p((f+g)_{M,K})\le N_p(f)+N_p(g)$ (IV, 4; 47). Супремум ліворуч по $M,K$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|$\int^*$ — супремум зрізок]]; $(f^p)_{M^p,K}=(f_{M,K})^p$*.
> 4. **Зліченна опуклість:** для скінченних сум — (IV, 4; 48) за кроком 3. Частинні суми зростають, і $\bigl(\sum_0^mu_n\bigr)^p\uparrow\bigl(\sum u_n\bigr)^p$. Перехід до границі — *[[#^thm-36|теорема 36 (монотонна збіжність)]]*. ∎

^proof-40

> [!def] Простір $\mathscr L^p(X,\mu;\vec F)$ · с. 563 · *Functions with integrable $p$-th power*
> $X$ — локально компактний, зліченний на нескінченності, $\mu\ge0$ — міра Радона, $\vec F$ — банахів, $1\le p<\infty$. $\vec f:X\to\vec F$ належить $\mathscr L^p(X,\mu;\vec F)$ (*має інтегровний $p$-й степінь*), якщо для кожного $\varepsilon>0$ є етажна $\vec g$ з компактним носієм і $N_p(\|\vec f-\vec g\|)\le\varepsilon$. Інакше: є **апроксимуюча послідовність** етажних $\vec f_n$ з компактним носієм, $N_p(\|\vec f-\vec f_n\|)\to0$. $\mathscr L^1(\vec F)$ — інтегровні функції.
>
> Позначення $\mathscr L^p(X,\mu)$ чи $\mathscr L^p$ — для скалярних функцій. Етажні функції можна замінити неперервними розкладними з компактним носієм (як у теоремі 32).
>
> *Спирається на:* [[#^def-np|$N_p$]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровні функції]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]

^def-lp

> [!gap] «Інтегровність гарантована» — друкарська помилка
> На с. 564 у перекладі сказано, що для $p\ne1$ інтегровність функції з $\mathscr L^p$ «гарантирована». Має бути «**не** гарантована». Приклад: $f=1/x$ на $[1,\infty[$ лежить в $\mathscr L^2$ ($\int_1^\infty x^{-2}=1$), але не в $\mathscr L^1$. Сам Шварц далі (зауваження 2°) наводить такий самий контрприклад $1/\sqrt{1+x^2}$. Вкладення $\mathscr L^p\subset\mathscr L^1$ є лише при скінченній мірі (наслідок 3).

^gap-lp-not-integrable

> [!thm] Теореми 41–42 · с. 564 · *$\|f\|\in\mathscr L^p$; $\mathscr L^p$ is a seminormed space*
> **41.** $\vec f\in\mathscr L^p(\vec F)$ ⇒ $\|\vec f\|\in\mathscr L^p$.
> **42.** $\mathscr L^p(\vec F)$ — векторний простір, і $N_p(\vec f)=N_p(\|\vec f\|)=\bigl(\int^*\|\vec f\|^p\bigr)^{1/p}$ (IV, 4; 49) — **напівнорма**: $N(k\vec X)=|k|N(\vec X)$, $N(\vec X+\vec Y)\le N(\vec X)+N(\vec Y)$ (IV, 4; 50). Це не норма: $N_p(\vec f)=0$ означає лише $\vec f=0$ м. в.
>
> *Спирається на:* [[#^thm-40|теорема 40]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]

^thm-41-42

> [!proof]- Доведення (с. 564)
> **41** — дослівно як теорема 29 для $p=1$: $\bigl|\|\vec f\|-\|\vec f_n\|\bigr|\le\|\vec f-\vec f_n\|$, тож $\|\vec f_n\|$ — апроксимуюча для $\|\vec f\|$.
>
> **42.** Якщо $\vec f_n,\vec g_n$ — апроксимуючі для $\vec f,\vec g$, то $N_p(\|(\vec f+\vec g)-(\vec f_n+\vec g_n)\|)\le N_p(\|\vec f-\vec f_n\|)+N_p(\|\vec g-\vec g_n\|)\to0$ — *[[#^thm-40|Мінковський]] і монотонність $N_p$*. Отже, $\vec f_n+\vec g_n$ — апроксимуюча для $\vec f+\vec g$. Для $k\vec f$ — аналогічно. Властивості напівнорми — теорема 40. Нуль: $\int^*\|\vec f\|^p=0$ ⇔ $\vec f=0$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. ∎

^proof-41-42

> [!thm] Теорема 43 і наслідок · с. 564–566 · *Absolutely convergent series in $\mathscr L^p$; a.e. subsequence*
> Нехай $\vec u_n\in\mathscr L^p(\vec F)$ і $\sum N_p(\vec u_n)<\infty$. Тоді $\sum\vec u_n(x)$ збігається абсолютно м. в. Сума $\vec S$ лежить в $\mathscr L^p(\vec F)$, і
> $$N_p(\vec S)\le\sum N_p(\vec u_n)\qquad(IV, 4; 51)$$
> (нерівність зліченної опуклості), $N_p(\vec S-\vec S_m)=N_p(\vec R_m)\to0$ і $N_p(\vec S_m)\to N_p(\vec S)$.
>
> **Наслідок.** Якщо $\vec f_n\to\vec f$ в $\mathscr L^p(\vec F)$, то деяка підпослідовність збігається до $\vec f$ м. в.
>
> *Спирається на:* [[#^thm-37|теорема 37]] · [[#^thm-38|теорема 38]] · [[#^thm-40|теорема 40]]

^thm-43

> [!proof]- Доведення (с. 565–566)
> 1. **Збіжність м. в.:** $N_p(\sum\|\vec u_n\|)\le\sum N_p(\vec u_n)<\infty$ — *[[#^thm-40|(IV, 4; 43)]]* ⇒ $\sum\|\vec u_n(x)\|<\infty$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]] для $(\sum\|\vec u_n\|)^p$*.
> 2. **Хвости:** $N_p(\vec R_m)\le\sum_{n>m}N_p(\vec u_n)\to0$ — *зліченна опуклість для хвоста*.
> 3. **$\vec S\in\mathscr L^p$:** $\vec S_m\in\mathscr L^p$ (теорема 42), і $N_p(\vec S-\vec S_m)\to0$. Беремо етажну $\vec g$ з $N_p(\vec S_m-\vec g)\le\varepsilon$ і отримуємо $N_p(\vec S-\vec g)\le2\varepsilon$ — *Мінковський*.
> 4. **Наслідок** — як теорема 38: вибираємо $n_k$ з $N_p(\vec f-\vec f_{n_k})\le2^{-k}$. Тоді ряд $\sum(\vec f_{n_{k+1}}-\vec f_{n_k})$ задовольняє умову теореми 43, і його частинні суми $\vec f_{n_k}-\vec f_{n_0}$ збігаються м. в. ∎

^proof-43

Шварц попереджає про вільність мови. $\mathscr L^p$ лише напівнормований, тож «$\vec f_n\to\vec f$ в $\mathscr L^p$» не визначає границю однозначно: границею є кожна $\vec g=\vec f$ м. в. Звідси перехід до $L^p$ — фактор-простору за функціями, рівними нулю м. в. (частина 4).

> [!thm] Теорема 44 і наслідок · с. 566 · *Characterization of $\mathscr L^p$*
> $\vec f\in\mathscr L^p(\vec F)$ ⇔ $\vec f$ вимірна і $\int^*\|\vec f\|^p<\infty$.
>
> **Наслідок.** Тоді $\|\vec f\|^p$ інтегровна. Загальніше, при $q\le p$ маємо $\|\vec f\|^q\in\mathscr L^{p/q}$.
>
> *Спирається на:* [[#^thm-39|теорема 39]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]]

^thm-44

> [!proof]- Доведення (с. 566)
> Дослівно як [[#^proof-39|теорема 39]] з заміною $\int^*\|\cdot\|$ на $N_p(\|\cdot\|)$: етажні наближення обрізаються за нормою, а зрізки $\vec f\varphi_{H_n}$ мажоруються $\|\vec f\|\in\mathscr L^p$ і збігаються в $\mathscr L^p$ за теоремою Лебега для $\|\vec f-\vec f_n\|^p\le2^p\|\vec f\|^p$.
>
> **Наслідок.** $\vec f$ вимірна ⇒ $\|\vec f\|^q$ вимірна — *неперервність норми і степеня, [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]]*; $\int^*(\|\vec f\|^q)^{p/q}=N_p(\vec f)^p<\infty$ ⇒ теорема 44. ∎

^proof-44

> [!thm] Теорема 45 · с. 566–567 · *Composition with a continuous linear map*
> $L:\vec F\to\vec G$ — неперервне лінійне відображення банахових просторів. Якщо $\vec f\in\mathscr L^p(\vec F)$, то $L\circ\vec f\in\mathscr L^p(\vec G)$ і
> $$N_p(L\circ\vec f)\le\|L\|\,N_p(\vec f).\qquad(IV, 4; 52)$$
> При $p=1$: $L\circ\vec f$ інтегровна і $\int L\circ\vec f=L\bigl(\int\vec f\bigr)$ (IV, 4; 53).
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|норма оператора]] · [[#^def-lp|апроксимуюча послідовність]]

^thm-45

Доведення коротке. Оцінка випливає з $\|(L\circ\vec f)(x)\|\le\|L\|\|\vec f(x)\|$. Для (IV, 4; 53) беремо апроксимуючу послідовність етажних $\vec f_n$: для етажних рівність очевидна (лінійність $L$), а обидві частини неперервні за $N_1$. Тож $L$ індукує неперервне лінійне відображення $\mathscr L^p(\vec F)\to\mathscr L^p(\vec G)$ з нормою $\le\|L\|$. Найчастіше це застосовують так: інтеграл комутує з координатними функціоналами, з взяттям дійсної частини, з множенням на матрицю.

> [!verify] с. 561–567: $N_p$, теореми 40–45
> Звірте: (IV, 4; 41)–(IV, 4; 48) і доведення теореми 40; означення $\mathscr L^p(X,\mu;\vec F)$ і обидві виноски на с. 563 (зокрема $\delta=(\varepsilon/2NM)^p$); фразу на с. 564 про «гарантовану» інтегровність (див. [[#^gap-lp-not-integrable|прогалину]]); теореми 41–43, (IV, 4; 49)–(IV, 4; 51); наслідок теореми 43; теорему 44 і наслідок; теорему 45, (IV, 4; 52)–(IV, 4; 53).

^verify-p561-lp

### Гельдер і Коші — Шварц (с. 567–569)

> [!thm] Теорема 46 · с. 567 · *Hölder's inequality for a continuous bilinear map*
> $\vec f\in\mathscr L^p(\vec F)$, $\vec g\in\mathscr L^q(\vec G)$, $B:\vec F\times\vec G\to\vec H$ — неперервне білінійне. Якщо $r\ge1$ і $\frac1r=\frac1p+\frac1q$, то $B(\vec f,\vec g):x\mapsto B(\vec f(x),\vec g(x))$ лежить в $\mathscr L^r(\vec H)$ і
> $$N_r(B(\vec f,\vec g))\le\|B\|\,N_p(\vec f)\,N_q(\vec g).\qquad(IV, 4; 54)$$
>
> *Спирається на:* [[an.03.10 Constrained extrema#^thm-holder|Гельдер для скінченних сум]] · [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm|норма білінійного відображення]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 3 теореми 23₂]] · [[#^thm-44|теорема 44]]

^thm-46

> [!proof]- Доведення (с. 567)
> 1. **Дійсні $f,g\ge0$:** $N_r(fg)\le N_p(f)N_q(g)$ доводиться за схемою теореми 40 — етажні, обмежені з компактним носієм, зрізки — зі зведенням до [[an.03.10 Constrained extrema#^thm-holder|теореми 36 гл. III]].
> 2. **Загальний випадок:** $\|B(\vec f(x),\vec g(x))\|\le\|B\|\|\vec f(x)\|\|\vec g(x)\|$ — *[[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm|норма $B$]]* ⇒ (IV, 4; 54) з кроку 1 для $\|\vec f\|,\|\vec g\|$.
> 3. **Належність $\mathscr L^r$:** $\vec f,\vec g$ вимірні (теорема 44) ⇒ $B(\vec f,\vec g)$ вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|наслідок 3 теореми 23₂]]*; $N_r<\infty$ ⇒ теорема 44. ∎

^proof-46

Звідки береться Гельдер, видно з нерівності Юнга $ab\le\frac{a^p}p+\frac{b^q}q$ ($\frac1p+\frac1q=1$). Нормуємо $N_p(f)=N_q(g)=1$, застосовуємо Юнга в кожній точці до $|f(x)|,|g(x)|$ та інтегруємо: $\int|fg|\le\frac1p+\frac1q=1$.

![[an.04.04-young-holder.svg]]

Зауваження Шварца: при $r<1$ (наприклад, $p=q=1$, $r=\frac12$) нічого певного сказати не можна. Зміст теореми — $(\vec f,\vec g)\mapsto B(\vec f,\vec g)$ є неперервним білінійним відображенням $\mathscr L^p\times\mathscr L^q\to\mathscr L^r$.

> [!thm] Наслідки 1–2 · с. 567–568 · *Conjugate exponents; Cauchy–Schwarz*
> **1.** $p,p'$ — **спряжені показники**: $\frac1p+\frac1{p'}=1$, тобто $p'=\frac p{p-1}$. Якщо $\vec f\in\mathscr L^p(\vec F)$, $\vec g\in\mathscr L^{p'}(\vec G)$, то $B(\vec f,\vec g)$ інтегровна і
> $$\Bigl\|\int B(\vec f,\vec g)\Bigr\|\le\|B\|N_p(\vec f)N_{p'}(\vec g);\qquad\text{зокрема}\quad\Bigl|\int fg\Bigr|\le N_p(f)N_{p'}(g).\qquad(IV, 4; 55–56)$$
> **2.** При $p=p'=2$: $\|\int B(\vec f,\vec g)\|\le\|B\|N_2(\vec f)N_2(\vec g)$ (IV, 4; 57). Для комплексних функцій — **нерівність Коші — Шварца**
> $$\Bigl|\int f\bar g\Bigr|\le\Bigl(\int|f|^2\Bigr)^{1/2}\Bigl(\int|g|^2\Bigr)^{1/2}.\qquad(IV, 4; 58)$$
>
> *Спирається на:* [[#^thm-46|теорема 46]] · [[an.03.10 Constrained extrema#^cor-conjugate|спряжені показники для сум]] · [[an.03.01 Affine spaces#^thm-hermitian-cs|Коші — Шварц для півторалінійних форм]]

^cor-46

> [!verify] с. 568: $p'=1/(1-p)$
> У скані на с. 568 спряжений показник записано як $p'=1/(1-p)$. Це хибно: з $\frac1p+\frac1{p'}=1$ маємо $p'=\frac p{p-1}$ (для $p=2$ — $p'=2$, а $1/(1-p)=-1$). Найімовірніше, друкарська помилка перекладу. Звірте з оригіналом, якщо є під рукою.

^verify-p568-conjugate

Шварц наводить два доведення (IV, 4; 58). **Класичне:** $\int|f+\lambda g|^2\ge0$ (IV, 4; 59) для всіх $\lambda\in\mathbb C$. Розкриваємо: $\int|f|^2+\lambda\int g\bar f+\bar\lambda\int f\bar g+|\lambda|^2\int|g|^2\ge0$ (IV, 4; 60), тож дискримінант недодатний. **Коротше:** (IV, 4; 58) — це нерівність Коші — Шварца для півторалінійної форми $(f,g)\mapsto\int f\bar g$ на $\mathscr L^2$ ([[an.03.01 Affine spaces#^thm-hermitian-cs|теорема 2₃ гл. III]]). Але щоб так говорити, треба спершу знати, що $\mathscr L^2$ — векторний простір і $f\bar g$ інтегровна. Це дає (IV, 4; 61): $|f+g|^2\le2(|f|^2+|g|^2)$ і $|f\bar g|\le|f|^2+|g|^2$, і далі теорема 44.

![[an.04.04-cauchy-schwarz.svg]]

> [!example] Коли в (IV, 4; 58) рівність · с. 569 · *Equality case*
> Нерівність строга, якщо $N_2(g)>0$ і $N_2(f+\lambda g)>0$ для всіх $\lambda$: тоді тричлен (IV, 4; 59) ніде не дорівнює нулю, і дискримінант від'ємний. Отже, рівність можлива лише тоді, коли $\alpha f+\beta g=0$ м. в. для деяких сталих $\alpha,\beta$, не рівних нулю одночасно.
>
> *Спирається на:* [[#^cor-46|наслідок 2]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]

^ex-cs-equality

### Вкладення і нееквівалентність норм (с. 569–572)

> [!thm] Наслідок 3 · с. 569 · *Inclusions for finite measure*
> Якщо $\|\mu\|<+\infty$, то $\mathscr L^p(\vec F)\subset\mathscr L^r(\vec F)$ для всіх $1\le r\le p$, і
> $$N_r(\vec f)\le\|\mu\|^{1/r-1/p}N_p(\vec f).\qquad(IV, 4; 61_2)$$
>
> *Спирається на:* [[#^thm-46|теорема 46]] · [[#^thm-44|теорема 44]]

^cor-46-3

> [!proof]- Доведення (с. 569)
> 1. **Гельдер з одиницею:** $B(\vec f,k)=k\vec f$, $\vec F\times\mathbb K\to\vec F$, $\|B\|=1$; $g\equiv1$, $\frac1q=\frac1r-\frac1p$ — *[[#^thm-46|теорема 46]]*.
> 2. **$N_q(1)=\|\mu\|^{1/q}=\|\mu\|^{1/r-1/p}$** ⇒ (IV, 4; 61₂).
> 3. **Без нерівності** (виноска Шварца): $\|\vec f\|^r\le1+\|\vec f\|^p$ (окремо для $\|\vec f\|\le1$ і $\ge1$), а $\int^*1=\|\mu\|<\infty$. ∎

^proof-46-3

Для обмеженого інтервалу з $dx$ це означає $\mathscr L^p\subset\mathscr L^r$ при $r\le p$. Зокрема, кожна функція з будь-якого $\mathscr L^p$ лежить в $\mathscr L^1$, тобто інтегровна. Але далі Шварц показує, чого **немає**.

> [!example] Зауваження 1°–3° · с. 570–571 · *No reverse inclusions; non-equivalent norms*
> 1°. Обернених вкладень немає: на $[0,1]$ функція $x^{-1/2}\in\mathscr L^1$, але $\notin\mathscr L^2$.
> 2°. При $\|\mu\|=\infty$ вкладень немає зовсім: на $\mathbb R$ функція $1/\sqrt{1+x^2}\in\mathscr L^2$, але $\notin\mathscr L^1$.
> 3°. На $C[0,1]$ (неперервні комплексні) $N_p$ — справжні норми, і при різних $p$ вони **не еквівалентні**. Приклад: «намети» $f_n(x)=n(1-nx)$ на $[0,\frac1n]$, $0$ далі (IV, 4; 61₂), з
> $$N_p(f_n)=n^{1-1/p}\Bigl(\frac1{p+1}\Bigr)^{1/p}.\qquad(IV, 4; 61_3)$$
> Для $q>p$ відношення $N_q(f_n)/N_p(f_n)\sim n^{1/p-1/q}\to\infty$, тож нерівності $N_q\le kN_p$ немає.
>
> *Спирається на:* [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence|теорема 12 гл. II]] · [[an.02.04 Metric spaces and topological spaces#^thm-finite-dim|теорема 13 гл. II]]

^rem-46

> [!proof]- Чому $N_p$ — норма на $C[0,1]$ і звідки (IV, 4; 61₃)
> 1. **Норма.** Нехай $N_p(f)=0$, тоді $f=0$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. Для $c\in[0,1]$ і $\varepsilon>0$ є $\eta$ з $|f(x)-f(c)|\le\varepsilon$ при $|x-c|\le\eta$. Ці $x$ утворюють інтервал довжини $\ge\eta$, а нуль-множина не містить інтервалу. Отже, там є $x$ з $f(x)=0$, і $|f(c)|\le\varepsilon$.
> 2. **(IV, 4; 61₃):** $\int_0^{1/n}n^p(1-nx)^p\,dx=n^p\cdot\frac1n\cdot\frac1{p+1}$ — *заміна $t=nx$* ⇒ $N_p=n^{1-1/p}(p+1)^{-1/p}$.

^proof-rem-46

![[an.04.04-lp-no-inclusion.svg]]

![[an.04.04-tents.svg]]

> [!gap] Нумерація (IV, 4; 61₂)
> Шварц двічі використовує номер (IV, 4; 61₂): для оцінки в наслідку 3 і для означення «наметів» $f_n$. У нотатці зберігаємо обидва, як у скані, але посилаємося на них за змістом.

^gap-numbering

> [!thm] Наслідок 4 · с. 571 · *Interpolation between $\mathscr L^p$ and $\mathscr L^q$*
> Якщо $\vec f\in\mathscr L^p(\vec F)\cap\mathscr L^q(\vec F)$, то $\vec f\in\mathscr L^r(\vec F)$ для всіх $p\le r\le q$ і
> $$N_r(\vec f)\le N_p(\vec f)^\alpha N_q(\vec f)^\beta,\qquad\alpha=\frac{\frac1r-\frac1q}{\frac1p-\frac1q},\quad\beta=\frac{\frac1p-\frac1r}{\frac1p-\frac1q}.\qquad(IV, 4; 61_4)$$
> Отже, множина $p\ge1$, для яких $\vec f\in\mathscr L^p$, — **інтервал** у $[1,+\infty[$ (будь-якого типу), і на ньому $\xi\mapsto\ln N_{1/\xi}(\vec f)$ **опукла**.
>
> *Спирається на:* [[#^thm-46|теорема 46]] · [[#^thm-44|теорема 44]] · [[an.03.01 Affine spaces#^def-barycenter|барицентр]] · [[an.03.02 Real functions of a real variable. One-sided continuity#^def-convex-function|опукла функція]]

^cor-46-4

> [!proof]- Доведення (с. 571–572)
> 1. **Зведення:** $\vec f$ вимірна ⇒ досить довести (IV, 4; 61₄) для вимірної $g=\|\vec f\|\ge0$ — *[[#^thm-44|теорема 44]]*. Належність без оцінки: $g^r\le g^p+g^q$.
> 2. **Барицентр:** $\frac1q\le\frac1r\le\frac1p$, тож $\frac1r=\frac\alpha p+\frac\beta q$ з $\alpha,\beta\ge0$, $\alpha+\beta=1$.
> 3. **Розщеплення:** $g=g^\alpha g^\beta$; $g^\alpha\in\mathscr L^{p/\alpha}$, $N_{p/\alpha}(g^\alpha)=N_p(g)^\alpha$; $g^\beta\in\mathscr L^{q/\beta}$, $N_{q/\beta}(g^\beta)=N_q(g)^\beta$.
> 4. **Гельдер** з показниками $p/\alpha$, $q/\beta$: $\frac\alpha p+\frac\beta q=\frac1r$ — *[[#^thm-46|(IV, 4; 54)]]* ⇒ (IV, 4; 61₄).
> 5. **Лог-опуклість:** при $\xi=\frac1r=\alpha\xi_p+\beta\xi_q$ логарифм (IV, 4; 61₄) дає $\ln N_{1/\xi}\le\alpha\ln N_{1/\xi_p}+\beta\ln N_{1/\xi_q}$ — означення опуклості. ∎

^proof-46-4

> [!verify] с. 567–572: теорема 46, наслідки 1–4, зауваження
> Звірте: (IV, 4; 54) і умову $r\ge1$; зауваження 1°–2° після теореми 46; (IV, 4; 55)–(IV, 4; 60) і запис $p'$ (див. [[#^verify-p568-conjugate|окремий блок]]); (IV, 4; 61) і умову строгої нерівності; наслідок 3 і (IV, 4; 61₂) з виноскою; зауваження 1°–3°, (IV, 4; 61₂)–(IV, 4; 61₃), рис. 16; наслідок 4, $\alpha$, $\beta$ і (IV, 4; 61₄); твердження про інтервал і опуклість $\ln N_{1/\xi}$ (посилання на с. 204).

^verify-p567-holder

## Розбір (частина 4, с. 572–578)

### Простори $L^p$ і теорема Фішера — Ріса (с. 572–574)

Напівнорма $N_p$ заважає: у напівнормованому просторі границя неєдина, і теореми про нормовані простори (гл. II) напряму не застосовні. Вихід стандартний — фактор-простір за ядром напівнорми.

> [!def] Простори $L^p(X,\mu;\vec F)$ · с. 572–573 · *$L^p$ as a quotient; Lebesgue-equivalent functions*
> Функції $\vec f$ з $N_p(\vec f)=0$ — це функції, рівні нулю м. в.; вони утворюють векторний підпростір $\mathscr L^p(\vec F)$. Фактор-простір за ним — **простір $L^p(X,\mu;\vec F)$**. Його елемент — не функція, а клас попарно м. в. рівних функцій (**$\mu$-еквівалентних у сенсі Лебега**). Елемент $\vec f^\bullet$ — це множина функцій з однією й тією самою напівнормою $N_p(\vec f)$; її називають нормою $\vec f^\bullet$:
> $$N_p(\vec f^\bullet)=N_p(\vec f),\quad\vec f\in\vec f^\bullet.$$
> Це справжня норма: нерівності (IV, 4; 50) успадковуються, а $N_p(\vec f^\bullet)=0$ ⇒ клас складається з функцій, рівних нулю м. в., тобто це нуль $L^p$.
>
> *Спирається на:* [[#^thm-41-42|теорема 42]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]] · [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space|фактормножина]]

^def-lp-quotient

> [!thm] Теорема 47 (Фішер — Рісс) · с. 573 · *Riesz–Fischer: $L^p$ is complete*
> Якщо $\vec F$ — банахів простір, то нормований простір $L^p(X,\mu;\vec F)$ — банахів, тобто повний.
>
> *Спирається на:* [[an.02.14 Series in normed spaces#^thm-completeness-series|теорема 56 гл. II]] · [[#^thm-43|теорема 43]]

^thm-47

> [!proof]- Доведення (с. 573)
> 1. **Критерій повноти:** нормований простір повний ⇔ кожен абсолютно збіжний ряд у ньому збігається — *[[an.02.14 Series in normed spaces#^thm-completeness-series|теорема 56 гл. II]]*.
> 2. **Представники:** нехай $\sum N_p(\vec u_n^\bullet)<\infty$. Вибираємо $\vec u_n\in\vec u_n^\bullet$; тоді $\sum N_p(\vec u_n)<\infty$ — *норма класу = напівнорма будь-якого представника*.
> 3. **Сума:** за [[#^thm-43|теоремою 43]] ряд $\sum\vec u_n$ збігається м. в. до $\vec S\in\mathscr L^p(\vec F)$, і $N_p(\vec S-\vec S_m)\to0$.
> 4. **Границя в $L^p$:** $N_p(\vec S^\bullet-\vec S_m^\bullet)=N_p(\vec S-\vec S_m)\to0$, тобто $\sum\vec u_n^\bullet=\vec S^\bullet$ в $L^p$. ∎

^proof-47

Уся важка робота зроблена раніше: теорема 43 — це вже «повнота з точністю до м. в.». Фактор-простір лише прибирає неєдиність границі. Звідси одна з причин, чому інтеграл Лебега витіснив Рімана: простори функцій, інтегровних за Ріманом, не повні. У них послідовності Коші не мають границь, як раціональні числа без дійсних.

![[an.04.04-fischer-riesz.svg]]

> [!thm] Теореми 48–49 · с. 573–574 · *The integral is a norm-one functional; density*
> **48.** Для $\vec f^\bullet\in L^1(\vec F)$ покладемо $\int\vec f^\bullet=\int\vec f$ для будь-якого $\vec f\in\vec f^\bullet$. Це неперервне лінійне відображення $L^1(X,\mu;\vec F)\to\vec F$ з нормою $1$, і
> $$\Bigl\|\int\vec f^\bullet\Bigr\|\le N_1(\vec f^\bullet).\qquad(IV, 4; 62)$$
> **49.** У $L^p(\vec F)$ щільні класи етажних функцій з компактним носієм, а також класи неперервних розкладних функцій з компактним носієм.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]] · [[#^def-lp|означення $\mathscr L^p$]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]

^thm-48-49

> [!proof]- Доведення (с. 573–574)
> **48.** Інтеграл не залежить від представника — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|функції, рівні м. в., мають рівні інтеграли]]*. Лінійність очевидна, оцінка (IV, 4; 62) — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29|теорема 29]]*. Отже, норма $\le1$.
>
> **49.** Для $\vec f\in\mathscr L^p$ апроксимуюча послідовність етажних $\vec f_n$ з компактним носієм — з означення, і $\vec f_n^\bullet\to\vec f^\bullet$ в $L^p$ — *[[#^def-lp|означення $\mathscr L^p$]]*. Для неперервних — примітка 2 на с. 563 (як [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32|теорема 32]]). ∎

^proof-48-49

> [!gap] «Норма в точності 1 доводиться складніше»
> Шварц приймає рівність $\|\int\|=1$ без доведення і зауважує, що для скалярного поля вона очевидна: для $f\ge0$ $\int f=N_1(f)$. Насправді і векторний випадок не складніший, якщо $\mu\ne0$. Візьмемо компакт $K$ з $0<\mu(K)<\infty$ і $\vec f=\vec v\varphi_K$, $\vec v\ne0$. Тоді $\|\int\vec f\|=\mu(K)\|\vec v\|=N_1(\vec f)$, тож супремум відношення досягає 1. Загальніше: $\|\int\vec f\|=N_1(\vec f)$ ⇔ $\vec f$ м. в. має сталий напрям (для строго нормованого $\vec F$). Якщо $\mu=0$, то $L^1=0$, і норма відображення — нуль (вправа 12).

^gap-thm48-norm

> [!example] Зауваження · с. 574 · *$C[0,1]$ with $N_p$ is not complete*
> Кожен скінченновимірний нормований простір повний, але для нескінченновимірних це хибно. $L^p([0,1],dx)$ повний, а його підпростір класів неперервних функцій щільний (теорема 49). Тому він не замкнений, отже не повний ([[an.02.11 Complete metric spaces#^cor-dense-incomplete|наслідок 1 теореми 42 гл. II]]). Звідси $\mathcal C([0,1])$ з нормою $N_p$ теж не повний.
>
> *Спирається на:* [[#^thm-47|теорема 47]] · [[#^thm-48-49|теорема 49]]

^rem-c-not-complete

Явна послідовність — «сходинки» $f_n$, що лінійно піднімаються від 0 до 1 на відрізку довжини $\frac1n$ біля $\frac12$. Вони збігаються в $L^p$ до розривної $\chi_{[1/2,1]}$: $N_p(f_n-\chi)=\frac12(n(p+1))^{-1/p}\to0$. Отже, це послідовність Коші в $(\mathcal C[0,1],N_p)$, яка не має там границі.

![[an.04.04-c-not-complete.svg]]

### Простори $\mathscr L^\infty$ і $L^\infty$ (с. 574–576)

> [!def] Істотний супремум · с. 574–575 · *Essentially bounded; essential supremum*
> Дійсна $\mu$-вимірна $f\ge0$ **істотно обмежена**, якщо $f\le M$ м. в. для деякого $M$. Інфімум таких $M$ — **істотна верхня грань** $N_\infty(f)$; вона характеризується двома властивостями:
> 1°) для кожного $\varepsilon>0$ множина $\{x:f(x)>N_\infty(f)-\varepsilon\}$ має міру $>0$;
> 2°) $f(x)>N_\infty(f)$ лише на множині міри нуль.
>
> Якщо $f$ не істотно обмежена, $N_\infty(f)=+\infty$. Маємо $N_\infty(f+g)\le N_\infty(f)+N_\infty(g)$, $N_\infty(kf)=kN_\infty(f)$ ($k\ge0$).
>
> $\mathscr L^\infty(X,\mu;\vec F)$ — вимірні $\vec f$ з істотно обмеженою $\|\vec f\|$, з напівнормою $N_\infty(\vec f)=N_\infty(\|\vec f\|)$. $L^\infty(X,\mu;\vec F)$ — фактор-простір за функціями, рівними нулю м. в., з нормою $N_\infty(\vec f^\bullet)=N_\infty(\vec f)$. Теореми 40–47 зберігаються, якщо деякі показники дорівнюють $+\infty$. Теорема 44 зникає, бо входить в означення.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable|вимірність]] · [[#^def-lp-quotient|$L^p$]]

^def-linf

> [!proof]- Чому 1°–2° і нерівність трикутника
> 1. **2°:** $\{f>N_\infty\}=\bigcup_k\{f>N_\infty+\frac1k\}$ — зліченне об'єднання нуль-множин — *$N_\infty+\frac1k$ — одна з допустимих $M$ (інфімум), і нуль-множини замкнені щодо зліченних об'єднань*.
> 2. **1°:** якби $\{f>N_\infty-\varepsilon\}$ мала міру нуль, то $M=N_\infty-\varepsilon$ було б допустимим — *суперечність з інфімумом*.
> 3. **Трикутник:** $f\le N_\infty(f)$ і $g\le N_\infty(g)$ поза двома нуль-множинами ⇒ $f+g\le N_\infty(f)+N_\infty(g)$ м. в. — *об'єднання нуль-множин — нуль-множина*. ∎

^proof-linf

![[an.04.04-ess-sup.svg]]

> [!thm] Збіжність в $\mathscr L^\infty$ · с. 575 · *$\mathscr L^\infty$-convergence is uniform convergence off a null set*
> Якщо $N_\infty(\vec f-\vec f_n)\to0$, то $\vec f_n\to\vec f$ м. в., без переходу до підпослідовності. Більше того, поза деякою нуль-множиною збіжність рівномірна.
>
> *Спирається на:* [[#^def-linf|означення $N_\infty$]] · [[#^thm-43|наслідок теореми 43]]

^thm-linf-uniform

> [!proof]- Доведення (с. 575)
> 1. **Погані множини:** $B_n=\{x:\|\vec f(x)-\vec f_n(x)\|>N_\infty(\vec f-\vec f_n)\}$ — нуль-множини — *властивість 2°*.
> 2. **Об'єднання:** $B=\bigcup B_n$ — нуль-множина, $A=\complement B$.
> 3. **Рівномірність на $A$:** $\sup_{x\in A}\|\vec f(x)-\vec f_n(x)\|\le N_\infty(\vec f-\vec f_n)\to0$. ∎

^proof-linf-uniform

У тексті на с. 575 стоїть «$=N_p(\vec f-\vec f_n)$» замість $N_\infty$ — очевидна описка, бо мова про $\mathscr L^\infty$ (див. блок звірки). Рівність $\sup_A=N_\infty$ теж правильна, але для доведення досить нерівності.

> [!example] Теорема 49 не переноситься на $L^\infty$ · с. 575–576
> $X=\mathbb R$, $\mu=dx$. Для неперервної $\vec g$ маємо $N_\infty(\vec g)=\|\vec g\|_\infty$ (звичайний супремум). Множина $\{\|\vec g(x)\|>N_\infty(\vec g)\}$ відкрита і має міру нуль, отже порожня. Якщо $\vec f\in\mathscr L^\infty$ — $N_\infty$-границя неперервних $\vec f_n$, то $\vec f_n$ — послідовність Коші в $(\vec F^{\mathbb R})_{cb}$. Вона рівномірно збігається до неперервної обмеженої $\vec g$, і $\vec f=\vec g$ м. в. Отже, $N_\infty$-границі неперервних функцій — лише функції, м. в. рівні неперервним. Характеристична функція $[a,b]$ такою не є.
>
> *Спирається на:* [[#^thm-linf-uniform|збіжність у $\mathscr L^\infty$]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach|повнота $(\vec F^X)_{cb}$]]

^ex-linf-not-dense

### Теорема 50: $N_p$ як функція від $p$ (с. 576–578)

> [!thm] Теорема 50 · с. 576 · *Continuity of $p\mapsto N_p(f)$ on $[1,\infty]$*
> Нехай $\vec f$ — вимірна функція на $X$ зі значеннями в $\vec F$. Множина $p\in[1,+\infty]$, для яких $\vec f\in\mathscr L^p(\vec F)$, — інтервал $|p_1,p_2|$ (відкритий, напіввідкритий або замкнений). Функція $p\mapsto N_p(\vec f)$ неперервна на $[p_1,p_2]$ зі значеннями в $[0,+\infty]\subset\overline{\mathbb R}$. Якщо $\|\mu\|=1$, вона зростає, і навіть строго, крім випадку, коли $\|\vec f\|$ м. в. дорівнює сталій $c$ (тоді вона стала й дорівнює $c$). Функція $\xi\mapsto\ln N_{1/\xi}(\vec f)$ опукла на $|1/p_2,1/p_1|$.
>
> *Спирається на:* [[#^cor-46-4|наслідок 4 теореми 46]] · [[#^thm-35|теорема 35]] · [[#^thm-34|теорема 34]] · [[#^cor-46-3|наслідок 3]]

^thm-50

> [!proof]- Доведення (с. 576–578)
> Інтервал — з [[#^cor-46-4|наслідку 4]], перенесеного на нескінченні показники. Неперервність досить довести для дійсної $f\ge0$.
> 1. **Внутрішня $p_0$:** беремо $p_1<p_1'<p_0<p_2'<p_2$. При $p\to p_0$ $f^p\to f^{p_0}$ поточково, і $f^p\le f^{p_1'}+f^{p_2'}$ для $p\in[p_1',p_2']$ — *окремо для $f\le1$ і $f\ge1$, примітка на с. 571*. Мажоранта інтегровна, тож $\int f^p\to\int f^{p_0}$ — *[[#^thm-35|теорема Лебега 35]]*. Отже, $N_p(f)\to N_{p_0}(f)$.
> 2. **$p_0=p_1\in$ інтервалу:** те саме на $[p_1,p_2']$.
> 3. **$p_1\notin$ інтервалу** ($N_{p_1}(f)=+\infty$): для $A>0$ є $M\ge1$ і компакт $K$ з $\int(f_{M,K})^{p_1}\ge2A$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|$\int^*$ — супремум зрізок]]*. При $p\downarrow p_1$ функції $(f_{M,K})^p\to(f_{M,K})^{p_1}$ з носієм у $K$ і обмежені $M^{p_2'}$. Тому $\int(f_{M,K})^p\to\int(f_{M,K})^{p_1}$ — *[[#^thm-34|часткова теорема Лебега 34]]*. Отже, $\int f^p\ge A$ при $p\le p_1+\eta$.
> 4. **$p_2=+\infty$, нижня оцінка:** $M=N_\infty(f)$; для $M'<M_1'<M$ є $Y$ міри $>0$ з $f\ge M_1'$ на $Y$ — *властивість 1°*. Тоді $N_p(f)\ge M_1'\mu(Y)^{1/p}\to M_1'$, тож $N_p(f)\ge M'$ для великих $p$.
> 5. **Верхня оцінка при $M<\infty$:** у (IV, 4; 61₄) з показниками $p_1,\infty,p$ маємо $\alpha=p_1/p\to0$, $\beta=1-p_1/p\to1$. Права частина $\to N_{p_1}(f)^0N_\infty(f)^1=M$, тож $N_p(f)\le M''$ для кожного $M''>M$ і великих $p$ — *[[#^cor-46-4|наслідок 4]]*.
> 6. **Монотонність при $\|\mu\|=1$:** $N_r\le N_p$ при $r\le p$ — *[[#^cor-46-3|(IV, 4; 61₂)]] з $\|\mu\|=1$*. Строгу монотонність Шварц приймає без доведення. ∎

^proof-50

> [!gap] Дрібні пропуски в доведенні теореми 50
> - Крок 3 дає $\int f^p\ge A$, а потрібно $N_p(f)\to\infty$. Доповнення: при $A\ge1$ і $p\le p_2'$ маємо $N_p(f)=(\int f^p)^{1/p}\ge A^{1/p_2'}$, і це $\to\infty$ разом з $A$.
> - Крок 5 використовує $N_{p_1}(f)<\infty$, тобто $p_1\in$ інтервалу. Якщо ні, замість $p_1$ слід узяти будь-яке $p_1'$ всередині інтервалу.
> - У кроці 4 при $\mu(Y)=\infty$ маємо $N_p(f)=\infty\ge M'$, тож міркування не ламається.
> - Строга монотонність (с. 578, без доведення). Якщо $N_r(f)=N_p(f)$ при $r<p$, $\|\mu\|=1$, то в нерівності Гельдера $\int f^r\cdot1\le(\int f^p)^{r/p}$ досягається рівність. Рівність у Гельдері означає пропорційність $f^p$ і $1^{p/(p-r)}$, тобто $f=c$ м. в.

^gap-thm50

![[an.04.04-thm50.svg]]

> [!verify] с. 572–578: $L^p$, теореми 47–50, $\mathscr L^\infty$
> Звірте: означення $L^p(X,\mu;\vec F)$, «μ-эквивалентными в смысле Лебега»; теорему 47 і посилання на теорему 56 гл. II; теорему 48, (IV, 4; 62) і фразу «норма в точности равна 1… примем без доказательства»; теорему 49 і примітку 2 на с. 563; зауваження про неповноту (наслідок 1 теореми 42 гл. II, $(\mathbb C^{[0,1]})_{cb}$ з нормою $N_p$); означення істотного супремуму, властивості 1°–2°; $\mathscr L^\infty$, $L^\infty$; рядок на с. 575 «$\sup_{x\in A}\|\vec f(x)-\vec f_n(x)\|=N_p(\vec f-\vec f_n)$» (у тексті $N_p$ замість $N_\infty$ — описка?); приклад з неперервними функціями (с. 575–576, посилання на наслідок 2 теореми 65 гл. II); теорему 50 і доведення (с. 576–578), зокрема $\alpha=(1/p)/(1/p_1)$, $\beta=(1/p_1-1/p)/(1/p_1)$; посилання «(IV, 4; 61)» на с. 578 (мабуть, (IV, 4; 61₂)).

^verify-p572-linf

## Розбір (частина 5, с. 578–590)

### Продовження без додатності: простір $\Gamma(X)$ і $L$-неперервність (с. 578–580)

Досі продовження Лебега будувалося лише для мір $\mu\ge0$: верхній інтеграл $\int^*$ — це супремум/інфімум, і без додатності він не має сенсу. Але для дійсної чи комплексної міри теж хочеться інтегрувати борелівські функції, наприклад обчислювати $\mu(A)$. Шварц обирає найекономніший шлях. Він не будує нову теорію, а характеризує продовження Лебега кількома властивостями, які мають сенс і без додатності, і доводить, що вони визначають продовження однозначно.

> [!def] Простір $\Gamma(X)$, $L$-збіжність, $L$-неперервні відображення · с. 578–579 · *Borel extension; L-continuity*
> $\Gamma(X)$ — комплексні борелівські обмежені функції з компактним носієм; $\mathscr C(X)\subset\Gamma(X)$. Послідовність $f_n$ **$L$-збігається** до $f$, якщо $f_n\to f$ поточково, $|f_n|\le M$ і всі носії лежать в одному компакті $K$. (Це не збіжність у жодній топології.)
>
> Лінійне відображення $\vec\mu:\Gamma(X)\to\vec E$ ($\vec E$ — банахів) **$L$-неперервне**, якщо:
> 1°) воно лінійне;
> 2°) $f_n\xrightarrow{L}f$ ⇒ $\vec\mu(f_n)\to\vec\mu(f)$;
> 3°) для кожної відкритої $\mathcal O$ з компактним замиканням і $\varepsilon>0$ є компакт $K\subset\mathcal O$ такий, що для кожної $\varphi\in\mathscr C(X)$, $0\le\varphi\le1$, рівної 1 в околі $K$ і з носієм в $\mathcal O$, маємо $\|\vec\mu(\chi_{\mathcal O})-\vec\mu(\varphi)\|\le\varepsilon$.
>
> Якщо $\vec E=\mathbb C$ і 4°) $f\ge0$ ⇒ $\mu(f)\ge0$, форма **додатна**. Продовження Лебега міри $\mu\ge0$ — додатна $L$-неперервна форма на $\Gamma(X)$. Позначення: $\vec\mu(A)=\vec\mu(\chi_A)$ для борелівської $A$ з компактним замиканням.
>
> *Спирається на:* [[#^thm-34|часткова теорема Лебега 34]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn|борелівські функції]]

^def-l-continuous

Чому продовження Лебега $\mu\ge0$ задовольняє 1°–4°: 2° — це часткова теорема Лебега 34 (мажоранта $M\chi_K$), 4° очевидна. 3° випливає з $\mu(\mathcal O)=\sup_{K\subset\mathcal O}\mu(K)$ ([[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact|зауваження 1 після теореми 19]]): для $\varphi$ між $\chi_K$ і $\chi_{\mathcal O}$ маємо $0\le\int\chi_{\mathcal O}-\int\varphi\le\mu(\mathcal O\setminus K)$.

![[an.04.04-l-convergence.svg]]

Умова 3° рівносильна симетричній умові $3_2°$: для компакта $K$ і $\varepsilon>0$ є відкрита $\mathcal O\supset K$ така, що $\|\vec\mu(\chi_K)-\vec\mu(\varphi)\|\le\varepsilon$ для таких самих $\varphi$. Доведення — заміна $\mathcal O\leftrightarrow K$: беремо відкриту $\mathcal U\supset K$ з компактним замиканням, за 3° для $\mathcal U\setminus K$ знаходимо компакт $H$, і $\mathcal O=\mathcal U\setminus H$. На метризовному $X$ умова 3° випливає з 2°: компакти $K_n=\{x\in\mathcal O:d(x,\complement\mathcal O)\ge1/n\}$ годяться для великих $n$. Інакше функції $\varphi_n$ з порушенням $L$-збігалися б до $\chi_{\mathcal O}$, що суперечить 2°. Для неметризовного $X$ 3° — границя незліченної сім'ї, і з 2° (лише послідовності) вона не випливає. Шварц підкреслює, що 3° введено не для ускладнення, а для теореми єдиності $50_2$.

> [!thm] Теорема $50_2$ (єдиність) · с. 580 · *An L-continuous map vanishing on $\mathscr C(X)$ vanishes*
> $\vec E$ — банахів. Кожне лінійне $L$-неперервне відображення $\Gamma(X)\to\vec E$, рівне нулю на $\mathscr C(X)$, тотожно дорівнює нулю.
>
> *Спирається на:* [[#^lemma-mc-1|лема 1]] · [[#^lemma-2-3|леми 2–3]] · [[#^def-l-continuous|умова 3°]]

^thm-50-2

> [!thm] Лема 1 (монотонний клас) · с. 580 · *Monotone class lemma (Dynkin's π-λ in disguise)*
> $\mathcal U$ — топологічний простір, $\mathscr F$ — сім'я його частин з властивостями:
> 1°) $A,B\in\mathscr F$, $B\subset A$ ⇒ $A-B\in\mathscr F$;
> 2°) об'єднання зростаючої послідовності з $\mathscr F$ лежить у $\mathscr F$;
> 3°) перетин спадної послідовності з $\mathscr F$ лежить у $\mathscr F$.
>
> Якщо $\mathscr F$ — найменша сім'я з 1°–3°, що містить усі відкриті частини $\mathcal U$, то $\mathscr F$ — σ-алгебра борелівських частин $\mathcal U$.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma|σ-алгебра]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel|борелівська σ-алгебра]]

^lemma-mc-1

> [!proof]- Доведення (с. 580–581)
> 1. **Що бракує:** досить довести, що $A,B\in\mathscr F$ ⇒ $A\cap B\in\mathscr F$. Тоді: доповнення $\mathcal U-A\in\mathscr F$ — *1°, $\mathcal U$ відкрита*; скінченні перетини, а з 3° — зліченні; з доповненнями — зліченні об'єднання. Отже, $\mathscr F$ — σ-алгебра.
> 2. **Перетин з відкритою:** для відкритої $\mathcal O$ сім'я $\mathscr F_{\mathcal O}=\{A:A\cap\mathcal O\in\mathscr F\}$ має 1°–3° — *$(A-B)\cap\mathcal O=(A\cap\mathcal O)-(B\cap\mathcal O)$, монотонні границі комутують з $\cap\mathcal O$* — і містить відкриті — *перетин двох відкритих відкритий*. За мінімальністю $\mathscr F_{\mathcal O}\supset\mathscr F$.
> 3. **Перетин з довільною $A\in\mathscr F$:** $\mathscr F_A=\{B:A\cap B\in\mathscr F\}$ має 1°–3° і за кроком 2 містить усі відкриті, отже $\mathscr F_A\supset\mathscr F$.
> 4. **Висновок:** $\mathscr F$ — σ-алгебра, що містить відкриті, отже $\supset$ борелівської. Борелівська σ-алгебра сама має 1°–3° і містить відкриті, тож за мінімальністю $\mathscr F$ збігається з нею. ∎

^proof-mc-1

![[an.04.04-monotone-class.svg]]

Сьогодні це — *теорема Динкіна про π-λ-системи* (*Dynkin's π-λ theorem*). Сім'я, стійка відносно $\cap$ (π-система), породжує ту саму σ-алгебру, що й λ-систему (стійку відносно різниці вкладених і зростаючих об'єднань). Відкриті множини — π-система. Рисунок показує, що без стійкості відносно $\cap$ замикання може бути набагато меншим за σ-алгебру.

> [!thm] Леми 2–3 · с. 582 · *Borel sets of a subspace; vanishing on indicators*
> **Лема 2.** $\mathcal U\subset X$. Кожна частина $\mathcal U$, борелівська в $X$, борелівська в $\mathcal U$. Навпаки, якщо $\mathcal U$ борелівська в $X$, то кожна борелівська в $\mathcal U$ множина борелівська в $X$.
>
> **Лема 3.** Лінійне $L$-неперервне $\vec\mu:\Gamma(X)\to\vec E$, рівне нулю на характеристичних функціях (борелівських множин з компактним замиканням), тотожно нульове. Лінійна $L$-неперервна форма, $\ge0$ на характеристичних функціях, $\ge0$ на $\Gamma_+(X)$.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|зауваження після теореми $23_2$]] · [[#^def-l-continuous|умова 2°]]

^lemma-2-3

> [!proof]- Доведення лем 2–3 і теореми $50_2$ (с. 581–582)
> **Лема 2.** Сім'я тих $B\subset X$, для яких $B\cap\mathcal U$ і $B\cap\complement\mathcal U$ борелівські у відповідних підпросторах, — σ-алгебра, що містить відкриті множини $X$. Отже, кожна борелівська в $X$ множина $B$ дає борелівську $B\cap\mathcal U$ в $\mathcal U$. Навпаки, сім'я $C\subset\mathcal U$, борелівських у $X$, — σ-алгебра частин $\mathcal U$, якщо $\mathcal U$ борелівська в $X$: *доповнення $\mathcal U-A=X-\complement\mathcal U-A$*. Вона містить відкриті частини $\mathcal U$ (вони мають вигляд $\mathcal U\cap\mathcal O$). Отже, містить усі борелівські частини $\mathcal U$.
>
> **Лема 3.** $\vec\mu=0$ на борелівських етажних функціях з компактним носієм — *лінійність*. Кожна $f\in\Gamma(X)$ — рівномірна границя обмежених борелівських етажних функцій з носієм у фіксованому компакті (і $\ge0$, якщо $f\ge0$) — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|зауваження після $23_2$]]*. Рівномірна збіжність тут — окремий випадок $L$-збіжності, і 2° дає $\vec\mu(f)=0$ (відповідно $\ge0$).
>
> **Теорема $50_2$.**
> 1. **Відкриті:** $\vec\mu(\chi_{\mathcal O})=0$ для відкритої $\mathcal O$ з компактним замиканням — *умова 3°: $\vec\mu(\chi_{\mathcal O})$ як завгодно близьке до $\vec\mu(\varphi)=0$*.
> 2. **Борелівські в $\mathcal U$:** $\mathfrak M=\{A\subset\mathcal U$ борелівських: $\vec\mu(A)=0\}$ стійка відносно різниці вкладених (лінійність) і монотонних границь (2°, носії в $\overline{\mathcal U}$), і містить відкриті частини $\mathcal U$ — *крок 1*. За [[#^lemma-mc-1|лемою 1]] $\mathfrak M$ — усі борелівські частини $\mathcal U$.
> 3. **Борелівські в $X$:** за лемою 2 (відкрита $\mathcal U$ борелівська) кожна борелівська в $X$ множина з компактним замиканням $\subset\mathcal U$ — борелівська в $\mathcal U$. Отже, $\vec\mu=0$ на всіх характеристичних функціях.
> 4. **Висновок:** лема 3. ∎

^proof-mc-2

> [!thm] Наслідки 1–2 · с. 583
> **1.** Два лінійних $L$-неперервних відображення $\Gamma(X)\to\vec E$, рівні на $\mathscr C(X)$ або на характеристичних функціях, рівні.
>
> **2.** Лінійна $L$-неперервна форма $\mu$ на $\Gamma(X)$, додатна на $\mathscr C_+(X)$ або на характеристичних функціях, додатна на $\Gamma_+(X)$ і є продовженням Лебега деякої міри Радона $\ge0$.
>
> *Спирається на:* [[#^thm-50-2|теорема $50_2$]] · [[#^lemma-2-3|лема 3]]

^cor-50-2

Наслідок 2 доводиться так. Додатність на характеристичних функціях за лемою 3 дає додатність на $\Gamma_+$, отже на $\mathscr C_+$. Звуження на $\mathscr C(X)$ — додатна лінійна форма, отже неперервна на кожному $\mathscr C_K(X)$, тобто міра Радона $\ge0$. Її продовження Лебега і сама форма — два $L$-неперервні відображення, рівні на $\mathscr C(X)$, тож вони рівні за наслідком 1.

### Борелівське продовження векторних мір (с. 583–584)

> [!def] Борелівське продовження · с. 583 · *A vector measure admits a Borel extension*
> Міра Радона $\vec\mu$ зі значеннями в банаховому $\vec E$ **допускає борелівське продовження**, якщо є лінійне $L$-неперервне $\Gamma(X)\to\vec E$, що збігається з $\vec\mu$ на $\mathscr C(X)$. За теоремою $50_2$ воно єдине.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-vector-measure|векторна міра]] · [[#^thm-50-2|теорема $50_2$]]

^def-borel-ext

Продовження існує не завжди, і необхідна умова очевидна: $\varphi_n\in\mathscr C(X)$, $\varphi_n\xrightarrow{L}0$ ⇒ $\vec\mu(\varphi_n)\to0$ в $\vec E$. «Тотожна міра» з с. 489 ($X$ компактний, $\vec E=\mathscr C(X)$, $\vec\mu(\varphi)=\varphi$) її порушує: $L$-збіжність не тягне рівномірної. Приклад — шапочки на $[0,1]$: $\varphi_n(0)=0$, $\varphi_n(\frac1{2n})=1$, $\varphi_n=0$ при $x\ge\frac1n$, афінні між вузлами. Вони $L$-збігаються до 0, а $\|\vec\mu(\varphi_n)\|=\|\varphi_n\|_\infty=1$ (лівий рисунок вище). Тотожна міра не має абсолютної мажоранти, і саме тому продовження ламається.

> [!thm] Теорема $50_3$ · с. 584 · *Measures admitting a Borel extension form a vector space*
> Множина $\mathscr M(X;\vec E)$ мір Радона зі значеннями в банаховому $\vec E$, що допускають борелівське продовження, — векторний простір, і $(\vec\mu,f)\mapsto\int f\,d\vec\mu$ — білінійне відображення $\mathscr M(X;\vec E)\times\Gamma(X)\to\vec E$. Якщо $\vec E$ скінченновимірний, кожна міра допускає борелівське продовження.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|теорема 18]] · [[#^def-borel-ext|борелівське продовження]]

^thm-50-3

> [!proof]- Доведення (с. 584)
> 1. **Векторний простір:** $\int f\,d(\vec\mu+\vec\nu)=\int f\,d\vec\mu+\int f\,d\vec\nu$, $\int f\,d(k\vec\mu)=k\int f\,d\vec\mu$ — *ці формули визначають $L$-неперервні відображення, що збігаються з $\vec\mu+\vec\nu$ і $k\vec\mu$ на $\mathscr C(X)$*. Білінійність — з тих самих формул.
> 2. **Скалярні міри:** $\mathscr M(X;\mathbb C)$ містить міри $\ge0$ (продовження Лебега), отже дійсні — *різниці $\mu^+-\mu^-$, [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|теорема 18]]* — і комплексні $\mu_1+i\mu_2$.
> 3. **Скалярна міра на вектор:** для $\vec e\in\vec E$ міра $\mu\vec e$, $(\mu\vec e)(\varphi)=\vec e\,\mu(\varphi)$, має продовження $\int f\,d(\mu\vec e)=\vec e\int f\,d\mu$.
> 4. **Скінченна вимірність:** у базисі $\vec e_1,\dots,\vec e_n$ $\vec\mu=\sum\mu_i\vec e_i$ зі скалярними $\mu_i$ — *координати неперервні*. Отже, $\vec\mu$ продовжувана. ∎

^proof-50-3

### Ган і Жордан для борелівських множин (с. 584–590)

> [!thm] Теорема $50_4$ · с. 584–585 · *Formulas of Theorem 18 survive the Borel extension*
> Нехай $\mu$ — дійсна міра. Формули теореми 18 зберігаються для борелівських продовжень:
> $$\int f\,d\mu^+=\sup_{\substack{g\in\Gamma(X)\\0\le g\le f}}\int g\,d\mu,\qquad\int f\,d|\mu|=\sup_{\substack{g\in\Gamma(X)\\|g|\le f}}\int g\,d\mu\qquad(f\in\Gamma(X),\ f\ge0).\qquad(IV, 4; 63)$$
> Для кожної борелівської $A$ з компактним замиканням
> $$\mu^+(A)=\sup_{B\subset A}\mu(B),\qquad\mu^-(A)=\sup_{B\subset A}(-\mu(B)).\qquad(IV, 4; 64)$$
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|теорема 18, формула (IV, 2; 41)]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact|регулярність $|\mu|$]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2|рівномірне наближення етажними]]

^thm-50-4

> [!proof]- Доведення (с. 585–586)
> Ліві частини $\ge$ правих — *$g\le f$ ⇒ $\int g\,d\mu\le\int g\,d\mu^+\le\int f\,d\mu^+$*. Доводимо $\le$ для першої формули (63).
> 1. **Відкрита $\mathcal O$, $f=\chi_{\mathcal O}$:** беремо $\varphi\in\mathscr C$, $0\le\varphi\le1$, з носієм в $\mathcal O$ і $\mu^+(\varphi)\ge\mu^+(\mathcal O)-\frac\varepsilon2$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open|$\mu^+(\mathcal O)=\sup\mu^+(\varphi)$]]*. Далі $\psi\in\mathscr C$, $0\le\psi\le\varphi$, з $\mu(\psi)\ge\mu^+(\varphi)-\frac\varepsilon2$ — *(IV, 2; 41)*. Отже, $\mu(\psi)\ge\mu^+(\mathcal O)-\varepsilon$, і тут $g$ навіть неперервна.
> 2. **Борелівська $A$:** відкрита $\mathcal O\supset A$ з $|\mu|(\mathcal O-A)\le\frac\varepsilon2$ — *регулярність $|\mu|$*; $\psi$ — з кроку 1 для $\mathcal O$; $g=\psi\chi_A$ (розривна!), $0\le g\le\chi_A$. Тоді $\int\psi\chi_A\,d\mu=\mu(\psi)-\int\psi\chi_{\mathcal O-A}\,d\mu\ge\mu(\psi)-|\mu|(\mathcal O-A)\ge\mu^+(A)-\varepsilon$.
> 3. **Етажні $f\ge0$:** лінійні комбінації з невід'ємними коефіцієнтами.
> 4. **Довільна $f\in\Gamma(X)$, $f\ge0$:** $M=\sup f$, $K$ — носій. Беремо етажну $h$, $|f-h|\le\delta=\varepsilon/(4\mu^+(K))$, і $k=(h-\delta)^+$. Тоді $0\le k\le f$, $f-k\le2\delta$, тож $\int k\,d\mu^+\ge\int f\,d\mu^+-\frac\varepsilon2$. За кроком 3 є $g$, $0\le g\le k\le f$, з $\int g\,d\mu\ge\int k\,d\mu^+-\frac\varepsilon2$.
> 5. **Друга формула (63)** — так само.
> 6. **(64):** $\delta,\eta>0$ (виберемо пізніше). За (63) є $g\in\Gamma$, $0\le g\le\chi_A$, з $\mu^+(A)\ge\int g\,d\mu\ge\mu^+(A)-\delta$. Звідси $\int g\,d\mu^+\ge\mu^+(A)-\delta$ і $\int g\,d\mu^-=\int g\,d\mu^+-\int g\,d\mu\le\delta$.
> 7. **Множина $B=\{g\ge\eta\}$:** $\eta\chi_B\le g$ ⇒ $\mu^-(B)\le\delta/\eta$. Функція $k$ ($1$ на $B$, $\eta$ на $A-B$, $0$ поза $A$) мажорує $g$, тож $\mu^+(B)+\eta\mu^+(A-B)=\int k\,d\mu^+\ge\mu^+(A)-\delta$. Отже, $\mu^+(B)\ge\mu^+(A)-\delta-\eta\mu^+(A)$.
> 8. **Підсумок:** $\mu(B)=\mu^+(B)-\mu^-(B)\ge\mu^+(A)-\bigl(\delta+\eta\mu^+(A)+\delta/\eta\bigr)$. Вибір $\eta=\varepsilon/(2\mu^+(A))$, потім $\delta=\varepsilon/[2(1+1/\eta)]$ дає дужку $=\varepsilon$ — *тест `test_thm50_4_choice_of_eta_delta`*. ∎

^proof-50-4

> [!gap] Дрібниці в доведенні $50_4$
> - Вибір $\eta=\varepsilon/(2\mu^+(A))$ потребує $\mu^+(A)>0$. Якщо $\mu^+(A)=0$, (64) тривіальна: $B=\varnothing$.
> - У кроці 4 те саме: $\delta=\varepsilon/(4\mu^+(K))$ при $\mu^+(K)=0$ замінюємо будь-яким $\delta>0$.
> - Виноска на с. 585: для н. н. знизу $f$ можна обмежитися неперервними $g$, а для довільної — ні, навіть при $\mu\ge0$ (див. [[#^gap-39-2|зауваження після теореми $39_2$]]).

^gap-50-4

> [!def] Вполне додатна міра · с. 586–587 · *Completely positive / negative / null on a set*
> Дійсна міра $\mu$ **вполне додатна** (вполне від'ємна, вполне нульова) на $A\subset X$, якщо $\mu(B)\ge0$ ($\le0$, $=0$) для кожної борелівської $B\subset A$ з компактним замиканням. Позначення: $\mu(A)\gg0$ ($\mu(A)\ll0$). Властивості: вполне додатна на $A$ ⇒ на кожній частині $A$; вполне додатна на кожній $A_n$ ⇒ на $\bigcup A_n$ — *розбиття $B=\bigcup B_n$, $B_n=B\cap A_n\cap\complement A_{n-1}\cap\dots$, $\mu(B)=\sum\mu(B_n)\ge0$*. Критерій: $\mu(A)\gg0$ ⇔ внутрішня $\mu^-$-міра $A$ дорівнює нулю.
>
> *Спирається на:* [[#^thm-50-4|(IV, 4; 64)]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner|внутрішня міра]]

^def-completely

> [!thm] Теорема $50_5$ (розклад Гана) · с. 587 · *Hahn decomposition*
> Якщо $\mu$ — дійсна міра на локально компактному, зліченному на нескінченності $X$, то $X$ — об'єднання двох доповняльних борелівських множин $X^+$ і $X^-$ таких, що $\mu$ вполне додатна на $X^+$ і вполне від'ємна на $X^-$.
>
> *Спирається на:* [[#^thm-50-4|теорема $50_4$]] · [[#^def-completely|вполне додатна]]

^thm-50-5

> [!proof]- Доведення (с. 587–588)
> 1. **Компакт $K$:** $\mu^+(K)=\sup_{A\subset K}\mu(A)$ — *[[#^thm-50-4|(IV, 4; 64)]]*. Беремо борелівські $A_n\subset K$ з $\mu(A_n)\ge\mu^+(K)-2^{-n}$.
> 2. **Оцінки (IV, 4; 65):** $\mu^+(A_n)\ge\mu(A_n)\ge\mu^+(K)-2^{-n}$ і $\mu^-(A_n)=\mu^+(A_n)-\mu(A_n)\le\mu^+(K)-\mu(A_n)\le2^{-n}$.
> 3. **Хвости $B_n=\bigcup_{p\ge n}A_p$:** $\mu^+(B_n)=\mu^+(K)$ — *$B_n\supset A_p$ для всіх $p\ge n$*; $\mu^-(B_n)\le\sum_{p\ge n}2^{-p}=2^{1-n}$ — *зліченна субадитивність*.
> 4. **$K^+=\bigcap B_n$, $K^-=K-K^+$ (IV, 4; 66):** $B_n$ спадають, тож $\mu^+(K^+)=\mu^+(K)$, $\mu^-(K^+)=0$ — *неперервність скінченної міри зверху*. Звідси $\mu^+(K^-)=0$, $\mu^-(K^-)=\mu^-(K)$. Отже, $\mu^-$ має нульову міру на $K^+$, тобто $\mu(K^+)\gg0$; аналогічно $\mu(K^-)\ll0$.
> 5. **Склеювання:** компакти $K_n\uparrow X$ — *зліченність на нескінченності*; $X^+=\bigcup K_n^+$, $X'^-=\bigcup K_n^-$ — *вполне додатна на об'єднанні*.
> 6. **Перетин:** $Y=X^+\cap X'^-$ вполне і додатна, і від'ємна, тобто вполне нульова; $X^-=X'^--Y$. ∎

^proof-50-5

![[an.04.04-hahn.svg]]

![[an.04.04-hahn-construction.svg]]

Розклад не єдиний: $X^+$ і будь-який інший розв'язок $Y^+$ відрізняються на множину, де $\mu$ вполне нульова, тобто $|\mu|$-нульову (зауваження с. 588). Він визначений з точністю до вполне нульових множин, і більшого чекати не можна. Сучасна мова: *Hahn decomposition* $X=P\sqcup N$; $\mu^+=\mu|_P$, $\mu^-=-\mu|_N$ — *Jordan decomposition*.

> [!thm] Наслідок (диз'юнктні міри) · с. 588–589 · *Mutually singular measures*
> Міри $\mu,\nu\ge0$ **диз'юнктні** ($\inf(\mu,\nu)=0$) тоді й лише тоді, коли $X=X_\mu\cup X_\nu$ з $\nu(X_\mu)=0$ і $\mu(X_\nu)=0$. Тоді $X_\mu$, $X_\nu$ можна вибрати борелівськими й доповняльними. Інакше кажучи, $\mu$ і $\nu$ зосереджені на неперетинних множинах. Рівносильно: $\nu$ **$\mu$-сингулярна**, тобто зосереджена на $\mu$-нульовій множині.
>
> *Спирається на:* [[#^thm-50-5|теорема $50_5$]] · [[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus|$\sup(\mu,\nu)+\inf(\mu,\nu)=\mu+\nu$]]

^cor-disjoint

> [!proof]- Доведення (с. 588–589)
> 1. **⇐:** $\lambda\ge0$, $\lambda\le\mu$, $\lambda\le\nu$ ⇒ $\lambda(X_\mu)\le\nu(X_\mu)=0$, $\lambda(X_\nu)\le\mu(X_\nu)=0$, тобто $\lambda=0$. Отже, $\inf(\mu,\nu)=0$.
> 2. **⇒:** $\lambda=\mu-\nu$. З $\inf(\mu,\nu)=0$ маємо $\sup(\mu,\nu)=\mu+\nu$ — *с. 481*. Тоді $\lambda^+=\sup(\mu-\nu,0)=\sup(\mu,\nu)-\nu=\mu$, і так само $\lambda^-=\nu$.
> 3. **Ган для $\lambda$:** $X_\mu=X^+$, $X_\nu=X^-$. На $X^+$ $\lambda^-=\nu$ нульова, на $X^-$ $\lambda^+=\mu$ нульова. ∎

^proof-disjoint

> [!example] Зосередженість і носій · с. 589–590 · *Concentrated on a set vs. support*
> $\mu\ge0$ **зосереджена** на $A$, якщо $\complement A$ має $\mu$-міру нуль. Носій — найменша *замкнена* множина, на якій $\mu$ зосереджена. Без замкненості найменшої множини зазвичай немає: можна викинути будь-яку $\mu$-нульову множину. Так, $dx$ зосереджена на ірраціональних числах. Атомарна міра $\sum c_\nu\delta(a_\nu)$ з раціональними $a_\nu$ і $\sum c_\nu<\infty$ зосереджена на $\mathbb Q$, а її носій — $\mathbb R$. Атомарна міра ($\sum_{a_\nu\in K}c_\nu<\infty$ на компактах, атомів зліченно) і дифузна (кожна точка має міру нуль) завжди диз'юнктні.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-support|носій]] · [[#^cor-disjoint|наслідок]]

^ex-concentrated

![[an.04.04-disjoint.svg]]

> [!verify] с. 578–590: борелівське продовження, теореми $50_2$–$50_5$
> Звірте: означення $\Gamma(X)$ і $L$-збіжності (с. 578), умови 1°–4°, умову 3° і $3_2°$ (с. 579), міркування про метризовний $X$ ($K_n=\{x\in\mathcal O;d(x,\complement\mathcal O)\ge1/n\}$); теорему $50_2$, лему 1 (с. 580), її доведення (с. 580–581); лему 2, лему 3 (с. 582), посилання на «замечание, следующее за теоремой $23_2$»; наслідки 1–2 (с. 583); означення борелівського продовження і приклад тотожної міри (посилання на с. 489, шапочки $\varphi_n$); теорему $50_3$; теорему $50_4$, формули (IV, 4; 63)–(64), доведення (с. 585–586) і посилання «(IV, 4; 41)» (мабуть, (IV, 2; 41)); виноску 1 на с. 585; вибір $\eta=\varepsilon/(2\mu^+(A))$, $\delta=\varepsilon/[2(1+1/\eta)]$; означення «вполне положительна», $\mu(A)\gg0$, $\mu_\bullet^-(A)$; теорему $50_5$, формули (IV, 4; 65)–(66); зауваження про неєдиність; наслідок про диз'юнктні міри, посилання на с. 481; зауваження про зосередженість (с. 589–590), посилання на с. 468.

^verify-p578-borel

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| Єгоров: рівномірна поза $K-K_\delta$ | $\mu(K-K_\delta)\le\delta$, а не $=0$ | $\mathbf 1_{]0,1/n[}$ на $[0,1]$ |
| Єгоров | $K$ компакт (скінченна міра) | $\mathbf 1_{[n,\infty[}$ на $\mathbb R$ |
| Єгоров | збіжність м. в. | «друкарська машинка»: $L^1$-збіжна, ніде не збіжна |
| Лебег: $\int f_n\to\int f$ | інтегровна мажоранта | $n\mathbf 1_{]0,1/n]}$: $\int f_n=1$, $f=0$ |
| Лебег | збіжність м. в. | $f_n=(-1)^n\mathbf 1_{[0,1]}$: $\int f_n=(-1)^n$ |
| монотонна збіжність | зростання | $\mathbf 1_{[n,\infty[}\downarrow0$, $\int=\infty$ |
| наслідок 1 | $f_n$ інтегровні | $-\mathbf 1_{[n,\infty[}\uparrow0$, $\int f_n=-\infty$ |
| $\int\sum u_n=\sum\int u_n$ | $\sum\int\|u_n\|<\infty$ (або $u_n\ge0$) | $\mathbf 1_{[n,n+1[}-\mathbf 1_{[n+1,n+2[}$: $1\ne0$ |
| $f_n\to f$ м. в. | перехід до підпослідовності | «друкарська машинка» |
| теорема 39: інтегровна ⇔ … | вимірність | множина Віталі $V\subset[0,1]$: $\int^*\chi_V\le1$, але $\chi_V$ не інтегровна |
| теорема 39 | $\int^*\|f\|<\infty$ | $f=1$ на $\mathbb R$: вимірна, не інтегровна |
| наслідок 4: середнє в $C$ | $C$ замкнена (у нескінченній вимірності) | $\ell^2$, $C$ — фінітні послідовності, $\mu=\sum2^{-n}\delta_n$, $f(n)=e_n$: середнє $\sum2^{-n}e_n\notin C$ |
| наслідок 4 | $C$ опукла | $C=\{-1,1\}$, $f=\pm1$ порівну: середнє $0\notin C$ |
| теорема 39₂ (неперервні міноранти) | $f$ н. н. знизу | $\chi_{\mathbb R\setminus\mathbb Q}$: $\int^*=\infty$, міноранти — нулі |
| теорема 39₃ (н. н. знизу мажоранти) | н. н. знизу, а не неперервні | $\chi_{\mathbb Q}$: $\int^*=0$, неперервні мажоранти $\ge1$ |
| теорема 39₄ (незліченні сім'ї) | $f_i$ н. н. знизу | $\chi_F$, $F$ скінченні: $\int=0$, $\sup=1$ |
| теорема 39₄ | напрямленість | $\chi_{]0,1[}$ і $\chi_{]1,2[}$: $\int^*\sup=2>1=\sup\int^*$ |
| уся теорія | $X$ зліченне на нескінченності | незліченна сума прямих: $\int^*\chi_A=0\ne\mu^*(A)=\infty$ |
| Мінковський $N_p(f+g)\le N_p(f)+N_p(g)$ | $p\ge1$ | $p=\frac12$, $f=\chi_{[0,1]}$, $g=\chi_{[1,2]}$: $N_{1/2}(f+g)=4>2$ |
| Гельдер, $\mathscr L^p\cdot\mathscr L^q\subset\mathscr L^r$ | $r\ge1$ | $p=q=1$: $f=g=x^{-1/2}$ на $[0,1]$, $fg=1/x\notin\mathscr L^1$ |
| $\mathscr L^p\subset\mathscr L^r$, $r\le p$ | $\|\mu\|<\infty$ | $1/\sqrt{1+x^2}\in\mathscr L^2(\mathbb R)\setminus\mathscr L^1$ |
| $\mathscr L^r\subset\mathscr L^p$, $r\le p$ | — (хибне завжди) | $x^{-1/2}\in\mathscr L^1([0,1])\setminus\mathscr L^2$ |
| $N_p$ еквівалентні на $C[0,1]$ | скінченна вимірність | намети $f_n$: $N_q/N_p\sim n^{1/p-1/q}$ |
| $N_p$ — норма | фактор за «$=0$ м. в.» | $\chi_{\{0\}}\ne0$, $N_p=0$ |
| $N_p$ — норма | перехід до класів $L^p$ | $\chi_{\mathbb Q}\ne0$, $N_p(\chi_{\mathbb Q})=0$ — в $\mathscr L^p$ лише напівнорма |
| повнота (теорема 47) | інтеграл Лебега | $(\mathcal C[0,1],N_p)$: сходинки $f_n\to\chi_{[1/2,1]}$ — Коші без границі |
| щільність неперервних (теорема 49) | $p<\infty$ | $L^\infty$: $N_\infty(\chi_{[a,b]}-g)\ge\frac12$ для неперервних $g$ |
| м. в. збіжність без підпослідовності | $p=\infty$ | $p<\infty$: «друкарська машинка» (задача 5) |
| $N_p$ зростає по $p$ | $\|\mu\|=1$ | лічильна міра на $\mathbb N$: $N_p(n^{-s})=\zeta(sp)^{1/p}$ спадає |
| єдиність продовження ($50_2$) | умова 3° (незліченні границі) | без 3° на неметризовному $X$ значення на $\mathscr C(X)$ можуть не визначати $\vec\mu(\chi_{\mathcal O})$ |
| лема 1 (монотонний клас) | генератори стійкі відносно $\cap$ | $\{X,\{1,2\},\{2,3\}\}$ на 4 точках: замикання — 6 множин із 16 |
| борелівське продовження існує | $\vec E$ скінченновимірний (чи є абсолютна мажоранта) | «тотожна міра» $\mu(\varphi)=\varphi\in\mathscr C([0,1])$ |
| (IV, 4; 64) з неперервними $g$ | $f$ н. н. знизу (відкриті множини) | $f=\chi_A$ для борелівської $A$: потрібні розривні $g=\psi\chi_A$ |
| розклад Гана єдиний | з точністю до вполне нульових множин | $\mu=\delta_0-\delta_1$: точку 2 можна віднести і до $X^+$, і до $X^-$ |

## Застосування

### Machine learning і Scientific ML

> [!ml] Градієнт від сподівання
> Навчання — це мінімізація $L(\theta)=\mathbb E_x\,\ell(\theta,x)$. Стохастичний градієнт $\nabla_\theta\ell(\theta,x)$ — незміщена оцінка $\nabla L$ лише тоді, коли $\nabla\mathbb E=\mathbb E\nabla$. Це теорема Лебега для різницевих відношень: потрібна інтегровна мажоранта $\sup_\theta\|\nabla_\theta\ell(\theta,x)\|\le g(x)$ (наприклад, ліпшицевість по $\theta$ з інтегровною константою). Для порогових втрат і дискретних рішень мажоранти немає (задача 2). Тоді поточковий градієнт нульовий, а градієнт сподівання ні. Звідси REINFORCE / score-function оцінки, репараметризаційний трюк, straight-through і згладжування сходинок.

> [!app] Scientific ML: збіжність у середньому і поточково
> PINN, нейрооператори й метод Гальоркіна мінімізують інтегральний залишок, тобто дають збіжність у $L^1$ чи $L^2$. Теорема 38 каже, що звідси випливає лише збіжність **підпослідовності** майже скрізь, а «друкарська машинка» — що весь ряд наближень може не збігатися ніде. Для точкових оцінок (тиск у точці, максимум напруження) потрібна сильніша норма ($L^\infty$, $H^s$ з теоремою вкладення). Теорема Єгорова — компроміс: поза малою множиною збіжність рівномірна. Тому похибку моделі звітують «на 99 % області».

> [!ml] Нерівність Єнсена: ELBO, KL ≥ 0, ансамблі
> Наслідок 4 і нерівність Єнсена — головний інструмент варіаційного виводу. $\log p(x)=\log\mathbb E_{q(z)}\frac{p(x,z)}{q(z)}\ge\mathbb E_q\log\frac{p(x,z)}{q(z)}$ — це ELBO у VAE і дифузійних моделях: $\log$ угнута. Звідси ж $\mathrm{KL}(q\|p)\ge0$ і «втрата ансамблю $\le$ середня втрата членів» для опуклої втрати. Сама опуклість середнього потрібна для softmax: середнє ймовірнісних векторів знову ймовірнісний вектор (симплекс опуклий і замкнений), тож усереднення передбачень (MC dropout, ансамблі, Polyak averaging ваг у опуклій області) не виводить з допустимої множини.

> [!app] Scientific ML: напівнеперервність і прямий метод
> Існування мінімізатора функціонала енергії (варіаційні PINN, Deep Ritz, задачі оптимального керування) доводять **прямим методом**. Мінімізуюча послідовність має збіжну підпослідовність, а функціонал має бути **н. н. знизу** відносно цієї збіжності. Тоді $E(u)\le\liminf E(u_n)=\inf E$. Теорема 39₂ — модель цього явища для інтеграла: $\int^*f$ є супремумом неперервних функціоналів $\mu(\varphi)$, а супремум неперервних н. н. знизу. Без напівнеперервності мінімум «утікає» (осциляції, концентрація), і нейромережа сумлінно мінімізує функціонал, який не має мінімізатора.

> [!ml] Норми $L^p$ у навчанні
> Функції втрат — це $N_p$ залишку: MSE — $N_2^2$, MAE — $N_1$, minimax — $N_\infty$. Вкладення при скінченній мірі ($\mathbb E|e|\le(\mathbb Ee^2)^{1/2}$, наслідок 3) пояснює, чому малий RMSE гарантує малий MAE, але не навпаки. Нееквівалентність норм (намети) — чому модель з малою $L^2$-похибкою може мати величезну точкову помилку на рідкісних піках. Гельдер дає межі узагальнення через $\mathbb E[\ell\cdot w]\le\|\ell\|_p\|w\|_{p'}$ (importance weighting: ваги $w=dP/dQ$ потрібні в $L^{p'}$), а лог-опуклість $p\mapsto\ln\|f\|_{1/\xi}$ лежить в основі інтерполяційних оцінок і ентропій Реньї.

> [!app] Scientific ML: простори Соболєва і вибір норми залишку
> PINN і нейрооператори мінімізують $N_2$ залишку PDE на точках колокації. Але відповідна задача коректна (похибка розв'язку контролюється залишком) лише в певних нормах. Іноді потрібна $L^\infty$ (рівняння Гамільтона — Якобі) або негативна соболєвська норма. Звідси «$L^p$-PINN» і адаптивні ваги. Нерівність Гельдера — головний інструмент оцінок нелінійних членів: $\|u\nabla u\|_{L^1}\le\|u\|_{L^2}\|\nabla u\|_{L^2}$ (Коші — Шварц), $\|u^3\|_{L^2}\le\|u\|_{L^6}^3$.

> [!ml] $L^\infty$, робастність і апроксимація
> Змагальна (adversarial) робастність — оцінки в $L^\infty$-кулях вхідних збурень. Різниця між $L^2$- і $L^\infty$-похибкою моделі — це різниця між середньою і найгіршою поведінкою. Теорема 49 і її провал в $L^\infty$ пояснюють, чому теореми універсальної апроксимації формулюють у $L^p$ ($p<\infty$) або в $C(K)$ на компакті. Розривну ціль (класифікацію з різкою межею) неперервна мережа наближає в $L^p$ як завгодно добре, але в $L^\infty$ похибка не менша за половину стрибка (задача 10). Звідси «калібрувальні» шари з крутими сигмоїдами і рівно $\frac12$ на межі класу.

> [!app] Scientific ML: повнота як основа коректності
> Варіаційні постановки PDE (метод скінченних елементів, Deep Ritz, PINN у слабкій формі) шукають розв'язок у повних просторах ($L^2$, $H^1$). Існування мінімізатора (Лакс — Мільграм, теорема Ріса) спирається на повноту, тобто на теорему 47. Простір неперервних чи гладких функцій з інтегральною нормою не повний. Тому послідовність нейромереж, що мінімізує енергію, може збігатися до розривного чи негладкого розв'язку, і це не дефект методу, а властивість задачі.

> [!ml] Розклад Гана в ML: знакові міри і різниця розподілів
> Різниця двох розподілів $P-Q$ — знакова міра. Її розклад Гана $X=\{p\ge q\}\sqcup\{p<q\}$ дає повну варіацію $\|P-Q\|_{TV}=(P-Q)^+(X)=\sup_A(P(A)-Q(A))$ — саме формула (IV, 4; 64). На цьому стоять оптимальний тест Неймана — Пірсона (відкидаємо на $X^+$), дискримінатор GAN (в ідеалі вчиться індикатора $X^+$) і оцінки узагальнення через TV. Наслідок про диз'юнктні міри пояснює, чому KL-дивергенція між розподілами з неперетинними носіями нескінченна, а метрика Вассерштейна — ні. Звідси Wasserstein GAN.

> [!app] Scientific ML: міри як розв'язки
> Розв'язки рівнянь неперервності й транспорту, джерела в PDE (точкові заряди, $\delta$-сили) — міри, часто знакові. Щоб інтегрувати їх по борелівських множинах (потік через межу, заряд в області), потрібне саме борелівське продовження. Векторні міри зі значеннями в нескінченновимірних просторах (як «тотожна міра») — причина, чому стохастичний інтеграл за білим шумом визначають через ізометрію Іто, а не поточково.

### Ймовірність

> [!app] Сподівання і граничні теореми
> $\mathbb E X=\int X\,dP$, тож усі теореми параграфа — про сподівання. Мажорована збіжність: $X_n\to X$ м. н. і $|X_n|\le Y$, $\mathbb EY<\infty$ ⇒ $\mathbb EX_n\to\mathbb EX$. Монотонна збіжність дає $\mathbb E\sum X_n=\sum\mathbb EX_n$ для $X_n\ge0$, а звідси — **лема Бореля — Кантеллі**: $\sum P(A_n)<\infty$ ⇒ м. н. відбувається лише скінченна кількість $A_n$ (вправа 2). Теорема 38 — класичне «збіжність за ймовірністю ⇒ м. н. збіжна підпослідовність». Похідні характеристичної функції $\varphi^{(k)}(t)=\mathbb E[(iX)^ke^{itX}]$ при $\mathbb E|X|^k<\infty$ — диференціювання під інтегралом (задача 1).

> [!app] Теорема портманто і нерівність Єнсена
> Слабка збіжність мір $\mu_n\Rightarrow\mu$ означає $\int\varphi\,d\mu_n\to\int\varphi\,d\mu$ для неперервних обмежених $\varphi$. Теорема 39₂ розширює це на н. н. знизу $f\ge0$: $\liminf\int f\,d\mu_n\ge\int f\,d\mu$. Зокрема, для відкритих $O$ маємо $\liminf\mu_n(O)\ge\mu(O)$, а для замкнених — $\limsup\mu_n(F)\le\mu(F)$ (задача 6). Це теорема портманто, база ЦГТ і збіжності емпіричних розподілів. Наслідок 4 — геометрична форма Єнсена: $\varphi(\mathbb EX)\le\mathbb E\varphi(X)$, звідки $\mathbb E|X|\ge|\mathbb EX|$, $\mathbb E X^2\ge(\mathbb EX)^2$, $\log\mathbb Ee^X\ge\mathbb EX$.

> [!app] Моменти і важкі хвости
> На ймовірнісному просторі $\|\mu\|=1$, тож наслідок 3 — **монотонність моментів** $(\mathbb E|X|^r)^{1/r}\le(\mathbb E|X|^p)^{1/p}$ при $r\le p$ (нерівність Ляпунова). Множина $p$ з $\mathbb E|X|^p<\infty$ — інтервал $[1,p^*)$ або $[1,p^*]$; $p^*$ — **індекс хвоста**. Для Стьюдента з $\nu$ ступенями свободи $p^*=\nu$ (задача 9), для Коші — $1$, для гауссіани — $\infty$. Коші — Шварц — це $|\operatorname{cov}(X,Y)|\le\sigma_X\sigma_Y$, тобто $|\rho|\le1$; рівність — лише при лінійній залежності (випадок рівності в (IV, 4; 58)).

> [!app] Майже напевно і збіжність у $L^\infty$
> Класи еквівалентності — офіційна причина, чому випадкові величини розглядають «з точністю до м. н.». $L^\infty(P)$ — обмежені майже напевно величини, $N_\infty(X)=\operatorname{ess\,sup}|X|$. За теоремою 50 $\|X\|_p\uparrow\|X\|_\infty$ при $p\to\infty$: моменти високого порядку «бачать» найбільші значення. Це основа оцінок хвостів через моменти і методу $\lim_p\|X\|_p$ для максимумів. Фішер — Рісс у формі $L^2(P)$ — гільбертів простір — лежить в основі умовного сподівання як ортогональної проєкції.

> [!app] Теорема єдиності і функції розподілу
> Лема 1 — стандартний інструмент теорії ймовірностей. Розподіл визначається значеннями на π-системі: на $(-\infty,x]$ (функція розподілу), на циліндрах (теорема Колмогорова), на добутках множин (незалежність досить перевірити на генераторах). Ган і Жордан для знакової міри $P-Q$ дають розклад Лебега $Q=Q_{ac}+Q_s$, де $Q_s\perp P$ (наслідок про диз'юнктність), і основу теореми Радона — Никодима.

### Фізика і сигнали

> [!app] Інтеграли з параметром
> Перетворення Фур'є $\hat f(\xi)=\int f(x)e^{-i\xi x}dx$ неперервне для $f\in L^1$: $|f(x)e^{-i\xi x}|\le|f(x)|$ — мажоранта, і зауваження про сім'ї з параметром дає неперервність (вправа 1). Звідси ж похідні $\hat f$ при $xf\in L^1$ і класичне $\widehat{e^{-x^2}}=\sqrt\pi e^{-\xi^2/4}$ (задача 1). У фізиці так обґрунтовують диференціювання потенціалів під інтегралом (сила $=-\nabla\int\rho(y)/|x-y|\,dy$) і почленне інтегрування рядів збурень.

> [!app] Вільна енергія і центр мас
> Наслідок 4 — фізичне «центр мас тіла лежить в опуклій оболонці тіла». Нерівність Гіббса — Боголюбова $F\le F_0+\langle H-H_0\rangle_0$ (варіаційна оцінка вільної енергії) — це Єнсен для $e^{-x}$. Напівнеперервність знизу енергії (пружної, Дирихле) забезпечує існування рівноважних конфігурацій прямим методом. Інтеграл від н. н. знизу щільності — як потенціал від мас: його можна наближати знизу неперервними розподілами (теорема 39₂).

> [!app] Квантова механіка і енергії
> Хвильова функція — елемент $L^2$, і $\int|\psi|^2=1$. Скалярний добуток $\int\varphi\bar\psi$ і нерівність Коші — Шварца дають $|\langle\varphi|\psi\rangle|^2\le1$ — ймовірності переходів, а також співвідношення невизначеностей Гейзенберга (Коші — Шварц для $x\psi$ і $\psi'$). Густина енергії поля — $|E|^2$, тож скінченна енергія означає поле в $L^2$. Точкові заряди ($1/r$ потенціал у $\mathbb R^3$) лежать в $L^p_{\rm loc}$ лише при $p<3$ — той самий аналіз, що в задачі 8.

> [!app] Ряди Фур'є і енергія сигналу
> Класична теорема Ріса — Фішера: кожна квадратично сумовна послідовність коефіцієнтів $(c_n)\in\ell^2$ — коефіцієнти Фур'є деякої $f\in L^2$, і навпаки (рівність Парсеваля — енергія сигналу). Це прямий наслідок теореми 47 і ортогональності. Пилка $(\pi-x)/2$ — простий приклад: ряд $\sum\sin(nx)/n$ не збігається абсолютно і рівномірно (явище Гіббса), але в $L^2$ збігається. У квантовій механіці та сама повнота гарантує, що розклад хвильової функції за власними функціями гамільтоніана має сенс.

> [!app] Заряди: додатна і від'ємна частини
> Розподіл заряду — дійсна міра; розклад Гана розділяє простір на області додатного і від'ємного заряду, $\mu^+$ і $\mu^-$ — окремі «заряди одного знака». Точкові заряди (атоми) і неперервно розподілені (густина) — диз'юнктні міри, і за наслідком їх завжди можна розділити, навіть коли точкові заряди щільні.

### CS і бази даних

> [!app] Аналіз алгоритмів і потокові оцінки
> Очікуваний час рандомізованого алгоритму — сума ряду $\sum P(T>n)$ (монотонна збіжність, наслідок 4). Потокові оцінки (HyperLogLog, sketch-структури) — середні, і граничні переходи під сподіванням обґрунтовують теореми 35–36. «Друкарська машинка» — модель сканування з циклом: середнє навантаження на сектор $\to0$, але кожен сектор відвідується безліч разів. Звідси відмінність «середньої» і «гарантованої» затримки.

> [!app] Теорія доменів: напрямлені супремуми
> Теорема 39₄ каже, що інтеграл **неперервний за Скоттом** на н. н. знизу функціях: зберігає супремуми напрямлених сімей. Це те саме поняття, що в денотаційній семантиці мов програмування (Скотт, Плоткін). Там значення рекурсивної програми — супремум напрямленої сім'ї наближень, а неперервні за Скоттом відображення зберігають такі супремуми. Семантику імовірнісних програм (ймовірнісний степеневий домен Джонс — Плоткіна) будують саме на н. н. знизу функціях і «оцінках» відкритих множин, і інтеграл там — неперервний за Скоттом функціонал. Контрприклад зі скінченними множинами показує, чому без топології (н. н. знизу ↔ відкриті множини) це не працює.

> [!app] Ескізи норм і стиснення
> Потокові алгоритми оцінюють $\|f\|_p$ вектора частот (моменти частот $F_p=\sum f_i^p$, AMS-скетч для $p=2$, стабільні розподіли для $p\le2$). Нееквівалентність норм — чому $F_\infty$ (найчастіший елемент) вимагає значно більше пам'яті, ніж $F_2$. У стисненні сигналів похибку міряють у $L^2$ (PSNR), але сприйняття ближче до $L^1$ чи $L^\infty$ по блоках. У базах даних «$L^p$-відстань» між гістограмами використовують для оцінки селективності; при $p=1$ це відстань повної варіації, при $p=2$ — для неї працює Коші — Шварц і швидкі скетчі.

> [!app] Числова стійкість і нормування
> Норма $\ell^\infty$ (максимум модуля) — стандарт для оцінок похибки з плаваючою комою і для перевірки збіжності ітераційних методів. $\ell^1$ і $\ell^2$ дають середні оцінки. Задача 11 пояснює, чому для векторів (лічильна міра) $\|x\|_\infty\le\|x\|_2\le\|x\|_1$, а для ймовірнісних середніх нерівності протилежні. У базах даних і пошуку $\ell^\infty$-відстань (Чебишова) використовують для діапазонних запитів (гіперкуби), $\ell^1$ — для мангеттенської метрики в індексах.

> [!app] Хешування множин, бази даних і скінченні σ-алгебри
> На скінченних множинах лема 1 — алгоритм. Сім'я множин, замкнена відносно різниці, — це те, що можна обчислити з базових предикатів запиту (WHERE-умов). Якщо базові предикати стійкі відносно AND (π-система), запитом виражається будь-яка булева комбінація. Розклад Гана скінченної знакової міри — це $O(n)$ розбиття за знаком ваги; на ньому базується, наприклад, обчислення TV-відстані між гістограмами.

## Термінологія

| Українська | English | Русский (Шварц) | Français |
|---|---|---|---|
| теорема Єгорова | Egorov's theorem | теорема Егорова | théorème d'Egoroff |
| властивість Лузіна | Lusin's property | свойство Лузина | propriété de Lusin |
| теорема Лебега (про мажоровану збіжність) | dominated convergence theorem | (общая) теорема Лебега | théorème de convergence dominée |
| часткова теорема Лебега | bounded convergence theorem | частная теорема Лебега | convergence bornée |
| мажоранта | dominating function, majorant | мажоранта | majorante |
| теорема про монотонну збіжність | monotone convergence theorem | теорема Фату | théorème de convergence monotone (Beppo Levi) |
| верхня обвідна | upper envelope | верхняя огибающая | enveloppe supérieure |
| нерівність зліченної опуклості | countable subadditivity of the upper integral | неравенство счетной выпуклости | inégalité de convexité dénombrable |
| апроксимуюча послідовність | approximating sequence ($L^1$-convergent) | аппроксимирующая последовательность | suite approximante |
| «друкарська машинка» | typewriter sequence | — | suite « machine à écrire » |
| напівнеперервна знизу (зверху) функція | lower (upper) semicontinuous function | полунепрерывная снизу (сверху) функция | fonction semi-continue inférieurement (supérieurement) |
| напрямлена (вгору) сім'я | directed (upward) family | «возрастающее» семейство | famille filtrante croissante |
| середнє значення | mean value, average | среднее значение | valeur moyenne |
| нерівність Єнсена | Jensen's inequality | — | inégalité de Jensen |
| барицентрична властивість опуклості | barycentric property of convex sets | барицентрическое свойство выпуклости | propriété barycentrique |
| зліченний на нескінченності | countable at infinity (σ-compact) | счетное в бесконечности | dénombrable à l'infini |
| норма порядку $p$ | $p$-norm | норма порядка $p$ | norme d'ordre $p$ |
| нерівність Мінковського | Minkowski's inequality | неравенство Минковского (выпуклости) | inégalité de Minkowski |
| нерівність Гельдера | Hölder's inequality | неравенство Гёльдера | inégalité de Hölder |
| нерівність Коші — Шварца | Cauchy–Schwarz inequality | неравенство Коши — Шварца | inégalité de Cauchy–Schwarz |
| спряжені показники | conjugate (Hölder) exponents | сопряженные показатели | exposants conjugués |
| напівнорма | seminorm | полунорма | semi-norme |
| з інтегровним $p$-м степенем | $p$-integrable | с интегрируемой $p$-й степенью | de puissance $p$-ième intégrable |
| нееквівалентні норми | non-equivalent norms | неэквивалентные нормы | normes non équivalentes |
| простір $L^p$ (класів) | $L^p$ space (of equivalence classes) | пространство $L^p$ | espace $L^p$ |
| еквівалентні за Лебегом | equal almost everywhere | μ-эквивалентные в смысле Лебега | égales presque partout |
| теорема Фішера — Ріса | Riesz–Fischer theorem | теорема Фишера — Рисса | théorème de Riesz–Fischer |
| істотно обмежена | essentially bounded | существенно ограниченная | essentiellement bornée |
| істотна верхня грань | essential supremum | существенная верхняя грань | borne supérieure essentielle |
| $L$-збіжність, $L$-неперервність | bounded pointwise convergence with common compact support | $L$-сходимость, $L$-непрерывность | convergence $L$ |
| борелівське продовження | Borel extension (of a measure) | борелевское продолжение | prolongement borélien |
| монотонний клас; π-λ-теорема | monotone class; Dynkin's π-λ theorem | (лемма 1) | classe monotone |
| вполне додатна (від'ємна, нульова) | positive (negative, null) set | вполне положительная | totalement positive |
| розклад Гана | Hahn decomposition | (теорема 50₅) | décomposition de Hahn |
| диз'юнктні міри | mutually singular measures | дизъюнктные меры | mesures étrangères |
| $\mu$-сингулярна; зосереджена на | singular w.r.t. $\mu$; concentrated on | μ-сингулярная; сосредоточена на | portée par |

> [!verify] Термінологія
> Зі скану: «теорема Егорова», «свойство Лузина», «частная теорема Лебега», «общая теорема Лебега», «теорема Фату», «верхнюю огибающую», «неравенство счетной выпуклости». Назви «мажорована збіжність», «друкарська машинка» — сучасні, у Шварца їх немає.
> Зі скану (частина 2): «полунепрерывная снизу», «верхняя огибающая», «барицентрическому свойству выпуклости», «счетным в бесконечности»; «возрастающее» семейство — у лапках у Шварца. «Нерівність Єнсена», «портманто», «неперервність за Скоттом» — сучасні назви.
> Зі скану (частина 3): «нормой порядка $p$», «неравенство выпуклости или неравенство Минковского», «неравенство счетной выпуклости», «имеет интегрируемую $p$-ю степень», «полунормой», «неравенство Гёльдера», «сопряженных показателя», «неравенство Коши — Шварца».
> Зі скану (частина 4): «пространством $L^p(X,\mu;\vec F)$», «μ-эквивалентными в смысле Лебега», «теорема 47 (Фишера — Рисса)», «μ-существенно ограниченной», «существенной верхней гранью».
> Зі скану (частина 5): «$L$-сходится», «линейным $L$-непрерывным отображением», «допускает борелевское продолжение», «вполне положительна (вполне отрицательна, вполне нулевая)», «дизъюнктными», «μ-сингулярной», «сосредоточена».

^verify-terms

## Код і тести

- `src/mathkit/core/convergence.py` (поняття «граничні теореми інтеграла»):
  - Єгоров: `egorov_power`, `egorov_index`, `egorov_bad_set`;
  - контрприклади: `spike`, `spike_integral`, `spike_envelope_integral`, `moving_step`;
  - «друкарська машинка»: `harmonic_arcs`, `on_arc`, `typewriter_hits`, `typewriter_subsequence`;
  - теорема 37: `rational_spikes`, `spike_term_integral`; наслідок 4: `dilog_series`, `dilog_quad`;
  - задачі: `gauss_fourier`, `gauss_fourier_derivative`, `gauss_fourier_exact`, `threshold_loss_grads`.
- Інтеграли й зрізки — з `lebesgue_integral` (§04.03), покриття раціональних — з `measurable`, `measure_sets`.
- Тести: `tests/theorems/test_an_04_04_convergence.py` (26; hypothesis — індекс Єгорова; контрприклади до кожної умови).
- Рисунки: `src/mathkit/figures/analysis/an_04_convergence.py` (9; Єгоров і «друкарська машинка» — анімації).
- `src/mathkit/core/semicontinuous.py` (частина 2):
  - індикатори відкритих і замкнених множин, `lsc_defect`;
  - теорема 39₂: `staircase`, `level_intervals`, `trapezoid`, `continuous_minorant`;
  - теорема 39₃: `lsc_majorant_of_step`, `step_values`, `step_integral`;
  - теорема 39₄: `directed_open_family`, `union_measure`;
  - наслідок 4 і Єнсен: `mean_value`, `in_convex_hull_2d`, `jensen_gap`, `arc_mean_exact`; портманто: `dirac_integrals`.
- Тести: `tests/theorems/test_an_04_04_semicontinuous.py` (17).
- Рисунки: `src/mathkit/figures/analysis/an_04_semicontinuous.py` (7).
- `src/mathkit/core/lp.py` (частина 3):
  - норми й нерівності: `lp_norm`, `grid_norm`, `minkowski_gap`, `holder_gap`, `conjugate`, `cauchy_schwarz_gap`;
  - вкладення: `inclusion_constant`, `power_in_lp_near0`, `power_in_lp_at_inf`;
  - намети рис. 16: `tent`, `tent_norm`, `tent_ratio`;
  - інтерполяція: `interpolation_weights`, `interpolation_gap`, `log_norm_curve`;
  - задачі: `lp_interval`, `power_tail_norm_p`, `student_abs_moment`, `student_abs_moment_numeric`, `student_lp_norm`.
- Тести: `tests/theorems/test_an_04_04_lp.py` (40 + 19).
- Рисунки: `src/mathkit/figures/analysis/an_04_lp.py` (6 + 6).
- `src/mathkit/core/lp.py` (частина 4):
  - дискретні міри й істотний супремум: `discrete_norm`, `ess_sup`;
  - теорема 50: `bounded_tail_norm`; задача 11: `zeta_norm`;
  - Фішер — Рісс: `sawtooth`, `sawtooth_partial`, `sawtooth_tail_l2`;
  - неповнота $\mathcal C[0,1]$ і $L^\infty$: `ramp`, `ramp_distance`, `step_linf_distance`; теорема 48: `vector_integral_ratio`.
- `src/mathkit/core/measure_sets.py` (частина 5):
  - лема 1: `monotone_closure`, `is_pi_system`, `finite_topology`;
  - теорема $50_4$: `positive_part`, `negative_part`, `sup_over_subsets`, `hahn_eps_choice`, `density_parts`, `best_interval_union`;
  - теорема $50_5$: `hahn_decomposition`, `is_completely`, `hahn_construction`, `density_hahn_set`;
  - диз'юнктні міри: `inf_atomic`, `are_disjoint_atomic`.
- Тести частини 5: `tests/theorems/test_an_04_04_borel_extension.py` (22).
- Рисунки частини 5: `src/mathkit/figures/analysis/an_04_borel_extension.py` (6).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/LebesgueConvergence.lean`
> - теорема 33: `Atlas.An0404.egorov` (mathlib — для множини скінченної міри);
> - наслідок 0 теореми 36: `Atlas.An0404.outer_from_below` — для довільних множин;
> - теорема 35 і приклад 1°: `Atlas.An0404.dominated`, `Atlas.An0404.pow_integral`, `Atlas.An0404.pow_integral_tendsto`;
> - теорема 36 і лема Фату: `Atlas.An0404.monotone_conv`, `Atlas.An0404.fatou`;
> - наслідок 4 і теорема 37: `Atlas.An0404.tsum_lintegral`, `Atlas.An0404.integral_series`;
> - теорема 38: `Atlas.An0404.subseq_ae`.
>
> Частина 2:
> - теорема 39 (у mathlib це означення `Integrable`): `Atlas.An0404.integrable_iff_meas_finite`; наслідок 2: `Atlas.An0404.integrable_of_bounded`;
> - наслідок 4 і Єнсен: `Atlas.An0404.mean_mem_convex`, `Atlas.An0404.jensen`;
> - борелівість н. н. знизу: `Atlas.An0404.lsc_measurable`;
> - теорема 39₃ (Віталі — Каратеодорі в mathlib): `Atlas.An0404.lsc_majorant`;
> - теорема 39₄ — лише для зліченних напрямлених сімей вимірних функцій: `Atlas.An0404.directed_sup`.
>
> Частина 3:
> - теорема 40 (Мінковський): `Atlas.An0404.minkowski`; теореми 41–42: `Atlas.An0404.memLp_norm`, `Atlas.An0404.memLp_add`;
> - теорема 44: `Atlas.An0404.memLp_iff_meas`; $\mathscr L^1$ — інтегровні: `Atlas.An0404.memLp_one`;
> - теорема 46 (Гельдер): `Atlas.An0404.holder`, `Atlas.An0404.memLp_mul`;
> - наслідок 3: `Atlas.An0404.norm_le_of_finite`, `Atlas.An0404.memLp_of_le_exponent`;
> - теорема 45: `Atlas.An0404.memLp_comp_clm`, `Atlas.An0404.integral_clm`.
>
> Частина 4:
> - теорема 47 (Фішер — Рісс): `Atlas.An0404.fischer_riesz`;
> - теорема 48: `Atlas.An0404.norm_integral_le`, `Atlas.An0404.norm_integral_clm_le_one`;
> - теорема 49 (неперервні з компактним носієм щільні): `Atlas.An0404.dense_continuous`;
> - $\mathscr L^\infty$: `Atlas.An0404.norm_le_essSup`, `Atlas.An0404.eLpNorm_top`;
> - теорема 50 при $\|\mu\|=1$ (монотонність): `Atlas.An0404.norm_mono_exponent`.
>
> Частина 5:
> - лема 1 (π-λ): `Atlas.An0404.isPiSystem_open`, `Atlas.An0404.lemma1`;
> - теорема $50_2$ (для скінченних мір): `Atlas.An0404.uniqueness`;
> - теорема $50_5$ (Ган) і неєдиність: `Atlas.An0404.hahn`, `Atlas.An0404.hahn_unique`;
> - Жордан і диз'юнктні міри: `Atlas.An0404.jordan_disjoint`, `Atlas.An0404.disjoint_iff`.

## Вправи

**1.** $f\in L^1(\mathbb R)$. Доведіть, що $\hat f(\xi)=\int f(x)e^{-i\xi x}dx$ неперервна.

> [!solution]-
> 1. **Сім'я з параметром** $f_\xi(x)=f(x)e^{-i\xi x}$, $\xi\in\mathbb R$ — метризовний $T$.
> 2. **Збіжність:** при $\xi\to\xi_0$ $f_\xi(x)\to f_{\xi_0}(x)$ для кожного $x$ — *неперервність експоненти*. Нуль-множина одна (порожня).
> 3. **Мажоранта:** $|f_\xi(x)|=|f(x)|$, інтегровна.
> 4. **Висновок:** $\int f_\xi\to\int f_{\xi_0}$ — *[[#^rem-families|зауваження про сім'ї]]*.

**2.** (Борель — Кантеллі.) $A_n$ вимірні, $\sum\mu(A_n)<\infty$. Доведіть, що майже кожна точка належить лише скінченній кількості $A_n$.

> [!solution]-
> 1. **$u_n=\varphi_{A_n}\ge0$:** $\sum\int^*u_n=\sum\mu(A_n)<\infty$.
> 2. **Наслідок 3** ⇒ $\int^*\sum u_n<\infty$ ⇒ $\sum u_n(x)<\infty$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*.
> 3. **$\sum u_n(x)$** — кількість $n$ з $x\in A_n$. Вона скінченна м. в.

**3.** (Лема Фату.) Для $f_n\ge0$ доведіть $\int^*\liminf f_n\le\liminf\int^*f_n$. Покажіть, що нерівність може бути строгою.

> [!solution]-
> 1. **$h_n=\inf_{m\ge n}f_m$** зростають до $\liminf f_n$.
> 2. **Монотонна збіжність:** $\int^*\liminf f_n=\lim\int^*h_n$ — *[[#^thm-36|теорема 36]]*.
> 3. **$h_n\le f_m$ при $m\ge n$** ⇒ $\int^*h_n\le\inf_{m\ge n}\int^*f_m$ ⇒ у границі $\le\liminf\int^*f_n$.
> 4. **Строгість:** $f_n=n\mathbf 1_{]0,1/n]}$: $\liminf f_n=0$, а $\int f_n=1$. Маса «тікає» в точку.

**4.** Нехай $\mu(X)<\infty$ (наприклад, $X$ компактний). Доведіть теорему Єгорова з $K=X$: поза множиною міри $\le\delta$ збіжність рівномірна.

> [!solution]-
> 1. **Кроки 1–4** доведення теореми 33 з $K=X$ дослівно: компактність використана лише в кроці 3, щоб $\mu(\mathscr A_{m,\varepsilon'})<\infty$. Тепер це дає $\mu(X)<\infty$.
> 2. **Отримуємо** вимірну $X'_\delta$ з $\mu(X-X'_\delta)\le\delta/2$ і рівномірною збіжністю. Якщо потрібен компакт усередині, крок 5 вимагає внутрішньої регулярності: $X'_\delta$ вимірна скінченної міри, отже містить компакт майже тієї ж міри.

**5.** Обчисліть $\lim_{n\to\infty}\int_0^n(1-x/n)^n\,dx$.

> [!solution]-
> 1. **Продовжимо нулем:** $f_n(x)=(1-x/n)^n\mathbf 1_{[0,n]}(x)$.
> 2. **Зростання:** $(1-x/n)^n\le(1-x/(n+1))^{n+1}$ при $0\le x\le n$ — *нерівність AM-GM для $n$ множників $1-x/n$ і множника 1*. Отже, $f_n\uparrow e^{-x}$.
> 3. **Монотонна збіжність:** $\int f_n\to\int_0^\infty e^{-x}dx=1$ — *[[#^thm-36|теорема 36]]*. Перевірка: $\int_0^n(1-x/n)^ndx=\frac n{n+1}$.
>
> **Відповідь:** 1. Тест `test_exercise5_monotone_exp`.

**6.** (Єнсен.) $\mu(A)=1$, $f:A\to\mathbb R$ інтегровна, $\varphi:\mathbb R\to\mathbb R$ опукла, $\varphi\circ f$ інтегровна. Виведіть з наслідку 4: $\varphi(\int_Af)\le\int_A\varphi\circ f$.

> [!solution]-
> 1. **Надграфік** $C=\{(u,v):v\ge\varphi(u)\}\subset\mathbb R^2$ опуклий — *означення опуклої функції* — і замкнений, бо опукла $\varphi$ на $\mathbb R$ неперервна.
> 2. **Векторна функція** $F(x)=(f(x),\varphi(f(x)))$ інтегровна (обидві компоненти інтегровні) і $F(A)\subset C$.
> 3. **Наслідок 4:** $\int_AF=(\int f,\int\varphi\circ f)\in C$ — *[[#^cor-39-4|наслідок 4]]*, тобто $\int\varphi\circ f\ge\varphi(\int f)$. ∎
>
> Тест `test_jensen_from_cor4` перевіряє нерівність для $|v|^p$ і $e^v$.

**7.** Доведіть: (а) $\chi_A$ н. н. знизу ⇔ $A$ відкрита; (б) сума зліченної сім'ї н. н. знизу функцій $f_n\ge0$ н. н. знизу.

> [!solution]-
> (а) $\{\chi_A>a\}$ дорівнює $X$ при $a<0$, $A$ при $0\le a<1$, $\varnothing$ при $a\ge1$. Усі ці множини відкриті ⇔ $A$ відкрита — *означення н. н. знизу через відкритість $\{f>a\}$*.
>
> (б) Частинні суми $s_N=\sum_{n\le N}f_n$ н. н. знизу — *сума скінченної кількості н. н. знизу зі значеннями в $\overline{\mathbb R}_+$ (немає $\infty-\infty$)*. $\sum f_n=\sup_Ns_N$, бо $f_n\ge0$, а $\{\sup_Ns_N>a\}=\bigcup_N\{s_N>a\}$ — об'єднання відкритих. ∎
>
> Тест `test_indicators_semicontinuity`.

**8.** (а) Покажіть, що в теоремі 39 не можна відкинути вимірність: знайдіть обмежену функцію з компактним носієм і $\int^*|f|<\infty$, яка не інтегровна. (б) Покажіть, що в наслідку 4 для нескінченновимірного $F$ не можна відкинути замкненість $C$. (в) Доведіть, що для $F=\mathbb R^n$ замкненість не потрібна.

> [!solution]-
> (а) $f=\chi_V$, $V\subset[0,1]$ — множина Віталі — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali|невимірна]]*. Тоді $\int^*f=\mu^*(V)\le1$, але $f$ невимірна, отже за [[#^thm-39|теоремою 39]] (⇒) не інтегровна.
>
> (б) $X=\mathbb N$ (дискретний, локально компактний), $\mu=\sum_{n\ge1}2^{-n}\delta_n$ — $\mu(X)=1$. $F=\ell^2$, $C$ — фінітні послідовності: опукла, не замкнена. $f(n)=e_n\in C$, $\int\|f\|=1$. Середнє $\int f\,d\mu=\sum2^{-n}e_n$ має всі координати ненульові, тож $\notin C$.
>
> (в) Індукція за $d=\dim\operatorname{aff}C$; $\mu(A)=1$, $m=\int_Af$.
> 1. **$m\in\operatorname{aff}C$:** афінна оболонка — опукла **замкнена** множина, що містить $f(A)$ — *наслідок 4 для неї*.
> 2. **База** $d=0$: $C$ — точка $c$, $f=c$ на $A$, $m=c\in C$.
> 3. **Відокремлення.** Нехай $m\notin C$. Усередині $\operatorname{aff}C\cong\mathbb R^d$ множина $C$ має непорожню внутрішність, тож є афінна $\ell$, **не стала** на $\operatorname{aff}C$, з $\ell(x)\ge\ell(m)$ для $x\in C$ — *нестроге відокремлення точки від опуклої множини в $\mathbb R^d$*.
> 4. **Концентрація на гіперплощині:** $g=\ell\circ f-\ell(m)\ge0$ і $\int_Ag=\ell(m)-\ell(m)=0$ ⇒ $g=0$ м. в. — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26|теорема 26]]*. Отже, $f\in C'=C\cap H$ м. в., $H=\{\ell=\ell(m)\}$.
> 5. **Розмірність падає:** $\ell$ не стала на $\operatorname{aff}C$, тож $\operatorname{aff}C'\subset H\cap\operatorname{aff}C$ має розмірність $<d$. За припущенням індукції (після зміни $f$ на нуль-множині) $m\in C'\subset C$ — суперечність. ∎

**9.** Доведіть нерівність Юнга $ab\le\frac{a^p}p+\frac{b^q}q$ ($a,b\ge0$, $\frac1p+\frac1q=1$) і виведіть з неї нерівність Гельдера $\int|fg|\le N_p(f)N_q(g)$ для вимірних $f,g$.

> [!solution]-
> 1. **Юнг з опуклості:** $\ln$ угнутий, тож $\ln\bigl(\frac{a^p}p+\frac{b^q}q\bigr)\ge\frac1p\ln a^p+\frac1q\ln b^q=\ln(ab)$ — *[[#^cor-39-4|Єнсен для двоточкової міри]] з вагами $\frac1p,\frac1q$*. При $a=0$ або $b=0$ — очевидно.
> 2. **Нормування.** Якщо $N_p(f)=0$, то $f=0$ м. в. і ліва частина $0$. Інакше беремо $F=|f|/N_p(f)$, $G=|g|/N_q(g)$, так що $N_p(F)=N_q(G)=1$.
> 3. **Поточково:** $FG\le\frac{F^p}p+\frac{G^q}q$. Інтегруємо: $\int FG\le\frac1p+\frac1q=1$ — *монотонність і лінійність інтеграла вимірних $\ge0$ функцій*.
> 4. **Повертаємо норми:** $\int|fg|\le N_p(f)N_q(g)$. ∎ Рисунок «Звідки береться Гельдер» показує обидва кроки.

**10.** Покажіть, що для $0<p<1$ функція $N_p$ не задовольняє нерівність трикутника, а для $p=q=1$ «нерівність Гельдера» з $r=\frac12$ неінформативна (зауваження 1° до теореми 46).

> [!solution]-
> 1. **$p=\frac12$:** $f=\chi_{[0,1]}$, $g=\chi_{[1,2]}$: $N_{1/2}(f)=N_{1/2}(g)=1$, але $N_{1/2}(f+g)=(\int_0^21)^2=4>2$.
> 2. **$r=\frac12$:** $f=g=x^{-1/2}$ на $]0,1]$ лежать в $\mathscr L^1$, а $fg=1/x\notin\mathscr L^1$. Отже, $fg$ може не бути інтегровною. $N_{1/2}(fg)=(\int x^{-1/2})^2=4\le N_1(f)N_1(g)=4$ формально виконується, але $\mathscr L^{1/2}$ — не нормований простір, і висновків про інтегровність немає. ∎
>
> Тест `test_thm40_minkowski` перевіряє $p\ge1$; рядки таблиці контрприкладів — ці приклади.

**11.** (Ляпунов.) Для ймовірнісної міри доведіть, що $p\mapsto N_p(f)$ неспадна на $[1,\infty[$, а $p\mapsto p\ln N_p(f)$ — опукла.

> [!solution]-
> 1. **Монотонність:** $\|\mu\|=1$ ⇒ $N_r(f)\le1^{1/r-1/p}N_p(f)=N_p(f)$ при $r\le p$ — *[[#^cor-46-3|наслідок 3]]*.
> 2. **Опуклість $\phi(p)=\ln\int|f|^p$** $=p\ln N_p$: для $p=\theta p_0+(1-\theta)p_1$ маємо $|f|^p=|f|^{\theta p_0}|f|^{(1-\theta)p_1}$. Гельдер з показниками $\frac1\theta,\frac1{1-\theta}$: $\int|f|^p\le(\int|f|^{p_0})^\theta(\int|f|^{p_1})^{1-\theta}$ — *[[#^thm-46|теорема 46]]*. Логарифмуємо. ∎
>
> Тест `test_task2_student_variance_and_blowup` (монотонність $N_p$ для Стьюдента).

**12.** Доведіть, що при $\mu\ne0$ норма відображення $\int:L^1(X,\mu;\vec F)\to\vec F$ дорівнює 1 (Шварц приймає це без доведення), і що для строго опуклої норми $\|\int\vec f\|=N_1(\vec f)$ лише тоді, коли $\vec f$ м. в. має сталий напрям.

> [!solution]-
> 1. **$\le1$:** (IV, 4; 62) — *[[#^thm-48-49|теорема 48]]*.
> 2. **Досягається:** $\mu\ne0$ ⇒ є компакт $K$ з $0<\mu(K)<\infty$ — *міра Радона ненульова на деякій неперервній функції з компактним носієм, отже й на її носії*. Для $\vec f=\vec v\varphi_K$: $\|\int\vec f\|=\mu(K)\|\vec v\|=N_1(\vec f)$.
> 3. **Рівність:** для $\vec f=\sum\vec v_i\varphi_{X_i}$ (етажна) $\|\sum\mu(X_i)\vec v_i\|=\sum\mu(X_i)\|\vec v_i\|$ — рівність у нерівності трикутника. Для строго опуклої норми це означає, що всі $\vec v_i$ лежать на одному промені. Для довільної $\vec f$ — граничним переходом. ∎ Тест `test_thm48_vector_integral`.

**13.** Покажіть явно, що $(\mathcal C[0,1],N_1)$ не повний: знайдіть послідовність Коші без неперервної границі. Чому той самий приклад не працює в $(\mathcal C[0,1],\|\cdot\|_\infty)$?

> [!solution]-
> 1. **Сходинки:** $f_n(x)=\min(1,\max(0,n(x-\frac12)+\frac12))$. $N_1(f_n-f_m)\le N_1(f_n-\chi)+N_1(f_m-\chi)=\frac1{4n}+\frac1{4m}\to0$, де $\chi=\chi_{[1/2,1]}$ — *$N_p(f_n-\chi)=\frac12(n(p+1))^{-1/p}$, два трикутники площі $\frac1{8n}$*.
> 2. **Немає неперервної границі:** якби $f_n\to g\in\mathcal C$ в $N_1$, то $N_1(g-\chi)=0$, тобто $g=\chi$ м. в. Але тоді $g=0$ на $[0,\frac12[$ і $g=1$ на $]\frac12,1]$ — *неперервна функція, рівна сталій м. в. на інтервалі, дорівнює їй усюди*. Це суперечить неперервності в $\frac12$.
> 3. **Sup-норма:** $\|f_n-f_{2n}\|_\infty=\frac14$ (досягається в точці $\frac12+\frac1{4n}$, де $f_{2n}$ вже дорівнює 1, а $f_n=\frac34$), тож у sup-нормі це не послідовність Коші. Простір $(\mathcal C[0,1],\|\cdot\|_\infty)$ повний. ∎ Тест `test_remark_c01_not_complete`.

**14.** Доведіть, що для продовження Лебега міри $\mu\ge0$ умова 3° виконується, а умова $3_2°$ рівносильна 3°.

> [!solution]-
> 1. **3°:** $\mu(\mathcal O)=\sup_{K\subset\mathcal O}\mu(K)$ — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact|зауваження 1 після теореми 19]]*. Беремо $K$ з $\mu(\mathcal O-K)\le\varepsilon$. Для $\varphi$ між $\chi_K$ і $\chi_{\mathcal O}$: $0\le\int\chi_{\mathcal O}-\int\varphi=\int(\chi_{\mathcal O}-\varphi)\le\mu(\mathcal O-K)\le\varepsilon$ — *$0\le\chi_{\mathcal O}-\varphi\le\chi_{\mathcal O-K}$*.
> 2. **3° ⇒ $3_2°$:** для компакта $K$ беремо відкриту $\mathcal U\supset K$ з компактним замиканням. За 3° для $\mathcal U$ є компакт $H'\subset\mathcal U$, а для $\mathcal U-K$ — компакт $H\subset\mathcal U-K$. Покладемо $\mathcal O=\mathcal U-H\supset K$.
> 3. **Оцінка:** нехай $\varphi$ між $\chi_K$ і $\chi_{\mathcal O}$ (рівна 1 біля $K$, носій в $\mathcal O$). Беремо $\theta\in\mathscr C$, $0\le\theta\le1$, рівну 1 біля компакта $H\cup H'\cup\operatorname{supp}\varphi$, з носієм в $\mathcal U$ — *лема Урисона*. Тоді $\psi=\theta-\varphi=\theta(1-\varphi)$ неперервна, $0\le\psi\le1$, рівна 1 біля $H$ (там $\varphi=0$) і з носієм у $\mathcal U-K$ (біля $K$ $\varphi=1$).
> 4. **Тотожність:** $\chi_K-\varphi=(\chi_{\mathcal U}-\theta)-(\chi_{\mathcal U-K}-\psi)$. Обидві дужки мають норму $\vec\mu$ не більше $\varepsilon$ — *3° для $\mathcal U$ і для $\mathcal U-K$*. Отже, $\|\vec\mu(\chi_K)-\vec\mu(\varphi)\|\le2\varepsilon$.
> 5. **Навпаки** — симетрично: ролі «відкрита ↔ компакт» міняються доповненням у $\mathcal U$. ∎

**15.** Покажіть, що міра $\mu=\delta_0-\delta_1$ на $\mathbb R$ має нескінченно багато розкладів Гана, але всі вони відрізняються на вполне нульові множини. Опишіть усі розклади для $\mu=\sin x\,dx$ на $\mathbb R$.

> [!solution]-
> 1. **Атоми:** $X^+$ — будь-яка борелівська множина з $0\in X^+$, $1\notin X^+$. На $X^+$ кожна борелівська $B$ має $\mu(B)=\chi_B(0)\ge0$, на $X^-$ — $\mu(B)=-\chi_B(1)\le0$. Два розв'язки відрізняються на множину без 0 і 1, де $\mu$ вполне нульова.
> 2. **$\sin x\,dx$:** $X^+\supset\{\sin>0\}$ з точністю до $dx$-нульової множини, тобто $X^+=\bigcup_k]2k\pi,(2k+1)\pi[\ \triangle\ N$, де $N$ — довільна множина міри нуль (наприклад, будь-яка частина $\pi\mathbb Z$ чи канторова множина). Справді, на $B\subset X^+$ маємо $\mu(B)=\int_B\sin\ge0$ ⇔ $\sin\ge0$ м. в. на $X^+$. ∎ Тести `test_thm50_5_uniqueness_up_to_null`, `test_exercise15_hahn_not_unique`.

## Задачі

### Задача 1. Перетворення Фур'є гауссіани диференціюванням під інтегралом

Обчисліть $F(t)=\int_{-\infty}^{\infty}e^{-x^2}\cos(tx)\,dx$, обґрунтувавши кожен граничний перехід.

> [!solution]- Розв'язок
> 1. **Різницеве відношення:** $\frac{F(t+h)-F(t)}h=\int e^{-x^2}\frac{\cos((t+h)x)-\cos(tx)}h\,dx$.
> 2. **Мажоранта:** за теоремою Лагранжа $\bigl|\frac{\cos((t+h)x)-\cos(tx)}h\bigr|\le|x|$. Отже, підінтегральна функція $\le|x|e^{-x^2}$, а вона інтегровна.
> 3. **Лебег по $h\to0$** (сім'я з метризовним параметром) — *[[#^rem-families|зауваження]]*: $F'(t)=-\int xe^{-x^2}\sin(tx)\,dx$.
> 4. **Інтегруємо частинами:** $-\int xe^{-x^2}\sin(tx)\,dx=\bigl[\tfrac12e^{-x^2}\sin tx\bigr]-\tfrac t2\int e^{-x^2}\cos tx\,dx=-\tfrac t2F(t)$.
> 5. **ОДР** $F'=-\frac t2F$, $F(0)=\sqrt\pi$ ⇒ $F(t)=\sqrt\pi\,e^{-t^2/4}$.
>
> **Відповідь:** $\sqrt\pi\,e^{-t^2/4}$. Тест `test_task_gaussian_fourier_by_differentiation`.
>
> ![[an.04.04-task-gauss-fourier.svg]]

### Задача 2. Градієнт порогової втрати

$\ell(\theta,x)=\mathbf 1[x<\theta]$, $x\sim U(0,1)$, $\theta\in(0,1)$. Порівняйте $\frac d{d\theta}\mathbb E\ell$ і $\mathbb E\frac{\partial\ell}{\partial\theta}$. Яка умова теореми Лебега порушена?

> [!solution]- Розв'язок
> 1. **Сподівання:** $\mathbb E\ell=P(x<\theta)=\theta$, похідна $1$.
> 2. **Поточково:** при $x\ne\theta$ $\ell(\cdot,x)$ стала поблизу $\theta$, тож $\partial_\theta\ell=0$ м. в. і $\mathbb E\partial_\theta\ell=0$.
> 3. **Різницеві відношення** $q_h(x)=\frac1h\mathbf 1[\theta\le x<\theta+h]$ прямують до 0 м. в., $\int q_h=1$.
> 4. **Мажоранти немає:** $\sup_{h\le h_0}q_h(x)\ge\frac1{x-\theta}$ для $x\in(\theta,\theta+h_0)$, а $\int\frac{dx}{x-\theta}=\infty$. Це ситуація прикладу 2° з $\alpha=1$.
>
> **Відповідь:** $1\ne0$; немає інтегровної мажоранти. Тест `test_task_threshold_loss_grad_exchange_fails`.
>
> ![[an.04.04-task-threshold.svg]]

### Задача 3. $\int_0^1\frac{-\ln(1-x)}x\,dx$

Обчисліть інтеграл, розклавши підінтегральну функцію в ряд.

> [!solution]- Розв'язок
> 1. **Ряд:** $-\ln(1-x)=\sum_{n\ge1}x^n/n$ при $0\le x<1$, тож $\frac{-\ln(1-x)}x=\sum_{n\ge1}\frac{x^{n-1}}n$.
> 2. **Члени невід'ємні й інтегровні**, $\int_0^1\frac{x^{n-1}}n\,dx=\frac1{n^2}$.
> 3. **Наслідок 4:** $\int\sum=\sum\int=\sum\frac1{n^2}=\frac{\pi^2}6<\infty$; функція інтегровна — *[[#^cor-36-series|наслідок 4]]*.
>
> **Відповідь:** $\pi^2/6$. Тест `test_cor4_positive_series_swap_dilog`.

### Задача 4. Голки: коли працює теорема Лебега

Для $f_n=n^\alpha\mathbf 1_{]0,1/n]}$ знайдіть, при яких $\alpha$ найменша мажоранта $g=\sup_nf_n$ інтегровна, і обчисліть $\int g$ при $\alpha=\frac12$ з точністю $0{,}01$.

> [!solution]- Розв'язок
> 1. **$g(x)=[1/x]^\alpha$:** на $]\frac1{k+1},\frac1k]$ досягається при $n=k$.
> 2. **Інтеграл** — ряд $\sum_kk^\alpha\bigl(\frac1k-\frac1{k+1}\bigr)=\sum_k\frac{k^{\alpha-1}}{k+1}$. Члени $\sim k^{\alpha-2}$ ⇒ збігається ⇔ $\alpha<1$.
> 3. **При $\alpha=\frac12$:** часткова сума до $10^5$ і оцінка хвоста $\sum_{k>N}k^{-3/2}\approx2/\sqrt N$ дають $\int g\approx1{,}86$.
>
> **Відповідь:** $\alpha<1$; $\int g\approx1{,}86$ при $\alpha=\frac12$. Тести `test_example2_envelope_integrable_iff_alpha_lt_1`, `test_example2_spike_integrals`.

### Задача 5. «Друкарська машинка»: явна підпослідовність

Для дуг $[H_n,H_{n+1}]$ на колі довжини 1 знайдіть перші номери $p$, для яких дуга містить $c=\frac12$, і перевірте, що $f_p(x)\to0$ для $x\ne c$.

> [!solution]- Розв'язок
> 1. **Номери:** $H_n\bmod1$ проходить коло з кроком $\frac1{n+1}$. Дуга $[H_p,H_{p+1}]$ містить $\frac12$, коли $H_p\le k+\frac12\le H_{p+1}$. Оскільки $H_n\approx\ln n+\gamma$, це $p\approx e^{k+1/2-\gamma}$: $p=1,2,6,18,50,136,\dots$ (перші два — через збіг кінця дуги $H_2=1{,}5$ з точкою).
> 2. **Збіжність поза $c$:** довжини дуг $\frac1{p+1}\to0$, і кожна містить $c$. Для $x\ne c$ дуга довжини $<|x-c|$ не може містити $x$, тож $f_p(x)=0$ для великих $p$.
>
> **Відповідь:** $p=1,2,6,18,50,136,\dots\approx e^{k+1/2-\gamma}$; $f_{p_k}\to0$ поза $c$. Тести `test_task5_typewriter_subsequence_terms`, `test_typewriter_subsequence_converges_off_c`.

### Задача 6. Портманто для $\delta_{1/n}\to\delta_0$

Міри $\delta_{1/n}$ збігаються до $\delta_0$ на неперервних функціях. Покажіть, що для н. н. знизу $f\ge0$ маємо $\liminf\int f\,d\delta_{1/n}\ge f(0)$, а для н. н. зверху — $\limsup\le$. Наведіть приклади, де нерівності строгі. Узагальніть: $\mu_n\to\mu$ на $\mathscr C(X)$, $\mu_n,\mu\ge0$ ⇒ $\liminf\int f\,d\mu_n\ge\int f\,d\mu$ для н. н. знизу $f\ge0$.

> [!solution]- Розв'язок
> 1. **Для $\delta$-мір** це означення н. н. знизу: $\liminf f(1/n)\ge\liminf_{x\to0}f(x)\ge f(0)$.
> 2. **Строгість:** $f=\chi_{]0,1[}$ (відкрита множина ⇒ н. н. знизу): $\int f\,d\delta_{1/n}=1$ для $n\ge2$, а $f(0)=0$. $g=\chi_{[-1,0]}$ (замкнена ⇒ н. н. зверху): $\int g\,d\delta_{1/n}=0<1=g(0)$. Маса «втікає» з замкненої множини і «натікає» у відкриту.
> 3. **Загальний випадок.** За теоремою 39₂ $\int f\,d\mu=\sup\{\mu(\varphi):\varphi\in\mathscr C(X),0\le\varphi\le f\}$ — *[[#^thm-39-2|теорема 39₂]]*. Для кожної такої $\varphi$: $\liminf_n\int f\,d\mu_n\ge\lim_n\mu_n(\varphi)=\mu(\varphi)$. Беремо супремум по $\varphi$.
>
> ![[an.04.04-task-portmanteau.svg]]
>
> **Відповідь:** $\liminf\int f\,d\mu_n\ge\int f\,d\mu$; для $f=\chi_{]0,1[}$ — $1>0$; для $g=\chi_{[-1,0]}$ — $0<1$. Тест `test_task_portmanteau_lsc_usc`.

### Задача 7. Середнє рівномірного руху по колу

Точка рухається по одиничному колу: $f(x)=(\cos2\pi x,\sin2\pi x)$, $x\in[0,a]$. Знайдіть середнє положення $m(a)=\frac1a\int_0^af$ і його відстань до центру. Поясніть, чому $|m(a)|<1$ для всіх $a>0$, хоча $|f|\equiv1$.

> [!solution]- Розв'язок
> 1. **Інтеграл:** $\int_0^a(\cos2\pi x,\sin2\pi x)dx=\frac1{2\pi}(\sin2\pi a,\,1-\cos2\pi a)$.
> 2. **Норма:** $|(\sin w,1-\cos w)|^2=2-2\cos w=4\sin^2\frac w2$, тож $|m(a)|=\frac{2|\sin\pi a|}{2\pi a}=\frac{|\sin\pi a|}{\pi a}$.
> 3. **Чому $<1$:** $m(a)$ лежить в замкненому диску — *[[#^cor-39-4|наслідок 4]]*, $C$ — диск. Більше: диск строго опуклий, а $f$ не стала, тож середнє не на межі. Аналітично: $|\sin t|<t$ при $t>0$.
> 4. **Нулі** — в цілих $a$: повний оберт, центр мас — у центрі.
>
> ![[an.04.04-task-arc-mean.svg]]
>
> **Відповідь:** $m(a)=\frac{(\sin2\pi a,\,1-\cos2\pi a)}{2\pi a}$, $|m(a)|=\frac{|\sin\pi a|}{\pi a}<1$. Тест `test_task7_arc_mean_formula`.

### Задача 8. Для яких $p$ функція $x^{-a}(1+x)^{-b}$ лежить в $\mathscr L^p(]0,\infty[)$?

Нехай $a\ge0$, $a+b>0$. Знайдіть усі $p\ge1$, для яких $f(x)=x^{-a}(1+x)^{-b}\in\mathscr L^p(]0,\infty[,dx)$, і обчисліть $N_p(f)$. Перевірте наслідок 4: множина таких $p$ — інтервал, а $\xi\mapsto\ln N_{1/\xi}(f)$ на ньому опукла. Конкретно: $a=0{,}25$, $b=1$.

> [!solution]- Розв'язок
> 1. **Біля нуля** $f^p\sim x^{-ap}$, інтегровна ⇔ $ap<1$. **На нескінченності** $f^p\sim x^{-(a+b)p}$, інтегровна ⇔ $(a+b)p>1$ — *порівняння зі степенями, [[#^thm-44|теорема 44]] (неперервна ⇒ вимірна)*.
> 2. **Інтервал:** $p\in\bigl]\frac1{a+b},\frac1a\bigr[\cap[1,\infty[$. Для $a=0{,}25$, $b=1$: $[1,4[$.
> 3. **Точне значення:** заміна $x=\frac t{1-t}$ дає $\int_0^\infty x^{-ap}(1+x)^{-bp}dx=B(1-ap,\,(a+b)p-1)$ — бета-функція. Біля $p=4$ перший аргумент $\to0$ і $B\to\infty$.
> 4. **Опуклість** $\ln N_{1/\xi}$ видно на графіку. Це наслідок 4: (IV, 4; 61₄) після логарифмування.
>
> ![[an.04.04-task-lp-range.svg]]
>
> **Відповідь:** $p\in]\frac1{a+b},\frac1a[\cap[1,\infty[$; для $a=\frac14$, $b=1$ — $[1,4[$, $N_p^p=B(1-\frac p4,\frac{5p}4-1)$. Тести `test_task1_lp_interval`, `test_task1_beta_formula_matches_quadrature`, `test_task1_endpoints_diverge`, `test_cor4_log_convexity`.

### Задача 9. Моменти розподілу Стьюдента

Нехай $T$ має розподіл Стьюдента з $\nu$ ступенями свободи, щільність $c_\nu(1+t^2/\nu)^{-(\nu+1)/2}$. Для яких $p$ маємо $T\in\mathscr L^p(P)$? Обчисліть $\mathbb E|T|^p$ і перевірте, що $N_p(T)$ неспадна і прямує до $\infty$ при $p\to\nu$.

> [!solution]- Розв'язок
> 1. **Хвости:** щільність $\sim|t|^{-\nu-1}$, тож $|t|^p\cdot$щільність інтегровна ⇔ $p-\nu-1<-1$ ⇔ $p<\nu$. Множина — $[1,\nu[$, відкритий справа інтервал (наслідок 4 допускає будь-який тип).
> 2. **Момент:** заміна $u=t^2/\nu$ і бета-інтеграл дають $\mathbb E|T|^p=\nu^{p/2}\frac{\Gamma(\frac{p+1}2)\Gamma(\frac{\nu-p}2)}{\sqrt\pi\,\Gamma(\frac\nu2)}$. Перевірка: $\nu=5$, $p=2$ — $\frac53=\frac\nu{\nu-2}$, дисперсія Стьюдента.
> 3. **Монотонність** $N_p=(\mathbb E|T|^p)^{1/p}$ — *[[#^cor-46-3|наслідок 3]] при $\|P\|=1$*; при $p\to\nu$ маємо $\Gamma(\frac{\nu-p}2)\to\infty$.
>
> ![[an.04.04-task-student.svg]]
>
> **Відповідь:** $T\in\mathscr L^p$ ⇔ $p<\nu$; $\mathbb E|T|^p=\nu^{p/2}\Gamma(\frac{p+1}2)\Gamma(\frac{\nu-p}2)/(\sqrt\pi\Gamma(\frac\nu2))$. Тести `test_task2_student_moment_formula`, `test_task2_student_variance_and_blowup`.

### Задача 10. Відстань від сходинки до неперервних функцій в $L^\infty$

Доведіть, що в $L^\infty([0,1],dx)$ відстань від $\chi_{[a,b]}$ ($0<a<b<1$) до підпростору класів неперервних функцій дорівнює $\frac12$ і досягається. Чому це не суперечить теоремі 49 для $p<\infty$?

> [!solution]- Розв'язок
> 1. **Нижня оцінка.** Нехай $g$ неперервна і $N_\infty(\chi-g)=c<\frac12$. На $]a-\delta,a[$ маємо $\chi=0$, тож $g\le c$ м. в. там. Неперервна функція, що м. в. на інтервалі $\le c$, має $\le c$ всюди на ньому — *множина $\{g>c\}$ відкрита, а непорожня відкрита множина має додатну міру*. Звідси $g(a)\le c$. Так само на $]a,a+\delta[$ $\chi=1$, тож $g\ge1-c$ всюди там, і $g(a)\ge1-c>\frac12>c$ — суперечність.
> 2. **Досягається:** $g^*=\frac12$ в $a,b$, лінійно до 1 всередині, 0 ззовні, зі стрибком «з'їденим» за малий час — $|\chi-g^*|\le\frac12$ всюди.
> 3. **Чому не суперечить:** у $L^p$, $p<\infty$, вузька смужка біля стрибка має малу міру, і $N_p(\chi-g)\to0$ (сходинки). В $L^\infty$ міра смужки не важить: важить лише висота, а вона $\ge\frac12$.
>
> ![[an.04.04-task-step-distance.svg]]
>
> **Відповідь:** $\operatorname{dist}_{L^\infty}(\chi_{[a,b]},\mathcal C)=\frac12$. Тест `test_task10_step_far_from_continuous`.

### Задача 11. Простори послідовностей $\ell^p$

Нехай $X=\mathbb N$ з лічильною мірою, $\ell^p=\mathscr L^p(\mathbb N)$. (а) Для $a_n=n^{-s}$, $s>0$, знайдіть множину $p\in[1,\infty]$ з $a\in\ell^p$ і обчисліть $N_p(a)$. (б) Доведіть, що $\ell^p\subset\ell^q$ і $N_q\le N_p$ при $p\le q$ — вкладення в протилежний бік порівняно з наслідком 3.

> [!solution]- Розв'язок
> 1. **(а)** $\sum n^{-sp}<\infty$ ⇔ $sp>1$; $N_\infty(a)=\sup n^{-s}=1$. Множина $p$ — $]1/s,\infty]\cap[1,\infty]$, і $N_p(a)=\zeta(sp)^{1/p}$. При $p\downarrow1/s$ маємо $\zeta\to\infty$, при $p\to\infty$ — $\zeta(sp)\to1$, $N_p\to1=N_\infty$ (теорема 50).
> 2. **(б)** Нехай $N_p(a)=1$. Тоді $|a_n|\le1$ для всіх $n$, і $|a_n|^q\le|a_n|^p$ — *$q\ge p$, $|a_n|\le1$*. Отже, $\sum|a_n|^q\le1$, тобто $N_q(a)\le1$. Однорідність дає $N_q\le N_p$ для всіх $a$.
> 3. **Чому навпаки:** лічильна міра нескінченна (наслідок 3 не працює), а кожна точка має міру 1. Тому «висоти» обмежені самою нормою, а «хвости» можуть заважати лише малим $p$. Для скінченної міри навпаки: хвостів немає, заважають висоти.
>
> ![[an.04.04-task-sequence-spaces.svg]]
>
> **Відповідь:** (а) $p\in]1/s,\infty]$, $N_p=\zeta(sp)^{1/p}$; (б) $\ell^p\subset\ell^q$ при $p\le q$. Тест `test_task11_sequence_spaces`.

### Задача 12. Розклад Гана для міри з густиною і атомами

Для $\mu=\cos x\,dx-\delta_0+2\delta_\pi$ на $X=[-\pi,\pi]$ знайдіть розклад Гана, $\mu^+$, $\mu^-$, $|\mu|$ і перевірте (IV, 4; 64): $\mu^+(X)=\sup_B\mu(B)$.

> [!solution]- Розв'язок
> 1. **Густина:** $\cos x\ge0$ на $[-\frac\pi2,\frac\pi2]$; $\int_{-\pi/2}^{\pi/2}\cos=2$, $\int_{|x|>\pi/2}\cos=-2$.
> 2. **Атоми:** у 0 вага $-1<0$, отже $0\in X^-$, хоча густина там додатна. У $\pi$ вага $2>0$, отже $\pi\in X^+$.
> 3. **Розклад:** $X^+=[-\frac\pi2,\frac\pi2]\setminus\{0\}\cup\{\pi\}$, $X^-$ — решта. Кінці $\pm\frac\pi2$ і точка $-\pi$ — вполне нульові, їх можна віднести куди завгодно.
> 4. **Частини:** $\mu^+=\cos^+dx+2\delta_\pi$, $\mu^+(X)=2+2=4$; $\mu^-=\cos^-dx+\delta_0$, $\mu^-(X)=2+1=3$; $|\mu|(X)=7$; $\mu(X)=1$.
> 5. **(64):** $\sup_B\mu(B)=\mu(X^+)=4$ — *для $B\subset X$: $\mu(B)=\mu(B\cap X^+)+\mu(B\cap X^-)\le\mu(B\cap X^+)\le\mu(X^+)$*.
>
> ![[an.04.04-task-hahn-cos.svg]]
>
> **Відповідь:** $\mu^+(X)=4$, $\mu^-(X)=3$, $|\mu|(X)=7$. Тест `test_task12_hahn_for_density_with_atoms`.

### Задача 13. Коли монотонне замикання дає σ-алгебру

Нехай $\mathscr G=\{X,\{1,2\},\{2,3\}\}$. (а) Знайдіть найменшу сім'ю, що містить $\mathscr G$ і стійка відносно різниці вкладених, для $X=\{1,2,3,4\}$ і для $X=\{1,2,3\}$. (б) Порівняйте з σ-алгеброю $\sigma(\mathscr G)$. (в) Що змінюється, якщо додати $\{2\}$?

> [!solution]- Розв'язок
> 1. **$X=\{1,2,3,4\}$:** різниці $X-\{1,2\}=\{3,4\}$, $X-\{2,3\}=\{1,4\}$, $X-X=\varnothing$. Інших вкладених пар немає: $\{1,2\}\not\subset\{2,3\}$, $\{3,4\}\not\subset\{1,2\}$… Отже, замикання — 6 множин. $\sigma(\mathscr G)$ має атоми $\{1\},\{2\},\{3\},\{4\}$, тобто 16 множин.
> 2. **$X=\{1,2,3\}$:** тепер $X-\{1,2\}=\{3\}$, $X-\{2,3\}=\{1\}$, $\{1,2\}-\{1\}=\{2\}$, і далі виходять усі 8 частин — замикання збігається з $\sigma(\mathscr G)$. Стійкість відносно $\cap$ (π-система) — достатня, але не необхідна умова.
> 3. **З $\{2\}$:** $\mathscr G\cup\{\{2\}\}$ — π-система ($\{1,2\}\cap\{2,3\}=\{2\}$), і за лемою 1 (π-λ) замикання — $\sigma(\mathscr G)$ і на 4 точках.
>
> ![[an.04.04-monotone-class.svg]]
>
> **Відповідь:** (а) 6 і 8 множин; (б) 16 і 8; (в) σ-алгебра. Тест `test_task13_monotone_class_sizes`.

## Перевірка

- [ ] Звірка: [[#^verify-p534-egorov|с. 534–536]], [[#^verify-p536-lusin|с. 536–538]], [[#^verify-p538-lebesgue|с. 538–542]], [[#^verify-p542-fatou|с. 542–547]], [[#^verify-p547-series|с. 547–551]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-33|теорема 33]], [[#^proof-lusin|Лузін]], [[#^proof-34|теорема 34]], [[#^proof-35|теорема 35]], [[#^proof-lemma-36|лема]], [[#^proof-36|теорема 36]], [[#^proof-cor-36|наслідки 0–2]], [[#^proof-cor-36-series|наслідки 3–4]], [[#^proof-37|теорема 37]], [[#^proof-38|теорема 38]].
- [ ] Прогалини: [[#^gap-lusin-def|остаточне означення вимірності]], [[#^gap-thm34|м. в. у теоремі 34]], [[#^gap-families|сім'ї]], [[#^gap-fatou-name|назва «Фату»]], [[#^gap-thm37|«=» в (IV, 4; 34)]].
- [ ] Наші доповнення: контрприклади в таблиці (зокрема телескопічний ряд), вправи 1–5, задачі 1–5, застосування.
- [ ] Частина 2 — звірка: [[#^verify-p551-thm39|с. 551–555]], [[#^verify-p555-lsc|с. 555–561]].
- [ ] Частина 2 — доведення: [[#^proof-39|теорема 39]], [[#^proof-cor-39-4|наслідок 4]], [[#^proof-lsc-borel|борелівість н. н. знизу]], [[#^proof-39-2|теорема 39₂]], [[#^proof-39-3|теорема 39₃]], [[#^proof-39-4|теорема 39₄]].
- [ ] Частина 2 — прогалини: [[#^gap-39-2|умова $\varphi_k\le1$]], [[#^gap-sigma-compact|простори, не зліченні на нескінченності]]; вправа 8(в) — доведення без замкненості в $\mathbb R^n$.
- [ ] Частина 3 — звірка: [[#^verify-p561-lp|с. 561–567]], [[#^verify-p567-holder|с. 567–572]], [[#^verify-p568-conjugate|$p'$ на с. 568]].
- [ ] Частина 3 — доведення: [[#^proof-40|теорема 40]], [[#^proof-41-42|теореми 41–42]], [[#^proof-43|теорема 43]], [[#^proof-44|теорема 44]], [[#^proof-46|теорема 46]], [[#^proof-46-3|наслідок 3]], [[#^proof-rem-46|зауваження 3°]], [[#^proof-46-4|наслідок 4]].
- [ ] Частина 3 — прогалини: [[#^gap-lp-not-integrable|«інтегровність гарантована»]], [[#^gap-numbering|подвійний номер (IV, 4; 61₂)]].
- [ ] Частина 4 — звірка: [[#^verify-p572-linf|с. 572–578]].
- [ ] Частина 4 — доведення: [[#^proof-47|теорема 47]], [[#^proof-48-49|теореми 48–49]], [[#^proof-linf|властивості $N_\infty$]], [[#^proof-linf-uniform|збіжність у $\mathscr L^\infty$]], [[#^proof-50|теорема 50]].
- [ ] Частина 4 — прогалини: [[#^gap-thm48-norm|норма інтеграла = 1]], [[#^gap-thm50|пропуски в теоремі 50]].
- [ ] Частина 5 — звірка: [[#^verify-p578-borel|с. 578–590]].
- [ ] Частина 5 — доведення: [[#^proof-mc-1|лема 1]], [[#^proof-mc-2|леми 2–3 і теорема $50_2$]], [[#^proof-50-3|теорема $50_3$]], [[#^proof-50-4|теорема $50_4$]], [[#^proof-50-5|теорема $50_5$]], [[#^proof-disjoint|диз'юнктні міри]].
- [ ] Частина 5 — прогалини: [[#^gap-50-4|дрібниці в $50_4$]].

## Відкриті питання

- #q Чи справджується властивість Лузіна для неметризовного $F$ у сенсі прообразів борелівських множин? Шварц каже, що ні. Варто знайти контрприклад (можливо, $F=\{0,1\}^{\mathbb R}$).
- #q Теорема Віталі (рівномірна інтегровність) — точна умова для $\int f_n\to\int f$ на просторі скінченної міри. У Шварца її немає. Чи варто додати як вправу після $L^1$ (частина 2)?
- #q Формула (IV, 4; 40) як означення — це підхід Бурбакі / Даніеля. Чи варто після §04.04 зробити окрему нотатку-порівняння «Шварц — Бурбакі — Каратеодорі — Даніель»?
- #q Наслідок 4 — найпростіший випадок інтерполяції Ріса — Торіна (для оператора тотожності). Чи варто після $L^p$ і $L^\infty$ (частина 4) дати формулювання Ріса — Торіна як задачу?
- #q Теорема 50 у Шварца — лише для $f$ зі значеннями в банаховому $\vec F$ і мір Радона. Чи варто записати в Lean неперервність $p\mapsto\|f\|_p$ (у mathlib є лише окремі шматки: монотонність і граничний перехід $p\to\infty$)?
- #q Шварц будує борелівське продовження через $L$-неперервність, а сучасні курси — через знакові міри на σ-алгебрі (теорема Каратеодорі). Чи варто окремою нотаткою-поняттям порівняти дві мови (мера Радона ↔ регулярна борелівська міра, теорема Ріса — Маркова)?
- #q Для векторних мір у нескінченновимірному $\vec E$ умова продовжуваності — це «слабка компактність» (теорема Бартла — Данфорда — Шварца). Чи потрібна вона далі в курсі?
