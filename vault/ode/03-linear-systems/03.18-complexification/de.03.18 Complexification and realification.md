---
type: section
node: de.03.18
src: "arnold-ode с. 180–184"
created: 2026-12-28
tags: [section]
---

# §03.18 Комплексифікація й оречевлення

*Complexification and realification* · Глава 3 · [[_progress|прогрес]] · [[_cascade|каскад]] · попередній: [[de.03.17 Computing the exponential for real and distinct eigenvalues|§03.17 Дійсні різні власні числа]]

Джерело: Арнольд, «Обыкновенные дифференциальные уравнения», гл. 3 §18, с. 180–184. Сторінки: `uv run mathkit pages arnold-ode 180 184`.

> [!en] In a nutshell
> - *Realification* forgets multiplication by $i$: $\mathbb C^n$ becomes $\mathbb R^{2n}$, the matrix $\alpha+i\beta$ becomes $\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}$. *Complexification* adds $i$ to $\mathbb R^n$; the matrix stays the same.
> - What survives is recorded by two operators on $\mathbb R^{2n}$: $I$ (multiplication by $i$, $I^2=-E$) and $\sigma$ (conjugation, $\sigma^2=E$).
> - $\det{}^{\mathbb R}\!A=|\det A|^2$, $\operatorname{tr}{}^{\mathbb R}\!A=2\operatorname{Re}\operatorname{tr}A$, ${}^{\mathbb R}(e^A)=e^{{}^{\mathbb R}\!A}$. So everything proved for real equations holds for complex ones.
> - Every real linear map of the plane is $z\mapsto az+b\bar z$: a rotation one way plus a rotation the other way.
> - Applications: why swapping two wires reverses a motor, seeing dark matter through the shapes of galaxies, derivatives with no rounding error, ghost stations in a radio receiver.

## Навіщо цей розділ

Рецепт §17 працює, коли характеристичне рівняння має $n$ коренів. Над $\mathbb R$ їх може бракувати, над $\mathbb C$ — ні. Тому план такий: перейти від дійсного рівняння до комплексного, розв'язати його там і повернутися.

Щоб мандрівка в обидва боки була законною, треба розрізняти дві операції. *Забути* про множення на $i$ — оречевлення. *Додати* множення на $i$ — комплексифікація. Вони не обернені одна до одної: кожна подвоює те, що друга лишає на місці.

## Розбір

### П. 1. Оречевлення (с. 180–181)

