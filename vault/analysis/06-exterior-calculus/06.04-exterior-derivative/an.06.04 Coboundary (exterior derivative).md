---
type: section
node: an.06.04
src: "schwartz-2 с. 128–150"
created: 2026-12-27
tags: [section]
---

# §06.04 Кограниця, або зовнішній диференціал

*The exterior derivative* · Т. 2, гл. VI. Зовнішнє диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.06.03 Differential forms on an affine space|§06.03]]

Джерело: Шварц, «Анализ», т. 2, гл. VI §4, с. 128–150. Сторінки: `uv run mathkit pages schwartz-2 128 150`.

> [!en] In a nutshell
> There is exactly one sensible way to differentiate a form: $d(\sum\omega_J\,dx_J)=\sum d\omega_J\wedge dx_J$. It raises the degree by one, and $d\circ d=0$ because mixed partials commute.
> - **Gradient, curl and divergence are the same operator** $d$ acting on 0-, 1- and 2-forms in $\mathbb R^3$. The identities $\operatorname{curl}\operatorname{grad}=0$ and $\operatorname{div}\operatorname{curl}=0$ are both $dd=0$.
> - $d$ commutes with pullback, so one may compute in any coordinates.
> - **Poincaré's lemma.** On a domain without holes, $d\omega=0$ implies $\omega=d\varpi$: potentials exist. On a domain with holes they may not: the angle form, the magnetic monopole.
> - Two of Maxwell's equations read $dF=0$.

## Навіщо цей розділ

Векторний аналіз зазвичай дають як набір формул: градієнт, ротор, дивергенція, таблиця тотожностей, окремі вирази для сферичних координат. Запам'ятати можна, зрозуміти — важко. Чому саме така комбінація похідних? Чому ротор є лише в тривимірному просторі?

Відповідь цього параграфа: операція одна. Вона діє на форми, не потребує ні метрики, ні орієнтації, ні координат. Ротор і дивергенція виходять, коли результат силоміць перекладають мовою стрілок. Ціна перекладу — усі ті коефіцієнти, які доводилося вчити.

Друга половина — про зворотну задачу: дано поле, чи є в нього потенціал? Відповідь залежить від **форми області**. Тут уперше аналіз починає бачити топологію.

## Розбір

### Означення й чотири властивості (с. 128–133)

