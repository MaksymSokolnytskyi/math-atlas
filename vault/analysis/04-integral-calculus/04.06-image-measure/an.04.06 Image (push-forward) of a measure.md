---
type: section
node: an.04.06
src: "schwartz-1 с. 617–630"
created: 2026-12-17
tags: [section]
---

# §04.06 Образ міри при відображенні

*Image (push-forward) of a measure* · 4. Інтегральне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.04.05 Multiplying a measure by a function (densities)|§04.05]]

Джерело: Шварц, т. 1, с. 617–630. Сторінки: `uv run mathkit section an.04.06 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> A map $H:X\to Y$ moves functions backwards, $H^*\varphi=\varphi\circ H$, and therefore measures forwards: the **image** (push-forward) $H\vec\mu(\varphi)=\vec\mu(\varphi\circ H)$ (IV, 6; 4). The whole section is about when this formula makes sense.
> - **Case 1: $H$ continuous and proper on the support of $\vec\mu$** (Theorem 57). A **proper** map pulls compacts back to compacts. For metric spaces with compact closed balls (Theorem 55 and its corollary) this means "bounded sets have bounded preimages", i.e. $H(x_n)\to\infty$ whenever $x_n\to\infty$ — "continuity at infinity". Proper maps are closed (Theorem 56). Then $\|H\vec\mu\|\le\|\vec\mu\|$, reality and positivity are preserved, $\operatorname{supp}H\vec\mu\subset H(\operatorname{supp}\vec\mu)$ (equality for $\mu\ge0$), and $\vec\mu\mapsto H\vec\mu$ is linear even though $H$ is not (Theorem 58).
> - **Case 2: $\mu\ge0$, $H$ merely $\mu$-measurable with $\mu(H^{-1}(K))<\infty$ for compacts $K$** ("$\mu$-proper", Theorem 59). Theorem 60 (stated without proof) is the abstract change of variables: $\int\vec f\,d(H\mu)=\int\vec f(H(x))\,d\mu(x)$. Hence $H\mu(B)=\mu(H^{-1}(B))$ and $\|H\mu\|=\|\mu\|$. Theorem 61: $K(H\mu)=(K\circ H)\mu$, but the hypotheses of the two cases do not transfer to compositions.
> - **Homeomorphisms** give the notation $d\mu(H^{-1}(y))$; for $\mu=p\,d\lambda$ the image is $p(H^{-1}(y))\,d\lambda(H^{-1}(y))$ (17₃).
> - **Examples:** constant maps send $\mu$ to $(\int d\mu)\delta_{(b)}$, but not for $dx$ on $\mathbb R$ (infinite mass); $H\delta_{(a)}=\delta_{(H(a))}$ — transport of point masses, which is the physical meaning; translation $d\mu(x-h)$, $d(x-h)=dx$; homothety $d(x/k)=dx/|k|$.

## Навіщо цей розділ

Відображення $H:X\to Y$ переносить точки вперед, а функції — назад: $H^*\varphi=\varphi\circ H$. З мірами, які є лінійними формами на функціях, виходить знову вперед: $H\vec\mu(\varphi)=\vec\mu(H^*\varphi)$. Фізично це перенесення мас: якщо в точці $a$ лежала маса $c$, то після переміщення $H$ вона лежить у $H(a)$. Усе в параграфі — про те, коли ця очевидна формула має сенс для неатомарних мір. Проблема в тому, що $\varphi\circ H$ може не мати компактного носія. Для сталого $H$ на прямій з мірою $dx$ вся нескінченна маса мала б опинитися в одній точці.

Образ міри — найуживаніша операція теорії ймовірностей, хоча там її рідко так називають. Розподіл випадкової величини $X$ — це образ ймовірнісної міри $P$ при $X$. Формула $\mathbb E\,f(X)=\int f\,d(XP)$ — це теорема 60, «закон несвідомого статистика». Генеративні моделі (GAN, нормалізаційні потоки, дифузійні семплери) вчать відображення, що переносить гауссіану в розподіл даних. Оптимальний транспорт шукає найдешевше таке відображення. Формула густини образу (17₃) з якобіаном — серце нормалізаційних потоків.

Що варто винести:
1. $H\vec\mu(\varphi)=\vec\mu(\varphi\circ H)$; для атомів $H\delta_{(a)}=\delta_{(H(a))}$ — маси переносяться, а в спільному образі додаються.
2. Власне відображення: прообрази компактів — компакти; для «добрих» метричних просторів — $H(x)\to\infty$ при $x\to\infty$. Власне ⇒ замкнене.
3. Два режими існування $H\vec\mu$: топологічний (неперервне $H$, власне на носії) і вимірний ($\mu\ge0$, $\mu(H^{-1}(K))<\infty$).
4. Теорема 60: $\int f\,d(H\mu)=\int f\circ H\,d\mu$; звідси $H\mu(B)=\mu(H^{-1}(B))$ і збереження повної маси.
5. Для знакозмінних мір маси скорочуються: норма і носій образу можуть різко зменшитися.
6. $d(x-h)=dx$, $d(x/k)=dx/|k|$ і густина образу $p(H^{-1}(y))\,|dH^{-1}/dy|$.

## Розбір

### Образ при лінійному відображенні і означення $H\vec\mu$ (с. 617–618)

Перший, «тривіальний» образ змінює простір значень, а не точки. Якщо $L:\vec E\to\vec F$ — неперервне лінійне відображення, то $L\circ\vec\mu$, $(L\circ\vec\mu)(\varphi)=L(\vec\mu(\varphi))$ (IV, 6; 1), — міра зі значеннями у $\vec F$, і $\|L\circ\vec\mu\|_K\le\|L\|\,\|\vec\mu\|_K$ (IV, 6; 2). Це «образ міри при лінійному неперервному відображенні». Справжній предмет параграфа — інший: відображення $H$ самого простору $X$.

> [!def] Образ міри · с. 618 · *Image (push-forward) of a measure*
> Нехай $\vec\mu$ — міра на локально компактному $X$ зі значеннями в $\vec E$, $H:X\to Y$, $Y$ локально компактний. **Прообраз** функції $\varphi$ на $Y$ — $H^*\varphi=\varphi\circ H$ (IV, 6; 3). **Образ** міри $\vec\mu$ — міра $H\vec\mu$ на $Y$ зі значеннями в $\vec E$:
> $$(H\vec\mu)(\varphi)=\vec\mu(H^*\varphi)=\int\varphi(H(x))\,d\vec\mu(x),\qquad(IV,6;4)$$
> якщо права частина має сенс і справді задає міру. Далі — два випадки, коли так є.
>
> *Спирається на:* [[an.04.02 Radon measures on a locally compact space#^def-radon|міра Радона]] · [[an.04.02 Radon measures on a locally compact space#^def-vector-measure|векторна міра]] · [[Pullback and pushforward of functions]]

^def-image

![[an.04.06-transport-atoms.svg]]

### Випадок 1: власні відображення (с. 618–621)

> [!def] Означення · с. 618 · *Proper map*
> Неперервне $H:X\to Y$ між локально компактними просторами **власне** (*proper*; Шварц — також «неперервне на нескінченності»), якщо прообраз кожного компакта $Y$ — компакт $X$.
>
> *Спирається на:* [[an.02.07 Compact spaces. Elementary properties#^def-compact|компакт]] · [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локально компактний простір]]

^def-proper

Два приклади окреслюють межі. Якщо $X$ компактний, то кожне неперервне $H$ власне: компакт $K\subset Y$ замкнений, $H^{-1}(K)$ замкнений у компакті $X$, отже компактний ([[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]] гл. II; Lean `Atlas.An0406.proper_of_compact`). Якщо $X$ некомпактний, стале відображення не власне: прообраз точки — увесь $X$. Не власна й ортогональна проєкція $\mathbb R^2$ на вісь: прообраз точки — пряма.

> [!thm] Теорема 55 і наслідок · с. 619 · *Proper maps between "Heine–Borel" metric spaces*
> Нехай у метричних $X$, $Y$ усі замкнені кулі компактні. Неперервне $H:X\to Y$ власне ⇔ прообраз кожної обмеженої множини обмежений. **Наслідок:** ⇔ образ кожної послідовності, що **необмежено віддаляється** ($d(a,x_n)\to+\infty$), необмежено віддаляється.
>
> *Спирається на:* [[#^def-proper|означення]] · [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|компакт замкнений і обмежений]] · [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|замкнена частина компакта]]

^thm-55

> [!proof]- Доведення
> 1. **Компакти = замкнені обмежені:** компакт метричного простору замкнений і обмежений; навпаки, замкнена обмежена множина лежить у замкненій кулі (компакт) і замкнена, отже компактна — *[[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22]], умова про кулі*. (Виноска Шварца.)
> 2. **Теорема:** прообраз замкненої множини замкнений (неперервність), тож «прообраз компакта компактний» ⇔ «прообраз замкненої обмеженої обмежений». Для обмеженої $B$ досить узяти її замикання — *крок 1*.
> 3. **Наслідок, ⇒:** нехай $x_n\to\infty$, а $H(x_n)$ не віддаляється. Тоді є підпослідовність з $H(x_{n_k})$ в обмеженій кулі; за теоремою $x_{n_k}$ лежать в обмеженій множині — суперечність з $x_n\to\infty$. Від точки $a$ віддаленість не залежить: $d(b,x_n)\ge d(a,x_n)-d(a,b)$.
> 4. **Наслідок, ⇐:** якби прообраз обмеженої $B$ був необмежений, у ньому знайшлася б послідовність $x_n\to\infty$ з $H(x_n)\in B$ — суперечність. ∎ Тести `test_example_powers_are_proper`, `test_bounded_maps_not_proper`, `test_cor55_sequences_to_infinity`; Lean `Atlas.An0406.proper_iff_tendsto`.

^proof-55

**Приклад (с. 620).** $x\mapsto x^n$, $n\ge1$, — власне відображення $\mathbb R$ на себе: $|x|^n\to\infty$ (Lean `Atlas.An0406.cube_proper` для $n=3$). Назва «неперервне на нескінченності» тепер зрозуміла: доповнимо $X$ і $Y$ нескінченно віддаленими точками і покладемо $H(\infty)=\infty$. Власність $H$ рівносильна неперервності продовженого відображення в $\infty$ (Lean: `IsProperMap` ⇔ `Tendsto H (cocompact X) (cocompact Y)`).

![[an.04.06-proper-maps.svg]]

> [!thm] Теорема 56 · с. 620–621 · *Proper maps are closed*
> Власне відображення локально компактного $X$ у локально компактний $Y$ переводить замкнені множини в замкнені.
>
> *Спирається на:* [[#^def-proper|означення]] · [[an.02.08 Continuous functions on compact spaces#^thm-image-compact|неперервний образ компакта]] · [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact|локальна компактність]]

^thm-56

> [!proof]- Доведення
> 1. **Задача:** $A\subset X$ замкнена, $B=H(A)$; беремо точку дотику $b$ множини $B$ і доводимо $b\in B$. Нехай $\beta$ — компактна куля (окіл) з центром $b$ — *локальна компактність $Y$*.
> 2. **$b$ — точка дотику $\beta\cap B$:** кожна менша куля з центром $b$ лежить у $\beta$ і перетинає $B$.
> 3. **Прообраз:** $H^{-1}(\beta)$ компактний — *власність*; тож $K=H^{-1}(\beta)\cap A$ компактний — *[[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|замкнена частина компакта]]*.
> 4. **$H(K)=\beta\cap B$:** «⊂» очевидно; «⊃»: точка $y\in\beta\cap B$ — образ якоїсь $x_0\in A$, і $x_0\in H^{-1}(\beta)$, тобто $x_0\in K$.
> 5. **Замкненість:** $H(K)$ — компакт (неперервний образ компакта), отже замкнений — *[[an.02.08 Continuous functions on compact spaces#^thm-image-compact|теорема 28 гл. II]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed|теорема 21]]*. Точка дотику $b$ множини $\beta\cap B$ лежить у ній, а отже в $B$. ∎ Тест `test_thm56_closed_image_needs_properness`; Lean `Atlas.An0406.thm56`.

^proof-56

Без власності теорема хибна: $e^x$ переводить замкнену $\mathbb R$ у незамкнену $]0,\infty[$. Прообраз компакта $[0,1]$ — промінь $]-\infty,0]$.

> [!thm] Теорема 57 · с. 621–622 · *Existence of the image: case 1*
> $X$, $Y$ — локально компактні, $\vec\mu$ — міра на $X$ зі значеннями в $\vec E$ і носієм $A$, $H:X\to Y$ неперервне, а його звуження на $A$ — власне відображення $A$ в $Y$. Тоді формула (IV, 6; 4) задає міру $H\vec\mu$ на $Y$ — **образ $\vec\mu$ при $H$**. Умови виконані, зокрема, якщо $H$ неперервне і власне, або $H$ неперервне, а $\vec\mu$ має компактний носій.
>
> *Спирається на:* [[#^def-image|означення]] · [[#^def-proper|власне відображення]] · [[an.04.02 Radon measures on a locally compact space#^thm-extension|теорема 16 (продовження на некомпактні носії)]] · [[an.04.02 Radon measures on a locally compact space#^def-support|носій міри]]

^thm-57

> [!proof]- Доведення
> 1. **Носій $H^*\varphi$:** нехай $\operatorname{supp}\varphi=K$ компактний, $\Omega=\{\varphi\ne0\}$, $\bar\Omega=K$. Тоді $\{H^*\varphi\ne0\}=H^{-1}(\Omega)$, і $\operatorname{supp}H^*\varphi\subset H^{-1}(K)$ — *прообраз замкненої множини замкнений*.
> 2. **Компактний перетин:** $H^{-1}(K)$ сам може бути некомпактним, але $H^{-1}(K)\cap A$ компактний — *власність $H|_A$*.
> 3. **Значення має сенс:** $H^*\varphi$ — неперервна скалярна функція, її носій перетинає носій $\vec\mu$ по компакту; тож $\vec\mu(H^*\varphi)$ означене — *[[an.04.02 Radon measures on a locally compact space#^thm-extension|теорема 16]]*. Лінійність за $\varphi$ очевидна.
> 4. **Неперервність:** якщо $\varphi_n$ мають носії в фіксованому $K$ і $\varphi_n\to0$ рівномірно, то $H^*\varphi_n$ мають носії в $H^{-1}(K)$ і $\to0$ рівномірно; за теоремою 16 $\vec\mu(H^*\varphi_n)\to0$. Отже, $H\vec\mu$ — міра. ∎

^proof-57

> [!thm] Теорема 58 · с. 622–623 · *Properties of the image*
> В умовах теореми 57:
> 1. $\|H\vec\mu\|\le\|\vec\mu\|\le+\infty$ (IV, 6; 5);
> 2. якщо $\mu$ комплексна (дійсна, дійсна $\ge0$), то такою ж є $H\mu$;
> 3. $\operatorname{supp}H\vec\mu\subset H(\operatorname{supp}\vec\mu)$ — образ носія (замкнений за теоремою 56); для $\mu\ge0$ — рівність;
> 4. якщо носії $\vec\mu_1$, $\vec\mu_2$ лежать у замкненій $A$, на якій $H$ власне, то $H(\vec\mu_1+\vec\mu_2)=H\vec\mu_1+H\vec\mu_2$, $H(k\vec\mu)=kH\vec\mu$ (IV, 6; 6) — **відображення $\vec\mu\mapsto H\vec\mu$ лінійне**, хоча $H$ нелінійне і $X$, $Y$ навіть не векторні.
>
> *Спирається на:* [[#^thm-57|теорема 57]] · [[#^thm-56|теорема 56]] · [[an.04.02 Radon measures on a locally compact space#^thm-extension|оцінка (33₂)]] · [[an.04.02 Radon measures on a locally compact space#^def-positive|додатні міри]]

^thm-58

> [!proof]- Доведення
> 1. **Норма:** для $|\varphi|\le1$ маємо $|H^*\varphi|\le1$, тож $\|H\vec\mu(\varphi)\|=\|\vec\mu(H^*\varphi)\|\le\|\vec\mu\|$ (IV, 6; 7) — *[[an.04.02 Radon measures on a locally compact space#^thm-extension|(IV, 2; 33₂)]]*; супремум за $\varphi$ дає (5).
> 2. **Дійсність і додатність:** $\varphi$ дійсна (≥ 0) ⇒ $H^*\varphi$ дійсна (≥ 0).
> 3. **Носій:** $B=H(A)$ замкнена — *[[#^thm-56|теорема 56]] для $H|_A$*. Якщо $\operatorname{supp}\varphi=K$ не перетинає $B$, то носій $H^*\varphi$ (у $H^{-1}(K)$) не перетинає $A$, і $\vec\mu(H^*\varphi)=0$. Отже, $H\vec\mu=0$ поза $B$.
> 4. **Рівність для $\mu\ge0$** (виноска; Шварц посилається на наслідок 1 теореми 60): нехай $B_1\subsetneq B$ — носій $H\mu$. Тоді $\complement B_1$ відкрита, $H\mu$-нульова і перетинає $B$; її прообраз $H^{-1}(\complement B_1)$ — відкрита множина, що перетинає $A$, але має $\mu$-міру нуль. Для $\mu\ge0$ таке неможливо: відкрита множина, що перетинає носій, має додатну міру.
> 5. **Лінійність:** $H(\vec\mu_1+\vec\mu_2)(\varphi)=(\vec\mu_1+\vec\mu_2)(H^*\varphi)$ — *лінійність застосування міри до функції*. ∎ Тести `test_thm58_norms`, `test_thm58_support`, `test_thm58_linearity`; Lean `Atlas.An0406.linear`.

^proof-58

Обидві нерівності бувають строгими: для $\mu=\delta_{(-1)}-\delta_{(1)}$ і $H(x)=x^2$ образ нульовий, хоча $\|\mu\|=2$ (тест `test_cancellation_counterexample`). Для $\mu\ge0$ скорочень немає, і в другому випадку (наслідок 2 нижче) норма зберігається.

### Випадок 2: додатні міри і вимірні відображення (с. 623–624)

> [!thm] Теорема 59 · с. 623–624 · *Existence of the image: case 2*
> $X$, $Y$ — локально компактні, зліченні на нескінченності, $\mu\ge0$ на $X$, $H:X\to Y$ — $\mu$-вимірне, і прообраз кожного компакта $Y$ має скінченну $\mu$-міру. Тоді (IV, 6; 4) задає міру $H\mu\ge0$ на $Y$, і для компакта $K$
> $$\|H\mu\|_K\le\int_{H^{-1}(K)}d\mu,\qquad\|H\mu\|\le\|\mu\|.\qquad(IV,6;8)$$
> Таке $H$ називають **$\mu$-власним**. Умови виконані, якщо $H$ вимірне, а $\|\mu\|<\infty$.
>
> *Спирається на:* [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn|вимірне відображення]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22 (композиція)]] · [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39 (критерій інтегровності)]]

^thm-59

> [!proof]- Доведення
> 1. **Остання фраза:** $H$ вимірне ⇒ $H^{-1}(K)$ вимірна, і $\mu(H^{-1}(K))\le\mu(X)<\infty$.
> 2. **$H^*\varphi$ вимірна:** $\varphi\in\mathscr C(Y)$ неперервна, $H$ — $\mu$-вимірне ⇒ $\varphi\circ H$ — $\mu$-вимірна — *[[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22|теорема 22]]*; вона обмежена числом $|||\varphi|||$.
> 3. **Інтегровність:** $H^*\varphi\ne0$ лише на $H^{-1}(\operatorname{supp}\varphi)$ скінченної міри, тож $\int^*|H^*\varphi|\,d\mu\le|||\varphi|||\,\mu(H^{-1}(K))<\infty$, і $H^*\varphi$ інтегровна — *[[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорема 39]]*.
> 4. **Міра:** права частина (4) лінійна за $\varphi$ і $\ge0$ при $\varphi\ge0$. Для $\operatorname{supp}\varphi\subset K$: $|(H\mu)(\varphi)|\le|||\varphi|||\int_{H^{-1}(K)}d\mu$ (IV, 6; 9) — неперервність на $\mathscr C_K(Y)$ і оцінка (8). ∎ Тест `test_example1_lebesgue_constant_not_proper` (контрприклад на умову скінченності).

^proof-59

> [!thm] Теорема 60 · с. 624 · *Abstract change of variables*
> В умовах теореми 59 функція $\vec f:Y\to\vec F$ ($\vec F$ банахів) $H\mu$-інтегровна ($H\mu$-вимірна) ⇔ $H^*\vec f=\vec f\circ H$ — $\mu$-інтегровна ($\mu$-вимірна), і
> $$\int\vec f\,d(H\mu)=\int(H^*\vec f)\,d\mu=\int\vec f(H(x))\,d\mu(x).\qquad(IV,6;10)$$
>
> *Спирається на:* [[#^thm-59|теорема 59]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable|інтегровність]] · [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper|верхній інтеграл]]

^thm-60

> [!gap] Теорему 60 Шварц не доводить
> Шварц лише вказує ключ: рівність верхніх інтегралів $\int^*f\,d(H\mu)=\int^*(H^*f)\,d\mu$ (IV, 6; 11) для $f\ge0$. План: (а) для $f\in\mathscr C$ це означення; (б) для напівнеперервних знизу — супремум за $\varphi\le f$ (теорема про верхній інтеграл lsc-функцій, [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2|39₂]]); тут потрібно, щоб $H^*$ переводив lsc у «майже lsc», що й вимагає вимірності $H$ і μ-власності; (в) для довільних $f\ge0$ — інфімум за lsc-мажорантами. Далі інтегровність — через [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39|теорему 39]]. Сучасне доведення (Lean `Atlas.An0406.thm60` = `integral_map`) йде навпаки: $H\mu(B):=\mu(H^{-1}(B))$ за означенням, рівність перевіряється на індикаторах, потім на простих функціях і за монотонною збіжністю.

^gap-thm-60

> [!thm] Наслідки 1–2 · с. 624 · *Measure of preimages; total mass*
> В умовах теореми 59: $B\subset Y$ — $H\mu$-вимірна ⇔ $H^{-1}(B)$ — $\mu$-вимірна, і
> $$H\mu(B)=\mu(H^{-1}(B))\le+\infty.\qquad(IV,6;12)$$
> Зокрема $\|H\mu\|=\|\mu\|\le+\infty$ (IV, 6; 13).
>
> *Спирається на:* [[#^thm-60|теорема 60]]

^cor-60

> [!proof]- Доведення
> 1. **(12):** застосуємо теорему 60 до $f=1_B$: $H^*1_B=1_B\circ H=1_{H^{-1}(B)}$ — *означення прообразу*. Вимірність еквівалентна, інтеграли рівні.
> 2. **(13):** $B=Y$, $H^{-1}(Y)=X$; для $\mu\ge0$ норма — повна маса. ∎ Тести `test_cor1_mass_of_preimage`, `test_thm58_norms`; Lean `Atlas.An0406.cor1`, `Atlas.An0406.cor2`.

^proof-cor-60

![[an.04.06-density-image.svg]]

> [!thm] Теорема 61 · с. 624–625 · *Transitivity of images*
> $X$, $Y$, $Z$ — локально компактні, $H:X\to Y$, $K:Y\to Z$, $\vec\mu$ — міра на $X$.
> 1. Якщо $H$, $K$ неперервні, а звуження $K\circ H$ на носій $\vec\mu$ власне, то $K(H\vec\mu)$ і $(K\circ H)\vec\mu$ мають сенс за теоремою 57 і рівні.
> 2. Якщо $\mu\ge0$, $X$, $Y$, $Z$ зліченні на нескінченності, $H$ — $\mu$-власне, $K$ — $H\mu$-власне (теорема 59), то існує $(K\circ H)\mu$ і $K(H\mu)=(K\circ H)\mu$.
>
> *Спирається на:* [[#^thm-57|теорема 57]] · [[#^thm-58|теорема 58, 3°]] · [[#^thm-59|теорема 59]] · [[#^cor-60|наслідок 1]] · [[#^thm-60|теорема 60]]

^thm-61

> [!proof]- Доведення
> **1-й випадок.**
> 1. **$K$ власне на $B=H(A)$** ($A$ — носій $\vec\mu$): для компакта $C'\subset Z$ множина $H^{-1}(K^{-1}(C'))\cap A$ компактна — *умова на $K\circ H$*; її образ при $H$ — це $K^{-1}(C')\cap B$, отже компакт — *неперервний образ компакта*.
> 2. **$H$ власне на $A$:** для компакта $B'\subset Y$ і $C'=K(B')$ (компакт) $H^{-1}(B')\cap A\subset H^{-1}(K^{-1}(C'))\cap A$ — компакт; тож $H^{-1}(B')\cap A$ — замкнена частина компакта — *[[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact|теорема 22 гл. II]]*.
> 3. **Існування:** $H\vec\mu$ існує, його носій у $B$ — *[[#^thm-58|58, 3°]]*; $K$ власне на $B$ ⇒ $K(H\vec\mu)$ існує — *[[#^thm-57|теорема 57]]*.
> 4. **Рівність (14):** $((K\circ H)\vec\mu)(\varphi)=\int\varphi(K(H(x)))\,d\vec\mu(x)$ і $(K(H\vec\mu))(\varphi)=\int\varphi(K(y))\,d(H\vec\mu)(y)=\int\varphi(K(H(x)))\,d\vec\mu(x)$ — *означення (4) двічі*.
>
> **2-й випадок.**
> 5. **$K\circ H$ — $\mu$-вимірне:** для замкненої $C'$ множина $K^{-1}(C')$ — $H\mu$-вимірна; за [[#^cor-60|наслідком 1]] $H^{-1}(K^{-1}(C'))$ — $\mu$-вимірна.
> 6. **$\mu$-власність:** для компакта $C'$ маємо $H\mu(K^{-1}(C'))<\infty$ — *$K$ — $H\mu$-власне*; за (12) це $\mu(H^{-1}(K^{-1}(C')))$.
> 7. **Рівність (15)–(16):** $((K\circ H)\mu)(\varphi)=\int\varphi(K(H(x)))\,d\mu(x)=\int\varphi(K(y))\,d(H\mu)(y)$ — *[[#^thm-60|теорема 60]] для $f=\varphi\circ K$*. ∎ Тести `test_thm61_transitivity_atomic`, `test_thm61_transitivity_density`; Lean `Atlas.An0406.thm61`.

^proof-61

> [!warning] Умови двох випадків не переставні (зауваження с. 626)
> У 1-му випадку умова накладається на $K\circ H$, у 2-му — окремо на $H$ і $K$, і жодну не можна замінити іншою.
> - $X=Y=Z=\mathbb R$, $H(x)=x^2$ (власне), $\mu=x\,dx$: $H\mu(\varphi)=\int\varphi(x^2)\,x\,dx=0$ — непарна функція, тож $H\mu=0$. Стале $K$ власне на порожньому носії $H\mu$, але $K\circ H$ стале на $\mathbb R$ — носії $\mu$ — і не власне.
> - Якщо $H$ не $\mu$-вимірне, а $K$ стале, то $K\circ H$ стале, а отже $\mu$-вимірне.

^warn-61

![[an.04.06-cancellation.svg]]

### Гомеоморфізми і позначення $d\mu(H^{-1}(y))$ (с. 626–627)

Якщо $H$ — гомеоморфізм, усі умови виконані, і за теоремою 61 $H^{-1}(H\vec\mu)=\vec\mu$. Тепер можна переносити й функції вперед: $H\varphi=(H^{-1})^*\varphi=\varphi\circ H^{-1}$. Маємо (IV, 6; 17):
$$(H\varphi)(y)=\varphi(H^{-1}(y)),\quad H\varphi(H(x))=\varphi(x),\quad H\vec\mu(\psi)=\vec\mu(H^{-1}(\psi)),\quad H\vec\mu(H\varphi)=\vec\mu(\varphi).$$
Інтеграл $H\vec f$ за $H\vec\mu$ дорівнює інтегралу $\vec f$ за $\vec\mu$, а міра $H(A)$ щодо $H\vec\mu$ — мірі $A$ щодо $\vec\mu$: гомеоморфізм просто «перейменовує точки».

> [!def] Позначення $d\mu(H^{-1}(y))$ · с. 627 · *Notation for the image measure*
> Образ $H\mu$ позначають $d\mu(H^{-1}(y))$; тоді теорема 60 набуває вигляду «заміни змінної $y=H(x)$»:
> $$\int\vec f(y)\,d\mu(H^{-1}(y))=\int\vec f(H(x))\,d\mu(x).\qquad(IV,6;17_2)$$
> Якщо $d\mu=p\,d\lambda$, то
> $$d\mu(H^{-1}(y))=p(H^{-1}(y))\,d\lambda(H^{-1}(y)).\qquad(IV,6;17_3)$$
>
> *Спирається на:* [[#^thm-60|теорема 60]] · [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51 (ланцюгове правило)]]

^def-notation

> [!proof]- Доведення (17₃), (IV, 6; 17₄)
> 1. Для $\varphi\in\mathscr C(Y)$: $\int\varphi(y)\,d\mu(H^{-1}(y))=\int\varphi(H(x))\,d\mu(x)$ — *(17₂)*.
> 2. $=\int\varphi(H(x))\,p(x)\,d\lambda(x)$ — *$d\mu=p\,d\lambda$, [[an.04.05 Multiplying a measure by a function (densities)#^thm-51|теорема 51]]*.
> 3. $=\int\varphi(H(x))\,p(H^{-1}(H(x)))\,d\lambda(x)=\int\varphi(y)\,p(H^{-1}(y))\,d\lambda(H^{-1}(y))$ — *$H^{-1}\circ H=\mathrm{id}$, і (17₂) для міри $\lambda$ і функції $\varphi\cdot(p\circ H^{-1})$*. ∎

^proof-notation

На практиці $d\lambda(H^{-1}(y))$ для $\lambda=dx$ і гладкого $H$ — це $|\det(H^{-1})'(y)|\,dy$; це загальна формула заміни змінної (IV, 9; 72), яку Шварц доведе пізніше. Для неін'єктивного $H$ (наприклад, $x^2$) сумують за гілками оберненого: $q(y)=\sum_ip(G_i(y))\,|G_i'(y)|$ (тест `test_task_chi2`).

> [!gap] Векторні міри з базою $\ge0$ (с. 627–628)
> Теорему 59 можна застосувати і до векторної міри з базою $\ge0$. Згідно з [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2|§04.05 перед теоремою 54₂]] $\int(H^*\varphi)\,d\vec\mu$ має сенс для $\mu$-інтегровної скалярної $H^*\varphi\notin\mathscr C(X)$. Кажуть, що $H\vec\mu$ існує, якщо $H^*\varphi$ інтегровна для кожної $\varphi\in\mathscr C(Y)$, і з рівномірної збіжності $\varphi\to0$ з носіями у фіксованому компакті випливає $\int H^*\varphi\,d\vec\mu\to0$; тоді $H\vec\mu(\varphi)=\int\varphi(H(x))\,d\vec\mu(x)$ (IV, 6; 18). Так буде, якщо $\|\vec\mu\|<\infty$, $\vec E$ скінченновимірний і $H$ неперервне. Тоді $\vec\mu=\vec q\mu_0$ з $\|\vec q\|=1$ і $\|\int(H^*\varphi)\vec q\,d\mu_0\|\le\|\mu_0\|\,|||\varphi|||$ (18₂), тож $\|H\vec\mu\|\le\|\mu_0\|=\||\vec\mu|\|$. Шварц зауважує без доведення, що насправді $\|H\vec\mu\|\le\|\vec\mu\|$. Для скінченновимірного $\vec E$ ці дві норми еквівалентні, але не рівні (напівваріація ≤ повна варіація, [[an.04.02 Radon measures on a locally compact space#^gap-vector|§04.02]]).

^gap-vector-image

### Приклади (с. 628–630)

**1° Стале відображення.** Якщо $H\equiv b$, то $H^*\varphi=\varphi(b)$ (IV, 6; 19) і
$$H\vec\mu=\Bigl(\int d\vec\mu\Bigr)\delta_{(b)}\qquad(IV,6;20)$$
— уся маса переїжджає в точку $b$. Це в умовах теорем: $X$ компактний або $\mu\ge0$ зі скінченною нормою (тест `test_example1_constant_map`). Для $d\mu=dx$ на $\mathbb R$ стале $H$ не $\mu$-власне: у точці $b$ мала б зібратися маса $+\infty$, а точка — компакт, і її міра скінченна (тест `test_example1_lebesgue_constant_not_proper`).

![[an.04.06-collapse-anim.webp]]

**2° Атомарні міри.** Для $\vec\mu=\sum_\nu\vec c_\nu\delta_{(a_\nu)}$ (якщо $H\vec\mu$ означена)
$$H\vec\mu=\sum_\nu\vec c_\nu\delta_{(H(a_\nu))},\qquad H\delta_{(a)}=\delta_{(H(a))}.\qquad(IV,6;21)$$
Це і є фізичний зміст образу: маси переносяться у відповідні точки. Для скінченних сум операція очевидна. Зміст параграфа в тому, що вона можлива й для дифузних мір. Виноска Шварца: ототожнимо $a\in X$ з $\delta_{(a)}$, тоді $X\subset\mathscr C'(X)$, і $\vec\mu\mapsto H\vec\mu$ — **лінійне продовження** відображення $\delta_{(x)}\mapsto\delta_{(H(x))}$ з $X$ на $\mathscr C'(X)$ (тест `test_example2_dirac`; Lean `Atlas.An0406.image_dirac`).

**3° Зсув.** $X$ — скінченновимірний афінний простір, $\tau_{\vec h}:x\mapsto x+\vec h$. Тоді
$$(\tau_{\vec h}\varphi)(x)=\varphi(x-\vec h),\qquad(\tau_{\vec h}\vec\mu)(\varphi)=\vec\mu(\tau_{-\vec h}\varphi)=\int\varphi(x+\vec h)\,d\vec\mu(x).\qquad(IV,6;22–23)$$
Інтегровність: $\vec f$ — $\tau_{\vec h}\mu$-інтегровна ⇔ $x\mapsto\vec f(x+\vec h)$ — $\mu$-інтегровна, і $\int\vec f\,d(\tau_{\vec h}\mu)=\int\vec f(x+\vec h)\,d\mu(x)$ (24). У позначенні (17₂) $\tau_{\vec h}\mu=d\mu(x-\vec h)$ (24₂), і (24) читається як $\int\vec f(x)\,d\mu(x-\vec h)=\int\vec f(x+\vec h)\,d\mu(x)$ (24₃). Для $d\mu=p(x)\,dx$ на $\mathbb R$ заміна $x+h=\xi$ дає
$$d\mu(x-h)=p(x-h)\,dx,\qquad d(x-h)=dx.\qquad(IV,6;24_4)$$
Друга рівність — інваріантність міри Лебега щодо зсувів (тест `test_example3_translation`; Lean `Atlas.An0406.translate_lebesgue`). Шварцева виноска і рис. 17: зсунути функцію на $h$ — значить зсунути графік паралельно осі $x$, і значення $\tau_h\varphi$ у точці $x$ — це значення $\varphi$ у $x-h$.

**4° Гомотетія.** $H(x)=kx$ на $\mathbb R$. При $k=0$ — випадок 1°. При $k\ne0$ це гомеоморфізм, $(H\varphi)(x)=\varphi(x/k)$ (25), і за (17₂)
$$\int\vec f(x)\,d\mu\Bigl(\frac xk\Bigr)=\int\vec f(kx)\,d\mu(x).\qquad(IV,6;26)$$
Для $\mu=p(x)\,dx$
$$H\mu(\varphi)=\int\varphi(kx)\,p(x)\,dx=\int\varphi(y)\,p\Bigl(\frac yk\Bigr)\frac{dy}{|k|},\qquad d\mu\Bigl(\frac xk\Bigr)=p\Bigl(\frac xk\Bigr)\frac{dx}{|k|},\qquad d\Bigl(\frac xk\Bigr)=\frac{dx}{|k|}.\qquad(IV,6;27–28)$$
(Тест `test_example4_dilation`; Lean `Atlas.An0406.dilate_lebesgue`.)

![[an.04.06-translate-dilate.svg]]

> [!gap] Посилання вперед у (27)
> Шварц виводить (27) із загальної формули заміни змінної (IV, 9; 72), яку доведе лише в §9. Для гомотетії прямої посилання не потрібне. Для ступінчастої $\varphi=1_{[a,b[}$ маємо $\int1_{[a,b[}(kx)\,dx=|b-a|/|k|$ — довжина $\{x:kx\in[a,b[\}$. Обидві частини (27) — міри, що збігаються на проміжках. Тоді вони збігаються на $\mathscr C(\mathbb R)$ (неперервна $\varphi$ з компактним носієм — рівномірна границя сходинок, [[an.04.01 Riemann integral on the line|§04.01]]).

^gap-forward-27

> [!verify] с. 617–630
> Звірте: (IV, 6; 1)–(2) і назву «образ міри при лінійному неперервному відображенні»; (3)–(4); означення власного відображення; приклади с. 619 (компактний $X$, стале, проєкція); теорему 55, наслідок і виноску про замкнені кулі; означення «необмежено віддаляється»; приклад $x^n$; абзац про нескінченно віддалену точку; теорему 56 і доведення (куля $\beta$, $K=H^{-1}(\beta)\cap A$); теорему 57 і доведення; теорему 58 (5)–(7) і виноску про носій; теорему 59, (8)–(9), означення «μ-власне»; теорему 60, (10)–(11); наслідки 1–2, (12)–(13); теорему 61, (14)–(16); зауваження с. 626 і виноски з $x\,dx$; (17), (17₂)–(17₄); узагальнення (18), (18₂); приклади 1°–4°, (19)–(28), виноски с. 629 і рис. 17.

^verify-p617-image

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| теорема 57 (існування) | $H$ власне на носії $\vec\mu$ | $H\equiv b$, $\mu=dx$ на $\mathbb R$: $H^*\varphi=\varphi(b)$ не має компактного носія, «маса $+\infty$ в точці» |
| теорема 56 | $H$ власне | $e^x$: $\mathbb R$ замкнена, $e^{\mathbb R}=]0,\infty[$ ні; $\arctan$: образ $]-\pi/2,\pi/2[$ |
| теорема 55 | замкнені кулі компактні | $X=\ell^2$, $H=\|\cdot\|$: прообраз $[0,1]$ — одинична куля, обмежена, але некомпактна, тож «прообраз обмеженої обмежений» не дає власності |
| 58, 3°: рівність носіїв | $\mu\ge0$ | $\mu=\delta_{(-1)}-\delta_{(1)}$, $H=x^2$: $H\mu=0$, $H(\operatorname{supp}\mu)=\{1\}$ |
| наслідок 2: $\|H\mu\|=\|\mu\|$ | $\mu\ge0$ | той самий приклад: $0<2$ |
| теорема 59 | $\mu(H^{-1}(K))<\infty$ | $H\equiv0$, $\mu=dx$: $\mu(H^{-1}\{0\})=+\infty$ |
| теорема 61, 1° | власність $K\circ H$ на носії $\mu$ | $H=x^2$, $\mu=x\,dx$, $K\equiv0$: $K(H\mu)=0$ означена, $(K\circ H)\mu$ — ні |
| (28) | $k\ne0$ | $k=0$: $d(x/k)$ не має сенсу, образ $dx$ при $x\mapsto0$ не існує |

## Застосування

### Ймовірність і статистика

> [!app] Розподіл випадкової величини — образ міри
> Випадкова величина — вимірне $X:\Omega\to\mathbb R^n$ на ймовірнісному просторі $(\Omega,P)$. Її **розподіл** — образ $XP$, і $P(X\in B)=P(X^{-1}(B))$ — це наслідок 1. Теорема 60 — «закон несвідомого статистика» $\mathbb E f(X)=\int f\,d(XP)=\int f(X(\omega))\,dP(\omega)$. $P$ скінченна, тож будь-яке вимірне $X$ — $P$-власне (теорема 59). Перетворення випадкових величин ($Y=X^2$, $Y=\log X$, $Y=AX+b$) — композиції образів (теорема 61), а формула густини (17₃) з гілками — стандартний «метод функції» (задача 1). Емпіричний розподіл $\frac1n\sum\delta_{(x_i)}$ переноситься за (21): $H$ просто застосовують до кожної точки вибірки.

### Machine learning і генеративні моделі

> [!ml] Генератор переносить шум у дані
> GAN, VAE-декодер, дифузійний семплер і нормалізаційний потік — усі задають відображення $G$, що переносить простий розподіл $\mu$ (гауссіану) у $G\mu\approx$ розподіл даних. Нормалізаційні потоки беруть $G$ гомеоморфізмом і рахують $\log$-густину за (17₃): $\log q(y)=\log p(G^{-1}(y))+\log|\det(G^{-1})'(y)|$. Звідси архітектурні вимоги до потоків: дешевий якобіан (трикутний, coupling layers). **Reparametrization trick** — теорема 60: $\nabla_\theta\mathbb E_{G_\theta\mu}f=\mathbb E_\mu\nabla_\theta f(G_\theta(z))$, бо $\int f\,d(G_\theta\mu)=\int f\circ G_\theta\,d\mu$, і похідна проходить під інтеграл за фіксованою $\mu$.

### Оптимальний транспорт

> [!app] Задача Монжа і транспортні відображення
> Монж шукає $T$ з $T\mu=\nu$, що мінімізує $\int c(x,T(x))\,d\mu$. Обмеження $T\mu=\nu$ — це рівняння на образ міри. На прямій оптимальне $T=F_\nu^{-1}\circ F_\mu$ — монотонне переставлення (задача 3); у $\mathbb R^n$ (Бреньє) — градієнт опуклої функції. Атомарну $\mu$ не можна перенести відображенням в атомарну $\nu$ з більшою кількістю атомів: (21) показує, що атом переходить в атом. Звідси перехід Канторовича до транспортних планів — мір на $X\times Y$ з заданими маргіналами (образами при проєкціях).

### Фізика і чисельні методи

> [!app] Перенесення маси потоком
> Якщо $\Phi_t$ — потік векторного поля $v$, то густина маси в момент $t$ — образ $\Phi_t\rho_0$. Формула (17₃) з якобіаном — інтегральна форма рівняння неперервності $\partial_t\rho+\operatorname{div}(\rho v)=0$; для бездивергентних (гамільтонових) потоків якобіан 1 — теорема Ліувілля, $d(\Phi_t^{-1}y)=dy$, як $d(x-h)=dx$ у (24₄). Лагранжеві методи частинок (SPH, PIC, молекулярна динаміка) апроксимують $\rho$ сумою мас $\sum m_i\delta_{(x_i)}$ і переносять її точно за (21), рухаючи частинки, — це дискретний образ міри.

### Бази даних і CS

> [!app] GROUP BY, гістограми, проєкції
> Таблиця з числовим стовпцем — зважена лічильна міра $\sum w_i\delta_{(r_i)}$ на множині рядків. `SELECT key, SUM(w) GROUP BY key` — її образ при $r\mapsto\mathrm{key}(r)$, і SUM по групі — маса образу в точці (наслідок 1, задача 4). Гістограма — образ емпіричної міри при відображенні «номер кошика». Маргінальний розподіл — образ при проєкції. Транзитивність (теорема 61) — це законність агрегування в кілька кроків (спершу за містами, потім за країнами). Для знакозмінних ваг (повернення, кредит/дебет) скорочення зменшують «повну варіацію» (теорема 58, 1°).

### Сигнали

> [!app] Зсуви і масштабування
> Зсув і гомотетія (приклади 3°–4°) — основні симетрії аналізу сигналів. Інваріантність $d(x-h)=dx$ робить згортку і перетворення Фур'є коваріантними до затримки. Правило $d(x/k)=dx/|k|$ — нормування вейвлетів $\psi_{a,b}(x)=|a|^{-1/2}\psi((x-b)/a)$ і масштабування спектра $\widehat{f(k\cdot)}(\xi)=|k|^{-1}\hat f(\xi/k)$.

## Термінологія

| uk | en | ru (Шварц) | fr |
|---|---|---|---|
| образ міри | image (push-forward) of a measure | образ меры | image d'une mesure |
| прообраз функції $H^*\varphi$ | pullback of a function | прообраз (функции) | image réciproque |
| власне відображення | proper map | собственное (непрерывное в бесконечности) отображение | application propre |
| $\mu$-власне відображення | $\mu$-proper map | μ-собственное отображение | application μ-propre |
| необмежено віддалятися | tend to infinity | неограниченно удаляться | tendre vers l'infini |
| зліченний на нескінченності | countable at infinity (σ-compact) | счётный в бесконечности | dénombrable à l'infini |
| паралельний перенос (зсув) | translation | параллельный перенос | translation |
| гомотетія | homothety (dilation) | гомотетия | homothétie |
| перенесення мас | transport of masses | перенос масс | transport de masses |

> [!verify] Термінологія
> Зі скану: «образом меры μ при линейном непрерывном отображении L»; «прообраз H*φ»; «собственным, или непрерывным в бесконечности»; «неограниченно удаляется»; «μ-собственное»; «теоремы о транзитивности образов мер»; «параллельный перенос»; «гомотетией с центром в начале координат и отношением k»; «переносом» масс. Французькі терміни — наші (Бурбакі: *mesure image*, *application propre*).

^verify-terms

## Код і тести

- `src/mathkit/core/image_measure.py`:
  - означення: `pullback` ($H^*\varphi$), `bump`;
  - атомарні міри: `image_atomic` (21) зі злиттям і скороченням, `apply_atomic`, `norm_atomic`, `support_atomic`, `mass_function`, `compose`;
  - густини: `apply_density`, `image_apply_density` (за означенням (4)), `image_density` (гілки, (17₃)), `translate_density` (24₄), `dilate_density` (28), `square_branches`, `gauss_pdf`, `chi2_1_pdf`, `rayleigh_pdf`;
  - власність: `preimage_radius` (теорема 55), `escapes` (наслідок);
  - задачі: `exp_quantile`, `empirical_cdf`, `normal_cdf`, `monotone_transport`, `group_by_sum`, `box_muller`.
- Тести: `tests/theorems/test_an_04_06_image_measure.py` (37; hypothesis — випадкові атомарні міри і поліноміальні $H$ для (4), (12), теореми 58 і 61; контрприклади на кожну умову).
- Рисунки: `src/mathkit/figures/analysis/an_04_image_measure.py` (10; дві анімації — стягування в точку і монотонний транспорт).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch04/ImageMeasure.lean`
> - власні відображення: `Atlas.An0406.proper_iff`, `Atlas.An0406.proper_iff_tendsto` (наслідок 55), `Atlas.An0406.proper_of_compact`, `Atlas.An0406.thm56`, `Atlas.An0406.cube_proper`;
> - образ міри (`Measure.map`): `Atlas.An0406.cor1`, `Atlas.An0406.cor2`, `Atlas.An0406.thm60`, `Atlas.An0406.thm61`, `Atlas.An0406.image_dirac`, `Atlas.An0406.linear`;
> - приклади 3°–4°: `Atlas.An0406.translate_lebesgue`, `Atlas.An0406.dilate_lebesgue`.

