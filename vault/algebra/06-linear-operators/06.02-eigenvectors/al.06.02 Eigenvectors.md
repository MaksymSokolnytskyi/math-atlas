---
type: section
node: al.06.02
src: "vinberg с. 240–246"
created: 2026-12-17
tags: [section]
---

# §06.02 Власні вектори

*Eigenvectors* · 6. Лінійні оператори · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[al.06.01 The matrix of a linear operator|§06.01]]

Джерело: Вінберг, «Курс алгебры», с. 240–246. Сторінки: `uv run mathkit section al.06.02 --render`. Формули звірено з рендером сторінок.

> [!en] In a nutshell
> An **eigenvector** is a nonzero $e$ with $\mathcal Ae=\lambda e$ — a one-dimensional invariant subspace; in an eigenbasis the matrix is diagonal, "the limit of dreams".
> - **Theorem 1:** eigenvalues are exactly the roots of the **characteristic polynomial** $f_{\mathcal A}(t)=\det(t\mathcal E-\mathcal A)$; its coefficients are $(-1)^k\times$ sums of principal $k$-minors (Problem 1), so $\operatorname{tr}$ and $\det$ are basis-free. Over $\mathbb C$ an eigenvector always exists.
> - **Complexification** $V(\mathbb C)=V\oplus iV$: an imaginary eigenvalue $\lambda+i\mu$ of $\mathcal A_{\mathbb C}$ with eigenvector $x+iy$ ⇔ a real invariant plane $\langle x,y\rangle$ where $\mathcal A$ acts by $\begin{pmatrix}\lambda&\mu\\-\mu&\lambda\end{pmatrix}$ (Proposition 1). Hence (**Theorem 2**) every real operator has an invariant subspace of dimension 1 or 2.
> - **Theorem 3:** eigenspaces $V_\lambda=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)$ for distinct $\lambda$ are independent; $n$ distinct roots ⇒ eigenbasis (not conversely: $\mathcal E$).
> - **Projectors** ($\mathcal P^2=\mathcal P$) and **reflections** ($\mathcal R^2=\mathcal E$, char $\ne2$) are diagonalizable with eigenvalues $1,0$ and $1,-1$.
> - **Proposition 2:** the characteristic polynomial of a restriction divides that of the operator; so $\dim V_\lambda\le$ multiplicity of $\lambda$ (strict for $d/dx$). **Theorem 4:** an eigenbasis exists ⇔ $f_{\mathcal A}$ splits into linear factors and $\dim V_\lambda$ equals the multiplicity for every root.

## Навіщо цей розділ

Основна задача теорії операторів — вибрати базис, у якому матриця найпростіша. §06.01 показав: інваріантні підпростори дають нулі в матриці. Найменші з них — одновимірні, і їх породжують власні вектори. Якщо з них вдається скласти базис, матриця діагональна, і оператор розпадається на $n$ незалежних множень на числа. Це «межа мрій», за Вінбергом, і параграф з'ясовує, коли вона досяжна.

Тут з'являються три речі, на яких тримається вся спектральна теорія. Характеристичний многочлен зводить пошук власних значень до коренів многочлена — тут працює основна теорема алгебри. Комплексифікація пояснює, що робити з дійсним оператором, у якого немає дійсних власних значень: кожна пара $\lambda\pm i\mu$ дає інваріантну площину з поворотом-розтягом. Нарешті, порівняння двох кратностей кореня (алгебраїчної і геометричної) — точний критерій діагоналізовності; там, де він порушується, почнеться жорданова форма (§06.04).

Прикладний сенс величезний. Власні значення матриці переходу визначають стійкість лінійних систем і швидкість збіжності ітерацій. Власні вектори коваріації — це PCA. Власні функції гамільтоніана — стаціонарні стани. Стаціонарний розподіл ланцюга Маркова і PageRank — власні вектори для $\lambda=1$.

Що варто винести:
1. $\mathcal Ae=\lambda e$, $e\ne0$ ⇔ $\langle e\rangle$ інваріантна; власні значення — корені $\det(t\mathcal E-\mathcal A)$.
2. Коефіцієнти $f_{\mathcal A}$ — суми головних мінорів зі знаками; $\operatorname{tr}$, $\det$ — інваріанти.
3. Комплексні власні значення дійсного оператора ↔ інваріантні площини з матрицею $\begin{pmatrix}\lambda&\mu\\-\mu&\lambda\end{pmatrix}$.
4. Власні підпростори для різних $\lambda$ незалежні.
5. Діагоналізовність ⇔ $f_{\mathcal A}$ розкладається на лінійні множники і $\dim V_\lambda=$ кратність для кожного $\lambda$.

## Розбір

### Власні вектори і характеристичний многочлен (с. 240–242)

![[al.06.02-eigenlines.svg]]

