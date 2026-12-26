---
type: section
node: al.08.02
src: "vinberg с. 346–353"
created: 2026-12-26
tags: [section]
---

# §08.02 Тензорна алгебра векторного простору

*The tensor algebra of a vector space* · 8. Тензорна алгебра · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.08.01 Tensor product of vector spaces|§08.01]]

Джерело: Вінберг, «Курс алгебры», гл. 8 §2, с. 346–353. Сторінки: `uv run mathkit pages vinberg 346 353`.

> [!en] In a nutshell
> For an $n$-dimensional $V$, a **tensor of type $(p,q)$** is an element of $T^p_q(V)=V^{\otimes p}\otimes(V^*)^{\otimes q}$. Vectors, linear functions, operators, bilinear forms and algebra structures are tensors of types $(1,0)$, $(0,1)$, $(1,1)$, $(0,2)$, $(1,2)$.
> - Two basic operations: the **tensor product** and the **contraction** $x\otimes\alpha\mapsto\alpha(x)$. Trace, $\mathcal Ax$, $\mathcal{AB}$ and $\alpha(x,y)$ are all contractions.
> - In coordinates there are $n^{p+q}$ numbers $T^{i_1\dots i_p}_{j_1\dots j_q}$, with the Einstein summation convention. Only an upper index may be contracted with a lower one.
> - A Euclidean structure is a metric tensor $g_{jk}$; it **lowers and raises indices**.
> - The **tensor algebra** $T(V)=\bigoplus_pT^p(V)$ is graded, associative and unital: polynomials in non-commuting variables. Any linear map from $V$ into an associative algebra extends uniquely to $T(V)$.

## Навіщо цей розділ

Матриця $2\times2$ — це оператор, білінійна функція чи пара векторів? Самі числа не скажуть. Відповідь видно лише тоді, коли міняємо базис: оператор переходить у $C^{-1}AC$, а білінійна функція — у $C^\top AC$. **Тип тензора** — це точний запис того, як об'єкт пов'язаний з $V$.

Мова тензорів дає три зручності:
1. Одна операція — згортка — замінює слід, множення матриць, застосування оператора й обчислення форми.
2. Індексні формули самі себе перевіряють: якщо верхні й нижні індекси збігаються, вираз не залежить від базису.
3. Тензори всіх степенів утворюють одну алгебру $T(V)$. З неї фактором отримають симетричну алгебру (§08.03) і зовнішню (§08.04).

У програмуванні ви користуєтеся цією мовою щодня: `einsum` — це символіка Ейнштейна.

## Розбір

Скрізь у параграфі $\dim V=n<\infty$.

### Тензори типу $(p,q)$ (с. 346–347)