## Вправи

**1.** Доведіть, що для гомеоморфізму $H$ і $\mu\ge0$: $\operatorname{supp}H\mu=H(\operatorname{supp}\mu)$ і $H\mu(H(A))=\mu(A)$ для вимірної $A$.

> [!solution]-
> 1. **Міра:** $H(A)$ — $H\mu$-вимірна ⇔ $H^{-1}(H(A))=A$ — $\mu$-вимірна (ін'єктивність), і тоді $H\mu(H(A))=\mu(A)$ — *[[#^cor-60|наслідок 1]]*.
> 2. **Носій:** для $\mu\ge0$ точка поза носієм ⇔ має відкритий окіл нульової міри. $y\notin\operatorname{supp}H\mu$ ⇔ є відкритий $V\ni y$ з $H\mu(V)=\mu(H^{-1}(V))=0$ ⇔ $H^{-1}(y)\notin\operatorname{supp}\mu$ — *$V\mapsto H^{-1}(V)$ — бієкція між відкритими околами $y$ і $H^{-1}(y)$ (гомеоморфізм)*. ∎

**2.** Нехай $X$ компактний, $\mu\ge0$, $H:X\to Y$ неперервне. Доведіть $\|H\mu\|=\|\mu\|$ без теореми 60.

> [!solution]-
> 1. **$H\mu$ існує:** $H$ власне — *с. 619*; [[#^thm-57|теорема 57]].
> 2. **Повна маса:** для $\mu\ge0$ норма — це $\mu(1)$ (міра з компактним носієм застосовна до $1$, [[an.04.02 Radon measures on a locally compact space#^thm-extension|теорема 16]]); $H\mu(1)=\mu(1\circ H)=\mu(1)$. Додатність $H\mu$ — [[#^thm-58|58, 2°]], тож $\|H\mu\|=H\mu(1)$. ∎

**3.** Обчисліть образ $\mu=e^{-x}1_{x>0}\,dx$ при $H(x)=e^{-x}$ і поясніть результат.

> [!solution]-
> 1. **Гомеоморфізм** $]0,\infty[\to]0,1[$, $H^{-1}(y)=-\ln y$, $|(H^{-1})'(y)|=1/y$.
> 2. **Густина:** $q(y)=p(-\ln y)\cdot\frac1y=e^{\ln y}\cdot\frac1y=1$ на $]0,1[$ — *(17₃)*.
> 3. **Сенс:** $H\mu$ — рівномірна міра на $]0,1[$. Це «обернений» метод оберненої функції: $1-F(x)=e^{-x}$ переносить розподіл у рівномірний (інтегральне перетворення ймовірності). ∎

**4.** Доведіть, що $\mu\mapsto H\mu$ неперервне в такому сенсі: якщо $\mu_n=\sum_k c_k\delta_{(a_k^{(n)})}$, $a_k^{(n)}\to a_k$, $H$ неперервне, то $H\mu_n(\varphi)\to H\mu(\varphi)$ для $\mu=\sum c_k\delta_{(a_k)}$.

> [!solution]-
> $H\mu_n(\varphi)=\sum_kc_k\varphi(H(a_k^{(n)}))\to\sum_kc_k\varphi(H(a_k))$ — *(21), неперервність $\varphi\circ H$, скінченна сума*. Це прообраз широкої збіжності мір (§04.07): образ при неперервному $H$ зберігає широку збіжність (теорема про неперервне відображення). ∎

## Задачі

### Задача 1. Квадрат гауссової величини

$X\sim N(0,1)$. Знайдіть розподіл $Y=X^2$ як образ міри $\mu=\frac1{\sqrt{2\pi}}e^{-x^2/2}dx$ при $H(x)=x^2$.

> [!solution]- Розв'язок
> 1. **Існування:** $\|\mu\|=1$, $H$ неперервне ⇒ $\mu$-власне — *[[#^thm-59|теорема 59]]*.
> 2. **Гілки:** на $]0,\infty[$ і $]-\infty,0[$ $H$ — гомеоморфізм на $]0,\infty[$ з оберненими $G_\pm(y)=\pm\sqrt y$, $|G_\pm'|=\frac1{2\sqrt y}$; точка $0$ має $\mu$-міру нуль.
> 3. **Густина:** $\mu=\mu|_{x>0}+\mu|_{x<0}$, образ лінійний — *[[#^thm-58|58, 4°]]*; кожна частина за (17₃) дає $p(\pm\sqrt y)\frac1{2\sqrt y}$; сума $q(y)=\frac{e^{-y/2}}{\sqrt{2\pi y}}$, $y>0$.
> 4. **Перевірка (12):** $H\mu([0,t])=\mu([-\sqrt t,\sqrt t])$.
>
> ![[an.04.06-task-chi2.svg]]
>
> **Відповідь:** $\chi^2_1$ з густиною $e^{-y/2}/\sqrt{2\pi y}$; густина необмежена біля 0, хоча маса скінченна. Тест `test_task_chi2`.

### Задача 2. Метод оберненої функції розподілу

$F$ — неперервна строго зростаюча функція розподілу на $\mathbb R$, $\lambda$ — міра Лебега на $]0,1[$. Доведіть, що $F^{-1}\lambda$ має функцію розподілу $F$. Застосуйте до $\mathrm{Exp}(\lambda)$.

> [!solution]- Розв'язок
> 1. **Існування:** $\|\lambda|_{]0,1[}\|=1$, $F^{-1}$ неперервне — *[[#^thm-59|теорема 59]]*.
> 2. **Функція розподілу образу:** $F^{-1}\lambda(]-\infty,t])=\lambda\{u:F^{-1}(u)\le t\}=\lambda(]0,F(t)])=F(t)$ — *[[#^cor-60|наслідок 1]]; монотонність $F$*.
> 3. **Міра визначається функцією розподілу** (збігається на проміжках ⇒ на сходинках ⇒ на $\mathscr C$).
> 4. **Exp(λ):** $F(t)=1-e^{-\lambda t}$, $F^{-1}(u)=-\ln(1-u)/\lambda$.
>
> **Відповідь:** $F^{-1}\lambda=dF$; для експоненційного — $-\ln(1-U)/\lambda$. Тест `test_task_inverse_transform` (на 40 000 точках відстань Колмогорова < 0,01).

### Задача 3. Монотонне перенесення гауссіани в експоненційний розподіл

Знайдіть неспадне $T$ з $T\mu=\nu$, $\mu=N(0,1)$, $\nu=\mathrm{Exp}(1)$, і опишіть проміжні образи $T_t\mu$, $T_t=(1-t)\mathrm{id}+tT$.

> [!solution]- Розв'язок
> 1. **Побудова:** $T=F_\nu^{-1}\circ F_\mu=-\ln(1-\Phi(x))$. Відображення $F_\mu$ переносить $\mu$ у рівномірну на $]0,1[$ (інтегральне перетворення ймовірності, як у вправі 3: $F_\mu\mu(]0,s])=\mu\{F_\mu\le s\}=s$), а $F_\nu^{-1}$ — рівномірну в $\nu$ (задача 2) — *[[#^thm-61|теорема 61]]*.
> 2. **Монотонність:** композиція зростаючих.
> 3. **Інтерполяція:** $T_t$ — строго зростаюче (як опукла комбінація зростаючих), $T_t\mu$ — образ, частинки рухаються прямими й не перетинаються; при $t=1$ — $\nu$.
>
> ![[an.04.06-task-transport.webp]]
>
> **Відповідь:** $T(x)=-\ln(1-\Phi(x))$; $T_t\mu$ — геодезична Мак-Канна між $\mu$ і $\nu$ у просторі Вассерштейна $W_2$. Тест `test_task_monotone_transport`.

### Задача 4. GROUP BY як образ міри

Таблиця продажів: (Київ, 120), (Київ, −20), (Львів, 50), (Львів, 30). Опишіть SUM за містами як образ міри і порівняйте норми.

> [!solution]- Розв'язок
> 1. **Міра:** $\mu=120\delta_{r_1}-20\delta_{r_2}+50\delta_{r_3}+30\delta_{r_4}$ на множині рядків, $\|\mu\|=220$.
> 2. **Відображення:** $H(r)=$ місто; $H\mu=100\,\delta_{\text{Київ}}+80\,\delta_{\text{Львів}}$ — *(21): маси в спільному образі додаються*.
> 3. **Норми:** $\|H\mu\|=180<220$: повернення скоротилося з продажем — *[[#^thm-58|58, 1°]]; рівність була б для $\mu\ge0$ ([[#^cor-60|наслідок 2]])*.
>
> ![[an.04.06-task-groupby.svg]]
>
> **Відповідь:** SUM = маса образу в точці; $\|H\mu\|=180$. Тест `test_task_group_by`.

### Задача 5. Бокс — Мюллер

Доведіть, що $B(u_1,u_2)=\sqrt{-2\ln u_1}(\cos2\pi u_2,\sin2\pi u_2)$ переносить рівномірну міру на $]0,1[^2$ у $N(0,I_2)$.

> [!solution]- Розв'язок
> 1. **Розклад:** $B=P\circ(R\times A)$, де $R(u_1)=\sqrt{-2\ln u_1}$, $A(u_2)=2\pi u_2$, $P(r,\theta)=r(\cos\theta,\sin\theta)$ — *[[#^thm-61|теорема 61]]*.
> 2. **Радіус:** $R=F^{-1}(1-u_1)$ для $F(r)=1-e^{-r^2/2}$ (Релей), і $u_1\mapsto1-u_1$ зберігає рівномірну міру — *задача 2*; кут рівномірний на $]0,2\pi[$; міра-добуток переходить у добуток.
> 3. **Полярна заміна:** $N(0,I_2)$ у полярних координатах має густину $\frac1{2\pi}e^{-r^2/2}\,r\,dr\,d\theta$ — Релей × рівномірний кут. Якобіан $r$ — двовимірна (17₃), що спирається на (IV, 9; 72).
>
> ![[an.04.06-task-box-muller.svg]]
>
> **Відповідь:** образ — $N(0,I_2)$; радіус має густину $re^{-r^2/2}$. Тест `test_task_box_muller` (середні, коваріація, функція розподілу радіуса).

## Перевірка

- [ ] Звірка: [[#^verify-p617-image|с. 617–630]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-55|теорема 55]], [[#^proof-56|теорема 56]], [[#^proof-57|теорема 57]], [[#^proof-58|теорема 58]], [[#^proof-59|теорема 59]], [[#^proof-cor-60|наслідки 1–2]], [[#^proof-61|теорема 61]], [[#^proof-notation|(17₃)]].
- [ ] Прогалини: [[#^gap-thm-60|теорема 60 без доведення]], [[#^gap-vector-image|векторні міри з базою]], [[#^gap-forward-27|посилання вперед у (27)]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–4, задачі 1–5, застосування.

## Відкриті питання

- #q Довести теорему 60 у Шварцевій мові (верхні інтеграли, (IV, 6; 11)): де саме потрібна μ-власність $H$ для напівнеперервних знизу $f$?
- #q Шварц стверджує $\|H\vec\mu\|\le\|\vec\mu\|$ для векторних мір з базою (с. 628) без доведення. Як довести через напівваріацію?
