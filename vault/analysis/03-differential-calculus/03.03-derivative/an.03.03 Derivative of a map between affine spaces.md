---
type: section
node: an.03.03
src: "schwartz-1 с. 208–230"
created: 2026-12-16
tags: [section]
---

# §03.03 Похідна відображення афінних просторів

*Derivative of a map between affine spaces* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.02 Real functions of a real variable. One-sided continuity|§03.02]] · далі: [[an.03.04 Chain rule|§03.04]]

Джерело: Шварц, т. 1, с. 208–230. Сторінки: `uv run mathkit section an.03.03 --render`.

> [!en] In a nutshell
> For $f:\Omega\subset\mathbb K\to F$ (affine normed) the *derivative vector* $\vec f'(a)=\lim(f(a+h)-f(a))/h\in\vec F$ (velocity, acceleration). For $\Omega\subset E$ there are two notions. The *directional derivative* $D_{\vec X}f(a)=\frac d{dt}f(a+t\vec X)|_{t=0}$; along a basis it gives the partial derivatives and the *Jacobian matrix*. It is too weak: Schwartz's $x^5/((y-x^2)^2+x^8)$ has all directional derivatives at $0$, is discontinuous there, and $\vec X\mapsto D_{\vec X}f(0)$ is not linear. The *total (Fréchet) derivative* $f'(a)\in\mathcal L(\vec E;\vec F)$ is defined by $f(a+h)=f(a)+f'(a)h+\varphi(h)\|h\|$, $\varphi\to0$. Theorem 8: it is unique, implies continuity, and $D_{\vec X}f(a)=f'(a)\vec X$. Its matrix is the Jacobian matrix, and its determinant (for $E=F$) is basis-free. Geometric meaning (Theorem 8A): the *contingent* (tangent cone) of the graph is the subspace $\vec Y=f'(a)\vec X$. *Gradient* = Riesz vector of $f'(x)$. Rules: constant/affine (8₂), linearity (8₃), maps into products (8₄), partial derivative maps on products (9), continuous bilinear maps $dB=B(dx_1,x_2)+B(x_1,dx_2)$ (9₂). $C^1$ maps, the space $(F^\Omega)_{b;1}$ with $|||f|||_1=\max(|||f|||,|||f'|||)$.

## Навіщо цей розділ

Тут з'являється головне означення всього курсу: **похідна — це лінійне відображення**, найкраще лінійне наближення приросту. Шварц пише його відразу в загальному вигляді. $E$ і $F$ — будь-які афінні нормовані простори, скінченно- чи нескінченновимірні, і формули ті самі, що для $f:\mathbb R\to\mathbb R$. Це не естетика: варіаційне числення (§11), похідна за параметрами нейромережі, похідна розв'язку ODE за початковими умовами, лінеаризація PDE — усе це похідні в просторах функцій. Скінченновимірна інтуїція про «матрицю частинних похідних» там не працює, а означення (III, 3; 13) працює.

Друга лінія — **чому частинних (і взагалі напрямлених) похідних мало**. Шварц будує контрприклад, у якому похідна є вздовж кожного вектора, а функція навіть не неперервна. Причина в тому, що напрямлені похідні бачать функцію лише на прямих, а повна похідна — на всьому околі. Звідси вимога рівномірності: $\varphi(h)\to0$ при $h\to0$ з будь-якого боку одночасно.

Що варто винести:
1. $f'(a)$ — елемент $\mathcal L(\vec E;\vec F)$; $f'(a)\vec X$ — вектор з $\vec F$. Похідний вектор $\vec f'(a)=f'(a)\cdot1$ — окремий випадок $E=\mathbb K$.
2. Повна ⇒ напрямлені (лінійно за $\vec X$) ⇒ частинні ⇒ матриця Якобі. Жодна зі зворотних стрілок не діє без додаткових умов (теорема 15 — неперервні частинні).
3. Похідна білінійного $B$ — «правило Лейбніца» $B(dx_1,x_2)+B(x_1,dx_2)$, і з нього виходять усі правила добутку: числа, матриці, скалярні добутки, композиції операторів.

## Розбір

### Похідний вектор функції скалярної змінної (с. 208–209) · *Derivative vector*

