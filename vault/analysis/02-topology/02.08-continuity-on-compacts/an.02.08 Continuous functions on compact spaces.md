---
type: section
node: an.02.08
src: "schwartz-1 с. 79–88"
created: 2026-12-15
tags: [section]
---

# §02.08 Неперервні функції на компактах

*Continuous functions on compact spaces* · 2. Топологія · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.02.07 Compact spaces. Elementary properties|§02.07]]

Джерело: Шварц, т. 1, с. 79–88. Сторінки: `uv run mathkit section an.02.08 --render`.

> [!en] In a nutshell
> The continuous image of a compact space is compact (Theorem 28). Hence a continuous bijection from a compact space onto a (Hausdorff) space is a homeomorphism, and a real continuous function on a nonempty compact attains its maximum and minimum (Theorem 29, proved three ways). Corollaries: such a function is bounded, and if positive it is bounded below by some $\delta>0$, even on a neighbourhood of the compact. Applications: the distance $a\mapsto d(a,F)$ is 1-Lipschitz (II, 8; 1); nearest points exist when closed balls are compact; a compact and a disjoint closed set are at positive distance. D'Alembert's theorem (fundamental theorem of algebra) follows from the minimum of $|P|$ plus a local descent argument (Theorem 30). Upper semicontinuous functions attain their maximum on compacts (Theorem 30₂). Uniform continuity (II, 8; 7) is a metric notion; Hölder and Lipschitz maps are uniformly continuous; and every continuous map on a compact metric space is uniformly continuous (Theorem 31, Heine–Cantor).

## Навіщо цей розділ

У §02.07 компактність була властивістю простору. Тут вона починає працювати на функції, і з'являються теореми, якими прикладна математика користується щодня, часто не називаючи їх. «Неперервна функція на відрізку досягає максимуму» — це теорема 29. «Функція на сітці не дуже відрізняється від функції всюди» — це рівномірна неперервність з теореми 31. «Найближча точка множини існує» — застосування на с. 83.

Механізм один: компактність перетворює нескінченну кількість локальних умов на скінченну. Неперервність у точці дає своє $\eta$ біля кожної точки; компактність дозволяє вибрати скінченно багато точок і взяти найменше $\eta$. Звідси і рівномірна неперервність (одне $\eta$ для всіх), і відокремленість від нуля (одне $\delta$ для всіх), і максимум.

Окрема перлина — доведення основної теореми алгебри за Д'Аламбером. Воно цілком аналітичне: компактність дає мінімум $|P|$, а локальний аналіз показує, що в мінімумі $|P|=0$. Цей самий хід — «спершу існування мінімуму з компактності, потім необхідна умова в точці мінімуму» — головний метод варіаційного числення й оптимізації.

Що варто винести:
1. Неперервний образ компакта — компакт; неперервна бієкція компакта — гомеоморфізм.
2. Теорема Вейєрштрасса про екстремум і її наслідки (обмеженість, $f\ge\delta>0$).
3. Відстань до множини: 1-ліпшицевість, існування найближчої точки, $d(K,F)>0$.
4. Д'Аламбер як «мінімум + спуск».
5. Рівномірна неперервність, Гельдер/Ліпшиць, Гейне–Кантор.

## Розбір

### Образ компакта (с. 79–80) · *Continuous image of a compact*

> [!thm] Теорема 28 · с. 79 · *The continuous image of a compact space is compact*
> Якщо $f:E\to F$ неперервне і $E$ компактний, то $f(E)$ (з індукованою топологією) компактний.
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]]

^thm-image-compact

