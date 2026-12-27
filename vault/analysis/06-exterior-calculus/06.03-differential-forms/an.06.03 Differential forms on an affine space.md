---
type: section
node: an.06.03
src: "schwartz-2 с. 110–128"
created: 2026-12-27
tags: [section]
---

# §06.03 Диференціальні форми в афінному просторі

*Differential forms on an affine space* · Т. 2, гл. VI. Зовнішнє диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.06.02 Orientation of a finite-dimensional real vector space|§06.02]]

Джерело: Шварц, «Анализ», т. 2, гл. VI §3, с. 110–128. Сторінки: `uv run mathkit pages schwartz-2 110 128`. У скані сторінки 100 і 120 переставлені: с. 120 лежить на місці с. 100.

> [!en] In a nutshell
> A **differential $p$-form** assigns to every point $x$ an alternating $p$-linear map $\omega(x)$. It is a field of measuring devices: give it $p$ small vectors at $x$, it returns a number.
> - In coordinates $\omega=\sum\omega_J\,dx_{j_1}\wedge\dots\wedge dx_{j_p}$, where $dx_i$ is the differential of the $i$-th coordinate function.
> - **Pullback** is the whole point. Any $C^1$ map $H$ carries forms backwards: $(H^*\omega)(x)(X,\dots)=\omega(H(x))(H'(x)X,\dots)$. It respects sums, wedge products and $df$. In practice: substitute $y=H(x)$, replace $dy_i$ by $dH_i$, multiply out.
> - Jacobian determinants appear by themselves: $dx\wedge dy=r\,dr\wedge d\varphi$.
> - In oriented Euclidean space, 1-forms and $(N-1)$-forms can be read as vector fields. Forms need no metric for this, fields do.

## Навіщо цей розділ

У курсі аналізу пишуть $\int f(x)\,dx$ і кажуть, що $dx$ — «просто позначення». Потім роблять заміну змінних, і з'являється якобіан, який треба пам'ятати. Потім — криволінійні інтеграли, потік, ротор, і в кожному свої правила.

У цьому параграфі $dx$ стає справжнім об'єктом, а правила зливаються в одне: **підстав і перемнож**. Якобіан вискакує сам, бо $d\varphi\wedge d\varphi=0$ і $dr\wedge d\varphi=-d\varphi\wedge dr$.

Для фізики це мова, якою написані аналітична механіка, термодинаміка й електродинаміка. Поле рухомого заряду, наприклад, одержується з закону Кулона самою лише заміною змінних ([[#^task-charge|задача 3]]).

## Розбір

### Поле ковекторів (с. 110–113)

> [!def] Диференціальна форма · с. 110–111 · *Differential form*
> Нехай $\Omega$ — відкрита множина афінного простору $E$, $\vec F$ — нормований простір. **Диференціальна форма** степеня $p$ на $\Omega$ зі значеннями в $\vec F$ — відображення $\omega$, що кожній точці $x\in\Omega$ ставить у відповідність $p$-ковектор $\omega(x)$: антисиметричне неперервне $p$-лінійне відображення $\vec E^p\to\vec F$. Форма класу $C^m$ — це $\omega\in C^m$ як функція від $x$.
>
> Форма степеня $0$ — функція. Якщо $\dim E=N<p$, форма нульова.
>
> *Спирається на:* [[an.06.01 Alternating multilinear maps#^def-form|p-ковектор]] · [[an.03.06 Higher-order derivatives#^def-cm|клас $C^m$]]

^def-differential-form

Варто розділяти два аргументи: **точка** $x$ — де стоїть прилад, і **вектори** $X_1,\dots,X_p$ — що ним міряють. Від точки залежність довільна, від векторів — лінійна й антисиметрична.

> [!thm] Теорема 12 · с. 111–113 · *Coordinate expression*
> Якщо $\dim E=N$ і вибрано координати, то кожна $p$-форма єдиним способом має вигляд
> $$\omega=\sum_{i_1<\dots<i_p}\omega_{i_1\dots i_p}\,dx_{i_1}\wedge\dots\wedge dx_{i_p}=\sum_J\omega_J\,dx_J.$$
> Тут $dx_i(x)\cdot X=X_i$. Форма належить класу $C^m$ ⇔ усі $\omega_J$ належать $C^m$; похідні беруть покоефіцієнтно.
>
> *Спирається на:* [[#^def-differential-form|означення]] · [[an.06.01 Alternating multilinear maps#^thm-5|базис $p$-ковекторів]] · [[an.03.03 Derivative of a map between affine spaces#^thm-product-target|похідна у добуток просторів]]

^thm-12

> [!proof]- Доведення
> 1. **Розкладаємо $\omega(x)$ у кожній точці** — *теорема про базис; коефіцієнти $\omega_J(x)=\omega(x)(e_{j_1},\dots,e_{j_p})$ єдині*.
> 2. **Простір $p$-ковекторів ототожнюємо** з добутком $\binom Np$ копій $\vec F$ — *той самий розклад*.
> 3. **Функція зі значеннями в добутку** належить $C^m$ ⇔ належить $C^m$ кожна компонента — *теорема $8_4$ гл. III*. ∎ Тест `test_thm12_coordinates`.

^proof-12

> [!gap] Три значення символу $dx_i$
> 1. У гл. III $dx_i$ — **число**, $i$-та координата приросту $dx$.
> 2. Тут $dx_i$ — **лінійна форма** $X\mapsto X_i$.
> 3. Або **стала диференціальна форма**, що в кожній точці дорівнює цій лінійній формі.
>
> Плутати друге з третім безпечно (як число $1$ і сталу функцію $1$). Плутати перше з рештою — ні: добуток чисел комутує, а $dx\wedge dy=-dy\wedge dx$.

^gap-three-meanings

![[an.06.03-one-forms.svg]]

> [!example] Форми на прямій, площині й у просторі · с. 113–115
> - **$\mathbb R$:** $A(x)\,dx$.
> - **$\mathbb R^2$:** $A\,dx+B\,dy$ і $A\,dx\wedge dy$, де $dx\wedge dy\,(X,Y)=X_1Y_2-X_2Y_1$ — орієнтована площа.
> - **$\mathbb R^3$:** 1-форма $A\,dx+B\,dy+C\,dz$; 2-форма $A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy$ (циклічний порядок); 3-форма $A\,dx\wedge dy\wedge dz$, де $dx\wedge dy\wedge dz$ — визначник із трьох векторів.
>
> *Спирається на:* [[#^thm-12|теорема 12]]

^ex-low-dim

### Добуток і диференціал функції (с. 115–119)

> [!def] Зовнішній добуток форм · с. 116 · *Wedge product*
> $(u\wedge v)(x)=u(x)\wedge v(x)$. Добуток поточковий, тож асоціативний, і $u\wedge v=(-1)^{pq}\,v\wedge u$ для степенів $p,q$.
>
> *Спирається на:* [[an.06.01 Alternating multilinear maps#^def-wedge|добуток ковекторів]] · [[an.06.01 Alternating multilinear maps#^thm-7-8|його властивості]]

^def-wedge-forms

У $\mathbb R^3$ добуток двох 1-форм із коефіцієнтами $a,b$ має коефіцієнти **векторного** добутку $a\times b$. Добуток 2-форми та 1-форми дає **скалярний**, трьох 1-форм — **мішаний** (формула (22)). Три різні «добутки векторів» — одна операція. Тест `test_eq22_products_in_space`.

> [!def] Диференціал функції · с. 117–118 · *The differential $df$*
> Для диференційовної $f:\Omega\to\vec F$ форма $df$ степеня $1$: $df(x)\cdot X=f'(x)\cdot X$. У координатах $df=\sum_i\frac{\partial f}{\partial x_i}dx_i$.
>
> Застосуємо до функції «$i$-та координата» — дістанемо саме $dx_i$. Позначення виправдане.
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-total|похідна]] · [[#^thm-12|теорема 12]]

^def-df

> [!warning] Друга похідна — не форма
> $f''(x)$ **симетрична** ([[an.03.06 Higher-order derivatives#^thm-schwarz|теорема Шварца]]), а форма антисиметрична. Єдине білінійне відображення, що є і тим, і тим, — нуль. Саме звідси в §06.04 вийде $d(df)=0$. Тест `test_second_derivative_is_not_a_form`.

> [!thm] Теорема 13 · с. 118–119 · *Jacobian minors*
> $$df_1\wedge\dots\wedge df_p=\sum_{i_1<\dots<i_p}\frac{D(f_1,\dots,f_p)}{D(x_{i_1},\dots,x_{i_p})}\,dx_{i_1}\wedge\dots\wedge dx_{i_p}.$$
>
> *Спирається на:* [[#^def-df|$df$]] · [[#^thm-12|теорема 12]] · [[an.06.01 Alternating multilinear maps#^thm-9|добуток лінійних форм — визначник]]

^thm-13

> [!proof]- Доведення
> 1. **Коефіцієнт** при $dx_J$ — значення форми на $(e_{i_1},\dots,e_{i_p})$ — *крок 1 теореми 12*.
> 2. **Добуток $p$ лінійних форм** на $p$ векторах — визначник $\det(df_k(x)\,e_{i_m})=\det\big(\frac{\partial f_k}{\partial x_{i_m}}\big)$. ∎ Тест `test_thm13_jacobian_minors`.
>
> Або напряму: підставити $df_k=\sum\frac{\partial f_k}{\partial x_i}dx_i$ і розкрити дужки за антикомутативністю.

^proof-13

> [!example] Сферичні координати · с. 119
> $x=r\sin\theta\cos\varphi,\ y=r\sin\theta\sin\varphi,\ z=r\cos\theta$ на $\mathbb R^3$ без півплощини $y=0,\ x\ge0$. Тоді
> $$dx=\sin\theta\cos\varphi\,dr+r\cos\theta\cos\varphi\,d\theta-r\sin\theta\sin\varphi\,d\varphi,\ \dots$$
> $$dx\wedge dy\wedge dz=r^2\sin\theta\;dr\wedge d\theta\wedge d\varphi.$$
> Порядок важливий: $d\theta\wedge dr\wedge d\varphi$ дало б мінус. Тест `test_eq28_29_spherical`.
>
> *Спирається на:* [[#^thm-13|теорема 13]]

^ex-spherical

![[an.06.03-spherical-cell.webp]]

### Прообраз (с. 120–125)

> [!def] Прообраз форми · с. 120–121 · *Pullback*
> Нехай $H:\Omega_0\to\Omega$ диференційовне, $\omega$ — $p$-форма на $\Omega$. Її **прообраз** — форма на $\Omega_0$:
> $$(H^*\omega)(x)\cdot(X_1,\dots,X_p)=\omega(H(x))\cdot\big(H'(x)X_1,\dots,H'(x)X_p\big).$$
> Для функції $H^*f=f\circ H$.
>
> *Спирається на:* [[#^def-differential-form|форма]] · [[an.03.03 Derivative of a map between affine spaces#^def-total|похідна]]

^def-pullback

Щоб виміряти вектори в $\Omega_0$, переносимо їх похідною в $\Omega$ і міряємо там. Приладу на $\Omega$ досить, щоб дістати прилад на $\Omega_0$.

![[an.06.03-polar-pullback.webp]]

> [!gap] Чому форми тягнуться назад, а вектори — ні
> Відображення $H$ може склеювати точки або не потрапляти в деякі. Векторне поле **вперед** не перенести: у точці $H(x_1)=H(x_2)$ вийде два вектори, а поза образом — жодного. Для форми питання завжди має відповідь: у точці $x$ дивимося на $\omega(H(x))$.
>
> Прямий образ форми визначений лише для $C^1$-дифеоморфізму: $H\omega_0=(H^{-1})^*\omega_0$ (зауваження на с. 121).

^gap-direction

> [!thm] Теорема 14 · с. 121–123 · *Pullback respects everything*
> 1. $H^*$ лінійне, і $H^*(u\wedge v)=H^*u\wedge H^*v$.
> 2. $H^*(df)=d(H^*f)=d(f\circ H)$.
> 3. $(K\circ H)^*=H^*\circ K^*$.
>
> *Спирається на:* [[#^def-pullback|прообраз]] · [[#^def-wedge-forms|добуток]] · [[#^def-df|$df$]] · [[an.03.04 Chain rule#^thm-chain|ланцюгове правило]]

^thm-14

> [!proof]- Доведення
> 1. **Добуток.** Значення $H^*(u\wedge v)$ на $X_1,\dots,X_{p+q}$ — це $\frac1{p!q!}\sum_\sigma\operatorname{sgn}\sigma\;u(H(x))(H'X_{\sigma_1},\dots)\,v(H(x))(H'X_{\sigma_{p+1}},\dots)$ — *означення*. Кожен множник — значення $H^*u$ або $H^*v$, тож сума дорівнює $H^*u\wedge H^*v$.
> 2. **Диференціал.** $(H^*df)(x)X=f'(H(x))\,H'(x)X=(f\circ H)'(x)X$ — *ланцюгове правило*.
> 3. **Композиція.** $(K\circ H)'(x)=K'(H(x))\circ H'(x)$ — *ланцюгове правило*. Тому вектори спершу переносить $H'$, а потім $K'$: $\omega(K(H(x)))(K'H'X_1,\dots)=(K^*\omega)(H(x))(H'X_1,\dots)$. ∎ Тест `test_thm14_pullback`; Lean: `Atlas.An0603.pull_comp`, `Atlas.An0603.pull_differential`.

^proof-14

> [!thm] Наслідки 1–2, правило · с. 123–124 · *Substitute and multiply*
> Нехай $y_i=H_i(x_1,\dots,x_n)$. Тоді
> $$H^*\Big(\sum\omega_J(y)\,dy_J\Big)=\sum\omega_J(H(x))\,dH_{j_1}\wedge\dots\wedge dH_{j_p}=\sum_{J,K}\omega_J(H(x))\,\frac{D(H_J)}{D(x_K)}\,dx_K.$$
> **Правило:** замінити $y_i$ на $H_i(x)$, $dy_i$ на $dH_i$ і перемножити.
>
> *Спирається на:* [[#^thm-14|теорема 14]] · [[#^thm-13|теорема 13]]

^cor-14

> [!proof]- Доведення
> $H^*$ зберігає суми й добутки, тож діє на кожен множник окремо — *теорема 14, 1*. $H^*(dy_i)=d(y_i\circ H)=dH_i$ — *теорема 14, 2*. Визначники дає теорема 13. ∎

^proof-cor-14

Звідси два прочитання формули $dx\wedge dy\wedge dz=r^2\sin\theta\,dr\wedge d\theta\wedge d\varphi$ (с. 124). Або $r,\theta,\varphi$ — функції на тій самій множині, і це **рівність** двох форм. Або зліва форма на одному просторі, а справа її **прообраз** на іншому. Звична вольність мови «та сама форма в інших змінних» ототожнює обидва — і теорема 14 пояснює, чому це безпечно.

> [!thm] Теорема $14_2$ · с. 124–125 · *One derivative is lost*
> Якщо $H\in C^m$, $\omega\in C^q$, то $H^*\omega\in C^{\min(m-1,\,q)}$. Для $p=0$ — $C^{\min(m,q)}$.
>
> *Спирається на:* [[#^def-pullback|прообраз]] · [[an.03.06 Higher-order derivatives#^thm-comp-cm|композиція класу $C^m$]]

^thm-14-2

> [!proof]- Доведення
> 1. **Форму читаємо як функцію** $\tilde\omega(y,Y_1,\dots,Y_p)=\omega(y)(Y_1,\dots,Y_p)$ — *вона класу $C^q$: полілінійна за $Y$*.
> 2. **Прообраз — композиція** $\tilde\omega\circ\tilde H$, де $\tilde H(x,X_1,\dots)=(H(x),H'(x)X_1,\dots)$.
> 3. **$\tilde H\in C^{m-1}$**, бо містить $H'$. Лишається теорема про композицію. ∎ Тест `test_thm14_2_loses_one_derivative`: $H(x)=x|x|$ класу $C^1$, а $H^*dy=2|x|\,dx$ лише неперервна.

^proof-14-2

**Форми на многовиді** (с. 125). На многовиді $V$ форма $\omega(x)$ приймає лише вектори, дотичні до $V$ у точці $x$. Решта означень ті самі. Кожна форма, задана довкола $V$, дає форму на $V$ обмеженням, тобто прообразом при вкладенні.

*Спирається на:* [[an.03.09 Differentiable manifolds#^thm-tangent|дотичний простір]].

### Форми й векторні поля (с. 126–127)

> [!thm] Відповідність · с. 126–127 · *Forms versus fields*
> В орієнтованому евклідовому просторі розмірності $N$, в орієнтованих ортонормованих координатах:
> 1. $\sum A_i\,dx_i\ \sim\ (A_1,\dots,A_N)$ — потрібна лише метрика;
> 2. $f\,dx_1\wedge\dots\wedge dx_N\ \sim\ f$ — потрібні об'єм і орієнтація;
> 3. $\sum_j\omega_j\,dx_1\wedge\dots\widehat{dx_j}\dots\wedge dx_N\ \sim\ \big((-1)^{N-j}\omega_j\big)_j$ — теж об'єм і орієнтація.
>
> Для $N=3$ форма $A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy$ відповідає полю $(A,B,C)$. Відповідність зберігає множення на функцію.
>
> *Спирається на:* [[#^thm-12|теорема 12]] · [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha|(N−1)-ковектор ↔ вектор]] · [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11|форма об'єму]]

^thm-fields

Знаки в пункті 3 — з §06.02: полю $A$ відповідає форма $(Y_1,\dots,Y_{N-1})\mapsto\xi(Y_1,\dots,Y_{N-1},A)$, об'єм паралелепіпеда, натягнутого на майданчик і вектор поля. Це і є **потік** через майданчик. Тест `test_eq42_fields`.

> [!gap] Пастка для $N=2$
> Тут $N-1=1$, і одній 1-формі відповідають **два** поля. Для $A\,dx+B\,dy$ перше — $(A,B)$, третє — $(-B,A)$, повернуте на $90°$. Перше рахує роботу вздовж кривої, друге — потік крізь неї. Автор у виносці сам визнає позначення $\sim$ невдалим, а всю відповідність — «архаїчною»: це спадок часів, коли форм ще не було.

^gap-plane

Практичний висновок: у криволінійних координатах формам нічого не треба, а поля вимагають коефіцієнтів Ламе. Робота — 1-форма, потік — 2-форма, густина — 3-форма. Стрілку малюють для кожного з них, але природа в них різна.

> [!verify] с. 111–119
> Звірте: (1)–(7) теорема 12; (8)–(19) приклади; (22) добутки в $\mathbb R^3$; (24) $df$; (26)–(27) теорема 13; (28) вирази $dx,dy,dz$ і (29).

^verify-p111

> [!verify] с. 120–127
> Звірте: (30) прообраз (с. 120, у скані на місці с. 100); (34), (35), ($35_2$) теорема 14; (40): у третьому виразі надруковано $\omega_{i_1\dots i_p}(x)$, має бути $\omega_{i_1\dots i_p}(H(x))$; теорема $14_2$; (41)–(43) відповідність зі знаком $(-1)^{N-j}$.

^verify-p120

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| похідна — форма | порядок $1$ | $f''$ симетрична: антисиметризація дає $0$ |
| $H^*\omega\in C^m$ | $H\in C^{m+1}$ | $H=x\lvert x\rvert$, $H^*dy=2\lvert x\rvert\,dx$ |
| прямий образ форми існує | $H$ — дифеоморфізм | $x\mapsto x^2$: дві відповіді для $y>0$, жодної для $y<0$ |
| 1-форма — диференціал функції | — | $x\,dy-y\,dx$ і форма кута нижче |
| $H^*(dx\wedge dy)\ne0$ | $H'$ оборотна | полярні координати при $r=0$ |

> [!counterex] Форма кута
> $\omega=\dfrac{x\,dy-y\,dx}{x^2+y^2}$ на $\mathbb R^2\setminus\{0\}$. Прообраз у полярних координатах — рівно $d\varphi$. Локально це диференціал кута. Глобально — ні: якби $\omega=dg$, то вздовж замкненої петлі $g$ повернулася б до того самого значення, а набігає $2\pi$. Форма **бачить дірку** в області; §06.04 і далі перетворять це спостереження на теорію.

^ex-angle

![[an.06.03-angle-form.webp]]

## Застосування

### Фізика

> [!app] Де в фізиці живуть форми
> - **1-форми:** робота $\vec F\cdot d\vec r$, елементарна теплота $\delta Q$, імпульс $\sum p_i\,dq_i$ (дія — його інтеграл).
> - **2-форми:** магнітний потік, густина струму, електромагнітне поле $F=E\wedge dt+B$ у просторі-часі, симплектична форма $\sum dq_i\wedge dp_i$ у механіці.
> - **3-форми:** густина заряду, маси, ймовірності.
>
> Заміна системи відліку чи координат — це прообраз. Величини, що не залежать від спостерігача, — ті, які можна записати формами без координат.

![[an.06.03-moving-charge.webp]]

> [!app] Термодинаміка
> Рівноважні стани — площина $(T,V)$. $\delta Q$ — чесна 1-форма, але не диференціал: «кількості теплоти в тілі» не існує. Другий закон каже, що $\delta Q/T$ — диференціал, і його функція — ентропія. Див. [[#^task-heat|задачу 5]].

### Ймовірність і Scientific ML

> [!app] Нормалізаційні потоки
> Густина ймовірності — $N$-форма, а не функція: при заміні змінних вона множиться на якобіан. Нормалізаційний потік — це дифеоморфізм $H$, і навчання підбирає його так, щоб прообраз гауссової форми збігся з формою даних: $\log p(x)=\log\rho(H(x))+\log|\det H'(x)|$. Композиція шарів — пункт 3 теореми 14: логарифми якобіанів додаються. Найстаріший приклад — Бокс–Мюллер, [[#^task-gauss|задача 4]].

> [!app] Автоматичне диференціювання
> *Reverse mode* — це прообраз 1-форм. Градієнт втрат $dL$ стоїть на виході, і кожен шар $H_k$ тягне його назад: $(H_n\circ\dots\circ H_1)^*dL=H_1^*\cdots H_n^*dL$. Тому метод у JAX зветься `vjp` (*vector–Jacobian product*). *Forward mode* штовхає вперед вектори. Коли вихід один, а параметрів мільйон, вигідно тягнути одну форму, а не штовхати мільйон векторів.

### Обчислювальна геометрія, CS

> [!app] Сітки й дискретні форми
> У методі скінченних елементів для рівнянь Максвелла $E$ зберігають на **ребрах**, а $B$ — на **гранях** сітки: 1-форму міряють уздовж відрізка, 2-форму — на майданчику. Елементи Неделека побудовані саме так. Якщо зберігати обидва поля у вершинах, з'являються фальшиві розв'язки.

## Термінологія

| uk | en | ru (переклад Шварца) | fr |
|---|---|---|---|
| диференціальна форма | differential form | дифференциальная форма | forme différentielle |
| $p$-ковектор | $p$-covector | $p$-ковектор | $p$-covecteur |
| прообраз форми | pullback | прообраз дифференциальной формы | image réciproque |
| прямий образ | pushforward | прямой образ | image directe |
| векторне поле | vector field | векторное поле | champ de vecteurs |
| функціональний визначник | Jacobian determinant | якобиан | déterminant fonctionnel |

> [!verify] Термінологія
> Шварц радить на окремі антисиметричні форми казати «$p$-ковектор», а «$p$-форма» лишити для полів (с. 111). «Прообраз» — «прообраз дифференциальной формы» (с. 121–124).

^verify-terms

## Код і тести

- `src/mathkit/core/differential_forms.py`: форма — функція $x\mapsto$ кососиметричний масив (алгебра — з `core/exterior_forms.py`, похідні — з `core/derivatives.py`):
  - `differential`, `wedge`, `pull`, `along`;
  - `flux_form`, `field_of_flux`, `field_of_top_minus_one`;
  - `polar`, `spherical`, `angle_form`, `solid_angle_form`, `coulomb`, `moving_charge`, `box_muller`, `gauss_form`.
- Тести: `tests/theorems/test_an_06_03_differential_forms.py` (14).
- Рисунки: `src/mathkit/figures/analysis/an_06_forms.py` (7, з них 4 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch06/DifferentialForms.lean`
> - прообраз `Atlas.An0603.pull`; теорема 14: `Atlas.An0603.pull_add`, `Atlas.An0603.pull_comp`, `Atlas.An0603.pull_differential`;
> - якобіани: `Atlas.An0603.polar_det`, `Atlas.An0603.spherical_det`;
> - задачі: `Atlas.An0603.area_form_polar`, `Atlas.An0603.moving_charge_dx`, `Atlas.An0603.action_angle`.

## Вправи

**1.** Обчисліть $H^*(x\,dy\wedge dz)$ для $H(u,v)=(u,\,v,\,uv)$.

> [!solution]-
> $dz=v\,du+u\,dv$. $x\,dy\wedge dz=u\,dv\wedge(v\,du+u\,dv)=uv\,dv\wedge du=-uv\,du\wedge dv$. ∎

**2.** Нехай $f_1,\dots,f_p$ пов'язані співвідношенням $\Phi(f_1,\dots,f_p)=0$, де $d\Phi\ne0$. Доведіть, що $df_1\wedge\dots\wedge df_p=0$.

> [!solution]-
> Беремо прообраз співвідношення: $\sum\Phi_i\,df_i=0$, де не всі $\Phi_i=\frac{\partial\Phi}{\partial y_i}$ нульові. Отже, в кожній точці $df_i$ лінійно залежні, а [[an.06.01 Alternating multilinear maps#^cor-8|добуток залежних форм — нуль]]. ∎

**3.** Доведіть, що $H^*\omega=0$ для кожної $p$-форми, якщо $\operatorname{rg}H'(x)<p$ усюди.

> [!solution]-
> Вектори $H'(x)X_1,\dots,H'(x)X_p$ лежать у просторі розмірності $<p$, тож залежні, а антисиметричне відображення на них дорівнює нулю. Зокрема, 2-форма, обмежена на криву, — нуль. ∎

## Задачі

### Задача 1. Закон площ за один рядок

Планета рухається в центральному полі. Знайдіть прообрази форм $x\,dx+y\,dy$ та $x\,dy-y\,dx$ у полярних координатах. Виведіть другий закон Кеплера.

> [!solution]- Розв'язок
> 1. **Перша:** $x\,dx+y\,dy=\frac12d(x^2+y^2)=r\,dr$ — *теорема 14, 2*.
> 2. **Друга:** $dx=\cos\varphi\,dr-r\sin\varphi\,d\varphi$, $dy=\sin\varphi\,dr+r\cos\varphi\,d\varphi$. Члени з $dr$ скорочуються: $x\,dy-y\,dx=r^2\,d\varphi$.
> 3. **Уздовж руху** друга форма дає $(x\dot y-y\dot x)\,dt$. Її похідна $x\ddot y-y\ddot x=0$, бо прискорення напрямлене вздовж $(x,y)$.
> 4. **Геометрія:** $\frac12r^2\,d\varphi$ — площа сектора.
>
> **Відповідь:** $r\,dr$ і $r^2\,d\varphi$; секторіальна швидкість $\frac12r^2\dot\varphi$ стала. Закон однаковий для кожної центральної сили, не лише для $\frac1{r^2}$. Тест `test_task_kepler`; Lean: `Atlas.An0603.area_form_polar`.

^task-kepler

### Задача 2. Чому поле точкового джерела — $1/r^2$

Знайдіть у сферичних координатах форму $\Theta=\dfrac{x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy}{r^3}$.

> [!solution]- Розв'язок
> 1. **Геометрично:** чисельник — потік поля $\vec r$, тобто $\Theta(Y_1,Y_2)=\frac1{r^3}\det(\vec r,Y_1,Y_2)$.
> 2. **На парі з $\partial_r$:** $\partial_r=\vec r/r$ пропорційний $\vec r$, визначник нульовий. Отже, члени з $dr$ зникають.
> 3. **На $(\partial_\theta,\partial_\varphi)$:** $\det(\vec r,\partial_\theta,\partial_\varphi)=r\cdot r^2\sin\theta$ — *формула (29)*.
>
> **Відповідь:** $\Theta=\sin\theta\,d\theta\wedge d\varphi$ — елемент тілесного кута. Від $r$ не залежить: потік крізь конус однаковий на кожній відстані. Тому сила спадає рівно як $1/r^2$, а повний потік точкового джерела — $4\pi$ (закон Гауса). Тест `test_task_solid_angle`.

^task-solid-angle

### Задача 3. Поле рухомого заряду без рівнянь Максвелла

Заряд рухається вздовж $x$ зі сталою швидкістю $v$ (одиниці з $c=1$). У його власній системі $F=\dfrac{(x'dx'+y'dy'+z'dz')\wedge dt'}{r'^3}$. Знайдіть $E$ і $B$ у лабораторії, якщо $x'=\gamma(x-vt)$, $t'=\gamma(t-vx)$, $\gamma=\frac1{\sqrt{1-v^2}}$.

> [!solution]- Розв'язок
> 1. **Поздовжня частина:** $dx'\wedge dt'=\gamma^2(dx-v\,dt)\wedge(dt-v\,dx)=\gamma^2(1-v^2)\,dx\wedge dt=dx\wedge dt$.
> 2. **Поперечна:** $dy\wedge dt'=\gamma\,dy\wedge dt+\gamma v\,dx\wedge dy$, $dz\wedge dt'=\gamma\,dz\wedge dt-\gamma v\,dz\wedge dx$.
> 3. **Збираємо** при $dx_i\wedge dt$: $E=\dfrac{\gamma\,(x-vt,\,y,\,z)}{r'^3}$, де $r'^2=\gamma^2(x-vt)^2+y^2+z^2$.
> 4. **Решта** — $B$: $B=\dfrac{\gamma v\,(0,-z,y)}{r'^3}=\vec v\times\vec E$.
>
> **Відповідь:** вище. Поле дивиться від **теперішнього** положення заряду, збоку посилене в $\gamma$ разів, попереду ослаблене в $\gamma^2$. Магнітне поле ми не вводили: воно з'явилося з $dt'$. Тест `test_task_moving_charge`; Lean: `Atlas.An0603.moving_charge_dx`. Рисунок — у застосуваннях.

^task-charge

### Задача 4. Як комп'ютер робить гауссові числа

Нехай $u_1,u_2$ рівномірні на $(0,1)$, $x=\sqrt{-2\ln u_1}\cos2\pi u_2$, $y=\sqrt{-2\ln u_1}\sin2\pi u_2$. Доведіть, що $x,y$ — незалежні стандартні нормальні.

> [!solution]- Розв'язок
> 1. **Форма розподілу:** $\frac1{2\pi}e^{-r^2/2}dx\wedge dy=\frac1{2\pi}e^{-r^2/2}\,r\,dr\wedge d\varphi$.
> 2. **Підставляємо:** $r^2=-2\ln u_1$ ⇒ $r\,dr=-\frac{du_1}{u_1}$, $e^{-r^2/2}=u_1$, $d\varphi=2\pi\,du_2$.
> 3. **Перемножуємо:** $\frac1{2\pi}\cdot u_1\cdot\big(-\frac{du_1}{u_1}\big)\wedge2\pi\,du_2=-du_1\wedge du_2$.
>
> **Відповідь:** прообраз гауссової форми — рівномірна (знак каже лише, що відображення міняє орієнтацію). Відображення взаємно однозначне, тож розподіли збігаються, а густина $\frac1{2\pi}e^{-(x^2+y^2)/2}$ розпадається в добуток. Одновимірний інтеграл $\int e^{-x^2/2}dx$ в елементарних функціях не береться, а у двох вимірах заважає лише множник $r$ — і він тут доречний. Тест `test_task_box_muller`.
>
> ![[an.06.03-task-box-muller.svg]]

^task-gauss

### Задача 5. Чому ентропія існує, а «запас теплоти» — ні

Для моля ідеального газу $\delta Q=c\,dT+\frac{RT}V\,dV$. Порівняйте теплоту на двох шляхах із $(T,V)=(1,1)$ у $(2,3)$: спершу нагрівання, потім розширення; і навпаки ($c=\frac32$, $R=1$). Знайдіть функцію, що стоїть за $\delta Q/T$.

> [!solution]- Розв'язок
> 1. **Нагріли, розширили:** $\frac32\cdot1+2\ln3$. **Розширили, нагріли:** $1\cdot\ln3+\frac32$. Різниця — $\ln3$.
> 2. **Отже, $\delta Q$ — не диференціал:** для $dg$ різниця дорівнювала б нулю.
> 3. **Ділимо на $T$:** $\frac{\delta Q}T=c\,\frac{dT}T+R\,\frac{dV}V=d(c\ln T+R\ln V)$.
>
> **Відповідь:** різниця теплот $\ln3$; ентропія $S=c\ln T+R\ln V+\text{const}$, її приріст $\frac32\ln2+\ln3$ на обох шляхах. Множник $\frac1T$ — інтегрувальний, як у методах для рівнянь першого порядку. Тест `test_task_heat`.
>
> ![[an.06.03-task-heat.svg]]

^task-heat

### Задача 6. Координати, у яких осцилятор тривіальний

$H=\frac12(p^2+\omega_0^2q^2)$. Нехай $q=\sqrt{\frac{2I}{\omega_0}}\sin\varphi$, $p=\sqrt{2I\omega_0}\cos\varphi$. Знайдіть прообраз $dq\wedge dp$ і рівняння руху в змінних $(\varphi,I)$.

> [!solution]- Розв'язок
> 1. **Диференціали:** $dq=\sqrt{\frac{2I}{\omega_0}}\cos\varphi\,d\varphi+\frac{\sin\varphi}{\sqrt{2I\omega_0}}dI$, $dp=-\sqrt{2I\omega_0}\sin\varphi\,d\varphi+\sqrt{\frac{\omega_0}{2I}}\cos\varphi\,dI$.
> 2. **Добуток:** $dq\wedge dp=(\cos^2\varphi+\sin^2\varphi)\,d\varphi\wedge dI=d\varphi\wedge dI$.
> 3. **Енергія:** $H=\omega_0I$.
> 4. **Рівняння Гамільтона** зберігають вигляд, бо залежать лише від форми $dq\wedge dp$ і функції $H$: $\dot\varphi=\frac{\partial H}{\partial I}=\omega_0$, $\dot I=-\frac{\partial H}{\partial\varphi}=0$.
>
> **Відповідь:** $d\varphi\wedge dI$; $I$ сталий, $\varphi$ росте рівномірно. Це змінні **дія — кут**. Дія $I$ — площа, обмежена траєкторією у фазовій площині, поділена на $2\pi$. Саме її Бор і Зоммерфельд прирівняли до $n\hbar$. Тест `test_task_action_angle`; Lean: `Atlas.An0603.action_angle`.

^task-action-angle

## Перевірка

- [ ] Формули зі скану: [[#^verify-p111|с. 111–119]], [[#^verify-p120|с. 120–127]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-12|теорема 12]], [[#^proof-13|теорема 13]], [[#^proof-14|теорема 14]], [[#^proof-cor-14|наслідки]], [[#^proof-14-2|теорема $14_2$]].
- [ ] Наші пояснення: [[#^gap-three-meanings|три значення $dx$]], [[#^gap-direction|чому назад]], [[#^gap-plane|пастка $N=2$]], [[#^ex-angle|форма кута]].
- [ ] Вправи 1–3, задачі 1–6 (наші).

## Відкриті питання

- #q Коли 1-форма є диференціалом? Необхідну умову дасть §06.04 ($d\omega=0$), достатню — лема Пуанкаре.
- #q Чи для кожної 1-форми на площині є інтегрувальний множник, як $\frac1T$? Локально на площині — так; у трьох вимірах уже ні. Звідки тоді другий закон для складних систем (теорема Каратеодорі)?