> [!def] Означення 1 · с. 241 · *Eigenvector, eigenvalue*
> Ненульовий вектор $e\in V$ — **власний вектор** оператора $\mathcal A$, якщо $\mathcal Ae=\lambda e$; число $\lambda\in K$ — **власне значення**, що відповідає $e$. Ненульовий $e$ власний ⇔ $\langle e\rangle$ інваріантна. У базисі з власних векторів (якщо він є) матриця діагональна.
>
> *Спирається на:* [[al.06.01 The matrix of a linear operator#^def-invariant|інваріантний підпростір]] · [[al.06.01 The matrix of a linear operator#^thm-blocks|(8)]]

^def-eigen

Два приклади показують, що базису з власних векторів може не бути. **Приклад 1:** для диференціювання многочленів власні вектори — лише константи (власне значення 0): $f'=\lambda f$ з $\lambda\ne0$ неможливо через степінь, а $f'=0$ — лише для констант. **Приклад 2:** поворот в $E^3$ на $\alpha\ne k\pi$ має власні вектори лише на осі ($\lambda=1$); при $\alpha=k\pi$ власні також вектори, ортогональні осі ($\lambda=(-1)^k$). Тож базис із власних векторів є лише при $\alpha=0$ або $\pi$.

Власний вектор з власним значенням $\lambda$ існує ⇔ $\mathcal A-\lambda\mathcal E$ вироджений ⇔ $\det(\mathcal A-\lambda\mathcal E)=0$. У будь-якому базисі $\det(\mathcal A-t\mathcal E)$ — визначник матриці з $a_{ii}-t$ на діагоналі, многочлен степеня $n$ від $t$.

> [!def] Означення 2 · с. 241 · *Characteristic polynomial*
> $$f_{\mathcal A}(t)=(-1)^n\det(\mathcal A-t\mathcal E)=\det(t\mathcal E-\mathcal A)$$
> — **характеристичний многочлен** оператора $\mathcal A$. Коефіцієнт при $t^n$ дорівнює $1$, при $t^{n-1}$ — $-\operatorname{tr}A$, вільний член $f_{\mathcal A}(0)=(-1)^n\det A$. Многочлен не залежить від базису (означений через оператор), тож і **слід** матриці оператора від базису не залежить.
>
> *Спирається на:* [[al.06.01 The matrix of a linear operator#^thm-algebra|$\det\mathcal A$ не залежить від базису]] · [[al.02.04 Determinants#^def-determinant|визначник]]

^def-charpoly

> [!thm] Задача 1 Вінберга · с. 242 · *Coefficients via principal minors*
> Коефіцієнт при $t^{n-k}$ многочлена $f_{\mathcal A}(t)$ дорівнює $(-1)^k\sigma_k$, де $\sigma_k$ — сума **головних мінорів** порядку $k$ (визначників підматриць, розташованих симетрично відносно головної діагоналі).
>
> *Спирається на:* [[#^def-charpoly|означення 2]] · [[al.02.04 Determinants#^def-multilinear|полілінійність визначника]]

^thm-minors

> [!proof]- Доведення
> 1. **Стовпці:** $\det(tE-A)$ — визначник зі стовпцями $te_j-a_j$; розкриваємо за полілінійністю по стовпцях — *[[al.02.04 Determinants#^def-multilinear|полілінійність]]*: $2^n$ доданків, кожен — вибір підмножини $S$ стовпців, де береться $-a_j$, а в решті — $te_j$.
> 2. **Доданок для $S$, $|S|=k$:** стовпці $te_j$ при $j\notin S$ дають множник $t^{n-k}$ і залишають визначник підматриці з рядками й стовпцями $S$ — *розклад за стовпцем з однією ненульовою позицією*. Решта — $\det(-A_{SS})=(-1)^k\det A_{SS}$.
> 3. **Збирання:** коефіцієнт при $t^{n-k}$ — $(-1)^k\sum_{|S|=k}\det A_{SS}=(-1)^k\sigma_k$. При $k=1$ — $-\operatorname{tr}A$, при $k=n$ — $(-1)^n\det A$. ∎ Тест `test_char_poly_coefficients`.

^proof-minors

Зв'язок із §03.08: якщо $f_{\mathcal A}=\prod(t-\lambda_i)$, то за [[al.03.02 General properties of polynomial roots#^thm-vieta|формулами Вієта]] $\sigma_k$ — $k$-та елементарна симетрична функція власних значень: $\operatorname{tr}A=\sum\lambda_i$, $\det A=\prod\lambda_i$.

> [!thm] Теорема 1 і наслідок · с. 242 · *Eigenvalues are roots; existence over ℂ*
> Власні значення оператора — це точно корені його характеристичного многочлена. **Наслідок:** будь-який лінійний оператор у (ненульовому скінченновимірному) комплексному просторі має власний вектор.
>
> *Спирається на:* [[#^def-charpoly|означення 2]] · [[al.02.04 Determinants#^thm-nondegenerate|невироджена ⇔ det ≠ 0]] · [[al.03.03 Fundamental theorem of algebra#^thm-fta|основна теорема алгебри]]

^thm-1

> [!proof]- Доведення
> 1. **Еквівалентність:** $\exists e\ne0$: $(\mathcal A-\lambda\mathcal E)e=0$ ⇔ $\operatorname{Ker}(\mathcal A-\lambda\mathcal E)\ne0$ ⇔ $\det(\mathcal A-\lambda\mathcal E)=0$ ⇔ $f_{\mathcal A}(\lambda)=0$ — *[[al.06.01 The matrix of a linear operator#^thm-algebra|оборотність ⇔ Ker = 0 ⇔ det ≠ 0]]*.
> 2. **Наслідок:** $\deg f_{\mathcal A}=n\ge1$, тож над $\mathbb C$ є корінь — *[[al.03.03 Fundamental theorem of algebra#^thm-fta|основна теорема алгебри]]*; за кроком 1 він — власне значення. ∎ Тест `test_thm1_eigenvalues_are_roots`; Lean `Atlas.Al0602.thm1`, `Atlas.Al0602.exists_eigenvalue_complex`.

^proof-1

![[al.06.02-char-poly.svg]]

### Комплексифікація (с. 242–243)

Над $\mathbb R$ власних векторів може не бути — поворот площини на $\alpha\ne0,\pi$. Але комплексні числа дають корисну інформацію і про дійсні оператори. Для цього будують **комплексифікацію**.

> [!def] Комплексифікація · с. 242–243 · *Complexification*
> Для дійсного простору $V$ простір $V(\mathbb C)$ складається з пар $(x,y)$, $x,y\in V$, з операціями
> $$(x_1,y_1)+(x_2,y_2)=(x_1+x_2,y_1+y_2),\qquad(\lambda+i\mu)(x,y)=(\lambda x-\mu y,\ \mu x+\lambda y).$$
> Ототожнивши $(x,0)$ з $x$, отримуємо $V\subset V(\mathbb C)$ і $(x,y)=x+iy$. Кожен базис $V$ над $\mathbb R$ — базис $V(\mathbb C)$ над $\mathbb C$. Оператор $\mathcal A$ однозначно продовжується до $\mathcal A_{\mathbb C}(x+iy)=\mathcal Ax+i\mathcal Ay$ з тією самою матрицею в дійсному базисі.
>
> *Спирається на:* [[al.01.04 The field of complex numbers#^def-complex-pairs|побудова ℂ з пар]] · [[Vector space]]

^def-complexification

Побудова дослівно повторює побудову $\mathbb C$ з пар дійсних чисел ([[al.01.04 The field of complex numbers#^def-complex-pairs|§01.04]]), де $V=\mathbb R$. Аксіоми векторного простору над $\mathbb C$ перевіряються так само, як там асоціативність множення.

> [!thm] Пропозиція 1 · с. 243 · *Imaginary eigenvalues give invariant planes*
> Вектор $x+iy$ ($x,y\in V$) — власний вектор $\mathcal A_{\mathbb C}$ з уявним власним значенням $\lambda+i\mu$ ($\lambda,\mu\in\mathbb R$, $\mu\ne0$) ⇔ $U=\langle x,y\rangle\subset V$ — двовимірний інваріантний підпростір, і
> $$\mathcal Ax=\lambda x-\mu y,\qquad\mathcal Ay=\mu x+\lambda y.\qquad(14)$$
> Тобто в базисі $\{x,y\}$ обмеження $\mathcal A|_U$ має матрицю $\begin{pmatrix}\lambda&\mu\\-\mu&\lambda\end{pmatrix}$ (15). Тоді $x-iy$ — власний вектор з власним значенням $\lambda-i\mu$.
>
> *Спирається на:* [[#^def-complexification|комплексифікація]] · [[#^def-eigen|означення 1]]

^prop-1

> [!proof]- Доведення («безпосереднє обчислення» Вінберга)
> 1. **Розписуємо:** $\mathcal A_{\mathbb C}(x+iy)=\mathcal Ax+i\mathcal Ay$, $(\lambda+i\mu)(x+iy)=(\lambda x-\mu y)+i(\mu x+\lambda y)$ — *означення операцій у $V(\mathbb C)$*.
> 2. **Порівнюємо дійсні та уявні частини:** рівність ⇔ (14) — *$V(\mathbb C)=V\oplus iV$ як дійсний простір, розклад єдиний*.
> 3. **$\dim U=2$:** якби $y=cx$ ($c\in\mathbb R$; $x\ne0$, бо інакше з (14) $\mu y=0$, $y=0$), то з (14) $\mathcal Ax=(\lambda-\mu c)x$ — дійсне власне значення, і $\mathcal A_{\mathbb C}(x+iy)=(1+ic)(\lambda-\mu c)x$ — власне значення $\lambda-\mu c\in\mathbb R$, суперечність з $\mu\ne0$. Отже, $x,y$ незалежні.
> 4. **Спряжений вектор:** спрягаючи (у сенсі $x+iy\mapsto x-iy$) рівність $\mathcal A_{\mathbb C}(x+iy)=(\lambda+i\mu)(x+iy)$, отримуємо $\mathcal A_{\mathbb C}(x-iy)=(\lambda-i\mu)(x-iy)$ — *$\mathcal A_{\mathbb C}$ має дійсну матрицю, тобто комутує зі спряженням*. ∎ Тест `test_prop1_complexification`.

^proof-prop-1

**Приклад 3.** Поворот евклідової площини на $\alpha$ в ортонормованому базисі має матрицю $\Pi(\alpha)$. Вектор $e_1+ie_2$ — власний вектор $\mathcal A_{\mathbb C}$ з власним значенням $\cos\alpha-i\sin\alpha$, а $e_1-ie_2$ — з $\cos\alpha+i\sin\alpha$. Отже, над $\mathbb C$ матрицю повороту можна діагоналізувати (тест `test_example3_rotation_complex_eigenvectors`, Lean `Atlas.Al0602.example3`). Так з'являються «кругові поляризації» у фізиці.

> [!thm] Теорема 2 · с. 243 · *A real operator has a 1- or 2-dimensional invariant subspace*
> Для будь-якого лінійного оператора над $\mathbb R$ існує одновимірний або двовимірний інваріантний підпростір.
>
> *Спирається на:* [[#^thm-1|теорема 1]] · [[#^prop-1|пропозиція 1]]

^thm-2

> [!proof]- Доведення
> 1. **Корінь:** $f_{\mathcal A}=f_{\mathcal A_{\mathbb C}}$ (та сама матриця) має комплексний корінь $\lambda+i\mu$ — *[[al.03.03 Fundamental theorem of algebra#^thm-fta|основна теорема алгебри]]*.
> 2. **Дійсний корінь** ($\mu=0$): є дійсний власний вектор — одновимірний інваріантний підпростір — *[[#^thm-1|теорема 1]] над $\mathbb R$*.
> 3. **Уявний корінь:** власний вектор $x+iy$ оператора $\mathcal A_{\mathbb C}$ дає двовимірний інваріантний $\langle x,y\rangle$ — *[[#^prop-1|пропозиція 1]]*. ∎ Тест `test_thm2_real_invariant_subspace`.

^proof-2

![[al.06.02-complexification.webp]]

### Власні підпростори (с. 243–245)

При фіксованому $\lambda$ власні вектори — ненульові розв'язки однорідної системи $(A-\lambda E)X=0$. Разом з нулем вони утворюють **власний підпростір** $V_\lambda(\mathcal A)=\operatorname{Ker}(\mathcal A-\lambda\mathcal E)$ розмірності $n-\operatorname{rk}(\mathcal A-\lambda\mathcal E)$ ([[al.05.02 Linear maps#^thm-2|теорема 5.2.2]]).

> [!thm] Теорема 3 і наслідок · с. 244 · *Eigenspaces are independent*
> Власні підпростори, що відповідають різним власним значенням $\lambda_1,\dots,\lambda_k$, лінійно незалежні. **Наслідок:** якщо $f_{\mathcal A}$ має $n$ різних коренів, існує базис з власних векторів.
>
> *Спирається на:* [[al.05.01 Subspaces#^def-independent|незалежні підпростори]] · [[#^def-eigen|означення 1]]

^thm-3

> [!proof]- Доведення (індукція за $k$)
> 1. **База:** $k=1$ — нічого доводити.
> 2. **Крок:** нехай $e_1+\dots+e_k=0$, $e_i\in V_{\lambda_i}$ — *означення незалежності підпросторів: така сума лише тривіальна*. Застосуємо $\mathcal A$: $\lambda_1e_1+\dots+\lambda_ke_k=0$ — *$\mathcal Ae_i=\lambda_ie_i$*.
> 3. **Виключення $e_k$:** віднімемо початкову рівність, помножену на $\lambda_k$: $(\lambda_1-\lambda_k)e_1+\dots+(\lambda_{k-1}-\lambda_k)e_{k-1}=0$. Доданки $(\lambda_i-\lambda_k)e_i\in V_{\lambda_i}$, тож за припущенням індукції всі нульові, а $\lambda_i\ne\lambda_k$ дає $e_1=\dots=e_{k-1}=0$.
> 4. **Залишок:** тоді й $e_k=0$.
> 5. **Наслідок:** $n$ різних коренів — $n$ власних векторів з різних $V_{\lambda_i}$, незалежних за кроками 1–4 — *[[al.02.02 Basis and dimension of a vector space#^thm-dimension|$n$ незалежних у $n$-вимірному — базис]]*. ∎ Тест `test_thm3_eigenspaces_independent`; Lean `Atlas.Al0602.thm3`.

^proof-3

Умова наслідку не є необхідною: для $\mathcal E$ будь-який базис складається з власних векторів, хоча $f_{\mathcal E}=(t-1)^n$ має один $n$-кратний корінь (тест `test_identity_counterexample_to_converse`).

![[al.06.02-projector.svg]]

**Приклад 4 (проектор).** Нехай $V=U\oplus W$. Оператор $\mathcal P(y+z)=y$ ($y\in U$, $z\in W$) — **проектор** на $U$ паралельно $W$; $U=V_1(\mathcal P)$, $W=V_0(\mathcal P)$, і в базисі з базисів $U$, $W$ матриця діагональна з $1$ і $0$. **Задача 2:** $\mathcal P$ — проектор ⇔ $\mathcal P^2=\mathcal P$ (вправа 1).

**Приклад 5 (відбиття).** Над полем характеристики $\ne2$ оператор $\mathcal R(y+z)=y-z$ — **відбиття** відносно $U$ паралельно $W$; $U=V_1(\mathcal R)$, $W=V_{-1}(\mathcal R)$, матриця діагональна з $1$ і $-1$. **Задача 3:** $\mathcal R$ — відбиття ⇔ $\mathcal R^2=\mathcal E$ (вправа 2). Тести `test_examples_4_5_projector_reflection`; Lean `Atlas.Al0602.task2`.

### Кратності і критерій діагоналізовності (с. 245–246)

> [!thm] Пропозиція 2 і наслідок · с. 245 · *Characteristic polynomial of a restriction*
> Характеристичний многочлен обмеження оператора на інваріантний підпростір ділить характеристичний многочлен самого оператора. **Наслідок:** розмірність власного підпростору не перевищує кратності відповідного кореня характеристичного многочлена.
>
> *Спирається на:* [[al.06.01 The matrix of a linear operator#^thm-blocks|(6)]] · [[al.02.04 Determinants#^thm-block|визначник блочно-трикутної матриці]] · [[al.03.02 General properties of polynomial roots#^def-multiplicity|кратність кореня]]

^prop-2

> [!proof]- Доведення
> 1. **Блоки:** $\mathcal B=\mathcal A|_U$; у базисі $V$, що доповнює базис $U$, $A=\begin{pmatrix}B&D\\0&C\end{pmatrix}$ — *[[al.06.01 The matrix of a linear operator#^thm-blocks|(6)]]*.
> 2. **Визначник:** $tE-A$ теж блочно-трикутна, тож $f_{\mathcal A}(t)=f_{\mathcal B}(t)\cdot\det(tE-C)$ (16) — *[[al.02.04 Determinants#^thm-block|теорема 4 §02.04]]*.
> 3. **Наслідок:** нехай $\dim V_\lambda=k$; $V_\lambda$ інваріантний, і $\mathcal A|_{V_\lambda}=\lambda\mathcal E$, тож його характеристичний многочлен — $(t-\lambda)^k$. За кроком 2 $(t-\lambda)^k\mid f_{\mathcal A}$, тобто кратність $\lambda$ не менша за $k$. ∎ Тест `test_prop2_char_poly_divides`; Lean `Atlas.Al0602.prop2`.

^proof-prop-2

**Приклад 6.** Диференціювання на многочленах степеня $\le n$ має (з матриці прикладу 6.1.4) $f(t)=t^{n+1}$: корінь $0$ кратності $n+1$, а власний підпростір одновимірний (приклад 1). Розмірність власного підпростору може бути строго меншою за кратність.

![[al.06.02-multiplicities.svg]]

> [!thm] Теорема 4 · с. 246 · *Diagonalizability criterion*
> Базис із власних векторів оператора $\mathcal A$ існує тоді й лише тоді, коли:
> 1) характеристичний многочлен $f_{\mathcal A}(t)$ розкладається на лінійні множники;
> 2) розмірність кожного власного підпростору дорівнює кратності відповідного кореня $f_{\mathcal A}$.
>
> *Спирається на:* [[#^thm-3|теорема 3]] · [[#^prop-2|наслідок пропозиції 2]] · [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count|корені з кратностями]]

^thm-4

> [!proof]- Доведення
> 1. **Оцінка:** нехай $\lambda_1,\dots,\lambda_s$ — усі корені $f_{\mathcal A}$ у $K$, $k_1,\dots,k_s$ — кратності, $V_i=V_{\lambda_i}$. Тоді $\sum\dim V_i\le\sum k_i\le n$ (17) — *[[#^prop-2|наслідок пропозиції 2]]; сума кратностей коренів не перевищує степеня ([[al.03.02 General properties of polynomial roots#^thm-multiplicity-count|теорема 3 §03.02]])*.
> 2. **Єдиний спосіб:** базис із власних векторів, згрупований за власними значеннями, — це об'єднання базисів $V_i$; навпаки, таке об'єднання незалежне — *[[#^thm-3|теорема 3]]*. Тож базис існує ⇔ $\sum\dim V_i=n$.
> 3. **Розшифровка:** через (17) це ⇔ $\sum k_i=n$ і $\dim V_i=k_i$ для всіх $i$. Перше означає, що $f_{\mathcal A}$ розкладається на лінійні множники — *[[al.03.02 General properties of polynomial roots#^thm-factor|теорема Безу]]*; друге — умова 2). ∎ Тест `test_thm4_criterion`.

^proof-4

Над $\mathbb C$ умова 1) виконується завжди ([[al.03.03 Fundamental theorem of algebra#^cor-splits|наслідок основної теореми]]), і перешкода лише одна — «нестача» власних векторів. Вона виникає лише при кратних коренях, а «випадкова» матриця має прості корені. Тому майже всі комплексні матриці діагоналізовні, а недіагоналізовні — винятки, яким присвячено §06.04.

> [!verify] с. 240–246
> Звірте: вступ §2; означення 1 і «предел мечтаний»; приклади 1–2 (зокрема $(-1)^k$ при $\alpha=k\pi$); визначник $\det(\mathcal A-t\mathcal E)$; означення 2 зі знаком $(-1)^n$; коефіцієнти $1$, $-\operatorname{tr}A$, $(-1)^n\det A$; задачу 1 і означення головного мінора; теорему 1 і наслідок; побудову $V(\mathbb C)$ і правило множення $(\lambda+i\mu)(x,y)$; продовження $\mathcal A_{\mathbb C}$; пропозицію 1, (14), (15); приклад 3 (знаки $\cos\alpha\mp i\sin\alpha$); теорему 2; $V_\lambda$ і його розмірність; теорему 3 і доведення; наслідок, приклад $\mathcal E$; приклади 4–5, задачі 2–3; пропозицію 2, (16), наслідок; приклад 6; теорему 4, (17).

^verify-p240-eigen

## Приклади й контрприклади

| Твердження | Умова | Контрприклад без умови |
|---|---|---|
| власний вектор існує | $K=\mathbb C$ (алгебраїчно замкнене) | поворот $\Pi(\alpha)$, $\alpha\ne0,\pi$, над $\mathbb R$ |
| наслідок теореми 3 | $n$ **різних** коренів | лише достатня: $\mathcal E$ — один корінь, базис є; $J_2(1)$ — один корінь, базису немає |
| теорема 3 | власні значення різні | для однакових $\lambda$ вектори з $V_\lambda$ можуть бути залежні (будь-які два в $\langle e\rangle$) |
| теорема 4, умова 1) | розклад на лінійні множники | $\Pi(\pi/2)$ над $\mathbb R$: $f=t^2+1$ |
| теорема 4, умова 2) | $\dim V_\lambda=$ кратність | $d/dx$ на $K[x]_n$: кратність $n+1$, $\dim V_0=1$ |
| приклад 5 (відбиття) | $\operatorname{char}K\ne2$ | у $\mathbb F_2$: $1=-1$, $\mathcal R=\mathcal E$ при будь-якому $W$; $\begin{pmatrix}1&1\\0&1\end{pmatrix}^2=E$ над $\mathbb F_2$, але це не відбиття |
| пропозиція 1: $\dim U=2$ | $\mu\ne0$ | $\mu=0$: $x+iy$ з $x,y$ пропорційними — дійсний власний вектор |
| $\operatorname{tr}$, $\det$ визначають спектр | $n\le2$ | $n=3$: $\operatorname{diag}(1,1,4)$ і $\operatorname{diag}(2,2+\sqrt2,2-\sqrt2)$ — $\operatorname{tr}=6$, $\det=4$, спектри різні |

## Застосування

### Machine learning і Scientific ML

> [!ml] PCA, спектральні методи, стійкість навчання
> **PCA** — власні вектори коваріаційної матриці, власні значення — дисперсії вздовж них. **Спектральна кластеризація** і **графові нейромережі** використовують власні вектори лапласіана графа (GCN — поліноміальні фільтри від лапласіана). **Стійкість:** лінійна RNN $h_{t+1}=Wh_t$ вибухає, якщо $\max|\lambda(W)|>1$, і забуває, якщо $<1$ — звідси ортогональні/унітарні ініціалізації. **Koopman/DMD** шукають власні функції оператора еволюції — моди з частотою $\arg\lambda$ і загасанням $|\lambda|$ (пропозиція 1: пара $\lambda\pm i\mu$ — спіральна мода). **Гессіан** і його спектр — геометрія ландшафту втрат (sharpness = $\lambda_{\max}$).

### Фізика

> [!app] Моди коливань і стаціонарні стани
> Нормальні моди зв'язаних осциляторів — власні вектори матриці жорсткості; частоти — корені з власних значень. У квантовій механіці рівняння Шредінгера $\hat H\psi=E\psi$ — задача на власні значення; виродження рівня — $\dim V_E>1$. Комплексні власні значення лінеаризованої динаміки ($\lambda\pm i\mu$) — затухаючі коливання; пропозиція 1 — це перехід від комплексної амплітуди до дійсних «синфазної і квадратурної» компонент.

### Ймовірність і CS

> [!app] Марков, PageRank, Фібоначчі
> Стаціонарний розподіл ланцюга Маркова — лівий власний вектор матриці переходу для $\lambda=1$; швидкість збіжності — спектральний розрив $1-|\lambda_2|$ (задача 6). PageRank — те саме для графа веб-сторінок, обчислюється степеневим методом. Лінійні рекурентності (Фібоначчі, задача 5) розв'язуються діагоналізацією матриці супроводу: корені характеристичного многочлена рекурентності — власні значення.

### Чисельні методи

> [!app] Як рахують власні значення
> Корені характеристичного многочлена на практиці **не** рахують — коефіцієнти погано обумовлені (многочлен Вілкінсона). QR-алгоритм ітерує подібності $A\mapsto C^{-1}AC$ з ортогональними $C$, зберігаючи спектр (§06.01) і зводячи матрицю до трикутної. Теорема 1 лишається теоретичним мостом, а Фаддєєв — Левер'є (як у нашому `char_poly`) годиться лише для точних обчислень малих матриць.

## Термінологія

| uk | en | ru (Вінберг) | fr |
|---|---|---|---|
| власний вектор | eigenvector | собственный вектор | vecteur propre |
| власне значення | eigenvalue | собственное значение | valeur propre |
| характеристичний многочлен | characteristic polynomial | характеристический многочлен | polynôme caractéristique |
| слід | trace | след | trace |
| головний мінор | principal minor | главный минор | mineur principal |
| комплексифікація | complexification | комплексификация | complexifié |
| власний підпростір | eigenspace | собственное подпространство | sous-espace propre |
| проектор | projection (projector) | проектор | projecteur |
| відбиття | reflection | отражение | symétrie |
| кратність кореня (алгебраїчна) / dim $V_\lambda$ (геометрична) | algebraic / geometric multiplicity | кратность корня / размерность собственного подпространства | multiplicité algébrique / géométrique |
| діагоналізовний | diagonalizable | (приводимый к диагональному виду) | diagonalisable |

> [!verify] Термінологія
> Зі скану: «собственным вектором», «собственным значением», «характеристическим многочленом», «след матрицы», «Главным минором», «комплексификации», «собственным подпространством», «проектором на U параллельно W», «отражением относительно U параллельно W». Терміни «алгебраїчна/геометрична кратність» і «діагоналізовний» Вінберг тут не вживає — це наші.

^verify-terms

## Код і тести

- `src/mathkit/core/linear_operators.py`, розділ §06.02:
  - точні: `det_frac`, `rank_frac`, `char_poly` (Фаддєєв — Левер'є), `principal_minor_sums` (задача 1), `poly_mul`, `poly_eval`, `eigenspace_dim`, `multiplicity`, `multiplicities`, `diagonalizable_rational` (теорема 4);
  - чисельні: `is_diagonalizable_np`, `real_invariant_plane` (пропозиція 1), `projector`, `reflection`, `projector_decomposition`;
  - задачі: `rotation_axis_angle`, `fibonacci_binet`, `fibonacci_matrix_power`, `stationary_distribution`.
- Тести: `tests/theorems/test_al_06_02_eigenvectors.py` (29; hypothesis — випадкові цілі матриці для $f_{\mathcal A}$ і задачі 1, випадкові оператори для теорем 1–3 і пропозиції 1; контрприклади на кожну умову теореми 4).
- Рисунки: `src/mathkit/figures/algebra/al_06_eigenvectors.py` (7; інваріантна площина — обертова webp).

> [!lean] Формалізація: `lean/MathAtlas/Algebra/Ch06/Eigenvectors.lean`
> - теорема 1: `Atlas.Al0602.thm1`; наслідок: `Atlas.Al0602.exists_eigenvalue_complex`;
> - означення 2: `Atlas.Al0602.charpoly_basis`, `Atlas.Al0602.trace_coeff`, `Atlas.Al0602.det_coeff`;
> - теорема 3: `Atlas.Al0602.thm3`; пропозиція 2: `Atlas.Al0602.prop2`; задача 2: `Atlas.Al0602.task2`; приклад 3: `Atlas.Al0602.example3`.

## Вправи

**1.** (Задача 2 Вінберга) Доведіть: $\mathcal P$ — проектор (на деякий $U$ паралельно деякому $W$) ⇔ $\mathcal P^2=\mathcal P$.

> [!solution]-
> 1. **⇒:** $\mathcal P(y+z)=y$, $\mathcal Py=y$ ⇒ $\mathcal P^2=\mathcal P$.
> 2. **⇐:** покладемо $U=\operatorname{Im}\mathcal P$, $W=\operatorname{Ker}\mathcal P$. Для $x\in V$: $x=\mathcal Px+(x-\mathcal Px)$, де $\mathcal P(x-\mathcal Px)=\mathcal Px-\mathcal P^2x=0$ — *$\mathcal P^2=\mathcal P$*; отже $V=U+W$.
> 3. **Прямота:** $x\in U\cap W$ ⇒ $x=\mathcal Pv$, $0=\mathcal Px=\mathcal P^2v=\mathcal Pv=x$.
> 4. **Дія:** на $U$ $\mathcal P$ — тотожний ($\mathcal P(\mathcal Pv)=\mathcal Pv$), на $W$ — нульовий. ∎ Тест `test_examples_4_5_projector_reflection`; Lean `Atlas.Al0602.task2`.

**2.** (Задача 3 Вінберга) Доведіть: при $\operatorname{char}K\ne2$ $\mathcal R$ — відбиття ⇔ $\mathcal R^2=\mathcal E$.

> [!solution]-
> 1. **⇒:** $\mathcal R^2(y+z)=\mathcal R(y-z)=y+z$.
> 2. **⇐:** $\mathcal P=\frac12(\mathcal E+\mathcal R)$ задовольняє $\mathcal P^2=\frac14(\mathcal E+2\mathcal R+\mathcal R^2)=\frac12(\mathcal E+\mathcal R)=\mathcal P$ — *$\mathcal R^2=\mathcal E$; ділення на 2 вимагає $\operatorname{char}\ne2$*.
> 3. **Висновок:** $\mathcal P$ — проектор на $U$ паралельно $W$ (вправа 1), і $\mathcal R=2\mathcal P-\mathcal E$ діє як $+1$ на $U$, $-1$ на $W$. ∎

**3.** Доведіть, що $\operatorname{tr}A=\sum\lambda_i$ і $\det A=\prod\lambda_i$ (корені з кратностями, над $\mathbb C$), і що власні значення $A^k$ — $\lambda_i^k$.

> [!solution]-
> 1. **Сума й добуток:** $f_{\mathcal A}=\prod(t-\lambda_i)$ — *[[al.03.03 Fundamental theorem of algebra#^cor-splits|розклад над ℂ]]*; порівнюємо коефіцієнти при $t^{n-1}$ і $t^0$ з [[#^def-charpoly|означенням 2]] — *[[al.03.02 General properties of polynomial roots#^thm-vieta|Вієт]]*.
> 2. **Степені:** $\mathcal Ae=\lambda e$ ⇒ $\mathcal A^ke=\lambda^ke$ — це дає $\lambda_i^k$ серед власних значень. Що кратності теж збігаються, найпростіше бачити з тригональної форми (§06.04) або з тотожності $t^k-\lambda^k=\prod_\omega(t-\omega\lambda)$ над коренями з одиниці. ∎

## Задачі

### Задача 4. Вісь і кут повороту

Знайдіть вісь і кут повороту з матрицею $R=\frac13\begin{pmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{pmatrix}$.

> [!solution]- Розв'язок
> 1. **Вісь:** власний вектор з $\lambda=1$: $(R-E)X=0$ дає $X\parallel(1,1,1)$ — *[[#^def-eigen|означення 1]]: вісь — інваріантна пряма з $\lambda=1$*.
> 2. **Кут:** у базисі «вісь + ортонормований базис площини» $R=\operatorname{diag}(\Pi(\alpha),1)$, слід не залежить від базису — *[[#^def-charpoly|означення 2]]* — тож $\operatorname{tr}R=1+2\cos\alpha=2$, $\cos\alpha=\frac12$, $\alpha=\frac\pi3$.
> 3. **Перевірка спектра:** власні значення $1,e^{\pm i\pi/3}$ — $f(t)=(t-1)(t^2-t+1)$.
>
> **Відповідь:** вісь $\langle(1,1,1)\rangle$, кут $\pi/3$ (напрям — проти годинникової стрілки, якщо дивитися з кінця $(1,1,1)$). Тести `test_task_rotation_axis`, `test_task4_specific_rotation`.

### Задача 5. Числа Фібоначчі

Виведіть формулу Біне з власних векторів матриці $A=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, для якої $(F_{n+1},F_n)^\top=A^n(1,0)^\top$.

> [!solution]- Розв'язок
> 1. **Спектр:** $f_A(t)=t^2-t-1$, корені $\varphi,\psi=\frac{1\pm\sqrt5}2$ — різні, тож є базис з власних векторів $v_\varphi=(\varphi,1)$, $v_\psi=(\psi,1)$ — *[[#^thm-3|наслідок теореми 3]]*.
> 2. **Розклад:** $(1,0)=\frac1{\sqrt5}(v_\varphi-v_\psi)$ — *$\varphi-\psi=\sqrt5$*.
> 3. **Степінь:** $A^n(1,0)=\frac1{\sqrt5}(\varphi^nv_\varphi-\psi^nv_\psi)$; друга координата — $F_n=\frac{\varphi^n-\psi^n}{\sqrt5}$.
>
> ![[al.06.02-task-fibonacci.svg]]
>
> **Відповідь:** $F_n=(\varphi^n-\psi^n)/\sqrt5$; оскільки $|\psi|<1$, $F_n$ — найближче ціле до $\varphi^n/\sqrt5$. Тест `test_task_fibonacci`.

### Задача 6. Стаціонарний розподіл ланцюга Маркова

Для $P=\begin{pmatrix}0{,}9&0{,}1&0\\0{,}2&0{,}7&0{,}1\\0{,}1&0{,}3&0{,}6\end{pmatrix}$ знайдіть стаціонарний розподіл $\pi$ ($\pi P=\pi$, $\sum\pi_i=1$) і поясніть, чому $x_0P^k\to\pi$.

> [!solution]- Розв'язок
> 1. **Власне значення 1:** рядки $P$ сумуються до 1, тож $P(1,1,1)^\top=(1,1,1)^\top$, $1$ — власне значення $P$, а отже й $P^\top$ (спільний $f$) — *[[#^def-charpoly|$f_{P^\top}=f_P$]]*.
> 2. **Розв'язок:** $\pi(P-E)=0$: з першого стовпця $-0{,}1\pi_1+0{,}2\pi_2+0{,}1\pi_3=0$, з третього $0{,}1\pi_2-0{,}4\pi_3=0$. Отже $\pi_2=4\pi_3$, $\pi_1=9\pi_3$, $\pi=\frac1{14}(9,4,1)$.
> 3. **Збіжність:** інші власні значення $P$ за модулем $<1$ (тут $|\lambda_2|\approx0{,}74$); у базисі з власних векторів $x_0P^k=\pi+\sum_{i\ge2}c_i\lambda_i^kv_i\to\pi$ — *діагоналізовність, теорема 3*.
>
> ![[al.06.02-task-markov.svg]]
>
> **Відповідь:** $\pi=(9,4,1)/14$; похибка спадає як $|\lambda_2|^k$. Тести `test_task_markov_stationary`, `test_task6_exact_stationary`.

### Задача 7. Циклічна перестановка координат

Знайдіть інваріантні підпростори оператора $\mathcal A(x_1,x_2,x_3)=(x_3,x_1,x_2)$ в $\mathbb R^3$ і його вигляд на них.

> [!solution]- Розв'язок
> 1. **Многочлен:** $f(t)=t^3-1=(t-1)(t^2+t+1)$; корені $1$, $\omega,\bar\omega=-\frac12\pm\frac{\sqrt3}2i$.
> 2. **Дійсний власний вектор:** $(1,1,1)$ з $\lambda=1$.
> 3. **Площина:** за [[#^prop-1|пропозицією 1]] власний вектор для $\omega$ дає інваріантну площину; це $x_1+x_2+x_3=0$ (вона інваріантна, бо $\mathcal A$ зберігає суму координат). Там $\mathcal A$ має матрицю $\begin{pmatrix}-1/2&\sqrt3/2\\-\sqrt3/2&-1/2\end{pmatrix}$ — поворот на $\pm\frac{2\pi}3$ ($\mathcal A^3=\mathcal E$).
>
> **Відповідь:** $\mathbb R^3=\langle(1,1,1)\rangle\oplus\{x_1+x_2+x_3=0\}$; на прямій — $\mathcal E$, на площині — поворот на $2\pi/3$. Тест `test_task_cyclic_permutation`.

## Перевірка

- [ ] Звірка: [[#^verify-p240-eigen|с. 240–246]], [[#^verify-terms|термінологія]].
- [ ] Доведення: [[#^proof-minors|задача 1]], [[#^proof-1|теорема 1]], [[#^proof-prop-1|пропозиція 1]], [[#^proof-2|теорема 2]], [[#^proof-3|теорема 3]], [[#^proof-prop-2|пропозиція 2]], [[#^proof-4|теорема 4]].
- [ ] Наші доповнення: таблиця контрприкладів, вправи 1–3, задачі 4–7, застосування.

## Відкриті питання

- #q Вправа 3: рівність кратностей власних значень $A^k$ і $\lambda_i^k$ ми лише намітили. Довести через тригоналізацію (§06.04) чи через результант?
- #q Комплексифікація збудована «руками». Чи варто показати, що це $V\otimes_{\mathbb R}\mathbb C$, і зв'язати з реалізацією з [[al.05.06 Hermitian spaces|§05.06]] ($\mathbb C^n\cong\mathbb R^{2n}$) — дві протилежні операції?
