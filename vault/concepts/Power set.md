---
type: def
uk: "Множина всіх частин"
ru: "Множество всех частей"
fr: "Ensemble des parties"
nodes: [an.01.01]
aliases: [Множина всіх частин, булеан]
---

# Power set — множина всіх частин

> [!def] Означення
> $\mathfrak P(E)$ (також $2^E$) — множина всіх частин $E$. Якщо $|E| = n$, то $|\mathfrak P(E)| = 2^n$.

## Де зустрічається

- Шварц, [[an.01.01 Sets. Elementary operations|§01.01]] (с. 9–10): означення, $2^n$ двома способами (біном і рекурсія).
- Бієкція $\mathfrak P(E)\cong\{0,1\}^E$ через індикатори — [[an.01.01 Sets. Elementary operations|§01.01]], доведення (3); позначення $F^E$ — [[an.01.02 Maps. Functions|§01.02]].
- Теорема Кантора $\operatorname{card}\mathfrak P(E)>\operatorname{card}E$ і $\mathfrak P(\mathbb N)\cong\mathbb R$ — [[an.01.05 Cardinality. Countable sets#^thm-cantor|§01.05]]; повна ґратка $\mathfrak P(E)$ у доведенні Бернштейна — [[an.01.05 Cardinality. Countable sets#^thm-bernstein|§01.05]].

## Пов'язане

- [[De Morgan laws]] — $\complement$ як інволюція $\mathfrak P(E)$, що обертає порядок.
- [[Image and preimage]] — $f^{-1}: \mathfrak P(F)\to\mathfrak P(E)$ — гомоморфізм булевих алгебр.
- Кантор: $|E| < |\mathfrak P(E)|$ — гл. I §5.