> [!def] Тензор типу $(p,q)$ · с. 346, (30)–(31) · *Tensor of type $(p,q)$*
> $$T^p_q(V)=\underbrace{V\otimes\dots\otimes V}_p\otimes\underbrace{V^*\otimes\dots\otimes V^*}_q,\qquad T^0_0(V)=K.$$
> Елементи цього простору — **тензори типу $(p,q)$** на $V$. При цьому $\dim T^p_q(V)=n^{p+q}$ і
> $$T^0_q(V)=\operatorname{Hom}(\underbrace{V,\dots,V}_q;K),\qquad T^1_q(V)=\operatorname{Hom}(\underbrace{V,\dots,V}_q;V).$$
>
> *Спирається на:* [[al.08.01 Tensor product of vector spaces#^def-1|тензорний добуток]] · [[al.08.01 Tensor product of vector spaces#^thm-canonical|ізоморфізми (24)–(25)]] · [[al.05.03 The dual space#^def-dual|спряжений простір]]

^def-tensor

| Тип | Об'єкт | Координати |
|---|---|---|
| $(0,0)$ | число | $c$ |
| $(1,0)$ | вектор | $x^i$ |
| $(0,1)$ | лінійна функція | $\alpha_j$ |
| $(1,1)$ | лінійний оператор | $\mathcal A^i_j$ |
| $(0,2)$ | білінійна функція | $\alpha_{ij}$ |
| $(1,2)$ | білінійна операція, тобто структура алгебри | $c^k_{ij}$ |

Останній рядок — це [[al.01.07 Algebras#^thm-structure-constants|структурні сталі]]: координати множення як тензора.

> [!def] Множення тензорів · с. 347 · *Tensor multiplication*
> Білінійна операція $\otimes\colon T^p_q(V)\times T^r_s(V)\to T^{p+r}_{q+s}(V)$ на розкладних елементах визначається так: вектори ставимо наперед, функції — після них, не змінюючи порядку всередині кожної групи:
> $$(x_1\otimes..\otimes x_p\otimes\alpha_1\otimes..\otimes\alpha_q)\otimes(x_{p+1}\otimes..\otimes x_{p+r}\otimes\alpha_{q+1}\otimes..\otimes\alpha_{q+s})=x_1\otimes..\otimes x_{p+r}\otimes\alpha_1\otimes..\otimes\alpha_{q+s}.$$
>
> *Спирається на:* [[#^def-tensor|тензор]] · [[al.08.01 Tensor product of vector spaces#^prop-2|універсальність]]

^def-multiplication

**Приклад 1** (с. 347). $T^2_2(V)=(V\otimes V)\otimes(V\otimes V)^*=\operatorname L(V\otimes V)$. Множення $T^1_1\times T^1_1\to T^2_2$ — це [[al.08.01 Tensor product of vector spaces#^def-operators|тензорний добуток операторів]].

> [!proof]- Доведення
> 1. **Досить розкладних** $\mathcal A=u\otimes\alpha$, $\mathcal B=v\otimes\beta$ — *обидва добутки білінійні, а такі оператори породжують $\operatorname L(V)$*.
> 2. $(\mathcal A\otimes\mathcal B)(x\otimes y)=\mathcal Ax\otimes\mathcal By=\alpha(x)\beta(y)\,u\otimes v=\big((u\otimes v)\otimes(\alpha\otimes\beta)\big)(x\otimes y)$. ∎ Тест `test_example1_operators_product`.

^proof-example-1

### Згортка (с. 347–348)

> [!def] Згортка · с. 347–348 · *Contraction*
> При $p,q>0$ відображення $(x_1,\dots,x_p,\alpha_1,\dots,\alpha_q)\mapsto\alpha_1(x_1)\,x_2\otimes\dots\otimes x_p\otimes\alpha_2\otimes\dots\otimes\alpha_q$ полілінійне. Відповідне лінійне відображення
> $$T^p_q(V)\to T^{p-1}_{q-1}(V)$$
> називається **згорткою** за першою парою множників. Так само визначають згортку за будь-якою парою «$V$ і $V^*$». **Згорткою тензора $T$ з тензором $U$** називають згортку добутку $T\otimes U$ за вказаними індексами.
>
> *Спирається на:* [[al.08.01 Tensor product of vector spaces#^prop-2|основний принцип тензорної алгебри]]

^def-contraction

> [!thm] Приклади 2–5 · с. 348 · *Familiar operations as contractions*
> 1. Згортка оператора дорівнює його сліду.
> 2. Згортка $\mathcal A\otimes x$ (функція з $\mathcal A$, вектор $x$) дорівнює $\mathcal Ax$.
> 3. Згортка $\mathcal A\otimes\mathcal B$ за другим множником $V$ і першим $V^*$ дорівнює $\mathcal A\mathcal B$.
> 4. Згортка $\alpha\otimes x\otimes y$ за двома парами дорівнює $\alpha(x,y)$ або $\alpha(y,x)$, залежно від того, які множники з'єднати.
>
> *Спирається на:* [[#^def-contraction|згортка]] · [[al.08.01 Tensor product of vector spaces#^thm-hom|приклади 2–3 §08.01]]

^thm-contractions

> [!proof]- Доведення
> Усе лінійне за кожним тензором, тож досить розкладних $\mathcal A=u\otimes\alpha$, $\mathcal B=v\otimes\beta$.
> 1. **Слід:** при $\alpha\ne0$ оператор $x\mapsto\alpha(x)u$ нульовий на $\operatorname{Ker}\alpha$ розмірності $n-1$, а на одновимірному $V/\operatorname{Ker}\alpha$ множить на $\alpha(u)$: $\alpha(\alpha(x)u)=\alpha(u)\alpha(x)$. Отже, слід дорівнює $\alpha(u)$ — *блочно-трикутна матриця в базисі, що продовжує базис $\operatorname{Ker}\alpha$*.
> 2. **Образ:** згортка дає $\alpha(x)u=\mathcal Ax$.
> 3. **Добуток:** згортка дає $\alpha(v)\,u\otimes\beta$; вона переводить $x$ в $\alpha(v)\beta(x)u$. А $\mathcal A\mathcal Bx=\beta(x)\mathcal Av=\beta(x)\alpha(v)u$.
> 4. **Форма:** для $\alpha=\beta\otimes\gamma$ маємо $\beta(x)\gamma(y)$ або $\beta(y)\gamma(x)$. ∎ Тест `test_examples_2_to_5_contractions`; Lean: `Atlas.Al0802.contract_eq_trace`, `Atlas.Al0802.contract_mul`.

^proof-contractions

![[al.08.02-diagrams.svg]]

На діаграмах видно й нове. $\operatorname{tr}\mathcal{AB}=\operatorname{tr}\mathcal{BA}$: обидва записи — те саме кільце з двох коробок. А незалежність сліду від базису не треба доводити: згортку означено без базису.

> [!counterex] Два верхні індекси згорнути не можна
> $V\otimes V\to K$ природної згортки не має. Сума $\sum_iT^{ii}$ залежить від базису: для $T=e_1\otimes e_1$ вона дорівнює $1$, а в базисі $e_1'=2e_1$ — вже $\frac14$. Щоб «скоротити» два вектори, потрібна додаткова структура — скалярне множення. Тест `test_contracting_two_upper_indices_is_not_invariant`.

^ex-two-upper

### Координати й символіка Ейнштейна (с. 348–350)

Нехай $\{e_i\}$ — базис $V$, $\{\varepsilon^j\}$ — [[al.05.03 The dual space#^def-dual-basis|спряжений базис]]. Базисні вектори $V$ нумерують нижніми індексами, базисні функції — верхніми, а координати — навпаки. Індекс, що трапляється в добутку двічі, один раз угорі й один унизу, означає підсумовування:
$$T=T^{i_1\dots i_p}_{j_1\dots j_q}\,e_{i_1}\otimes\dots\otimes e_{i_p}\otimes\varepsilon^{j_1}\otimes\dots\otimes\varepsilon^{j_q}.\qquad\text{(32)}$$

> [!prop] Операції в координатах · с. 349–350 · *Operations in coordinates*
> - $(T\otimes U)^{i_1\dots i_{p+r}}_{j_1\dots j_{q+s}}=T^{i_1\dots i_p}_{j_1\dots j_q}\,U^{i_{p+1}\dots i_{p+r}}_{j_{q+1}\dots j_{q+s}}$;
> - згортка за першою парою: $S^{i_2\dots i_p}_{j_2\dots j_q}=T^{ki_2\dots i_p}_{kj_2\dots j_q}$;
> - зокрема $(\mathcal Ax)^i=\mathcal A^i_jx^j$, $(\mathcal{AB})^i_k=\mathcal A^i_j\mathcal B^j_k$, $\operatorname{tr}\mathcal A=\mathcal A^k_k$.
>
> *Спирається на:* [[#^def-multiplication|множення]] · [[#^def-contraction|згортка]]

^prop-coordinates

> [!proof]- Доведення
> 1. **Добуток:** перемножуємо розклади (32), множення білінійне.
> 2. **Згортка:** згортка базисного елемента $e_{i_1}\otimes\dots\otimes\varepsilon^{j_q}$ дорівнює $\delta^{j_1}_{i_1}e_{i_2}\otimes\dots\otimes\varepsilon^{j_q}$. У сумі лишаються доданки з $i_1=j_1=k$. ∎

^proof-coordinates

Вінберг не виписує закону зміни координат. Він пояснює, навіщо розрізняти верхні й нижні індекси.

> [!thm] Закон перетворення (наше доповнення) · *Transformation law*
> Нехай $(e_1',\dots,e_n')=(e_1,\dots,e_n)C$. Тоді кожен верхній індекс перетворюється матрицею $C^{-1}$, а кожен нижній — матрицею $C$:
> $$T'^{\,i_1\dots i_p}_{\,j_1\dots j_q}=(C^{-1})^{i_1}_{k_1}\cdots(C^{-1})^{i_p}_{k_p}\;C^{l_1}_{j_1}\cdots C^{l_q}_{j_q}\;T^{k_1\dots k_p}_{l_1\dots l_q}.$$
> Для $(1,1)$ це $C^{-1}AC$, для $(0,2)$ — $C^\top AC$, для $(2,0)$ — $C^{-1}A(C^{-1})^\top$.
>
> *Спирається на:* [[#^def-tensor|тензор]] · [[al.05.03 The dual space#^def-dual-basis|спряжений базис]]

^thm-transformation

> [!proof]- Доведення
> 1. **Вектори:** $e_j'=C^i_je_i$, тож $e_k=(C^{-1})^i_ke_i'$.
> 2. **Функції:** $\varepsilon^l=C^l_j\varepsilon'^{\,j}$, бо обидві частини на $e_m'$ дорівнюють $C^l_m$.
> 3. Підставляємо в (32) і збираємо коефіцієнти — *полілінійність*. ∎ Тести `test_change_of_basis_types`, `test_operations_do_not_depend_on_basis`.

^proof-transformation

![[al.08.02-variance.webp]]

> [!gap] «Тензор — це те, що перетворюється як тензор»
> У фізиці так тензор і означують: набір чисел у кожному базисі, пов'язаних законом вище. Означення Вінберга рівносильне: за (32) такий набір задає один і той самий елемент $T^p_q(V)$. Переваги безкоординатного означення видно зі згортки: її інваріантність очевидна, а в індексах потрібне обчислення $(C^{-1})^k_aC^b_k=\delta^b_a$.

^gap-physics

### Метричний тензор: спуск і підйом індексів (с. 350)

> [!def] Метричний тензор, спуск і підйом індексу · с. 350 · *Metric tensor; lowering and raising an index*
> Нехай $V$ — евклідів простір. **Метричний тензор** $g\in T^0_2(V)$ — це саме скалярне множення: $g_{jk}=(e_j,e_k)$. **Спуск** першого верхнього індексу — згортка з $g$:
> $$\widetilde T^{\,i_2\dots i_p}_{\,jj_1\dots j_q}=g_{jk}\,T^{ki_2\dots i_p}_{j_1\dots j_q}.$$
> Обернена операція — **підйом індексу**.
>
> *Спирається на:* [[#^def-contraction|згортка]] · [[al.05.05 Euclidean space#^def-euclidean|евклідів простір]]

^def-metric

Оборотність видно в ортонормованому базисі: $g_{jk}=\delta_{jk}$, і $\widetilde T^{\,i_2\dots}_{\,jj_1\dots}=T^{ji_2\dots}_{j_1\dots}$, числа не змінюються, індекс просто переїжджає. У довільному базисі підйом — це згортка з оберненою матрицею $g^{jk}$, $g^{jk}g_{kl}=\delta^j_l$.

**Приклади 10–11.** Спуск індексу вектора $u$ дає функцію $\alpha(x)=g_{jk}x^ju^k=(x,u)$. Спуск індексу оператора $\mathcal A$ дає білінійну функцію $\alpha(x,y)=g_{jk}x^j\mathcal A^k_ly^l=(x,\mathcal Ay)$. Обидва ізоморфізми ми вже мали в [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a|§06.03]].

![[al.08.02-lowering.webp]]

> [!gap] «В ортонормованих базисах різниця зникає»
> Зникає, але лише доки не виходимо за межі ортонормованих базисів. Тоді $C$ ортогональна, $C^{-1}=C^\top$, і обидва закони збігаються. Розтяг $e_1'=2e_1$ одразу повертає різницю. Градієнт функції — нижній індекс (диференціал), а крок оптимізатора — верхній. Записуючи $x\leftarrow x-\eta\nabla f$, ми мовчки користуємося стандартним скалярним множенням. Тест `test_lowering_commutes_with_orthogonal_changes_only`.

^gap-orthonormal

> [!verify] с. 346–350, (30)–(32)
> Звірте означення $T^p_q$ (у Вінберга $p$ — кількість множників $V$; в інших книгах буває навпаки), добуток у прикладі 1, приклади 2–5, (32), формули спуску. Описка: на с. 350 у поясненні згортки двічі стоїть $e_{i_r}$ — має бути $e_{i_p}$.

^verify-p346

### Прямі суми: внутрішня й зовнішня (с. 351–352)

Щоб зібрати всі $T^p(V)$ в одну алгебру, потрібна сума просторів, які ще ніде разом не лежать.

> [!def] Зовнішня пряма сума · с. 351–352, означення 2 · *External direct sum*
> $V_1\oplus\dots\oplus V_k$ — простір послідовностей $(x_1,\dots,x_k)$, $x_i\in V_i$, з покомпонентними операціями. Для нескінченної кількості доданків беруть лише **фінітні** послідовності, у яких скінченна кількість ненульових членів.
>
> *Спирається на:* [[al.05.01 Subspaces#^def-direct-sum|внутрішня пряма сума]]

^def-external-sum

**Зв'язок з внутрішньою.** Ототожнимо $x\in V_i$ з послідовністю $(0,\dots,x,\dots,0)$. Тоді зовнішня сума стає внутрішньою прямою сумою своїх підпросторів $V_i$. Навпаки, якщо $V$ розкладено у внутрішню пряму суму, то $(x_1,\dots,x_k)\mapsto x_1+\dots+x_k$ — ізоморфізм: сюр'єктивність — існування розкладу, ін'єктивність — єдиність.

> [!counterex] Попарних перетинів мало
> Для двох підпросторів єдиність розкладу рівносильна $V_1\cap V_2=0$. Для трьох це хибно. Прямі $\langle e_1\rangle$, $\langle e_2\rangle$, $\langle e_1+e_2\rangle$ на площині попарно перетинаються по нулю, але $e_1+e_2-(e_1+e_2)=0$. Потрібно $V_i\cap\sum_{j\ne i}V_j=0$. Тест `test_three_lines_not_direct`; Lean: `Atlas.Al0802.three_lines`.

^ex-three-lines

### Тензорна алгебра (с. 351–353)

> [!def] Тензорна алгебра · с. 351–352, (33) · *Tensor algebra*
> Тензори типу $(p,0)$ називаються **контраваріантними** степеня $p$; $T^p(V)=T^p_0(V)$. Простір
> $$T(V)=\bigoplus_{p=0}^\infty T^p(V)$$
> з тензорним множенням $T^p(V)\times T^q(V)\to T^{p+q}(V)$ називається **тензорною алгеброю** простору $V$. Вона [[al.05.01 Subspaces#^def-grading|градуйована]], асоціативна, її одиниця — $1\in K=T^0(V)$.
>
> Тензори типу $(0,p)$ називаються **коваріантними**; $T_p(V)=T^0_p(V)$. Алгебра $T_*(V)=\bigoplus_pT_p(V)$ — **алгебра полілінійних функцій** на $V$.
>
> *Спирається на:* [[#^def-external-sum|зовнішня пряма сума]] · [[#^def-multiplication|множення тензорів]] · [[al.01.07 Algebras#^def-algebra|алгебра]]

^def-tensor-algebra

У базисі $T(V)$ — це **слова**: $e_{i_1}\otimes\dots\otimes e_{i_p}\leftrightarrow e_{i_1}e_{i_2}\dots e_{i_p}$, а множення — дописування слів. Інакше кажучи, $T(V)$ — алгебра многочленів від $n$ змінних, що **не комутують**.

![[al.08.02-words.svg]]

> [!gap] Коли $T(V)$ комутативна
> Вінберг пише «але не комутативна». При $n\ge2$ так: $e_1\otimes e_2\ne e_2\otimes e_1$. При $n=1$ на кожному рівні одне слово, і $T(V)\cong K[x]$ — [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra|звичайні многочлени]]. Дільників нуля немає ніколи: добуток старших однорідних частин — розкладний елемент $a\otimes b\ne0$. Тести `test_eq33_associative_graded_unital`, `test_commutative_only_in_dimension_one`.

^gap-commutative

> [!thm] Множення полілінійних функцій · с. 353, (34) · *Product of multilinear functions*
> Для $\alpha\in T_p(V)$, $\beta\in T_q(V)$
> $$(\alpha\otimes\beta)(x_1,\dots,x_{p+q})=\alpha(x_1,\dots,x_p)\,\beta(x_{p+1},\dots,x_{p+q}).$$
> Крім того, $T_p(V)=T^p(V^*)$, тож $T_*(V)=T(V^*)$ — тензорна алгебра спряженого простору.
>
> *Спирається на:* [[#^def-tensor-algebra|тензорна алгебра]] · [[al.08.01 Tensor product of vector spaces#^thm-canonical|формула (22) §08.01]]

^thm-34

> [!proof]- Доведення
> Обидві частини білінійні за $(\alpha,\beta)$, тож досить $\alpha=\alpha_1\otimes\dots\otimes\alpha_p$ і $\beta=\beta_1\otimes\dots\otimes\beta_q$. Тоді за (22) обидві дорівнюють $\prod\alpha_i(x_i)\prod\beta_j(x_{p+j})$. ∎ Тест `test_eq34_product_of_multilinear_functions`.

^proof-34

**Пропускання через $T^p(V)$** (35)–(37). Кожне $p$-лінійне $\varphi\colon V\times\dots\times V\to U$ має вигляд $\varphi(x_1,\dots,x_p)=\psi(x_1\otimes\dots\otimes x_p)$ з єдиним лінійним $\psi\colon T^p(V)\to U$ — [[al.08.01 Tensor product of vector spaces#^prop-2|основний принцип]]. При $U=K$ це ізоморфізм $T_p(V)\cong(T^p(V))^*$ (38). Lean: `Atlas.Al0802.multilinear_factor`.

А ось універсальність **усієї** алгебри. Вінберг її тут не формулює, але саме вона пояснює, навіщо $T(V)$ взагалі потрібна.

> [!thm] Універсальність тензорної алгебри (наше доповнення) · *Universal property of $T(V)$*
> Нехай $A$ — асоціативна алгебра з одиницею над $K$, $f\colon V\to A$ — лінійне відображення. Тоді існує єдиний гомоморфізм алгебр з одиницею $F\colon T(V)\to A$ з $F|_V=f$, а саме
> $$F(x_1\otimes\dots\otimes x_p)=f(x_1)\cdots f(x_p).$$
>
> *Спирається на:* [[#^def-tensor-algebra|тензорна алгебра]] · [[al.08.01 Tensor product of vector spaces#^prop-2|універсальність тензорного добутку]]

^thm-universal

> [!proof]- Доведення
> 1. **Єдиність:** гомоморфізм переводить добуток у добуток, а $T(V)$ породжена $V$ і $1$. Тож формула вимушена.
> 2. **Лінійне відображення:** вираз $f(x_1)\cdots f(x_p)$ $p$-лінійний, отже, задає лінійне $F_p\colon T^p(V)\to A$ — *(37)*. Покладемо $F=F_p$ на $T^p(V)$, $F(1)=1$.
> 3. **Гомоморфізм:** $F(ab)=F(a)F(b)$ на розкладних $a$, $b$ — асоціативність $A$; далі білінійність. ∎ Тест `test_universal_property_of_tensor_algebra`; Lean: `Atlas.Al0802.lift_apply`, `Atlas.Al0802.lift_unique`.

^proof-universal

Наслідок: кожна асоціативна алгебра з одиницею, породжена образом $V$, — **факторалгебра** $T(V)$. Алгебру задають співвідношеннями. $xy=yx$ дає многочлени, $x^2=0$ для $x\in V$ — алгебру Грассмана, $x^2=(x,x)$ — алгебру Кліффорда.

> [!verify] с. 351–353, (33)–(38)
> Звірте означення 1–2, (33), (34), (38). Описка: на с. 351 у формулі $\lambda(x_1,\dots,x_k)=(x_1,\dots,x_k)$ праворуч бракує $\lambda$.

^verify-p351

## Приклади й контрприклади

| Твердження | Умова | Що ламається без неї |
|---|---|---|
| $T^1_1(V)=\operatorname L(V)$ | $\dim V<\infty$ | $\mathrm{id}$ на $K[x]$ не є скінченною сумою $u\otimes\alpha$ |
| згортка інваріантна | один індекс угорі, другий унизу | $\sum T^{ii}$ змінюється при $e_1'=2e_1$ |
| верхні й нижні індекси рівноправні | ортонормовані базиси | розтяг базису |
| спуск індексу оборотний | $g$ невироджений | $g=0$: усе переходить у нуль |
| $V_i\cap V_j=0$ ⇒ сума пряма | два доданки | три прямі на площині |
| $T(V)$ не комутативна | $n\ge2$ | $n=1$: $K[x]$ |
| нескінченна пряма сума | фінітні послідовності | інакше маємо добуток: формальні ряди, а не многочлени |

## Застосування

### ML і програмування

> [!app] `einsum` і порядок згорток
> `einsum("ij,jk->ik", A, B)` — це $\mathcal A^i_j\mathcal B^j_k$. Бібліотеки не розрізняють верхніх і нижніх індексів, тобто мовчки працюють в ортонормованому базисі. Результат згортки кількох тензорів від порядку не залежить, а **ціна** залежить дуже сильно (вправа 3). Пошук найкращого порядку для загальної мережі NP-складний; цим займаються `opt_einsum` і симулятори квантових схем.

> [!app] Увага як згортка
> Шар attention: $A_{ab}=\frac1{\sqrt d}\,g_{kl}Q^k_aK^l_b$. Скалярний добуток запитів і ключів — це згортка з метрикою $g=\delta$. Якщо вставити навчану матрицю $W_{kl}$, отримаємо білінійну увагу: метрику теж вивчають.

> [!app] Сигнатура часового ряду
> Для шляху $X\colon[0,1]\to V$ числа $S_{i_1\dots i_p}=\int_{t_1<\dots<t_p}dX^{i_1}\cdots dX^{i_p}$ складаються в елемент $S(X)$ доповненої тензорної алгебри $\prod_pT^p(V)$. **Тотожність Чена**: склеюванню шляхів відповідає добуток, $S(X*Y)=S(X)\otimes S(Y)$. Для відрізка $S=\exp(\Delta)=\sum\Delta^{\otimes p}/p!$, тож сигнатуру ламаної обчислюють множенням у $T(V)$. Вона не залежить від швидкості руху і служить ознаками для часових рядів — основа методів *rough paths* і *neural CDE*. Тести `test_signature_chen_and_reversal`, `test_signature_second_level`.

![[al.08.02-signature.webp]]

### Фізика й Scientific ML

> [!app] Тензори в механіці
> Тензор напружень $\sigma$ перетворює нормаль до площинки на силу. Закон Гука $\sigma^{ij}=C^{ijkl}\varepsilon_{kl}$ — згортка за двома парами; тензор пружності має $3^4=81$ координату, і лише симетрії залишають 21. Рівняння, записане згортками, автоматично не залежить від системи координат. Еквіваріантні мережі для молекул (e3nn, NequIP) будують шари саме з добутків і згорток: інші лінійні операції порушили б симетрію.

> [!app] Природний градієнт
> Диференціал втрат $\partial_jL$ — нижній індекс, крок $\Delta\theta^i$ — верхній. Щоб перейти від одного до іншого, потрібна метрика: $\Delta\theta^i=-\eta\,g^{ij}\partial_jL$. Якщо $g$ — матриця Фішера, це *natural gradient*, і крок не залежить від параметризації (з точністю до малих другого порядку). Звичайний градієнтний спуск бере $g=\delta$ і тому від параметризації залежить.

### CS і комбінаторика

> [!app] Вільні об'єкти
> $T(V)$ — вільна асоціативна алгебра: кожен вираз з літер і множення, без жодних скорочень. Той самий принцип — «вільний моноїд» рядків. Функція `fold` на списках — це точно універсальність: досить задати її на одній літері.

## Термінологія

| uk | en | ru (Вінберг) |
|---|---|---|
| тензор типу $(p,q)$ | tensor of type $(p,q)$ | тензор типа $(p,q)$ |
| згортка | contraction | свертка |
| координати тензора | components of a tensor | координаты тензора |
| символіка Ейнштейна | Einstein summation convention | символика Эйнштейна |
| метричний тензор | metric tensor | метрический тензор |
| спуск (підйом) індексу | lowering (raising) an index | спуск (подъем) индекса |
| контраваріантний тензор | contravariant tensor | контравариантный тензор |
| коваріантний тензор | covariant tensor | ковариантный тензор |
| внутрішня (зовнішня) пряма сума | internal (external) direct sum | внутренняя (внешняя) прямая сумма |
| фінітна послідовність | finitely supported sequence | финитная последовательность |
| тензорна алгебра | tensor algebra | тензорная алгебра |
| алгебра полілінійних функцій | algebra of multilinear functions | алгебра полилинейных функций |

> [!verify] Термінологія
> Російські терміни — зі скану с. 346–353. «Закон перетворення», «універсальність тензорної алгебри», «сигнатура шляху» — наші доповнення.

^verify-terms

## Код і тести

- `src/mathkit/core/tensors.py`:
  - координати: `change_basis`, `multiply`, `contract`, `lower`, `raise_index`, `evaluate`;
  - структурні сталі: `structure_tensor`, `trace_form`, `quaternion_product`; `chain_cost`;
  - $T(V)$ як слова: `add`, `mul`, `extend_to_algebra`; сигнатура: `tensor_exp`, `signature`, `levy_area`.
- Тести: `tests/theorems/test_al_08_02_tensor_algebra.py` (21).
- Рисунки: `src/mathkit/figures/algebra/al_08_tensor_algebra.py` (5, з них 3 анімації).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch08/TensorAlgebra.lean`
> - згортка: `Atlas.Al0802.contract_eq_trace`, `Atlas.Al0802.contract_mul`;
> - $T(V)$: `Atlas.Al0802.lift_apply`, `Atlas.Al0802.lift_unique`, `Atlas.Al0802.not_comm`;
> - (37): `Atlas.Al0802.multilinear_factor`; прямі суми: `Atlas.Al0802.three_lines`.

## Вправи

**1.** Скільки координат має тензор типу $(2,2)$ на тривимірному просторі? Яка розмірність $T^0(V)\oplus\dots\oplus T^5(V)$ при $\dim V=2$?

> [!solution]-
> $3^4=81$; $1+2+4+8+16+32=63$. ∎ Тест `test_ex_dimensions`.

**2.** Доведіть за допомогою згорток, що $\operatorname{tr}\mathcal{AB}=\operatorname{tr}\mathcal{BA}$.

> [!solution]-
> $\operatorname{tr}\mathcal{AB}=\mathcal A^i_j\mathcal B^j_i=\mathcal B^j_i\mathcal A^i_j=\operatorname{tr}\mathcal{BA}$ — множники-числа комутують, а назви індексів підсумовування неважливі. ∎

**3.** Матриці $A$, $B$, $C$ мають розміри $10\times100$, $100\times5$, $5\times50$. У якому порядку вигідніше обчислювати $ABC$?

> [!solution]-
> $(AB)C$: $10\cdot100\cdot5+10\cdot5\cdot50=7500$ множень. $A(BC)$: $100\cdot5\cdot50+10\cdot100\cdot50=75\,000$. Перший порядок у 10 разів дешевший. ∎ Тест `test_task_contraction_order`.

## Задачі

### Задача 1. Одна матриця, три тензори

У базисі $e_1,e_2$ тензор має матрицю $M=\begin{pmatrix}1&2\\0&3\end{pmatrix}$. Знайдіть його матрицю в базисі $e_1'=e_1$, $e_2'=e_1+e_2$, якщо це тензор типу а) $(1,1)$; б) $(0,2)$; в) $(2,0)$.

> [!solution]- Розв'язок
> $C=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $C^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ — *[[#^thm-transformation|закон перетворення]]*.
> 1. **а)** $C^{-1}MC=\begin{pmatrix}1&0\\0&3\end{pmatrix}$: новий базис — власний.
> 2. **б)** $C^\top MC=\begin{pmatrix}1&3\\1&6\end{pmatrix}$.
> 3. **в)** $C^{-1}M(C^{-1})^\top=\begin{pmatrix}2&-1\\-3&3\end{pmatrix}$.
>
> **Відповідь:** три різні матриці. Слід зберігся лише в а): $4$; у б) він $7$, у в) — $5$. Тест `test_task_same_matrix`.

^task-same-matrix

### Задача 2. Тензори, однакові в усіх базисах

Нехай $K$ — нескінченне поле, $n\ge1$. Які тензори типів $(0,2)$, $(2,0)$ і $(1,1)$ мають однакові координати в усіх базисах?

> [!solution]- Розв'язок
> 1. **Розтяг $e_i'=\lambda e_i$:** координати тензора типу $(p,q)$ множаться на $\lambda^{q-p}$. При $p\ne q$ візьмемо $\lambda\ne0$ з $\lambda^{q-p}\ne1$ — *таке є, бо поле нескінченне*. Отже, для $(0,2)$ і $(2,0)$ підходить лише $0$.
> 2. **Тип $(1,1)$:** потрібно $C^{-1}AC=A$, тобто $A$ комутує з усіма невиродженими $C$. Для $C=E+E_{ij}$, $i\ne j$, маємо $AE_{ij}=E_{ij}A$. Порівнюємо елементи: $a_{ii}=a_{jj}$ і $a_{ki}=0$ при $k\ne i$. Отже, $A=cE$.
>
> **Відповідь:** для $(0,2)$ і $(2,0)$ — лише нуль; для $(1,1)$ — $c\,\delta^i_j$. Тому «універсального» скалярного множення немає, а тотожний оператор є. Тест `test_task_invariant_tensors`.

^task-invariant

### Задача 3. Індекси в косому базисі

В евклідовій площині $e_1=(1,0)$, $e_2=(1,2)$. Знайдіть $g_{jk}$; спустіть індекс вектора $u=3e_1-e_2$; підніміть індекс функції $\alpha=\varepsilon^1$.

> [!solution]- Розв'язок
> 1. **Метрика:** $g=\begin{pmatrix}1&1\\1&5\end{pmatrix}$, $\ g^{-1}=\frac14\begin{pmatrix}5&-1\\-1&1\end{pmatrix}$.
> 2. **Спуск:** $u_j=g_{jk}u^k=(3-1,\ 3-5)=(2,-2)$. Перевірка: $u=(2,-2)$ у декартових координатах, $(u,e_1)=2$, $(u,e_2)=2-4=-2$.
> 3. **Підйом:** $\alpha^j=g^{jk}\alpha_k=\big(\frac54,-\frac14\big)$, тобто вектор $\frac54e_1-\frac14e_2=(1,-\frac12)$. Він ортогональний до $e_2$, а його скалярний добуток з $e_1$ дорівнює $1$ — як і має бути для $\varepsilon^1$.
>
> **Відповідь:** $u_j=(2,-2)$, $\alpha^j=(\frac54,-\frac14)$. Тест `test_task_skew_metric`.

^task-skew

### Задача 4. Форма сліду

Для алгебри зі структурними сталими $c^k_{ij}$ запишіть білінійну функцію $B(a,b)=\operatorname{tr}(L_aL_b)$, де $L_ax=ax$, через згортки. Знайдіть її матрицю для $\mathbb C$ і для кватерніонів над $\mathbb R$.

> [!solution]- Розв'язок
> 1. **Оператор множення:** $e_ie_l=c^k_{il}e_k$, тож $(L_{e_i})^k_l=c^k_{il}$.
> 2. **Згортка:** $B_{ij}=(L_{e_i})^k_l(L_{e_j})^l_k=c^k_{il}c^l_{jk}$ — тензор типу $(0,2)$, бо згорнуто дві пари.
> 3. **Асоціативна алгебра:** $L_aL_b=L_{ab}$, тож $B(a,b)=\operatorname{tr}L_{ab}$. Для $\mathbb C$: $\operatorname{tr}L_1=2$, $\operatorname{tr}L_i=0$. Для кватерніонів: $\operatorname{tr}L_1=4$, $\operatorname{tr}L_i=\operatorname{tr}L_j=\operatorname{tr}L_k=0$.
> 4. **Матриці:** добутки різних базисних елементів мають слід $0$, а квадрати уявних дорівнюють $-1$.
>
> **Відповідь:** $\operatorname{diag}(2,-2)$ і $\operatorname{diag}(4,-4,-4,-4)$. Невиродженість цієї форми в характеристиці 0 — критерій напівпростоти асоціативної алгебри. Тест `test_task_trace_form`.

^task-trace-form

### Задача 5. Замкнений контур

Обчисліть у $T(V)$ з точністю до членів степеня 2 добуток $\exp(e_1)\exp(e_2)\exp(-e_1)\exp(-e_2)$, де $\exp x=\sum x^{\otimes p}/p!$.

> [!solution]- Розв'язок
> 1. **Степінь 1:** $e_1+e_2-e_1-e_2=0$.
> 2. **Степінь 2, квадрати:** кожен множник дає $\frac12e_i^{\otimes2}$, разом $e_1^{\otimes2}+e_2^{\otimes2}$. Попарні добутки лінійних членів у порядку множників: $e_1e_2-e_1e_1-e_1e_2-e_2e_1-e_2e_2+e_1e_2$.
> 3. **Сума:** $e_1e_2-e_2e_1$.
>
> **Відповідь:** $1+(e_1\otimes e_2-e_2\otimes e_1)+\dots$. Шлях уздовж сторін одиничного квадрата повертається в початок, перший рівень сигнатури нульовий, а другий пам'ятає обведену площу. Це і є комутатор — «кривина» малого контуру. Тест `test_task_commutator_loop`.

^task-loop

## Перевірка

- [ ] Формули й формулювання зі скану: [[#^verify-p346|с. 346–350]], [[#^verify-p351|с. 351–353]], [[#^verify-terms|термінологія]].
- [ ] Доведення з книги: [[#^proof-example-1|приклад 1]], [[#^proof-contractions|приклади 2–5]], [[#^proof-coordinates|координати]], [[#^proof-34|формула (34)]].
- [ ] Наші доповнення: [[#^proof-transformation|закон перетворення]], [[#^proof-universal|універсальність $T(V)$]], [[#^gap-commutative|комутативність при $n=1$]], сигнатура шляху.
- [ ] Вправи 1–3, задачі 1–5 (наші).

## Відкриті питання

- #q Які всі тензори типу $(p,p)$, інваріантні відносно $GL(V)$? Для $p=1$ це $c\,\delta$; для $p=2$ — $a\,\delta^i_k\delta^j_l+b\,\delta^i_l\delta^j_k$. Чи завжди досить перестановок (двоїстість Шура — Вейля)?
- #q Сигнатура визначає шлях майже однозначно. Які саме шляхи вона не розрізняє?
