---
type: section
node: an.07.01
src: "schwartz-2 с. 325–332"
created: 2026-12-27
tags: [section]
---

# §07.01 Диференційовність над ℝ і над ℂ

*Real vs complex differentiability* · Т. 2, гл. VII. Функції комплексних змінних · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.06.08 Applications of forms to algebraic topology|§06.08]]

Джерело: Шварц, «Анализ», т. 2, гл. VII §1, с. 325–332. Сторінки: `uv run mathkit pages schwartz-2 325 332`.

> [!en] In a nutshell
> - A map between complex spaces is $\mathbb C$-differentiable exactly when it is $\mathbb R$-differentiable **and** its derivative is $\mathbb C$-linear: $f'(a)(iX)=i\,f'(a)X$.
> - In coordinates these are the **Cauchy–Riemann equations** $\frac{\partial f}{\partial y}=i\frac{\partial f}{\partial x}$. In better coordinates: $\frac{\partial f}{\partial\bar z}=0$.
> - Every $\mathbb R$-linear map of the plane is $\alpha z+\beta\bar z$. It sends circles to circles iff $\beta=0$ (or $\alpha=0$, with orientation reversed): complex differentiability means **conformality**.
> - Real and imaginary parts are **harmonic**; on a simply connected planar domain every harmonic function has a conjugate, unique up to a constant.
> - The operator $\partial/\partial\bar z$ is a working tool: aerofoils, Landau levels, map projections, gradients with respect to complex parameters.

## Навіщо цей розділ

Комплексна похідна виглядає невинно: та сама границя $\frac{f(z+h)-f(z)}h$, лише $h$ комплексне. Насправді це дуже сильна вимога. Дійсна функція двох змінних має в точці чотири незалежні частинні похідні. У $\mathbb C$-диференційовної вільні лише дві: решту визначено. Від цього залежить усе в главі VII. Один раз диференційовна функція виявиться нескінченно диференційовною, а її значення на колі визначать її всередині круга.

Тут закладено фундамент, і весь він — лінійна алгебра. Питання одне: коли $\mathbb R$-лінійне відображення є $\mathbb C$-лінійним?

Відповідь має геометричний зміст, який видно оком: **маленькі кружечки переходять у кружечки**. Тому комплексні функції потрібні всюди, де важлива форма дрібних деталей або течія без завихрень: у картографії, аеродинаміці, електростатиці. А останнє позначення параграфа, $\frac{\partial}{\partial\bar z}$, стало стандартом і там, де функції зовсім не голоморфні: у навчанні мереж із комплексними параметрами.

## Розбір

### $\mathbb R$-лінійне проти $\mathbb C$-лінійного (с. 325–327)