> [!proof]- Доведення
> 1. Нехай $\mathcal R=(\mathcal V_i)$ — покриття $f(E)$ відкритими множинами. Прообрази $f^{-1}(\mathcal V_i)$ відкриті — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]].*
> 2. Вони покривають $E$: $f(x)\in f(E)$ лежить у деякому $\mathcal V_i$, тож $x\in f^{-1}(\mathcal V_i)$.
> 3. $E$ компактний: вистачає $f^{-1}(\mathcal V_1),\dots,f^{-1}(\mathcal V_n)$ — *[[an.02.07 Compact spaces. Elementary properties#^def-compact|означення]].*
> 4. Тоді $\mathcal V_1,\dots,\mathcal V_n$ покривають $f(E)$: для $y=f(x)$ точка $x$ лежить у деякому $f^{-1}(\mathcal V_k)$, тож $y\in\mathcal V_k$.
>
> Lean: `Atlas.An0208.image_compact`.

> [!cor] Неперервна бієкція компакта · с. 80 · *Continuous bijection from a compact is a homeomorphism*
> Неперервна бієкція $f$ компактного простору $E$ на (гаусдорфів) топологічний простір $F$ — гомеоморфізм.
>
> *Спирається на:* [[#^thm-image-compact|теорема 28]] · [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]] · [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism|теорема 11]]

^cor-homeo

> [!proof]- Доведення
> 1. Замкнена $A\subset E$ компактна — *[[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]]*; $f(A)$ компактна — *[[#^thm-image-compact|теорема 28]]*; отже, замкнена в $F$ — *[[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]].*
> 2. Бієкція, неперервна й замкнена (переводить замкнені в замкнені), — гомеоморфізм: $(f^{-1})^{-1}(A)=f(A)$ замкнена — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism|теорема 11]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed|теорема 8]].*
>
> Lean: `Atlas.An0208.homeoOfBij`.

Без компактності це хибно: $t\mapsto(\cos t,\sin t)$ — неперервна бієкція $[0,2\pi[$ на коло, але не гомеоморфізм (§02.03). Коло компактне, а $[0,2\pi[$ — ні, і обернене відображення «рве» коло в точці $(1,0)$.

Шварц застерігає: **прообраз** компакта компактним бути не мусить. Стале відображення некомпактного $E$ в точку $b$ має прообраз $\{b\}$ — весь $E$ (`Atlas.An0208.preimage_not_compact`). Корисно тримати в голові таку асиметрію:

| | відкриті | замкнені | компактні |
|---|---|---|---|
| прообраз при неперервному $f$ | відкритий | замкнений | — |
| образ при неперервному $f$ | — | — | компактний |

Якщо ж $E$ компактний, то $f$ переводить і замкнені множини в замкнені: замкнене в компакті компактне, його образ компактний, а отже, замкнений.

> [!verify] с. 79–80, теорема 28 і наслідок
> Звір: доведення теореми 28 («прообраз $f^{-1}(\{y\})$ не пуст»); наслідок «всякая непрерывная биекция компактного пространства $E$ на топологическое пространство $F$ является гомеоморфизмом»; зауваження про прообраз компакта і підсумок «прообразы открытых (или замкнутых)… образы компактных частей компактны».

^verify-p79-thm28

### Екстремуми (с. 81–82) · *Extreme value theorem* → [[Supremum and infimum]]

> [!thm] Теорема 29 (Вейєрштрасс) · с. 81 · *Extreme value theorem*
> Неперервне відображення непорожнього компактного простору в $\overline{\mathbb R}$ досягає свого максимуму і мінімуму.
>
> *Спирається на:* [[#^thm-image-compact|теорема 28]] · [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]] · [[an.01.04 Order relations#^prop-extended-complete|sup у ℝ̄]] · [[an.02.07 Compact spaces. Elementary properties#^cor-nested|наслідок 2 теореми 20]] · [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass|теорема 25]]

^thm-extreme-value

Шварц дає три доведення й радить розібрати кожне: вони показують три обличчя компактності.

> [!proof]- Доведення 1: образ компактний
> 1. $f(E)$ — непорожній компакт в $\overline{\mathbb R}$ — *[[#^thm-image-compact|теорема 28]]* — тож замкнений — *[[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]].*
> 2. Непорожня частина $\overline{\mathbb R}$ має точну верхню межу $M$, і $M$ — точка замикання цієї частини — *[[an.01.04 Order relations#^prop-extended-complete|теорема 2 гл. I у формі для ℝ̄]].*
> 3. $f(E)$ замкнена, тож $M\in f(E)$: $M=f(c)$ — максимум.

> [!proof]- Доведення 2: вкладені замкнені множини
> 1. $M=\sup f$, $M_n\uparrow M$, $M_n<M$. $F_n=\{x:M_n\le f(x)\le M\}=f^{-1}([M_n,M])$.
> 2. $F_n\ne\varnothing$ — *$M_n<\sup f$, [[an.01.04 Order relations#^def-supremum|означення sup]]*; $F_n$ замкнені — *прообраз замкненого, [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed|теорема 8]]*; спадні.
> 3. $\bigcap F_n\ne\varnothing$ — *[[an.02.07 Compact spaces. Elementary properties#^cor-nested|наслідок 2 теореми 20]]* — і в будь-якій її точці $f=M$.

![[an.02.08-max-anim.webp]]

> [!proof]- Доведення 3: Больцано–Вейєрштрасс (для метризовного $E$)
> 1. Для кожного $n$ є $x_n$ з $M_n\le f(x_n)\le M$.
> 2. Підпослідовність $x_{p_n}\to a$ — *[[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass|теорема 25]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence|теорема 24]].*
> 3. $f(x_{p_n})\to f(a)$ — *[[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity|теорема 16]]*; і $M_{p_n}\le f(x_{p_n})\le M$, тож $f(x_{p_n})\to M$. Отже, $f(a)=M$.
>
> Lean: `Atlas.An0208.attains_max`, `Atlas.An0208.attains_min`.

> [!cor] Наслідки 1 і 2 · с. 82 · *Boundedness, bound away from zero*
> 1. Дійсна неперервна функція на компакті $E$ обмежена. Якщо $f(x)>0$ всюди, то $f(x)\ge\delta$ для деякого $\delta>0$.
> 2. Нехай $f$ — дійсна неперервна функція на метричному $E$, $K\subset E$ — компакт. Тоді є окіл $K$, на якому $f$ обмежена. Якщо $f>0$ на $K$, то є $\delta>0$ і окіл $K$, на якому $f\ge\delta$.
>
> *Спирається на:* [[#^thm-extreme-value|теорема 29]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]]

^cor-bounded

> [!proof]- Доведення
> 1. Максимум $M=f(a)<+\infty$ — *[[#^thm-extreme-value|теорема 29]], значення в $\mathbb R$* — тож $f\le M$; так само знизу. Якщо $f>0$, мінімум $\delta=f(b)>0$.
> 2. $f(K)\subset\,]-M,M[$ для деякого $M$ (п. 1), тож $K\subset f^{-1}(]-M,M[)$ — відкрита множина, окіл $K$ — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]].*
> 3. Якщо $f>0$ на $K$, то $f\ge\delta'$ на $K$ (п. 1). При $\delta=\delta'/2$ маємо $K\subset f^{-1}(]\delta,+\infty[)$ — відкритий окіл $K$, де $f\ge\delta$.
>
> Lean: `Atlas.An0208.pos_bound`.

![[an.02.08-extrema.svg]]

Зауваження Шварца — контрприклади на умови. **Неперервність потрібна:** $f(x)=1/x$ на $]0,1]$, $f(0)=0$ скінченна в кожній точці компакта $[0,1]$, але необмежена. **Компактність потрібна:** $x$ на $\mathbb R$ необмежена, а $\arctan x$ обмежена, але не досягає $\sup=\pi/2$ (`Atlas.An0208.arctan_no_max`). Точка максимуму не мусить бути єдиною: стала функція.

> [!verify] с. 81–82, теорема 29 і наслідки
> Звір: формулювання «в $\overline{\mathbb R}$ достигает своего максимума и минимума»; посилання «теорема 2 гл. I (измененной так, как указано на стр. 26)»; друге доведення через $F_n=\{x:M_n\le f(x)\le M\}$; третє — через $x_{p_n}$; наслідок 2 з $\delta=\delta'/2$; приклад $1/x$ на $[0,1]$.

^verify-p81-thm29

### Відстань до множини (с. 82–84) · *Distance to a set*

Для метричного $E$, частини $F$ і точки $a$ **відстань** $d(a,F)=\inf_{x\in F}d(a,x)\ge0$. Для замкненої $F$: $d(a,F)=0$ ⇔ $a\in F$. Справді, якщо $a\notin F$ і $d(a,F)=0$, то кожна куля з центром $a$ містить точки $F$, тож $a$ — точка замикання $F$ і, через замкненість, $a\in F$.

> [!prop] Відстань до множини 1-ліпшицева · с. 83 · (II, 8; 1)
> $$|d(a',F)-d(a,F)|\le d(a,a').\qquad\text{(II, 8; 1)}$$
> Зокрема, $a\mapsto d(a,F)$ неперервна (і навіть рівномірно).
>
> *Спирається на:* [[an.02.01 Metric spaces. Elementary examples#^def-metric|нерівність трикутника]] · [[an.01.04 Order relations#^def-supremum|inf]]

^prop-distance-lipschitz

> [!proof]- Доведення
> 1. Для $\delta>0$ є $x\in F$ з $d(a,x)\le d(a,F)+\delta$ — *властивість inf.*
> 2. $d(a',F)\le d(a',x)\le d(a,x)+d(a,a')\le d(a,F)+d(a,a')+\delta$ — *нерівність трикутника.*
> 3. $\delta$ довільне: $d(a',F)\le d(a,F)+d(a,a')$. Міняючи ролями $a$ і $a'$, маємо (II, 8; 1).
>
> Lean: `Atlas.An0208.infDist_lipschitz`, `Atlas.An0208.infDist_zero_iff`.

![[an.02.08-distance-function.svg]]

> [!prop] Найближча точка · с. 83 · *Existence of a nearest point*
> Якщо всі замкнені кулі $E$ компактні (наприклад, $E$ — скінченновимірний нормований простір) і $F$ замкнена непорожня, то для кожної $a$ є $c\in F$ з $d(a,c)=d(a,F)$.
>
> *Спирається на:* [[#^prop-distance-lipschitz|(II, 8; 1)]] · [[#^thm-extreme-value|теорема 29]] · [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]] · [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact|теорема 23]]

^prop-nearest-point

> [!proof]- Доведення
> 1. $d=d(a,F)$; $B$ — замкнена куля радіуса $d+1$ з центром $a$, компакт за умовою. $B\cap F$ — замкнена частина компакта, тож компакт — *[[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]]* — і непорожня (є точки $F$ на відстані $<d+1$).
> 2. $x\mapsto d(a,x)$ неперервна — *[[an.02.06 Product topology#^thm-distance-continuous|теорема 17₂]]* — і досягає мінімуму на $B\cap F$ в деякій $c$ — *[[#^thm-extreme-value|теорема 29]].*
> 3. Для $x\in F\setminus B$: $d(a,x)>d+1>d(a,c)$. Отже, $d(a,c)\le d(a,x)$ для всіх $x\in F$, тобто $d(a,c)=d$.
>
> Lean: `Atlas.An0208.nearest_point`.

Звідси дві корисні оцінки для двох замкнених $F_1,F_2$ з $d(F_1,F_2)=\inf_{x_1\in F_1,x_2\in F_2}d(x_1,x_2)$.

> [!prop] Відстань між множинами · с. 84 · *Distance between a compact and a closed set*
> Якщо $F_1$ компактна, $F_2$ замкнена і $F_1\cap F_2=\varnothing$, то $d(F_1,F_2)>0$. Якщо до того ж замкнені кулі $E$ компактні, ця межа досягається: $d(F_1,F_2)=d(c_1,c_2)$. Зокрема, для відкритої $\Omega\supset K$ (компакт) $d(K,\complement\Omega)>0$.
>
> *Спирається на:* [[#^prop-distance-lipschitz|(II, 8; 1)]] · [[#^thm-extreme-value|теорема 29]] · [[#^prop-nearest-point|найближча точка]]

^prop-set-distance

> [!proof]- Доведення
> 1. $d=\inf_{x_1\in F_1}d(x_1,F_2)$, а $x_1\mapsto d(x_1,F_2)$ неперервна — *[[#^prop-distance-lipschitz|(II, 8; 1)]]* — і $>0$ на $F_1$ (бо $F_2$ замкнена і $F_1\cap F_2=\varnothing$).
> 2. На компакті $F_1$ вона досягає мінімуму $d(c_1,F_2)>0$ — *[[#^thm-extreme-value|теорема 29]].*
> 3. Якщо кулі компактні, $d(c_1,F_2)=d(c_1,c_2)$ для деякої $c_2\in F_2$ — *[[#^prop-nearest-point|найближча точка]].*

Без компактності — ні: гілка гіперболи $xy=4$ і її асимптота $Ox$ замкнені, не перетинаються, а $d=0$ і не досягається (задача 5).

> [!verify] с. 82–84, відстань до множини
> Звір: означення $d(a,F)$ як «точная нижняя грань расстояний»; (II, 8; 1); кулю $B$ радіуса $d+1$; приклад «гиперболы и ее асимптоты»; твердження про $\Omega$ і $d(K,\complement\Omega)>0$.

^verify-p82-distance

### Теорема Д'Аламбера (с. 84–85) · *Fundamental theorem of algebra*

> [!thm] Теорема 30 (Д'Аламбер) · с. 84 · *Fundamental theorem of algebra*
> Кожен многочлен степеня $m$ з комплексними коефіцієнтами має $m$ комплексних коренів (з урахуванням кратності).
>
> *Спирається на:* [[#^thm-extreme-value|теорема 29]] · [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact|теорема 23 (круг — компакт)]] · [[al.01.03 Rings and fields|поле ℂ]]

^thm-dalembert

Досить показати, що многочлен степеня $m\ge1$ має хоча б один корінь $a$. Тоді $P(z)=(z-a)Q(z)$ з $\deg Q=m-1$, і далі індукція.

> [!proof]- Доведення
> 1. Нехай $P(z)=a_0+a_1z+\dots+a_mz^m$ (II, 8; 2), $a_m\ne0$, не має коренів.
> 2. **Мінімум $|P|$ існує.** $|P(z)|\to+\infty$ при $|z|\to\infty$, тож є $R$ з $|P(z)|\ge|P(0)|$ при $|z|\ge R$. На компакті $|z|\le R$ неперервна $|P|$ досягає мінімуму $\mu$ у деякій $z_0$ — *[[#^thm-extreme-value|теорема 29]].* Оскільки $\mu\le|P(0)|$, це мінімум на всій $\mathbb C$, і $\mu>0$ (коренів немає).
> 3. **Тейлор у $z_0$:** $P(z)=P(z_0)+c_k(z-z_0)^k+c_{k+1}(z-z_0)^{k+1}+\dots+c_m(z-z_0)^m$ (II, 8; 3), де $c_k$ — перший ненульовий коефіцієнт після сталого ($k\ge1$; він є, бо $P$ не стала).
> 4. **Мале коло.** Виберемо $\rho$ таке мале, що на колі $\Gamma=\{|z-z_0|=\rho\}$ хвіст менший за головний член: $|c_{k+1}(z-z_0)^{k+1}+\dots|<|c_k|\rho^k$ (II, 8; 4), і ще $|c_k|\rho^k<\mu$ — *хвіст має порядок $\rho^{k+1}$.*
> 5. **Обертання.** Коли $z$ пробігає $\Gamma$, $c_k(z-z_0)^k$ пробігає коло радіуса $|c_k|\rho^k$ навколо 0 (обходячи його $k$ разів), а $P(z_0)+c_k(z-z_0)^k$ — коло навколо $P(z_0)$. Тож є $z_1\in\Gamma$, де ця точка лежить на відрізку $[0,P(z_0)]$:
> $$|P(z_0)+c_k(z_1-z_0)^k|=\mu-|c_k|\rho^k.\qquad\text{(II, 8; 5)}$$
> 6. **Оцінка:** $|P(z_1)|\le|P(z_0)+c_k(z_1-z_0)^k|+|\text{хвіст}|<(\mu-|c_k|\rho^k)+|c_k|\rho^k=\mu$ (II, 8; 6) — *нерівність трикутника, (II, 8; 4).* Це суперечить мінімальності $\mu$.
>
> Lean: `Atlas.An0208.dalembert`.

![[an.02.08-dalembert.svg]]

Доведення конструктивне наполовину: кроки 3–6 — це алгоритм спуску, що з будь-якої точки з $P\ne0$ зменшує $|P|$. Критичні точки ($P'(z_0)=0$, $k\ge2$) його не зупиняють: напрям спуску тоді просто обертається на $\pi/k$. Неконструктивний лише крок 2 — існування мінімуму з компактності.

> [!verify] с. 84–85, теорема 30
> Звір: (II, 8; 2) $P(z)=a_0+a_1z+\dots+a_mz^m$; (II, 8; 3) — розклад Тейлора з $c_k$; (II, 8; 4) $|c_{k+1}(z-z_0)^{k+1}+\dots+c_m(z-z_0)^m|<|c_k(z-z_0)^k|=|c_k|\rho^k$; умову $|c_k|\rho^k<\mu$; (II, 8; 5) $=\mu-|c_k|\rho^k$; (II, 8; 6).

^verify-p84-dalembert

### Напівнеперервність (с. 85–86) · *Semicontinuity*

> [!def] Напівнеперервна функція · с. 85 · *Upper / lower semicontinuous*
> $f:E\to\overline{\mathbb R}$ **напівнеперервна зверху** в $a$, якщо для кожного $b_1>f(a)$ є окіл $\mathcal V'$ точки $a$, на якому $f\le b_1$. **Напівнеперервна знизу** — якщо для кожного $b_2<f(a)$ є окіл, на якому $f\ge b_2$. $f$ неперервна ⇔ вона напівнеперервна і зверху, і знизу.
>
> *Спирається на:* [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|неперервність]] · [[an.02.04 Metric spaces and topological spaces#^def-extended-line|ℝ̄]]

^def-semicontinuous

> [!thm] Теорема 30₂ · с. 86 · *Semicontinuous functions attain extrema*
> Напівнеперервна зверху (знизу) функція на компактному просторі досягає на ньому максимуму (мінімуму).
>
> *Спирається на:* [[#^def-semicontinuous|напівнеперервність]] · [[an.02.07 Compact spaces. Elementary properties#^def-compact|компактність]]

^thm-usc-max

> [!proof]- Доведення (через покриття — «доведення Гейне–Бореля–Лебега» теореми 29)
> 1. $M=\sup f\in\overline{\mathbb R}$. Нехай максимум не досягається: $f(x)<M$ для всіх $x$.
> 2. Для кожного $x$ візьмемо $0<\varepsilon_x<M-f(x)$. За напівнеперервністю зверху є відкритий окіл $\mathcal V_x$, на якому $f\le M_x:=f(x)+\varepsilon_x<M$ — *[[#^def-semicontinuous|означення]].*
> 3. $(\mathcal V_x)$ покривають $E$; вистачає $\mathcal V_{x_1},\dots,\mathcal V_{x_n}$ — *компактність.*
> 4. Тоді $f\le\max_iM_{x_i}<M$ на всьому $E$, що суперечить $M=\sup f$.
>
> Lean: `Atlas.An0208.usc_attains_max`.

![[an.02.08-semicontinuity.svg]]

Еквівалентна мова: $f$ напівнеперервна зверху ⇔ кожна множина $\{f\ge c\}$ замкнена. У прикладній математиці напівнеперервність знизу — природна умова для функціоналів енергії й втрат. Ціль $\|x\|_0$ (кількість ненульових координат) напівнеперервна знизу, але не неперервна; індикатор опуклої замкненої множини ($0$ на ній, $+\infty$ поза) — теж. Тому в оптимізації (прямий метод варіаційного числення, проксимальні методи) вимагають саме lsc + компактність, а не неперервність.

> [!verify] с. 85–86, напівнеперервність і теорема 30₂
> Звір: означення «полунепрерывна сверху в точке $a$… $b_1>f(a)$… $f(x)\le b_1$»; номер «теорема 30₂»; $M_x=f(x)+\varepsilon_x<M$.

^verify-p85-semicontinuity

### Рівномірна неперервність (с. 86–88) · *Uniform continuity* → [[Uniform continuity]]

Шварц підкреслює: це **метричне** поняття, яке не переноситься на топологічні простори. Навіть еквівалентні метрики можуть дати різні відповіді (виноска). Для норм на векторному просторі еквівалентність зберігає рівномірну неперервність — завдяки теоремі 12.

> [!def] Рівномірна неперервність · с. 86 · (II, 8; 7)
> $f:E\to F$ (метричні простори) **рівномірно неперервне**, якщо
> $$(\forall\varepsilon>0)(\exists\eta>0)(\forall x',x''\in E,\ d(x',x'')\le\eta):\ d(f(x'),f(x''))\le\varepsilon.\qquad\text{(II, 8; 7)}$$
>
> *Спирається на:* [[an.01.06 Some basic notions of logic#^def-uniform-continuity|(I, 6; 3)]] · [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|неперервність]]

^def-uniform-continuity

Рівномірно неперервна функція неперервна, а обернене хибне. Для неперервності $\eta$ може залежати і від $\varepsilon$, і від точки $a$; для рівномірної — лише від $\varepsilon$. Це та сама перестановка кванторів, що в [[an.01.06 Some basic notions of logic|§01.06]]. Приклад Шварца: $x^2$ на $\mathbb R$. $|(x+h)^2-x^2|=|2hx+h^2|\ge2hx$, тож потрібно $|h|\le\varepsilon/2|x|$, і спільного $\eta$ немає (`Atlas.An0208.sq_not_uc`).

![[an.02.08-uniform-continuity.svg]]

> [!def] Умова Гельдера / Ліпшиця · с. 87 · (II, 8; 8)
> $f$ задовольняє **умову Гельдера порядку** $\alpha$, $0<\alpha\le1$, якщо є $k$ з
> $$d(f(x'),f(x''))\le k\,[d(x',x'')]^\alpha.\qquad\text{(II, 8; 8)}$$
> При $\alpha=1$ — **умова Ліпшиця**. Гельдерова функція рівномірно неперервна ($\eta=(\varepsilon/k)^{1/\alpha}$).
>
> *Спирається на:* [[#^def-uniform-continuity|(II, 8; 7)]]

^def-holder

Порядок $\alpha>1$ нецікавий (виноска Шварца): на $\mathbb R$ з $|f(x+h)-f(x)|/|h|\le k|h|^{\alpha-1}\to0$ похідна всюди нуль, і $f$ стала. Обернене до «Гельдер ⇒ рівномірно неперервна» хибне: $1/|\ln x|$ на $]0,\frac12]$, $f(0)=0$ рівномірно неперервна (теорема 31), але $1/|\ln x|\le k|x|^\alpha$ не виконується ні для яких $k,\alpha$ (задача 4).

> [!thm] Теорема 31 (Гейне–Кантор) · с. 87 · *Heine–Cantor theorem*
> Неперервне відображення компактного метричного простору в метричний простір рівномірно неперервне.
>
> *Спирається на:* [[#^def-uniform-continuity|(II, 8; 7)]] · [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass|теорема 25]] · [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence|теорема 24]] · [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity|теорема 16]]

^thm-heine-cantor

> [!proof]- Доведення
> 1. **Заперечення (II, 8; 7):** $(\exists\varepsilon>0)(\forall\eta>0)(\exists x',x'',\ d(x',x'')\le\eta):\ d(f(x'),f(x''))>\varepsilon$ — *[[an.01.06 Some basic notions of logic#^def-quantifiers|правила заперечення кванторів]].*
> 2. При $\eta=1/n$ дістаємо $x'_n,x''_n$ з $d(x'_n,x''_n)\le1/n$ і $d(f(x'_n),f(x''_n))>\varepsilon$.
> 3. $E$ компактний: $x'_{p_n}\to x$ — *[[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass|теореми 24, 25]].* З $d(x'_n,x''_n)\le1/n$ — і $x''_{p_n}\to x$.
> 4. $f$ неперервна: $f(x'_{p_n})\to f(x)$, $f(x''_{p_n})\to f(x)$ — *[[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity|теорема 16]].* При великих $n$ обидві на відстані $\le\varepsilon/2$ від $f(x)$, тож $d(f(x'_{p_n}),f(x''_{p_n}))\le\varepsilon$. Суперечність з п. 2.
>
> Lean: `Atlas.An0208.heine_cantor`, `Atlas.An0208.sq_uc_on`, `Atlas.An0208.lipschitz_uc`.

![[an.02.08-holder.svg]]

> [!verify] с. 86–88, рівномірна неперервність і теорема 31
> Звір: (II, 8; 7); виноску 1 на с. 86 (еквівалентні метрики й теорема 12); приклад $x^2$: $|2hx+h^2|\ge2hx$, $|h|\le\varepsilon/2|x|$; (II, 8; 8); виноску про $\alpha>1$; приклад $1/|\ln x|$ на $]0,1/2]$; доведення теореми 31 через $x'_{p_n}$, $x''_{p_n}$.

^verify-p86-uniform

## Приклади й контрприклади

> [!counterex] Контрприклад на кожну умову
> - **Теорема 28, прообраз:** стале відображення $\mathbb R\to\{0\}$; прообраз компакта $\{0\}$ — $\mathbb R$.
> - **Наслідок про гомеоморфізм без компактності:** $[0,2\pi[\to S^1$, $t\mapsto e^{it}$.
> - **Теорема 29 без компактності:** $\arctan$ на $\mathbb R$; $x$ на $]0,1[$. **Без неперервності:** $1/x$, $f(0)=0$ на $[0,1]$.
> - **Найближча точка без компактності куль:** в $\ell^2$ множина $F=\{(1+\frac1n)e_n\}$ замкнена (точки попарно далекі), $d(0,F)=\inf(1+\frac1n)=1$, але жодна точка $F$ не на відстані 1.
> - **Теорема 31 без компактності:** $x^2$ на $\mathbb R$; $\sin(1/x)$ на $]0,1]$ — неперервна, обмежена, але не рівномірно неперервна (коливання не загасають).

## Застосування

### Машинне навчання: універсальна апроксимація

![[an.02.08-approximation.svg]]

> [!ml] Чому теореми про апроксимацію формулюють «на компакті»
> Теорема про універсальну апроксимацію каже: неперервну $f$ на **компакті** $K\subset\mathbb R^d$ можна рівномірно наблизити мережею. Компактність входить через теорему 31. На $K$ функція $f$ рівномірно неперервна, тож кусково-лінійна інтерполяція з кроком $h$ має похибку $\le\omega(h)\to0$. А кусково-лінійна функція — це рівно одношарова ReLU-мережа. Кількість нейронів для похибки $\varepsilon$ визначає модуль неперервності: $\sim\varepsilon^{-d/\alpha}$ для $\alpha$-гельдерових функцій — та сама «ціна розмірності», що в задачі 3 §02.07. Поза компактом теорема хибна: жодна скінченна ReLU-мережа не наближає $x^2$ рівномірно на $\mathbb R$.

### Робастність і ліпшицеві мережі

> [!ml] Константа Ліпшиця як сертифікат
> Якщо класифікатор $f$ $L$-ліпшицевий, а відрив правильного логіта від решти в точці $x$ дорівнює $m$, то жодне збурення з $\|\delta\|<m/(L\sqrt2)$ не змінить відповіді. Це сертифікована робастність (Lipschitz-margin training, спектральна нормалізація, GloRo-мережі). Умова Ліпшиця з (II, 8; 8) з $\alpha=1$ тут — інженерна вимога, а не абстракція. У GAN-ах Вассерштейна критик має бути 1-ліпшицевим, бо двоїста форма $W_1$ береться саме по таких функціях.

### Графіка й робототехніка: функція відстані

> [!app] Signed distance functions
> $a\mapsto d(a,F)$ — 1-ліпшицева (II, 8; 1). На цьому стоїть ray marching у графіці: крок вздовж променя довжиною $d(a,F)$ гарантовано не проскочить поверхню. Нейронні SDF (DeepSDF, NeuS) навчають мережу з обмеженням $|\nabla d|=1$ (рівняння ейконала) — це диференційна форма 1-ліпшицевості. У плануванні руху «запас безпеки» робота — $d(K,\complement\Omega)>0$ для компактної траєкторії $K$ у вільному просторі $\Omega$ (с. 84). Без компактності, як у прикладі з гіперболою, запас міг би виявитися нульовим.

### Числові методи

> [!app] Сітки, квадратури, кореневі алгоритми
> Похибка будь-якого методу «на сітці» — квадратурних формул, інтерполяції, скінченних різниць — оцінюється через модуль неперервності $\omega(h)$, і збіжність при $h\to0$ — це теорема 31. Доведення Д'Аламбера лягло в основу методів спуску модуля для коренів многочленів (метод Ньютона з контролем $|P|$, «modulus descent»). А теорема 29 гарантує, що «пошук максимуму по сітці» на компакті має сенс: максимум існує, і грубий пошук з кроком $h$ помиляється не більше ніж на $\omega(h)$.

### Фізика: енергія та існування рівноваги

> [!app] Мінімум енергії
> Положення рівноваги механічної системи — мінімум потенціальної енергії. Якщо конфігураційний простір компактний (тор кутів маятників, сфера напрямків спіну) і енергія неперервна, то рівновага існує (теорема 29). Для некомпактних (частинка в $\mathbb R^3$) потрібна «коерцитивність» $U\to+\infty$ на нескінченності — та сама ідея, що в кроці 2 доведення Д'Аламбера: звести задачу до компактної кулі.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| теорема Вейєрштрасса про екстремум | extreme value theorem | — (теорема 29) | théorème des bornes atteintes |
| відстань до множини | distance to a set | расстояние от точки до множества | distance à une partie |
| основна теорема алгебри | fundamental theorem of algebra | теорема Даламбера | théorème de d'Alembert–Gauss |
| напівнеперервна зверху / знизу | upper / lower semicontinuous | полунепрерывная сверху / снизу | semi-continue supérieurement / inférieurement |
| рівномірно неперервна | uniformly continuous | равномерно непрерывная | uniformément continue |
| умова Гельдера / Ліпшиця | Hölder / Lipschitz condition | условие Гёльдера / Липшица | condition de Hölder / Lipschitz |
| модуль неперервності | modulus of continuity | модуль непрерывности | module de continuité |
| теорема Гейне–Кантора | Heine–Cantor theorem | — (теорема 31) | théorème de Heine |

> [!verify] Терміни
> Російські зі скану: «расстоянием $d(a,F)$», «теорема 30 (Даламбера)», «полунепрерывна сверху / снизу», «равномерно непрерывно», «условию Гёльдера или условию Липшица порядка $\alpha$». «Модуль непрерывности» Шварц тут не вживає.

^verify-terms-compact-functions

## Код і тести

- Математика: `src/mathkit/core/compact_functions.py`:
  - відстань: `dist_to_points`, `nearest_on_parabola`, `disk_hyperbola_distance`;
  - Д'Аламбер: `taylor_at`, `min_modulus_radius`, `descent_step`, `descent_path`;
  - модуль неперервності: `modulus`, `eta_for`, `sq_modulus`, `sq_eta`;
  - Гельдер: `inv_log`, `holder_violation`;
  - апроксимація: `pl_interpolation_error`.
- Тести: `tests/theorems/test_an_02_08_compact_functions.py`:
  - максимум многочлена на $[-1,1]$ (hypothesis);
  - контрприклади на умови;
  - (II, 8; 1) (hypothesis);
  - спуск Д'Аламбера до кореня (hypothesis);
  - модулі неперервності;
  - Гельдер;
  - похибка інтерполяції $\le\omega(h)$.
- Рисунки: `src/mathkit/figures/analysis/an_02_topology_compact_functions.py` — 9 SVG і 1 WebP.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch02/CompactContinuity.lean`
> - теорема 28 і наслідок: `Atlas.An0208.image_compact`, `Atlas.An0208.homeoOfBij`, `Atlas.An0208.preimage_not_compact`;
> - теорема 29 і наслідки: `Atlas.An0208.attains_max`, `Atlas.An0208.attains_min`, `Atlas.An0208.pos_bound`, `Atlas.An0208.arctan_no_max`;
> - відстань: `Atlas.An0208.infDist_lipschitz`, `Atlas.An0208.infDist_zero_iff`, `Atlas.An0208.nearest_point`;
> - теореми 30, 30₂: `Atlas.An0208.dalembert`, `Atlas.An0208.usc_attains_max`;
> - рівномірна неперервність: `Atlas.An0208.lipschitz_uc`, `Atlas.An0208.sq_not_uc`, `Atlas.An0208.heine_cantor`, `Atlas.An0208.sq_uc_on`.
>
> `sq_not_uc` доведено вручну: для $\eta$ беремо $x=1/\eta$, $x'=1/\eta+\eta/2$; тоді $|x-x'|<\eta$, а $x'^2-x^2=1+\eta^2/4>1$.

## Вправи

**1.** Доведіть, що неперервна $f:[a,b]\to[a,b]$ має нерухому точку, а неперервна $f:]0,1[\to]0,1[$ — не обов'язково.

> [!solution]-
> 1. $g(x)=f(x)-x$ неперервна на $[a,b]$, $g(a)\ge0$, $g(b)\le0$. Рівняння $g=0$ має розв'язок — за теоремою про проміжне значення, що буде в [[an.02.09 Connected spaces|§02.09]] (зв'язність $[a,b]$ і теорема 33).
> 2. Компактність тут дає інше доведення: $|g|$ досягає мінімуму в $c$ — *[[#^thm-extreme-value|теорема 29]]*; якщо $g(c)\ne0$, то зв'язність знову дає суперечність.
> 3. $f(x)=x^2$ на $]0,1[$ — нерухомих точок немає ($x^2=x$ ⇒ $x\in\{0,1\}$).

**2.** Нехай $K\subset\mathbb R^n$ — компакт, $f:K\to\mathbb R^m$ неперервна. Доведіть, що графік $\Gamma=\{(x,f(x))\}$ компактний.

> [!solution]-
> 1. $x\mapsto(x,f(x))$ неперервне — *[[an.02.06 Product topology#^prop-maps-into-product|відображення в добуток]].*
> 2. $\Gamma$ — його образ компакта $K$, отже, компакт — *[[#^thm-image-compact|теорема 28]].*

**3.** Доведіть, що $f$ рівномірно неперервна на $]0,1]$ ⇔ $f$ продовжується до неперервної на $[0,1]$. Застосуйте до $\sin(1/x)$ і $x\sin(1/x)$.

> [!solution]-
> 1. **⇐:** продовження рівномірно неперервне на компакті $[0,1]$ — *[[#^thm-heine-cantor|теорема 31]]* — а отже, й на $]0,1]$.
> 2. **⇒:** для $x_n\to0$ послідовність $f(x_n)$ фундаментальна: $|f(x_n)-f(x_m)|\le\varepsilon$, щойно $|x_n-x_m|\le\eta$. Отже, $f(x_n)$ збігається (повнота $\mathbb R$, [[an.02.11 Complete metric spaces|§02.11]]), і границя не залежить від $(x_n)$ — перемежуйте дві послідовності.
> 3. $\sin(1/x)$ не має границі в 0 ⇒ не рівномірно неперервна. $x\sin(1/x)\to0$ ⇒ рівномірно неперервна.

**4.** Доведіть, що для $L$-ліпшицевої $f$ і компактного $K$: $|\max_Kf-\max_{K_h}f|\le Lh$, де $K_h\subset K$ — скінченна $h$-сітка.

> [!solution]-
> 1. $\max_Kf=f(c)$ — *[[#^thm-extreme-value|теорема 29]].* Є $y\in K_h$ з $d(c,y)\le h$ — *означення сітки.*
> 2. $\max_{K_h}f\ge f(y)\ge f(c)-Lh$, і $\max_{K_h}f\le\max_Kf$. Звідси оцінка.

**5.** Доведіть, що функція $f$ напівнеперервна зверху ⇔ $\{f\ge c\}$ замкнена для кожного $c$; виведіть звідси теорему 30₂ доведенням 2 теореми 29.

> [!solution]-
> 1. **⇒:** якщо $f(a)<c$, то для $b_1\in\,]f(a),c[$ є окіл $a$ з $f\le b_1<c$ — *[[#^def-semicontinuous|означення]]* — тож $\{f<c\}$ відкрита.
> 2. **⇐:** для $b_1>f(a)$ множина $\{f<b_1\}$ відкрита й містить $a$ — окіл, де $f<b_1$.
> 3. **Теорема 30₂:** $F_n=\{f\ge M_n\}$ — непорожні, замкнені, спадні; перетин у компакті непорожній — *[[an.02.07 Compact spaces. Elementary properties#^cor-nested|наслідок 2]]* — там $f=M$.

## Задачі

*Практичні задачі: обчислити, оцінити, побудувати контрприклад. Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Найближча точка параболи

Знайдіть $d(a,F)$ і найближчу точку для $a=(3,0)$ і $F=\{y=x^2\}$. Поясніть, чому вона існує, хоча $F$ не компактна.

> [!solution]- Розв'язок
> 1. **Існування.** $F$ замкнена (прообраз 0 при $y-x^2$), а замкнені кулі $\mathbb R^2$ компактні — *[[#^prop-nearest-point|с. 83]]*: досить шукати мінімум на компакті $F\cap B'(a,d+1)$.
> 2. **Мінімізуємо** $g(x)=(x-3)^2+x^4$ — квадрат відстані до $(x,x^2)$. $g'(x)=2(x-3)+4x^3=0\iff2x^3+x-3=0\iff(x-1)(2x^2+2x+3)=0$.
> 3. Квадратний множник має дискримінант $4-24<0$, тож єдиний дійсний корінь $x=1$. Це глобальний мінімум ($g\to\infty$).
> 4. $c=(1,1)$, $d=\sqrt{g(1)}=\sqrt{4+1}=\sqrt5\approx2{,}236$.
>
> **Відповідь:** $c=(1,1)$, $d(a,F)=\sqrt5$. Тест: `test_problem_nearest_parabola`.
>
> ![[an.02.08-problem-parabola.svg]]

### Задача 2. Крок спуску Д'Аламбера

$P(z)=z^3-3z+3$. Покажіть, що $z_0=1$ — локальний мінімум $|P|$ на $\mathbb R$, але не на $\mathbb C$. Знайдіть за доведенням теореми 30 напрям спуску і крок $\rho$, що мінімізує $|P(z_0+\rho e^{i\theta})|$ у цьому напрямку.

> [!solution]- Розв'язок
> 1. **Тейлор у 1:** $P(1)=1$, $P'(1)=3\cdot1-3=0$, $P''(1)/2=3$, $P'''/6=1$. Тож $P(z)=1+3(z-1)^2+(z-1)^3$, $k=2$, $c_2=3$ — *(II, 8; 3).*
> 2. **На $\mathbb R$:** $P(1+t)=1+3t^2+t^3\ge1$ при малих $|t|$ — локальний мінімум $|P|$ на дійсній осі.
> 3. **Напрям:** треба $c_2(z-1)^2=3\rho^2e^{2i\theta}$ протилежне до $P(1)=1$: $e^{2i\theta}=-1$, $\theta=\pi/2$. Спускаємось уздовж уявної осі: $z=1+i\rho$.
> 4. $P(1+i\rho)=1-3\rho^2-i\rho^3$, $|P|^2=(1-3\rho^2)^2+\rho^6$. Похідна по $u=\rho^2$: $-6(1-3u)+3u^2=0\iff u^2+6u-2=0\iff u=\sqrt{11}-3$.
> 5. $\rho=\sqrt{\sqrt{11}-3}\approx0{,}5627$, $|P|\approx0{,}1851$. Умова Шварца $|c_k|\rho^k<\mu$ означає $3\rho^2<1$, тобто $\rho<0{,}577$ — виконано.
> 6. Повторення кроків веде до кореня $1{,}0519+0{,}5652i$ за кілька ітерацій.
>
> **Відповідь:** напрям $+i$ (або $-i$); $\rho^2=\sqrt{11}-3$, $|P|\approx0{,}185$. Тест: `test_problem_dalembert_step`.
>
> ![[an.02.08-dalembert.svg]]

### Задача 3. Модуль неперервності

Знайдіть $\omega(\delta)=\sup_{|x-y|\le\delta}|f(x)-f(y)|$ і найбільше $\eta(\varepsilon)$ для $f(x)=x^2$ на $[0,R]$ і для $\sqrt x$ на $[0,+\infty[$. Що відбувається з $\eta$ при $R\to\infty$?

> [!solution]- Розв'язок
> 1. **$x^2$ на $[0,R]$:** для $0\le x<y\le R$, $y-x\le\delta$: $y^2-x^2=(y-x)(y+x)\le\delta(2R-\delta)$, рівність при $y=R$, $x=R-\delta$. Отже, $\omega(\delta)=2R\delta-\delta^2$.
> 2. $\omega(\eta)=\varepsilon\iff\eta^2-2R\eta+\varepsilon=0\iff\eta=R-\sqrt{R^2-\varepsilon}\approx\varepsilon/(2R)$.
> 3. При $R\to\infty$: $\eta\to0$ — на $\mathbb R$ рівномірної неперервності немає (`Atlas.An0208.sq_not_uc`), а на кожному $[0,R]$ є (теорема 31).
> 4. **$\sqrt x$:** $\sqrt y-\sqrt x\le\sqrt{y-x}$ (піднесіть до квадрата: $y-2\sqrt{xy}+x\le y-x\iff x\le\sqrt{xy}$). Рівність при $x=0$. Отже, $\omega(\delta)=\sqrt\delta$, $\eta=\varepsilon^2$ — на всьому $[0,+\infty[$.
>
> **Відповідь:** $\omega_{x^2}(\delta)=2R\delta-\delta^2$, $\eta=R-\sqrt{R^2-\varepsilon}$; $\omega_{\sqrt x}(\delta)=\sqrt\delta$, $\eta=\varepsilon^2$. Тести: `test_problem_modulus_square`, `test_problem_eta`.
>
> ![[an.02.08-uniform-continuity.svg]]

### Задача 4. Рівномірно неперервна, але не гельдерова

$f(x)=1/|\ln x|$ на $]0,\frac12]$, $f(0)=0$. Доведіть, що $f$ рівномірно неперервна на $[0,\frac12]$, але для жодних $k,\alpha>0$ не виконується $f(x)\le kx^\alpha$. Знайдіть найбільше $x$, де порушується оцінка з $k=10$, $\alpha=0{,}1$.

> [!solution]- Розв'язок
> 1. **Неперервність у 0:** $|\ln x|\to\infty$, тож $f(x)\to0=f(0)$. На компакті $[0,\frac12]$ $f$ неперервна, отже, рівномірно неперервна — *[[#^thm-heine-cantor|теорема 31]].*
> 2. **Не Гельдер у 0:** $f(x)-f(0)=1/|\ln x|$, а $x^\alpha|\ln x|\to0$ при $x\to0$ (степінь сильніша за логарифм). Тож $\frac{f(x)}{x^\alpha}=\frac1{x^\alpha|\ln x|}\to\infty$ і $f(x)\le kx^\alpha$ ламається для малих $x$.
> 3. **Число.** $x=e^{-t}$: умова $f\le kx^\alpha$ ⇔ $1/t\le ke^{-\alpha t}$ ⇔ $te^{-\alpha t}\ge1/k$. Функція $te^{-0{,}1t}$ максимальна при $t=10$ (значення $10/e\approx3{,}68\ge0{,}1$) і далі спадає. Межа — розв'язок $te^{-0{,}1t}=0{,}1$ на спадній гілці: $t\approx64{,}7$.
> 4. $x=e^{-64{,}7}\approx7{,}7\cdot10^{-29}$. Лівіше оцінка хибна.
> 5. Для $k=1$, $\alpha=\frac12$: $\max te^{-t/2}=2/e<1$, тож оцінка не виконується **ніде**.
>
> **Відповідь:** $x\approx7{,}7\cdot10^{-29}$. Тест: `test_problem_holder`.
>
> ![[an.02.08-holder.svg]]

### Задача 5. Відстань між множинами

Знайдіть відстань (і точки, де вона досягається, якщо такі є) між: (а) гілкою $xy=4$, $x>0$, і віссю $Ox$; (б) одиничним кругом і тією ж гілкою.

> [!solution]- Розв'язок
> 1. **(а)** Відстань від $(x,4/x)$ до $Ox$ — $4/x\to0$ при $x\to\infty$, тож $d=0$. Множини не перетинаються, тож відстань не досягається. Жодна з них не компактна — *умова [[#^prop-set-distance|с. 84]] порушена.*
> 2. **(б)** $d(\text{круг},F)=d(0,F)-1$: для точки $y$ гіперболи найближча точка круга — $y/|y|$, на відстані $|y|-1$.
> 3. $d(0,F)^2=\min(x^2+16/x^2)$. За нерівністю між середніми $x^2+16/x^2\ge2\cdot4=8$, рівність при $x=2$. Отже, $d(0,F)=2\sqrt2$.
> 4. $d=2\sqrt2-1\approx1{,}828$, досягається на $(\frac{\sqrt2}2,\frac{\sqrt2}2)$ і $(2,2)$. Тут $F_1$ компактна — *[[#^prop-set-distance|с. 84]].*
>
> **Відповідь:** (а) $0$, не досягається; (б) $2\sqrt2-1$. Тест: `test_problem_disk_hyperbola`.
>
> ![[an.02.08-problem-hyperbola.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p79-thm28|теорема 28]], [[#^verify-p81-thm29|теорема 29]], [[#^verify-p82-distance|відстань]], [[#^verify-p84-dalembert|Д'Аламбер]], [[#^verify-p85-semicontinuity|напівнеперервність]], [[#^verify-p86-uniform|рівномірна неперервність]], [[#^verify-terms-compact-functions|терміни]].
- [ ] [[#^thm-dalembert|Теорема 30]], крок 5: чому коло навколо $P(z_0)$ перетинає відрізок $[0,P(z_0)]$ і чому $|P(z_0)+c_k(z_1-z_0)^k|=\mu-|c_k|\rho^k$.
- [ ] [[#^prop-nearest-point|Найближча точка]], крок 3: точки поза кулею далі за $d+1$.
- [ ] [[#^thm-heine-cantor|Теорема 31]], крок 3: $x''_{p_n}\to x$ з $d(x'_n,x''_n)\le1/n$.

## Відкриті питання

- #q Шварц формулює наслідок про гомеоморфізм без явної гаусдорфовості $F$ — вона в нього вбудована в означення топологічного простору. Чи всюди далі він на неї мовчки спирається?
- #q Чи доведе Шварц у §02.15 (Арцела–Асколі) рівностепеневу неперервність тим самим аргументом «від супротивного через $x'_{p_n}$, $x''_{p_n}$»?
- #q Де в книзі з'явиться модуль неперервності $\omega(\delta)$ явно — у теорії інтеграла чи наближень?
