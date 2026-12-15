---
tags: [moc, generated]
---

# Перевірка

*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*


Усе, що чекає твоєї перевірки, по всіх нотатках. Галочки ставиш **у самій нотатці** (розділ «Перевірка»), а тут видно, що лишилось. Сторінки скану для звірки готує `uv run mathkit review <вузол> --render`. Коли в нотатці все закрито — статус вузла в `course/` можна міняти на `verified`.

**Відкрито 52 з 52 пунктів.**

| § | Статус | Відкрито | Звірка зі сканом |
|---|---|--:|---|
| [[an.01.01 Sets. Elementary operations#Перевірка\|§01.01]] | чернетка | 6 / 6 | с. — |
| [[an.01.02 Maps. Functions#Перевірка\|§01.02]] | чернетка | 7 / 7 | с. 13, 15, 16 |
| [[an.01.03 Equivalence relations. Quotient set#Перевірка\|§01.03]] | чернетка | 8 / 8 | с. 17, 18, 19, 20, 21 |
| [[an.01.04 Order relations#Перевірка\|§01.04]] | чернетка | 8 / 8 | с. 21, 22, 23, 24, 25, 26, 27 |
| [[an.01.05 Cardinality. Countable sets#Перевірка\|§01.05]] | чернетка | 9 / 9 | с. 27, 28, 29, 30, 31, 32, 33, 34, 35 |
| [[al.01.01 Introduction#Перевірка\|§01.01]] | чернетка | 7 / 7 | с. 9, 10, 11, 12 |
| [[al.01.02 Abelian groups#Перевірка\|§01.02]] | чернетка | 7 / 7 | с. 12, 13, 16, 17 |

## §01.01 Множини. Елементарні операції

- ☐ [[an.01.01 Sets. Elementary operations#^thm-powerset-card|Кількість частин]], доведення (2), крок 3: $A\mapsto A\setminus\{n\}$ справді бієкція другої групи на $\mathfrak P(E_{n-1})$ — перевір, що обернене $B\mapsto B\cup\{n\}$ потрапляє в другу групу.
- ☐ Там само, доведення (3): $\varphi\mapsto\varphi^{-1}(\{1\})$ обернене до $A\mapsto\mathbf 1_A$ з **обох** боків.
- ☐ Порожня сім'я: при $I=\emptyset$ обидва [[an.01.01 Sets. Elementary operations#^thm-de-morgan|закони де Моргана]] справджуються саме з домовленістю $\bigcap_\emptyset=E$ (підстав і переконайся).
- ☐ [[an.01.01 Sets. Elementary operations#^thm-de-morgan|Де Морган]], крок 4: друга формула з першої через $\complement\complement=\mathrm{id}$ — простеж, до якої сім'ї застосовано першу формулу.
- ☐ Три аксіоми ZF у тексті: чи згоден, що саме вони (а не, скажімо, аксіома пари) — мінімальна опора для цього параграфа.
- ☐ Гап про «ототожнення»: $((x,y),z)\mapsto(x,(y,z))$ — бієкція, але не рівність множин.

## §01.02 Відображення. Функції

Сторінки скану: с. 13, 15, 16 · `uv run mathkit review an.01.02 --render`

- ☐ Звірка зі сканом: [[an.01.02 Maps. Functions#^verify-p15-label|номер (I, 2; 3₂) на с. 15]].
- ☐ Звірка зі сканом: [[an.01.02 Maps. Functions#^verify-terms-maps|російські терміни на с. 13 і 16]].
- ☐ [[an.01.02 Maps. Functions#^thm-image-cap-injective|Образ перетину]], ⇒: вибір $A=\{x\}$, $B=\{x'\}$ — чому з $f(A\cap B)\ne\emptyset$ випливає $x=x'$.
- ☐ [[an.01.02 Maps. Functions#^thm-image-preimage-exact|Образ прообразу]], п. 1: $f(f^{-1}(B))=B\cap f(E)$ і перехід до сюр'єктивності через $B=F$.
- ☐ [[an.01.02 Maps. Functions#^thm-composition-props|Обернене твердження]], п. 3: ланцюжок рівностей для $g=f^{-1}$ — де саме працює асоціативність.
- ☐ [[an.01.02 Maps. Functions#^thm-one-sided-inverses|Односторонні обернені]]: для лівого потрібна $E\ne\emptyset$ (точка $x_0$), для правого — [[an.01.02 Maps. Functions#^ax-choice|аксіома вибору]]; крайній випадок $f:\emptyset\to\{1\}$.
- ☐ Гап про контраваріантність: $(u\circ w)^*=w^*\circ u^*$ — порядок справді обертається.

## §01.03 Відношення еквівалентності. Фактормножина

Сторінки скану: с. 17, 18, 19, 20, 21 · `uv run mathkit review an.01.03 --render`

- ☐ Звірка зі сканом: [[an.01.03 Equivalence relations. Quotient set#^verify-p21-typo|описка «$x-y\in E$» на с. 21]].
- ☐ Звірка зі сканом: [[an.01.03 Equivalence relations. Quotient set#^verify-terms-equiv|терміни на с. 17–21]].
- ☐ Гап про асимптотичну еквівалентність: $\frac1{1-\varepsilon}\le1+2\varepsilon$ при $\varepsilon\le\frac12$ і $(1+\varepsilon)^2\le1+3\varepsilon$ при $\varepsilon\le1$.
- ☐ [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint|Класи не перетинаються]], кроки 3–4: яка аксіома працює на якому кроці (симетричність потрібна лише в кроці 3).
- ☐ [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence|Еквівалентності ⟷ розбиття]], крок 3: обидва переходи взаємно обернені.
- ☐ [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal|Універсальна властивість]]: чому в п. 2 **не** потрібна аксіома вибору.
- ☐ [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group|Фактогрупа]], п. 1: тотожність $x'y'=a\,(xbx^{-1})\,xy$.
- ☐ [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model|Доповнення як модель]], сюр'єктивність: $x-x''=x'\in F$.

## §01.04 Відношення порядку

Сторінки скану: с. 21, 22, 23, 24, 25, 26, 27 · `uv run mathkit review an.01.04 --render`

- ☐ Звірка зі сканом: [[an.01.04 Order relations#^verify-p21-order-axioms|(I, 4; 1)]], [[an.01.04 Order relations#^verify-p24-thm2|теорема 2 і виноска с. 24]], [[an.01.04 Order relations#^verify-p25-envelope|(I, 4; 2)]], [[an.01.04 Order relations#^verify-p25-monotone|(I, 4; 3–4)]], [[an.01.04 Order relations#^verify-p26-footnotes|виноски с. 26]].
- ☐ Звірка зі сканом: [[an.01.04 Order relations#^verify-terms-order|терміни на с. 21–27]], особливо «вполне упорядочено».
- ☐ [[an.01.04 Order relations#^thm-lub-real|Характеризація теореми 2]], крок 3: чому з «$b_1\le x$ неможливе» випливає $x<b_1$ (потрібна повнота порядку).
- ☐ Гап про щільність: контрприклад $\{0\}\subset\mathbb Z$ з $b=1$ і чому зі строгим $b_1<x$ доведення не потребує середини.
- ☐ [[an.01.04 Order relations#^prop-inf-from-sup|inf як sup мінорант]], крок 2: $s$ — мінoранта $A$.
- ☐ [[an.01.04 Order relations#^prop-extended-complete|ℝ̄ повна]], кроки 3–5: розбір випадків з $\pm\infty$ в $A$.
- ☐ [[an.01.04 Order relations#^thm-preorder-quotient|Передпорядок → порядок]], крок 2 (коректність) і крок 4 (антисиметричність через класи).
- ☐ Розв'язок вправи 7, крок 3: де саме потрібна неперервність справа.

## §01.05 Потужності. Зліченні множини

Сторінки скану: с. 27, 28, 29, 30, 31, 32, 33, 34, 35 · `uv run mathkit review an.01.05 --render`

- ☐ Звірка зі сканом: [[an.01.05 Cardinality. Countable sets#^verify-p27-thm3|теорема 3]], [[an.01.05 Cardinality. Countable sets#^verify-p28-choice|виноска про вибір]], [[an.01.05 Cardinality. Countable sets#^verify-p29-power-laws|(I, 5; 1)]], [[an.01.05 Cardinality. Countable sets#^verify-p30-remarks|(I, 5; 2) і зауваження 1]], [[an.01.05 Cardinality. Countable sets#^verify-p31-footnote|виноска 2 с. 31]].
- ☐ Звірка зі сканом: [[an.01.05 Cardinality. Countable sets#^verify-p33-thm9|цифри 1–8 у теоремі 9]], [[an.01.05 Cardinality. Countable sets#^verify-p34-continuum|$16^\nu$]], [[an.01.05 Cardinality. Countable sets#^verify-p34-thm10|теорема 10]], [[an.01.05 Cardinality. Countable sets#^verify-p35-ch|рік Коена]], [[an.01.05 Cardinality. Countable sets#^verify-terms-cardinality|терміни]].
- ☐ [[an.01.05 Cardinality. Countable sets#^thm-bernstein|Бернштейн ланцюгами]], п. 6: чому $y$ типу $E$ чи $\infty$ обов'язково лежить в $f(E)$.
- ☐ Друге доведення Бернштейна, п. 5: чому $f(X_0)$ і $g^{-1}$ від решти разом дають усе $F$.
- ☐ Гап до [[an.01.05 Cardinality. Countable sets#^thm-aleph0-least|теореми 7]]: де саме в доведенні Шварца прихована умова «$\operatorname{card}E\le\nu$».
- ☐ [[an.01.05 Cardinality. Countable sets#^cor-countable-union|Наслідок 1°]]: крок 2 (вибір) і чому для $\mathbb Q$ та алгебраїчних чисел його можна уникнути.
- ☐ [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples|Наслідок 4°]], п. 1: ін'єктивність $f\mapsto f|_{\mathbb Q}$ спирається на неперервність — звір, що Шварц каже саме це.
- ☐ Задача 1, п. 3: класифікація ланцюгів, особливо точка $0$.
- ☐ Задача 6, п. 1: чому $P(\frac pq)\ne0$ (мінімальний многочлен).

## §01.01 Вступ

Сторінки скану: с. 9, 10, 11, 12 · `uv run mathkit review al.01.01 --render`

- ☐ Звірка зі сканом: [[al.01.01 Introduction#^verify-r-plus|$\mathbb R_+$ з нулем на с. 9 і «додатні числа» в прикладі 3 на с. 11]].
- ☐ Звірка зі сканом: [[al.01.01 Introduction#^verify-p11-digits|прочитання «числа однакових цифр»]] і контрприклад до асоціативності.
- ☐ Звірка зі сканом: [[al.01.01 Introduction#^verify-terms-intro|терміни на с. 9–12]].
- ☐ [[al.01.01 Introduction#^thm-transfer|Принцип перенесення]], доведення п. 1: ⇒ використовує лише сюр'єктивність, ⇐ — лише ін'єктивність; чи узгоджується це з двома контрприкладами (sgn і вкладення $A_3$).
- ☐ [[al.01.01 Introduction#^prop-translations-isomorphism|Приклад 4]], крок 1 і гап після нього: де саме потрібна комутативність і чому для $t_a(x)=a+x$ вона не потрібна.
- ☐ [[al.01.01 Introduction#^prop-exp-isomorphism|Приклад 3]]: кроки 3–4 бієктивності і роль умов $c\ne1$ та $y>0$; гап про розв'язки рівняння Коші.
- ☐ [[al.01.01 Introduction#^thm-isomorphism-equivalence|Ізоморфність — еквівалентність]], п. 2: обернене зберігає операцію.

## §01.02 Абелеві групи

Сторінки скану: с. 12, 13, 16, 17 · `uv run mathkit review al.01.02 --render`

- ☐ Звір зі сканом три місця `[!verify]`: [[al.01.02 Abelian groups#^verify-subtraction|посилання «(С2)–(С4)» при виведенні віднімання]], [[al.01.02 Abelian groups#^verify-def2|нумерацію «Определение 2» двічі]], [[al.01.02 Abelian groups#^verify-terms-abelian|терміни]].
- ☐ [[al.01.02 Abelian groups#^prop-neg-unique|Єдиність протилежного]]: чи переконує, що асоціативність потрібна саме в кроці 3 (контрприклад $\{e,a,b\}$)?
- ☐ [[al.01.02 Abelian groups#^prop-one-sided|Однобічні аксіоми]]: перевір контрприклад $a\circ b=a$ — правий нуль, лівий обернений, асоціативність, але не група.
- ☐ [[al.01.02 Abelian groups#^thm-general-associativity|Узагальнена асоціативність]]: доведення через «лівий хребет» — чи коректний крок 1 (існування вузла з неелементарним правим піддеревом)?
- ☐ [[al.01.02 Abelian groups#^prop-subgroup-criterion|Критерій підгрупи]], п. 4: перевір випадок $k=1$.
- ☐ [[al.01.02 Abelian groups#^thm-subgroups-of-r|Підгрупи ℝ]]: крок 2 (чому $\inf P\in P$ при $a>0$).
- ☐ Задачі: перевір відповіді $9/12/2$, $y\equiv3x\ (8)$ й індекс 8, $p+3$, $P(f)=\{0\}$, $14/4/4$, 21 значення $n$.
