---
type: section
node: an.03.06
src: "schwartz-1 с. 257–272"
created: 2026-12-16
tags: [section]
---

# §03.06 Похідні вищих порядків

*Higher-order derivatives* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.05 Mean value inequality|§03.05]] · далі: [[an.03.07 Taylor's formula. Maxima and minima|§03.07]]

Джерело: Шварц, т. 1, с. 257–272. Сторінки: `uv run mathkit section an.03.06 --render`.

> [!en] In a nutshell
> If $f'$ is itself differentiable, $f''(a)\in\mathcal L(\vec E;\mathcal L(\vec E;\vec F))\cong\mathcal L_2(\vec E^2;\vec F)$ is a continuous **bilinear** map, and $f''(a)(\vec X,\vec Y)=D_{\vec X}D_{\vec Y}f(a)$. **Theorem 16 (Schwarz):** $f''(a)$ is *symmetric*. The proof applies the mean value inequality to the second difference $A=f(a+t(\vec X+\vec Y))-f(a+t\vec X)-f(a+t\vec Y)+f(a)$, which is visibly symmetric, and shows $A/t^2\to f''(a)(\vec Y,\vec X)$. By induction, $f^{(m)}(a)$ is a symmetric $m$-linear map (16₂). In coordinates: $f^{(m)}(a)(\vec X_1,\dots)=\sum\partial^mf/\partial x_{j_1}\cdots\partial x_{j_m}\,X_{1,j_1}\cdots$, multi-index notation $D^{\vec p}$, $\vec p!$, $\binom{\vec p}{\vec q}$. $C^m$ means continuous derivatives up to order $m$. **Theorem 17:** on a product, $C^m$ ⟺ continuous partials up to order $m$. Spaces $(F^\Omega)_{cb;m}$ carry the norm $|||f|||_m=\sup_{x,k\le m}\|f^{(k)}(x)\|$. **Theorem 18 (Leibniz):** $B(u_1,u_2)$ is $C^m$, and $D^{\vec p}(u_1u_2)=\sum_{\vec q\le\vec p}\binom{\vec p}{\vec q}D^{\vec q}u_1D^{\vec p-\vec q}u_2$. **Theorem 19:** a composition of $C^m$ maps is $C^m$, with $h''=g''(f)(f'\cdot,f'\cdot)+g'(f)f''$.

## Навіщо цей розділ

Друга похідна — це кривина. Гессіан у методі Ньютона, умови мінімуму в §7, лапласіан і хвильове рівняння в §04, матриця Фішера в статистиці — усе це $f''$. Головне твердження параграфа — **симетрія** $f''(a)$ (теорема Шварца). Вона перетворює гессіан на симетричну матрицю з дійсними власними числами й ортонормованим базисом власних векторів. Без неї не було б ні спектрального аналізу кривини, ні класифікації критичних точок.

Шварц будує похідні вищих порядків «без координат»: $f''$ — похідна відображення $f':\Omega\to\mathcal L(\vec E;\vec F)$. Отже, $f''(a)$ — лінійне відображення в лінійні відображення, тобто білінійне за [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying|карруванням]]. Це пояснює, чому $f^{(m)}(a)$ — $m$-лінійна форма і чому формули в координатах — суми по всіх $j_1,\dots,j_m$.

Що варто винести:
1. $f''(a)(\vec X,\vec Y)=D_{\vec X}D_{\vec Y}f(a)$, і за наявності $f''(a)$ це симетрично. Лише існування мішаних частинних не дає симетрії (Пеано).
2. Мультиіндекси роблять багатовимірні формули (Лейбніц, Тейлор у §7) дослівно такими самими, як одновимірні.
3. $C^m$ стабільний щодо добутків і композицій (теореми 18–19), і на добутку просторів перевіряється за частинними похідними (теорема 17).

## Розбір

### Друга похідна як білінійне відображення (с. 257–258)

Нехай $f$ диференційовна в $\Omega$, тож $f':\Omega\to\mathcal L(\vec E;\vec F)$ — відображення в нормований простір. Якщо $f'$ диференційовна в $a$, її похідну позначають $f''(a)\in\mathcal L(\vec E;\mathcal L(\vec E;\vec F))$. Тоді $f''(a)\vec X\in\mathcal L(\vec E;\vec F)$, і $(f''(a)\vec X)\cdot\vec Y\in\vec F$.

Для фіксованого $\vec Y$ відображення $u\mapsto u\vec Y$ лінійне неперервне ([[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54 гл. II]]). За наслідком 1 теореми 11 воно переставне з $D_{\vec X}$ (III, 6; 1). Звідси

> [!def] Друга похідна · с. 257–258 · *Second derivative as a bilinear map*
> Якщо $f''(a)$ існує, то існує $D_{\vec X}(D_{\vec Y}f)(a)$ і
> $$(f''(a)\vec X)\cdot\vec Y=D_{\vec X}D_{\vec Y}f(a)\qquad\text{(III, 6; 2)}.$$
> Ототожнивши $\mathcal L(\vec E;\mathcal L(\vec E;\vec F))$ з $\mathcal L_2(\vec E^2;\vec F)$ через $u(\vec X,\vec Y)=(U\vec X)\cdot\vec Y$ (III, 6; 3), отримуємо $f''(a)\in\mathcal L_2(\vec E^2;\vec F)$ і
> $$f''(a)(\vec X,\vec Y)=D_{\vec X}D_{\vec Y}f(a).\tag{III, 6; 3₂}$$
> У $D_{\vec X}D_{\vec Y}$ спершу береться $D_{\vec Y}$, потім $D_{\vec X}$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying|каррування $\mathcal L_2\cong\mathcal L(E;\mathcal L(E;F))$]] · [[an.03.03 Derivative of a map between affine spaces#^def-directional|похідна за напрямком]] · [[an.03.04 Chain rule#^cor-linear|наслідок 1 теореми 11]]

^def-second

> [!gap] Два способи ототожнення (виноска 1, с. 258)
> Для $\mathcal L(\vec E_1;\mathcal L(\vec E_2;\vec F))\to\mathcal L_2(\vec E_1,\vec E_2;\vec F)$ при $\vec E_1\ne\vec E_2$ є лише один природний спосіб. При $\vec E_1=\vec E_2=\vec E$ — два: $u(\vec X,\vec Y)=(U\vec X)\vec Y$ або $(U\vec Y)\vec X$. Шварц обирає перший. Теорема 16 пояснює, чому вибір зрештою неважливий: для $f''(a)$ обидва дають те саме. Виноска 2: існування $f''(a)$ вимагає існування $f'$ принаймні в околі $a$.

^gap-identification

### Теорема 16 — симетрія (с. 259–261) · *Schwarz's theorem*

Білінійне $u$ **симетричне**, якщо $u(\vec X,\vec Y)=u(\vec Y,\vec X)$ (III, 6; 4).

> [!thm] Теорема 16 · с. 259 · *Symmetry of the second derivative*
> $f:\Omega\to F$, $\Omega\subset E$ відкрита, і $f$ має другу похідну $f''(a)$ в $a\in\Omega$. Тоді $f''(a)$ — неперервне **симетричне** білінійне відображення:
> $$f''(a)(\vec X,\vec Y)=f''(a)(\vec Y,\vec X).\tag{III, 6; 5}$$
> Для $E=\mathbb K^n$ і базисних $\vec X,\vec Y$: $\dfrac{\partial^2f}{\partial x_i\partial x_j}(a)=\dfrac{\partial^2f}{\partial x_j\partial x_i}(a)$.
>
> *Спирається на:* [[#^def-second|друга похідна]] · [[an.03.05 Mean value inequality#^cor-linear|наслідок 1 теореми 13]] · [[an.03.03 Derivative of a map between affine spaces#^def-total|означення похідної]]

^thm-schwarz

> [!proof]- Доведення
> 1. **Друга різниця.** $\vec A=f(a+t(\vec X+\vec Y))-f(a+t\vec X)-f(a+t\vec Y)+f(a)$ (III, 6; 5₂) — **симетрична** за $\vec X,\vec Y$ (міняються місцями два середні доданки). Нехай $\vec X,\vec Y\ne0$ (інакше (III, 6; 5) очевидна), $t\ne0$, $t\to0$.
> 2. **Усе в опуклій кулі.** $\Omega\supset B(a,\rho)$. При $|t|<\rho/(\|\vec X\|+\|\vec Y\|)$ точки $a$, $a+t\vec X$, $a+t\vec Y$, $a+t(\vec X+\vec Y)$ лежать у кулі. Куля опукла, тож містить і відрізки між ними — *можна застосувати теорему 13*.
> 3. **Як приріст.** $\vec A=\vec g(\vec X)-\vec g(\vec0)$ (III, 6; 6) з $\vec g(\vec\xi)=f(a+t(\vec\xi+\vec Y))-f(a+t\vec\xi)$ (III, 6; 7) при фіксованих $a,\vec Y,t$. Похідна: $\vec g'(\vec\xi)=tf'(a+t(\vec\xi+\vec Y))-tf'(a+t\vec\xi)$ (III, 6; 8) — *[[an.03.04 Chain rule#^thm-chain|теорема 11]]*.
> 4. **Вибір $L$.** Евристично $\vec g(\vec X)-\vec g(\vec0)\approx\vec g'(0)\vec X\approx t(f'(a+t\vec Y)-f'(a))\vec X\approx t^2(f''(a)\vec Y)\cdot\vec X$ (III, 6; 9). Беремо $L=t^2(f''(a)\vec Y)\in\mathcal L(\vec E;\vec F)$ (III, 6; 10).
> 5. **Наслідок 1 теореми 13:** $\vec A=L\vec X+\vec\omega\|\vec X\|$ (III, 6; 11), $\|\vec\omega\|\le\sup_{\vec\xi\in]0,\vec X[}\|tf'(a+t(\vec\xi+\vec Y))-tf'(a+t\vec\xi)-t^2(f''(a)\vec Y)\|$ (III, 6; 12) — *[[an.03.05 Mean value inequality#^cor-linear|(III, 5; 8)]]*.
> 6. **Означення похідної для $f'$ у $a$** (III, 6; 13): $f'(a+t(\vec\xi+\vec Y))=f'(a)+f''(a)\,t(\vec\xi+\vec Y)+\alpha\,\|t(\vec\xi+\vec Y)\|$ і $f'(a+t\vec\xi)=f'(a)+f''(a)\,t\vec\xi+\beta\,\|t\vec\xi\|$. Тут $\alpha,\beta\to0$ в $\mathcal L(\vec E;\vec F)$ рівномірно за $\vec\xi\in]0,\vec X[$ при $t\to0$ — *бо $\|t(\vec\xi+\vec Y)\|\le|t|(\|\vec X\|+\|\vec Y\|)$*.
> 7. **Підстановка.** Доданки з $f'(a)$ скорочуються, як і $f''(a)t\vec\xi$, і лишається $t^2f''(a)\vec Y$ — це саме $L$. Тому $\|\vec\omega\|\le t^2(\|\alpha\|+\|\beta\|)(\|\vec X\|+\|\vec Y\|)$ (III, 6; 14), і $\vec\omega/t^2\to0$.
> 8. **Висновок.** $\vec A/t^2=(f''(a)\vec Y)\cdot\vec X+\vec\omega\|\vec X\|/t^2\to f''(a)(\vec Y,\vec X)$. Ліва частина симетрична за $\vec X,\vec Y$, тож і границя: $f''(a)(\vec Y,\vec X)=f''(a)(\vec X,\vec Y)$.
>
> Lean: `Atlas.An0306.schwarz_symmetric`, `Atlas.An0306.symm_of_contDiff`. Тести: `test_theorem16_hessian_symmetric`, `test_theorem16_proof_quotient`.

![[an.03.06-schwarz-anim.webp]]

> [!verify] Опечатки в (III, 6; 14) і на с. 260
> У скані (III, 6; 14) перший рядок — $t^2\sup\|\alpha(\vec\xi+\vec Y)+\beta\vec\xi\|$: мабуть, мається на увазі $\|\alpha\|\,\|\vec\xi+\vec Y\|+\|\beta\|\,\|\vec\xi\|$ (бо $\alpha,\beta$ — оператори, множені на скаляри-норми). Куля для $\vec g$ — «$\{\vec\xi;\ \|\vec\xi\|<\|\vec X\|\}$», хоча потрібна точка $\vec\xi=\vec X$ (замкнена куля або радіус трохи більший). Нумерація стрибає з (III, 6; 14) на (III, 6; 17). Звір.

^verify-p260-typos

**Зауваження.** 1) Рівність $D_{\vec X}D_{\vec Y}f(a)=D_{\vec Y}D_{\vec X}f(a)$ (III, 6; 17) стосується лише звуження $f$ на площину через $a$, паралельну $\vec X,\vec Y$. Тому досить, щоб друга похідна в $a$ існувала у **звуження** на цю площину. 2) Інший варіант теореми (класичний): якщо $D_{\vec X}D_{\vec Y}f$ і $D_{\vec Y}D_{\vec X}f$ існують в околі $a$ і неперервні в $a$, то вони рівні в $a$. Він ні сильніший, ні слабший. Існування $f''(a)$ не дає ні існування мішаних похідних в околі, ні їх неперервності. Неперервність мішаних не дає $f''(a)$, бо та включає ще $\partial^2f/\partial x^2$, $\partial^2f/\partial y^2$. Саме лише **існування** мішаних похідних рівності не гарантує:

> [!counterex] Приклад Пеано: мішані похідні існують, але різні
> $f(x,y)=xy\dfrac{x^2-y^2}{x^2+y^2}$, $f(0,0)=0$. Тоді $f\in C^1(\mathbb R^2)$ і $\partial_xf(0,y)=-y$, $\partial_yf(x,0)=x$. Отже, $\partial_y(\partial_xf)(0)=-1$, а $\partial_x(\partial_yf)(0)=+1$. Пояснення: $\partial_x\partial_yf=\dfrac{x^6+9x^4y^2-9x^2y^4-y^6}{(x^2+y^2)^3}$ — однорідна степеня 0. Вона залежить лише від напрямку, тож у нулі розривна, і $f''(0)$ не існує.
>
> *Спирається на:* [[#^thm-schwarz|теорема 16]]

^counterex-peano

Тести: `test_peano_mixed_partials_differ`, `test_peano_partials_correct`, `test_peano_second_derivative_discontinuous`.

![[an.03.06-peano.svg]]

> [!verify] с. 257–261: (III, 6; 1)–(III, 6; 17), теорема 16, зауваження
> Звір: (III, 6; 1)–(III, 6; 3₂) і обидві виноски; означення (III, 6; 4); формулювання теореми 16; (III, 6; 5₂)–(III, 6; 13); зауваження 1°, 2° (особливо фразу «Такая формулировка не сильнее и не слабее»).

^verify-p257-schwarz

### Похідні порядку m (с. 261–264) · *Successive derivatives*

Похідна порядку $m$ у $a$ визначена, лише коли всі похідні порядку $\le m-1$ існують у цілому околі $a$. Її ототожнюють з $m$-лінійним відображенням:
$$f^{(m)}(a)(\vec X_1,\vec X_2,\dots,\vec X_m)=\bigl((f^{(m-1)})'(a)\vec X_1\bigr)\cdot(\vec X_2,\dots,\vec X_m).\tag{III, 6; 18}$$
За індукцією: 1) $(f^{(p)})^{(m-p)}(a)$ і $f^{(m)}(a)$ існують одночасно й рівні після ототожнення (III, 6; 19). 2) $f^{(m)}(a)(\vec X_1,\dots,\vec X_m)=D_{\vec X_1}\cdots D_{\vec X_m}f(a)$ (III, 6; 20). $m$-лінійне $u$ **симетричне**, якщо $u(\vec X_{\sigma_1},\dots,\vec X_{\sigma_m})=u(\vec X_1,\dots,\vec X_m)$ для всіх перестановок $\sigma$ (III, 6; 21).

> [!thm] Теорема 16₂ · с. 263 · *Symmetry of $f^{(m)}$*
> Якщо $f$ має похідну порядку $m$ у $a$, то $f^{(m)}(a)$ — симетричне $m$-лінійне неперервне відображення:
> $f^{(m)}(a)(\vec X_1,\dots,\vec X_m)=f^{(m)}(a)(\vec X_{\sigma_1},\dots,\vec X_{\sigma_m})$, тобто $D_{\vec X_1}\cdots D_{\vec X_m}f(a)=D_{\vec X_{\sigma_1}}\cdots D_{\vec X_{\sigma_m}}f(a)$ (III, 6; 22).
>
> *Спирається на:* [[#^thm-schwarz|теорема 16]]

^thm-schwarz-m

> [!proof]- Доведення (індукція за $m$)
> 1. $m=2$ — теорема 16. Нехай правильно для порядків $\le m-1$, $m\ge3$.
> 2. **Тип 1: $\sigma_1=1$**, $\sigma$ переставляє лише $2,\dots,m$. Функції $D_{\vec X_2}\cdots D_{\vec X_m}f$ і $D_{\vec X_{\sigma_2}}\cdots D_{\vec X_{\sigma_m}}f$ на $\Omega$ рівні — *припущення індукції в кожній точці околу*. Тож рівні й їхні похідні вздовж $\vec X_1$.
> 3. **Тип 2: $\sigma_1=2,\sigma_2=1$**, решта на місці. $D_{\vec X_3}\cdots D_{\vec X_m}f$ має першу похідну в околі й другу в $a$ — *теорема 16 для неї з $\vec X_1,\vec X_2$*.
> 4. **Будь-яка $\sigma$** — композиція перестановок цих двох типів: $(1,2,\dots,m)\to(1,\sigma_1,\dots)\to(\sigma_1,1,\dots)\to(\sigma_1,\sigma_2,\dots,\sigma_m)$.
>
> Тест: `test_theorem16_2_count_distinct_partials`.

> [!gap] Що дає симетрія на практиці
> З $n^m$ частинних похідних порядку $m$ функції $n$ змінних різних не більше $\binom{n+m-1}{m}$ — стільки, скільки мультиіндексів $\vec p$ з $|\vec p|=m$. Для гессіана в $\mathbb R^{1000}$ це 500 500 замість мільйона. Для тензора третіх похідних у $\mathbb R^3$ — 10 замість 27.

^gap-count

**Вправа Шварца (с. 263–264):** симетричне $m$-лінійне $L$ задає $p$-лінійне $L_p:\vec E^p\to\mathcal L_{m-p}(\vec E^{m-p};\vec F)$. Похідна «одночлена» $\vec x\mapsto L\vec x^m$ порядку $k$ дорівнює
$$\vec x\mapsto m(m-1)\cdots(m-k+1)\,L_{m-k}\vec x^{\,m-k}\in\mathcal L_k(\vec E^k;\vec F),\tag{III, 6; 22₂}$$
де $L_p\vec x^p=L_p(\vec x,\dots,\vec x)$. При $E=F=\mathbb K$ — шкільне $(x^m)^{(k)}$. Тест: `test_monomial_derivative_formula`. Теореми 8₃, 8₄ і наслідок 1 теореми 11 індукцією переносяться на порядок $m$ (зауваження, с. 264).

### Координати й мультиіндекси (с. 264–266)

Для $E=\mathbb K^n$ з базисом $(\vec e_i)$:
$$f''(a)(\vec X,\vec Y)=\sum_{i,j}X_iY_j\frac{\partial^2f}{\partial x_i\partial x_j}(a),\qquad f^{(m)}(a)(\vec X_1,\dots,\vec X_m)=\sum_j\frac{\partial^mf}{\partial x_{j_1}\cdots\partial x_{j_m}}(a)\,X_{1,j_1}\cdots X_{m,j_m}\tag{III, 6; 23–25}$$
(сума по всіх $j:\{1..m\}\to\{1..n\}$). Для $E=\mathbb K$ вектор-похідна зі с. 208: $\vec f^{(m)}(a)=f^{(m)}(a)(1,\dots,1)$ (III, 6; 25₂).

> [!def] Мультиіндекси · с. 265–266 · *Multi-index notation*
> $\vec p=(p_1,\dots,p_n)\in\mathbb N^n$; $D^{\vec p}=(\partial/\partial x_1)^{p_1}\cdots(\partial/\partial x_n)^{p_n}$ (III, 6; 26); $|\vec p|=\sum p_i$ — порядок; $D^{\vec p+\vec q}f=D^{\vec p}(D^{\vec q}f)$. $\vec p\ge\vec q$ покомпонентно. $\vec p!=p_1!\cdots p_n!$, $\binom{\vec p}{\vec q}=\prod\binom{p_i}{q_i}$, $\vec X^{\vec p}=X_1^{p_1}\cdots X_n^{p_n}$ (III, 6; 27).
>
> *Спирається на:* [[#^thm-schwarz-m|теорема 16₂]] (порядок диференціювань неважливий)

^def-multiindex

> [!def] Клас $C^m$ · с. 266 · *$m$ times continuously differentiable*
> $f\in C^m(\Omega)$, якщо $f$ має в $\Omega$ похідні порядків $\le m$, неперервні в $\Omega$. Кожне $m$ разів диференційовне $f$ — принаймні класу $C^{m-1}$.
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-c1|клас $C^1$]] · [[an.03.03 Derivative of a map between affine spaces#^thm-diff-continuous|диференційовне ⇒ неперервне]]

^def-cm

> [!verify] с. 262–266: (III, 6; 18)–(III, 6; 27), теорема 16₂
> Звір: (III, 6; 18)–(III, 6; 22₂) і виноску до (22₂) ($L_0=L_m=L$, $\vec x^0=1$); (III, 6; 23)–(III, 6; 25₂); у (III, 6; 26) останній множник у скані $(\partial/\partial x_m)^{p_m}$ — мабуть, має бути $n$; (III, 6; 27) і виноску про $\binom rs=C_r^s$; означення $C^m$.

^verify-p262-multi

### Теорема 17 — $C^m$ на добутку (с. 266–267)

> [!thm] Теорема 17 · с. 266 · *$C^m$ iff continuous partials of order $\le m$*
> $f:\Omega\subset E_1\times\dots\times E_n\to F$ належить $C^m$ ⟺ має в $\Omega$ неперервні частинні похідні порядків $\le m$.
>
> *Спирається на:* [[an.03.05 Mean value inequality#^thm-c1-partials|теорема 15]] · [[an.03.03 Derivative of a map between affine spaces#^thm-product-target|теорема 8₄]]

^thm-cm-partials

> [!proof]- Доведення
> 1. **Ототожнення.** $u\in\mathcal L(\vec E;\vec F)\leftrightarrow(u_i)\in\prod\mathcal L(\vec E_i;\vec F)$ — лінійна бієкція. З $\|u_i\|\le\|u\|\le\sum\|u_j\|$ норма $\mathcal L(\vec E;\vec F)$ еквівалентна природній нормі добутку. Тому $x\mapsto f'(x)$ класу $C^k$ ⟺ кожне $x\mapsto\partial f/\partial x_i$ класу $C^k$ — *теорема 8₄ для порядку $k$ + [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence|еквівалентні норми]]*.
> 2. $m=1$ — теорема 15. Нехай правильно для $m-1$, $m\ge2$.
> 3. **⇒.** $f\in C^m$ ⇒ $f'\in C^{m-1}$ ⇒ (крок 1) $\partial f/\partial x_i\in C^{m-1}$ ⇒ (індукція) їхні частинні порядків $\le m-1$ неперервні, тобто частинні $f$ порядків $\le m$ неперервні.
> 4. **⇐.** Частинні $f$ порядків $\le m$ неперервні ⇒ $\partial f/\partial x_i$ мають неперервні частинні порядків $\le m-1$ ⇒ (індукція) $\partial f/\partial x_i\in C^{m-1}$. Зокрема вони неперервні, тож $f'$ існує (теорема 15). Тоді за кроком 1 $f'\in C^{m-1}$, тобто $f\in C^m$.

### Простори $C^m$ (с. 267–268) · *Spaces of $m$ times differentiable functions*

$(F^\Omega)_{b;m}$ ($(F^\Omega)_{cb;m}$) — $m$ разів диференційовні (неперервно диференційовні) відображення, обмежені разом з усіма похідними порядків $\le m$. Норма:
$$|||\vec f|||_m=\sup_{x\in\Omega,\ 0\le k\le m}\|\vec f^{(k)}(x)\|.\tag{III, 6; 27₂}$$
Звідси індекс 1 у $(F^\Omega)_{cb;1}$ з [[an.03.03 Derivative of a map between affine spaces#^def-c1-space|§03.03]]: $(F^\Omega)_b=(F^\Omega)_{b;0}$.

> [!thm] Теорема 17₂ · с. 268 · *Differentiation is a contraction*
> $f\mapsto f^{(k)}$ ($k\le m$) — лінійне неперервне відображення $(\vec F^\Omega)_{cb;m}\to\bigl((\mathcal L_k(\vec E^k;\vec F))^\Omega\bigr)_{cb;m-k}$ з нормою $\le1$. «Попри страхітливе формулювання, це очевидно».
>
> *Спирається на:* [[#^def-cm|клас $C^m$]]

^thm-diff-contraction

Еквівалентні норми: $\sum_{k\le m}\sup_x\|f^{(k)}(x)\|$, а в координатах — $\sup_{x,|\vec p|\le m}\|D^{\vec p}f(x)\|$ або $\sum_{|\vec p|\le m}\sup_x\|D^{\vec p}f(x)\|$. Тест: `test_cm_norm_separates_spaces`.

![[an.03.06-cm-norm.svg]]

### Формула Лейбніца — теорема 18 (с. 268–271)

> [!thm] Теорема 18 · с. 268 · *Leibniz formula*
> $E$ — афінний нормований, $\vec F_1,\vec F_2,\vec G$ — векторні нормовані, $B:\vec F_1\times\vec F_2\to\vec G$ — неперервне білінійне. Якщо $\vec u_1:\Omega\to\vec F_1$ і $\vec u_2:\Omega\to\vec F_2$ — $m$ разів (неперервно) диференційовні, то такою ж є $B(\vec u_1,\vec u_2)$. У координатах на $E$:
> $$D^{\vec p}B(\vec u_1,\vec u_2)=\sum_{\vec q\le\vec p}\binom{\vec p}{\vec q}B\bigl(D^{\vec q}\vec u_1,D^{\vec p-\vec q}\vec u_2\bigr),\qquad D^{\vec p}(u_1u_2)=\sum_{\vec q\le\vec p}\binom{\vec p}{\vec q}D^{\vec q}u_1\,D^{\vec p-\vec q}u_2.\tag{III, 6; 36, 36₂}$$
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear|теорема 12]] · [[an.03.04 Chain rule#^cor-linear|наслідок 1 теореми 11]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54 гл. II]] · [[#^def-multiindex|мультиіндекси]]

^thm-leibniz

> [!proof]- Доведення гладкості (індукція за $m$)
> 1. З (III, 4; 22): $(B(\vec u_1,\vec u_2))'(x)=B_{\vec u_2(x)}\circ\vec u_1'(x)+B_{\vec u_1(x)}\circ\vec u_2'(x)\in\mathcal L(\vec E;\vec G)$ (III, 6; 28–29). Тут $B_{\vec v_2}=B(\cdot,\vec v_2)\in\mathcal L(\vec F_1;\vec G)$.
> 2. $m=1$ — теорема 12. Нехай правильно для $m-1$.
> 3. $x\mapsto\vec u_1'(x)$ — $m-1$ разів диференційовна в $\mathcal L(\vec E;\vec F_1)$. $x\mapsto B_{\vec u_2(x)}$ — композиція $m$ разів диференційовної $\vec u_2$ з лінійним неперервним $\vec v_2\mapsto B_{\vec v_2}$, тож $m$ разів диференційовна — *наслідок 1 теореми 11 для порядку $m$*.
> 4. $(U_1,U_2)\mapsto U_2\circ U_1$ — неперервне білінійне $\mathcal L(\vec E;\vec F_1)\times\mathcal L(\vec F_1;\vec G)\to\mathcal L(\vec E;\vec G)$ — *[[an.02.13 Normed vector spaces and Banach spaces#^gap-composition-norm|норма композиції]]*. За припущенням індукції $x\mapsto B_{\vec u_2(x)}\circ\vec u_1'(x)$ — $m-1$ разів диференційовна. Так само другий доданок.
> 5. Отже, $(B(\vec u_1,\vec u_2))'$ — $m-1$ разів диференційовна, а $B(\vec u_1,\vec u_2)$ — $m$ разів.

> [!proof]- Доведення формули (III, 6; 36₂)
> 1. **$n=1$** (III, 6; 36₃): $(u_1u_2)^{(m)}=\sum_{k\le m}\binom mku_1^{(k)}u_2^{(m-k)}$. Для $m=1$ — правило добутку. Крок: продиференціювати суму для $m-1$ і зібрати доданки при $u_1^{(k)}u_2^{(m-k)}$. Коефіцієнт $\binom{m-1}{k-1}+\binom{m-1}k=\binom mk$ — *правило Паскаля*.
> 2. **Індукція за $n$.** $D^{\vec p}=(\partial/\partial x_1)^{p_1}D^{\vec p'}$, $\vec p'=(p_2,\dots,p_n)$. Для $D^{\vec p'}$ — припущення індукції (при фіксованому $x_1$). Для $(\partial/\partial x_1)^{p_1}$ — випадок $n=1$. Добуток коефіцієнтів $\binom{p_1}{q_1}\binom{\vec p'}{\vec q'}=\binom{\vec p}{\vec q}$.
>
> Lean: `Atlas.An0306.leibniz`, `Atlas.An0306.leibniz_poly`, `Atlas.An0306.product_smooth`, `Atlas.An0306.bilinear_smooth`. Тести: `test_leibniz_two_variables` (точно на многочленах), `test_leibniz_one_variable_pascal`, `test_multiindex_notation`.

![[an.03.06-leibniz-lattice.svg]]

Шварц зауважує, що в загальному випадку (без координат) формула Лейбніца — «марне ускладнення» результату. Тому він наводить її лише для $E=\mathbb K^n$. Виноска 1, с. 269: у координатах гладкість $B(u_1,u_2)$ найпростіше отримати з теореми 17 і рівності $\partial_i B(u_1,u_2)=B(\partial_iu_1,u_2)+B(u_1,\partial_iu_2)$.

### Композиція — теорема 19 (с. 271–272)

> [!thm] Теорема 19 · с. 271 · *Composition of $C^m$ maps*
> $\Omega\subset E$, $\Omega'\subset F$ відкриті, $f:\Omega\to\Omega'$, $g:\Omega'\to G$. Якщо $f$ і $g$ $m$ разів (неперервно) диференційовні, то такою ж є $h=g\circ f$.
>
> *Спирається на:* [[an.03.04 Chain rule#^thm-chain|теорема 11]] · [[an.03.04 Chain rule#^cor-c1|наслідок 5]] · [[#^thm-leibniz|теорема 18]]

^thm-comp-cm

> [!proof]- Доведення
> 1. $m=1$ — теорема 11 і наслідок 5. Нехай правильно для порядків $\le m-1$.
> 2. $h'(x)=g'(f(x))\circ f'(x)$ (III, 6; 37) — *(III, 4; 1)*.
> 3. $f'$ — $m-1$ разів диференційовна. $f$ і $g'$ — $m-1$ разів, тож $x\mapsto g'(f(x))$ — $m-1$ разів (*індукція*).
> 4. $(u,v)\mapsto v\circ u$ — неперервне білінійне $\mathcal L(\vec E;\vec F)\times\mathcal L(\vec F;\vec G)\to\mathcal L(\vec E;\vec G)$. За теоремою 18 (порядок $m-1$) $h'$ — $m-1$ разів диференційовна, тобто $h$ — $m$ разів.
>
> Lean: `Atlas.An0306.comp_smooth`.

**Зауваження.** 1) Теореми 18 і 19 можна доводити **одночасною** індукцією: 19 для $m$ спирається на 18 для $m-1$. А 18 для $m-1$ — на 19 для $m-1$, бо $B(u_1,u_2)$ — композиція $x\mapsto(u_1,u_2)$ і нескінченно диференційовного $B$. 2) Явні формули для $(g\circ f)^{(m)}$ складні. Уже друга похідна має два доданки:
$$h''(x)(\vec X,\vec Y)=g''(f(x))\bigl(f'(x)\vec X,f'(x)\vec Y\bigr)+g'(f(x))\bigl(f''(x)(\vec X,\vec Y)\bigr),\tag{III, 6; 38}$$
а для $E=F=G=\mathbb K$: $h''=g''(f)f'^2+g'(f)f''$ (III, 6; 39). Загальну формулу для $\mathbb K$ дасть теорема 21₃ у §7.

Lean: `Atlas.An0306.second_deriv_comp`. Тести: `test_composition_second_derivative`, `test_composition_second_derivative_vector`.

![[an.03.06-comp-second.svg]]

> [!verify] с. 266–272: теореми 17, 17₂, 18, 19, зауваження
> Звір: доведення теореми 17 (нерівності $\|u_i\|\le\|u\|\le\sum\|u_j\|$); (III, 6; 27₂) і формулювання 17₂; теорему 18, (III, 6; 28)–(III, 6; 29) і виноску 1 на с. 269; (III, 6; 36)–(III, 6; 36₃) — нумерація стрибає з 29 на 36; теорему 19, (III, 6; 37)–(III, 6; 39).

^verify-p266-leibniz

## Приклади й контрприклади

| Твердження | Умова | Що буде без неї |
|---|---|---|
| симетрія (теорема 16) | існує $f''(a)$ | Пеано: $\partial_y\partial_xf(0)=-1\ne1=\partial_x\partial_yf(0)$ |
| класичний варіант | мішані неперервні в $a$ | у Пеано вони розривні (залежать від напрямку) |
| теорема 17 | **усі** частинні порядку $\le m$ неперервні | лише мішані неперервні — $f''$ може не існувати ($\partial_x^2$, $\partial_y^2$ відсутні) |
| $\|\|\|\cdot\|\|\|_m$ розрізняє простори | — | $\sin(nx)/n\to0$ у $C^0$, але $\|\|\|f_n\|\|\|_1=1$ |
| $h''=g''f'^2+g'f''$ | — | «наївне» $g''(f)f''$ хибне: $h=\sin e^x$ |

## Застосування

### Оптимізація і ML

> [!ml] Гессіан і методи другого порядку
> Крок Ньютона $x\leftarrow x-f''(x)^{-1}f'(x)$ використовує саме білінійну форму $f''$. Завдяки теоремі 16 її матриця симетрична, і для неї працюють Холецький, спряжені градієнти, Ланцош. Квазіньютонівські методи (BFGS, L-BFGS) будують **симетричні** наближення гессіана. Натуральний градієнт і K-FAC — симетричні наближення матриці Фішера (математичне сподівання гессіана від’ємної лог-правдоподібності).

![[an.03.06-newton-vs-gd.svg]]

> [!ml] Гессіан-векторні добутки в autodiff
> $f''(x)\vec v=D_{\vec v}(f')(x)$ — це (III, 6; 2): похідна градієнта за напрямком $\vec v$. У JAX/PyTorch це forward-over-reverse (`jvp` від `grad`) за ціною кількох градієнтів, без побудови $n\times n$ матриці. Симетрія дає $\vec u^Tf''\vec v=\vec v^Tf''\vec u$, тому reverse-over-forward дає те саме. На HVP будуються оцінки «гостроти» мінімумів (sharpness, SAM), спектр гессіана нейромереж і функції впливу (influence functions).

![[an.03.06-hessian-geometry.svg]]

### Фізика і Scientific ML

> [!ml] Потенціали, сили й симетрія
> Якщо сила — градієнт потенціалу, $F=-\nabla U$, то матриця жорсткості $-\partial F_i/\partial x_j=\partial^2U/\partial x_i\partial x_j$ симетрична за теоремою 16 (закон взаємності Максвелла–Бетті в пружності). Звідси тест на потенціальність поля: $\partial_jF_i=\partial_iF_j$ (rot $F=0$). Це умова, яку закладають у PINN/Hamiltonian NN, коли силу вчать як градієнт скалярної мережі. Співвідношення Максвелла в термодинаміці ($\partial T/\partial V|_S=-\partial p/\partial S|_V$) — та сама симетрія других похідних внутрішньої енергії.

### Аналіз і обчислення

> [!ml] Формула Лейбніца і Тейлор-режим autodiff
> Формула Лейбніца — основа «Taylor-mode» автодиференціювання (jax.experimental.jet). Коефіцієнти Тейлора добутку — згортка коефіцієнтів множників. Для композиції замість цього — формула Фаа ді Бруно. Мультиіндексний Лейбніц потрібен у теорії розподілів (§ про згортки), в оцінках Соболєва $\|uv\|_{H^m}$ і для поліноміальних хаосів у UQ.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| похідна другого порядку | second derivative | производная второго порядка | dérivée seconde |
| частинна похідна другого порядку | second-order partial derivative | частная производная второго порядка | dérivée partielle seconde |
| симетричне білінійне відображення | symmetric bilinear map | симметричное билинейное отображение | application bilinéaire symétrique |
| послідовні похідні | successive derivatives | последовательные производные | dérivées successives |
| мультиіндекс | multi-index | (система $n$ целых чисел) | multi-indice |
| $m$ разів неперервно диференційовна, клас $C^m$ | $m$ times continuously differentiable | $m$ раз непрерывно дифференцируемая | $m$ fois continûment différentiable |
| формула Лейбніца | Leibniz rule | формула Лейбница | formule de Leibniz |
| гессіан | Hessian | (гессиан) | hessienne |

> [!verify] Терміни
> Зі скану: «частной производной второго порядка», «симметричным», «Последовательные производные», «$m$ раз непрерывно дифференцируемой», «Производная произведения (формула Лейбница)». Слова «гессіан» і «мультиіндекс» Шварц тут не вживає.

^verify-terms-higher

## Код і тести

- Математика (`src/mathkit/core/derivatives.py`):
  - приклад Пеано: `peano_example`, `peano_partials`;
  - гессіан і доведення теореми 16: `hessian`, `second_difference`;
  - $m$-лінійні форми: `multilinear_eval`, `symmetrize`, `monomial_derivative`;
  - композиція (III, 6; 38): `comp_second`;
  - норма (III, 6; 27₂): `cm_norm`.
- Мультиіндекси й Лейбніц (`src/mathkit/core/multiindex.py`): `mfactorial`, `mbinom`, `below`, `mpower`, `poly_deriv`, `poly_mul`, `leibniz`, `n_mixed_partials`.
- Тести: `tests/theorems/test_an_03_06_higher_derivatives.py` — 14 тестів.
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_higher.py` — 6 статичних і анімація доведення теореми 16.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/HigherDerivatives.lean`
> - теореми 16 і 16₂: `Atlas.An0306.schwarz_symmetric`, `Atlas.An0306.symm_of_contDiff`;
> - теорема 18 (Лейбніц і гладкість): `Atlas.An0306.leibniz`, `Atlas.An0306.leibniz_poly`, `Atlas.An0306.product_smooth`, `Atlas.An0306.bilinear_smooth`;
> - теорема 19: `Atlas.An0306.comp_smooth`;
> - (III, 6; 39) на прикладі: `Atlas.An0306.second_deriv_comp`.
>
> У mathlib теорема 16 — `second_derivative_symmetric_of_eventually`: потрібна $f'$ в околі й диференційовність $f'$ у точці, як у Шварца.

## Вправи

**1.** Знайдіть усі різні частинні похідні третього порядку $f=x^2y+yz^3$ і перевірте, що їх не більше $\binom{3+3-1}{3}=10$.

> [!solution]-
> Ненульові: $\partial_x^2\partial_y=2$, $\partial_y\partial_z^2=6z$, $\partial_z^3=6y$. Решта нульові. Різних мультиіндексів з $|\vec p|=3$ у $\mathbb R^3$ — 10, і кожна з 27 похідних збігається з однією з них — *теорема 16₂*.

**2.** Доведіть: якщо $f''(a)=0$ для всіх $a$ опуклої $\Omega$, то $f$ афінна на $\Omega$.

> [!solution]-
> 1. $f'$ має нульову похідну на опуклій $\Omega$ ⇒ $f'\equiv L$ стала — *[[an.03.05 Mean value inequality#^cor-lipschitz|наслідок 2 теореми 13]] з $M=0$*.
> 2. $g(x)=f(x)-L(x-a)$ має $g'=0$ ⇒ стала, тобто $f(x)=f(a)+L(x-a)$ — афінна.

**3.** Покажіть, що для $f(x,y)=x^2\arctan\frac yx-y^2\arctan\frac xy$ (доозначеної нулем на осях) $\partial_y\partial_xf(0)\ne\partial_x\partial_yf(0)$.

> [!solution]-
> $\partial_xf(0,y)=\lim_{x\to0}\frac{f(x,y)}x=-y$ (бо $x\arctan\frac yx\to0$, $\frac{y^2}x\arctan\frac xy\to y$). $\partial_yf(x,0)=x$ аналогічно. Тоді $\partial_y\partial_xf(0)=-1$, $\partial_x\partial_yf(0)=1$. Це варіант прикладу Пеано: мішані похідні однорідні нульового степеня і розривні в нулі.

**4.** Обчисліть $(x^3e^{2x})^{(10)}$ за формулою Лейбніца.

> [!solution]-
> $(x^3)^{(k)}=0$ при $k>3$, тож
> $$\sum_{k=0}^3\binom{10}k(x^3)^{(k)}(e^{2x})^{(10-k)}=e^{2x}\bigl(2^{10}x^3+10\cdot3x^2\cdot2^9+45\cdot6x\cdot2^8+120\cdot6\cdot2^7\bigr)=e^{2x}\bigl(1024x^3+15360x^2+69120x+92160\bigr).$$

**5.** $h=g\circ f$, $f:\mathbb R\to\mathbb R^n$, $g:\mathbb R^n\to\mathbb R$. Запишіть $h''$ через гессіан $g$.

> [!solution]-
> З (III, 6; 38) при $\vec X=\vec Y=1$: $h''(t)=f'(t)^TH_g(f(t))f'(t)+\nabla g(f(t))\cdot f''(t)$. Перший доданок — кривина $g$ уздовж швидкості, другий — прискорення кривої вздовж градієнта. Це формула для другої похідної функції втрат уздовж траєкторії оптимізатора.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Гессіан і його спектр

$f(x,y)=\cos x+0.6\cos y+0.2\sin x\sin y$. Знайдіть гессіан у $(\pi,\pi)$ і $(\pi,0)$ і класифікуйте точки за знаками власних чисел.

> [!solution]- Розв'язок
> 1. $f_{xx}=-\cos x-0.2\sin x\sin y$, $f_{yy}=-0.6\cos y-0.2\sin x\sin y$, $f_{xy}=0.2\cos x\cos y$; $\nabla f=0$ в обох точках.
> 2. $(\pi,\pi)$: $H=\begin{psmallmatrix}1&0.2\\0.2&0.6\end{psmallmatrix}$, $\lambda=0.8\pm\sqrt{0.04+0.04}=0.8\pm0.283$ — обидва додатні: мінімум.
> 3. $(\pi,0)$: $H=\begin{psmallmatrix}1&-0.2\\-0.2&-0.6\end{psmallmatrix}$, $\lambda=0.2\pm\sqrt{0.64+0.04}=0.2\pm0.825$ — різних знаків: сідло.
>
> **Відповідь:** $\lambda\approx1.083,\,0.517$ (мінімум) і $\lambda\approx1.025,\,-0.625$ (сідло). Тест: `test_theorem16_hessian_symmetric` (симетрія різницевого гессіана).
>
> ![[an.03.06-hessian-geometry.svg]]

### Задача 2. Кількість доданків Лейбніца

Скільки доданків у формулі (III, 6; 36₂) для $\vec p=(3,2)$ і чому дорівнює сума коефіцієнтів? Перевірте на $u=v=e^{x+y}$.

> [!solution]- Розв'язок
> 1. Доданків стільки, скільки $\vec q\le\vec p$: $(3+1)(2+1)=12$.
> 2. $\sum_{\vec q\le\vec p}\binom{\vec p}{\vec q}=\prod_i2^{p_i}=2^{|\vec p|}=32$.
> 3. Для $u=v=e^{x+y}$: $D^{\vec q}u=e^{x+y}$, тож права частина $=32e^{2(x+y)}$. Ліва: $D^{(3,2)}e^{2(x+y)}=2^5e^{2(x+y)}$ ✓.
>
> **Відповідь:** 12 доданків, сума коефіцієнтів 32. Тест: `test_leibniz_two_variables`.
>
> ![[an.03.06-leibniz-lattice.svg]]

### Задача 3. Друга похідна композиції

$h(x,y)=g(f(x,y))$, $f=(xy,\,x+y^2)$, $g(u,v)=u^2v$. Обчисліть $h''(a)(\vec X,\vec Y)$ у $a=(0.7,-0.3)$ для $\vec X=(1,0.4)$, $\vec Y=(-0.3,1.1)$ за (III, 6; 38).

> [!solution]- Розв'язок
> 1. $u=-0.21$, $v=0.79$; $f'(a)=\begin{psmallmatrix}-0.3&0.7\\1&-0.6\end{psmallmatrix}$, $f'\vec X=(-0.02,0.76)$, $f'\vec Y=(0.86,-0.96)$.
> 2. $g''=\begin{psmallmatrix}2v&2u\\2u&0\end{psmallmatrix}=\begin{psmallmatrix}1.58&-0.42\\-0.42&0\end{psmallmatrix}$: $g''(f'\vec X,f'\vec Y)=1.58\cdot(-0.02)(0.86)-0.42\bigl((-0.02)(-0.96)+0.76\cdot0.86\bigr)=-0.0272-0.2826=-0.3098$.
> 3. $f''(\vec X,\vec Y)=(X_1Y_2+X_2Y_1,\ 2X_2Y_2)=(1.1-0.12,\ 0.88)=(0.98,0.88)$. $g'=(2uv,u^2)=(-0.3318,0.0441)$: $g'f''=-0.3252+0.0388=-0.2864$.
> 4. Разом: $h''(a)(\vec X,\vec Y)\approx-0.596$.
>
> **Відповідь:** $\approx-0.596$; тест `test_composition_second_derivative_vector` звіряє з різницевим гессіаном.
>
> ![[an.03.06-comp-second.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p257-schwarz|теорема 16]], [[#^verify-p260-typos|опечатки в (III, 6; 14)]], [[#^verify-p262-multi|порядок m і мультиіндекси]], [[#^verify-p266-leibniz|теореми 17–19]], [[#^verify-terms-higher|терміни]].
- [ ] [[#^gap-identification|Два способи ототожнення]], [[#^gap-count|кількість різних похідних]] — наші пояснення.
- [ ] [[#^counterex-peano|Приклад Пеано]] — формула мішаної похідної.
- [ ] Задача 3: арифметика.

## Відкриті питання

- #q Шварц бере вправу з (III, 6; 22₂) без доведення — чи варто винести формулу Фаа ді Бруно для $(g\circ f)^{(m)}$ при $E=F=G=\mathbb K$ сюди чи чекати теореми 21₃?
- #q Зауваження 1° до теореми 16: чи достатньо, щоб друга похідна існувала у звуження на площину, і для теореми 16₂ (звуження на $m$-вимірний підпростір)?
