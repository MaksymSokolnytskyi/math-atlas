---
type: concept
uk: "Алгебра з діленням"
ru: "Алгебра с делением"
fr: "Algèbre à division"
nodes: [al.11.06]
aliases: [Алгебра з діленням, тіло, skew field, division ring, теорема Фробеніуса, теорема Веддерберна, узагальнені кватерніони, generalized quaternions, октави, octonions, код Аламуті, Alamouti code]
---

# Division algebra — алгебра з діленням

> [!def] Означення (Вінберг, §11.6)
> Асоціативна алгебра з одиницею, у якій кожен ненульовий елемент має обернений.

## Що варто пам'ятати

- Над $\mathbb R$: $\mathbb R,\mathbb C,\mathbb H$ (Фробеніус). Скінченні — поля (Веддерберн).
- $D(\alpha,\beta)$ ділить ⇔ норма не має ненульових нулів.
- Після розширення поля центральна $D$ стає $L_n(P)$; $\dim D=n^2$.
- Ізоморфізм максимальних підполів — спряження.
- Ендоморфізми незвідного представлення — алгебра з діленням; звідси три типи дійсних представлень.

## Де зустрічається

- Вінберг, [[al.11.06 Division algebras#^thm-4|§11.06]]: [[al.11.06 Division algebras#^task-antennas|код Аламуті]], [[al.11.06 Division algebras#^task-levels|рівні енергії]], [[al.11.06 Division algebras#^task-grains|зерна металу]], [[al.11.06 Division algebras#^task-stars|зоряний датчик]].
- Код: `mathkit.core.division_algebras`; Lean: `Atlas.Al1106`.

## Пов'язане

- [[Semisimple algebra]] · [[Character of a representation]]
