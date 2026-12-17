---
type: section
node: an.04.04
src: "schwartz-1 с. 534–590"
created: 2026-12-17
tags: [section]
---

# §04.04 Теорема Лебега про збіжність. Простір L¹

*Lebesgue convergence theorem. The space L¹* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.03 Extension of a positive measure. Lebesgue theory|§04.03]]

Джерело: Шварц, т. 1, с. 534–590. Сторінки: `uv run mathkit section an.04.04 --render`. Параграф довгий (57 с.), тож нотатка пишеться частинами. **Частина 1** (с. 534–551) — граничні теореми: Єгоров, Лузін, Лебег, «Фату» (монотонна збіжність), ряди, підпослідовності. Далі — характеристика інтегровних функцій (с. 551), простори $\mathscr L^p$ (с. 561–578), знакозмінні міри (с. 578).

> [!en] In a nutshell
> The payoff of Lebesgue theory: **limits commute with integrals** under mild conditions.
> - **Egorov (Theorem 33):** a.e. convergence on a compact $K$ is uniform off a set of arbitrarily small measure. "Null" is not enough ($\mathbf 1_{]0,1/n[}$), and compactness is needed ($\mathbf 1_{[n,\infty[}$).
> - **Lusin property (corollary):** $f$ into a metrizable separable space is measurable ⇔ on each compact $K$ it is continuous off a set of measure $\le\delta$. Schwartz makes this the *definitive* definition of measurability for arbitrary topological targets.
> - **Lebesgue (Theorems 34–35, dominated convergence):** $f_n\to f$ a.e., $\|f_n\|\le g$ with $g$ integrable ⇒ $f$ integrable, $\int f_n\to\int f$, even $\int\|f-f_n\|\to0$. The majorant cannot be dropped: spikes $n^\alpha\mathbf 1_{]0,1/n]}$ with $\alpha=1$.
> - **"Fatou" (Theorem 36) = today's monotone convergence (Beppo Levi):** for increasing $f_n\ge0$, $\lim\int^*f_n=\int^*f$ — for *upper* integrals, no measurability needed. Corollaries: continuity from below of outer measure for *arbitrary* sets, monotone sequences of integrable functions, $\int^*\sum u_n\le\sum\int^*u_n$, and $\int\sum u_n=\sum\int u_n$ for $u_n\ge0$.
> - **Theorem 37:** if $\sum\int^*\|u_n\|<\infty$, the series converges absolutely a.e. and can be integrated term by term (Banach-valued).
> - **Theorem 38:** an approximating ($L^1$-convergent) sequence has a subsequence converging a.e.; the whole sequence need not converge anywhere (the "typewriter").

## Навіщо цей розділ

Інтеграл Рімана погано дружить із границями. Щоб написати $\lim\int f_n=\int\lim f_n$, потрібна рівномірна збіжність, а її в живих задачах майже ніколи немає. $x^n$ на $[0,1]$ збігається до нуля всюди, крім однієї точки, але не рівномірно. Перестановка похідної й інтеграла, почленне інтегрування ряду, неперервність перетворення Фур'є — усе це граничні переходи під знаком інтеграла.

Теорія Лебега будувалася саме заради цього. Єгоров каже, що поточкова збіжність «майже рівномірна». Звідси теорема Лебега: досить поточкової збіжності майже скрізь і однієї інтегровної мажоранти. Для монотонних послідовностей не треба навіть мажоранти. Сьогодні це звичайні інструменти ймовірності (математичне сподівання — інтеграл), Фур'є-аналізу і ML (градієнт від сподівання втрат).

Що варто винести:
1. Єгоров: на компакті м. в. збіжність = рівномірна поза множиною малої міри (але не нульової).
2. Лебег: м. в. збіжність + інтегровна мажоранта ⇒ $\int\|f-f_n\|\to0$.
3. Монотонна збіжність працює без мажоранти і навіть для верхніх інтегралів. Для спадних послідовностей вона хибна.
4. $\sum\int\|u_n\|<\infty$ ⇒ ряд можна інтегрувати почленно.
5. Збіжність у середньому не дає поточкової, лише підпослідовність, що збігається м. в.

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

## Застосування

### Machine learning і Scientific ML

> [!ml] Градієнт від сподівання
> Навчання — це мінімізація $L(\theta)=\mathbb E_x\,\ell(\theta,x)$. Стохастичний градієнт $\nabla_\theta\ell(\theta,x)$ — незміщена оцінка $\nabla L$ лише тоді, коли $\nabla\mathbb E=\mathbb E\nabla$. Це теорема Лебега для різницевих відношень: потрібна інтегровна мажоранта $\sup_\theta\|\nabla_\theta\ell(\theta,x)\|\le g(x)$ (наприклад, ліпшицевість по $\theta$ з інтегровною константою). Для порогових втрат і дискретних рішень мажоранти немає (задача 2). Тоді поточковий градієнт нульовий, а градієнт сподівання ні. Звідси REINFORCE / score-function оцінки, репараметризаційний трюк, straight-through і згладжування сходинок.

> [!app] Scientific ML: збіжність у середньому і поточково
> PINN, нейрооператори й метод Гальоркіна мінімізують інтегральний залишок, тобто дають збіжність у $L^1$ чи $L^2$. Теорема 38 каже, що звідси випливає лише збіжність **підпослідовності** майже скрізь, а «друкарська машинка» — що весь ряд наближень може не збігатися ніде. Для точкових оцінок (тиск у точці, максимум напруження) потрібна сильніша норма ($L^\infty$, $H^s$ з теоремою вкладення). Теорема Єгорова — компроміс: поза малою множиною збіжність рівномірна. Тому похибку моделі звітують «на 99 % області».

