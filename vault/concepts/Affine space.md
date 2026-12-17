---
type: def
uk: "Афінний простір"
ru: "Аффинное пространство"
fr: "Espace affine"
nodes: [an.03.01, al.07.01]
aliases: [Афінний простір, афінні простори, площина, афінна оболонка, барицентричні координати, барицентрична комбінація]
---

# Affine space — афінний простір

> [!def] Означення
> Множина точок $S$ з простою транзитивною дією векторного простору $V$: $p+(x+y)=(p+x)+y$, $p+0=p$, і для будь-яких $p,q$ є єдиний $\overrightarrow{pq}$ з $p+\overrightarrow{pq}=q$. Еквівалентно (Шварц) — рівність Шаля $\overrightarrow{ab}+\overrightarrow{bc}+\overrightarrow{ca}=0$ і бієктивність $x\mapsto\overrightarrow{ax}$. У mathlib — `AddTorsor V S`.

## Що варто пам'ятати

- Точки не додаються, але барицентричні комбінації $\sum\lambda_ip_i$ з $\sum\lambda_i=1$ означені і не залежать від початку відліку; комбінації з $\sum\lambda_i=0$ — вектори.
- Площина $p_0+U$: напрям $U$ однозначний, $p_0$ — будь-яка її точка; площини = множини розв'язків сумісних лінійних систем.
- $p_1+U_1$ і $p_2+U_2$ перетинаються ⇔ $\overrightarrow{p_1p_2}\in U_1+U_2$.
- Барицентричні координати відносно $n+1$ афінно незалежних точок — базисні функції P1 скінченних елементів; знаки координат ⇔ положення відносно симплекса.
- Над $\mathbb F_q$ — скінченні геометрії $AG(n,q)$ (гра SET — $AG(4,3)$).

## Де зустрічається

- Шварц, [[an.03.01 Affine spaces#^def-affine|§03.01]]: афінні простори як арена диференціального числення, [[an.03.01 Affine spaces#^def-barycenter|барицентр]].
- Вінберг, [[al.07.01 Affine spaces#^def-1|§07.01]]: [[al.07.01 Affine spaces#^thm-1|теорема 1]], [[al.07.01 Affine spaces#^thm-2|площини = розв'язки систем]], [[al.07.01 Affine spaces#^thm-3|перетин]], [[al.07.01 Affine spaces#^thm-4|теорема 4]], барицентричні координати, Чева й Менелай.
- Код: `mathkit.core.affine`.
- mathlib: `AddTorsor`, `AffineSubspace`, `affineSpan`, `AffineIndependent`, `Finset.affineCombination`.

## Пов'язане

- [[Affine group]] · [[Affine map]] · [[Vector space]]
