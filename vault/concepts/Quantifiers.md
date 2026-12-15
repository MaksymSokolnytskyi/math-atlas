---
type: def
uk: "Квантори"
ru: "Кванторы"
fr: "Quantificateurs"
nodes: [an.01.06]
aliases: [Квантори, квантор загальності, квантор існування, заперечення кванторів, сколемізація]
---

# Quantifiers — квантори

> [!def] Означення
> $\forall$ — «для всіх», $\exists$ — «існує … таке, що». Обмежені квантори: $(\forall x,\ S):P\equiv\forall x\,(S\Rightarrow P)$, $(\exists x,\ S):P\equiv\exists x\,(S\wedge P)$.

## Головне

- **Заперечення** (теорема 12 Шварца): $\forall\leftrightarrow\exists$, $P\to\neg P$, обмеження не змінюються. $\neg\exists=\forall\neg$ конструктивне, $\neg\forall=\exists\neg$ потребує виключеного третього.
- **Порядок**: $\exists y\,\forall x\Rightarrow\forall x\,\exists y$, не навпаки. Змінна після $\exists$ — функція попередніх (сколемізація; для нескінченних областей — аксіома вибору).
- Мовою множин: $\forall$ — перетин сім'ї, $\exists$ — об'єднання; заперечення — закони де Моргана.

## Де зустрічається

- Шварц, [[an.01.06 Some basic notions of logic#^def-quantifiers|§01.06]], [[an.01.06 Some basic notions of logic#^thm-negation|теорема 12]], [[an.01.06 Some basic notions of logic#^prop-quantifier-order|порядок кванторів]].
- Усі означення через «$\forall\varepsilon\ \exists\delta$»: границі, неперервність, збіжність, стійкість.

## Пов'язане

- [[De Morgan laws]] · [[Uniform continuity]]
