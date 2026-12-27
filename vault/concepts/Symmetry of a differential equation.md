---
type: concept
uk: "Симетрія диференціального рівняння; подібність"
ru: "Симметрия дифференциального уравнения; подобие"
fr: "Symétrie d'une équation différentielle"
nodes: [de.01.06]
aliases: [симетрія рівняння, симетрія векторного поля, symmetry of a vector field, квазіоднорідність, quasihomogeneous equation, подібність, scaling, аналіз розмірностей, dimensional analysis, self-similarity, автомодельність]
---

# Symmetry of a differential equation — симетрія рівняння

> [!def] Означення (Арнольд, §6)
> Дифеоморфізм $g$ з $g_*v=v$ (або такий, що переводить у себе поле напрямів).

## Що варто пам'ятати

- Симетрія переводить розв'язки в розв'язки.
- Однопараметрична група симетрій розв'язує рівняння першого порядку: у координатах, де вона — зсув, змінні розділяються.
- Ваги: рівняння квазіоднорідне, коли обидві частини важать однаково; тоді $T'=e^{-rs}T$.
- Однорідна функція — власний вектор похідної вздовж ейлерового поля.

## Де зустрічається

- Арнольд, [[de.01.06 Symmetries#^thm-lie|§01.06]]: [[de.01.06 Symmetries#^ex-similarity|закон Кеплера]], [[de.01.06 Symmetries#^prop-blowup|роздуття]].
- Код: `mathkit.core.symmetries`; Lean: `Atlas.De0106`.

## Пов'язане

- [[Phase flow]] · [[Pushforward of a vector field]] · [[Group action]] · [[Projective space]]
