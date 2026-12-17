---
type: def
uk: "Мінімальний многочлен"
ru: "Минимальный многочлен"
fr: "Polynôme minimal"
nodes: [al.06.05]
aliases: [Мінімальний многочлен, анулюючий многочлен, теорема Гамільтона — Келі, Cayley–Hamilton theorem]
---

# Minimal polynomial — мінімальний многочлен

> [!def] Означення
> Зведений многочлен $m_{\mathcal A}$ найменшого степеня з $m_{\mathcal A}(\mathcal A)=0$. Кожен анулюючий многочлен ділиться на $m_{\mathcal A}$ (ядро гомоморфізму $K[t]\to L(V)$ — головний ідеал).

## Що варто пам'ятати

- За жордановою формою $m_{\mathcal A}=\prod(t-\lambda_i)^{m_i}$, $m_i$ — найбільша клітина; $f_{\mathcal A}=\prod(t-\lambda_i)^{k_i}$ — кратності.
- Діагоналізовність ⇔ $m_{\mathcal A}$ без кратних коренів (перевіряється через $\gcd(m,m')$).
- Гамільтон — Келі: $m_{\mathcal A}\mid f_{\mathcal A}$, тобто $f_{\mathcal A}(\mathcal A)=0$.

## Де зустрічається

- Вінберг, [[al.06.05 Functions of a linear operator#^def-minpoly|§06.05]] (с. 266–268): [[al.06.05 Functions of a linear operator#^lemma-1|лема 1]], [[al.06.05 Functions of a linear operator#^thm-1|теорема 1 і наслідки]].
- Код: `mathkit.core.matrix_functions.minimal_polynomial`.
- mathlib: `minpoly`, `minpoly.dvd`, `Matrix.aeval_self_charpoly`.

## Пов'язане

- [[Jordan normal form]] · [[Eigenvector]] · [[Matrix exponential]]
