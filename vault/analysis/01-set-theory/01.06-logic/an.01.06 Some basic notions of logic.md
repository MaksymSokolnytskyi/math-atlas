---
type: section
node: an.01.06
src: "schwartz-1 с. 36–39"
created: 2026-12-15
tags: [section]
---

# §01.06 Деякі основні поняття логіки

*Some basic notions of logic* · 1. Теорія множин · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.01.05 Cardinality. Countable sets|§01.05]]

Джерело: Шварц, т. 1, с. 36–39. Сторінки: `uv run mathkit section an.01.06 --render`.

> [!en] In a nutshell
> A short section with the logic every later proof runs on. **Implication** $A\Rightarrow B$, its **converse**, and **equivalence** ("necessary and sufficient"). The **law of excluded middle**: "not not $A$" is $A$. **Theorem 11** is contraposition: $A\Rightarrow B$ iff $\neg B\Rightarrow\neg A$. "Or" is always **inclusive**. Then come the **quantifiers** $\forall$, $\exists$, and the continuity of $f$ written as one formula (I, 6; 1). **Theorem 12** is the mechanical rule for negation: swap every $\forall\leftrightarrow\exists$ and negate the final property, leaving the restrictions alone. The key remark is that **quantifier order matters**. A variable after $\exists$ is a *function* of all variables quantified before it. Moving $\exists\eta$ to the left turns continuity into **uniform continuity** (I, 6; 3), and moving it further makes $f$ constant (I, 6; 4). The section ends with a warning: in an inconsistent theory every statement is provable. We add what Schwartz leaves implicit. Which steps need classical logic (Lean's `#print axioms` shows it). Skolem functions and the axiom of choice. The exact best $\eta(a,\varepsilon)$ for $x^2$, $1/x$, $\sqrt x$. In applied work the same rules turn up everywhere. Adversarial examples are witnesses of a negated robustness formula. Uniform versus pointwise convergence is the whole of learning theory. SQL expresses $\forall$ as NOT EXISTS … NOT EXISTS, and its NULL breaks the excluded middle. Minimax inequalities are the quantitative "$\exists\forall\Rightarrow\forall\exists$".

## Навіщо цей розділ

Цей параграф найкоротший у главі й найменш «математичний»: тут немає нових об'єктів, лише граматика, якою записані всі подальші теореми. Читач, що знає аналіз, усе це вміє. Проте тут вперше чітко сказано те, на чому будуть ламатися доведення в гл. II–IV: **порядок кванторів**. Неперервність і рівномірна неперервність відрізняються лише тим, де стоїть $\exists\eta$. Поточкова і рівномірна збіжність — так само. Збіжність майже скрізь і за ймовірністю — знову так само.

Друга причина прочитати уважно — **заперечення**. Майже кожне доведення від супротивного починається словами «припустимо, що ні», і далі треба механічно записати, що саме означає «ні». Теорема 12 — це алгоритм для цього, і він настільки ж автоматичний, як розкриття дужок.

Третя — **межа між класичною й конструктивною логікою**. Шварц приймає виключене третє як очевидне. Ми позначимо, де саме воно потрібне, бо в Lean та в теорії типів ця межа видима: одні кроки — просто композиція функцій, інші тягнуть аксіому вибору.

Що варто винести:
1. $A\Rightarrow B$ рівносильне $\neg B\Rightarrow\neg A$, але **не** $B\Rightarrow A$.
2. Заперечення: $\neg\forall=\exists\neg$, $\neg\exists=\forall\neg$, обмеження («$\varepsilon>0$», «$|x-a|\le\eta$») **не заперечуються**.
3. $\exists\forall\Rightarrow\forall\exists$, але не навпаки. Змінна після $\exists$ — функція попередніх змінних.

## Розбір

### Імплікація, обернена теорема, еквівалентність (с. 36) · *Implication, converse, equivalence*

Шварц починає зі структури будь-якої теореми: є **умова** $A$ (*hypothesis*) і **висновок** $B$ (*conclusion*), і теорема стверджує, що з $A$ випливає $B$. Важливо, що «випливає» тут — **матеріальна імплікація**: $A\Rightarrow B$ хибне лише тоді, коли $A$ істинне, а $B$ хибне. Зокрема, з хибної умови «випливає» що завгодно. Це не виверт, а те, що робить коректними твердження на кшталт «для всіх $x\in\varnothing$…» з [[an.01.01 Sets. Elementary operations|§01.01]].

> [!def] Імплікація, обернена теорема, еквівалентність · с. 36 · *Implication, converse, equivalence*
> - $A\Rightarrow B$ («$A$ влечёт $B$»): властивість $B$ виводиться з $A$; $A$ — **умова**, $B$ — **висновок**.
> - $B\Rightarrow A$ — **обернена теорема** (*converse*); вона не завжди правильна.
> - Якщо правильні обидві, $A$ і $B$ **еквівалентні**: $A\Leftrightarrow B$, «для того щоб $A$, необхідно і достатньо, щоб $B$» (*necessary and sufficient*, *iff*).
> - Заперечення $A$ — $\neg A$ («не $A$»). Для елементів і частин: $x\notin E$; $X\not\subset Y$.
>
> *Спирається на:* —

^def-implication

> [!verify] с. 36, позначення і зауваження про $\not\subset$
> У скані: «Если $X$ и $Y$ — части $E$ и если $X$ не содержится в $Y$, то пишут $X\not\subset Y$ (что вовсе не означает, что $X$ содержит $Y$)». Заперечення в перекладі позначене гачком $\urcorner A$ (у нас $\neg A$). Звір написання «$\Leftrightarrow$» і фразу «необходимо и достаточно».

^verify-p36-notation

Зауваження в дужках варте окремої думки: $X\not\subset Y$ не означає $Y\subset X$. Включення — частковий, не повний порядок ([[an.01.04 Order relations#^def-order|§01.04]]), тож дві частини можуть бути непорівнянними. Це перший приклад того, як заперечення «обертає» інтуїцію.

> [!ax] Принцип виключеного третього · с. 36 · *Law of excluded middle*
> Для кожного твердження $A$: «не не $A$» є $A$, і правильне «$A$ або не $A$».
>
> *Спирається на:* —

^ax-excluded-middle

Шварц називає це принципом, і це чесно: в класичній математиці це аксіома логіки. Те саме ми вже бачили на мові множин: $\complement\complement A=A$ ([[an.01.01 Sets. Elementary operations#^thm-complement-props|§01.01]]) — це виключене третє для властивості «$x\in A$».

> [!gap] Виключене третє — не теорема, а вибір логіки
> В **інтуїціоністській** логіці (Брауер, Гейтінг) $A\vee\neg A$ не приймається: довести «$A$ або $\neg A$» означає вказати, яке саме. $A\Rightarrow\neg\neg A$ там є, а $\neg\neg A\Rightarrow A$ — немає. Чому це не філософія, а інженерія:
> - у теорії типів доведення — це програма; $A\vee\neg A$ для довільного $A$ означало б алгоритм, що розв'язує будь-яку задачу, зокрема задачу зупинки ([[an.01.05 Cardinality. Countable sets#^thm-cantor|діагональ §01.05]]);
> - у Lean `Classical.em` виводиться з аксіоми вибору (теорема Діаконеску, 1975): вибір + об'ємність ⇒ виключене третє. Тому `#print axioms` показує `Classical.choice` всюди, де ми скористались $\neg\neg A=A$.
>
> Ми позначатимемо такі кроки: це карта того, які теореми аналізу «обчислювальні», а які лише стверджують існування.

### Теорема 11: контрапозиція (с. 36) · *Contraposition*

> [!thm] Теорема 11 · с. 36 · *Contrapositive*
> $A\Rightarrow B$ правильне тоді й лише тоді, коли правильне $\neg B\Rightarrow\neg A$.
>
> *Спирається на:* [[#^def-implication|імплікація]] · [[#^ax-excluded-middle|виключене третє]] (лише для 2°)

^thm-contrapositive

> [!proof]- Доведення (за Шварцем, з поясненнями)
> 1. **1°: з $A\Rightarrow B$ виводимо $\neg B\Rightarrow\neg A$.** Припустимо $\neg B$. Якби було $A$, то за умовою було б $B$ — суперечність з $\neg B$. Отже, $\neg A$ — *означення [[#^def-implication|імплікації]]; це доведення від супротивного, але **конструктивне**: ми лише показали, що $A$ веде до абсурду, а це і є $\neg A$ за означенням.*
> 2. **2°: з $\neg B\Rightarrow\neg A$ виводимо $A\Rightarrow B$.** Застосуємо 1° до імплікації $\neg B\Rightarrow\neg A$: отримаємо $\neg\neg A\Rightarrow\neg\neg B$ — *крок 1.*
> 3. Тепер $\neg\neg A=A$ і $\neg\neg B=B$, тож маємо $A\Rightarrow B$ — *[[#^ax-excluded-middle|виключене третє]]; лише тут.*
>
> Lean: `Atlas.An0106.contrapositive` (1°, `fun nb a => nb (h a)`, без жодної аксіоми) і `Atlas.An0106.contrapositive_iff` (обидва напрями, `Classical.choice`).

![[an.01.06-contrapositive.svg]]

> [!verify] с. 36, теорема 11 і приклад
> Доведення в скані: 1°) «Предположим, что $A\Rightarrow B$ верно и в то же время имеет место $\urcorner B$…»; 2°) через 1°: $\urcorner\urcorner A\Rightarrow\urcorner\urcorner B$. Приклад — дві еквівалентні пропозиції про функцію на $[a,b]$: «неперервна ⇒ обмежена» і «не обмежена ⇒ розривна хоча б в одній точці». Звір, що приклад саме про $[a,b]$ (відрізок, а не інтервал).

^verify-p36-thm11

Приклад Шварца — теорема Вейєрштрасса про обмеженість неперервної функції на відрізку ([[an.02.08 Continuous functions on compact spaces|§02.08]]) і її контрапозиція. Корисно відразу побачити, що **обернена** хибна: $\operatorname{sign}x$ на $[-1,1]$ обмежена, але розривна. А умову «відрізок» не можна послабити до «інтервал»: $1/x$ на $]0,1]$ неперервна й необмежена.

### «Або» та «і» (с. 36) · *Inclusive or, and*

> [!def] Зв'язки «або» і «і» · с. 36 · *Disjunction, conjunction*
> - $A\vee B$ («$A$ або $B$»): виконано хоча б одне. Математичне «або» **не виключне**: $A$ і $B$ можуть виконуватись разом.
> - $A\wedge B$ («$A$ і $B$»): виконано обидва.
>
> *Спирається на:* —

^def-or-and

Приклад Шварца: $x\le0$ або $x\ge0$ — правильне для всіх $x$, і обидві умови разом виконані при $x=0$. Для класичної логіки зв'язки повністю задаються таблицями істинності, і найзручніше тримати в голові їхній переклад на мову множин з [[an.01.01 Sets. Elementary operations|§01.01]].

> [!prop] Словник «логіка ↔ множини» · *власне доповнення* · *Logic–set dictionary*
> Нехай $\{A\}=\{x\in E:\ A(x)\}$ — множина, де властивість $A$ виконана. Тоді
> $$\{A\wedge B\}=\{A\}\cap\{B\},\quad \{A\vee B\}=\{A\}\cup\{B\},\quad \{\neg A\}=\complement\{A\},$$
> $$\{A\Rightarrow B\}=\complement\{A\}\cup\{B\},\qquad (\forall x\in E:\ A\Rightarrow B)\iff \{A\}\subset\{B\}.$$
> Квантори — це перетин і об'єднання сім'ї: $\{x:\forall i\ A_i(x)\}=\bigcap_i\{A_i\}$, $\{x:\exists i\ A_i(x)\}=\bigcup_i\{A_i\}$.
>
> *Спирається на:* [[an.01.01 Sets. Elementary operations#^def-union-intersection|об'єднання й перетин]] · [[an.01.01 Sets. Elementary operations#^def-complement|доповнення]] · [[an.01.01 Sets. Elementary operations#^ax-separation|виділення]] · [[#^def-or-and|зв'язки]]

^prop-logic-sets

![[an.01.06-truth-tables.svg]]

Звідси теорема 11 у вигляді рисунка вище: $\{A\}\subset\{B\}\iff\complement\{B\}\subset\complement\{A\}$ — це друга [[an.01.01 Sets. Elementary operations#^thm-complement-props|властивість доповнення]]. А закони де Моргана ([[an.01.01 Sets. Elementary operations#^thm-de-morgan|§01.01]]) — це теорема 12 для одного квантора.

### Квантори й неперервність однією формулою (с. 37) · *Quantifiers*

> [!def] Квантори · с. 37 · *Universal and existential quantifiers* → [[Quantifiers]]
> $\forall$ («для всіх») — **квантор загальності**, $\exists$ («існує … таке, що») — **квантор існування**. Обмеження квантора пишуть у дужках: $(\forall\varepsilon>0)$, $(\exists x\in\mathbb R,\ |x-a|\le\eta)$. За змістом
> $$(\forall x,\ S):\ P\ \equiv\ \forall x\,(S\Rightarrow P),\qquad (\exists x,\ S):\ P\ \equiv\ \exists x\,(S\wedge P).$$
>
> *Спирається на:* [[#^def-implication|імплікація]] · [[#^def-or-and|«і»]]

^def-quantifiers

Розшифровка обмежених кванторів у другому рядку — наша, у Шварца її немає. Але саме вона пояснює, чому обмеження не заперечується: $\neg\forall x(S\Rightarrow P)=\exists x\,\neg(S\Rightarrow P)=\exists x(S\wedge\neg P)$.

Далі Шварц записує неперервність. Варто звернути увагу на нерівності: всюди $\le$, а не $<$. Для неперервності це байдуже (можна взяти менше $\eta$ чи $\varepsilon$), але в задачах про точне $\eta^*(a,\varepsilon)$ нижче різниця видна.

> [!def] Неперервність дійсної функції · (I, 6; 1) · *Continuity, ε–δ*
> $f:\mathbb R\to\mathbb R$ **неперервна в точці** $a$, якщо для кожного $\varepsilon>0$ існує $\eta>0$ таке, що з $|x-a|\le\eta$ випливає $|f(x)-f(a)|\le\varepsilon$. **Неперервна всюди**:
> $$(\forall a\in\mathbb R)(\forall\varepsilon>0)(\exists\eta>0)(\forall x\in\mathbb R,\ |x-a|\le\eta):\ |f(x)-f(a)|\le\varepsilon.$$
>
> *Спирається на:* [[#^def-quantifiers|квантори]]

^def-continuity-real

> [!verify] с. 37, формула (I, 6; 1)
> Звір: у скані $(\forall a\in\mathbb R)(\forall\varepsilon>0)(\exists\eta>0)(\forall x\in\mathbb R,\ |x-a|\le\eta):\ |f(x)-f(a)|\le\varepsilon$ — нестрогі нерівності в обох місцях; двокрапка перед властивістю $P$.

^verify-p37-continuity

### Теорема 12: заперечення формули з кванторами (с. 37–38) · *Negating quantified statements*

> [!thm] Теорема 12 · с. 37 · *Negation rule*
> Заперечення властивості, що містить кілька кванторів $\forall$, $\exists$ і властивість $P$, отримуємо, замінивши кожен $\forall$ на $\exists$, кожен $\exists$ на $\forall$, а $P$ — на $\neg P$. Обмеження кванторів не змінюються.
>
> *Спирається на:* [[#^def-quantifiers|квантори]] · [[#^ax-excluded-middle|виключене третє]] · [[an.01.01 Sets. Elementary operations#^thm-de-morgan|закони де Моргана]]

^thm-negation

Приклад Шварца — функція, розривна хоча б в одній точці:
$$(\exists a\in\mathbb R)(\exists\varepsilon>0)(\forall\eta>0)(\exists x\in\mathbb R,\ |x-a|\le\eta):\ |f(x)-f(a)|>\varepsilon.\qquad\text{(I, 6; 2)}$$

![[an.01.06-negation-anim.webp]]

> [!proof]- Доведення (індукція за кількістю кванторів)
> 1. **Один квантор $\forall$.** Твердження $(\forall x,\ S):P$ хибне ⟺ існує $x$ з $S$, для якого $P$ не виконано, тобто $(\exists x,\ S):\neg P$ — *[[#^def-quantifiers|розшифровка]]: $\neg\forall x(S\Rightarrow P)\iff\exists x\,\neg(S\Rightarrow P)$, а $\neg(S\Rightarrow P)\iff S\wedge\neg P$ за [[#^def-implication|таблицею імплікації]].*
> 2. **Один квантор $\exists$.** $(\exists x,\ S):P$ хибне ⟺ для всіх $x$ з $S$ маємо $\neg P$: $(\forall x,\ S):\neg P$ — *той самий розбір; цей напрям конструктивний.*
> 3. **Крок індукції.** Нехай правило правильне для $n-1$ кванторів і властивість має вигляд $(\forall x,\ S):Q$, де $Q$ містить $n-1$ кванторів. За кроком 1 її заперечення — $(\exists x,\ S):\neg Q$ — *крок 1, де роль $P$ грає $Q$.*
> 4. За припущенням індукції $\neg Q$ отримується з $Q$ заміною кванторів і $P\to\neg P$ — *індукція.* Разом — правило для $n$ кванторів. Випадок першого квантора $\exists$ — так само через крок 2.
>
> Код: `mathkit.core.logic.negate` (на скінченних моделях тест перевіряє $\operatorname{negate}(\varphi)=\neg\varphi$ для всіх $2^3$ розстановок кванторів і випадкових відношень). Lean: `Atlas.An0106.not_continuous_iff` — (I, 6; 2) з (I, 6; 1) тактикою `push Not`.

> [!verify] с. 37–38, теорема 12 і (I, 6; 2)
> Звір: (I, 6; 2) = $(\exists a\in\mathbb R)(\exists\varepsilon>0)(\forall\eta>0)(\exists x\in\mathbb R,\ |x-a|\le\eta):|f(x)-f(a)|>\varepsilon$. У доведенні Шварц пише «$(\forall x$, удовлетворяющий $S):P$» і заперечення «$(\exists x$, удовлетворяющий $S):\urcorner P$»; далі індукція за числом кванторів (с. 38, перший абзац).

^verify-p37-thm12

> [!gap] Що Шварц пропускає в теоремі 12
> - **Обмеження не заперечується.** Найчастіша студентська помилка — писати «$\exists\varepsilon\le0$» замість «$\exists\varepsilon>0$». Тест `test_negating_the_restriction_is_wrong` показує модель, де «заперечення з запереченим обмеженням» істинне разом з вихідним твердженням.
> - **Класичність.** Крок 2 (¬∃ = ∀¬) конструктивний, а крок 1 (¬∀ ⇒ ∃¬) — ні: щоб із «не для всіх» отримати конкретного свідка, потрібне виключене третє. Lean: `Atlas.An0106.not_exists_iff` — без аксіом, `Atlas.An0106.not_forall_iff` — `Classical.choice`.
> - **Порожня область.** $(\forall x\in\varnothing):P$ — правильне (*vacuous truth*), його заперечення $(\exists x\in\varnothing):\neg P$ — хибне. Правило працює й тут — це той самий $\bigcap_\varnothing=E$ з [[an.01.01 Sets. Elementary operations|§01.01]].
> - **Формула має бути передваренною** (*prenex*): усі квантори попереду. Шварц мовчки вважає саме так; «$(\forall x\,P)\Rightarrow Q$» спершу треба переписати як $\exists x\,(P\Rightarrow Q)$ (якщо $x$ не входить у $Q$).

### Порядок кванторів (с. 38) · *Order of quantifiers*

Тепер головне зауваження параграфа. Коли $\exists$ стоїть після інших кванторів, обрана ним змінна **може залежати** від усіх змінних, названих раніше. У (I, 6; 1) $\eta$ залежить від $a$ і від $\varepsilon$. Якщо його можна вибрати незалежно від $a$, функцію називають рівномірно неперервною.

> [!def] Рівномірна неперервність · (I, 6; 3) · *Uniform continuity* → [[Uniform continuity]]
> $$(\forall\varepsilon>0)(\exists\eta>0)(\forall a\in\mathbb R)(\forall x\in\mathbb R,\ |x-a|\le\eta):\ |f(x)-f(a)|\le\varepsilon.$$
>
> *Спирається на:* [[#^def-continuity-real|неперервність (I, 6; 1)]] · [[#^def-quantifiers|квантори]]

^def-uniform-continuity

![[an.01.06-epsilon-eta.svg]]

> [!prop] $\exists\forall\Rightarrow\forall\exists$ · с. 38 · *Moving ∃ to the left strengthens*
> Для будь-якої властивості $P(x,y)$: $(\exists y)(\forall x):P\ \Rightarrow\ (\forall x)(\exists y):P$. Обернене хибне. Зокрема, (I, 6; 3) ⇒ (I, 6; 1): рівномірно неперервна функція неперервна.
>
> *Спирається на:* [[#^def-quantifiers|квантори]] · [[#^def-uniform-continuity|рівномірна неперервність]]

^prop-quantifier-order

> [!proof]- Доведення
> 1. Нехай $y_0$ таке, що $P(x,y_0)$ для всіх $x$. Для кожного $x$ годиться той самий $y=y_0$ — *ми не використали нічого, крім означення кванторів.*
> 2. Обернене хибне: на $\mathbb N$ для «$x<y$» маємо $\forall x\,\exists y$ (беремо $y=x+1$), але не $\exists y\,\forall x$ (тоді $y<y$) — *контрприклад; Lean `Atlas.An0106.forall_exists_not_imp`.*
> 3. Для (I, 6; 3) ⇒ (I, 6; 1): $\eta$, знайдене для $\varepsilon$ в (I, 6; 3), годиться для кожного $a$ — *крок 1 для «блоку» $\forall a$ і $\exists\eta$; Lean `Atlas.An0106.uniform_imp_continuous`.*

![[an.01.06-quantifier-matrix.svg]]

Фраза Шварца «буква після $\exists$ може виявитись функцією всіх букв попередніх кванторів» — це **сколемізація**. Цікаво, що для нескінченних областей вона потребує аксіоми вибору: щоб із «для кожного $x$ є $y$» отримати одну функцію $x\mapsto y$, треба вибрати по $y$ одночасно для всіх $x$.

> [!prop] Сколемізація · *власне доповнення* · *Skolem functions*
> $(\forall x\in X)(\exists y\in Y):P(x,y)\iff$ існує $\varphi:X\to Y$ з $(\forall x\in X):P(x,\varphi(x))$.
>
> *Спирається на:* [[an.01.02 Maps. Functions#^ax-choice|аксіома вибору]] · [[#^def-quantifiers|квантори]]

^prop-skolem

> [!proof]- Доведення
> 1. ⇐: для $x$ беремо $y=\varphi(x)$ — *означення відображення.*
> 2. ⇒: множини $Y_x=\{y:P(x,y)\}$ непорожні для кожного $x$ — *умова.* Вибираємо по точці $\varphi(x)\in Y_x$ з усіх одразу — *[[an.01.02 Maps. Functions#^ax-choice|аксіома вибору]].*
>
> Для неперервності вибір не потрібен: можна взяти явне $\eta^*(a,\varepsilon)$ — найбільше допустиме (воно існує як sup, [[an.01.04 Order relations#^thm-lub-real|теорема 2 §4]]), або $\eta=\eta^*/2$. Lean: `Atlas.An0106.skolem` (`Classical.skolem`).

![[an.01.06-skolem.svg]]

Отже, рівномірна неперервність мовою функцій: **сколемівську функцію $\eta(a,\varepsilon)$ можна взяти незалежною від $a$** ⟺ $\inf_a\eta^*(a,\varepsilon)>0$ для кожного $\varepsilon$. На рисунку це видно: для $x^2$ лінії рівня розходяться до нуля, для $\sqrt x$ переріз обмежений знизу числом $\varepsilon^2$. Точні формули — задача 1.

Якщо переставити ще раз, отримаємо (I, 6; 4), і Шварц з усмішкою відзначає, що це «ще більше посилення»: функція стала.

> [!prop] (I, 6; 4) означає, що $f$ стала · с. 38–39
> Якщо $(\exists\eta>0)(\forall a\in\mathbb R)(\forall\varepsilon>0)(\forall x\in\mathbb R,\ |x-a|\le\eta):\ |f(x)-f(a)|\le\varepsilon$, то $f$ стала на $\mathbb R$.
>
> *Спирається на:* [[#^prop-quantifier-order|порядок кванторів]] · [[an.01.04 Order relations#^thm-lub-real|теорема 2 §4]] (архімедовість)

^prop-strong-constant

> [!proof]- Доведення (ланцюгом; у Шварца — через двійково-десяткову сітку)
> 1. Зафіксуємо $a$ і $x$ з $|x-a|\le\eta$. Число $u=|f(x)-f(a)|\ge0$ не перевищує жодного $\varepsilon>0$, отже, $u=0$ — *якби $u>0$, то $\varepsilon=u/2$ дало б $u\le u/2$.*
> 2. Тобто $f(x)=f(a)$ при $|x-a|\le\eta$ — *крок 1.*
> 3. Нехай $a$, $x$ довільні. Візьмемо $n\in\mathbb N$ з $n\eta\ge|x-a|$ — *архімедовість ℝ: інакше $\{k\eta\}$ мажорована, і $s=\sup_k k\eta$ дав би $s-\eta<k\eta$ для деякого $k$, тобто $(k+1)\eta>s$ — [[an.01.04 Order relations#^thm-lub-real|теорема 2 §4]].*
> 4. Точки $x_k=a+\frac kn(x-a)$, $k=0..n$, ідуть кроками $\frac{|x-a|}n\le\eta$ — *крок 3.* Тож $f(x_0)=f(x_1)=\dots=f(x_n)$ — *крок 2 для кожної пари сусідів.*
> 5. $f(a)=f(x)$ для будь-яких $a$, $x$ — *крок 4, $x_0=a$, $x_n=x$.*
>
> Lean: `Atlas.An0106.const_of_I64` (ланцюг з $n+1$ кроку, індукцією).

> [!verify] с. 38–39, (I, 6; 3), (I, 6; 4) і аргумент з $p/10^b$
> Звір: (I, 6; 3) = $(\forall\varepsilon>0)(\exists\eta>0)(\forall a\in\mathbb R)(\forall x\in\mathbb R,\ |x-a|\le\eta)$…; (I, 6; 4) = $(\exists\eta>0)(\forall a\in\mathbb R)(\forall\varepsilon>0)(\forall x\ldots)$. Аргумент Шварца на с. 38–39: $f(x)=f(a)$ на $[a-\eta,a+\eta]$, далі «выбирая в качестве $a$ все числа вида $p/10^b$, где целое $p$ изменяется от $-\infty$ до $+\infty$ и выбрано так, что $p/10^b\le\eta$, …». Фраза в перекладі, здається, зламана (мабуть, мається на увазі крок $1/10^b\le\eta$). Ми замінили її ланцюгом з рівних кроків.

^verify-p38-uniform

![[an.01.06-constant-chain.svg]]

> [!gap] (I, 6; 4) ⇒ стала — це властивість $\mathbb R$, а не логіки
> Доведення використовує, що будь-які дві точки з'єднуються ланцюгом кроків $\le\eta$. На $\mathbb Z$ з $\eta=\frac12$ умова (I, 6; 4) виконується для будь-якої функції. Точна межа — задача 4: для $E\subset\mathbb R$ висновок «стала» правильний ⟺ $E$ «без дірок». Це перша поява **зв'язності** ([[an.02.09 Connected spaces|§02.09]]).

### N.B.: наївна логіка і несуперечність (с. 39) · *Naive logic and consistency*

Наприкінці Шварц визнає, що вся глава — «наївна»: слова «множина», «існує», «випливає» вжито в побутовому сенсі, без формалізації. Математична логіка робить їх формальними знаками з правилами гри, як фігури в шахах. Тоді постає питання **несуперечності**: чи не можна в теорії довести і $P$, і $\neg P$?

> [!prop] З суперечності випливає все · с. 39 · *Principle of explosion*
> Якщо в теорії доведено $P$ і $\neg P$, то в ній доводиться будь-яке $Q$: $P\Rightarrow(P\vee Q)$ і $\bigl((P\vee Q)\wedge\neg P\bigr)\Rightarrow Q$.
>
> *Спирається на:* [[#^def-or-and|«або», «і»]] · [[#^def-implication|імплікація]]

^prop-explosion

![[an.01.06-explosion.svg]]

> [!verify] с. 39, N.B.
> Звір співвідношення: «$P\Rightarrow(P$ или $Q)$ и $((P$ или $Q)$ и $\urcorner P)\Rightarrow Q$ дают $(P$ и $\urcorner P)\Rightarrow Q$». І фінальну думку: якщо теорія множин суперечлива, треба «лише уменьшить число аксиом». Також фраза «еще не доказана ее непротиворечивость».

^verify-p39-nb

> [!gap] «Ще не доведена» — і не буде доведена засобами самої теорії
> Друга теорема Ґеделя про неповноту (1931): якщо ZFC несуперечлива, то її несуперечність **не доводиться в ZFC**. Тож формулювання Шварца «ещё не доказана» трохи оптимістичне: в межах самої теорії це неможливо в принципі. Можна довести відносну несуперечність: наприклад, ZF + аксіома вибору несуперечлива, якщо несуперечлива ZF (Ґедель, 1938), — і саме так з'ясовується, що вибір і континуум-гіпотеза ([[an.01.05 Cardinality. Countable sets|§01.05]]) «безпечні».

## Приклади й контрприклади

Кожна теорема параграфа має умову, яку легко загубити. Пройдемося по них.

> [!counterex] Обернена теорема не випливає з прямої
> $A$: «$f$ диференційовна в $a$», $B$: «$f$ неперервна в $a$». $A\Rightarrow B$ правильне, $B\Rightarrow A$ — ні: $|x|$ у нулі. Контрапозиція ж правильна: розривна функція не диференційовна.

> [!counterex] Обмеження квантора не заперечується
> $S$: «кожне $\varepsilon\in]0,1[$ задовольняє $\varepsilon^2<\varepsilon$» — правильне. Правильне заперечення: «існує $\varepsilon\in]0,1[$ з $\varepsilon^2\ge\varepsilon$» — хибне, як і має бути. «Заперечення» з запереченим обмеженням — «існує $\varepsilon\notin]0,1[$ з $\varepsilon^2\ge\varepsilon$» — правильне ($\varepsilon=2$). Виходить, що і $S$, і його «заперечення» правильні, тож це не заперечення.

> [!counterex] $\forall x\,\exists y$ без $\exists y\,\forall x$
> «Для кожного $x\in\mathbb R$ існує $M$ з $|f(x)|\le M$» правильне для **будь-якої** $f$ (беремо $M=|f(x)|$). «Існує $M$, що для всіх $x$…» — це обмеженість. Перестановка кванторів перетворює тавтологію на справжню властивість.

> [!counterex] Неперервна, але не рівномірно: $x^2$ на $\mathbb R$, $1/x$ на $]0,1]$, $\sin(1/x)$ на $]0,1]$
> Для $x^2$ свідок заперечення (I, 6; 3): $\varepsilon=1$; для будь-якого $\eta$ беремо $a=1/\eta$, $x=a+\eta$: $x^2-a^2=2+\eta^2>1$. Для $\sin(1/x)$: точки $x_k=\frac1{\pi/2+k\pi}$ мають значення $\pm1$ і зближуються до нуля, тож при $\varepsilon=1$ жодне $\eta$ не годиться.

> [!counterex] Без «$\mathbb R$ без дірок» (I, 6; 4) не дає сталої
> На $E=[0,1]\cup[2,3]$ функція $f=0$ на першому відрізку і $1$ на другому задовольняє (I, 6; 4) з $\eta=\frac12$. Див. задачу 4.

## Застосування

Логіка — найуніверсальніша частина книги: те, що тут сказано про порядок кванторів і заперечення, працює всюди, де є означення через «для всіх … існує».

### Machine learning / deep learning

![[an.01.06-adversarial.svg]]

> [!ml] Змагальні приклади — свідки заперечення
> Стійкість класифікатора $f$ у точці $x$ радіуса $\varepsilon$: $(\forall\delta,\ \|\delta\|\le\varepsilon):\ f(x+\delta)=f(x)$. За теоремою 12 її заперечення — $(\exists\delta,\ \|\delta\|\le\varepsilon):\ f(x+\delta)\ne f(x)$. Атака (FGSM, PGD) — це **пошук свідка** заперечення. Верифікатори нейромереж (Reluplex, Marabou, α,β-CROWN) роблять навпаки: кодують заперечення як задачу SMT чи MILP і доводять, що вона нерозв'язна (UNSAT ⇒ стійкість). Обмеження $\|\delta\|\le\varepsilon$ при цьому, як і в теоремі 12, не заперечується.

> [!ml] Узагальнення = рівномірна збіжність
> Закон великих чисел дає для **кожної** гіпотези $h$: $\forall h\ \forall\varepsilon\ \exists N$: емпіричний ризик близький до справжнього. Для навчання цього мало: ми вибираємо $h$ **після** того, як побачили дані, тож потрібно $\forall\varepsilon\ \exists N\ \forall h\in\mathcal H$ — рівномірна збіжність по класу. Різниця — це місце одного квантора, а ціна перестановки — VC-розмірність, складність Радемахера, covering numbers. Це той самий перехід (I, 6; 1) → (I, 6; 3).

> [!ml] Теорема про універсальну апроксимацію: що від чого залежить
> «$\forall f\in C(K)\ \forall\varepsilon>0\ \exists$ мережа $g$: $\sup_K|f-g|<\varepsilon$». Мережа (і її ширина) залежить від $f$ і $\varepsilon$ — сколемівська функція $(f,\varepsilon)\mapsto g$. Твердження «$\exists$ архітектура $\forall f$…» хибне, і саме тому існують оцінки складності апроксимації (Barron, Яроцький): вони кількісно описують, як ширина росте з $1/\varepsilon$.

### Scientific ML

> [!app] Збіжність чисельних схем і PINN
> Збіжність схеми: $\forall\varepsilon\ \exists h_0\ \forall h<h_0$: $\|u_h-u\|\le\varepsilon$. **Стійкість** вимагає більше — оцінки, рівномірної за кроком і за початковими даними: $\exists C\ \forall h\ \forall u_0$: $\|u_h(t)\|\le C\|u_0\|$. Теорема Лакса «стійкість + апроксимація ⇔ збіжність» — це твердження про те, як ці квантори взаємодіють. Для PINN і нейрооператорів питання те саме: збіжність на кожній задачі не означає рівномірної по класу коефіцієнтів (і саме рівномірна потрібна, щоб «натренувати один раз»).

### Ймовірність і статистика

![[an.01.06-modification.svg]]

> [!app] «Для кожного $t$ майже напевно» ≠ «майже напевно для кожного $t$»
> Процеси $X$ і $Y$ — **модифікації** одне одного, якщо $\forall t:\ P(X_t=Y_t)=1$, і **нерозрізненні**, якщо $P(\forall t:\ X_t=Y_t)=1$. Різниця — у порядку квантора $\forall t$ і «існує множина міри 1». Для незліченного $t$ нульові множини не можна об'єднати (зліченна адитивність, [[an.01.05 Cardinality. Countable sets|§01.05]]), і приклад на рисунку це показує. Так само збіжність **майже напевно** — $P(\forall\varepsilon\ \exists N\ \forall n\ge N:\ |X_n-X|\le\varepsilon)=1$ — сильніша за збіжність **за ймовірністю** — $\forall\varepsilon:\ P(|X_n-X|>\varepsilon)\to0$.

### Фізика й інженерія

> [!app] Стійкість за Ляпуновим — це неперервність
> Рівновага $x^*$ стійка, якщо $\forall\varepsilon\ \exists\delta\ \forall x_0,\ |x_0-x^*|\le\delta\ \forall t\ge t_0$: $|x(t)-x^*|\le\varepsilon$. Для неавтономних систем $\delta$ може залежати від $t_0$; якщо ні — стійкість **рівномірна**. Це знову (I, 6; 1) проти (I, 6; 3), і в теорії керування різниця суттєва: рівномірна стійкість витримує малі збурення, а нерівномірна — ні.

### Комп'ютерні науки

> [!app] SAT/SMT і верифікація: доводимо, заперечуючи
> Солвер не доводить $\forall x\,P(x)$ безпосередньо. Він шукає модель для $\exists x\,\neg P(x)$, і якщо її немає (UNSAT), то $P$ доведено. Перетворення специфікації — це теорема 12. Так перевіряють апаратні схеми (bounded model checking), компілятори (CompCert), смарт-контракти.

> [!app] Curry–Howard: контрапозиція — це композиція
> У теорії типів $A\Rightarrow B$ — тип функцій, $\neg A=A\to\bot$. Напрям 1° теореми 11 — програма `fun nb a => nb (h a)`: композиція $\neg B\circ h$. Напрям 2° програмою не записується — потрібна `Classical.em`. Сколемізація для типів — теорема: доведення $\forall x\,\exists y$ *є* функцією, що повертає пару $(y,\text{доведення})$. Тому в Lean `Classical.skolem` формулюється для `Prop`-існування (де свідка не можна витягти), а для `Σ`-типів аналогічне твердження — тривіальна проекція.

### Бази даних

![[an.01.06-kleene.svg]]

> [!app] SQL: $\forall$ через NOT EXISTS і NULL проти виключеного третього
> У SQL немає квантора $\forall$. «Студенти, що записались на **всі** курси» пишуть подвійним запереченням: студент, для якого **не існує** курсу, на який він **не** записаний: `NOT EXISTS (SELECT … WHERE NOT EXISTS (…))`. Це теорема 12: $\forall c\,P=\neg\exists c\,\neg P$ (*relational division*). А значення `NULL` вводить трьохзначну логіку Кліні, де $A\vee\neg A$ може бути UNKNOWN. Тому `WHERE x = 1 OR x <> 1` губить рядки з NULL, а `x NOT IN (підзапит з NULL)` повертає порожню множину. Виключене третє в SQL не виконується.

### Економіка й теорія ігор

![[an.01.06-minimax.svg]]

> [!app] Мінімакс — кількісна перестановка кванторів
> $\max_i\min_j a_{ij}\le\min_j\max_i a_{ij}$ — це «$\exists\forall\Rightarrow\forall\exists$» з числами замість істинності: гарантія, яку можна забезпечити, **вибравши першим** (∃ перед ∀), не більша за ту, яку маєш, **відповідаючи** (∀ перед ∃). Рівність (сідлова точка) — теорема фон Неймана для змішаних стратегій. У змагальному навчанні $\min_\theta\max_{\|\delta\|\le\varepsilon}L(\theta,x+\delta)$ — це саме гра, де захисник ходить першим.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| умова, висновок | hypothesis, conclusion | условие, заключение | hypothèse, conclusion |
| імплікація, «випливає» | implication, "implies" | «влечет» | implication, « entraîne » |
| обернена теорема | converse | обратная теорема | réciproque |
| необхідно і достатньо | necessary and sufficient, iff | необходимо и достаточно | il faut et il suffit |
| заперечення | negation | утверждение, противоположное $A$ | négation |
| принцип виключеного третього | law of excluded middle | принцип исключенного третьего | principe du tiers exclu |
| контрапозиція | contrapositive | (без назви, теорема 11) | contraposée |
| «або» (не виключне), «і» | (inclusive) or, and | «или», «и» | ou, et |
| квантор загальності / існування | universal / existential quantifier | квантор | quantificateur universel / existentiel |
| рівномірна неперервність | uniform continuity | равномерная непрерывность | continuité uniforme |
| сколемівська функція | Skolem function | — | fonction de Skolem |
| суперечлива теорія | inconsistent theory | противоречивая теория | théorie contradictoire |
| несуперечність | consistency | непротиворечивость | non-contradiction, cohérence |

> [!verify] Терміни на с. 36–39
> Російські терміни — зі скану: «условие», «заключение», «обратная теорема», «принцип исключенного третьего», «кванторы», «равномерно непрерывна», «противоречивая». Слова «контрапозиція» у Шварца немає — теорема 11 без назви. Французькі — за Бурбакі: *réciproque*, *tiers exclu*, *contraposée*.

^verify-terms-logic

## Код і тести

- Математика: `src/mathkit/core/logic.py`:
  - формули в передваренній формі (`Quant`, `Prenex`), обчислення на скінченних моделях, `negate` (теорема 12) і `negate_wrong` (типова помилка);
  - порядок кванторів на матрицях відношень (`forall_exists`, `exists_forall`, `skolem`);
  - підрахунок відношень (`count_forall_exists`, `count_exists_forall`, `gap_probability`);
  - точні модулі неперервності (`delta_square`, `delta_reciprocal`, `delta_sqrt`) і чисельна перевірка (`best_delta_numeric`);
  - функція Тома (`thomae`, `thomae_eta`, `thomae_bad_points`), ланцюги (`chain_components`), $x^n$ (`power_n_for`, `power_witness`).
- Тести: `tests/theorems/test_an_01_06_logic.py`:
  - теорема 11 і «вибух» — таблицями істинності;
  - теорема 12 — hypothesis на всіх розстановках трьох кванторів з обмеженням;
  - $\exists\forall\Rightarrow\forall\exists$ і сколемізація на випадкових матрицях;
  - відповіді всіх задач (точні $\eta^*$ проти бісекції, лічба відношень повним перебором).
- Рисунки: `src/mathkit/figures/analysis/an_01_set_theory_logic.py` — 16 SVG і 1 WebP.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch01/Logic.lean`
> - теорема 11 — `Atlas.An0106.contrapositive` (1°), `Atlas.An0106.contrapositive_iff`; виключене третє — `Atlas.An0106.excluded_middle`, `Atlas.An0106.not_not_eq`, `Atlas.An0106.imp_iff_not_or'`;
> - теорема 12 — `Atlas.An0106.not_exists_iff`, `Atlas.An0106.not_forall_iff`, `Atlas.An0106.not_forall_restricted`, (I, 6; 2) — `Atlas.An0106.not_continuous_iff`;
> - (I, 6; 1) і (I, 6; 3) — `Atlas.An0106.ContinuousEverywhere`, `Atlas.An0106.UniformlyContinuous'`, `Atlas.An0106.uniform_imp_continuous`;
> - порядок кванторів — `Atlas.An0106.exists_forall_imp`, `Atlas.An0106.forall_exists_not_imp`, `Atlas.An0106.skolem`;
> - (I, 6; 4) — `Atlas.An0106.eq_zero_of_abs_le_all`, `Atlas.An0106.const_of_I64`;
> - N.B. — `Atlas.An0106.explosion`, `Atlas.An0106.explosion_schwartz`.
>
> **Що показує `#print axioms`.** Напрям 1° контрапозиції і $\neg\exists\iff\forall\neg$ — **без жодної аксіоми**: це чиста конструктивна логіка. Повна контрапозиція і $\neg\forall\iff\exists\neg$ — `propext`, `Classical.choice`, `Quot.sound`: тут потрібне виключене третє, яке Lean виводить з вибору.

## Вправи

1. Запишіть заперечення за теоремою 12: (а) «послідовність $(u_n)$ збігається до $l$»; (б) «$(u_n)$ фундаментальна»; (в) «$f$ рівномірно неперервна на $E$»; (г) «$f$ обмежена на $E$».

> [!solution]- Розв'язок
> 1. (а) $(\forall\varepsilon>0)(\exists N)(\forall n\ge N):|u_n-l|\le\varepsilon$ → $(\exists\varepsilon>0)(\forall N)(\exists n\ge N):|u_n-l|>\varepsilon$ — *[[#^thm-negation|теорема 12]]; обмеження $\varepsilon>0$, $n\ge N$ лишились.* Словами: нескінченно багато членів поза $\varepsilon$-околом $l$.
> 2. (б) $(\forall\varepsilon>0)(\exists N)(\forall m,n\ge N):|u_m-u_n|\le\varepsilon$ → $(\exists\varepsilon>0)(\forall N)(\exists m,n\ge N):|u_m-u_n|>\varepsilon$.
> 3. (в) (I, 6; 3) на $E$ → $(\exists\varepsilon>0)(\forall\eta>0)(\exists a,x\in E,\ |x-a|\le\eta):|f(x)-f(a)|>\varepsilon$ — *порівняйте з (I, 6; 2): там $a$ фіксоване на початку, тут $a$ стоїть після $\forall\eta$ і може «тікати».*
> 4. (г) $(\exists M)(\forall x\in E):|f(x)|\le M$ → $(\forall M)(\exists x\in E):|f(x)|>M$.

2. Доведіть: $\forall x\,(P\wedge Q)\iff(\forall x\,P)\wedge(\forall x\,Q)$, але з $\forall x\,(P\vee Q)$ не випливає $(\forall x\,P)\vee(\forall x\,Q)$. Сформулюйте двоїсте для $\exists$.

> [!solution]- Розв'язок
> 1. На мові множин: $\{P\wedge Q\}=\{P\}\cap\{Q\}$, і $\{P\}\cap\{Q\}=E\iff\{P\}=E$ і $\{Q\}=E$ — *[[#^prop-logic-sets|словник]].*
> 2. $\{P\}\cup\{Q\}=E$ не означає, що одна з множин — уся $E$: $E=\mathbb Z$, $P$ — «$x$ парне», $Q$ — «$x$ непарне» — *контрприклад.*
> 3. Двоїсто: $\exists x\,(P\vee Q)\iff(\exists x\,P)\vee(\exists x\,Q)$, а з $(\exists x\,P)\wedge(\exists x\,Q)$ не випливає $\exists x\,(P\wedge Q)$ — *той самий приклад: парне і непарне існують, але не одне число.*

3. Покажіть, що без виключеного третього з $\neg B\Rightarrow\neg A$ виводиться лише $A\Rightarrow\neg\neg B$.

> [!solution]- Розв'язок
> 1. Нехай $h:\neg B\Rightarrow\neg A$ і дано $A$. Щоб довести $\neg\neg B$, тобто $\neg B\Rightarrow\bot$: з $\neg B$ маємо $\neg A$ — *$h$*, а $\neg A$ разом з $A$ дає $\bot$ — *означення $\neg A=A\Rightarrow\bot$.*
> 2. Отже, $A\Rightarrow\neg\neg B$ — конструктивно. Перехід $\neg\neg B\Rightarrow B$ — це рівно [[#^ax-excluded-middle|виключене третє]]; без нього крок 3 доведення [[#^thm-contrapositive|теореми 11]] не проходить.

4. Функція $f:\mathbb R\to\mathbb R$ **локально стала**: кожна точка $a$ має окіл, на якому $f$ стала. Доведіть, що $f$ стала (без посилань на зв'язність — через sup).

> [!solution]- Розв'язок
> 1. Зафіксуємо $a$ і нехай $S=\{t\ge a:\ f=f(a)\text{ на }[a,t]\}$. $a\in S$ — *тривіально.* Припустимо, $S$ мажорована, і $s=\sup S$ — *[[an.01.04 Order relations#^thm-lub-real|теорема 2 §4]].*
> 2. У точки $s$ є окіл $]s-r,s+r[$, де $f\equiv f(s)$ — *умова.* Є $t\in S$ з $t>s-r$ — *означення sup*, і тоді $f(s)=f(t)=f(a)$ — *$t\in S$, а $t$ лежить у тому самому околі.*
> 3. Тоді $f=f(a)$ на $[a,s+r/2]$: на $[a,t]$ — бо $t\in S$, на $[t,s+r/2]$ — бо це частина околу $s$. Отже, $s+r/2\in S$ — суперечність з $s=\sup S$.
> 4. Тож $S$ необмежена, і $f=f(a)$ на $[a,+\infty[$; ліворуч — симетрично.

5. Розташуйте за силою (від найслабшого) твердження про $f:\mathbb R\to\mathbb R$ і для кожної пари сусідніх наведіть функцію, що розділяє їх: (а) $\forall x\ \exists M:\ |f(x)|\le M$; (б) $\exists M\ \forall x:\ |f(x)|\le M$; (в) $\exists M\ \forall x\ \forall y:\ |f(x)-f(y)|\le M|x-y|$; (г) $\forall M>0\ \forall x\ \forall y:\ |f(x)-f(y)|\le M|x-y|$.

> [!solution]- Розв'язок
> 1. (а) правильне для **будь-якої** $f$ ($M=|f(x)|$) — *порядок ∀∃.*
> 2. (б) — обмеженість: $x$ задовольняє (а), але не (б).
> 3. (в) — ліпшицевість; (б) і (в) непорівнянні: $\sin(x^2)$ обмежена, не ліпшицева; $x$ — ліпшицева, не обмежена. Тому порядок «за силою» тут не лінійний.
> 4. (г) ⇒ $f$ стала: при $M\to0$ отримуємо $|f(x)-f(y)|=0$ — *як у кроці 1 доведення [[#^prop-strong-constant|(I, 6; 4)]].* (г) ⇒ (в) і (г) ⇒ (б).

## Задачі

*Практичні задачі рівня Демідовича: щось обчислити, побудувати явно, оцінити. Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Найкраще $\eta(a,\varepsilon)$

Для $f(x)=x^2$ на $\mathbb R$, $f(x)=\frac1x$ на $]0,1]$ і $f(x)=\sqrt x$ на $[0,+\infty[$ знайдіть **точне** значення $\eta^*(a,\varepsilon)=\sup\{\eta:\ |x-a|\le\eta\Rightarrow|f(x)-f(a)|\le\varepsilon\}$ (з $x$ у області визначення). Для кожної функції з'ясуйте, чи вона рівномірно неперервна. Для $\sqrt x$ доведіть, що $\eta=\varepsilon^2$ годиться для всіх $a$ і що жодне $\eta=C\varepsilon$ не годиться при малих $\varepsilon$.

> [!solution]- Розв'язок
> 1. **$x^2$.** Через парність досить $a\ge0$. На $[a-\eta,a+\eta]$ найбільше значення $x^2$ — $(a+\eta)^2$, і умова $(a+\eta)^2-a^2\le\varepsilon$ дає $\eta\le\sqrt{a^2+\varepsilon}-a$ — *розв'язуємо квадратну нерівність.*
> 2. Нижня межа не заважає: при $\eta\le a$ маємо $a^2-(a-\eta)^2=2a\eta-\eta^2<2a\eta+\eta^2\le\varepsilon$; при $\eta>a$ — $a^2\le\varepsilon$, бо тоді $\sqrt{a^2+\varepsilon}>2a$, тобто $\varepsilon>3a^2$ — *перебір двох випадків.*
> 3. Отже, $\eta^*(a,\varepsilon)=\sqrt{a^2+\varepsilon}-|a|=\dfrac{\varepsilon}{\sqrt{a^2+\varepsilon}+|a|}\sim\dfrac{\varepsilon}{2|a|}\to0$ при $|a|\to\infty$. $\inf_a\eta^*=0$ — не рівномірно неперервна — *сколемівська функція залежить від $a$ суттєво ([[#^prop-skolem|сколемізація]]).* На $[-M,M]$ годиться $\eta=\eta^*(M,\varepsilon)$, бо $\eta^*$ спадає за $|a|$.
> 4. **$1/x$.** Ліворуч від $a$: $\frac1x-\frac1a\le\varepsilon\iff x\ge\frac a{1+\varepsilon a}$, тобто $\eta\le a-\frac a{1+\varepsilon a}=\frac{\varepsilon a^2}{1+\varepsilon a}$. Праворуч обмеження слабше: $\frac{\varepsilon a^2}{1-\varepsilon a}$ (або жодного при $\varepsilon a\ge1$) — *та сама нерівність з іншого боку.*
> 5. $\eta^*(a,\varepsilon)=\dfrac{\varepsilon a^2}{1+\varepsilon a}\to0$ при $a\to0^+$ — не рівномірно неперервна. Свідок заперечення (вправа 1 (в)): $\varepsilon=1$; для даного $\eta$ беремо $a=\min(\eta,\frac12)$, $x=\frac a2$. Тоді $|x-a|=\frac a2\le\eta$, а $\frac1x-\frac1a=\frac1a\ge2>1$.
> 6. **$\sqrt x$.** Праворуч: $\sqrt x\le\sqrt a+\varepsilon\iff\eta\le2\varepsilon\sqrt a+\varepsilon^2$. Ліворуч: якщо $\sqrt a\le\varepsilon$, обмеження немає ($\sqrt x\ge0\ge\sqrt a-\varepsilon$); інакше $\eta\le a-(\sqrt a-\varepsilon)^2=2\varepsilon\sqrt a-\varepsilon^2$.
> 7. Тож $\eta^*=2\varepsilon\sqrt a+\varepsilon^2$ при $a\le\varepsilon^2$ і $2\varepsilon\sqrt a-\varepsilon^2$ при $a>\varepsilon^2$. Мінімум $\varepsilon^2$ — у $a=0$ (і як границя при $a\to\varepsilon^{2+}$): $\eta=\varepsilon^2$ годиться всюди — **рівномірно неперервна**. Цікаво, що $\eta^*$ має стрибок у $a=\varepsilon^2$: саме там ліва межа «вмикається».
> 8. $\eta=C\varepsilon$ не годиться: при $a=0$ потрібне $\eta\le\varepsilon^2<C\varepsilon$, щойно $\varepsilon<C$ — *крок 7.* Тобто $\sqrt x$ не ліпшицева (лише гельдерова з показником $\frac12$).
>
> **Відповідь:** $\eta^*=\frac{\varepsilon}{\sqrt{a^2+\varepsilon}+|a|}$; $\frac{\varepsilon a^2}{1+\varepsilon a}$; $2\varepsilon\sqrt a\pm\varepsilon^2$. Рівномірно неперервна лише $\sqrt x$. Тести: `test_delta_square`, `test_delta_reciprocal`, `test_delta_sqrt` (проти чисельної бісекції), `test_sqrt_is_uniformly_continuous_with_eps_squared`, `test_square_negation_witness`.
>
> ![[an.01.06-problem-deltas.svg]]

### Задача 2. Функція Тома

$t(x)=\frac1q$, якщо $x=\frac pq$ — нескоротний дріб ($q\ge1$), і $t(x)=0$ для ірраціональних $x$. (а) Доведіть, що $t$ розривна в кожній раціональній точці й неперервна в кожній ірраціональній. (б) Для $a=\frac{\sqrt2}2$ і $\varepsilon=\frac1{10}$ знайдіть $\eta^*(a,\varepsilon)$. Скільки точок $[0,1]$ мають $t(x)>\frac1{10}$?

> [!solution]- Розв'язок
> 1. **Раціональна $a=\frac pq$.** Візьмемо $\varepsilon=\frac1{2q}$. Будь-який відрізок $[a-\eta,a+\eta]$ містить ірраціональне $x$ — *напр., $a+\frac{\eta}{\sqrt2}$*, і $|t(x)-t(a)|=\frac1q>\varepsilon$. Це (I, 6; 2) у точці $a$ — *[[#^thm-negation|теорема 12]].*
> 2. **Ірраціональна $a$.** Нехай $\varepsilon>0$. Точки, де $t(x)>\varepsilon$, — це дроби $\frac pq$ з $q<\frac1\varepsilon$; на будь-якому обмеженому відрізку їх **скінченно** — *для кожного з скінченної кількості $q$ — скінченно $p$.*
> 3. $a$ серед них немає (вона ірраціональна), тож відстань $d$ від $a$ до найближчої такої точки додатна — *мінімум скінченної множини додатних чисел.* Для $\eta<d$ на $[a-\eta,a+\eta]$ маємо $t(x)\le\varepsilon$, тобто $|t(x)-t(a)|\le\varepsilon$. І $\eta^*=d$ — *при $\eta=d$ погана точка вже у відрізку.*
> 4. (б) $q\le9$. Найближчі до $0{,}70711$: $\frac57=0{,}71429$ (відстань $0{,}00718$), $\frac23=0{,}66667$, $\frac34=0{,}75$, $\frac79=0{,}77778$, $\frac58=0{,}625$. Дріб $\frac7{10}$ ближчий, але $t(\frac7{10})=\frac1{10}\le\varepsilon$ — *нестрога нерівність Шварца*.
> 5. Кількість точок: $0$ і $1$ ($q=1$) плюс $\sum_{q=2}^{9}\varphi(q)=1+2+2+4+2+6+4+6=27$, разом $29$ — *нескоротні $\frac pq\in]0,1[$ лічить функція Ейлера.*
>
> **Відповідь:** (б) $\eta^*=\frac57-\frac{\sqrt2}2\approx0{,}00718$; 29 точок. Тести: `test_thomae_eta_example`, `test_thomae_eta_is_the_distance_to_bad_points`.
>
> ![[an.01.06-problem-thomae.svg]]

### Задача 3. $x^n$: поточково, але не рівномірно

$f_n(x)=x^n$ на $[0,1[$. (а) Запишіть кванторами поточкову й рівномірну збіжність до $0$ і знайдіть найменше $N(x,\varepsilon)$. (б) Запишіть заперечення рівномірної збіжності й укажіть явних свідків. (в) Чи рівномірна збіжність на $[0,q]$, $q<1$?

> [!solution]- Розв'язок
> 1. (а) Поточкова: $(\forall x)(\forall\varepsilon>0)(\exists N)(\forall n\ge N):x^n\le\varepsilon$. Рівномірна: $(\forall\varepsilon>0)(\exists N)(\forall x)(\forall n\ge N):x^n\le\varepsilon$ — *різниця — місце $\forall x$, як (I, 6; 1) проти (I, 6; 3).*
> 2. $x^n$ спадає за $n$ при $0<x<1$, тож найменше $N$ — перше з $x^N\le\varepsilon$: $N(x,\varepsilon)=\lceil\ln\varepsilon/\ln x\rceil$ для $x>\varepsilon$, і $1$ інакше — *логарифмуємо, $\ln x<0$ обертає нерівність.*
> 3. $N(x,\frac14)\sim\frac{\ln4}{1-x}\to\infty$ при $x\to1^-$ — *$\ln x\sim x-1$.* Отже, одного $N$ на всі $x$ немає.
> 4. (б) Заперечення: $(\exists\varepsilon>0)(\forall N)(\exists x)(\exists n\ge N):x^n>\varepsilon$ — *теорема 12.* Свідки: $\varepsilon=\frac14$, $n=N$, $x_N=2^{-1/N}\in[0,1[$: $x_N^N=\frac12>\frac14$.
> 5. (в) На $[0,q]$: $\sup x^n=q^n\to0$, тож $N=\lceil\ln\varepsilon/\ln q\rceil$ годиться для всіх $x$ — *рівномірна.*
>
> **Відповідь:** $N(x,\varepsilon)=\lceil\ln\varepsilon/\ln x\rceil$; свідки $x_N=2^{-1/N}$; на $[0,q]$ — рівномірна. Тести: `test_power_witness`, `test_power_n_for_is_minimal`, `test_power_n_unbounded`.
>
> ![[an.01.06-problem-powers.svg]]

### Задача 4. Коли (I, 6; 4) дає сталу

Нехай $E\subset\mathbb R$ непорожня, і (I, 6; 4) розуміємо з $a,x\in E$. Доведіть: **кожна** $f:E\to\mathbb R$, що задовольняє (I, 6; 4), стала ⟺ в $E$ немає «дірок»: не існує $c$ і $r>0$ таких, що $]c-r,c+r[\cap E=\varnothing$, а $E$ має точки ліворуч і праворуч від $c$. Перевірте для $\mathbb Q$, $\mathbb R\setminus\mathbb Q$, $\mathbb Z$, $\{\frac1n\}\cup\{0\}$ і канторової множини.

> [!solution]- Розв'язок
> 1. Як у доведенні [[#^prop-strong-constant|(I, 6; 4)]], з умови: $f(x)=f(a)$ для $a,x\in E$, $|x-a|\le\eta$ — *$|f(x)-f(a)|\le\varepsilon$ для всіх $\varepsilon$.* Отже, $f$ стала на кожному **$\eta$-ланцюгу**: множині точок, які можна з'єднати кроками $\le\eta$ по $E$.
> 2. **⇐.** Нехай дірок немає, $x<y$ з $E$, $C$ — $\eta$-ланцюг точки $x$, і $s=\sup(C\cap[x,y])$ — *[[an.01.04 Order relations#^thm-lub-real|теорема 2 §4]].* Є $c\in C$ з $c>s-\frac\eta2$ — *означення sup.*
> 3. Якщо $y<s+\frac\eta2$, то $|y-c|<\eta$ і $y\in C$. Інакше інтервал $]s,s+\frac\eta2[$ містить точку $e\in E$ — *інакше це дірка: $E$ має $c\le s$ ліворуч і $y$ праворуч.* Тоді $|e-c|<\eta$, $e\in C\cap[x,y]$ і $e>s$ — суперечність з означенням $s$.
> 4. Отже, $y\in C$ — будь-які дві точки $E$ в одному ланцюгу, і $f$ стала — *крок 1.*
> 5. **⇒.** Якщо є дірка $]c-r,c+r[$, покладемо $f=0$ на $E\cap]-\infty,c[$ і $1$ на $E\cap]c,+\infty[$, $\eta=r$. Точки $E$ з різних боків відстоять на $\ge2r>\eta$ — *вони поза $]c-r,c+r[$*, тож (I, 6; 4) виконано, а $f$ не стала.
> 6. Приклади: $\mathbb Q$ і $\mathbb R\setminus\mathbb Q$ — без дірок (щільні); $\mathbb Z$ — дірка $]0,1[$; $\{\frac1n\}\cup\{0\}$ — дірка $]\frac12,1[$; канторова множина — дірка $]\frac13,\frac23[$. Мовою §2.2: дірок немає ⟺ **замикання $E$ — проміжок**.
>
> **Відповідь:** стала ⟺ замикання $E$ — проміжок; так для $\mathbb Q$, $\mathbb R\setminus\mathbb Q$, ні для решти. Тест: `test_chains_on_dense_and_gapped_sets`.
>
> ![[an.01.06-problem-chains.svg]]

### Задача 5. Скільки відношень переживають перестановку кванторів

Нехай $|X|=m$, $|Y|=n$. (а) Скільки відношень $R\subset X\times Y$ задовольняють $\forall x\,\exists y\,R$? (б) Скільки — $\exists y\,\forall x\,R$? (в) Для випадкового $R\subset[n]\times[n]$ (кожна пара незалежно з імовірністю $\frac12$) знайдіть $P(\forall\exists\wedge\neg\exists\forall)$ при $n=2,3$ і границю при $n\to\infty$.

> [!solution]- Розв'язок
> 1. (а) Рядки матриці незалежні, і кожен має бути ненульовим: $2^n-1$ варіант — *вимога «$\exists y$» для кожного рядка окремо.* Разом $(2^n-1)^m$.
> 2. (б) Нехай $A_j$ — відношення з повним стовпцем $j$. Для множини стовпців $J$: $|\bigcap_{j\in J}A_j|=2^{m(n-|J|)}$ — *решта клітинок вільні.* За формулою включення–виключення $|\bigcup A_j|=\sum_{k=1}^n(-1)^{k+1}\binom nk2^{m(n-k)}$.
> 3. (в) $\exists\forall\Rightarrow\forall\exists$ ([[#^prop-quantifier-order|порядок кванторів]]), тож шукана кількість — різниця (а) і (б). $n=2$: $9-7=2$, $P=\frac2{16}$. $n=3$: $343-169=174$, $P=\frac{174}{512}\approx0{,}34$.
> 4. Границя: $P(\forall\exists)=(1-2^{-n})^n\ge1-n2^{-n}\to1$ — *нерівність Бернуллі*; $P(\exists\forall)\le n\,2^{-n}\to0$ — *оцінка об'єднання.* Отже, $P\to1$: на великих множинах переставити квантори майже ніколи не можна.
>
> **Відповідь:** (а) $(2^n-1)^m$; (б) $\sum_k(-1)^{k+1}\binom nk2^{m(n-k)}$; (в) $\frac18$, $\frac{87}{256}$, $\to1$. Тести: `test_counts_by_brute_force`, `test_gap_probability_values`.
>
> ![[an.01.06-problem-relations.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p36-notation|позначення с. 36]], [[#^verify-p36-thm11|теорема 11 і приклад]], [[#^verify-p37-continuity|(I, 6; 1)]], [[#^verify-p37-thm12|теорема 12 і (I, 6; 2)]].
- [ ] Звірка зі сканом: [[#^verify-p38-uniform|(I, 6; 3), (I, 6; 4) і фраза з $p/10^b$]], [[#^verify-p39-nb|N.B.]], [[#^verify-terms-logic|терміни]].
- [ ] [[#^thm-contrapositive|Теорема 11]]: чому крок 1 конструктивний, а крок 3 — ні.
- [ ] [[#^thm-negation|Теорема 12]], крок 1: розшифровка обмеженого квантора $\neg(S\Rightarrow P)\iff S\wedge\neg P$.
- [ ] [[#^prop-strong-constant|(I, 6; 4)]], крок 3: архімедовість з теореми 2 §4.
- [ ] Задача 1, крок 2: нижня межа для $x^2$ справді не заважає.
- [ ] Задача 4, крок 3: чому $]s,s+\frac\eta2[$ без точок $E$ — це дірка.

## Відкриті питання

- #q Шварц називає виключене третє «принципом». Чи десь у т. 1 є доведення, що суттєво неконструктивне не лише через вибір, а через виключене третє (напр., теорема Больцано–Вейєрштрасса з бісекцією «ліва половина містить нескінченно багато точок або ні»)?
- #q Фраза на с. 39 про числа $p/10^b$ у перекладі виглядає зламаною. Як у французькому оригіналі?
- #q Рівномірна неперервність тут — означення-приклад. Теорема Гейне (неперервна на компакті ⇒ рівномірно неперервна) буде в [[an.02.08 Continuous functions on compact spaces|§02.08]]. Чи Шварц доводить її через сколемівську функцію $\eta(a,\varepsilon)$ і компактність, чи через послідовності?
- #q Чи з'явиться в книзі логіка вищого порядку (квантори по функціях: «існує $\eta(\cdot)$»), наприклад у варіаційному численні [[an.03.11 Calculus of variations|§03.11]]?