[[an.03.03 Derivative of a map between affine spaces#^def-total|Диференціальне числення]] глави III годиться для обох полів. Простір над $\mathbb C$ можна вважати й простором над $\mathbb R$, забувши множення на $i$. Якщо $f$ диференційовна над $\mathbb C$, то й над $\mathbb R$, з тією самою похідною. Навпаки, якщо $f$ $\mathbb R$-диференційовна і похідна $f'(a)$ виявилася $\mathbb C$-лінійною, то $f$ $\mathbb C$-диференційовна: *в означенні похідної поле входить лише через лінійність $f'(a)$*.

> [!thm] Теорема 1 · с. 325–326, (VII, 1; 1)–(VII, 1; 2) · *Criterion of ℂ-linearity*
> Нехай $\vec E,\vec F$ — простори над $\mathbb C$. $\mathbb R$-лінійне $L:\vec E\to\vec F$ є $\mathbb C$-лінійним ⇔ $L(i\vec X)=iL(\vec X)$ для всіх $\vec X$. Якщо $(\vec e_j)$ — скінченний $\mathbb C$-базис, досить перевірити $L(i\vec e_j)=iL(\vec e_j)$.
>
> *Спирається на:* [[al.01.06 Vector spaces#^def-basis|базис]]

^thm-1

> [!proof]- Доведення
> 1. **Необхідність** очевидна. **Достатність:** $L((\lambda+i\mu)\vec X)=\lambda L(\vec X)+\mu L(i\vec X)=(\lambda+i\mu)L(\vec X)$ — *$\mathbb R$-лінійність, потім умова*.
> 2. **Базис.** $\vec e_j$ разом з $i\vec e_j$ — $\mathbb R$-базис. Обидва боки умови $\mathbb R$-лінійні за $\vec X$, тож досить базисних векторів. Для $i\vec e_j$ умова випливає з умови для $\vec e_j$: $L(i\cdot i\vec e_j)=-L(\vec e_j)=i\cdot iL(\vec e_j)=iL(i\vec e_j)$. ∎ Тест `test_thm1_split`; Lean: `Atlas.An0701.complex_linear`.

^proof-1

Подивімося на площину. Матриця $2\times2$ має чотири дійсні числа. Два комплексні $\alpha,\beta$ — теж чотири.

> [!prop] Розклад $\alpha z+\beta\bar z$ (наше) · *Splitting a real-linear map*
> Кожне $\mathbb R$-лінійне $L:\mathbb C\to\mathbb C$ єдиним способом записується як $L(z)=\alpha z+\beta\bar z$. Воно $\mathbb C$-лінійне ⇔ $\beta=0$. Одиничне коло переходить в еліпс із півосями $|\alpha|+|\beta|$ і $\bigl||\alpha|-|\beta|\bigr|$; $\det L=|\alpha|^2-|\beta|^2$.
>
> *Спирається на:* [[#^thm-1|теорема 1]]

^prop-split

> [!proof]- Доведення
> 1. $\alpha=\frac12(L(1)-iL(i))$, $\beta=\frac12(L(1)+iL(i))$ — *$z=x+iy$, $L(z)=xL(1)+yL(i)$*. $\beta=0$ ⇔ $L(i)=iL(1)$.
> 2. $|\alpha e^{it}+\beta e^{-it}|$ найбільше, коли доданки співнапрямлені, і найменше, коли протилежні. Обидва випадки трапляються: різниця аргументів змінюється на $2t$.
> 3. Модуль визначника — добуток півосей. Знак: деформуємо $\beta$ (або $\alpha$) до нуля, не проходячи через $|\alpha|=|\beta|$. ∎ Тест `test_ellipse_axes`.

^proof-split

![[an.07.01-linear.webp]]

> [!cor] Наслідки 1–3: умови Коші — Рімана · с. 326–328, (VII, 1; 4)–(VII, 1; 7) · *Cauchy–Riemann equations*
> Нехай $f:\Omega\to F$ $\mathbb R$-диференційовне в $a$. Рівносильні:
> 1. $f$ $\mathbb C$-диференційовне в $a$;
> 2. $f'(a)(i\vec X)=i\,f'(a)\vec X$ для всіх $\vec X$;
> 3. у координатах $z_j=x_j+iy_j$: $\dfrac{\partial f}{\partial y_j}=i\dfrac{\partial f}{\partial x_j}$, $j=1,\dots,n$;
> 4. для $f=P+iQ$: $\dfrac{\partial P}{\partial x_j}=\dfrac{\partial Q}{\partial y_j}$, $\dfrac{\partial P}{\partial y_j}=-\dfrac{\partial Q}{\partial x_j}$.
>
> Тоді $\dfrac{\partial f}{\partial z_j}=\dfrac{\partial f}{\partial x_j}=-i\dfrac{\partial f}{\partial y_j}$.
>
> *Спирається на:* [[#^thm-1|теорема 1]] · [[an.03.03 Derivative of a map between affine spaces#^def-total|похідне відображення]]

^cor-cr

> [!proof]- Доведення
> 1⇔2 — теорема 1 для $L=f'(a)$. 2⇔3 — теорема 1 для базису: $f'(a)\vec e_j=\frac{\partial f}{\partial x_j}$, $f'(a)(i\vec e_j)=\frac{\partial f}{\partial y_j}$. 3⇔4 — дійсна й уявна частини: $P_y+iQ_y=i(P_x+iQ_x)=-Q_x+iP_x$. ∎

^proof-cr

> [!gap] Самих рівнянь у точці мало
> $f(z)=z^5/|z|^4$, $f(0)=0$. Уздовж осей $f(x)=x$, $f(iy)=iy$, тож умови Коші — Рімана в нулі виконано. Але вздовж бісектриси $\frac{f(z)}z=-1$, а вздовж осі — $1$: похідної немає. Пропущено умову «$f$ $\mathbb R$-диференційовна». Її забезпечують, наприклад, неперервні частинні похідні — [[an.03.05 Mean value inequality#^thm-c1-partials|теорема з гл. III]]. Тест `test_counterexample_cauchy_riemann_at_a_point`.

^gap-differentiable

![[an.07.01-grid.webp]]

> [!cor] Наслідки 4 і 5 · с. 328 · *Rigidity*
> Нехай $\Omega$ зв'язна, $f:\Omega\to\mathbb C$ $\mathbb C$-диференційовна. Якщо $\operatorname{Re}f$ стала або $|f|$ стала, то $f$ стала.
>
> *Спирається на:* [[#^cor-cr|умови Коші — Рімана]] · [[an.03.05 Mean value inequality#^cor-linear|нульова похідна на зв'язній множині]]

^cor-constant

> [!proof]- Доведення
> 1. **$P$ стала:** $D_{i\vec X}P=-D_{\vec X}Q$, отже, $Q'=0$, $Q$ стала — *$\Omega$ зв'язна*.
> 2. **$|f|$ стала:** диференціюємо $P^2+Q^2$ уздовж $\vec X$ і вздовж $i\vec X$:
> $$P\,D_{\vec X}P-Q\,D_{i\vec X}P=0,\qquad Q\,D_{\vec X}P+P\,D_{i\vec X}P=0.$$
> Визначник системи — $P^2+Q^2=|f|^2$. Якщо він нуль, то $f=0$. Інакше обидві похідні $P$ нульові, і $P$ стала — *пункт 1*. ∎

^proof-constant

Геометрично: $f'(a)$ — або нуль, або поворот із розтягом, тобто заповнює всю площину. На пряму чи на коло він не вміщається. Дійсні функції так не скуті: $x+iy\mapsto x$ має сталу (нульову) уявну частину й не стала.

### Символи $\partial/\partial z$ і $\partial/\partial\bar z$ (с. 329–330)

> [!def] Похідні за $z$ і $\bar z$ · с. 329, (VII, 1; 11) · *Wirtinger derivatives* → [[Wirtinger derivatives]]
> Для $\mathbb R$-диференційовного $f$:
> $$\frac{\partial f}{\partial z_j}=\frac12\Bigl(\frac{\partial f}{\partial x_j}-i\frac{\partial f}{\partial y_j}\Bigr),\qquad \frac{\partial f}{\partial\bar z_j}=\frac12\Bigl(\frac{\partial f}{\partial x_j}+i\frac{\partial f}{\partial y_j}\Bigr).$$
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-total|похідне відображення]] · [[#^prop-split|розклад $\alpha z+\beta\bar z$]]

^def-wirtinger

Змінних $z$ і $\bar z$ незалежно міняти не можна, тож це не частинні похідні в буквальному сенсі, а **позначення**. Звідки воно: $dx=\frac{dz+d\bar z}2$, $dy=\frac{dz-d\bar z}{2i}$ підставляємо в $df=f_x\,dx+f_y\,dy$ і збираємо коефіцієнти:

$$df=\sum_j\Bigl(\frac{\partial f}{\partial z_j}\,dz_j+\frac{\partial f}{\partial\bar z_j}\,d\bar z_j\Bigr).$$

Це і є $\alpha z+\beta\bar z$: $\alpha=\frac{\partial f}{\partial z}$, $\beta=\frac{\partial f}{\partial\bar z}$. Правила звичні: сума, добуток, $\frac{\partial\bar z}{\partial z}=0$, $\frac{\partial z}{\partial z}=1$. На практиці $f$ записують через $z$ і $\bar z$ й диференціюють так, ніби це дві різні літери.

> [!cor] Наслідок 6 · с. 330, (VII, 1; 13) · *The equation $\partial f/\partial\bar z=0$*
> $\mathbb R$-диференційовне $f$ є $\mathbb C$-диференційовним ⇔ $\dfrac{\partial f}{\partial\bar z_j}=0$ для всіх $j$. Тоді $\dfrac{\partial f}{\partial z_j}$ — звичайна комплексна похідна.
>
> *Спирається на:* [[#^def-wirtinger|означення]] · [[#^cor-cr|умови Коші — Рімана]]

^cor-dbar

Тобто «$f$ не залежить від $\bar z$». Наприклад, $|z|^2=z\bar z$ має $\frac{\partial}{\partial\bar z}=z$ і диференційовна над $\mathbb C$ лише в нулі. Тести `test_cor6_dbar`, `test_counterexample_square_modulus`.

> [!thm] Теорема 2 · с. 330, (VII, 1; 14) · *Exterior derivative in complex coordinates*
> Для $\mathbb R$-диференційовної форми $\omega$ на $\Omega\subset\mathbb C^n$:
> $$d\omega=\sum_j\Bigl(dz_j\wedge\frac{\partial\omega}{\partial z_j}+d\bar z_j\wedge\frac{\partial\omega}{\partial\bar z_j}\Bigr).$$
>
> *Спирається на:* [[an.06.04 Coboundary (exterior derivative)#^def-d|зовнішня похідна]] · [[#^def-wirtinger|означення]]

^thm-2

> [!proof]- Доведення
> У формулу $d\omega=\sum\bigl(dx_j\wedge\frac{\partial\omega}{\partial x_j}+dy_j\wedge\frac{\partial\omega}{\partial y_j}\bigr)$ підставляємо $dx_j,dy_j$ через $dz_j,d\bar z_j$ і $\frac{\partial\omega}{\partial x_j}=\frac{\partial\omega}{\partial z_j}+\frac{\partial\omega}{\partial\bar z_j}$, $\frac{\partial\omega}{\partial y_j}=i\bigl(\frac{\partial\omega}{\partial z_j}-\frac{\partial\omega}{\partial\bar z_j}\bigr)$. Мішані доданки $dz_j\wedge\frac{\partial\omega}{\partial\bar z_j}$ мають коефіцієнт $\frac12-\frac12=0$. ∎ Тест `test_thm2_exterior_derivative`.

^proof-2

Уже видно, навіщо це. Для $\omega=f\,dz$ і голоморфної $f$: $d\omega=\frac{\partial f}{\partial\bar z}\,d\bar z\wedge dz=0$. Форма **замкнена**, і до неї можна застосувати весь §06.08. Це і буде теорема Коші в наступному параграфі.

### Гармонічні функції (с. 330–332)

> [!thm] Теорема 3 · с. 330–331, (VII, 1; 16) · *Holomorphic implies harmonic*
> Якщо $f$ двічі $\mathbb R$-диференційовна і $\mathbb C$-диференційовна, то $\Delta f=0$. Для $f=P+iQ$ функції $P$ і $Q$ теж гармонічні.
>
> *Спирається на:* [[#^cor-dbar|наслідок 6]]

^thm-3

> [!proof]- Доведення
> $\Delta=4\sum_j\dfrac{\partial}{\partial z_j}\dfrac{\partial}{\partial\bar z_j}$ — *$(\partial_x-i\partial_y)(\partial_x+i\partial_y)=\partial_x^2+\partial_y^2$, бо змішані похідні [[an.03.06 Higher-order derivatives#^thm-schwarz|рівні]]*. Перша ж дія дає нуль. $\Delta$ дійсний, тому $\Delta P+i\Delta Q=0$ розпадається. ∎ Тест `test_thm3_harmonic`; Lean: `Atlas.An0701.laplace_factor`.

^proof-3

Лапласіан розклався на два множники першого порядку. Так само Дірак шукав «корінь» із рівняння другого порядку.

> [!thm] Теорема 4 · с. 331–332 · *Harmonic conjugate*
> Нехай $\Omega\subset\mathbb C$ однозв'язна, $P:\Omega\to\mathbb R$ класу $C^2$, $\Delta P=0$. Тоді існує $\mathbb C$-диференційовна $f$ з $\operatorname{Re}f=P$. На зв'язній $\Omega$ функція $Q=\operatorname{Im}f$ визначена з точністю до сталої. $Q$ називають **спряженою гармонічною** до $P$.
>
> *Спирається на:* [[an.06.08 Applications of forms to algebraic topology#^thm-59|теорема 59: замкнена 1-форма на однозв'язній точна]] · [[#^cor-cr|умови Коші — Рімана]]

^thm-4

> [!proof]- Доведення
> 1. **Чого хочемо:** $Q_x=-P_y$, $Q_y=P_x$, тобто $dQ=\omega$, де $\omega=-P_y\,dx+P_x\,dy$.
> 2. **$\omega$ замкнена:** $d\omega=(P_{xx}+P_{yy})\,dx\wedge dy=0$ — *$P$ гармонічна*.
> 3. **$\omega$ точна** — *$\Omega$ однозв'язна*. Отже, $Q$ існує, класу $C^2$, і $f=P+iQ$ задовольняє умови Коші — Рімана.
> 4. **Єдиність:** різниця двох $Q$ має нульову похідну. ∎ Тест `test_thm4_conjugate`.

^proof-4

Лінії рівня $P$ і $Q$ перетинаються під прямим кутом: $\operatorname{grad}Q$ — це $\operatorname{grad}P$, повернутий на $90°$. Якщо $P$ — потенціал течії, то $Q$ — функція течії, а її лінії рівня — траєкторії. Якщо $P$ — електричний потенціал, лінії $Q$ — силові.

> [!gap] Дірка псує справу
> $P=\ln|z|$ гармонічна на $\mathbb C\setminus0$. Спряжена до неї — $\arg z$, яка після обходу нуля зростає на $2\pi$. Однозначної $f$ немає; локально це $\log z$. Але дірка не завжди заважає: $\operatorname{Re}\frac1z$ має спряжену. Заважає ненульовий **період** $\oint dQ$, лишок із [[an.06.08 Applications of forms to algebraic topology#^thm-64|теореми 64]]. Тест `test_thm4_needs_simply_connected`.

^gap-hole

![[an.07.01-conjugate.webp]]

> [!gap] У $\mathbb C^n$, $n\ge2$, теорема хибна
> Автор пише це без прикладу. Ось він: $P=|z_1|^2-|z_2|^2$. $\Delta P=4-4=0$. Але якби $P=\operatorname{Re}f=\frac{f+\bar f}2$, то кожна похідна $\frac{\partial^2P}{\partial z_j\partial\bar z_k}$ була б нулем, а тут $\frac{\partial^2P}{\partial z_1\partial\bar z_1}=1$. Умов замало: потрібні всі $n^2$ рівнянь, а не одна їхня сума. Тест `test_thm4_fails_in_two_variables`.

^gap-many-variables

> [!verify] с. 325–332
> 1. (VII, 1; 6₂): $D_{i\vec X}P=-D_{\vec X}Q$; друга половина, $D_{i\vec X}Q=D_{\vec X}P$, — та сама формула, застосована до $i\vec X$.
> 2. С. 328, наслідок 5: «на зв'язній множині $\Omega$» — потрібна ще й **відкрита**.
> 3. С. 330, теорема 3: «двічі $\mathbb R$-диференційовна» — зайва умова, як сказано в зауваженні на с. 331: це випливе з теореми 10.
> 4. (VII, 1; 14): множники $dz_j$ стоять **ліворуч**.

^verify-p325

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| Коші — Ріман ⇒ $\mathbb C$-диф. | $f$ $\mathbb R$-диференційовна | $z^5/\lvert z\rvert^4$ у нулі |
| $\mathbb R$-диф. ⇒ $\mathbb C$-диф. | $\partial f/\partial\bar z=0$ | $\bar z$ — ніде |
| $\lvert f\rvert$ стала ⇒ $f$ стала | $\Omega$ зв'язна | дві різні сталі на двох кругах |
| $\lvert f\rvert$ стала ⇒ $f$ стала | $f$ $\mathbb C$-диференційовна | $z/\lvert z\rvert$ |
| $P$ гармонічна ⇒ $P=\operatorname{Re}f$ | $\Omega$ однозв'язна | $\ln\lvert z\rvert$ на $\mathbb C\setminus0$ |
| те саме | $n=1$ | $\lvert z_1\rvert^2-\lvert z_2\rvert^2$ |

## Застосування

### Фізика

> [!app] Плоскі поля
> Електростатика між довгими провідниками, усталена теплопровідність, течія без завихрень — усе це одне рівняння $\Delta P=0$. Кожна $\mathbb C$-диференційовна функція дає готовий розв'язок, а заміна змінних $z\mapsto g(z)$ переносить його в нову область. [[#^task-wing|Задача 1]].

> [!app] Квантовий ефект Холла
> Стани найнижчого рівня в магнітному полі — це голоморфні функції. На цьому Лафлін побудував свою хвильову функцію для дробового ефекту. [[#^task-landau|Задача 2]].

### Машинне навчання

> [!app] Градієнт за комплексним параметром
> Функція втрат дійсна, тому над $\mathbb C$ вона не диференційовна, якщо не стала (наслідок 4 для $\operatorname{Im}L=0$). Спускаються вздовж $\frac{\partial L}{\partial\bar z}$: з $dL=2\operatorname{Re}\bigl(\overline{\tfrac{\partial L}{\partial\bar z}}\,dz\bigr)$ видно, що саме в цей бік $L$ росте найшвидше. PyTorch і JAX розходяться на спряження: перша дає напрям спуску готовим, у другій градієнт треба спрягти. [[#^task-retrieval|Задача 3]].

> [!app] Нейромережі для двовимірних рівнянь
> Мережа, яка обчислює голоморфну функцію, автоматично дає гармонічну дійсну частину. Рівняння Лапласа виконано точно, у функції втрат лишаються тільки межові умови.

### Геометрія й графіка

> [!app] Карти й текстури
> Розгортка поверхні на площину без спотворення кутів — задача на $\frac{\partial f}{\partial\bar z}\approx0$. Так накладають текстури на 3D-моделі й розгортають кору мозку. Відношення $\mu=\frac{\partial f/\partial\bar z}{\partial f/\partial z}$ — стандартна міра спотворення. [[#^task-maps|Задача 4]].

### Обробка сигналів

> [!app] Аналітичний сигнал
> До дійсного сигналу додають уявну частину — граничне значення спряженої гармонічної (перетворення Гільберта). Модуль дає обвідну, кут — миттєву фазу. Так демодулюють радіо й аналізують ритми мозку.

## Термінологія

| uk | en | ru (переклад Шварца) |
|---|---|---|
| ℂ-диференційовна | complex differentiable | ℂ-дифференцируемая |
| умови Коші — Рімана | Cauchy–Riemann equations | условия Коши — Римана |
| похідні за $z$ і $\bar z$ | Wirtinger derivatives | — (у автора «символы») |
| гармонічна функція | harmonic function | гармоническая функция |
| спряжені гармонічні функції | harmonic conjugates | сопряжённые гармонические функции |
| конформне відображення | conformal map | конформное отображение |

> [!verify] Термінологія
> С. 325–332. $D_{\vec X}P$ — похідна вздовж вектора; $P,Q$ — дійсна й уявна частини.

^verify-terms

## Код і тести

- `src/mathkit/core/complex_diff.py`:
  - `wirtinger`, `split`, `laplacian`, `conjugate_harmonic`; `Wing`;
  - `landau_density`, `lowering`; `mercator`, `tissot`; `coded_masks`, `intensities`, `retrieval_gradient`, `wirtinger_flow`, `align`.
- Тести: `tests/theorems/test_an_07_01_cauchy_riemann.py`.
- Рисунки: `src/mathkit/figures/analysis/an_07_cauchy_riemann.py` (7, з них 5 анімацій).

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch07/CauchyRiemann.lean`
> - теорема 1: `Atlas.An0701.complex_linear`; наслідок 1: `Atlas.An0701.differentiable_iff`;
> - розклад: `Atlas.An0701.split_det`; множники лапласіана: `Atlas.An0701.laplace_factor`;
> - наслідок 5, система: `Atlas.An0701.constant_modulus`; задача 3: `Atlas.An0701.steepest`.

## Вправи

**1.** Де $\mathbb C$-диференційовна функція $f(z)=z^2\bar z$?

> [!solution]-
> $\frac{\partial f}{\partial\bar z}=z^2$, нуль лише в $z=0$. Там $f'(0)=2z\bar z|_0=0$. ∎

**2.** Знайдіть усі голоморфні $f$ на $\mathbb C$ з $\operatorname{Re}f=x^3-3xy^2+2y$.

> [!solution]-
> $x^3-3xy^2=\operatorname{Re}z^3$, $2y=\operatorname{Re}(-2iz)$. $f=z^3-2iz+ic$, $c\in\mathbb R$. ∎

**3.** Запишіть умови Коші — Рімана в полярних координатах.

> [!solution]-
> Для $f(re^{i\varphi})$: $\frac{\partial f}{\partial r}=f'(z)e^{i\varphi}$, $\frac{\partial f}{\partial\varphi}=f'(z)\,ire^{i\varphi}$. Отже, $\frac{\partial f}{\partial\varphi}=ir\frac{\partial f}{\partial r}$, тобто $rP_r=Q_\varphi$, $rQ_r=-P_\varphi$. ∎

**4.** Нехай $f$ голоморфна й двічі диференційовна. Доведіть $\Delta|f|^2=4|f'|^2$.

> [!solution]-
> $\Delta(f\bar f)=4\frac{\partial}{\partial z}\bigl(f\,\frac{\partial\bar f}{\partial\bar z}\bigr)=4\frac{\partial f}{\partial z}\overline{\frac{\partial f}{\partial z}}$ — *$\frac{\partial f}{\partial\bar z}=0$, $\frac{\partial\bar f}{\partial z}=0$*. ∎ Наслідок 5 звідси видно одразу.

**5.** Нехай $f$ голоморфна й $f(z)$ лежить на параболі $\operatorname{Im}w=(\operatorname{Re}w)^2$ для всіх $z$ зв'язної $\Omega$. Доведіть, що $f$ стала.

> [!solution]-
> Образ $f'(z)$ лежить у дотичній прямій до параболи. $\mathbb C$-лінійне відображення з образом, меншим за площину, нульове. ∎

## Задачі

### Задача 1. Чому літак летить

Відображення $z=\zeta+\frac1\zeta$ переводить коло радіуса $R$, яке проходить через точку $\zeta=1$, у профіль крила з гострою задньою кромкою. Нехай центр кола $c$, $\beta=\arcsin\frac{\operatorname{Im}c}R$, потік набігає зі швидкістю $1$ під кутом атаки $\alpha$. Течія без завихрень має комплексний потенціал
$$W(\zeta)=e^{-i\alpha}(\zeta-c)+\frac{e^{i\alpha}R^2}{\zeta-c}+\frac{i\Gamma}{2\pi}\log(\zeta-c).$$
а) Перевірте, що профіль — лінія течії. б) Чому $\Gamma$ не визначено і як його вибирає природа? в) Знайдіть підіймальну силу.

> [!solution]- Розв'язок
> 1. **а)** На колі $\zeta-c=Re^{it}$: перші два доданки дають $2R\cos(t-\alpha)$, третій — $\frac{i\Gamma}{2\pi}\ln R-\frac{\Gamma t}{2\pi}$. Уявна частина стала, а функція течії — саме вона.
> 2. **б)** Область навколо крила має дірку, тому [[#^gap-hole|потенціал може бути неоднозначним]]: $\log$ додає період $-\Gamma$. Для кожного $\Gamma$ рівняння виконано. Швидкість у площині $z$ — спряжена до $\frac{W'(\zeta)}{1-1/\zeta^2}$, на гострій кромці $\zeta=1$ знаменник нульовий. Щоб швидкість лишилася скінченною, потрібно $W'(1)=0$ (**умова Кутти**; за неї відповідає в'язкість). З $1-c=Re^{-i\beta}$:
> $$\Gamma=4\pi R\sin(\alpha+\beta).$$
> 3. **в) Сила.** Тиск за Бернуллі: $p=\frac\rho2(1-|v|^2)$. Числове інтегрування по профілю дає силу, перпендикулярну до потоку й рівну $\rho U\Gamma$ з похибкою менше $0{,}2\%$. Це теорема Жуковського; точно вона вийде з лишків у §07.04.
>
> **Відповідь:** $F=\rho U\Gamma=4\pi R\rho U^2\sin(\alpha+\beta)$. Більший кут атаки або більша кривина — більша сила; для пласкої пластини ($c=0$) коефіцієнт підіймальної сили $2\pi\sin\alpha$, добре відоме інженерам число.
>
> **Міф.** Часто пишуть: «верхній потік має довший шлях, тож мусить летіти швидше, щоб зустрітися з нижнім». На рисунку видно, що вони **не** зустрічаються: верхні частинки приходять до кромки набагато раніше. Швидкість зверху більша через циркуляцію, а не через «побачення». Тести `test_task_wing`, `test_task_wing_upper_particles_win`.
>
> ![[an.07.01-wing.webp]]

^task-wing

### Задача 2. Електрони, що вміють лише голоморфне

Електрон у площині, магнітне поле перпендикулярне. У магнітних одиницях довжини $\ell=\sqrt{\hbar/eB}$ енергія дорівнює $\hbar\omega\,(a^+a+\frac12)$, де $a=\sqrt2\bigl(\frac{\partial}{\partial\bar z}+\frac z4\bigr)$, а $a^+$ — спряжений оператор. а) Опишіть усі стани найменшої енергії. б) Скільки електронів поміщається на цьому рівні на одиницю площі?

> [!solution]- Розв'язок
> 1. **а)** $\langle\psi,a^+a\psi\rangle=\|a\psi\|^2\ge0$, тож найменша енергія $\frac12\hbar\omega$ — рівно там, де $a\psi=0$. Шукаємо $\psi=f\,e^{-|z|^2/4}$. $\frac{\partial}{\partial\bar z}e^{-z\bar z/4}=-\frac z4e^{-z\bar z/4}$, отже,
> $$a\psi=\sqrt2\,\frac{\partial f}{\partial\bar z}\,e^{-|z|^2/4}.$$
> Умова $a\psi=0$ — це **рівняння Коші — Рімана**. Стани: будь-яка голоморфна $f$, помножена на гаусіан (аби лише $\psi$ була квадратично інтегровною).
> 2. **б)** Базис: $\psi_m\propto z^me^{-|z|^2/4}$ — *$z^m$ з різними $m$ ортогональні, бо фаза обертається різну кількість разів*. $|\psi_m|^2=\frac1{2\pi m!}\bigl(\frac{r^2}2\bigr)^me^{-r^2/2}$, кільце радіуса $r=\sqrt{2m}$. Сума за всіма $m$ — ряд експоненти:
> $$\sum_{m\ge0}|\psi_m|^2=\frac1{2\pi}.$$
> Густина стала. У звичайних одиницях $\frac1{2\pi\ell^2}=\frac{eB}h$: один стан на квант магнітного потоку.
>
> **Відповідь:** $f(z)\,e^{-|z|^2/4}$ з голоморфною $f$; $\frac{eB}h$, для $B=10$ Тл — $2{,}4\cdot10^{11}$ на см². Якщо заповнено рівно один рівень, провідність Холла — $\frac{e^2}h$, те саме ціле число з [[an.06.08 Applications of forms to algebraic topology#^task-chern|задачі про число Черна]]. Нулі $f$ — вихори, по одному на квант потоку. Тест `test_task_landau`; незалежно, `test_task_landau_lattice`: рівень знайдено чисельно з рівняння Шредінгера на сітці.
>
> ![[an.07.01-landau.webp]]

^task-landau

### Задача 3. Фотоапарат, що не бачить фази

Рентген або лазер проходить крізь об'єкт $x\in\mathbb C^n$, камера вдалині записує лише інтенсивності $y_k=|\langle a_k,x\rangle|^2$. Фаза втрачена. Маємо кілька знімків із різними відомими масками. Відновіть $x$.

> [!solution]- Розв'язок
> 1. **Втрати:** $L(z)=\frac12\sum_k\bigl(|\langle a_k,z\rangle|^2-y_k\bigr)^2$, дійсна функція комплексних змінних.
> 2. **Похідна.** $|\langle a_k,z\rangle|^2=\langle a_k,z\rangle\overline{\langle a_k,z\rangle}$. За $\bar z$ диференціюємо лише другий множник:
> $$\frac{\partial L}{\partial\bar z}=\sum_k\bigl(|\langle a_k,z\rangle|^2-y_k\bigr)\langle a_k,z\rangle\,a_k .$$
> Один рядок. У дійсних координатах вийшло б дві сторінки.
> 3. **Чому спускатися вздовж неї.** $L$ дійсна, тому $\frac{\partial L}{\partial z}=\overline{\frac{\partial L}{\partial\bar z}}$ і $dL=2\operatorname{Re}\langle\frac{\partial L}{\partial\bar z},dz\rangle$. За Коші — Буняковським зростання найбільше, коли $dz$ паралельний $\frac{\partial L}{\partial\bar z}$.
> 4. **Старт.** Функція неопукла. Початкове $z$ — головний власний вектор матриці $\sum y_ka_ka_k^*$: у середньому він дивиться вздовж $x$.
> 5. **Чого не відновити.** $x$ і $e^{i\varphi}x$ дають однакові знімки. Спільна фаза губиться завжди.
>
> **Відповідь:** спуск $z\leftarrow z-\mu\frac{\partial L}{\partial\bar z}$, відомий як *Wirtinger flow*. На рисунку $64\times64=4096$ комплексних чисел відновлено з восьми знімків за $250$ кроків. Так отримують зображення вірусів і мікросхем рентгеном, для якого немає лінз. Тест `test_task_retrieval`; Lean: `Atlas.An0701.steepest`.
>
> ![[an.07.01-retrieval.svg]]

^task-retrieval

### Задача 4. Карта, на якій компас не бреше

Циліндрична карта ставить точку з довготою $\lambda$ і широтою $\varphi$ в $(\lambda,\,g(\varphi))$. а) За якої $g$ карта зберігає кути? б) Наскільки спотворює кути карта «широта й довгота як є»? в) Чому онлайн-карти обриваються на широті $85{,}05°$?

> [!solution]- Розв'язок
> 1. **Розтяги.** Паралель на глобусі коротша за екватор у $\cos\varphi$ разів, а на карті такої ж довжини: розтяг $k=\frac1{\cos\varphi}$. Уздовж меридіана — $h=g'(\varphi)$. Осі перпендикулярні, тож похідна — діагональна матриця, $\alpha=\frac{k+h}2$, $|\beta|=\frac{|k-h|}2$.
> 2. **а)** $\beta=0$ ⇔ $g'(\varphi)=\frac1{\cos\varphi}$. Диференціальне рівняння з розділеними змінними, $g(0)=0$:
> $$g(\varphi)=\ln\operatorname{tg}\Bigl(\frac\pi4+\frac\varphi2\Bigr).$$
> Це карта Меркатора, 1569 рік. Він склав її таблицею, додаючи малі кроки: логарифмів ще не винайшли.
> 3. **б)** $g=\varphi$: $\Bigl|\frac\beta\alpha\Bigr|=\frac{1-\cos\varphi}{1+\cos\varphi}=\operatorname{tg}^2\frac\varphi2$. На широті $60°$ — $\frac13$: кружечок стає еліпсом з осями $2:1$.
> 4. **в)** Ширина карти $2\pi$. Щоб вона була квадратною, потрібно $g(\varphi)=\pi$, тобто $\varphi=2\operatorname{arctg}e^\pi-\frac\pi2=85{,}05°$. Квадрат зручно ділити на плитки начетверо.
>
> **Відповідь:** Меркатор; $\operatorname{tg}^2\frac\varphi2$; щоб карта була квадратом. Ціна кутів — площі: на широті Києва ($50{,}45°$) довжини завищено в $1{,}57$ раза, площі — у $2{,}5$. Лінія сталого курсу на Меркаторі пряма: вона перетинає всі меридіани під одним кутом, а кути збережено. Тест `test_task_maps`.
>
> ![[an.07.01-maps.svg]]

^task-maps

## Перевірка

- [ ] Формули зі скану: [[#^verify-p325|с. 325–332]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-1|теорема 1]], [[#^proof-cr|Коші — Ріман]], [[#^proof-constant|наслідки 4–5]], [[#^proof-2|теорема 2]], [[#^proof-3|3]], [[#^proof-4|4]].
- [ ] Наше: [[#^prop-split|розклад $\alpha z+\beta\bar z$]], три контрприклади.
- [ ] Вправи 1–5, задачі 1–4 (наші).

## Відкриті питання

- #q Теорема Жуковського точно, через лишки, — у §07.04.
- #q Теорема 10 (одна похідна ⇒ всі похідні) — у §07.02. Чи можна обійтися без неперервності похідної (Гурса)?
