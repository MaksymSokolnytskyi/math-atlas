---
type: section
node: an.03.04
src: "schwartz-1 с. 230–247"
created: 2026-12-16
tags: [section]
---

# §03.04 Теорема про складену функцію

*Chain rule* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.03 Derivative of a map between affine spaces|§03.03]] · далі: [[an.03.05 Mean value inequality|§03.05]]

Джерело: Шварц, т. 1, с. 230–247. Сторінки: `uv run mathkit section an.03.04 --render`.

> [!en] In a nutshell
> Theorem 11 (chain rule): $h=g\circ f$ has derivative $h'(a)=g'(f(a))\circ f'(a)$, a composition of linear maps; in coordinates the Jacobian matrices multiply. Corollaries: 1) differentiation commutes with continuous linear maps; 2) Jacobian of a composite = product of Jacobians, written $\partial z_i/\partial x_k=\sum_j\partial z_i/\partial y_j\,\partial y_j/\partial x_k$; 3) Jacobians multiply; 4) if a bijection and its inverse are differentiable, $(f'(a))^{-1}=(f^{-1})'(b)$, so the dimensions agree; 5) $C^1\circ C^1\in C^1$. Theorem 12: for a continuous bilinear $B$, $(B(u_1,u_2))'=B(u_1',u_2)+B(u_1,u_2')$; this gives every product rule, including $d(u^m)=\sum u^k\,du\,u^{m-1-k}$ in a noncommutative algebra and the quotient rule. Change of variables: the wave equation $U_{xx}-v^{-2}U_{tt}=0$ in $\xi=x+vt$, $\eta=x-vt$ becomes $U_{\xi\eta}=0$, whence d'Alembert $U=f(x+vt)+g(x-vt)$. Polar coordinates (the meaning of $\partial/\partial r$, $\partial/\partial\varphi$), the Laplacian $\Delta=\partial_r^2+r^{-1}\partial_r+r^{-2}\partial_\varphi^2$, and the radial Laplacian $g''+\frac{n-1}rg'$.

## Навіщо цей розділ

Ланцюгове правило — найчастіше вживана теорема всього аналізу, а в машинному навчанні — буквально алгоритм: backpropagation і є теорема 11, застосована до композиції шарів з розумним порядком множення матриць. У Шварца вона виглядає однаково для чисел і для операторів у банахових просторах, бо похідна — лінійне відображення, а композиція лінійних відображень — природна операція. Звичне «$(g(f(x)))'=g'(f(x))f'(x)$» — окремий випадок, де лінійні відображення $\mathbb R\to\mathbb R$ — множення на числа, а композиція — їхній добуток.

Друга половина параграфа — **заміна змінних у диференціальних рівняннях**. Тут Шварц робить важливу річ: пояснює, що насправді означають скорочені формули на кшталт $\frac{\partial}{\partial r}=\cos\varphi\frac\partial{\partial x}+\sin\varphi\frac\partial{\partial y}$. У них ототожнено дві різні функції, $g$ і $g\circ P$, а точки, де беруться похідні, не вказано. Ця неточність — джерело плутанини в фізиці й ML. Вирази на кшталт $\partial L/\partial\theta$, де $L$ одночасно функція і параметрів, і активацій, — той самий випадок.

Що варто винести:
1. $h'(a)=g'(f(a))\circ f'(a)$. Для ланцюга $J=J_L\cdots J_1$ результат від порядку множення не залежить, а вартість — залежить: forward- і reverse-mode автодиференціювання.
2. Усі «правила добутку» — одна теорема 12 про білінійне $B$, і в некомутативній алгебрі $d(u^2)=du\,u+u\,du\ne2u\,du$.
3. Заміна змінних = композиція з дифеоморфізмом; формули типу (III, 4; 51) мають точний сенс лише з указанням, де береться кожна похідна.

## Розбір

### Теорема 11 (с. 230–231) · *Chain rule*