### Ймовірність

> [!app] Сподівання і граничні теореми
> $\mathbb E X=\int X\,dP$, тож усі теореми параграфа — про сподівання. Мажорована збіжність: $X_n\to X$ м. н. і $|X_n|\le Y$, $\mathbb EY<\infty$ ⇒ $\mathbb EX_n\to\mathbb EX$. Монотонна збіжність дає $\mathbb E\sum X_n=\sum\mathbb EX_n$ для $X_n\ge0$, а звідси — **лема Бореля — Кантеллі**: $\sum P(A_n)<\infty$ ⇒ м. н. відбувається лише скінченна кількість $A_n$ (вправа 2). Теорема 38 — класичне «збіжність за ймовірністю ⇒ м. н. збіжна підпослідовність». Похідні характеристичної функції $\varphi^{(k)}(t)=\mathbb E[(iX)^ke^{itX}]$ при $\mathbb E|X|^k<\infty$ — диференціювання під інтегралом (задача 1).

### Фізика і сигнали

> [!app] Інтеграли з параметром
> Перетворення Фур'є $\hat f(\xi)=\int f(x)e^{-i\xi x}dx$ неперервне для $f\in L^1$: $|f(x)e^{-i\xi x}|\le|f(x)|$ — мажоранта, і зауваження про сім'ї з параметром дає неперервність (вправа 1). Звідси ж похідні $\hat f$ при $xf\in L^1$ і класичне $\widehat{e^{-x^2}}=\sqrt\pi e^{-\xi^2/4}$ (задача 1). У фізиці так обґрунтовують диференціювання потенціалів під інтегралом (сила $=-\nabla\int\rho(y)/|x-y|\,dy$) і почленне інтегрування рядів збурень.

### CS і бази даних

> [!app] Аналіз алгоритмів і потокові оцінки
> Очікуваний час рандомізованого алгоритму — сума ряду $\sum P(T>n)$ (монотонна збіжність, наслідок 4). Потокові оцінки (HyperLogLog, sketch-структури) — середні, і граничні переходи під сподіванням обґрунтовують теореми 35–36. «Друкарська машинка» — модель сканування з циклом: середнє навантаження на сектор $\to0$, але кожен сектор відвідується безліч разів. Звідси відмінність «середньої» і «гарантованої» затримки.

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

> [!verify] Термінологія
> Зі скану: «теорема Егорова», «свойство Лузина», «частная теорема Лебега», «общая теорема Лебега», «теорема Фату», «верхнюю огибающую», «неравенство счетной выпуклости». Назви «мажорована збіжність», «друкарська машинка» — сучасні, у Шварца їх немає.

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

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/LebesgueConvergence.lean`
> - теорема 33: `Atlas.An0404.egorov` (mathlib — для множини скінченної міри);
> - наслідок 0 теореми 36: `Atlas.An0404.outer_from_below` — для довільних множин;
> - теорема 35 і приклад 1°: `Atlas.An0404.dominated`, `Atlas.An0404.pow_integral`, `Atlas.An0404.pow_integral_tendsto`;
> - теорема 36 і лема Фату: `Atlas.An0404.monotone_conv`, `Atlas.An0404.fatou`;
> - наслідок 4 і теорема 37: `Atlas.An0404.tsum_lintegral`, `Atlas.An0404.integral_series`;
> - теорема 38: `Atlas.An0404.subseq_ae`.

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

## Перевірка

- [ ] Звірка: [[#^verify-p534-egorov|с. 534–536]], [[#^verify-p536-lusin|с. 536–538]], [[#^verify-p538-lebesgue|с. 538–542]], [[#^verify-p542-fatou|с. 542–547]], [[#^verify-p547-series|с. 547–551]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-33|теорема 33]], [[#^proof-lusin|Лузін]], [[#^proof-34|теорема 34]], [[#^proof-35|теорема 35]], [[#^proof-lemma-36|лема]], [[#^proof-36|теорема 36]], [[#^proof-cor-36|наслідки 0–2]], [[#^proof-cor-36-series|наслідки 3–4]], [[#^proof-37|теорема 37]], [[#^proof-38|теорема 38]].
- [ ] Прогалини: [[#^gap-lusin-def|остаточне означення вимірності]], [[#^gap-thm34|м. в. у теоремі 34]], [[#^gap-families|сім'ї]], [[#^gap-fatou-name|назва «Фату»]], [[#^gap-thm37|«=» в (IV, 4; 34)]].
- [ ] Наші доповнення: контрприклади в таблиці (зокрема телескопічний ряд), вправи 1–5, задачі 1–5, застосування.

## Відкриті питання

- #q Чи справджується властивість Лузіна для неметризовного $F$ у сенсі прообразів борелівських множин? Шварц каже, що ні. Варто знайти контрприклад (можливо, $F=\{0,1\}^{\mathbb R}$).
- #q Теорема Віталі (рівномірна інтегровність) — точна умова для $\int f_n\to\int f$ на просторі скінченної міри. У Шварца її немає. Чи варто додати як вправу після $L^1$ (частина 2)?