> [!def] Зовнішній диференціал у координатах · с. 128 · *Exterior derivative*
> Для диференційовної $p$-форми $\omega=\sum_J\omega_J\,dx_J$
> $$d\omega=\sum_Jd\omega_J\wedge dx_J=\sum_{J,a}\frac{\partial\omega_J}{\partial x_a}\,dx_a\wedge dx_J .$$
> Це форма степеня $p+1$. Інша назва — **кограниця**. Форма найвищого степеня $N$ має $d\omega=0$.
>
> *Спирається на:* [[an.06.03 Differential forms on an affine space#^thm-12|запис у координатах]] · [[an.06.03 Differential forms on an affine space#^def-df|$df$]]

^def-d

У $\mathbb R^3$ (формули (2), (3)):

$$d(A\,dx+B\,dy+C\,dz)=\Big(\tfrac{\partial C}{\partial y}-\tfrac{\partial B}{\partial z}\Big)dy\wedge dz+\Big(\tfrac{\partial A}{\partial z}-\tfrac{\partial C}{\partial x}\Big)dz\wedge dx+\Big(\tfrac{\partial B}{\partial x}-\tfrac{\partial A}{\partial y}\Big)dx\wedge dy,$$

$$d(A\,dy\wedge dz+B\,dz\wedge dx+C\,dx\wedge dy)=\Big(\tfrac{\partial A}{\partial x}+\tfrac{\partial B}{\partial y}+\tfrac{\partial C}{\partial z}\Big)dx\wedge dy\wedge dz.$$

Перші коефіцієнти — ротор, другий — дивергенція. Нічого не придумано: просто розкрито дужки. Тест `test_eq2_3_rot_and_div`.

> [!thm] Теорема 15 · с. 129–132 · *Four properties*
> 1. Для функції $df$ — диференціал із §06.03.
> 2. $d$ лінійна.
> 3. $d(u\wedge v)=du\wedge v+(-1)^p\,u\wedge dv$, де $p=\deg u$.
> 4. $d(d\omega)=0$, якщо $\omega$ двічі диференційовна.
>
> *Спирається на:* [[#^def-d|означення]] · [[an.03.06 Higher-order derivatives#^thm-schwarz|симетрія других похідних]] · [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear|похідна білінійної функції]]

^thm-15

> [!proof]- Доведення
> 1. **Властивості 1–2** видно з означення.
> 2. **Порядок індексів неважливий:** формула правильна й тоді, коли $j_1,\dots,j_p$ не зростають — *перестановка дає той самий знак в обох частинах*.
> 3. **Добуток.** Для $u=\sum u_J\,dx_J$, $v=\sum v_K\,dx_K$: $d(u\wedge v)=\sum\big(\frac{\partial u_J}{\partial x_a}v_K+u_J\frac{\partial v_K}{\partial x_a}\big)dx_a\wedge dx_J\wedge dx_K$ — *правило добутку*. У першому доданку все на місці. У другому переставляємо $dx_a$ через $p$ множників $dx_J$: знак $(-1)^p$.
> 4. **$dd=0$.** $dd\omega=\sum\frac{\partial^2\omega_J}{\partial x_b\partial x_a}\,dx_b\wedge dx_a\wedge dx_J$. Похідна симетрична за $a,b$, а $dx_b\wedge dx_a$ — антисиметричний, тож доданки попарно знищуються. ∎ Тест `test_thm15_properties`; Lean: `Atlas.An0604.d_d`.

^proof-15

Мнемоніка автора: знак $(-1)^p$ з'являється, коли $d$ «перестрибує» через форму степеня $p$.

> [!thm] Наслідки · с. 132–133
> $d(f\,df_1\wedge\dots\wedge df_p)=df\wedge df_1\wedge\dots\wedge df_p$ для двічі диференційовних $f_i$. Тож координати $x_i$ нічим не кращі за будь-які інші функції.
>
> *Спирається на:* [[#^thm-15|теорема 15]]

^cor-15

> [!thm] Теорема 16 і наслідок · с. 133–134 · *Uniqueness; independence of coordinates*
> Операція з властивостями 1–4 єдина. Тому $d$ не залежить від системи координат.
>
> *Спирається на:* [[#^thm-15|теорема 15]]

^thm-16

> [!proof]- Доведення
> Нехай $\partial$ — ще одна така операція. За властивостями 2 і 3 вона обчислюється на $\sum\omega_J\,dx_{j_1}\wedge\dots$, якщо відомі $\partial\omega_J$ та $\partial(dx_j)$. Перше — $d\omega_J$ (властивість 1). Друге — $\partial\partial x_j=0$ (властивості 1 і 4). Отже, $\partial\omega=d\omega$. Операції, побудовані в двох системах координат, обидві мають ці властивості, тож збігаються. ∎

^proof-16

> [!gap] Чому не можна просто взяти похідну
> Набір усіх похідних $\frac{\partial\omega_j}{\partial x_a}$ теж виглядає розумно. Але при криволінійній заміні в нього проникають другі похідні самої заміни: для сталої форми $dx$ і заміни $x=u+v^2$ маємо $d(u+v^2)=du+2v\,dv$, і похідна коефіцієнта вже не нуль. Антисиметризація знищує саме цей «шум», бо другі похідні заміни симетричні. Тест `test_ex_d_needs_both_derivatives`. Щоб зберегти решту похідних, потрібна додаткова структура — зв'язність; так з'являється коваріантна похідна загальної теорії відносності.

^gap-antisym

> [!def] Замкнена форма; точна форма · с. 134, 143 · *Closed and exact forms*
> $\omega$ **замкнена** (коцикл), якщо $d\omega=0$. $\omega$ **точна**, якщо $\omega=d\varpi$; $\varpi$ — її **зовнішня первісна**. Точна форма (з $\varpi\in C^2$) замкнена.
>
> *Спирається на:* [[#^thm-15|теорема 15]]

^def-closed

> [!thm] Теорема 17 · с. 134–135 · *$d$ commutes with pullback*
> Якщо $H$ двічі диференційовне, а $\omega$ диференційовна, то $d(H^*\omega)=H^*(d\omega)$. Для функцій досить однієї похідної $H$.
>
> *Спирається на:* [[an.06.03 Differential forms on an affine space#^thm-14|властивості прообразу]] · [[#^cor-15|наслідки]]

^thm-17

> [!proof]- Доведення
> Для функції це $H^*df=d(H^*f)$ з §06.03. Для $\omega=\sum\omega_J\,dy_{j_1}\wedge\dots$: $H^*\omega=\sum(H^*\omega_J)\,dH_{j_1}\wedge\dots$. За наслідком $d(H^*\omega)=\sum d(H^*\omega_J)\wedge dH_{j_1}\wedge\dots$, бо $ddH_j=0$ — *тут потрібні другі похідні $H$*. А $d(H^*\omega_J)=H^*(d\omega_J)$. ∎ Тест `test_thm17_pullback`; Lean: `Atlas.An0604.d_pullback`.

^proof-17

Ця теорема — причина, чому рівняння фізики, записані через $d$, мають однаковий вигляд в усіх координатах. Наприклад, якщо $dF=0$ для нерухомого заряду, то й для рухомого: його поле — [[an.06.03 Differential forms on an affine space#^task-charge|прообраз]].

### Градієнт, дивергенція, ротор (с. 135–138)

> [!def] Три операції векторного аналізу · с. 135–137 · *grad, div, curl*
> Через [[an.06.03 Differential forms on an affine space#^thm-fields|відповідність форм і полів]]:
> - $\operatorname{grad}f$ ↔ $df$;
> - $\operatorname{rot}\vec A$ ↔ $d$ від 1-форми поля $\vec A$ (лише $N=3$, бо потрібно $2=N-1$);
> - $\operatorname{div}\vec A$ ↔ $(-1)^{N-1}d$ від $(N-1)$-форми поля $\vec A$; $\operatorname{div}\vec A=\sum\frac{\partial A_j}{\partial x_j}$.
>
> *Спирається на:* [[#^def-d|$d$]] · [[an.06.03 Differential forms on an affine space#^thm-fields|форми ↔ поля]]

^def-vector-analysis

| операція | форми | що потрібно від простору |
|---|---|---|
| $\operatorname{grad}$ | $0\to1$ | скалярний добуток |
| $\operatorname{rot}$ | $1\to2$ | скалярний добуток, орієнтація, $N=3$ |
| $\operatorname{div}$ | $N-1\to N$ | нічого, крім афінної структури |
| $\Delta$ | $0\to0$ | скалярний добуток |

Дивергенція не залежить від вибору об'єму $\xi$: він входить двічі — у переході до форми й назад — і скорочується.

> [!thm] Теорема 18 · с. 138 · *Vector identities*
> 1. $\operatorname{rot}\operatorname{grad}f=0$, $\operatorname{div}\operatorname{rot}\vec A=0$.
> 2. $\operatorname{div}\operatorname{grad}f=\Delta f=\sum\frac{\partial^2f}{\partial x_i^2}$ в ортонормованих координатах.
> 3. $\Delta\vec A=\operatorname{grad}\operatorname{div}\vec A-\operatorname{rot}\operatorname{rot}\vec A$ ($N=3$).
>
> *Спирається на:* [[#^thm-15|$dd=0$]] · [[#^def-vector-analysis|означення]]

^thm-18

> [!proof]- Доведення
> 1. Обидві — рівність $dd=0$, для функції й для 1-форми.
> 2. Підставляємо формули в координатах.
> 3. Перша компонента: $\frac\partial{\partial x}(A_x+B_y+C_z)-\big[\frac\partial{\partial y}(B_x-A_y)-\frac\partial{\partial z}(A_z-C_x)\big]=A_{xx}+A_{yy}+A_{zz}$ — *мішані похідні скорочуються*. Решта — циклічно. ∎ Тест `test_thm18_identities`.

^proof-18

### Що таке дивергенція (с. 139–141)

> [!thm] Механічний зміст дивергенції · с. 139–141 · *Rate of change of volume*
> Рідина тече зі швидкістю $\vec v$ класу $C^1$ (рух частинок класу $C^2$), $\Omega_t$ — область, яку в момент $t$ займають ті самі частинки, $V_t$ — її об'єм. Тоді
> $$\frac{dV}{dt}=\int_{\Omega_t}\operatorname{div}\vec v\,d\tau,\qquad\lim_{\Omega_t\to M}\frac1V\frac{dV}{dt}=(\operatorname{div}\vec v)(M).$$
> Рідина нестислива ⇔ $\operatorname{div}\vec v=0$.
>
> *Спирається на:* [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102|заміна змінних]] · [[an.04.11 Functions defined by series or integrals#^thm-115|похідна під інтегралом]]

^thm-volume

> [!proof]- Доведення
> 1. **Об'єм через початкові положення:** $V_t=\int_{\Omega_0}\Big|\frac{D(x,y,z)}{D(x_0,y_0,z_0)}\Big|dx_0dy_0dz_0$.
> 2. **Матриця Якобі** біля $t_0$: $E+(t-t_0)\,\vec v\,'+\dots$ Її визначник — $1+(t-t_0)\operatorname{tr}\vec v\,'+\dots$ — *лінійну частину дає лише діагональ*. А $\operatorname{tr}\vec v\,'=\operatorname{div}\vec v$.
> 3. **Диференціюємо під інтегралом** — *область обмежена, підінтегральна функція класу $C^1$ за $t$*. Момент $t_0$ довільний.
> 4. **Границя:** ділимо на об'єм і стягуємо до точки — *середнє неперервної функції*. ∎ Тест `test_eq29_volume_rate`.

^proof-volume

Той самий розрахунок, що у [[an.05.03 Linear differential equations#^thm-liouville|формулі Ліувілля]]: там слід матриці системи, тут — слід похідної поля.

![[an.06.04-divergence.webp]]

### Сферичні координати (с. 141–143)

> [!thm] Формули (32), (39), (40) · с. 141–143 · *Spherical coordinates*
> Нехай $\vec i,\vec j,\vec k$ — одиничні вектори в напрямках $r,\theta,\varphi$, $\vec A=A\vec i+B\vec j+C\vec k$.
> $$\operatorname{grad}f=\frac{\partial f}{\partial r}\vec i+\frac1r\frac{\partial f}{\partial\theta}\vec j+\frac1{r\sin\theta}\frac{\partial f}{\partial\varphi}\vec k,$$
> $$\operatorname{div}\vec A=\frac{\partial A}{\partial r}+\frac{2A}r+\frac{B\operatorname{ctg}\theta}r+\frac1r\frac{\partial B}{\partial\theta}+\frac1{r\sin\theta}\frac{\partial C}{\partial\varphi},$$
> $$\Delta f=\frac{\partial^2f}{\partial r^2}+\frac2r\frac{\partial f}{\partial r}+\frac{\operatorname{ctg}\theta}{r^2}\frac{\partial f}{\partial\theta}+\frac1{r^2}\frac{\partial^2f}{\partial\theta^2}+\frac1{r^2\sin^2\theta}\frac{\partial^2f}{\partial\varphi^2}.$$
>
> *Спирається на:* [[#^thm-17|теорема 17]] · [[#^def-vector-analysis|означення]] · [[an.06.03 Differential forms on an affine space#^ex-spherical|форма об'єму]]

^thm-spherical

> [!proof]- Доведення
> 1. **Словник:** $dr\sim\vec i$, $r\,d\theta\sim\vec j$, $r\sin\theta\,d\varphi\sim\vec k$ — *довжини зсувів уздовж координатних ліній*. Попарні добутки: $\vec i\sim r^2\sin\theta\,d\theta\wedge d\varphi$, $\vec j\sim r\sin\theta\,d\varphi\wedge dr$, $\vec k\sim r\,dr\wedge d\theta$.
> 2. **Градієнт:** $df=f_r\,dr+f_\theta\,d\theta+f_\varphi\,d\varphi$; переписуємо через $dr,\ r\,d\theta,\ r\sin\theta\,d\varphi$.
> 3. **Дивергенція:** $d(Ar^2\sin\theta\,d\theta\wedge d\varphi+Br\sin\theta\,d\varphi\wedge dr+Cr\,dr\wedge d\theta)=\big[(Ar^2)_r\sin\theta+(B\sin\theta)_\theta\,r+C_\varphi\,r\big]dr\wedge d\theta\wedge d\varphi$. Ділимо на $r^2\sin\theta$.
> 4. **Лапласіан** — дивергенція градієнта. ∎ Тест `test_eq39_40_spherical`.

^proof-spherical

> [!prop] Довільні ортогональні координати (наше доповнення) · *Lamé coefficients*
> Нехай $ds^2=\sum h_i^2\,du_i^2$, $H=h_1\cdots h_N$. Тоді
> $$\Delta f=\frac1H\sum_i\frac\partial{\partial u_i}\Big(\frac H{h_i^2}\frac{\partial f}{\partial u_i}\Big).$$
>
> *Спирається на:* [[#^thm-spherical|той самий розрахунок]]

^prop-lame

Доведення те саме: одиничний вектор $\vec e_i\sim h_i\,du_i$, його потік — $\frac H{h_i}du_{j}\wedge\dots$, градієнт має компоненти $\frac1{h_i}\frac{\partial f}{\partial u_i}$, форма об'єму — $H\,du_1\wedge\dots\wedge du_N$. Для циліндричних координат $h=(1,r,1)$, для сферичних $h=(1,r,r\sin\theta)$. Перевірте, що (40) виходить у два рядки: у гл. III на те саме знадобилося кілька сторінок.

### Зовнішня первісна: лема Пуанкаре (с. 143–150)

> [!thm] Теорема 19 (Пуанкаре) · с. 144 · *Poincaré lemma*
> Нехай $\omega$ — замкнена форма класу $C^1$ степеня $p\ge1$ на $\Omega$ зі значеннями в банаховому просторі. Припустімо, що в якихось координатах кожна пряма, паралельна осі, перетинає $\Omega$ по відкритому відрізку, який (якщо непорожній) перетинає координатну гіперплощину. Тоді існує $\varpi$ класу $C^1$ з $d\varpi=\omega$. Усі інші первісні — $\varpi+$ замкнена форма. Якщо $\omega\in C^m$, то й $\varpi$ можна взяти в $C^m$ (для $p=1$ — у $C^{m+1}$).
>
> *Спирається на:* [[#^thm-15|теорема 15]] · [[#^def-closed|замкнена форма]] · [[an.04.11 Functions defined by series or integrals#^thm-115|похідна під інтегралом]]

^thm-19

Умова на область виконана для паралелепіпеда й для кулі. Тому **локально** первісна є завжди.

> [!proof]- Доведення
> Індукція за розмірністю $N$. Для $N<p$ форма нульова.
> 1. **Виділяємо $dx_1$:** $\omega=dx_1\wedge L+M$, де $L,M$ не містять $dx_1$.
> 2. **Інтегруємо за $x_1$:** $\Lambda(x)=\int_0^{x_1}L(\xi,x_2,\dots,x_N)\,d\xi$ — *відрізок лежить в $\Omega$ за умовою*. $\Lambda\in C^1$ — *похідна під інтегралом*.
> 3. **Замкненість:** нехай $d'$ — диференціал лише за $x_2,\dots,x_N$. $0=d\omega=-dx_1\wedge d'L+dx_1\wedge\frac{\partial M}{\partial x_1}+d'M$. Члени з $dx_1$ і без нього нульові окремо: $d'L=\frac{\partial M}{\partial x_1}$, $d'M=0$.
> 4. **Рахуємо:** $d\Lambda=dx_1\wedge L+\int_0^{x_1}d'L\,d\xi=dx_1\wedge L+M(x_1,\dots)-M(0,x_2,\dots)$ — *крок 3 і формула Ньютона — Лейбніца*.
> 5. **Лишилося менше змінних:** $\omega-d\Lambda=M(0,x_2,\dots,x_N)=P$. Форма $P$ не містить ні $x_1$, ні $dx_1$, і $dP=d'M=0$. За припущенням індукції $P=d\theta$. Отже, $\omega=d(\Lambda+\theta)$.
> 6. **Гладкість:** інтеграл зберігає клас $C^m$. Для $p=1$ похідна функції $\varpi$ — це $\omega\in C^m$, тож $\varpi\in C^{m+1}$. ∎ Тест `test_thm19_primitives` (функція `primitive_book` робить рівно ці кроки).

^proof-19

> [!prop] Зіркові області (наше доповнення) · *The cone formula*
> Нехай разом із кожною точкою $x$ область містить відрізок $[0,x]$. Тоді первісна замкненої $\omega$ —
> $$(K\omega)(x)\cdot(X_2,\dots,X_p)=\int_0^1t^{p-1}\,\omega(tx)\cdot(x,X_2,\dots,X_p)\,dt.$$
>
> *Спирається на:* [[#^def-closed|замкнена форма]] · [[an.04.11 Functions defined by series or integrals#^thm-115|похідна під інтегралом]]

^prop-cone

> [!proof]- Доведення для $p=1$
> $f(x)=\int_0^1\sum_ix_i\,\omega_i(tx)\,dt$. Диференціюємо під інтегралом: $\partial_jf=\int_0^1\big[\omega_j(tx)+t\sum_ix_i\,\partial_j\omega_i(tx)\big]dt$. Замкненість: $\partial_j\omega_i=\partial_i\omega_j$. Тоді в дужках — $\frac d{dt}\big(t\,\omega_j(tx)\big)$, і інтеграл дорівнює $\omega_j(x)$. ∎ Для $p>1$ розрахунок такий самий, але довший; перевіряє його тест `test_thm19_primitives`.

^proof-cone

> [!thm] Наслідки 1–2 · с. 149–150 · *Potentials*
> На області з теореми 19:
> 1. $A_i=\frac{\partial f}{\partial x_i}$ для деякої $f$ ⇔ $\frac{\partial A_i}{\partial x_j}=\frac{\partial A_j}{\partial x_i}$ для всіх $i,j$.
> 2. $N=3$: $\operatorname{rot}\vec A=0$ ⇔ $\vec A=\operatorname{grad}f$; $\operatorname{div}\vec A=0$ ⇔ $\vec A=\operatorname{rot}\vec B$; кожна функція класу $C^1$ — чиясь дивергенція.
>
> *Спирається на:* [[#^thm-19|теорема 19]] · [[#^def-vector-analysis|словник]]

^cor-19

> [!counterex] Форма кута · с. 144–145
> $\omega=\frac{x\,dy-y\,dx}{x^2+y^2}$ замкнена на $\Omega=\mathbb R^2\setminus\{0\}$, але первісної на $\Omega$ не має.
>
> Доведення автора: на площині без променя первісна — кут $\varphi+\text{const}$. Якби була первісна на всій $\Omega$, вона збігалася б із ним там, де він визначений. Але з двох боків променя кут прямує до різних значень, $\varphi_0-\pi$ та $\varphi_0+\pi$. Позначення $d\varphi$ для цієї форми автор називає невдалим.
>
> Тест `test_ex_angle_form_closed_not_exact`; Lean: `Atlas.An0604.angle_closed`.
>
> *Спирається на:* [[#^thm-19|теорема 19]]

^ex-angle

![[an.06.04-angle.webp]]

> [!gap] Скільки «дірок» бачить $d$
> Замкнені форми за модулем точних — векторний простір $H^p(\Omega)$, **когомології де Рама**. Для площини без точки $\dim H^1=1$: кожна замкнена 1-форма — це $c\,\omega_{\text{кут}}+df$. Для простору без точки $H^1=0$, зате $\dim H^2=1$: дірку бачить форма тілесного кута. Отже, степінь форми — це «розмір» дірки: петля не ловить точку в просторі, а сфера ловить.

^gap-de-rham

> [!verify] с. 128–138
> Звірте: (1)–(3); теорема 15 і (5)–(7); (17); теореми 16–17; (22)–(26); теорема 18; зауваження a)–d) на с. 138. У виносці на с. 137 поле ротора названо «полярним»; за звичною термінологією (§06.02) воно **аксіальне** — схоже на описку.

^verify-p128

> [!verify] с. 139–150
> Звірте: ($29_5$)–($29_{10}$); (32)–(40); теорема 19: надруковано «при $p=0$ форма $\varpi$ належить класу $C^{m+1}$», за змістом і за доведенням на с. 149 має бути $p=1$; (42)–(50); у (47) надруковано $ddx_1\wedge dL$, має бути $ddx_1\wedge L$ (обидва нульові); (52).

^verify-p139

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $dd\omega=0$ | $\omega$ двічі диференційовна | $f=xy\frac{x^2-y^2}{x^2+y^2}$: мішані похідні в нулі різні |
| $dH^*=H^*d$ | $H$ двічі диференційовне | $H^*\omega$ може бути лише неперервною |
| замкнена ⇒ точна | область без дірок | [[#^ex-angle\|форма кута]], поле монополя |
| ротор — векторне поле | $N=3$ | $N=2$: функція; $N=4$: $6$ компонент |
| прямі лінії струму ⇒ $\operatorname{rot}=0$ | — | хибно: течія зсуву $\vec v=(y,0)$ |
| рух по колах ⇒ $\operatorname{rot}\ne0$ | — | хибно: вихор $\vec v=\frac{(-y,x)}{x^2+y^2}$ |

## Застосування

### Фізика

> [!app] Рівняння Максвелла
> Поле — 2-форма $F=E\wedge dt+B$ у просторі-часі. Рівняння без джерел — $dF=0$. Лема Пуанкаре дає $F=dA$, тобто потенціали $\varphi$ і $\vec A$. Другу пару рівнянь записують так само для «повернутої» форми, і лише там з'являється метрика. Див. [[#^task-maxwell|задачу 1]].

> [!app] Ефект Ааронова — Бома
> Електрони оминають довгий соленоїд. Зовні $\vec B=0$, тож сила нульова, але потенціал — рівно форма кута, і обхід навколо соленоїда дає фазу $\frac{e\Phi}\hbar$. Інтерференційна картина зсувається. Замкнена неточна форма виявляється спостережною величиною.

> [!app] Гідродинаміка
> $\operatorname{div}\vec v=0$ — нестисливість, $\operatorname{rot}\vec v$ — завихреність. Рівняння Нав'є — Стокса для завихреності не містить тиску, бо $\operatorname{rot}\operatorname{grad}p=0$. Тертя діє лише там, де завихреність є, — біля стінок і в сліді за тілом.

![[an.06.04-curl.webp]]

> [!app] Механіка
> $\theta=\sum p_i\,dq_i$, $d\theta=\sum dp_i\wedge dq_i$ — симплектична форма. Гамільтонове поле має нульову дивергенцію у фазовому просторі: $\sum\big(\frac{\partial^2H}{\partial q_i\partial p_i}-\frac{\partial^2H}{\partial p_i\partial q_i}\big)=0$. Це теорема Ліувілля, основа статистичної фізики.

### Scientific ML

> [!app] Мережі, що не можуть порушити закон
> Замість того щоб штрафувати $\operatorname{div}\vec v\ne0$ у функції втрат, мережа видає потенціал $\vec A$, а швидкість беруть як $\operatorname{rot}\vec A$. Нестисливість тоді виконана точно — це $dd=0$, і автоматичне диференціювання її не зіпсує. Так само гамільтонові мережі вчать функцію $H$, а не поле. За лемою Пуанкаре в області без дірок нічого не втрачено: кожне нестисливе поле має такий вигляд.

> [!app] Чи є поле градієнтом?
> Дифузійна модель вчить $\nabla\log p$, але мережа видає довільне векторне поле, і його ротор зазвичай не нуль. Перевірка — симетрія матриці Якобі (наслідок 1). Те саме питання — чи є в алгоритму навчання функція втрат: у змагальних мережах (GAN) її немає, тому траєкторії там крутяться.

### CS

> [!app] Дискретний $d$
> На сітці $d$ — матриця інцидентності з елементів $0,\pm1$: різниця значень на кінцях ребра, сума по ребрах грані. $dd=0$ виконується точно, а не наближено. Тому симулятори електромагнетизму на схемі Єе не накопичують магнітних зарядів. Та сама матриця для графа розкладає потік на градієнтну й циклічну частини: так ранжують команди за результатами матчів і шукають арбітраж між валютами.

## Термінологія

| uk | en | ru (переклад Шварца) | fr |
|---|---|---|---|
| зовнішній диференціал, кограниця | exterior derivative, coboundary | внешний дифференциал, кограница | différentielle extérieure, cobord |
| замкнена форма, коцикл | closed form, cocycle | замкнутая форма, коцикл | forme fermée, cocycle |
| точна форма | exact form | (кограница некоторой формы) | forme exacte |
| зовнішня первісна | potential, primitive | внешняя первообразная | primitive extérieure |
| ротор | curl | ротор | rotationnel |
| дивергенція | divergence | дивергенция, расхождение | divergence |
| калібрування | gauge | калибровка | jauge |

> [!verify] Термінологія
> «Кограница», «коцикл» — с. 134; «внешняя первообразная» — с. 143. Слово «точна» автор тут не вживає: воно наше, загальноприйняте.

^verify-terms

## Код і тести

- `src/mathkit/core/exterior_derivative.py` (форми — з `core/differential_forms.py`):
  - `partials`, `ext_d`, `div`, `rot`, `laplacian_orthogonal`;
  - `primitive_book` (доведення теореми 19), `primitive_cone`, `loop_integral`;
  - `dirac_potential`, `skate_form`, `parking`.
- Тести: `tests/theorems/test_an_06_04_exterior_derivative.py` (15).
- Рисунки: `src/mathkit/figures/analysis/an_06_exterior_derivative.py` (7, з них 6 анімацій).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch06/ExteriorDerivative.lean`
> - теорема 15: `Atlas.An0604.d_add`, `Atlas.An0604.d_d`; теорема 17: `Atlas.An0604.d_pullback`;
> - форма кута: `Atlas.An0604.angle_closed`;
> - задачі: `Atlas.An0604.symmetric_gauge`, `Atlas.An0604.van_der_waals`, `Atlas.An0604.contact_volume`, `Atlas.An0604.hydrogen_ground`.

## Вправи

**1.** Доведіть: якщо $u$ і $v$ замкнені, то $u\wedge v$ замкнена. Якщо до того ж $u$ точна, то $u\wedge v$ точна.

> [!solution]-
> $d(u\wedge v)=du\wedge v\pm u\wedge dv=0$. Якщо $u=dw$, то $d(w\wedge v)=dw\wedge v\pm w\wedge dv=u\wedge v$. ∎

**2.** Виведіть із теореми 15 тотожність $\operatorname{div}(\vec A\times\vec B)=\vec B\cdot\operatorname{rot}\vec A-\vec A\cdot\operatorname{rot}\vec B$.

> [!solution]-
> Нехай $a,b$ — 1-форми полів. $a\wedge b$ відповідає $\vec A\times\vec B$, тож $d(a\wedge b)$ — дивергенції. Водночас $d(a\wedge b)=da\wedge b-a\wedge db$, а добуток 2-форми й 1-форми — скалярний. ∎

**3.** Чи має первісну форма $\frac{x\,dx+y\,dy}{x^2+y^2}$ на площині без нуля?

> [!solution]-
> Так: $\frac12\ln(x^2+y^2)$. Дірка в області не забороняє первісну — вона лише знімає гарантію. ∎

## Задачі

### Задача 1. Половина рівнянь Максвелла

Нехай $F=(E_1dx+E_2dy+E_3dz)\wedge dt+B_1\,dy\wedge dz+B_2\,dz\wedge dx+B_3\,dx\wedge dy$, $c=1$. Розпишіть $dF=0$. Що означає $F=dA$ для $A=-\varphi\,dt+A_1dx+A_2dy+A_3dz$?

> [!solution]- Розв'язок
> 1. **Члени без $dt$:** $\operatorname{div}\vec B\;dx\wedge dy\wedge dz$.
> 2. **Члени з $dt$:** $dE\wedge dt$ дає $\operatorname{rot}\vec E$, а $\frac{\partial B_3}{\partial t}dt\wedge dx\wedge dy=\frac{\partial B_3}{\partial t}dx\wedge dy\wedge dt$ — *два переставляння*. Разом: $\big(\operatorname{rot}\vec E+\frac{\partial\vec B}{\partial t}\big)$ при $dy\wedge dz\wedge dt$ і т. д.
> 3. **Потенціали:** $dA=-d\varphi\wedge dt+\sum\frac{\partial A_i}{\partial t}dt\wedge dx_i+(\operatorname{rot}\vec A)$. Порівнюємо з $F$.
>
> **Відповідь:** $\operatorname{div}\vec B=0$ (немає магнітних зарядів), $\operatorname{rot}\vec E=-\frac{\partial\vec B}{\partial t}$ (закон Фарадея); $\vec E=-\operatorname{grad}\varphi-\frac{\partial\vec A}{\partial t}$, $\vec B=\operatorname{rot}\vec A$. Чотири рівняння — одне. Поле рухомого заряду задовольняє їх за теоремою 17 без жодних обчислень. Тест `test_task_maxwell`.

^task-maxwell

### Задача 2. Калібрування й монополь

а) Знайдіть векторний потенціал сталого поля $B\,dx\wedge dy$ двома способами: за доведенням теореми 19 та за формулою конуса. Чим вони різняться? б) Чи має потенціал поле монополя $\Theta=\sin\theta\,d\theta\wedge d\varphi$ на $\mathbb R^3\setminus\{0\}$?

> [!solution]- Розв'язок
> 1. **За книгою:** $\omega=dx\wedge(B\,dy)$, $L=B\,dy$, $\Lambda=Bx\,dy$. Залишок нульовий.
> 2. **Конус:** $\int_0^1t\,B\,(x\,dy-y\,dx)\,dt=\frac B2(x\,dy-y\,dx)$.
> 3. **Різниця:** $\frac B2(x\,dy+y\,dx)=d\big(\frac B2xy\big)$ — диференціал функції, як і має бути. Це **калібрування** Ландау й симетричне. Рівні енергії електрона (рівні Ландау) однакові, а хвильові функції на вигляд зовсім різні.
> 4. **Монополь:** $d\Theta=0$. $\Theta=d\big[(1-\cos\theta)\,d\varphi\big]$, але $(1-\cos\theta)d\varphi$ має особливість при $\theta=\pi$. Циркуляція по паралелі — $2\pi(1-\cos\theta)$. Якби потенціал $a$ був гладкий на всій сфері, його циркуляція по маленькому колу біля кожного полюса прямувала б до нуля. Але різниця циркуляцій — це потік між колами, $4\pi$. Суперечність.
>
> **Відповідь:** а) $Bx\,dy$ та $\frac B2(x\,dy-y\,dx)$; б) ні. Дірак помітив: щоб «струна» $\theta=\pi$ була невидима для електрона, фаза $\frac{e\cdot4\pi g}\hbar$ мусить бути кратною $2\pi$. Отже, один-єдиний монополь пояснив би, чому заряд квантований. Тест `test_task_gauges`; Lean: `Atlas.An0604.symmetric_gauge`.
>
> ![[an.06.04-gauges.svg]]
>
> ![[an.06.04-monopole.webp]]

^task-gauges

### Задача 3. Чи крутиться поплавець

Знайдіть ротор трьох плоских течій: $(-\omega y,\ \omega x)$, $\frac{(-y,\ x)}{x^2+y^2}$, $(y,\ 0)$. Як рухається маленький хрестик-поплавець у кожній?

> [!solution]- Розв'язок
> 1. **Форми:** $\omega(x\,dy-y\,dx)$, форма кута, $y\,dx$.
> 2. **Диференціали:** $2\omega\,dx\wedge dy$; $0$; $dy\wedge dx=-dx\wedge dy$.
> 3. **Поплавець:** мале тіло повертається зі швидкістю антисиметричної частини $\vec v\,'$, а це $\frac12\operatorname{rot}\vec v$.
>
> **Відповідь:** $2\omega$; $0$; $-1$. У вихорі $1/r$ поплавець ходить по колу, не повертаючись; у прямій течії зсуву — крутиться. Справжній торнадо: усередині — перше, зовні — друге. Тест `test_task_vortex`. Рисунок — у застосуваннях.

^task-vortex

### Задача 4. Енергія реального газу

Стан газу — $(T,V)$, $T\,dS=dU+p\,dV$. Виведіть з $d(dS)=0$ формулу для $\big(\frac{\partial U}{\partial V}\big)_T$. Обчисліть її для ідеального газу та для газу Ван дер Ваальса $p=\frac{RT}{V-b}-\frac a{V^2}$.

> [!solution]- Розв'язок
> 1. $dS=\frac{U_T}T\,dT+\frac{U_V+p}T\,dV$.
> 2. **Замкненість:** $\frac\partial{\partial V}\frac{U_T}T=\frac\partial{\partial T}\frac{U_V+p}T$, тобто $\frac{U_{TV}}T=\frac{U_{TV}+p_T}T-\frac{U_V+p}{T^2}$.
> 3. **Звідси** $U_V=T\,p_T-p$.
>
> **Відповідь:** $\big(\frac{\partial U}{\partial V}\big)_T=T\big(\frac{\partial p}{\partial T}\big)_V-p$: енергія визначається з рівняння стану, без калориметра. Ідеальний газ — $0$; Ван дер Ваальс — $\frac a{V^2}$: молекули притягуються, тож розширення в порожнечу охолоджує газ. Чотири «співвідношення Максвелла» термодинаміки — одне рівняння $dT\wedge dS=dp\wedge dV$, тобто $d(dU)=0$. Тест `test_task_thermodynamics`; Lean: `Atlas.An0604.van_der_waals`.

^task-gas

### Задача 5. Чому можна припаркуватися

Стан машини — $(x,y,\theta)$. Колеса не ковзають убік: $\omega=\sin\theta\,dx-\cos\theta\,dy=0$. Чи існує функція $f(x,y,\theta)$, стала вздовж кожного дозволеного руху?

> [!solution]- Розв'язок
> 1. **Припустімо, що є.** Дозволені швидкості — площина $\omega=0$, і на ній $df=0$. Тоді $\omega=g\,df$.
> 2. **Необхідна умова:** $d\omega=dg\wedge df$, тож $\omega\wedge d\omega=g\,df\wedge dg\wedge df=0$.
> 3. **Рахуємо:** $d\omega=\cos\theta\,d\theta\wedge dx+\sin\theta\,d\theta\wedge dy$, $\omega\wedge d\omega=-(\sin^2\theta+\cos^2\theta)\,dx\wedge dy\wedge d\theta\ne0$.
>
> **Відповідь:** ні. Обмеження на **швидкості** не є обмеженням на **положення** — такі системи звуть неголономними. Чотири рухи «повернутись на $\varepsilon$, вперед, повернутись назад, назад» дають зсув убік на $\approx\varepsilon$. Для двох змінних $\omega\wedge d\omega$ — 3-форма на площині, тобто нуль, і множник $g$ локально є завжди; звідси ентропія двопараметричних систем. Для більшої кількості змінних її існування — вже закон природи (Каратеодорі). Тест `test_task_parking`; Lean: `Atlas.An0604.contact_volume`.
>
> ![[an.06.04-task-parking.webp]]
>
> ![[an.06.04-contact.webp]]

^task-parking

### Задача 6. Основний стан атома водню

Рівняння Шредінгера в атомних одиницях: $-\frac12\Delta\psi-\frac1r\psi=E\psi$. Перевірте, що $\psi=e^{-r}$ та $\psi=re^{-r/2}\cos\theta$ — розв'язки, і знайдіть $E$.

> [!solution]- Розв'язок
> 1. **$e^{-r}$:** $\Delta\psi=\psi''+\frac2r\psi'=\big(1-\frac2r\big)\psi$ — *формула (40), від кутів не залежить*. Тоді $-\frac12\Delta\psi-\frac1r\psi=-\frac12\psi$: члени з $\frac1r$ скоротилися.
> 2. **$R(r)\cos\theta$, $R=re^{-r/2}$.** Кутова частина: $\frac{\operatorname{ctg}\theta}{r^2}(-\sin\theta)-\frac{\cos\theta}{r^2}=-\frac{2\cos\theta}{r^2}$.
> 3. **Радіальна:** $R'=\big(\frac1r-\frac12\big)R$, $R''=\big(\frac14-\frac1r\big)R$. Разом $R''+\frac2rR'-\frac2{r^2}R=\big(\frac14-\frac2r\big)R$.
> 4. **Отже,** $-\frac12\Delta\psi-\frac1r\psi=-\frac18\psi$.
>
> **Відповідь:** $E=-\frac12$ і $-\frac18$, тобто $-\frac1{2n^2}$ для $n=1,2$ ($13{,}6$ та $3{,}4$ еВ). Перехід між ними — ультрафіолетова лінія Лайман-$\alpha$. Тест `test_task_hydrogen`; Lean: `Atlas.An0604.hydrogen_ground`.

^task-hydrogen

## Перевірка

- [ ] Формули зі скану: [[#^verify-p128|с. 128–138]], [[#^verify-p139|с. 139–150]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-15|теорема 15]], [[#^proof-16|16]], [[#^proof-17|17]], [[#^proof-18|18]], [[#^proof-volume|дивергенція]], [[#^proof-spherical|сферичні координати]], [[#^proof-19|Пуанкаре]].
- [ ] Наші доповнення: [[#^gap-antisym|навіщо антисиметризація]], [[#^prop-lame|ортогональні координати]], [[#^proof-cone|формула конуса]], [[#^gap-de-rham|когомології]].
- [ ] Вправи 1–3, задачі 1–6 (наші).

## Відкриті питання

- #q Формулу конуса для $p>1$ доведено лише чисельно (тестом). Провести повне доведення через гомотопію?
- #q Достатність умови $\omega\wedge d\omega=0$ для інтегрувального множника — теорема Фробеніуса. Чи є вона у Шварца?
- #q Чому $d$ зветься **ко**границею? Відповідь — формула Стокса, §06.06.