> [!thm] Теорема 11 · с. 230 · *Chain rule*
> $E,F,G$ — нормовані афінні простори, $\Omega\subset E$, $\Omega'\subset F$ відкриті, $f:\Omega\to\Omega'$, $g:\Omega'\to G$. Якщо $f$ має в $a$ похідну $f'(a)\in\mathcal L(\vec E;\vec F)$, а $g$ — у $b=f(a)$ похідну $g'(b)\in\mathcal L(\vec F;\vec G)$, то $h=g\circ f$ має в $a$ похідну
> $$h'(a)=g'(b)\circ f'(a)=g'(f(a))\circ f'(a).\tag{III, 4; 1}$$
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-total|повна похідна]] · [[an.03.03 Derivative of a map between affine spaces#^thm-total|теорема 8 (неперервність)]] · [[an.02.13 Normed vector spaces and Banach spaces#^gap-composition-norm|$\|v\circ u\|\le\|v\|\|u\|$]]

^thm-chain

> [!proof]- Доведення
> 1. **Прирости.** $\Delta\vec y=f(a+\vec{dx})-f(a)=f'(a)\vec{dx}+\vec\alpha\|\vec{dx}\|$, $\|\vec\alpha\|\to0$ при $\vec{dx}\to0$ (III, 4; 2). $\Delta\vec z=g(b+\Delta\vec y)-g(b)=g'(b)\Delta\vec y+\vec\beta\|\Delta\vec y\|$, $\|\vec\beta\|\to0$ при $\Delta\vec y\to0$ (III, 4; 3) — *означення (III, 3; 13) для $f$ і $g$*.
> 2. **Підстановка.** $\Delta\vec z=g'(b)f'(a)\vec{dx}+g'(b)\vec\alpha\|\vec{dx}\|+\vec\beta\|\Delta\vec y\|$ (III, 4; 4) — *лінійність $g'(b)$*.
> 3. **Оцінка залишку.** $\|\Delta\vec z-g'(b)f'(a)\vec{dx}\|\le\|g'(b)\|\|\vec\alpha\|\|\vec{dx}\|+\|\vec\beta\|(\|f'(a)\|\|\vec{dx}\|+\|\vec\alpha\|\|\vec{dx}\|)$, тобто
> $$\le\|\vec{dx}\|\bigl(\|g'(b)\|\|\vec\alpha\|+\|f'(a)\|\|\vec\beta\|+\|\vec\alpha\|\|\vec\beta\|\bigr)\tag{III, 4; 6}$$
> — *нерівність трикутника, $\|\Delta\vec y\|\le\|f'(a)\|\|\vec{dx}\|+\|\vec\alpha\|\|\vec{dx}\|$*.
> 4. **Дужка → 0.** $f$ диференційовна ⇒ неперервна в $a$ — *[[an.03.03 Derivative of a map between affine spaces#^thm-total|теорема 8]]*. Тож з $\vec{dx}\to0$ маємо $\Delta\vec y\to0$, отже, $\vec\alpha,\vec\beta\to0$.
> 5. $g'(b)\circ f'(a)$ — неперервне лінійне (композиція неперервних). За (III, 3; 13) це похідна $h$ в $a$.
>
> Lean: `Atlas.An0304.chain`. Тести: `test_chain_rule_jacobian_product`, `test_chain_rule_remainder_estimate`.

> [!gap] Тонке місце: $\vec\beta$ визначене лише при $\Delta\vec y\ne0$
> У кроці 1 $\vec\beta$ — функція від $\Delta\vec y$, а не від $\vec{dx}$. Якщо $\Delta\vec y=0$ для якихось $\vec{dx}\ne0$ (наприклад, $f$ стала на прямій), то $\vec\beta(\vec0)$ треба доозначити як $\vec0$ — саме тому в [[an.03.03 Derivative of a map between affine spaces#^def-total|§03.03]] домовились $\vec\varphi(\vec0)=\vec0$. Тоді $\vec\beta(\Delta\vec y)$ — композиція неперервної в нулі функції з $\Delta\vec y\to0$, і крок 4 коректний. Класична помилка «доведення» через частки $\frac{\Delta z}{\Delta y}\cdot\frac{\Delta y}{\Delta x}$ спотикається саме тут.

^gap-beta-zero

У диференціалах: $\vec{dy}=f'(x)\vec{dx}$ (III, 4; 7), $\vec{dz}=g'(y)\vec{dy}$ (III, 4; 8). Диференціал складеної функції отримуємо, підставивши $y=f(x)$ і $\vec{dy}=f'(x)\vec{dx}$:
$$\vec{dz}=h'(x)\vec{dx}=g'(f(x))\bigl(f'(x)\vec{dx}\bigr).\tag{III, 4; 9}$$
Це «інваріантність форми першого диференціала»: формула $\vec{dz}=g'(y)\vec{dy}$ правильна, чи $y$ незалежна змінна, чи функція від $x$.

![[an.03.04-chain-pushforward.svg]]

> [!verify] с. 230–231: теорема 11
> Звір: умови ($f$ — у $\Omega'$); (III, 4; 1)–(III, 4; 9), зокрема оцінку (III, 4; 6) (в останньому доданку — $\|\vec\alpha\|\|\vec\beta\|$).

^verify-p230-chain

### Наслідки 1–5 (с. 232–235) · *Corollaries*

> [!thm] Наслідок 1 · с. 232 · *Differentiation commutes with continuous linear maps*
> Якщо $f:\Omega\subset E\to F$ має похідну в $a$, а $g:F\to G$ — неперервне афінне, то $(g\circ f)'(a)=\vec g\circ f'(a)$ (III, 4; 10).
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv|теорема 8₂]]

^cor-linear

Застосування: якщо $E$ дійсний, а $\vec F$ комплексний, то множення на $\lambda\in\mathbb C$ — неперервне $\mathbb R$-лінійне $\vec F\to\vec F$. Тому $(\lambda\vec f)'=\lambda\vec f'$: з $(\sin x)'=\cos x$ отримуємо $(i\sin x)'=i\cos x$. Lean: `Atlas.An0304.linear_after`; тест `test_corollary1_linear_after`.

> [!thm] Наслідок 2 · с. 232–233 · *Jacobian of a composite*
> Для скінченновимірних $E,F,G$ з координатами $(x_k)_{k\in K}$, $(y_j)_{j\in J}$, $(z_i)_{i\in I}$ матриця Якобі $h=g\circ f$ в $a$ дорівнює добутку матриці Якобі $g$ у $b=f(a)$ на матрицю Якобі $f$ в $a$ (III, 4; 12):
> $$\frac{\partial H_i}{\partial x_k}(a)=\sum_{j\in J}\frac{\partial G_i}{\partial y_j}(b)\frac{\partial F_j}{\partial x_k}(a),\qquad H_i(x)=G_i(F_1(x),\dots,F_m(x)).\tag{III, 4; 11, 13}$$
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[an.03.03 Derivative of a map between affine spaces#^def-jacobian|матриця Якобі]] · [[al.01.08 The matrix algebra|добуток матриць]]

^cor-jacobian

**Скорочені позначення.** Шварц прямо називає їх «не зовсім коректними, але дуже зручними». Ототожнимо $h$ і $g$ — «одну функцію, виражену то через $x$, то через $y$». Точки, де беруться похідні, не пишемо, а замість $\partial F_j/\partial x_k$ пишемо $\partial y_j/\partial x_k$:
$$\frac{\partial z_i}{\partial x_k}=\sum_j\frac{\partial z_i}{\partial y_j}\frac{\partial y_j}{\partial x_k},\qquad\frac\partial{\partial x_k}=\sum_j\frac{\partial y_j}{\partial x_k}\frac\partial{\partial y_j}.\tag{III, 4; 14–16}$$

> [!gap] Що втрачає скорочений запис
> У (III, 4; 14) символ $\partial G_i/\partial x_k$ означає похідну $G_i\circ F$, а не $G_i$ (у $G_i$ змінних $x_k$ немає). Ліва частина береться в $a$, а перший множник правої — у $b=f(a)$. Для автодиференціювання це не педантизм. Вираз `grad(L)(theta)` — похідна $L\circ\text{model}$ за параметрами, тоді як $\partial L/\partial\hat y$ — похідна втрати за виходом мережі в точці $\hat y=\text{model}(\theta)$. Плутанина цих двох об'єктів — типова помилка в ручних backprop-виводах.

^gap-notation

> [!thm] Наслідок 3 · с. 234 · *Jacobians multiply*
> Якщо $\dim E=\dim F=\dim G=n$, то якобіан складеного відображення дорівнює добутку якобіанів:
> $$\frac{D(z_1,\dots,z_n)}{D(x_1,\dots,x_n)}=\frac{D(z_1,\dots,z_n)}{D(y_1,\dots,y_n)}\cdot\frac{D(y_1,\dots,y_n)}{D(x_1,\dots,x_n)}.\tag{III, 4; 16₂}$$
> Це й виправдовує дробове позначення якобіана.
>
> *Спирається на:* [[#^cor-jacobian|наслідок 2]] · $\det(AB)=\det A\det B$

^cor-jacobian-det

Тест: `test_corollary3_jacobians_multiply`.

> [!thm] Наслідок 4 · с. 234 · *Derivative of the inverse*
> $f$ — бієкція відкритої $\Omega\subset E$ на відкриту $\Omega'\subset F$, диференційовна в кожній точці **разом з оберненою** $f^{-1}$. Тоді $f'(a)$ — бієкція $\vec E\to\vec F$ і
> $$(f'(a))^{-1}=(f^{-1})'(b),\qquad b=f(a).\tag{III, 4; 17}$$
> Зокрема, скінченновимірні $E$ і $F$ мають однакову розмірність, матриця Якобі $f^{-1}$ у $b$ обернена до матриці Якобі $f$ в $a$, і $\frac{D(y)}{D(x)}=\bigl(\frac{D(x)}{D(y)}\bigr)^{-1}$ (III, 4; 18).
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv|похідна тотожного]]

^cor-inverse

> [!proof]- Доведення
> 1. $f\circ f^{-1}=I_F$, $f^{-1}\circ f=I_E$.
> 2. Похідна тотожного — тотожне лінійне — *[[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv|теорема 8₂]]*.
> 3. За теоремою 11: $f'(a)\circ(f^{-1})'(b)=I_{\vec F}$ і $(f^{-1})'(b)\circ f'(a)=I_{\vec E}$. Отже, $f'(a)$ — бієкція з оберненою $(f^{-1})'(b)$.
> 4. Лінійна бієкція скінченновимірних просторів зберігає розмірність — *лінійна алгебра*.
>
> Lean: `Atlas.An0304.inverse_left`. Тест: `test_corollary4_inverse`.

![[an.03.04-inverse-derivative.svg]]

> [!counterex] Без диференційовності оберненої — ні
> $f(x)=x^3$ — диференційовна бієкція $\mathbb R\to\mathbb R$, але $f'(0)=0$ не оборотне, бо $f^{-1}=\sqrt[3]{x}$ у нулі не диференційовна. Наслідок 4 вимагає диференційовності **обох**. Обернена задача — коли з оборотності $f'(a)$ випливає диференційовність $f^{-1}$ — це теорема про обернену функцію (§8).

^counterex-cube

Виноска Шварца (с. 234) іде ще далі: розмірність зберігає вже **гомеоморфізм** відкритих множин, без жодної диференційовності. Це теорема Брауера про інваріантність області, «методами, що нагадують с. 98». Диференційовний випадок, як бачимо, — одна строчка лінійної алгебри.

> [!thm] Наслідок 5 · с. 235 · *$C^1\circ C^1\in C^1$*
> Композиція двох неперервно диференційовних відображень неперервно диференційовна.
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded|композиція — неперервна білінійна]] · [[an.03.03 Derivative of a map between affine spaces#^def-c1|$C^1$]]

^cor-c1

> [!proof]- Доведення
> 1. $h'(x)=g'(f(x))\circ f'(x)$. $x\mapsto f'(x)$ неперервне за умовою; $x\mapsto g'(f(x))=(g'\circ f)(x)$ неперервне як композиція неперервних ($f$ неперервна, бо диференційовна) — *теорема 10 гл. II*.
> 2. Тож $x\mapsto(f'(x),g'(f(x)))$ неперервне в $\mathcal L(\vec E;\vec F)\times\mathcal L(\vec F;\vec G)$ — *[[an.02.06 Product topology#^prop-maps-into-product|зауваження після теореми 17]]*.
> 3. $(u,v)\mapsto v\circ u$ — неперервне білінійне в $\mathcal L(\vec E;\vec G)$ — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]*. Композиція неперервних — неперервна.

> [!verify] с. 232–235: наслідки 1–5
> Звір: (III, 4; 10) і приклад з $i\sin x$; позначення індексів ($I=\{1..l\}$ для $z$, $J=\{1..m\}$ для $y$, $K=\{1..n\}$ для $x$); (III, 4; 11)–(III, 4; 16₂) і фразу «не совсем корректные, но очень удобные»; (III, 4; 17), (III, 4; 18) і виноску про розмірність (гомеоморфізм, с. 98); доведення наслідку 5.

^verify-p232-corollaries

### Приклади обчислення похідних, теорема 12 (с. 235–239) · *Examples; derivative of $B(u_1,u_2)$*

**Приклад 1.** $u:\Omega\subset E\to\mathbb R$ диференційовна. $\arctan$ має похідну $\frac1{1+x^2}$, а для дійсних функцій похідне відображення — множення на число ([[an.03.03 Derivative of a map between affine spaces|зауваження 2°, с. 215]]). Тому
$$(\operatorname{arctg}u)'=\frac{u'}{1+u^2},\quad d(\operatorname{arctg}u)=\frac{du}{1+u^2};\qquad(\ln u)'=\frac{u'}u,\quad d(\ln u)=\frac{du}u\ (u>0).\tag{III, 4; 19–21}$$
Тут $u'(a)$ і праві частини — елементи спряженого $\vec E'$ (лінійні форми), а не числа. Lean: `Atlas.An0304.arctan_comp`, `Atlas.An0304.log_comp`; тест `test_arctan_and_log`.

> [!thm] Теорема 12 · с. 236 · *Derivative of $B(u_1,u_2)$*
> $\vec u_1:\Omega\to\vec F_1$, $\vec u_2:\Omega\to\vec F_2$ диференційовні (відп. $C^1$) на відкритій $\Omega\subset E$, $B:\vec F_1\times\vec F_2\to\vec G$ — неперервне білінійне. Тоді $x\mapsto B(\vec u_1(x),\vec u_2(x))$ диференційовне (відп. $C^1$) і
> $$(B(\vec u_1,\vec u_2))'(a)\vec X=B(\vec u_1'(a)\vec X,\vec u_2(a))+B(\vec u_1(a),\vec u_2'(a)\vec X),\tag{III, 4; 22}$$
> тобто $D_{\vec X}B(\vec u_1,\vec u_2)=B(D_{\vec X}\vec u_1,\vec u_2)+B(\vec u_1,D_{\vec X}\vec u_2)$ (III, 4; 23), $d(B(\vec u_1,\vec u_2))=B(\vec{du_1},\vec u_2)+B(\vec u_1,\vec{du_2})$ (III, 4; 24).
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[an.03.03 Derivative of a map between affine spaces#^thm-product-target|теорема 8₄]] · [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear|теорема 9₂]] · [[#^cor-c1|наслідок 5]]

^thm-bilinear-comp

> [!proof]- Доведення
> 1. Відображення — композиція $x\mapsto(\vec u_1(x),\vec u_2(x))$ з $E$ у $\vec F_1\times\vec F_2$ і $B$.
> 2. Перше диференційовне ($C^1$) — *[[an.03.03 Derivative of a map between affine spaces#^thm-product-target|теорема 8₄]]*; друге — *[[an.03.03 Derivative of a map between affine spaces#^thm-bilinear|теорема 9₂]]*, похідна $B'(\vec y_1,\vec y_2)(\vec Y_1,\vec Y_2)=B(\vec Y_1,\vec y_2)+B(\vec y_1,\vec Y_2)$.
> 3. Теорема 11 (відп. наслідок 5) дає (III, 4; 22).
>
> Lean: `Atlas.An0304.bilinear_comp`, `Atlas.An0304.product`.

> [!verify] Нумерація формул стрибає: (III, 4; 24) → (III, 4; 32)
> На с. 237 після (III, 4; 24) йде (III, 4; 32). Виноска редактора пояснює: «тут і далі нумерація формул відповідає оригіналу». Отже, у французькому оригіналі між ними є (III, 4; 25–31), яких у перекладі немає. Варто звірити, що саме пропущено.

^verify-p237-numbering

**Механіка.** Для векторів $\vec u(t),\vec v(t)$ орієнтованого евклідового 3-простору:
$$(\vec u\,|\,\vec v)'=(\vec u'\,|\,\vec v)+(\vec u\,|\,\vec v'),\qquad(\vec u\wedge\vec v)'=\vec u'\wedge\vec v+\vec u\wedge\vec v'.\tag{III, 4; 32}$$
Тут $t\in\mathbb R$, тож замість похідних відображень — похідні вектори ($\vec X=1$ у (III, 4; 22)). Для $m$-лінійного $B$:
$$B^{*\prime}(a)\vec X=\sum_{j=1}^mB\bigl(\vec u_1(a),\dots,\vec u_j'(a)\vec X,\dots,\vec u_m(a)\bigr),\tag{III, 4; 33}$$
зокрема мішаний добуток $(\vec u,\vec v,\vec w)'=(\vec u',\vec v,\vec w)+(\vec u,\vec v',\vec w)+(\vec u,\vec v,\vec w')$ (III, 4; 34). Тест: `test_theorem12_scalar_and_cross`.

> [!thm] Степінь в алгебрі операторів · с. 238
> Для нормованого $\vec H$ відображення $u\mapsto u^m=u\circ\dots\circ u$ на $\mathcal L(\vec H;\vec H)$ диференційовне, і
> $$d(u^m)=du\circ u^{m-1}+u\circ du\circ u^{m-2}+\dots+u^{m-1}\circ du.\tag{III, 4; 35}$$
> Для $\vec H=\mathbb K$ алгебра комутативна, і це $d(x^m)=mx^{m-1}dx$.
>
> *Спирається на:* [[#^thm-bilinear-comp|теорема 12 (для $m$-лінійного)]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]

^prop-power

Тести: `test_power_rule_noncommutative`, `test_power_rule_naive_fails` (для $u=E_{12}$, $du=E_{21}$: $u\,du+du\,u=I\ne2u\,du$).

**Приклад 3 (частка).** $\vec u:\Omega\to\vec F$, $v:\Omega\to\mathbb K$, $v\ne0$:
$$d\Bigl(\frac{\vec u}v\Bigr)=\frac{v\,\vec{du}-dv\,\vec u}{v^2}.\tag{III, 4; 36}$$
Доведення: $\vec u/v$ — композиція $x\mapsto(\vec u(x),1/v(x))$ і білінійного $(\vec u,\lambda)\mapsto\lambda\vec u$, а $d(1/v)=-dv/v^2$ за прикладом 1. Lean: `Atlas.An0304.quotient`; тест `test_quotient_rule`.

### Заміна змінних (с. 239–242) · *Change of variables*

Схема Шварца. Функція $g$ змінної $x$ задовольняє рівняння з частинними похідними. Робимо заміну $y=f(x)$, де $f$ — бієкція, диференційовна разом з оберненою, і шукаємо рівняння для $g$ як функції $y$. Ключ — $\frac{dg}{dx}=\frac{dg}{dy}\circ f'(x)$ (теорема 11). Підставивши це в старе рівняння і виразивши $x=f^{-1}(y)$, отримуємо **нове рівняння**. $x$ — «стара змінна», $y$ — «нова».

> [!example] Рівняння коливань струни · с. 239–242
> $$\frac{\partial^2\vec U}{\partial x^2}-\frac1{v^2}\frac{\partial^2\vec U}{\partial t^2}=\vec0,\qquad v=\sqrt{T/\rho}.\tag{III, 4; 37, 38}$$
> $\vec U(x,t)=\overrightarrow{M_0M}$ — зміщення точки струни з абсцисою $x$ у момент $t$ (малі поперечні коливання), $T$ — натяг, $\rho$ — лінійна густина. Розмірність: $\sqrt{mlt^{-2}/ml^{-1}}=lt^{-1}$ — швидкість.
> 1. **Заміна** $\xi=x+vt$, $\eta=x-vt$ (III, 4; 39), обернена — лінійна $x=\frac{\xi+\eta}2$, $t=\frac{\xi-\eta}{2v}$ (III, 4; 40). $\vec U^*(\xi,\eta)=\vec U\bigl(\frac{\xi+\eta}2,\frac{\xi-\eta}{2v}\bigr)$ (III, 4; 41), $\vec U(x,t)=\vec U^*(x+vt,x-vt)$ (III, 4; 42).
> 2. **Перші похідні** — *[[#^cor-jacobian|наслідок 2]]*: $\frac{\partial\vec U}{\partial x}=\frac{\partial\vec U}{\partial\xi}+\frac{\partial\vec U}{\partial\eta}$, $\frac{\partial\vec U}{\partial t}=v\bigl(\frac{\partial\vec U}{\partial\xi}-\frac{\partial\vec U}{\partial\eta}\bigr)$ (III, 4; 43).
> 3. **Другі** (ще раз ланцюг для кожної першої): $\frac{\partial^2\vec U}{\partial x^2}=\vec U_{\xi\xi}+2\vec U_{\xi\eta}+\vec U_{\eta\eta}$, $\frac1{v^2}\frac{\partial^2\vec U}{\partial t^2}=\vec U_{\xi\xi}-2\vec U_{\xi\eta}+\vec U_{\eta\eta}$ (III, 4; 44).
> 4. **Різниця**: $\vec U_{xx}-v^{-2}\vec U_{tt}=4\vec U_{\xi\eta}$ (III, 4; 45). Точно, без змішування $\vec U$ і $\vec U^*$: ліва частина в $(x,t)$, права — $4\frac{\partial^2\vec U^*}{\partial\xi\partial\eta}(x+vt,x-vt)$ (III, 4; 46).
> 5. **Нове рівняння** $\frac{\partial^2\vec U^*}{\partial\xi\partial\eta}=0$ (III, 4; 47). $\partial\vec U^*/\partial\xi$ не залежить від $\eta$, тобто є функцією $\xi$. Тоді $\vec U^*$ — її первісна за $\xi$ плюс функція $\eta$: $\vec U^*=\vec f(\xi)+\vec g(\eta)$ (III, 4; 47₂).
> 6. **Відповідь** (д'Аламбер): $\vec U(x,t)=\vec f(x+vt)+\vec g(x-vt)$ (III, 4; 48).
>
> «Довільні» функції — неточно. Щоб обґрунтувати заміну в других похідних (теорема 19, §6), $\vec U$ має бути двічі диференційовним, тобто $\vec f,\vec g$ — двічі диференційовні.
>
> Lean: `Atlas.An0304.travelling_wave` (крок 2 для одного доданка). Тести: `test_dalembert_solves_wave`, `test_wave_change_of_variables`.

^example-wave

![[an.03.04-wave-anim.webp]]

![[an.03.04-characteristics.svg]]

> [!gap] Що «довільні» насправді
> Крок 5 потребує трохи більше, ніж каже Шварц. Висновок «$\partial_\eta h=0$ ⇒ $h$ не залежить від $\eta$» правильний на **опуклій** (або хоча б «$\eta$-зв'язній») області — за теоремою про скінченні прирости (§5). На всій площині $(\xi,\eta)$ це так. А для струни на відрізку $[A,B]$ з крайовими умовами $\vec U(A,t)=\vec U(B,t)=0$ звідси виходить ще й $\vec g(s)=-\vec f(2A-s)$ і періодичність — стоячі хвилі. Це вже наступний крок, якого в книзі немає.

^gap-arbitrary

> [!verify] с. 239–242: заміна змінних, струна
> Звір: формулювання схеми («старая/новая переменная»); (III, 4; 37)–(III, 4; 48), зокрема (III, 4; 40) ($t=\frac{\xi-\eta}{2v}$), знаки в (III, 4; 44), множник 4 у (III, 4; 45); виноски (про теорему 19 і про малу зміну довжини струни).

^verify-p239-wave

### Полярні координати й лапласіан (с. 242–247) · *Polar coordinates, Laplacian*

**Точний сенс (III, 4; 51).** $g:\mathbb R^2\to G$, $(x,y)\mapsto g(x,y)$, і $P:(r,\varphi)\mapsto(x,y)=(r\cos\varphi,r\sin\varphi)$ (III, 4; 52). Шварц попереджає: $(r,\varphi)$ — звичайна точка площини, а полярними координатами вона стає для свого образу. $P$ диференційовне з матрицею Якобі
$$\begin{pmatrix}\cos\varphi&-r\sin\varphi\\\sin\varphi&r\cos\varphi\end{pmatrix}\tag{III, 4; 53}$$
(виноска: за теоремою 8₄ досить диференційовності координат, а $(r,\varphi)\mapsto\cos\varphi$ — композиція проєкції й косинуса). Отже, для $g^*=g\circ P$:
$$\frac{\partial g^*}{\partial r}(r,\varphi)=\cos\varphi\,\frac{\partial g}{\partial x}(r\cos\varphi,r\sin\varphi)+\sin\varphi\,\frac{\partial g}{\partial y}(\dots),\quad\frac{\partial g^*}{\partial\varphi}=-r\sin\varphi\,\frac{\partial g}{\partial x}+r\cos\varphi\,\frac{\partial g}{\partial y}\tag{III, 4; 54}$$
— і скорочений запис (III, 4; 51), (III, 4; 55) з ототожненням $g^*=g$. Lean: `Atlas.An0304.polar_jacobian`.

![[an.03.04-polar-frame.svg]]

**Обернене (III, 4; 56).** $P$ сюр'єктивне, але не ін'єктивне — у точки безліч полярних координат. Тож $P'$ не мусить бути бієкцією. Але там, де якобіан $r\ne0$ (тобто $(x,y)\ne0$), систему (III, 4; 54) можна розв'язати:
$$\frac{\partial g}{\partial x}=\cos\varphi\frac{\partial g^*}{\partial r}-\frac{\sin\varphi}r\frac{\partial g^*}{\partial\varphi},\qquad\frac{\partial g}{\partial y}=\sin\varphi\frac{\partial g^*}{\partial r}+\frac{\cos\varphi}r\frac{\partial g^*}{\partial\varphi}.\tag{III, 4; 56}$$
Інший погляд: звузимо $P$ на $\Omega=\{r>0,\ \varphi_0-\pi<\varphi<\varphi_0+\pi\}$. Отримаємо гомеоморфізм $P_\Omega$, і $g=g^*\circ P_\Omega^{-1}$; тоді (III, 4; 56₂) — це (III, 4; 56) з $r=\sqrt{x^2+y^2}$, $\cos\varphi=x/r$ тощо. Явної формули для неперервної $\varphi(x,y)$ немає: $\varphi=\operatorname{arctg}\frac yx+k\pi$, і $k$ змінюється в межах $P(\Omega)$. Тест: `test_polar_partials_roundtrip`.

Те саме в диференціалах: $dx=\cos\varphi\,dr-r\sin\varphi\,d\varphi$, $dy=\sin\varphi\,dr+r\cos\varphi\,d\varphi$ (III, 4; 58), обернено $dr=\cos\varphi\,dx+\sin\varphi\,dy$, $d\varphi=-\frac1r\sin\varphi\,dx+\frac1r\cos\varphi\,dy$ (III, 4; 61). Підстановка в $dg=g_xdx+g_ydy$ чи $dg^*=g^*_rdr+g^*_\varphi d\varphi$ дає (III, 4; 54) і (III, 4; 56) за один рядок (III, 4; 57–62). Ось практична користь інваріантності першого диференціала.

> [!thm] Лапласіан у полярних координатах · с. 245–246
> Для $\Delta g=\frac{\partial^2g}{\partial x^2}+\frac{\partial^2g}{\partial y^2}$ (III, 4; 63):
> $$\Delta g(r\cos\varphi,r\sin\varphi)=\frac{\partial^2g^*}{\partial r^2}+\frac1r\frac{\partial g^*}{\partial r}+\frac1{r^2}\frac{\partial^2g^*}{\partial\varphi^2},\qquad\Delta=\frac{\partial^2}{\partial r^2}+\frac1r\frac\partial{\partial r}+\frac1{r^2}\frac{\partial^2}{\partial\varphi^2}.\tag{III, 4; 66–67}$$
>
> *Спирається на:* (III, 4; 56) · [[#^cor-jacobian|наслідок 2]] · теорема 19 (§6) для других похідних

^thm-polar-laplacian

> [!proof]- Ідея обчислення (Шварц)
> 1. $\frac{\partial^2g}{\partial x^2}=\bigl(\cos\varphi\frac\partial{\partial r}-\frac{\sin\varphi}r\frac\partial{\partial\varphi}\bigr)\bigl(\cos\varphi\frac{\partial g^*}{\partial r}-\frac{\sin\varphi}r\frac{\partial g^*}{\partial\varphi}\bigr)$ (III, 4; 64) — *(III, 4; 56) двічі*. Результат має вигляд $\vec\alpha\cos^2\varphi+\vec\beta\sin\varphi\cos\varphi+\vec\gamma\sin^2\varphi$ (III, 4; 65).
> 2. **Трюк з поворотом.** Перехід від $x$ до $y$ — це заміна $\varphi\to\varphi-\pi/2$: $\cos\varphi\to\sin\varphi$, $\sin\varphi\to-\cos\varphi$. Отже, $\frac{\partial^2g}{\partial y^2}=\vec\alpha\sin^2\varphi-\vec\beta\sin\varphi\cos\varphi+\vec\gamma\cos^2\varphi$.
> 3. Сума — $\vec\alpha+\vec\gamma$. Пряме обчислення $\vec\alpha$, $\vec\gamma$ дає (III, 4; 66).
>
> Тест: `test_polar_laplacian` ($r^3\cos3\varphi$ гармонічна: $6r+3r-9r=0$).

**Зауваження.** 1) Формула однорідна: якщо $x,y,r$ мають розмірність довжини $l$, а $\varphi$ безрозмірна, то кожен доданок має розмірність $g\,l^{-2}$. 2) Усюди передбачено, що $g$ має повну похідну 2-го порядку (теорема 19).

> [!thm] Лапласіан радіальної функції в $\mathbb R^n$ · с. 246–247
> $g:\mathbb R_+\to G$ двічі диференційовна, $r(x)=\sqrt{x_1^2+\dots+x_n^2}$ (III, 4; 68), $g^*=g\circ r$. При $x\ne0$:
> $$\frac{\partial g^*}{\partial x_i}=g'\frac{x_i}r,\quad\frac{\partial^2g^*}{\partial x_i^2}=g''\frac{x_i^2}{r^2}+\frac{g'}r-g'\frac{x_i^2}{r^3}\tag{III, 4; 69}$$
> і, додавши за $i$,
> $$\Delta g=g''+\frac{n-1}r\,g'=\frac{d^2g}{dr^2}+\frac{n-1}r\frac{dg}{dr}.\tag{III, 4; 70–71}$$
>
> *Спирається на:* [[#^thm-chain|теорема 11]] · [[#^thm-bilinear-comp|правило добутку]]

^thm-radial-laplacian

Перевірки Шварца: при $n=2$ це (III, 4; 66) з $\partial^2/\partial\varphi^2=0$; при $n=1$ — $g''$; однорідність $g\,l^{-2}$. Наслідок, якого в книзі немає: радіальні **гармонічні** функції розв'язують $g''+\frac{n-1}rg'=0$, тобто $g'=Cr^{1-n}$. Отже, $g=C\ln r$ при $n=2$ і $g=Cr^{2-n}$ при $n\ge3$ — фундаментальні розв'язки рівняння Лапласа (потенціал Ньютона/Кулона $1/r$ при $n=3$). Тести: `test_radial_laplacian`, `test_fundamental_solutions_harmonic`.

![[an.03.04-radial-laplacian.svg]]

> [!verify] с. 242–247: полярні координати, лапласіан
> Звір: (III, 4; 50)–(III, 4; 56₂), виноски про теорему 8₄/15 і про неявну функцію (с. 311); (III, 4; 57)–(III, 4; 62), зокрема (III, 4; 61) ($d\varphi=-\frac1r\sin\varphi\,dx+\frac1r\cos\varphi\,dy$); (III, 4; 63)–(III, 4; 67) і трюк $\varphi\to\varphi-\pi/2$; (III, 4; 68)–(III, 4; 71).

^verify-p242-polar

## Приклади й контрприклади

| Твердження | Умова | Без неї |
|---|---|---|
| (III, 4; 17) похідна оберненої | $f^{-1}$ диференційовна | $x^3$: $f'(0)=0$, $\sqrt[3]x$ не диференційовна в 0 |
| $d(u^m)=mu^{m-1}du$ | $u$ і $du$ комутують | $u=E_{12}$, $du=E_{21}$: $d(u^2)=I\ne2E_{11}=2u\,du$ |
| (III, 4; 56) | якобіан $r\ne0$ | у нулі $\partial/\partial\varphi=0$, обернути не можна |
| д'Аламбер (III, 4; 48) | $\vec f,\vec g\in C^2$ (теорема 19) | для негладких — лише «слабкий» розв'язок |
| ланцюгове правило | **повні** похідні | напрямлених мало: $f=$ (III, 3; 9), $\gamma(t)=(t,t^2)$ — $f\circ\gamma$ розривна, хоча $f$ і $\gamma$ «диференційовні вздовж» |

Останній рядок: для контрприкладу (III, 3; 9) і гладкої кривої $\gamma(t)=(t,t^2)$ «ланцюгове правило з напрямленою похідною» дало б $(f\circ\gamma)'(0)=D_{\gamma'(0)}f(0)=D_{(1,0)}f(0)=1$. Але $f(\gamma(t))=1/t^3$ — навіть не обмежена. Повна похідна — саме та умова, за якої ланцюгове правило працює.

^counterex-chain-directional

## Застосування

### ML/DL: backpropagation

> [!ml] Forward і reverse mode — два порядки множення в теоремі 11
> Мережа — композиція $h=f_L\circ\dots\circ f_1$, і $h'(x)=f_L'\circ\dots\circ f_1'$. Forward-mode (JVP) рахує $h'(x)\vec X$ справа наліво — по одному тангенсному вектору; щоб отримати всю матрицю Якобі, треба $n$ проходів. Reverse-mode (VJP, backprop) рахує $\vec\xi\circ h'(x)$ зліва направо — по одному котангенсному вектору; повна матриця — $m$ проходів. Для втрати $\mathbb R^n\to\mathbb R$ reverse дешевший у $n$ разів: це й причина, чому градієнт за мільярдом параметрів коштує як кілька прямих проходів. Ціна — пам'ять: reverse потребує всіх проміжних $f_k'$, тобто активацій (звідси gradient checkpointing).

![[an.03.04-autodiff-cost.svg]]

> [!ml] Правило добутку для матриць у трансформерах
> Шар attention — суцільні білінійні операції: $QK^{\mathsf T}$, $\operatorname{softmax}(\cdot)V$, $XW$. Для кожної теорема 12 дає $d(AB)=dA\,B+A\,dB$, і порядок множників не можна переставляти. (III, 4; 35) — модель для похідної матричного степеня ($A^k$ у лінійних RNN і SSM-шарах на кшталт S4/Mamba): $d(A^k)=\sum_jA^j\,dA\,A^{k-1-j}$, а не $kA^{k-1}dA$.

### Scientific ML і фізика

> [!ml] Заміна змінних у PDE і характеристики
> Схема Шварца (с. 239) — основа методу характеристик: у змінних $\xi,\eta$ рівняння струни розпадається на два перенесення. Для PINN це практичне: мережа, параметризована як $f_\theta(x+vt)+g_\theta(x-vt)$, задовольняє хвильове рівняння **точно**, і втрата лишається тільки на початкових і крайових умовах (hard constraints). Аналогічно лапласіан у полярних/сферичних координатах (III, 4; 66), (III, 4; 71) — щоб вбудувати симетрію задачі в архітектуру.

> [!ml] Радіальний лапласіан і дифузія в багатьох вимірах
> $\Delta e^{-r^2/2\sigma^2}$ у $\mathbb R^n$ містить доданок $\frac{n-1}r g'$, що росте з $n$. Через це гауссів «пагорб» у високій розмірності розпливається під дією теплового рівняння $\partial_tp=\frac12\Delta p$ значно швидше. На цьому стоїть аналіз прямого процесу дифузійних моделей і score matching ($\nabla\log p$, а Хатчинсонова оцінка $\operatorname{tr}\nabla^2$ — це лапласіан).

### Ймовірність

Наслідок 3 (якобіани множаться) і наслідок 4 (якобіан оберненої — обернений) — це формула заміни змінних для густин: $p_Y(y)=p_X(f^{-1}(y))\,|\det(f^{-1})'(y)|$. У нормалізаційних потоках $\log|\det|$ композиції — **сума** $\log|\det|$ шарів, бо якобіани множаться. Полярна заміна з якобіаном $r$ дає класичне $\int e^{-x^2}dx=\sqrt\pi$ і алгоритм Бокса — Мюллера.

### Механіка

(III, 4; 32) — диференціювання скалярного й векторного добутків: похідна моменту імпульсу $\frac d{dt}(\vec r\wedge m\vec v)=\vec v\wedge m\vec v+\vec r\wedge m\vec a=\vec r\wedge\vec F$ (перший доданок нульовий). Звідси закон моментів і збереження моменту імпульсу в центральному полі.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| складена функція | composite function | сложная функция | fonction composée |
| ланцюгове правило | chain rule | теорема о сложной функции | théorème des fonctions composées |
| інваріантність форми диференціала | invariance of the differential | (инвариантность формы первого дифференциала) | invariance de la différentielle |
| заміна змінних | change of variables | замена переменных | changement de variables |
| стара / нова змінна | old / new variable | старая / новая переменная | ancienne / nouvelle variable |
| рівняння коливань струни | vibrating string (wave) equation | уравнение колебания струны | équation des cordes vibrantes |
| лапласіан | Laplacian | лапласиан | laplacien |
| мішаний добуток | scalar triple product | смешанное произведение | produit mixte |

> [!verify] Терміни
> Російські — зі скану: «теорема о сложной функции», «замена переменных», «старой/новой переменной», «уравнение колебания струны», «лапласиан», «смешанное произведение». «Инвариантность формы первого дифференциала» — термін з російської традиції, у Шварца не названий.

^verify-terms-chain

## Код і тести

- Математика (`src/mathkit/core/derivatives.py`):
  - ланцюгове правило і вартість автодиференціювання: `chain_jacobian`, `chain_cost`;
  - степінь в алгебрі операторів: `power_differential`;
  - полярні координати: `polar_partials`, `cartesian_from_polar`;
  - лапласіан: `laplacian_fd`, `polar_laplacian`, `radial_laplacian`;
  - хвильове рівняння: `dalembert`, `wave_residual`, `mixed_xi_eta`.
- Тести: `tests/theorems/test_an_03_04_chain_rule.py` — 21 тест.
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_chain.py` — 6 статичних і анімація струни.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/ChainRule.lean`
> - теорема 11 і наслідки: `Atlas.An0304.chain`, `Atlas.An0304.linear_after`, `Atlas.An0304.inverse_left`;
> - приклади: `Atlas.An0304.arctan_comp`, `Atlas.An0304.log_comp`, `Atlas.An0304.product`, `Atlas.An0304.quotient`;
> - теорема 12: `Atlas.An0304.bilinear_comp`;
> - струна і полярні координати: `Atlas.An0304.travelling_wave`, `Atlas.An0304.polar_jacobian`.

## Вправи

**1.** Знайдіть похідну $u\mapsto u^{-1}$ на множині оборотних операторів $\mathcal L(\vec H;\vec H)$, $\vec H$ банахів.

> [!solution]-
> 1. Нехай $\iota(u)=u^{-1}$, і припустимо, що $\iota$ диференційовне (це доводиться окремо, через ряд Неймана $(u+h)^{-1}=\sum(-u^{-1}h)^ku^{-1}$).
> 2. $u\circ\iota(u)=I$ — композиція з білінійним $(a,b)\mapsto a\circ b$. За [[#^thm-bilinear-comp|теоремою 12]]: $h\circ u^{-1}+u\circ\iota'(u)h=0$.
> 3. Отже, $\iota'(u)h=-u^{-1}\circ h\circ u^{-1}$. Для $\vec H=\mathbb K$ це $-h/u^2$ — звичайне $(1/x)'=-1/x^2$.

**2.** Доведіть, що $\frac{d}{dt}\det A(t)=\det A(t)\cdot\operatorname{tr}\bigl(A(t)^{-1}A'(t)\bigr)$ для гладкої оборотної $A(t)$.

> [!solution]-
> 1. $\det'(I)H=\operatorname{tr}H$ ([[an.03.03 Derivative of a map between affine spaces|вправа 3 §03.03]]).
> 2. $\det(A+H)=\det A\cdot\det(I+A^{-1}H)$ ⇒ $\det'(A)H=\det A\cdot\operatorname{tr}(A^{-1}H)$ — *наслідок 1 і теорема 11*.
> 3. Ланцюг з $t\mapsto A(t)$: $(\det A)'=\det'(A)A'=\det A\,\operatorname{tr}(A^{-1}A')$. Це основа формули Ліувілля $\det e^{tB}=e^{t\operatorname{tr}B}$ і $\log|\det|$ у неперервних потоках (FFJORD).

**3.** Перевірте (III, 4; 71) для $g(r)=r^2$ і поясніть множник $n$.

> [!solution]-
> $g''+\frac{n-1}rg'=2+\frac{n-1}r\cdot2r=2n$. Пряма перевірка: $\|x\|^2=\sum x_i^2$, $\Delta=\sum2=2n$. Множник $n-1$ — від $n-1$ напрямів, перпендикулярних до радіуса: уздовж них $r$ має кривину $1/r$ (сфера радіуса $r$).

**4.** Покажіть, що $\vec U=\vec f(x+vt)+\vec g(x-vt)$ з початковими умовами $\vec U(x,0)=\vec\phi(x)$, $\vec U_t(x,0)=\vec0$ дає $\vec U=\frac12(\vec\phi(x+vt)+\vec\phi(x-vt))$.

> [!solution]-
> 1. $\vec f+\vec g=\vec\phi$; $\vec U_t(x,0)=v(\vec f'(x)-\vec g'(x))=0$ ⇒ $\vec f-\vec g=\text{const}=\vec c$.
> 2. $\vec f=\frac12(\vec\phi+\vec c)$, $\vec g=\frac12(\vec\phi-\vec c)$, і стала скорочується: $\vec U=\frac12(\vec\phi(x+vt)+\vec\phi(x-vt))$.
> 3. Початковий профіль розпадається на дві половинки, що біжать у різні боки — як на [[#^example-wave|анімації]].

**5.** Знайдіть $(x\mapsto\|x\|)'$ для $x\ne0$ у евклідовому просторі.

> [!solution]-
> $\|x\|=\sqrt{(x|x)}$. $d(x|x)=2(x|dx)$ ([[an.03.03 Derivative of a map between affine spaces|вправа 2 §03.03]]), $(\sqrt s)'=\frac1{2\sqrt s}$. За теоремою 11: $d\|x\|=\frac{(x|dx)}{\|x\|}$, градієнт $x/\|x\|$. Це $\partial r/\partial x_i=x_i/r$ з (III, 4; 69).

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Струна під дією сталої сили

Розв'яжіть (III, 4; 49) з $\vec g\equiv\vec c$ (стала поперечна сила, наприклад вага): знайдіть частинний розв'язок і загальний.

> [!solution]- Розв'язок
> 1. У змінних $\xi,\eta$: $4\vec U^*_{\xi\eta}=\vec c$ — *(III, 4; 46)*.
> 2. Частинний розв'язок $\vec U^*=\frac{\vec c}4\xi\eta$, тобто $\vec U_p=\frac{\vec c}4(x+vt)(x-vt)=\frac{\vec c}4(x^2-v^2t^2)$.
> 3. Перевірка: $\partial_x^2\vec U_p=\frac{\vec c}2$, $\frac1{v^2}\partial_t^2\vec U_p=-\frac{\vec c}2$, різниця $\vec c$.
> 4. Загальний: $\vec U=\frac{\vec c}4(x^2-v^2t^2)+\vec f(x+vt)+\vec g(x-vt)$ — *рівняння лінійне*.
>
> **Відповідь:** $\vec U=\frac{\vec c}4(x^2-v^2t^2)+\vec f(x+vt)+\vec g(x-vt)$. Тест: `test_forced_wave_constant_rhs`.
>
> ![[an.03.04-characteristics.svg]]

### Задача 2. Лапласіан у полярних координатах

Обчисліть $\Delta g$ для $g(x,y)=\ln(x^2+y^2)$ і $g=\operatorname{arctg}(y/x)$ (у правій півплощині) через (III, 4; 66).

> [!solution]- Розв'язок
> 1. $g=2\ln r$: $g_r=2/r$, $g_{rr}=-2/r^2$, $g_{\varphi\varphi}=0$ ⇒ $\Delta g=-\frac2{r^2}+\frac2{r^2}=0$.
> 2. $\operatorname{arctg}(y/x)=\varphi$: $g_r=g_{rr}=0$, $g_{\varphi\varphi}=0$ ⇒ $\Delta g=0$.
>
> **Відповідь:** обидві гармонічні при $r\ne0$. $\ln r$ і $\varphi$ — дійсна й уявна частини $\log z$, а голоморфні функції мають гармонічні частини. Тест: `test_fundamental_solutions_harmonic`.
>
> ![[an.03.04-radial-laplacian.svg]]

### Задача 3. Вартість якобіана

Мережа $\mathbb R^{10^4}\to\mathbb R^{512}\to\mathbb R^{512}\to\mathbb R^{10}$. Скільки множень коштує повна матриця Якобі forward- і reverse-режимом?

> [!solution]- Розв'язок
> 1. Forward: $n=10^4$ стовпців протягуються через кожен шар: $n(512\cdot10^4+512^2+10\cdot512)=10^4\cdot5\,387\,264\approx5.39\cdot10^{10}$.
> 2. Reverse: $m=10$ рядків: $10\cdot5\,387\,264\approx5.39\cdot10^7$.
>
> **Відповідь:** reverse у $n/m=1000$ разів дешевший: $\approx5.4\cdot10^7$ проти $5.4\cdot10^{10}$. Тест: `test_chain_cost_forward_vs_reverse`.
>
> ![[an.03.04-autodiff-cost.svg]]

### Задача 4. Похідна оберненої

Нехай $f(x,y)=(x+y^3,\ y+x^3)$. Знайдіть $(f^{-1})'(f(0.5,0.2))$, не обчислюючи $f^{-1}$.

> [!solution]- Розв'язок
> 1. $f'(x,y)=\begin{psmallmatrix}1&3y^2\\3x^2&1\end{psmallmatrix}$, у $(0.5,0.2)$: $\begin{psmallmatrix}1&0.12\\0.75&1\end{psmallmatrix}$, $\det=1-0.09=0.91\ne0$.
> 2. За наслідком 4 (якщо $f^{-1}$ диференційовна, а це дасть §8): $(f^{-1})'=\frac1{0.91}\begin{psmallmatrix}1&-0.12\\-0.75&1\end{psmallmatrix}$.
>
> **Відповідь:** $\approx\begin{psmallmatrix}1.099&-0.132\\-0.824&1.099\end{psmallmatrix}$. Тест: `test_corollary4_inverse` (та сама теорема для полярних координат).
>
> ![[an.03.04-inverse-derivative.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p230-chain|теорема 11]], [[#^verify-p232-corollaries|наслідки]], [[#^verify-p237-numbering|стрибок нумерації]], [[#^verify-p239-wave|струна]], [[#^verify-p242-polar|полярні]], [[#^verify-terms-chain|терміни]].
- [ ] [[#^gap-beta-zero|$\vec\beta(\vec0)=\vec0$]] — наша деталь у доведенні.
- [ ] [[#^gap-arbitrary|«Довільні» функції]] і [[#^counterex-chain-directional|ланцюгове правило з напрямленими похідними]] — наші доповнення.

## Відкриті питання

- #q Які формули (III, 4; 25)–(III, 4; 31) є в оригіналі, але відсутні в перекладі?
- #q Наслідок 4 вимагає диференційовності $f^{-1}$; теорема про обернену функцію (§8) дає її з оборотності $f'(a)$ і $C^1$. Як саме Шварц використовує наслідок 4 у §8?
