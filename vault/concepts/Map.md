---
type: def
uk: "Відображення"
ru: "Отображение"
fr: "Application"
nodes: [an.01.02]
aliases: [Відображення, функція, композиція]
---

# Map — відображення

> [!def] Означення
> Відображення $f:E\to F$ — трійка $(E,F,\Gamma)$, де графік $\Gamma\subset E\times F$ містить рівно одну пару $(x,y)$ для кожного $x\in E$. Область значень $F$ — частина даних. $F^E$ — множина всіх відображень, $|F^E|=|F|^{|E|}$.
>
> Композиція $g\circ f$: спершу $f$, потім $g$; асоціативна, $I$ — нейтральний елемент.

## Де зустрічається

- Шварц, [[an.01.02 Maps. Functions|§01.02]] (с. 11–17); «конечное множество» = область значень, не «скінченна».
- Код: `mathkit.core.finite_maps.Map`, `compose`, `all_maps`.

## Пов'язане

- [[Injection surjection bijection]] · [[Image and preimage]] · [[Left and right inverses]] · [[Pullback and pushforward of functions]] · [[Cartesian product]]
