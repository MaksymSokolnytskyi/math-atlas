---
type: section
node: al.05.06
src: "vinberg с. 230–234"
created: 2026-12-17
tags: [section]
---

# §05.06 Ермітові простори

*Hermitian spaces* · 5. Векторні простори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.05.05 Euclidean space|§05.05]]

Джерело: Вінберг, «Курс алгебры», с. 230–233. Сторінки: `uv run mathkit section al.05.06 --render`. Формули звірено з рендером сторінок. Параграф короткий: Вінберг переносить §§4–5 на комплексний випадок і зупиняється лише там, де є суттєва різниця.

> [!en] In a nutshell
> Over $\mathbb C$ no symmetric bilinear form is positive definite ($q(ix)=-q(x)$), so lengths need **sesquilinear** functions: antilinear in the first argument, linear in the second (Vinberg's and mathlib's convention; Schwartz uses the opposite one).
> - Matrix: $\alpha(x,y)=\sum a_{ij}\bar x_iy_j=x^*Ay$; change of basis $A'=C^*AC$ with $C^*=\bar C^\top$.
> - **Hermitian** functions ($\alpha(y,x)=\overline{\alpha(x,y)}$) ⇔ $A^*=A$; $q(x)=\alpha(x,x)$ is real and determines $\alpha$ (polarization). Normal form $|x_1|^2+\dots+|x_k|^2-|x_{k+1}|^2-\dots-|x_{k+l}|^2$, law of inertia, Jacobi's method and Sylvester's criterion — all as in the real case, because $\det A^*=\overline{\det A}$ makes Hermitian determinants real.
> - A **Hermitian space** is a complex space with a positive definite Hermitian function. Examples: $\mathbb C^n$ with $\sum\bar x_iy_i$; continuous functions with $\int\bar fg$. Cauchy–Bunyakovsky and the triangle inequality hold.
> - Transition matrices between orthonormal bases are **unitary**: $C^*=C^{-1}$, $|\det C|=1$.
> - $V=U\oplus U^\perp$ and $\operatorname{pr}_Ux=\sum\frac{(e_i,x)}{(e_i,e_i)}e_i$ — mind the order of arguments; Theorems 5.2–5.3 carry over.

## Навіщо цей розділ

Комплексні простори з'являються скрізь, де є коливання й хвилі. Фур'є-аналіз розкладає за $e^{2\pi ikx}$, квантова механіка описує стан вектором у $\mathbb C^n$ або $L^2$, спектральна теорія шукає власні значення в $\mathbb C$. Щоб говорити там про довжини, кути й проєкції, евклідова конструкція §05.05 не годиться дослівно. Симетрична білінійна функція на $\mathbb C^n$ ніколи не буває додатно визначеною: $q(ix)=i^2q(x)=-q(x)$. Вихід — спрягати один з аргументів.

Вінберг робить це коротко, бо теорія майже дослівно повторює §§05.04–05.05. Ця нотатка зосереджена на відмінностях. Їх три. Транспонування стає ермітовим спряженням $C^*$. Порядок аргументів у формулах тепер важливий. Ортогональні матриці замінюються унітарними, а $\det C=\pm1$ — умовою $|\det C|=1$.

Що варто винести:
1. Півторалінійність: $\alpha(\lambda x,y)=\bar\lambda\alpha(x,y)$, $\alpha(x,\lambda y)=\lambda\alpha(x,y)$; матриця змінюється як $C^*AC$.
2. Ермітовість ⇔ $A^*=A$; тоді $q$ дійсна і визначає $\alpha$.
3. Закон інерції, Якобі, Сильвестр переносяться дослівно.
4. Унітарні матриці: $C^*C=E$ ⇔ $CC^*=E$, $|\det C|=1$.
5. $\operatorname{pr}_Ux=\sum(e_i,x)/(e_i,e_i)\,e_i$ — спершу базисний вектор, потім $x$.
6. Ермітів $\mathbb C^n$ — це евклідів $\mathbb R^{2n}$ ($\operatorname{Re}(x,y)$) плюс кососиметрична форма $\operatorname{Im}(x,y)$.

## Розбір

### Півторалінійні функції (с. 230–231)

![[al.05.06-why-sesquilinear.svg]]