> [!def] Похідний вектор · с. 208 · *Derivative vector*
> Нехай $\Omega\subset\mathbb K$ відкрита ($\mathbb K=\mathbb R$ або $\mathbb C$), $F$ — афінний нормований простір над $\mathbb K$, $f:\Omega\to F$. **Похідний вектор** у $a\in\Omega$ — це
> $$\vec f'(a)=\lim_{h\ne0,\ h\to0,\ a+h\in\Omega}\frac{\overrightarrow{f(a+h)-f(a)}}{h}\in\vec F,\tag{III, 3; 1}$$
> якщо границя існує. Існування і значення залежать лише від топології $\vec F$, не від норми. Для $\mathbb K=\mathbb R$ є ще ліва й права похідні; далі — $\vec f''$, …, $\vec f^{(m)}$, класи $C^m$, $C^\infty$, як у [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative|§03.02]].
>
> *Спирається на:* [[an.03.01 Affine spaces#^def-affine|афінний простір]] · [[an.02.05 Sequences. Limits. Convergence#^def-limit-along|границя]] · [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence|еквівалентні норми]]

^def-derivative-vector

Значення $f$ лежать в афінному $F$, а похідні — у векторному $\vec F$. Це різниця точок, поділена на число. Механіка: рух $t\mapsto M(t)$ в афінному 3-просторі, $\frac{d\vec M}{dt}$ — швидкість, $\frac{d^2\vec M}{dt^2}$ — прискорення, обидва — вектори. Якщо $F$ скінченновимірний із системою координат $b,(\vec f_i)$, то $f(x)=b+\sum F_i(x)\vec f_i$ (III, 3; 2) і $\vec f'(x)=\sum F_i'(x)\vec f_i$ (III, 3; 3). Тобто **$f$ диференційовна ⟺ диференційовні її координати**, і похідна покоординатна.

### Похідна вздовж вектора, матриця Якобі (с. 209–212) · *Directional derivative, Jacobian matrix*

> [!def] Похідна вздовж вектора · с. 209–210 · *Directional derivative*
> Для $f:\Omega\subset E\to F$, $\Omega$ відкрита в афінному нормованому $E$, $a\in\Omega$, $\vec X\in\vec E$:
> $$D_{\vec X}f(a)=\Bigl(\frac d{dt}f(a+t\vec X)\Bigr)_{t=0}=\lim_{t\ne0,\ t\to0,\ a+t\vec X\in\Omega}\frac{\overrightarrow{f(a+t\vec X)-f(a)}}{t}.\tag{III, 3; 4}$$
> Множина $\mathbb K_{a,\vec X}=\{t:a+t\vec X\in\Omega\}$ — прообраз відкритої $\Omega$ при неперервному $t\mapsto a+t\vec X$. Вона відкрита й містить 0, тож означення коректне. $D_{\vec 0}f=0$. Похідна вздовж одиничного вектора — **похідна за напрямом** (залежить від норми $E$!). Наприклад, **нормальна похідна** $d/d\nu$ до гіперповерхні.
>
> *Спирається на:* [[#^def-derivative-vector|похідний вектор]] · [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|прообраз відкритої]]

^def-directional

Якщо $D_{\vec X}f$ існує всюди, то це нова функція $\Omega\to\vec F$, і можна брати $D_{\vec Y}D_{\vec X}f(a)$ — частинні похідні вищих порядків. Для $E=\mathbb K$, $\vec X=1$: $D_1f=\vec f'$.

> [!def] Частинні похідні, матриця Якобі, якобіан · с. 211–212 · *Partial derivatives, Jacobian matrix*
> Якщо в $E$ вибрано систему координат $a,(\vec e_j)$, то **частинні похідні** — похідні вздовж базисних векторів:
> $$\vec\partial_jf(x)=\frac{\vec\partial f}{\partial x_j}(x)=D_{\vec e_j}f(x).\tag{III, 3; 6}$$
> Якщо ще й $F$ має координати $b,(\vec f_i)$, то $\frac{\vec\partial f}{\partial x_j}=\sum_i\frac{\partial F_i}{\partial x_j}\vec f_i$ (III, 3; 7). Матриця $\bigl(\frac{\partial F_i}{\partial x_j}(x)\bigr)$ розміру $m\times n$ (III, 3; 8) — **матриця Якобі**. Для $m=n$ її визначник — **якобіан** $\frac{D(y_1,\dots,y_n)}{D(x_1,\dots,x_n)}$.
>
> *Спирається на:* [[#^def-directional|похідна вздовж вектора]] · [[al.01.08 The matrix algebra|матриці]]

^def-jacobian

> [!counterex] Похідні вздовж усіх векторів є, а функція розривна · с. 212–213, (III, 3; 9)
> $$f(x,y)=\frac{x^5}{(y-x^2)^2+x^8},\qquad f(0,0)=0.$$
> 1. **Поза нулем** знаменник $\ne0$ (обидва доданки нулі лише при $x=0$, $y=0$), тож $f$ — частка многочленів, диференційовна.
> 2. **У нулі вздовж $(X,Y)$, $Y\ne0$:** $f(tX,tY)=\frac{t^5X^5}{t^2Y^2+\dots}=\frac{X^5}{Y^2}t^3+\dots$ (III, 3; 10) ⇒ похідна $0$ — *розклад за малим $t$: знаменник $\sim t^2Y^2$*.
> 3. **Вздовж $(X,0)$, $X\ne0$:** $f(tX,0)=\frac{t^5X^5}{t^4X^4+t^8X^8}=tX+\dots$ (III, 3; 11) ⇒ похідна $X$.
> 4. **Розривність:** на параболі $y=x^2$: $f=x^5/x^8=1/x^3\to\infty$.
> 5. **Нелінійність:** $D_{(X,0)}f(0)=X$, але $D_{(X,Y)}f(0)=0$ при $Y\ne0$. Тож $D_{(1,0)}+D_{(0,1)}=1\ne0=D_{(1,1)}$.
>
> Однорідність $D_{\lambda\vec X}f(a)=\lambda D_{\vec X}f(a)$ (III, 3; 12) зберігається завжди: заміна $s=t\lambda$ у (III, 3; 4). Тести: `test_schwartz_example_directional`, `test_schwartz_example_discontinuous`, `test_schwartz_example_not_linear`, `test_directional_homogeneous`.
>
> *Спирається на:* [[#^def-directional|похідна вздовж вектора]]

^counterex-directional

![[an.03.03-directional-trap.svg]]

Шварц пояснює це так: при обчисленні $D_{\vec X}f(a)$ використовується поведінка $f$ лише на прямих через $a$, а корисно враховувати поведінку в усьому околі. На кожній прямій парабола $y=x^2$ перетинає малий окіл нуля лише в одній точці, далекій від початку (крім осі $x$). Тому кожна пряма її «не помічає», хоча вздовж самої параболи $f$ вибухає.

> [!counterex] Ще простіше: частинні є, неперервності немає
> $f(x,y)=\frac{xy}{x^2+y^2}$, $f(0,0)=0$. На осях $f\equiv0$, тож $\partial_xf(0)=\partial_yf(0)=0$, але на діагоналі $f\equiv\frac12$. Тут, на відміну від (III, 3; 9), похідних уздовж діагоналей немає. Lean: `Atlas.An0303.corner_not_continuous`; тест `test_partials_without_continuity`.

^counterex-corner

> [!verify] с. 208–213: похідний вектор, похідна вздовж вектора, якобіан, контрприклад
> Звір: (III, 3; 1)–(III, 3; 8) (зокрема виноску про $\mathbb K$ і індекси $I=\{1..m\}$, $J=\{1..n\}$ — рядки $F_i$, стовпці $x_j$); зауваження про нормальну похідну $d/d\nu$; (III, 3; 9) — знаменник $(y-x^2)^2+x^8$; (III, 3; 10)–(III, 3; 12) і фразу «на параболі $y-x^2=0$ … $1/x^3$».

^verify-p208-directional

### Повна похідна (с. 213–218) · *Total derivative*

> [!def] Повна похідна, похідне відображення · с. 213 · *Total (Fréchet) derivative*
> $f:\Omega\subset E\to F$ має в $a\in\Omega$ **похідне відображення** (повну похідну, диференціал) $L$, якщо $L:\vec E\to\vec F$ лінійне неперервне і для $a+\vec h\in\Omega$
> $$f(a+\vec h)=f(a)+L\vec h+\vec\varphi(\vec h)\|\vec h\|,\qquad\vec\varphi(\vec h)\to\vec0\ \text{при}\ \vec h\ne\vec0,\ \vec h\to\vec0.\tag{III, 3; 13}$$
> Тобто приріст $\Delta f$ дорівнює $L\vec h$ з похибкою — нескінченно малою вищого порядку, ніж $\|\vec h\|$. Для $\vec h\ne0$ функція $\vec\varphi(\vec h)=[\overrightarrow{f(a+\vec h)-f(a)}-L\vec h]/\|\vec h\|$ визначена однозначно; домовляються $\vec\varphi(\vec0)=\vec0$. За теоремою 12 гл. II існування і значення $L$ залежать лише від топологій $E$, $F$, а не від норм. Позначення: $f'(a)$, $\frac{df}{dx}(a)\in\mathcal L(\vec E;\vec F)$; значення на векторі — $f'(a)\vec X$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm|неперервні лінійні]] · [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence|еквівалентні норми]]

^def-total

![[an.03.03-zoom-anim.webp]]

> [!thm] Теорема 8 · с. 214 · *Uniqueness; total ⇒ directional*
> Якщо $f$ має в $a$ похідну, то вона єдина, $f$ неперервна в $a$, і $f$ має в $a$ похідну вздовж кожного $\vec X$, причому $\vec X\mapsto D_{\vec X}f(a)$ — це саме $L$:
> $$D_{\vec X}f(a)=f'(a)\vec X.\tag{III, 3; 14, 14₂}$$
>
> *Спирається на:* [[#^def-total|повна похідна]] · [[#^def-directional|похідна вздовж вектора]]

^thm-total

> [!proof]- Доведення
> 1. **Неперервність.** $L$ неперервне, тож $L\vec h\to0$; $\vec\varphi(\vec h)\|\vec h\|\to0$ — *добуток обмеженого на нескінченно мале*. За (III, 3; 13) $f(a+\vec h)\to f(a)$.
> 2. **Напрямлена похідна.** Підставимо $\vec h=t\vec X$; для малого $|t|$ точка $a+t\vec X\in\Omega$ — *$\Omega$ відкрита*:
> $$\frac{\overrightarrow{f(a+t\vec X)-f(a)}}t=L\vec X+\frac{|t|}t\vec\varphi(t\vec X)\|\vec X\|.\tag{III, 3; 15}$$
> 3. $\bigl|\frac{|t|}t\bigr|=1$, а $\vec\varphi(t\vec X)\to0$ при $t\to0$. Отже, ліва частина $\to L\vec X$, тобто $D_{\vec X}f(a)=L\vec X$.
> 4. **Єдиність.** Значення $L\vec X$ визначене функцією $f$ через границю (III, 3; 4) для кожного $\vec X$, тож двох різних $L$ бути не може.
>
> Lean: `Atlas.An0303.deriv_unique`, `Atlas.An0303.continuous_of_fderiv`, `Atlas.An0303.directional_eq`, `Atlas.An0303.directional_smul`. Тести: `test_theorem8_directional_is_linear`, `test_remainder_vanishes_iff_derivative`, `test_schwartz_example_no_total_derivative`.

> [!gap] Чому в (III, 3; 9) похідної немає — без посилання на розривність
> Якби $L$ існувало, за теоремою 8 $L(X,Y)=D_{(X,Y)}f(0)$. Але ця функція не лінійна (крок 5 контрприкладу). Якщо ж узяти найкращого кандидата $L(X,Y)=X$ (він правильний на осі), то на параболі $\vec h=(r,r^2)$: $|\varphi(\vec h)|\approx|1/r^3-r|/r\to\infty$. Тест `test_schwartz_example_no_total_derivative` це перевіряє.

^gap-no-total

**Зауваження Шварца.**
1. **$\mathbb C$ і $\mathbb R$.** Афінні простори над $\mathbb C$ — також афінні над $\mathbb R$, і $\mathbb C$-лінійне $L$ є $\mathbb R$-лінійним. Отже, $\mathbb C$-похідна є й $\mathbb R$-похідною з тим самим $L$. Обернене хибне: $z\mapsto\bar z$ $\mathbb R$-диференційовна (матриця $\operatorname{diag}(1,-1)$), але не $\mathbb C$. $\mathbb R$-лінійне $\mathbb C\to\mathbb C$ є $\mathbb C$-лінійним ⟺ матриця має вигляд $\begin{psmallmatrix}a&-b\\b&a\end{psmallmatrix}$ — **умови Коші — Рімана**. Lean: `Atlas.An0303.complex_to_real`; тест `test_complex_vs_real_derivative`.
2. **Похідна і похідний вектор.** Для $E=\mathbb K$ є і $\vec f'(a)\in\vec F$ (III, 3; 1), і $f'(a)\in\mathcal L(\mathbb K;\vec F)$ (III, 3; 13). Одне існує ⟺ існує інше, і $\vec f'(a)=f'(a)\cdot1$ (III, 3; 15₂). Шварц визнає, що слово «похідна» двозначне, але «на практиці це майже не заважає». Для $E=F=\mathbb K$ похідне відображення — гомотетія $X\mapsto f'(a)X$.
3. **Координати.** $f'(x)\vec X=\sum_jX_j\frac{\vec\partial f}{\partial x_j}(x)$ (III, 3; 15₃). У координатах $Y_i=\sum_j\frac{\partial F_i}{\partial x_j}X_j$ (III, 3; 16): **матриця $f'(x)$ — матриця Якобі**, стовпці — образи базисних векторів $f'(x)\vec e_j=\vec\partial f/\partial x_j$. Тест: `test_jacobian_columns_are_partials`.

![[an.03.03-complex-circles.svg]]

Звідси й **внутрішній якобіан**. Визначник лінійного $E\to E$ не залежить від базису, тому для $f:\Omega\subset E\to E$ якобіан у $x$ — це $\det f'(x)$ без жодних координат. Геометрично — коефіцієнт зміни об'єму малих паралелепіпедів. Тест: `test_jacobian_determinant_area`.

![[an.03.03-jacobian-grid.svg]]

> [!def] Диференціал · с. 217–218 · *Differential*
> Точки позначають $x,y$, а вектори — $\vec{dx},\vec{dy}$. Тоді похідна — це відображення $\vec{dx}\mapsto\vec{dy}=f'(x)\vec{dx}$ (III, 3; 17). У координатах $\vec{dy}=\sum_j\frac{\vec\partial f}{\partial x_j}dx_j$ (III, 3; 18), $dz=p\,dx+q\,dy$ для $z=f(x,y)$ (III, 3; 19), $dy_i=\sum_j\frac{\partial F_i}{\partial x_j}dx_j$ (III, 3; 19A).
>
> *Спирається на:* [[#^def-total|повна похідна]]

^def-differential

Тут $dx$ — не «нескінченно мала величина», а звичайний вектор, аргумент лінійного відображення $f'(x)$. Так диференціали трактують сучасна диференціальна геометрія (1-форми) і автодиференціювання (тангенсні вектори в JVP).

> [!verify] с. 213–218: повна похідна, теорема 8, зауваження 1°–3°, диференціал
> Звір: (III, 3; 13) і формулу для $\vec\varphi$; посилання на теорему 12 гл. II; формулювання теореми 8 і (III, 3; 14), (III, 3; 15), (III, 3; 14₂); у зауваженні 2° — (III, 3; 15₂) і фразу про двозначність; (III, 3; 15₃), (III, 3; 16) з індексами; означення якобіана без базису; (III, 3; 17)–(III, 3; 19A).

^verify-p213-total

### Геометрична інтерпретація: контингенція (с. 218–221) · *Tangent cone (contingent)*

> [!def] Дотичний вектор, контингенція · с. 218–219 · *Tangent vector, contingent cone*
> $\mathcal E$ — множина в афінному нормованому $G$, $A\in\mathcal E$. Вектор $\vec X\in\vec G$ **дотичний** до $\mathcal E$ в $A$, якщо є точки $M_n\in\mathcal E$, $M_n\to A$, і скаляри $\lambda_n\ge0$ з $\lambda_n\overrightarrow{AM_n}\to\vec X$. $\vec0$ завжди дотичний. Якщо $\vec X$ дотичний, то $\lambda\vec X$ ($\lambda\ge0$) теж. Для $\vec X\ne0$ обов'язково $\lambda_n\to+\infty$. Множина дотичних векторів — **векторна контингенція** $\mathcal E$ в $A$, а $\{A+\vec X\}$ — **афінна контингенція**. Обидві залежать лише від топології $G$.
>
> *Спирається на:* [[an.02.05 Sequences. Limits. Convergence#^def-real-limits|границі послідовностей]]

^def-contingent

У сучасній термінології це **дотичний конус Буліґана** (*Bouligand tangent cone*). Він завжди конус, але не завжди підпростір. Для $|x|$ у нулі це два промені, для напівкубічної параболи $y^2=x^3$ — один.

> [!thm] Теорема 8A · с. 219 · *Tangent space of a graph*
> Нехай $f:\Omega\subset E\to F$ диференційовна в $a$, $b=f(a)$, $\mathcal E=\{(x,f(x))\}\subset E\times F$ — графік. Векторна контингенція $\mathcal E$ в $A=(a,b)$ — це векторний підпростір $\vec E\times\vec F$
> $$\vec Y=f'(a)\vec X,\tag{III, 3; 19₂}$$
> а афінна — афінний підпростір $\overrightarrow{y-b}=f'(a)\overrightarrow{x-a}$ (III, 3; 19₃).
>
> *Спирається на:* [[#^def-contingent|контингенція]] · [[#^def-total|повна похідна]]

^thm-contingent

> [!proof]- Доведення
> 1. **Лема.** Нехай $x_n\to a$, $\lambda_n\ge0$, $\lambda_n(x_n-a)\to\vec X$. За (III, 3; 13): $\overrightarrow{f(x_n)-b}=f'(a)\overrightarrow{x_n-a}+\vec\alpha_n\|x_n-a\|$, $\vec\alpha_n\to0$ (III, 3; 19₄). Множимо на $\lambda_n$ (III, 3; 19₅).
> 2. Перший доданок $\to f'(a)\vec X$ — *$f'(a)$ неперервне*. Другий: $\|\lambda_n(x_n-a)\|\to\|\vec X\|$ (обмежене), $\vec\alpha_n\to0$ ⇒ $\to0$. Отже, $\lambda_n\overrightarrow{f(x_n)-b}\to f'(a)\vec X$.
> 3. **⊂.** Якщо $(\vec X,\vec Y)$ дотичний, $M_n=(x_n,f(x_n))\to A$ і $\lambda_n\overrightarrow{AM_n}\to(\vec X,\vec Y)$, то покомпонентно $\lambda_n(x_n-a)\to\vec X$, $\lambda_n(f(x_n)-b)\to\vec Y$ — *[[an.02.06 Product topology#^thm-product-convergence|збіжність у добутку]]*. За кроком 2 $\vec Y=f'(a)\vec X$.
> 4. **⊃.** Нехай $\vec Y=f'(a)\vec X$. Візьмемо $x_n=a+t_n\vec X$, $t_n>0$, $t_n\to0$, $\lambda_n=1/t_n$. Тоді $\lambda_n(x_n-a)=\vec X$, і за кроком 2 $\lambda_n(f(x_n)-b)\to\vec Y$. Отже, $(\vec X,\vec Y)$ дотичний.
>
> Тест: `test_contingent_graph_is_line`.

![[an.03.03-contingent.svg]]

Підпростір (III, 3; 19₂) — **дотичний векторний підпростір** до многовиду $\mathcal E$ в $A$; (III, 3; 19₃) — **дотичний лінійний многовид**. Афінна функція $x\mapsto b+f'(a)\overrightarrow{x-a}$ — **дотична афінна функція**. Правило: у диференціалі $\vec{dy}=f'(a)\vec{dx}$ замінити $\vec{dx}\to\overrightarrow{x-a}$, $\vec{dy}\to\overrightarrow{y-b}$. Для поверхні $z=f(x,y)$ це $z-c=p(x-a)+q(y-b)$ (III, 3; 19₆), а для кривої $y=g(x)$, $z=h(x)$ — $y-b=g'(a)(x-a)$, $z-c=h'(a)(x-a)$ (III, 3; 19₇). Тест: `test_tangent_plane`.

![[an.03.03-tangent-plane.svg]]

> [!verify] с. 218–221: контингенція, теорема 8A
> Звір: означення дотичного вектора ($\lambda_n\ge0$, $\lambda_n\overrightarrow{AM_n}\to\vec X$) і термін «контингенция»; виноску про «рівняння множини»; (III, 3; 19₂)–(III, 3; 19₇); доведення (обидва напрями). Чи в книзі справді $\overrightarrow{y-b}=f'(a)\cdot\overrightarrow{x-a}$ з векторами?

^verify-p218-contingent

### Градієнт (с. 221–222) · *Gradient*

> [!def] Градієнт · с. 221 · *Gradient*
> $E$ — скінченновимірний евклідів афінний простір над $\mathbb R$, $f$ дійсна на $\Omega\subset E$. Похідна $f'(x)$ — лінійна форма, тобто елемент $\vec E'$. За теоремою 2₄ існує єдиний $\vec Y\in\vec E$ з
> $$f'(x)\vec X=(\vec X\,|\,\vec Y)\quad\text{для всіх }\vec X.\tag{III, 3; 20}$$
> Це **градієнт** $\overrightarrow{\operatorname{grad}}f(x)$. Отже, $D_{\vec X}f(x)=(\overrightarrow{\operatorname{grad}}f(x)\,|\,\vec X)$, $df=(\overrightarrow{\operatorname{grad}}f(x)\,|\,\vec{dx})$ (III, 3; 21). В ортонормованому базисі $df=\sum Y_idx_i$ (III, 3; 22), $Y_i=\frac{\partial f}{\partial x_i}$ (III, 3; 23).
>
> *Спирається на:* [[an.03.01 Affine spaces#^thm-riesz|теорема 2₄ (Рісс)]] · [[#^def-total|повна похідна]]

^def-gradient

У **узагальненому** (псевдо)евклідовому просторі з формулою (III, 1; 25) маємо $df=\sum\varepsilon_iY_idx_i$ (III, 3; 24), і координати градієнта — $\varepsilon_i\frac{\partial f}{\partial x_i}$. У спецрелятивності: $\bigl(\frac{\partial f}{\partial x_1},\frac{\partial f}{\partial x_2},\frac{\partial f}{\partial x_3},-\frac{\partial f}{\partial x_0}=-\frac1c\frac{\partial f}{\partial t}\bigr)$. Тест: `test_gradient_minkowski`. Lean: `Atlas.An0303.gradient_directional`.

> [!gap] Градієнт залежить від скалярного добутку, похідна — ні
> $f'(x)$ визначене лише топологією, а $\operatorname{grad}f(x)=G^{-1}df^{\mathsf T}$ — ще й вибором $(\cdot|\cdot)$. Через це «напрям найшвидшого спуску» не інваріантний: у неортонормованих координатах частинні похідні — це координати форми $df$, а не вектора градієнта. Ілюстрація з передобумовленим спуском — у [[an.03.01 Affine spaces#^thm-riesz|§03.01]]; тест `test_gradient_riesz`.

^gap-gradient-metric

Поле $x\mapsto\overrightarrow{\operatorname{grad}}f(x)$, $\Omega\to\vec E$, — **векторне поле**.

> [!verify] с. 221–222: градієнт
> Звір: (III, 3; 20)–(III, 3; 24), посилання на теорему 2₄ і (III, 1; 25); вираз градієнта в спецрелятивності ($-\frac1c\frac{\partial f}{\partial t}$).

^verify-p221-gradient

### Правила: теореми 8₂–9₂ (с. 222–227) · *Rules*

> [!thm] Теорема 8₂ · с. 222 · *Derivative of constant and affine maps*
> Стала має похідну $0$. Афінне $f:E\to F$ диференційовне всюди, і $f'(a)=\vec f$ — асоційоване лінійне відображення. Похідна функція $x\mapsto\vec f$ стала (узагальнення $(\alpha x+\beta)'=\alpha$).
>
> *Спирається на:* [[an.03.01 Affine spaces#^def-affine-map|афінне відображення]] · [[#^def-total|повна похідна]]

^thm-affine-deriv

Доведення: $f(a+\vec h)=f(a)+\vec f\vec h$ точно, $\vec\varphi\equiv0$. Lean: `Atlas.An0303.const_deriv`, `Atlas.An0303.affine_deriv`; тест `test_affine_derivative_constant`.

> [!thm] Теорема 8₃ · с. 222 · *Linearity of differentiation*
> $f:\Omega\to F$, $\vec g:\Omega\to\vec F$ диференційовні в $a$ ⇒ $(f+\vec g)'(a)=f'(a)+\vec g'(a)$ (III, 3; 25), $(\lambda\vec g)'(a)=\lambda\vec g'(a)$.
>
> *Спирається на:* [[#^def-total|повна похідна]]

^thm-linearity

Тут $f$ — у точки, $\vec g$ — у вектори: точку можна зсунути на вектор, але дві точки не додаються. Lean: `Atlas.An0303.sum_rule`.

> [!thm] Теорема 8₄ · с. 223 · *Maps into a product*
> $f=(f_1,\dots,f_m):\Omega\subset E\to F_1\times\dots\times F_m$ диференційовне в $a$ ⟺ кожне $f_i$ диференційовне в $a$. Тоді
> $$f'(a)=(f_1'(a),\dots,f_m'(a)),\qquad\vec{df}=(\vec{df_1},\dots,\vec{df_m}).\tag{III, 3; 26}$$
>
> *Спирається на:* [[an.02.06 Product topology#^prop-maps-into-product|відображення в добуток]] · [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms|норми на добутку]]

^thm-product-target

> [!proof]- Доведення
> 1. **⇐.** $\Delta y_i=f_i'(a)\vec{dx}+\vec\alpha_i\|\vec{dx}\|$, $\vec\alpha_i\to0$ (III, 3; 27).
> 2. За означенням добутку афінних просторів $\Delta(y_1,\dots,y_m)=(f_1'(a),\dots,f_m'(a))\vec{dx}+(\vec\alpha_1,\dots,\vec\alpha_m)\|\vec{dx}\|$ (III, 3; 28).
> 3. $(\vec\alpha_i)\to0$ у топології добутку — *[[an.02.06 Product topology#^thm-product-convergence|покомпонентна збіжність]]*. Отже, $f$ диференційовне з похідною $(f_i'(a))$, а це лінійне неперервне відображення — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear|теорема 51]]*.
> 4. **⇒** — аналогічно у зворотному порядку: компонента — композиція з неперервною лінійною проєкцією.
>
> Lean: `Atlas.An0303.prod_components`; тест `test_sum_and_components`.

> [!thm] Теорема 9 · с. 224 · *Partial derivative maps*
> $E=E_1\times E_2$. Для фіксованого $a_1$ частинне відображення $x_2\mapsto f(a_1,x_2)$ може мати похідну в $a_2$ — **частинне похідне відображення** $\frac{\partial f}{\partial x_2}(a_1,a_2)\in\mathcal L(\vec E_2;\vec F)$, аналогічно $\frac{\partial f}{\partial x_1}$. Якщо $f$ має повну похідну в $(a_1,a_2)$, то обидва частинні існують і
> $$\frac{df}{dx}(a_1,a_2)(\vec X_1,\vec X_2)=\frac{\partial f}{\partial x_1}(a_1,a_2)\vec X_1+\frac{\partial f}{\partial x_2}(a_1,a_2)\vec X_2.\tag{III, 3; 29}$$
>
> *Спирається на:* [[#^def-total|повна похідна]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear|теорема 51 гл. II]]

^thm-partial-maps

> [!proof]- Доведення
> 1. За теоремою 51 гл. II лінійне неперервне $\frac{df}{dx}(a_1,a_2):\vec E_1\times\vec E_2\to\vec F$ розкладається: $(\vec X_1,\vec X_2)\mapsto L_1\vec X_1+L_2\vec X_2$, $L_i$ неперервні (III, 3; 30) — *$L_1=L(\cdot,0)$, $L_2=L(0,\cdot)$*.
> 2. Приріст $\vec h=(\vec 0,\vec h_2)$: $f(a_1,a_2+\vec h_2)-f(a_1,a_2)=L_2\vec h_2+\vec\varphi(\vec0,\vec h_2)\|\vec h_2\|$ (III, 3; 31), і $\vec\varphi(\vec 0,\vec h_2)\to0$ — *звуження (III, 3; 13)*.
> 3. Це означає, що $L_2$ — похідна частинного відображення, тобто $\frac{\partial f}{\partial x_2}$. Так само $L_1$.
>
> Lean: `Atlas.An0303.partial_right`, `Atlas.An0303.partial_sum`; тест `test_theorem9_partial_derivative_maps`.

Обернене хибне ([[#^counterex-directional|(III, 3; 9)]]). Шварц обіцяє теорему 15: **неперервні** частинні ⇒ повна похідна, і вона неперервна. Для $n$ множників: $\vec{df}=f'(x)\vec{dx}=\sum_{j=1}^n\frac{\partial f}{\partial x_j}(x)\vec{dx_j}$ (III, 3; 32), де $\frac{\partial f}{\partial x_j}(x)\in\mathcal L(\vec E_j;\vec F)$. Для $E_j=\mathbb K$ повертаємось до (III, 3; 18).

> [!thm] Теорема 9₂ · с. 225 · *Derivative of a continuous bilinear map*
> Неперервне білінійне $B:\vec E_1\times\vec E_2\to\vec F$ диференційовне в кожній точці. Його частинні похідні — частинні відображення: $\frac{\partial B}{\partial x_1}(a_1,a_2)=B_{a_2}:\vec X_1\mapsto B(\vec X_1,\vec a_2)$ (III, 3; 33), $\frac{\partial B}{\partial x_2}(a_1,a_2)=B_{a_1}:\vec X_2\mapsto B(\vec a_1,\vec X_2)$ (III, 3; 34). Повна похідна —
> $$B'(a_1,a_2)(\vec X_1,\vec X_2)=B(\vec X_1,\vec a_2)+B(\vec a_1,\vec X_2),\qquad dB=B(\vec{dx_1},\vec x_2)+B(\vec x_1,\vec{dx_2}).\tag{III, 3; 35, 36}$$
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm|норма білінійного]] · [[#^thm-affine-deriv|теорема 8₂]] · [[#^thm-partial-maps|теорема 9]]

^thm-bilinear

> [!proof]- Доведення
> 1. **Частинні.** $\vec X_1\mapsto B(\vec X_1,\vec a_2)$ лінійне неперервне, тож воно саме є своєю похідною — *[[#^thm-affine-deriv|теорема 8₂]]*. Якщо $B$ диференційовне, (III, 3; 35) випливає з (III, 3; 30). Але частинна диференційовність повної не дає — треба довести.
> 2. **Приріст.** $\Delta B=B(a_1+dx_1,a_2+dx_2)-B(a_1,a_2)=B(a_1+dx_1,dx_2)+B(dx_1,a_2)$ (III, 3; 37) — *білінійність*.
> 3. **Залишок.** $\Delta B-B(dx_1,a_2)-B(a_1,dx_2)=B(dx_1,dx_2)$ (III, 3; 38).
> 4. **Оцінка.** $\|B(dx_1,dx_2)\|\le\|B\|\|dx_1\|\|dx_2\|\le\|B\|(\|dx_1\|+\|dx_2\|)^2$ (III, 3; 39) — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded|теорема про обмеженість]]*. Це нескінченно мале вищого порядку, ніж $\|dx_1\|+\|dx_2\|$.
> 5. З нормою $\|\cdot\|_1+\|\cdot\|_2$ на добутку за (III, 3; 13) похідна існує і задається (III, 3; 35).
>
> Lean: `Atlas.An0303.bilinear_deriv`. Тести: `test_bilinear_increment`, `test_bilinear_derivative_matches_numeric`, `test_matrix_product_rule`.

![[an.03.03-bilinear-product.svg]]

Для $n$-лінійного: $dB=B(dx_1,x_2,\dots,x_n)+B(x_1,dx_2,\dots)+\dots+B(x_1,\dots,dx_n)$ (III, 3; 40).

**Зауваження.** Відображення $x\mapsto B'(x)$, $\vec E_1\times\vec E_2\to\mathcal L(\vec E_1\times\vec E_2;\vec F)$, лінійне й неперервне. $\|B'(x)\vec X\|\le\|B(\vec X_1,\vec x_2)\|+\|B(\vec x_1,\vec X_2)\|\le2\|B\|\|x\|\|\vec X\|$ (III, 3; 40₂), тож $\|B'(x)\|\le2\|B\|\|x\|$ (III, 3; 40₃) і $\|B'\|\le2\|B\|$ (III, 3; 40₄). Примітка редактора: з нормами $\|x\|=\|x_1\|+\|x_2\|$, $\|\vec X\|=\|\vec X_1\|+\|\vec X_2\|$ двійка зникає. Тест: `test_bilinear_derivative_norm`.

> [!verify] с. 222–227: теореми 8₂–9₂
> Звір: формулювання 8₂ ($f'(a)=\vec f$), 8₃ ((III, 3; 25), $f$ у $F$, $\vec g$ у $\vec F$), 8₄ ((III, 3; 26)–(III, 3; 28)); означення частинного похідного відображення і виноску про теорему 15; теорему 9 і (III, 3; 29)–(III, 3; 32); теорему 9₂, (III, 3; 33)–(III, 3; 40₄) і примітку редактора про коефіцієнт 2.

^verify-p222-rules

### $C^1$ і простори диференційовних функцій (с. 227–230) · *$C^1$ maps, spaces of differentiable functions*

> [!def] Диференційовна, неперервно диференційовна · с. 227 · *Differentiable, $C^1$*
> $f$ **диференційовна в $\Omega$**, якщо $f'(x)$ існує в кожній точці. Тоді $f':x\mapsto f'(x)$ — **похідна функція**, відображення $\Omega\to\mathcal L(\vec E;\vec F)$. $f$ **неперервно диференційовна** (клас $C^1$), якщо $f'$ неперервне (у нормі операторів).
>
> *Спирається на:* [[#^def-total|повна похідна]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space|простір $\mathcal L(E;F)$]]

^def-c1

> [!thm] Теорема 10 · с. 227 · *$C^1$ via the evaluation map*
> Якщо $f$ класу $C^1$, то $(x,\vec X)\mapsto f'(x)\vec X$ з $\Omega\times\vec E$ у $\vec F$ неперервне. Навпаки, якщо це відображення неперервне і $E$ скінченновимірний, то $f$ класу $C^1$.
>
> *Спирається на:* [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54 (обчислення неперервне)]] · [[an.02.06 Product topology#^thm-product-convergence|теорема 17]]

^thm-c1

> [!proof]- Доведення
> 1. **⇒.** $x_n\to x$, $\vec X_n\to\vec X$. $f'$ неперервне ⇒ $f'(x_n)\to f'(x)$ у $\mathcal L$; за теоремою 17 гл. II $(f'(x_n),\vec X_n)\to(f'(x),\vec X)$ у $\mathcal L\times\vec E$.
> 2. Канонічне $(u,\vec X)\mapsto u\vec X$ неперервне — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]*. Отже, $f'(x_n)\vec X_n\to f'(x)\vec X$.
> 3. **⇐** (лише набросок у книзі). Неперервність за $(x,\vec X)$ дає неперервність кожної частинної $x\mapsto f'(x)\vec e_j$. А теорема 15 (неперервні частинні ⇒ $C^1$) закінчить справу. Шварц підкреслює, що теореми до 15 на теорему 10 не спираються — циклу немає.

> [!gap] Чому для ⇐ потрібна скінченна вимірність
> У нескінченновимірному $\vec E$ неперервність $x\mapsto f'(x)\vec X$ для кожного $\vec X$ окремо — це неперервність $f'$ у *сильній операторній* топології, а не в нормі $\mathcal L$. Ці топології різні: проєктори $P_n$ на $n$-ту координату в $\ell^2$ задовольняють $P_n\vec X\to0$ для кожного $\vec X$, але $\|P_n\|=1$. Тому означення $C^1$ вимагає неперервності $f'$ саме в нормі операторів, а скінченна вимірність у теоремі 10 потрібна, щоб звести все до скінченного набору частинних похідних.

^gap-c1-infinite

**Приклади $C^1$.** Афінні (похідна стала, 8₂). Неперервні білінійні (похідна — неперервна лінійна функція, зауваження після 9₂). Відображення в добуток — ⟺ компоненти $C^1$ (8₄). Багато інших дасть теорема 15.

> [!def] Простори $(F^\Omega)_{b;1}$, $(F^\Omega)_{cb;1}$ · с. 229 · *Spaces of bounded differentiable functions*
> Для афінних нормованих $E,F$ і відкритої $\Omega\subset E$: $(F^\Omega)_{b;1}$ (відповідно $(F^\Omega)_{cb;1}$) — диференційовні ($C^1$) функції, обмежені разом із похідною. Це афінний простір з векторним $(\vec F^\Omega)_{b;1}$, з нормою
> $$|||\vec f|||_1=\max_{x\in\Omega}\bigl(\|\vec f(x)\|,\|\vec f'(x)\|\bigr)=\max\bigl(|||\vec f|||,|||\vec f'|||\bigr).\tag{III, 3; 41}$$
> Збіжність у ньому — рівномірна збіжність $f_n\to f$ **і** $f_n'\to f'$. Шварц обіцяє повноту (теорема 113 гл. IV), якщо $F$ повний.
>
> *Спирається на:* [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-sup-norm|sup-норма]] · [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete|теорема 64]]

^def-c1-space

![[an.03.03-c1-norm.svg]]

> [!thm] Теорема 10₂ · с. 230 · *Differentiation is continuous in $|||\cdot|||_1$*
> $f\mapsto f'$ — лінійне неперервне відображення з нормою $\le1$ з $(F^\Omega)_{b;1}$ (відп. $(F^\Omega)_{cb;1}$) у $((\mathcal L(\vec E;\vec F))^\Omega)_b$ (відп. $(\dots)_{cb}$).
>
> *Спирається на:* [[#^def-c1-space|норма $|||\cdot|||_1$]]

^thm-diff-continuous

Доведення очевидне: $|||f'|||\le|||f|||_1$. Суть у тому, що в $\sup$-нормі диференціювання **розривне**: $\sin(n^2x)/n\to0$, а похідні — ні. Тому для диференціювання потрібна сильніша норма — перший приклад того, що в PDE називають шкалою просторів Соболєва/Гельдера. Тест: `test_c1_norm_stronger`.

> [!verify] с. 227–230: $C^1$, теореми 10 і 10₂, простори $(F^\Omega)_{b;1}$
> Звір: формулювання теореми 10 (обидва напрями, «если $E$ конечномерно»); посилання на теореми 17, 54 гл. II; означення $(F^\Omega)_{b;1}$, $(F^\Omega)_{cb;1}$, виноску про індекс 1 (с. 267); (III, 3; 41); формулювання теореми 10₂ і виноску про незамкнений $[a,b]$.

^verify-p227-c1

## Приклади й контрприклади

| Що маємо | Чого не випливає | Контрприклад |
|---|---|---|
| частинні похідні в точці | неперервність | [[#^counterex-corner|$xy/(x^2+y^2)$]] |
| похідні вздовж **усіх** векторів | неперервність, лінійність за $\vec X$ | [[#^counterex-directional|(III, 3; 9)]] |
| $\mathbb R$-похідна $\mathbb C\to\mathbb C$ | $\mathbb C$-похідна | $z\mapsto\bar z$ |
| $f_n\to f$ рівномірно, $f_n$ гладкі | $f_n'\to f'$ | $\sin(n^2x)/n$ |
| контингенція — конус | підпростір (диференційовність) | $\lvert x\rvert$, $y^2=x^3$ |
| частинна диференційовність білінійного | повна (довести окремо) | (у 9₂ виконано через (III, 3; 39)) |

## Застосування

### ML/DL: автодиференціювання

> [!ml] JVP, VJP і похідна як лінійне відображення
> Автодиференціювання обчислює не матрицю Якобі, а **дію** $f'(a)$: forward-mode — $\vec X\mapsto f'(a)\vec X$ (JVP, похідна вздовж вектора за теоремою 8), reverse-mode — $\vec\xi\mapsto\vec\xi\circ f'(a)$ (VJP, дія спряженого). Для $f:\mathbb R^n\to\mathbb R$ (функція втрат) VJP дає $df$ за один прохід, а вектор $\operatorname{grad}$ з нього робить ототожнення Рісса (III, 3; 20). Правило (III, 3; 36) — це правило добутку для кожного вузла з двома входами: matmul, attention $QK^{\mathsf T}$, поелементний добуток у gating. Контрприклад (III, 3; 9) пояснює, чому перевірка градієнта скінченними різницями «вздовж кількох напрямів» не гарантує диференційовності.

> [!ml] Якобіан у нормалізаційних потоках
> Формула заміни змінних $p_X(x)=p_Z(f(x))\,|\det f'(x)|$ використовує якобіан **без базису** (с. 217). Архітектури потоків (RealNVP, Glow) будують $f$ так, щоб $f'(x)$ було трикутним і $\det$ рахувався за $O(n)$. Див. коупінг-шари в `core/flows.py`.

### Scientific ML

> [!ml] Нормальна похідна в PINN і крайові умови
> Умова Неймана $\partial u/\partial\nu=g$ на межі — похідна вздовж **одиничної** нормалі (с. 210), тож вона залежить від метрики. У PINN її обчислюють як JVP мережі $u_\theta$ вздовж $\nu(x)$. Простір $(F^\Omega)_{b;1}$ з нормою $|||\cdot|||_1$ — найпростіша модель норм Соболєва $H^1$/$W^{1,\infty}$, у яких формулюють втрати й оцінки похибок для PDE: контролюється і значення, і похідна.

### Ймовірність і статистика

> [!ml] Дельта-метод і лінеаризація невизначеності
> Якщо $X\approx\mathcal N(a,\Sigma)$ мала, то $f(X)\approx f(a)+f'(a)(X-a)$ (III, 3; 13) і $f(X)\approx\mathcal N(f(a),J\Sigma J^{\mathsf T})$, $J$ — матриця Якобі. На цьому тримаються асимптотичні довірчі інтервали, розширений фільтр Калмана (EKF), лапласівська апроксимація. Член $\varphi(h)\|h\|$ показує, де це ламається: при великій дисперсії «банан» не вміщується в еліпс.

![[an.03.03-delta-method.svg]]

### Фізика і геометрія

Швидкість і прискорення — похідні вектори (III, 3; 1) руху в афінному просторі: вони не залежать від вибору початку координат. Градієнт у Мінковському (III, 3; 24) має знак мінус при часовій компоненті — звідси ковариантні й контраваріантні компоненти: $df$ — коваріантний об'єкт (1-форма), $\operatorname{grad}f$ — контраваріантний (вектор). Дотичний простір як контингенція (теорема 8A) — означення, яке працює і для множин з кутами (опукла оптимізація: умова оптимальності — $\langle\nabla f,v\rangle\ge0$ для всіх $v$ з дотичного конуса допустимої множини).

### Комплексний аналіз

Умови Коші — Рімана (зауваження 1°) — критерій того, що $\mathbb R$-похідна $\mathbb C$-лінійна. Голоморфні відображення конформні: малі кола переходять у кола. На цьому стоять конформні відображення в аеродинаміці (профіль Жуковського) і комплекснозначні нейромережі.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| похідний вектор | derivative vector | производный вектор | vecteur dérivé |
| похідна вздовж вектора | directional derivative | производная вдоль вектора | dérivée suivant un vecteur |
| похідна за напрямом | derivative in a direction | производная по направлению | dérivée dans une direction |
| частинна похідна | partial derivative | частная производная | dérivée partielle |
| матриця Якобі, якобіан | Jacobian matrix, Jacobian | матрица Якоби, якобиан | matrice jacobienne, jacobien |
| повна похідна, похідне відображення | total (Fréchet) derivative | полная производная, производное отображение | dérivée (totale), application dérivée |
| диференціал | differential | дифференциал | différentielle |
| контингенція (дотичний конус) | contingent (tangent) cone | контингенция | contingent |
| дотичний лінійний многовид | tangent linear manifold | линейное касательное многообразие | variété linéaire tangente |
| градієнт | gradient | градиент | gradient |
| частинне похідне відображення | partial derivative map | частное производное отображение | application dérivée partielle |
| неперервно диференційовна | continuously differentiable | непрерывно дифференцируемая | continûment différentiable |

> [!verify] Терміни
> Російські — зі скану: «производный вектор», «производная вдоль вектора», «по направлению», «матрица Якоби», «полная производная, или производное отображение», «дифференциал», «векторной контингенцией», «линейное касательное многообразие», «частное производное отображение». Французьке *contingent* — термін Буліґана (1932); у Шварца в оригіналі — *contingent*?

^verify-terms-derivative

## Код і тести

- Математика: `src/mathkit/core/derivatives.py`:
  - контрприклади: `schwartz_example`, `schwartz_directional_at_origin`, `corner_example`;
  - числові похідні: `directional`, `one_sided_directional`, `jacobian`, `remainder`, `worst_remainder`;
  - `gradient` (з метрикою), `tangent_plane`;
  - білінійні: `bilinear`, `bilinear_derivative`, `bilinear_increment_error`;
  - інше: `c1_norm`, `real_jacobian_of_complex`, `is_complex_linear`, `contingent_directions`.
- Тести: `tests/theorems/test_an_03_03_derivative.py` — 27 тестів.
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_derivative.py` — 8 статичних і анімація масштабування.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/Derivative.lean`
> - теорема 8: `Atlas.An0303.deriv_unique`, `Atlas.An0303.continuous_of_fderiv`, `Atlas.An0303.directional_eq`, `Atlas.An0303.directional_smul`;
> - теореми 8₂–8₄: `Atlas.An0303.const_deriv`, `Atlas.An0303.affine_deriv`, `Atlas.An0303.sum_rule`, `Atlas.An0303.prod_components`;
> - теорема 9: `Atlas.An0303.partial_right`, `Atlas.An0303.partial_sum`; теорема 9₂: `Atlas.An0303.bilinear_deriv`;
> - градієнт: `Atlas.An0303.gradient_directional`; зауваження 1°: `Atlas.An0303.complex_to_real`;
> - контрприклад: `Atlas.An0303.corner_not_continuous`.
>
> У mathlib `HasFDerivAt f L a` — рівно (III, 3; 13) з `L : E →L[𝕜] F`, а `HasLineDerivAt` — (III, 3; 4). Афінні простори Шварца mathlib формалізує через `NormedAddTorsor`; ми, як і більшість mathlib, працюємо з векторними просторами.

## Вправи

**1.** Обчисліть повну похідну $f(X)=X^2$ на алгебрі матриць $n\times n$ і поясніть, чому $f'(A)H\ne2AH$.

> [!solution]-
> $X^2=\mu(X,X)$, де $\mu$ — множення, неперервне білінійне. За [[#^thm-bilinear|9₂]] і правилом складеної функції (або прямо: $(A+H)^2-A^2=AH+HA+H^2$, $\|H^2\|\le\|H\|^2$) маємо $f'(A)H=AH+HA$. Це $2AH$ лише тоді, коли $A$ і $H$ комутують. У некомутативній алгебрі «$2x$» хибне.

**2.** Знайдіть похідну $f(x)=\|x\|^2=(x|x)$ в евклідовому просторі та її градієнт.

> [!solution]-
> $(\cdot|\cdot)$ білінійна неперервна ⇒ $f'(a)\vec h=(\vec h|a)+(a|\vec h)=2(a|\vec h)$ — *(III, 3; 35)*. За (III, 3; 20) $\operatorname{grad}f(a)=2a$. Для $\|x\|$ (без квадрата) при $a\ne0$: $\operatorname{grad}=a/\|a\|$; у нулі похідної немає — це $|x|$ у кожному напрямку.

**3.** Доведіть, що $\det:M_n(\mathbb R)\to\mathbb R$ має в $I$ похідну $H\mapsto\operatorname{tr}H$.

> [!solution]-
> $\det(I+H)=\prod_i(1+h_{ii})+(\text{доданки з добутком}\ge2\text{ позадіагональних }h)=1+\operatorname{tr}H+O(\|H\|^2)$ — *розклад визначника за перестановками: кожна неідентична перестановка містить $\ge2$ позадіагональні множники*. Отже, $\vec\varphi(H)=O(\|H\|)\to0$ і $\det'(I)=\operatorname{tr}$. Звідси для оборотної $A$: $\det'(A)H=\det A\cdot\operatorname{tr}(A^{-1}H)$ — формула Якобі, основа $\log|\det|$ у потоках.

**4.** Покажіть, що $f(x,y)=\sqrt{|xy|}$ має в нулі обидві частинні похідні, але не диференційовна там.

> [!solution]-
> На осях $f\equiv0$ ⇒ $\partial_xf(0)=\partial_yf(0)=0$. Якщо $f'(0)$ існує, то $f'(0)=0$ (теорема 8). Але $f(t,t)=|t|$, $\varphi(t,t)=|t|/(\sqrt2|t|)=1/\sqrt2\not\to0$. Функція неперервна — цей приклад тонший за [[#^counterex-corner|$xy/(x^2+y^2)$]].

**5.** Нехай $f:\mathbb R^2\to\mathbb R$ має похідну в $a$ і $f'(a)\ne0$. Доведіть, що $\operatorname{grad}f(a)$ — напрям найшвидшого зростання серед одиничних векторів.

> [!solution]-
> $D_{\vec X}f(a)=(\operatorname{grad}f(a)|\vec X)\le\|\operatorname{grad}f(a)\|\|\vec X\|$ — *[[an.03.01 Affine spaces#^thm-cauchy-schwarz|Коші — Буняковський]]*, з рівністю ⟺ $\vec X$ — додатне кратне градієнта. Для $\|\vec X\|=1$ максимум — $\vec X=\operatorname{grad}/\|\operatorname{grad}\|$. Залежить від скалярного добутку ([[#^gap-gradient-metric|прогалина]]).

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Дотична площина до сідла

Знайдіть дотичну площину до поверхні $z=x^2+3xy$ у точці $(1,2,7)$.

> [!solution]- Розв'язок
> 1. $p=\partial z/\partial x=2x+3y=8$, $q=\partial z/\partial y=3x=3$ у $(1,2)$.
> 2. За (III, 3; 19₆): $z-7=8(x-1)+3(y-2)$, тобто $z=8x+3y-7$.
>
> **Відповідь:** $z=8x+3y-7$. Тест: `test_tangent_plane`.
>
> ![[an.03.03-tangent-plane.svg]]

### Задача 2. Якобіан полярних координат

Обчисліть матрицю Якобі й якобіан $(r,\theta)\mapsto(r\cos\theta,r\sin\theta)$ і площу образу квадрата $[1.75,1.75+\varepsilon]\times[0.59,0.59+\varepsilon]$ з точністю до $o(\varepsilon^2)$.

> [!solution]- Розв'язок
> 1. $J=\begin{psmallmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{psmallmatrix}$, $\det J=r\cos^2\theta+r\sin^2\theta=r$.
> 2. Площа образу $\approx|\det J|\varepsilon^2=1.75\,\varepsilon^2$ — *образ малого квадрата — майже паралелограм на стовпцях $\varepsilon J$*.
>
> **Відповідь:** якобіан $r$; площа $1.75\varepsilon^2+o(\varepsilon^2)$. Тест: `test_jacobian_determinant_area`.
>
> ![[an.03.03-jacobian-grid.svg]]

### Задача 3. Похідна атенційного скору

$s(Q,K)=QK^{\mathsf T}$ для матриць $Q,K\in\mathbb R^{n\times d}$. Знайдіть $ds$ і $\partial s/\partial Q$ як лінійне відображення.

> [!solution]- Розв'язок
> 1. $(Q,K)\mapsto QK^{\mathsf T}$ — неперервне білінійне (добуток матриць і транспонування).
> 2. За (III, 3; 36): $ds=dQ\,K^{\mathsf T}+Q\,dK^{\mathsf T}$.
> 3. $\frac{\partial s}{\partial Q}(Q,K):H\mapsto HK^{\mathsf T}$ — частинне відображення (III, 3; 33); аналогічно $\frac{\partial s}{\partial K}:H\mapsto QH^{\mathsf T}$.
>
> **Відповідь:** $ds=dQ\,K^{\mathsf T}+Q\,dK^{\mathsf T}$. Тест: `test_matrix_product_rule` (та сама теорема для $AB$).
>
> ![[an.03.03-bilinear-product.svg]]

### Задача 4. Наскільки помиляється дельта-метод

$X=(r,\theta)\sim\mathcal N\bigl((2,\pi/3),\operatorname{diag}(0.12^2,\sigma^2)\bigr)$, $f$ — полярне відображення. Порівняйте $f(\mathbb E X)$ з $\mathbb E f(X)$ для $\sigma=0.45$.

> [!solution]- Розв'язок
> 1. $\mathbb E[r\cos\theta]=\mathbb E r\cdot\mathbb E\cos\theta=2\cdot\cos(\pi/3)e^{-\sigma^2/2}$ — *незалежність і $\mathbb E\cos(\theta)=\cos\mu\,e^{-\sigma^2/2}$ для гауссової $\theta$*. Так само для $\sin$.
> 2. Отже, $\mathbb E f(X)=e^{-\sigma^2/2}f(\mathbb EX)$: точка зсувається до початку в $e^{-0.10125}\approx0.904$ раза, тобто на $\approx0.19$ при $\|f(\mathbb EX)\|=2$.
> 3. Лінеаризація (дельта-метод) дає $\mathbb E f(X)\approx f(\mathbb EX)$ — помилка другого порядку за $\sigma$, як і має бути для $\varphi(h)\|h\|=O(\|h\|^2)$.
>
> **Відповідь:** $\mathbb Ef(X)\approx0.904\,f(\mathbb EX)$, зсув $\approx0.19$ (червоний хрестик на рисунку).
>
> ![[an.03.03-delta-method.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p208-directional|напрямлені похідні]], [[#^verify-p213-total|повна похідна]], [[#^verify-p218-contingent|контингенція]], [[#^verify-p221-gradient|градієнт]], [[#^verify-p222-rules|правила]], [[#^verify-p227-c1|$C^1$]], [[#^verify-terms-derivative|терміни]].
- [ ] [[#^gap-no-total|Пряма перевірка відсутності похідної в (III, 3; 9)]] — наш аргумент.
- [ ] [[#^gap-c1-infinite|Чому в теоремі 10 «⇐» потрібна скінченна вимірність]] — наше пояснення.
- [ ] Вправа 3 ($\det'(I)=\operatorname{tr}$) — аргумент про перестановки.

## Відкриті питання

- #q Теорема 10 «⇐» у нескінченній вимірності: побудувати явну $f$ на $\ell^2$, у якої $x\mapsto f'(x)\vec X$ неперервне для кожного $\vec X$, але $f\notin C^1$.
- #q Контингенція Шварца — це конус Буліґана. Для опуклих множин він збігається з замиканням конуса допустимих напрямів — варто зв'язати з умовами оптимальності в §10 (умовні екстремуми).
