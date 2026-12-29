---
type: concept
uk: "Індекс і топологічний степінь"
ru: "Индекс и топологическая степень"
fr: "Indice et degré topologique"
nodes: [an.06.08, ca.04.10, ca.10.13]
aliases: [Індекс циклу, winding number, число обертів, топологічний степінь, topological degree, Rouché, теорема Руше, теорема Брауера, Brouwer fixed point]
---

# Index and topological degree — індекс і топологічний степінь

> [!def] Означення (Шварц, гл. VI §8)
> **Індекс** циклу $\Gamma$ розмірності $N-1$ відносно точки $a\notin\Gamma$ — скільки разів $\Gamma$ обгортає $a$: $I(\Gamma;a)=\frac1{S_N}\int_\Gamma\omega_a$, де $\omega_a$ — форма тілесного кута. **Степінь** $H:V\to\mathbb R^N$ у точці $a$ — індекс $H(\partial V)$ відносно $a$.

## Що варто пам'ятати

- Індекс цілий і не змінюється, поки цикл не зачепить точку. При перетині — стрибок на $1$.
- Рахувати можна інтегралом або променем: перетини зі знаками.
- Степінь — кількість розв'язків $H(x)=a$ зі знаками. Степінь $\ne0$ ⇒ розв'язок є. Обернене хибне.
- **Руше:** збурення, менше за $\|H-a\|$ на межі, степеня не змінює.
- Наслідки: Даламбер, Брауер, Жордан — Брауер, «їжака не причесати».

## Де зустрічається

- Шварц, [[an.06.08 Applications of forms to algebraic topology#^def-index|§06.08]]: теореми 61–69.
- [[an.06.08 Applications of forms to algebraic topology#^task-chern|Квантований ефект Холла]], [[an.06.08 Applications of forms to algebraic topology#^task-vortices|вихори]], [[an.06.08 Applications of forms to algebraic topology#^task-roots|корені з гарантією]].
- [[an.06.06 Integration of forms on an oriented manifold#^task-linking|Число зачеплення]] — степінь відображення тора на сферу.
- Шабат, [[ca.04.10 Geometric principles#^thm-argument|§04.10]]: принцип аргументу; [[ca.04.10 Geometric principles#^task-chatter|вібрація різця]], [[ca.04.10 Geometric principles#^task-outbreak|спалах хвороби]].
- Код: `mathkit.core.cycle_index`; Lean: `Atlas.An0608`.

## Пов'язане

- [[Homology]] · [[Integral of a differential form]] · [[Differential form]]