> [!def] Означення 1 · с. 230 · *Sesquilinear function*
> Нехай $V$ — комплексний векторний простір. Функція $\alpha:V\times V\to\mathbb C$ називається **півторалінійною**, якщо вона лінійна за другим аргументом і антилінійна за першим:
> $$\alpha(x_1+x_2,y)=\alpha(x_1,y)+\alpha(x_2,y),\qquad\alpha(\lambda x,y)=\bar\lambda\,\alpha(x,y).$$
>
> *Спирається на:* [[al.05.04 Bilinear and quadratic functions#^def-bilinear|білінійна функція]]

^def-sesq

**Зауваження 1** Вінберга: іноді вимагають навпаки — лінійності за першим аргументом і антилінійності за другим. Саме так робить Шварц ([[an.03.01 Affine spaces#^def-hermitian|§03.01]]). Конвенція Вінберга збігається з фізичною (бра-кет $\langle\psi|\varphi\rangle$) і з mathlib. Вінберг сам називає термін «не дуже вдалим, але кращого не придумали». «Півтора» означає лінійність за одним аргументом плюс «половинну» лінійність за другим.

> [!prop] Матриця і заміна базису · с. 230–231 · *Matrix of a sesquilinear function*
> У базисі $\{e_1,\dots,e_n\}$ з $a_{ij}=\alpha(e_i,e_j)$:
> $$\alpha(x,y)=\sum_{i,j}a_{ij}\bar x_iy_j=x^*Ay.\qquad(33)$$
> При переході до базису $(e_1',\dots,e_n')=(e_1,\dots,e_n)C$
> $$A'=C^*AC,\qquad C^*=\bar C^\top.\qquad(34)$$
> $\alpha$ **невироджена**, якщо $\operatorname{Ker}\alpha=\{y\in V:\alpha(x,y)=0\ \forall x\in V\}=0$; це рівносильно $\det A\ne0$.
>
> *Спирається на:* [[#^def-sesq|означення 1]] · [[al.05.04 Bilinear and quadratic functions#^prop-matrix|матриця білінійної функції]]

^prop-matrix

> [!proof]- Чому (33) і (34)
> 1. **(33):** $\alpha(\sum x_ie_i,\sum y_je_j)=\sum_{i,j}\bar x_iy_j\alpha(e_i,e_j)$ — *антилінійність за першим, лінійність за другим аргументом*.
> 2. **(34):** координати в новому базисі зв'язані з старими як $x=Cx'$, тож $\alpha=(Cx')^*A(Cy')=x'^*(C^*AC)y'$ — *$(Cx')^*=x'^*C^*$*.
> 3. **Ядро:** $y\in\operatorname{Ker}\alpha$ ⇔ $e_i^*Ay=0$ для всіх $i$ ⇔ $Ay=0$. ∎ Тест `test_34_change_of_basis`.

^proof-matrix

Контрприклад до «наївної» формули $C^\top AC$: для $C=iE$ маємо $C^*AC=(-i)(i)A=A$, а $C^\top AC=i^2A=-A$. Заміна базису множенням на $i$ не може змінити знак форми — правильна саме (34) (тест `test_transpose_instead_of_star_is_wrong`).

> [!def] Ермітові й косоермітові функції · с. 231 · *Hermitian, skew-Hermitian*
> $\alpha$ **ермітова** (**косоермітова**), якщо $\alpha(y,x)=\overline{\alpha(x,y)}$ (відповідно $=-\overline{\alpha(x,y)}$). Це рівносильно $A^*=A$ ($A^*=-A$) — **ермітові** (**косоермітові**) матриці. Діагональ ермітової матриці дійсна, косоермітової — чисто уявна. Множення на $i$ переводить ермітові функції в косоермітові і навпаки.
>
> *Спирається на:* [[#^prop-matrix|(33)]]

^def-hermitian

**Ермітова квадратична функція** $q(x)=\alpha(x,x)$ набуває лише дійсних значень: $q(x)=\overline{q(x)}$ за ермітовістю. Тотожності
$$q(x+y)=q(x)+q(y)+\alpha(x,y)+\alpha(y,x),\qquad q(x+iy)=q(x)+q(y)+i\alpha(x,y)-i\alpha(y,x)$$
дозволяють відновити $\alpha$ за $q$. Для ермітової $\alpha$ це дає $\operatorname{Re}\alpha(x,y)=\frac12(q(x+y)-q(x)-q(y))$ і $\operatorname{Im}\alpha(x,y)=-\frac12(q(x+iy)-q(x)-q(y))$. Зокрема, $q\equiv0$ ⇒ $\alpha\equiv0$. У дійсному випадку поляризація відновлює лише симетричну частину; тут — усю функцію, бо друга тотожність «бачить» уявну частину.

> [!thm] Поляризація · с. 231 · *Polarization identity*
> Ермітова півторалінійна функція однозначно визначається своєю квадратичною функцією.
>
> *Спирається на:* [[#^def-hermitian|ермітовість]]

^thm-polarization

> [!proof]- Доведення
> 1. **Перша тотожність:** $q(x+y)=\alpha(x,x)+\alpha(x,y)+\alpha(y,x)+\alpha(y,y)$ — *адитивність за обома аргументами*; за ермітовістю $\alpha(x,y)+\alpha(y,x)=2\operatorname{Re}\alpha(x,y)$.
> 2. **Друга:** $\alpha(x,iy)=i\alpha(x,y)$, $\alpha(iy,x)=\bar i\alpha(y,x)=-i\alpha(y,x)$ — *лінійність за другим, антилінійність за першим*; сума $i(\alpha(x,y)-\overline{\alpha(x,y)})=-2\operatorname{Im}\alpha(x,y)$.
> 3. **Висновок:** обидві частини $\alpha(x,y)$ виражені через $q$. ∎ Тест `test_polarization`.

^proof-polarization

Умова ермітовості суттєва. Для $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ значення $q(v)=v^*Av$ чисто уявні, тож $\operatorname{Re}q\equiv0$, хоча $\alpha(e_1,e_2)=1$ (тест `test_polarization_needs_hermitian`).

### Нормальний вигляд, закон інерції, Якобі і Сильвестр (с. 231–232)

Ортогональність і ортогональне доповнення відносно ермітової $\alpha$ означаються так само, як для симетричних білінійних функцій. Має місце аналог [[al.05.04 Bilinear and quadratic functions#^prop-2|пропозиції 2 §05.04]], і з ним доводиться:

> [!thm] Нормальний вигляд і закон інерції · с. 231–232 · *Normal form; Sylvester's law of inertia*
> Кожна ермітова півторалінійна функція і відповідна ермітова квадратична функція в деякому базисі мають **нормальний вигляд**
> $$\alpha(x,y)=\bar x_1y_1+\dots+\bar x_ky_k-\bar x_{k+1}y_{k+1}-\dots-\bar x_{k+l}y_{k+l},\quad q(x)=|x_1|^2+\dots+|x_k|^2-|x_{k+1}|^2-\dots-|x_{k+l}|^2.\qquad(35)$$
> $q$ **додатно визначена** ($q(x)>0$ при $x\ne0$) ⇔ $k=n$, $l=0$. **Закон інерції:** числа $k$ і $l$ визначені однозначно — це **додатний** і **від'ємний індекси інерції**.
>
> *Спирається на:* [[al.05.04 Bilinear and quadratic functions#^thm-1|теорема 1 §05.04 (ортогональний базис)]] · [[al.05.04 Bilinear and quadratic functions#^thm-3|закон інерції §05.04]]

^thm-normal-form

> [!proof]- Що змінюється порівняно з §05.04
> 1. **Ортогональний базис:** якщо $q\not\equiv0$, є $e_1$ з $q(e_1)\ne0$ — *поляризація: інакше $\alpha\equiv0$*. Тоді $V=\langle e_1\rangle\oplus\langle e_1\rangle^\perp$ — *аналог пропозиції 2: $\alpha|_{\langle e_1\rangle}$ невироджена*; індукція за розмірністю дає ортогональний базис.
> 2. **Нормування:** $q(e_i)$ дійсні — *ермітовість*; $q(\lambda e_i)=|\lambda|^2q(e_i)$, тож заміною $e_i\mapsto e_i/\sqrt{|q(e_i)|}$ коефіцієнти стають $\pm1$ або $0$, а **знак змінити неможливо** — множник $|\lambda|^2$ додатний.
> 3. **Інерція:** $k$ — найбільша розмірність підпростору, на якому $q>0$ — *доведення теореми 3 §05.04 без змін*. ∎ Тести `test_35_normal_form`, `test_law_of_inertia`.

^proof-normal-form

Пункт 2 пояснює, чому в комплексному випадку інерція взагалі існує. Для симетричних білінійних функцій над $\mathbb C$ будь-яка невироджена форма зводиться до $x_1^2+\dots+x_n^2$: множник $\lambda^2$ може бути будь-яким комплексним числом. Для ермітових множник $|\lambda|^2$ завжди додатний, і знак зберігається — як над $\mathbb R$.

> [!thm] Метод Якобі і критерій Сильвестра · с. 232 · *Jacobi's method; Sylvester's criterion*
> Для будь-якої комплексної матриці $\det A^*=\overline{\det A}$, тож визначник ермітової матриці дійсний. Якщо всі кутові мінори $\delta_1,\dots,\delta_n$ матриці ермітової функції ненульові, ортогоналізація базисних векторів дає $q(f_k)=\delta_k/\delta_{k-1}$, і від'ємний індекс інерції дорівнює кількості змін знака в послідовності $1,\delta_1,\dots,\delta_n$. **Критерій Сильвестра:** ермітова $q$ додатно визначена ⇔ всі кутові мінори її матриці додатні.
>
> *Спирається на:* [[al.05.04 Bilinear and quadratic functions#^thm-4|теорема 4 §05.04]] · [[al.02.04 Determinants#^thm-product|властивості визначника]]

^thm-jacobi

> [!proof]- Чому $\det A^*=\overline{\det A}$
> 1. **Спряження:** $\det\bar A=\overline{\det A}$ — *визначник — многочлен з цілими коефіцієнтами від елементів, а спряження — гомоморфізм поля*.
> 2. **Транспонування:** $\det B^\top=\det B$ — *[[al.02.04 Determinants#^thm-product|властивості визначника]]*.
> 3. **Ермітова матриця:** $A^*=A$ ⇒ $\det A=\overline{\det A}\in\mathbb R$; те саме для кутових мінорів (підматриці ермітової — ермітові). ∎ Тест `test_det_star_and_real_det`.

^proof-jacobi

![[al.05.06-jacobi.svg]]

### Ермітові простори (с. 232–233)

> [!def] Ермітів простір · с. 232 · *Hermitian space*
> **Ермітовим простором** називається комплексний векторний простір, у якому фіксовано додатно визначену ермітову півторалінійну функцію — **скалярне множення** $(\,,)$. Приклади: (1) $\mathbb C^n$ з $(x,y)=\bar x_1y_1+\dots+\bar x_ny_n$; (2) неперервні комплекснозначні функції на $[0,1]$ з $(f,g)=\int_0^1\overline{f(x)}g(x)\,dx$. Довжина $|x|=\sqrt{(x,x)}$.
>
> *Спирається на:* [[#^thm-normal-form|додатна визначеність]] · [[al.05.05 Euclidean space#^def-euclidean|евклідів простір]]

^def-hermitian-space

> [!thm] Коші — Буняковський і трикутник · с. 232–233 · *Cauchy–Bunyakovsky, triangle inequality*
> $|(x,y)|\le|x||y|$ і $|x+y|\le|x|+|y|$; у першій нерівності рівність ⇔ $x,y$ пропорційні (з комплексним коефіцієнтом).
>
> *Спирається на:* [[al.05.05 Euclidean space#^prop-1|пропозиція 1 §05.05]] · [[#^thm-jacobi|$\det G>0$ для незалежних]]

^thm-cb

Вінберг пише «докажіть їх». Доведення — вправа 1 нижче. Ідея та сама, що в §05.05: для непропорційних $x,y$ матриця $\begin{pmatrix}(x,x)&(x,y)\\(y,x)&(y,y)\end{pmatrix}$ — матриця обмеження додатно визначеної форми на $\langle x,y\rangle$. Її визначник $|x|^2|y|^2-|(x,y)|^2$ додатний за Сильвестром.

![[al.05.06-realification.svg]]

Корисна для інтуїції річ: ермітів $\mathbb C^n$ — це евклідів $\mathbb R^{2n}$ з додатковою структурою. Справді, $\operatorname{Re}(x,y)$ — звичайний скалярний добуток векторів $(\operatorname{Re}x,\operatorname{Im}x)$ і $(\operatorname{Re}y,\operatorname{Im}y)$, а $|x|$ — евклідова довжина. $\operatorname{Im}(x,y)$ — кососиметрична дійсна форма (симплектична, як у гамільтоновій механіці). Тому в ℂ¹ число $\bar xy$ кодує одночасно косинус кута і орієнтовану площу паралелограма (тест `test_realification`).

> [!def] Ортонормований базис, унітарні матриці · с. 233 · *Orthonormal basis; unitary matrix*
> Базис **ортонормований**, якщо $(e_i,e_j)=\delta_{ij}$. Матриця переходу між ортонормованими базисами задовольняє $C^*=C^{-1}$; такі матриці називаються **унітарними**. Для унітарної $|\det C|=1$: з $C^*C=E$ маємо $\overline{\det C}\det C=1$.
>
> *Спирається на:* [[#^prop-matrix|(34)]] · [[al.05.05 Euclidean space#^def-orthonormal|ортогональні матриці §05.05]]

^def-unitary

Задача 1 Вінберга — записати умову унітарності двома способами. Відповідь: $\sum_k\bar c_{ki}c_{kj}=\delta_{ij}$ (стовпці ортонормовані, $C^*C=E$) і $\sum_kc_{ik}\bar c_{jk}=\delta_{ij}$ (рядки ортонормовані, $CC^*=E$). Рівносильність — бо лівий обернений до квадратної матриці є двостороннім (тест `test_unitary_qr_and_det`). Обернене до $|\det C|=1$ неправильне: $\operatorname{diag}(2i,\frac12)$.

> [!thm] Проєкція · с. 233 · *Orthogonal projection in a Hermitian space*
> Для кожного підпростору $U$ ермітового простору $V=U\oplus U^\perp$. Якщо $\{e_1,\dots,e_k\}$ — ортогональний базис $U$, то
> $$\operatorname{pr}_Ux=\sum_{i=1}^k\frac{(e_i,x)}{(e_i,e_i)}e_i.$$
> Справедливі аналоги теорем 5.2 і 5.3: $\operatorname{pr}_Ux$ — єдиний найближчий до $x$ вектор $U$, і $\rho(x,U)^2=\det G(e_1,\dots,e_k,x)/\det G(e_1,\dots,e_k)$.
>
> *Спирається на:* [[al.05.05 Euclidean space#^thm-projection|розклад (27), формула (29)]] · [[al.05.05 Euclidean space#^thm-2|теорема 2 §05.05]] · [[al.05.05 Euclidean space#^thm-3|теорема 3 §05.05]]

^thm-projection

> [!proof]- Чому саме $(e_i,x)$, а не $(x,e_i)$
> 1. **Кандидат:** $y=\sum\lambda_ie_i$; потрібно $(e_j,x-y)=0$ для всіх $j$ — *означення $U^\perp$*.
> 2. **Лінійність за другим аргументом:** $(e_j,x)-\sum_i\lambda_i(e_j,e_i)=(e_j,x)-\lambda_j(e_j,e_j)$ — *$\lambda_i$ виходять з другого аргументу без спряження*.
> 3. **Розв'язок:** $\lambda_j=(e_j,x)/(e_j,e_j)$. Якби ми взяли $(x,e_j)=\overline{(e_j,x)}$, коефіцієнти були б спряженими, і $x-y$ не був би ортогональним до $U$. ∎ Тести `test_projection_order_matters`, `test_projection_wrong_order_counterexample`.

^proof-projection

Вінберг підкреслює: «зверніть увагу на відмінність цієї формули від формули (29)». Для $x=ie_1$ і $U=\langle e_1\rangle$ правильна формула дає $ie_1=x$, а «евклідова» — $-ie_1$, тобто відбиває $x$ відносно $U$ (рисунок вище). У конвенції Шварца (лінійність за першим аргументом) було б навпаки: $\operatorname{pr}_Ux=\sum(x,e_i)/(e_i,e_i)\,e_i$. Помилки в порядку аргументів — типове джерело багів у коді з комплексними векторами.

Наприкінці Вінберг пояснює, навіщо все це. Математично ермітові простори корисні з тієї ж причини, що й комплексні числа (це видно з наступної глави, про лінійні оператори). Фізично вони необхідні для адекватної квантовомеханічної картини світу.

![[al.05.06-spectra.svg]]

> [!verify] с. 230–233
> Звірте: означення 1 (антилінійність за першим), зауваження 1, (33), (34) з $C^*=\bar C^\top$, означення невиродженості через $\operatorname{Ker}\alpha$; ермітові/косоермітові функції й матриці, діагоналі; дві тотожності для $q(x+y)$, $q(x+iy)$; (35); означення додатної визначеності, закон інерції, $\det A^*=\overline{\det A}$, Якобі, Сильвестр; означення ермітового простору, приклади 1–2 (порядок $\overline{f(x)}g(x)$); Коші — Буняковський, трикутник; ортонормований базис, $C^*=C^{-1}$, задачу 1, $|\det C|=1$; $V=U\oplus U^\perp$, формулу $\operatorname{pr}_U$; аналоги теорем 5.2, 5.3; заключний абзац.

^verify-p230-hermitian

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| (34) | спряження $C^*$ | $C=iE$: $C^\top AC=-A$, а має бути $A$ |
| $q$ дійсна, поляризація | $\alpha$ ермітова | $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$: $q$ чисто уявна, $\operatorname{Re}q\equiv0$, $\alpha\ne0$ |
| додатна визначеність | півторалінійність | симетрична білінійна: $q(1,i)=1+i^2=0$, $q(ix)=-q(x)$ |
| метод Якобі | всі $\delta_k\ne0$ | $\bar x_1y_2+\bar x_2y_1$: $\delta_1=0$, інерція $(1,1)$ (задача 3) |
| Сильвестр | **усі** кутові мінори | $\begin{pmatrix}1&2i\\-2i&1\end{pmatrix}$: $\delta_1=1>0$, $\delta_2=-3$ |
| $|\det C|=1$ | лише необхідна для унітарності | $\operatorname{diag}(2i,\frac12)$ |
| формула проєкції | порядок $(e_i,x)$ | $(x,e_1)e_1=-ie_1$ для $x=ie_1$ |
| рівність у К.—Б. | пропорційність над $\mathbb C$ | $x$ і $(0{,}3-2i)x$ «непропорційні над $\mathbb R$», але рівність виконується |

## Застосування

### Квантова механіка й обчислення

> [!app] Стани, ймовірності, гейти
> Стан квантової системи — одиничний вектор ермітового простору (з точністю до фази), спостережувані — ермітові оператори з дійсними власними значеннями, еволюція — унітарні оператори. Ймовірність переходу $|(\psi,\varphi)|^2\le1$ — Коші — Буняковський. Кубіт: $\mathbb C^2$, стани ↔ точки сфери Блоха, унітарні гейти — повороти сфери (задача 4). Квантові схеми — добутки унітарних матриць, тому $|\det|=1$ і норма зберігаються; вимірювання — ортогональна проєкція на власний підпростір з формулою $\sum(e_i,\psi)e_i$ (бра-кет: $|e_i\rangle\langle e_i|\psi\rangle$).

### Сигнали й Фур'є

> [!app] Ряди Фур'є як проєкції
> $e_k=e^{2\pi ikx}$ — ортонормована система прикладу 2, коефіцієнти Фур'є $\hat f(k)=(e_k,f)=\int\bar e_kf$ (знову: спершу базисний вектор). Частинна сума — ортогональна проєкція, тож це найкраще $L^2$-наближення тригонометричним многочленом (аналог теореми 5.2), а Парсеваль — теорема Піфагора (задача 2). ДПФ/FFT — множення на унітарну (з нормуванням $1/\sqrt n$) матрицю, тому енергія сигналу зберігається.

### ML і Scientific ML

> [!ml] Комплексні мережі, спектральні методи, унітарні RNN
> Комплекснозначні нейромережі (МРТ, радари, аудіо у спектральній області) використовують $\bar xy$ для уваги й нормування. Унітарні RNN (uRNN) і ортогональні ініціалізації тримають $|\det|=1$, щоб градієнти не вибухали і не згасали. Fourier Neural Operator множить коефіцієнти $\hat f(k)$ на навчувані комплексні ваги. Ермітові матриці — коваріації комплексних сигналів і гамільтоніани у варіаційних квантових алгоритмах (VQE): критерій Сильвестра і закон інерції визначають, скільки в них від'ємних енергій.

### CS

> [!app] Порядок аргументів як джерело багів
> У NumPy `np.vdot(a, b)` спрягає перший аргумент (конвенція Вінберга), а `a @ b` — жодного; у PyTorch `torch.vdot` так само. У конвенції Шварца й багатьох математичних текстів спрягається другий. Проєкція з неправильним порядком відбиває вектор замість проєктувати (рисунок вище) — тест `test_projection_wrong_order_counterexample` ловить саме це.

## Термінологія

| uk | en | ru (Вінберг) | fr |
|---|---|---|---|
| півторалінійна функція | sesquilinear form | полуторалинейная функция | forme sesquilinéaire |
| антилінійна | antilinear (conjugate-linear) | антилинейная | antilinéaire (semi-linéaire) |
| ермітова / косоермітова | Hermitian / skew-Hermitian | эрмитова / косоэрмитова | hermitienne / antihermitienne |
| ермітова квадратична функція | Hermitian quadratic form | эрмитова квадратичная функция | forme quadratique hermitienne |
| індекси інерції | indices of inertia (signature) | индексы инерции | indices d'inertie (signature) |
| ермітів простір | Hermitian (unitary, complex inner product) space | эрмитово пространство | espace hermitien |
| скалярне множення | inner product | скалярное умножение | produit scalaire hermitien |
| унітарна матриця | unitary matrix | унитарная матрица | matrice unitaire |
| ермітово спряжена $C^*$ | conjugate transpose $C^*=C^H$ | $C^*=\bar C^\top$ | adjointe, transconjuguée |

> [!verify] Термінологія
> Зі скану: «полуторалинейной», «антилинейна», «матрицей функции», «невырожденной», «эрмитовой (соответственно косоэрмитовой)», «эрмитовыми (соответственно косоэрмитовыми)» матрицами, «эрмитова квадратичная функция», «ортогональность», «ортогональное дополнение», «нормальному виду», «положительно определенной», «закон инерции», «положительным и отрицательным индексами инерции», «Эрмитовым пространством», «скалярным умножением», «ортонормированным», «унитарными».

^verify-terms

## Код і тести

- `src/mathkit/core/hermitian.py` (нове поняття — ермітові форми й простори):
  - (33)–(34): `star`, `sesq`, `form_matrix`, `change_basis`, `kernel_dim`; ермітовість: `is_hermitian`, `is_skew_hermitian`; поляризація: `polarization`; мотивація: `symmetric_q_not_definite`;
  - (35) і інерція: `normal_form`, `inertia`, `leading_minors`, `jacobi_inertia`, `sylvester_pd`, `gram_schmidt_jacobi`;
  - простір: `inner`, `norm`, `is_unitary`, `unitary_rows`, `su2`, `projection`, `projection_wrong_order`, `gram_schmidt`, `realify`, `symplectic_part`;
  - задачі: `fourier_coefficient`, `fourier_distance_sq`, `pauli`, `bloch_vector`, `transition_probability`, `rz`.
- Тести: `tests/theorems/test_al_05_06_hermitian.py` (25; hypothesis — випадкові комплексні матриці й вектори; контрприклади на кожну умову).
- Рисунки: `src/mathkit/figures/algebra/al_05_hermitian.py` (6; сфера Блоха — обертова webp).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch05/Hermitian.lean`
> - означення 1 і ермітовість: `Atlas.Al0506.sesq_left`, `Atlas.Al0506.hermitian`; поляризація: `Atlas.Al0506.polarization`;
> - $\det A^*=\overline{\det A}$: `Atlas.Al0506.det_star`, `Atlas.Al0506.det_hermitian_real`;
> - Коші — Буняковський і трикутник: `Atlas.Al0506.cauchy_bunyakovsky`, `Atlas.Al0506.triangle`;
> - унітарні матриці: `Atlas.Al0506.unitary_iff`, `Atlas.Al0506.det_unitary`;
> - проєкція: `Atlas.Al0506.isCompl_orthogonal`, `Atlas.Al0506.projection_line`.

## Вправи

**1.** Доведіть нерівності Коші — Буняковського і трикутника в ермітовому просторі («докажіть їх», с. 233).

> [!solution]-
> 1. **Пропорційні:** $y=\lambda x$ ⇒ $|(x,y)|=|\lambda||x|^2=|x||y|$ — *лінійність за другим аргументом*.
> 2. **Непропорційні:** $G=\begin{pmatrix}(x,x)&(x,y)\\(y,x)&(y,y)\end{pmatrix}$ — матриця обмеження $(\,,)$ на $\langle x,y\rangle$ — *(33)*. Вона ермітова й додатно визначена, тож $\det G=|x|^2|y|^2-|(x,y)|^2>0$ — *[[#^thm-jacobi|Сильвестр]], $(y,x)=\overline{(x,y)}$*.
> 3. **Трикутник:** $|x+y|^2=|x|^2+2\operatorname{Re}(x,y)+|y|^2\le|x|^2+2|x||y|+|y|^2$ — *$\operatorname{Re}z\le|z|$ і крок 2*. ∎ Тест `test_cauchy_bunyakovsky_and_triangle`.

**2.** Доведіть, що $\operatorname{Re}(x,y)$ — евклідів скалярний добуток на $\mathbb C^n\cong\mathbb R^{2n}$, а $\operatorname{Im}(x,y)$ — кососиметрична невироджена форма.

> [!solution]-
> 1. **Re:** $\operatorname{Re}\bar x_ky_k=\operatorname{Re}x_k\operatorname{Re}y_k+\operatorname{Im}x_k\operatorname{Im}y_k$ — *пряме обчислення*; сума по $k$ — стандартний добуток у $\mathbb R^{2n}$.
> 2. **Im:** $\operatorname{Im}(y,x)=\operatorname{Im}\overline{(x,y)}=-\operatorname{Im}(x,y)$ — *ермітовість*.
> 3. **Невиродженість:** $\operatorname{Im}(x,iy)=\operatorname{Re}(x,y)$, тож якщо $\operatorname{Im}(x,\cdot)\equiv0$, то й $\operatorname{Re}(x,\cdot)\equiv0$ і $x=0$. ∎ Тест `test_realification`.

**3.** Покажіть, що визначник косоермітової матриці порядку $n$ дійсний при парному $n$ і чисто уявний при непарному.

> [!solution]-
> 1. **Спряження:** $A^*=-A$ ⇒ $\overline{\det A}=\det A^*=\det(-A)=(-1)^n\det A$ — *[[#^proof-jacobi|$\det A^*=\overline{\det A}$]]*.
> 2. **Висновок:** при парному $n$ $\overline{\det A}=\det A$ — дійсний; при непарному $\overline{\det A}=-\det A$ — чисто уявний. ∎ Альтернатива: $A=iH$ з ермітовою $H$, $\det A=i^n\det H$.

## Задачі

### Задача 1. Умова унітарності двома способами (задача 1 Вінберга)

Запишіть умову унітарності матриці через її елементи двома способами.

> [!solution]- Розв'язок
> 1. **Стовпці:** $C^*C=E$ ⇔ $\sum_k\bar c_{ki}c_{kj}=\delta_{ij}$ — стовпці утворюють ортонормований базис $\mathbb C^n$.
> 2. **Рядки:** $CC^*=E$ ⇔ $\sum_kc_{ik}\bar c_{jk}=\delta_{ij}$ — рядки ортонормовані (відносно $(x,y)=\sum\bar x_ky_k$ це $(r_j,r_i)=\delta_{ij}$, тобто ті самі умови з переставленими індексами).
> 3. **Рівносильність:** для квадратної $C$ з $C^*C=E$ маємо $\det C\ne0$, тож $C^*=C^{-1}$ і $CC^*=E$.
>
> **Відповідь:** $\sum_k\bar c_{ki}c_{kj}=\delta_{ij}$ ⇔ $\sum_kc_{ik}\bar c_{jk}=\delta_{ij}$. Тест `test_unitary_qr_and_det`.

### Задача 2. Ряд Фур'є функції $x$ як проєкція

У просторі прикладу 2 знайдіть проєкцію $f(x)=x$ на $T_N=\langle e^{2\pi ikx}:|k|\le N\rangle$ і відстань $\rho(f,T_N)$. Виведіть $\sum1/k^2=\pi^2/6$.

> [!solution]- Розв'язок
> 1. **Ортонормованість:** $(e_j,e_k)=\int_0^1e^{2\pi i(k-j)x}dx=\delta_{jk}$ — *$\overline{e_j}=e_{-j}$*.
> 2. **Коефіцієнти:** $(e_0,f)=\frac12$; для $k\ne0$ інтегруванням частинами $(e_k,f)=\int_0^1xe^{-2\pi ikx}dx=\frac{i}{2\pi k}$.
> 3. **Проєкція:** $\operatorname{pr}_{T_N}f=\frac12+\sum_{0<|k|\le N}\frac i{2\pi k}e^{2\pi ikx}=\frac12-\sum_{k=1}^N\frac{\sin2\pi kx}{\pi k}$ — *[[#^thm-projection|формула проєкції]]*.
> 4. **Відстань:** $\rho^2=|f|^2-\sum_{|k|\le N}|(e_k,f)|^2=\frac13-\frac14-\sum_{k=1}^N\frac{2}{4\pi^2k^2}=\frac1{12}-\sum_{k=1}^N\frac1{2\pi^2k^2}$ — *Піфагор: $|f|^2=|\operatorname{pr}f|^2+|\operatorname{ort}f|^2$*.
> 5. **Базель:** тригонометричні многочлени щільні в $L^2$ (поза Вінбергом), тож $\rho\to0$ і $\sum1/k^2=\pi^2/6$.
>
> ![[al.05.06-task-fourier.svg]]
>
> **Відповідь:** $\operatorname{pr}_{T_N}x=\frac12-\sum_{k\le N}\frac{\sin2\pi kx}{\pi k}$, $\rho^2=\frac1{12}-\frac1{2\pi^2}\sum_{k\le N}\frac1{k^2}\approx\frac1{2\pi^2N}$. Тест `test_task2_fourier_projection_of_x`.

### Задача 3. Інерція форми $\bar x_1y_2+\bar x_2y_1$

Знайдіть нормальний вигляд і індекси інерції ермітової функції $\alpha(x,y)=\bar x_1y_2+\bar x_2y_1$ на $\mathbb C^2$. Чи можна застосувати метод Якобі?

> [!solution]- Розв'язок
> 1. **Матриця:** $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $A^*=A$; $\delta_1=0$ — *метод Якобі в цьому базисі не працює*.
> 2. **Новий базис:** $f_1=e_1+e_2$, $f_2=e_1-e_2$: $q(f_1)=2$, $q(f_2)=-2$, $\alpha(f_1,f_2)=0$. Нормуємо: $q=|y_1|^2-|y_2|^2$.
> 3. **Інерція:** $(1,1)$. У базисі $(e_1+e_2,e_2)$ кутові мінори $2,-1$ — одна зміна знака в $1,2,-1$, як і належить.
>
> **Відповідь:** $q=|y_1|^2-|y_2|^2$, інерція $(1,1)$; Якобі — лише після заміни базису. Тест `test_task3_inertia_of_cross_form`.

### Задача 4. Унітарні матриці 2×2 і сфера Блоха

Доведіть, що кожна унітарна $2\times2$ матриця має вигляд $\begin{pmatrix}a&b\\-e^{i\varphi}\bar b&e^{i\varphi}\bar a\end{pmatrix}$, $|a|^2+|b|^2=1$, і що вона діє на векторах Блоха ізометрично.

> [!solution]- Розв'язок
> 1. **Перший стовпець:** $(a,c)^\top$ одиничний, $|a|^2+|c|^2=1$; другий стовпець ортогональний до першого і одиничний — *задача 1* — тож він дорівнює $e^{i\varphi}(-\bar c,\bar a)^\top$ (простір $\langle(a,c)\rangle^\perp$ одновимірний, $(-\bar c,\bar a)$ його одиничний вектор). Позначивши $b$ через елемент рядка, отримуємо вказаний вигляд; $\det=e^{i\varphi}(|a|^2+|b|^2)=e^{i\varphi}$.
> 2. **Блох:** для нормованих станів $|(\psi,\varphi)|^2=\frac12(1+\langle b_\psi,b_\varphi\rangle)$ — *пряме обчислення з $b=(2\operatorname{Re}\bar ab,2\operatorname{Im}\bar ab,|a|^2-|b|^2)$*.
> 3. **Ізометрія:** $U$ зберігає $(\psi,\varphi)$ — *$U^*U=E$* — отже, зберігає $\langle b_\psi,b_\varphi\rangle$: діє на сфері ортогональним перетворенням. Для $\operatorname{diag}(e^{-i\theta/2},e^{i\theta/2})$ це поворот на $\theta$ навколо осі $z$.
>
> ![[al.05.06-task-bloch.webp]]
>
> **Відповідь:** $U=\begin{pmatrix}a&b\\-e^{i\varphi}\bar b&e^{i\varphi}\bar a\end{pmatrix}$, $\det U=e^{i\varphi}$; на сфері Блоха $U$ — поворот. Тести `test_task4_su2`, `test_task4_unitary_rotates_bloch_sphere`.

## Перевірка

- [ ] Звірка: [[#^verify-p230-hermitian|с. 230–233]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-matrix|(33)–(34)]], [[#^proof-polarization|поляризація]], [[#^proof-normal-form|нормальний вигляд]], [[#^proof-jacobi|$\det A^*$]], [[#^proof-projection|проєкція]].
- [ ] Наші доповнення: таблиця контрприкладів, реалізація $\mathbb C^n\cong\mathbb R^{2n}$, вправи 1–3, задачі 2–4, застосування.

## Відкриті питання

- #q Чи варто узгодити позначення з Шварцом (лінійність за першим аргументом) у концепті [[Cauchy-Schwarz inequality]], щоб не плутати формули проєкції між треками?
- #q Задача 2 спирається на повноту тригонометричної системи, якої Вінберг не доводить. Посилатися на Шварца (гл. IV, щільність неперервних функцій у $L^2$ + Вейєрштрасс) чи довести окремо?
