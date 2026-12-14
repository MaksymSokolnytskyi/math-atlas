---
tags: [moc, generated]
---

# Перевірка

*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*


Усе, що чекає твоєї перевірки, по всіх нотатках. Галочки ставиш **у самій нотатці** (розділ «Перевірка»), а тут видно, що лишилось. Сторінки скану для звірки готує `uv run mathkit review <вузол> --render`. Коли в нотатці все закрито — статус вузла в `course/` можна міняти на `verified`.

**Відкрито 21 з 21 пунктів.**

| § | Статус | Відкрито | Звірка зі сканом |
|---|---|--:|---|
| [[01.01 Sets. Elementary operations#Перевірка\|§01.01]] | чернетка | 6 / 6 | с. — |
| [[01.02 Maps. Functions#Перевірка\|§01.02]] | чернетка | 7 / 7 | с. 13, 15, 16 |
| [[01.03 Equivalence relations. Quotient set#Перевірка\|§01.03]] | чернетка | 8 / 8 | с. 17, 18, 19, 20, 21 |

## §01.01 Множини. Елементарні операції

- ☐ [[01.01 Sets. Elementary operations#^thm-powerset-card|Кількість частин]], доведення (2), крок 3: $A\mapsto A\setminus\{n\}$ справді бієкція другої групи на $\mathfrak P(E_{n-1})$ — перевір, що обернене $B\mapsto B\cup\{n\}$ потрапляє в другу групу.
- ☐ Там само, доведення (3): $\varphi\mapsto\varphi^{-1}(\{1\})$ обернене до $A\mapsto\mathbf 1_A$ з **обох** боків.
- ☐ Порожня сім'я: при $I=\emptyset$ обидва [[01.01 Sets. Elementary operations#^thm-de-morgan|закони де Моргана]] справджуються саме з домовленістю $\bigcap_\emptyset=E$ (підстав і переконайся).
- ☐ [[01.01 Sets. Elementary operations#^thm-de-morgan|Де Морган]], крок 4: друга формула з першої через $\complement\complement=\mathrm{id}$ — простеж, до якої сім'ї застосовано першу формулу.
- ☐ Три аксіоми ZF у тексті: чи згоден, що саме вони (а не, скажімо, аксіома пари) — мінімальна опора для цього параграфа.
- ☐ Гап про «ототожнення»: $((x,y),z)\mapsto(x,(y,z))$ — бієкція, але не рівність множин.

## §01.02 Відображення. Функції

Сторінки скану: с. 13, 15, 16 · `uv run mathkit review an.01.02 --render`

- ☐ Звірка зі сканом: [[01.02 Maps. Functions#^verify-p15-label|номер (I, 2; 3₂) на с. 15]].
- ☐ Звірка зі сканом: [[01.02 Maps. Functions#^verify-terms-maps|російські терміни на с. 13 і 16]].
- ☐ [[01.02 Maps. Functions#^thm-image-cap-injective|Образ перетину]], ⇒: вибір $A=\{x\}$, $B=\{x'\}$ — чому з $f(A\cap B)\ne\emptyset$ випливає $x=x'$.
- ☐ [[01.02 Maps. Functions#^thm-image-preimage-exact|Образ прообразу]], п. 1: $f(f^{-1}(B))=B\cap f(E)$ і перехід до сюр'єктивності через $B=F$.
- ☐ [[01.02 Maps. Functions#^thm-composition-props|Обернене твердження]], п. 3: ланцюжок рівностей для $g=f^{-1}$ — де саме працює асоціативність.
- ☐ [[01.02 Maps. Functions#^thm-one-sided-inverses|Односторонні обернені]]: для лівого потрібна $E\ne\emptyset$ (точка $x_0$), для правого — [[01.02 Maps. Functions#^ax-choice|аксіома вибору]]; крайній випадок $f:\emptyset\to\{1\}$.
- ☐ Гап про контраваріантність: $(u\circ w)^*=w^*\circ u^*$ — порядок справді обертається.

## §01.03 Відношення еквівалентності. Фактормножина

Сторінки скану: с. 17, 18, 19, 20, 21 · `uv run mathkit review an.01.03 --render`

- ☐ Звірка зі сканом: [[01.03 Equivalence relations. Quotient set#^verify-p21-typo|описка «$x-y\in E$» на с. 21]].
- ☐ Звірка зі сканом: [[01.03 Equivalence relations. Quotient set#^verify-terms-equiv|терміни на с. 17–21]].
- ☐ Гап про асимптотичну еквівалентність: $\frac1{1-\varepsilon}\le1+2\varepsilon$ при $\varepsilon\le\frac12$ і $(1+\varepsilon)^2\le1+3\varepsilon$ при $\varepsilon\le1$.
- ☐ [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint|Класи не перетинаються]], кроки 3–4: яка аксіома працює на якому кроці (симетричність потрібна лише в кроці 3).
- ☐ [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence|Еквівалентності ⟷ розбиття]], крок 3: обидва переходи взаємно обернені.
- ☐ [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal|Універсальна властивість]]: чому в п. 2 **не** потрібна аксіома вибору.
- ☐ [[01.03 Equivalence relations. Quotient set#^thm-quotient-group|Фактогрупа]], п. 1: тотожність $x'y'=a\,(xbx^{-1})\,xy$.
- ☐ [[01.03 Equivalence relations. Quotient set#^thm-complement-model|Доповнення як модель]], сюр'єктивність: $x-x''=x'\in F$.