> [!def] Оречевлення · с. 180 · *Realification*
> ${}^{\mathbb R}\mathbb C^n$ — той самий набір векторів, що й $\mathbb C^n$, але множити дозволено лише на дійсні числа. Це $\mathbb R^{2n}$: якщо $(e_1,\dots,e_n)$ — базис $\mathbb C^n$, то $(e_1,\dots,e_n,ie_1,\dots,ie_n)$ — базис ${}^{\mathbb R}\mathbb C^n$. Оречевлення оператора ${}^{\mathbb R}\!A$ — те саме відображення, розглянуте як $\mathbb R$-лінійне.
>
> *Спирається на:* [[al.06.01 The matrix of a linear operator#^def-operator|лінійний оператор]]

^def-realification

> [!prop] Матриця оречевлення · с. 181, задачі 1–2 · *The block matrix*
> Якщо $(A)=\alpha+i\beta$, то
> $${}^{\mathbb R}\!A=\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix},\qquad{}^{\mathbb R}(A+B)={}^{\mathbb R}\!A+{}^{\mathbb R}\!B,\quad{}^{\mathbb R}(AB)={}^{\mathbb R}\!A\,{}^{\mathbb R}\!B.$$
>
> *Спирається на:* [[#^def-realification|означення]]

^prop-blocks

> [!proof]- Доведення
> $(\alpha+i\beta)(x+iy)=(\alpha x-\beta y)+i(\beta x+\alpha y)$ — рядки й дають блоки. Добуток відображень не залежить від того, на які числа дозволено множити, тож формули для добутку й суми очевидні. ∎ Lean: `Atlas.De0318.realify_mul`; тест `test_realification_is_a_homomorphism`.

^proof-blocks

![[de.03.18-blocks.svg]]

### П. 2. Комплексифікація (с. 181)

> [!def] Комплексифікація · с. 181 · *Complexification*
> ${}^{\mathbb C}\mathbb R^n$ — пари $\xi+i\eta$, $\xi,\eta\in\mathbb R^n$, з множенням $(u+iv)(\xi+i\eta)=(u\xi-v\eta)+i(v\xi+u\eta)$. Для $\mathbb R$-лінійного $A$: ${}^{\mathbb C}\!A(\xi+i\eta)=A\xi+iA\eta$. Базис $\mathbb R^n$ стає комплексним базисом ${}^{\mathbb C}\mathbb R^n$, і матриця не змінюється: $({}^{\mathbb C}\!A)=(A)$.
>
> *Спирається на:* [[al.06.02 Eigenvectors#^def-complexification|комплексифікація у Вінберга]]

^def-complexification

Різниця розмірностей повчальна. Комплексна розмірність ${}^{\mathbb C}\mathbb R^n$ — $n$, дійсна — $2n$. Матриця після комплексифікації та сама, а після оречевлення вдвічі більша. Зауваження автора: такі операції, що діють і на простори, і на відображення та поважають композицію, алгебраїсти називають *функторами*.

### П. 3. Спряження (с. 181–182)

> [!def] Оператори $I$ і $\sigma$ · с. 181–182 · *Multiplication by i; complex conjugation*
> $\mathbb R^{2n}={}^{\mathbb{RC}}\mathbb R^n$ — пряма сума *дійсної площини* $\{\xi+i0\}$ і *уявної* $\{0+i\xi\}$. У ньому діють $I$ — множення на $i$, матриця $\begin{pmatrix}0&-E\\E&0\end{pmatrix}$, $I^2=-E$, — і $\sigma(\xi+i\eta)=\xi-i\eta$, $\sigma^2=E$.
>
> *Спирається на:* [[#^def-complexification|комплексифікація]] · [[#^prop-blocks|матриця оречевлення]]

^def-structure

![[de.03.18-structure.svg]]

> [!prop] Два критерії (перший — наше доповнення; другий — с. 182, задача 5) · *When does an operator come from the other world?*
> 1. Дійсний оператор $M$ на $\mathbb R^{2n}$ — оречевлення комплексного тоді й лише тоді, коли $MI=IM$.
> 2. Комплексний оператор $A$ на ${}^{\mathbb C}\mathbb R^n$ — комплексифікація дійсного тоді й лише тоді, коли $\bar A=A$, тобто $A\sigma=\sigma A$.
>
> *Спирається на:* [[#^def-structure|оператори $I$ і $\sigma$]]

^prop-criteria

> [!proof]- Доведення
> 1. $M(iz)=iM(z)$ — це й є $\mathbb C$-лінійність (адитивність і множення на дійсні числа вже є).
> 2. Якщо $A=\sigma A\sigma$, то для дійсного $\xi$: $\overline{A\xi}=A\bar\xi=A\xi$, тобто $A$ зберігає дійсну площину і визначається своїм обмеженням на неї. Навпаки — підстановкою. ∎ Lean: `Atlas.De0318.structure_sq`, `Atlas.De0318.conj_antilinear`; тести `test_structure`, `test_complex_linearity_means_commuting_with_i`.

^proof-criteria

> [!prop] Спряжений оператор · с. 182, задачі 2–4 · *The conjugate operator*
> $\bar A$ визначено рівністю $\bar A\bar z=\overline{Az}$. Він $\mathbb C$-лінійний, у дійсному базисі його матриця спряжена до $(A)$; $\overline{A+B}=\bar A+\bar B$, $\overline{AB}=\bar A\bar B$, $\overline{\lambda A}=\bar\lambda\bar A$.
>
> *Спирається на:* [[#^def-structure|$\sigma$]] · [[al.01.04 The field of complex numbers#^prop-conjugation|спряження чисел]]

^prop-conjugate

> [!proof]- Доведення
> $\bar A=\sigma A\sigma$. $\bar A(\lambda z)=\sigma A(\bar\lambda\bar z)=\sigma(\bar\lambda A\bar z)=\lambda\bar Az$. Добуток: $\sigma AB\sigma=(\sigma A\sigma)(\sigma B\sigma)$. ∎ Тест `test_conjugate_operator`.

^proof-conjugate

> [!warning] Друкарська помилка на с. 182
> У книзі надруковано «$Az=\overline{Az}$ для всякого $z$». У лівій частині загублено дві риски: має бути $\bar A\bar z=\overline{Az}$. Надрукована рівність означала б, що $Az$ завжди дійсне.

### П. 4. Експонента, визначник і слід (с. 182–183)

> [!thm] Що відбувається з $\det$, $\operatorname{tr}$ і $e^A$ · с. 182–183, задачі 1–4
> $$\det{}^{\mathbb R}\!A=|\det A|^2,\qquad\operatorname{tr}{}^{\mathbb R}\!A=\operatorname{tr}A+\operatorname{tr}\bar A,\qquad{}^{\mathbb R}(e^A)=e^{{}^{\mathbb R}\!A},$$
> $\det\bar A=\overline{\det A}$, $\overline{e^A}=e^{\bar A}$, $\det{}^{\mathbb C}\!A=\det A$, ${}^{\mathbb C}(e^A)=e^{{}^{\mathbb C}\!A}$, а також $\det e^A=e^{\operatorname{tr}A}$ — уже для комплексних операторів.
>
> *Спирається на:* [[#^prop-blocks|матриця оречевлення]] · [[de.03.14 The exponential function#^def-exp|експонента]] · [[de.03.16 The determinant of an exponential#^thm-main|$\det e^A$]]

^thm-invariants

> [!proof]- Доведення
> 1. **Визначник оречевлення.** Комплексифікуємо $\mathbb R^{2n}$ і візьмемо комбінації $x+iy$ та $x-iy$ як нові координати. Матриця $\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}$ у них стає $\begin{pmatrix}\alpha+i\beta&0\\0&\alpha-i\beta\end{pmatrix}$ — *перевіряється на базисі*. Отже, $\det=\det A\det\bar A=|\det A|^2$. Так само слід. *Заодно: власні числа ${}^{\mathbb R}\!A$ — це $\lambda_k$ разом із $\bar\lambda_k$.*
> 2. **Експонента:** $S_m({}^{\mathbb R}\!A)={}^{\mathbb R}(S_m(A))$ для часткових сум — *[[#^prop-blocks|суми й добутки]]*, далі границя.
> 3. $\det e^A=e^{\operatorname{tr}A}$: доведення §16 дослівно, воно використовувало лише многочлени й границі. ∎ Тести `test_determinant_trace_exponential`, `test_spectrum_of_realification`.

^proof-invariants

Наслідок: $\det{}^{\mathbb R}\!A\ge0$. Комплексний оператор ніколи не перевертає орієнтацію — тому на комплексних просторах орієнтація є «задарма».

> [!thm] Дійсний оператор площини (наше доповнення) · *Linear + antilinear*
> Кожний $\mathbb R$-лінійний оператор $M$ площини $\mathbb C$ єдиним способом записується як $Mz=az+b\bar z$. Коло він переводить в еліпс із півосями $|a|+|b|$ і $\big||a|-|b|\big|$; $\det M=|a|^2-|b|^2$. Він комплексно-лінійний, коли $b=0$.
>
> *Спирається на:* [[#^prop-criteria|критерій $MI=IM$]]

^thm-split

> [!proof]- Доведення
> 1. **Існування.** $a=\frac12(M1-iMi)$, $b=\frac12(M1+iMi)$; перевірка на базисі $1,i$. Єдиність: $az+b\bar z\equiv0$ при $z=1,i$ дає $a=b=0$.
> 2. **Еліпс.** $z=e^{i\varphi}$: $ae^{i\varphi}+be^{-i\varphi}$ — два вектори, що обертаються назустріч. Довжина суми найбільша, коли вони співнапрямлені, і найменша, коли протилежні.
> 3. Визначник — добуток півосей зі знаком. ∎ Lean: `Atlas.De0318.split_real_linear`; тест `test_split`.

^proof-split

![[de.03.18-split.webp]]

### П. 5. Похідна кривої з комплексними значеннями (с. 183–184)

> [!thm] Похідні · с. 183–184 · *Curves in $\mathbb C^n$*
> Для $\varphi\colon I\to\mathbb C^n$ похідна — звичайна границя; вона поважає суми, добутки $f\varphi$ із $f\colon I\to\mathbb C$, оречевлення й спряження: $\frac{d\bar\varphi}{dt}=\overline{\frac{d\varphi}{dt}}$. Для $\mathbb C$-лінійного $A$:
> $$\frac d{dt}e^{tA}=Ae^{tA}.$$
>
> *Спирається на:* [[de.03.15 Properties of the exponential#^thm-group|дійсний випадок]] · [[#^thm-invariants|${}^{\mathbb R}(e^A)=e^{{}^{\mathbb R}\!A}$]]

^thm-derivative

> [!proof]- Доведення автора
> Оречевимо: ${}^{\mathbb R}\left(\frac d{dt}e^{tA}\right)=\frac d{dt}e^{t\,{}^{\mathbb R}\!A}={}^{\mathbb R}\!A\,e^{t\,{}^{\mathbb R}\!A}={}^{\mathbb R}\left(Ae^{tA}\right)$. ∎ Приклад: $\frac d{dt}e^{it}=ie^{it}$ — швидкість перпендикулярна до радіуса. Lean: `Atlas.De0318.circle_velocity`.

^proof-derivative

> [!verify] с. 180–184
> - С. 181: відповідь до задачі 1 — $\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}$, $(A)=(\alpha)+i(\beta)$.
> - С. 182: означення $\bar A$ — друкарська помилка, див. вище; $(I)=\begin{pmatrix}0&-E\\E&0\end{pmatrix}$.
> - С. 183: $\det{}^{\mathbb R}\!A=|\det A|^2$, $\operatorname{tr}{}^{\mathbb R}\!A=\operatorname{tr}A+\operatorname{tr}\bar A$.
> - Критерій $MI=IM$ і розклад $az+b\bar z$ — наші.

^verify-p180

## Приклади й контрприклади

| Питання | Відповідь |
|---|---|
| Чи кожен оператор на $\mathbb R^2$ — оречевлення? | ні: $z\mapsto\bar z$ не комутує з $I$ |
| Чи на кожному $\mathbb R^m$ є множення на $i$? | лише при парному $m$: $\det I^2=\det(-E)=(-1)^m\ge0$. Тест `test_no_odd_structure` |
| ${}^{\mathbb{RC}}\mathbb R^n=\mathbb R^n$? | ні, $\mathbb R^{2n}$ |
| ${}^{\mathbb{CR}}\mathbb C^n=\mathbb C^n$? | ні, $\mathbb C^{2n}=\mathbb C^n\oplus\overline{\mathbb C^n}$: там з'являються і $\lambda$, і $\bar\lambda$ |

## Застосування

### Машинне навчання

> [!app] Комплексні шари як спільні ваги
> Комплексний лінійний шар $\mathbb C^n\to\mathbb C^n$ — дійсний шар $2n\to2n$ зі структурою $\begin{pmatrix}\alpha&-\beta\\\beta&\alpha\end{pmatrix}$: параметрів удвічі менше, і він автоматично комутує з поворотом фази. Це найпростіша *еквіваріантна* мережа. Для аналізу МРТ, радара й звуку така симетрія природна.

### Квантова механіка

> [!app] Чому стани комплексні
> Рівняння Шредінгера можна записати в $\mathbb R^{2n}$ — дві дійсні хвильові функції. Але тоді до операторів доведеться щоразу додавати умову $MI=IM$. Обернення часу, навпаки, *антилінійне*: воно діє як $\sigma$, бо $i\hbar\dot\psi=H\psi$ при $t\to-t$ зберігається лише разом зі спряженням.

### Геометрія й карти

> [!app] Еліпс спотворень
> Похідна картографічної проєкції в кожній точці — $az+b\bar z$. Коли $b=0$, малі кола лишаються колами й кути зберігаються (Меркатор). Відношення $\left|\frac ba\right|$ — міра спотворення форми, *коефіцієнт Бельтрамі*; його мінімізують, коли розгортають тривимірну поверхню на текстуру.

## Термінологія

| uk | en | ru (Арнольд) | fr |
|---|---|---|---|
| оречевлення | realification | овеществление | réalification |
| комплексифікація | complexification | комплексификация | complexification |
| дійсна площина, уявна площина | real, imaginary plane | вещественная, мнимая плоскость | plan réel, imaginaire |
| комплексне спряження | complex conjugation | комплексное сопряжение | conjugaison complexe |
| комплексна структура | complex structure | комплексная структура | structure complexe |

> [!verify] Термінологія
> С. 180–182.

^verify-terms

## Код і тести

- `src/mathkit/core/complexification.py`:
  - `realify`, `realify_vector`, `structure`, `is_complex_linear`, `split`, `join`;
  - задачі: `coil_field`, `phase_currents`, `lens`, `ellipticity`, `complex_step`, `receiver`, `image_rejection`.
- Тести: `tests/theorems/test_de_03_18_complexification.py`.
- Рисунки: `src/mathkit/figures/ode/de_03_complexification.py` (7, з них 2 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Ode/Ch03/Complexification.lean`
> - `Atlas.De0318.realify_mul`, `Atlas.De0318.structure_sq`, `Atlas.De0318.conj_antilinear`, `Atlas.De0318.circle_velocity`.
> - `Atlas.De0318.split_real_linear`; задачі: `Atlas.De0318.three_coils`, `Atlas.De0318.remove_image`.

## Вправи

**1.** Знайдіть власні числа матриці $I=\begin{pmatrix}0&-E\\E&0\end{pmatrix}$ та її комплексифіковані власні вектори.

> [!solution]-
> $I^2=-E$, тож $\lambda=\pm i$, кожне кратності $n$. Вектори $(\xi;-i\xi)$ для $\lambda=i$: $I(\xi;-i\xi)=(i\xi;\xi)=i(\xi;-i\xi)$. ∎

**2.** Доведіть, що дійсний оператор $M$ на $\mathbb R^{2n}$ єдиним способом розкладається на $\mathbb C$-лінійну й антилінійну частини.

> [!solution]-
> $M=\frac12(M-IMI)+\frac12(M+IMI)$. Перший доданок комутує з $I$, другий антикомутує: $I(M+IMI)=IM-MI=-(M+IMI)I$. ∎

**3.** Скільки дійсних множень потрібно для добутку двох комплексних матриць $n\times n$, якщо множити блоками?

> [!solution]-
> Чотири добутки дійсних матриць. Можна три (Гаус): $P=\alpha\gamma$, $Q=\beta\delta$, $R=(\alpha+\beta)(\gamma+\delta)$; дійсна частина $P-Q$, уявна $R-P-Q$. ∎

**4.** (с. 182, задача 5.) Матриця комплексного оператора в деякому базисі дійсна. Чи випливає, що $\bar A=A$?

> [!solution]-
> Ні, якщо базис не дійсний. Візьміть $A$ із власними числами $1$ і $2$ та власними векторами $(1;i)$ і $(0;1)$: у власному базисі матриця $\operatorname{diag}(1,2)$ дійсна, а в стандартному — $\begin{pmatrix}1&0\\-i&2\end{pmatrix}$, тож $\bar A\ne A$. Умова $\bar A=A$ залежить від вибору дійсної площини. ∎

**5.** Нехай $f\colon\mathbb C\to\mathbb C$ має похідну в дійсному розумінні. Запишіть умову комплексної диференційовності через $a$ і $b$.

> [!solution]-
> $df=a\,dz+b\,d\bar z$ з $a=\frac12(f_x-if_y)$, $b=\frac12(f_x+if_y)$. Потрібно $b=0$: $f_x=-if_y$, тобто рівняння Коші — Рімана $u_x=v_y$, $u_y=-v_x$. ∎

## Задачі

### Задача 1. Щоб мотор крутився навпаки, міняють два дроти

У статорі три нерухомі котушки під кутами $0^\circ,120^\circ,240^\circ$. Струми в них $\cos\omega t$, $\cos\left(\omega t-\frac{2\pi}3\right)$, $\cos\left(\omega t-\frac{4\pi}3\right)$; кожна дає поле вздовж своєї осі. Доведіть, що сумарне поле рівномірно обертається. Що буде, якщо поміняти місцями два дроти? Чому мотор з однією котушкою сам не рушає? Що станеться, коли одна з трьох фаз обірветься?

> [!solution]- Розв'язок
> 1. **Одна котушка:** $\cos\omega t=\frac12\left(e^{i\omega t}+e^{-i\omega t}\right)$ — *два зустрічні обертання*. Жоден напрямок не кращий, ротор стоїть.
> 2. **Котушка $k$** повернута на $\varepsilon^k$, $\varepsilon=e^{2\pi i/3}$, а струм запізнюється: $\frac12\left(e^{i\omega t}\varepsilon^{-k}+e^{-i\omega t}\varepsilon^k\right)\varepsilon^k=\frac12\left(e^{i\omega t}+e^{-i\omega t}\varepsilon^{2k}\right)$.
> 3. **Сума:** обертання вперед складаються, $\frac32e^{i\omega t}$; назад — ні: $1+\varepsilon^2+\varepsilon^4=0$. Lean: `Atlas.De0318.three_coils`.
> 4. **Поміняли два дроти** — $k$ і $-k$ в струмах міняються ролями, лишається $\frac32e^{-i\omega t}$.
> 5. **Обрив фази** $k=0$: $\frac32e^{i\omega t}-\frac12\left(e^{i\omega t}+e^{-i\omega t}\right)=e^{i\omega t}-\frac12e^{-i\omega t}$. Поле описує еліпс із півосями $\frac32$ і $\frac12$: мотор ще крутиться, але його гальмує зустрічна складова, і він гріється.
>
> **Відповідь:** поле обертається зі сталою довжиною $\frac32$; у зворотний бік; через рівність двох зустрічних складових; еліптичне поле з третиною «шкідливого» обертання. Тут працює [[#^thm-split|розклад $az+b\bar z$]]: три фази підібрано так, щоб убити $b$. Цей винахід Тесли (1887) — причина, чому розетки на виробництві трифазні. Тест `test_task_motor`.
>
> ![[de.03.18-motor.webp]]

^task-motor

### Задача 2. Форма галактик і темна матерія

Маса на шляху світла трохи викривлює зображення: точка джерела пов'язана з точкою на небі формулою $w=(1-\kappa)z-\gamma\bar z$. Доведіть, що кругла галактика виглядає еліпсом, і знайдіть відношення $\frac{A-B}{A+B}$ його півосей і напрямок для $\kappa=0{,}1$, $\gamma=0{,}05e^{i60^\circ}$. Галактики й самі не круглі: власна витягнутість близько $0{,}25$ у випадковому напрямку. Скільки галактик треба, щоб виміряти зсув $0{,}02$ з похибкою $0{,}002$?

> [!solution]- Розв'язок
> 1. **Півосі.** Обернене відображення: $z=\frac{(1-\kappa)w+\gamma\bar w}{(1-\kappa)^2-|\gamma|^2}$ — знову $aw+b\bar w$, $\frac ba=\frac\gamma{1-\kappa}$.
> 2. **[[#^thm-split|Еліпс]]:** $\frac{A-B}{A+B}=\frac{(|a|+|b|)-(|a|-|b|)}{2|a|}=\frac{|\gamma|}{1-\kappa}=0{,}056$.
> 3. **Напрямок:** $a w$ і $b\bar w$ співнапрямлені, коли $\arg w=\frac12\arg\gamma=30^\circ$. *Половина!* Еліпс, повернутий на $180^\circ$, той самий, тож природний запис — $e=\frac{A-B}{A+B}e^{2i\varphi}$.
> 4. **Усереднення.** Для слабкої лінзи $e\approx e_{\text{власна}}+\gamma$ (перший порядок). Власні $e$ розкидані рівномірно за напрямком, і їх середнє — нуль. Розкид однієї складової $\frac{0{,}25}{\sqrt2}=0{,}18$; потрібно $\frac{0{,}18}{\sqrt N}=0{,}002$, $N\approx7800$.
>
> **Відповідь:** $0{,}056$ під кутом $30^\circ$; близько $8$ тисяч галактик. Комплексне $e$ з подвоєним кутом можна *додавати*, а самі напрямки — ні. Так складають карти темної матерії: телескоп «Евклід» вимірює форми понад мільярда галактик. Тест `test_task_lens`.
>
> ![[de.03.18-lens.svg]]

^task-lens

### Задача 3. Похідна без віднімання

Похідну функції $f$, заданої програмою, наближають різницею $\frac{f(x+h)-f(x)}h$. Чому за $h=10^{-12}$ вийде гірше, ніж за $h=10^{-8}$? Підставте замість $x$ комплексне $x+ih$ і подивіться на уявну частину. Яка точність? Коли спосіб відмовить?

> [!solution]- Розв'язок
> 1. **Різниця.** $f(x+h)$ і $f(x)$ збігаються в більшості знаків. Похибка округлення $\approx\frac{10^{-16}}h$, похибка формули $\approx h$. Разом не краще ніж $10^{-8}$.
> 2. **Уявний крок:** $f(x+ih)=f(x)+ihf'(x)-\frac{h^2}2f''(x)-\dots$ Уявна частина: $hf'(x)-\frac{h^3}6f'''(x)$. Тому $\frac{\operatorname{Im}f(x+ih)}h=f'(x)+O(h^2)$, і *нічого не віднімається*: дійсна й уявна частини лежать в окремих змінних.
> 3. Беремо $h=10^{-20}$: похибка формули $10^{-40}$, лишається точність машини.
> 4. **Чому це законно.** Програма з дійсних операцій виконує *комплексифіковану* функцію, якщо всі операції продовжуються на $\mathbb C$. Модуль, спряження, порівняння — ні: $|x+ih|$ для комплексного числа дійсне, і похідна мовчки стане нулем.
>
> **Відповідь:** відносна точність $10^{-16}$; відмовляє на неаналітичних операціях. Це найпростіше автоматичне диференціювання: роль дуальних чисел $\varepsilon^2=0$ грає дуже мале $ih$. Його й досі використовують, щоб перевірити градієнти великих розрахункових програм. Тест `test_task_complex_step`.
>
> ![[de.03.18-step.svg]]

^task-step

### Задача 4. Станція-привид

Сучасний приймач (телефон, Wi-Fi) множить радіосигнал на косинус і синус і має два дійсні канали, $I$ і $Q$; разом вони дають комплексне $z=I+iQ$, де частоти $+f$ і $-f$ розрізняються. Нехай канал $Q$ підсилено в $g=1{,}05$ раза більше, а його синус зсунуто на $\delta=3^\circ$. Що побачить приймач замість $z$? Наскільки сильний привид на дзеркальній частоті? Як його прибрати програмно?

> [!solution]- Розв'язок
> 1. **Два канали з похибкою** — дійсний лінійний оператор площини, отже $y=az+b\bar z$ — *[[#^thm-split|розклад]]*. Канал $Q$ дає $g\operatorname{Im}(ze^{-i\delta})$, звідки $a=\frac12\left(1+ge^{-i\delta}\right)$, $b=\frac12\left(1-ge^{i\delta}\right)$.
> 2. **Привид:** якщо $z=e^{2\pi ift}$, то $\bar z=e^{-2\pi ift}$ — станція на $-f$. Її відносна сила $\left|\frac ba\right|=\left|\frac{0{,}0486+0{,}055i}{2{,}05}\right|=0{,}036$, тобто $-29$ дБ.
> 3. **Чому це заважає:** слабка станція на $-f$, яка сама на $40$ дБ слабша за сильну на $+f$, потоне під привидом.
> 4. **Виправлення:** маємо $y$ й $\bar y$, два рівняння на $z$ і $\bar z$: $z=\frac{\bar ay-b\bar y}{|a|^2-|b|^2}$. Lean: `Atlas.De0318.remove_image`.
>
> **Відповідь:** $y=az+b\bar z$; $-29$ дБ; формула п. 4 з $a$, $b$, які приймач вимірює на відомому сигналі. З однією лише антеною-каналом ($Q$ немає) було б $a=b=\frac12$: привид такий самий сильний, як станція. Порівняйте з [[#^task-motor|мотором на одній котушці]] — це та сама формула. Тест `test_task_image`.
>
> ![[de.03.18-image.svg]]

^task-image

## Перевірка

- [ ] Звірка зі сканом: [[#^verify-p180|с. 180–184]] (зокрема помилка на с. 182), [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-blocks|блоки]], [[#^proof-criteria|критерії]], [[#^proof-conjugate|спряжений оператор]], [[#^proof-invariants|інваріанти]], [[#^proof-split|розклад]], [[#^proof-derivative|похідна]].
- [ ] Вправи 1–5 і задачі 1–4 (наші).

## Відкриті питання

- #q Скільки є різних комплексних структур на $\mathbb R^{2n}$? (Матриці $J$ з $J^2=-E$ — однорідний простір $GL(2n,\mathbb R)/GL(n,\mathbb C)$.)
- #q Чи можна замінити $\mathbb C$ на кватерніони? (Так, але лінійність доведеться розрізняти ліву й праву.)
- #q Як повернутися від комплексного розв'язку до дійсного? (§20.)
