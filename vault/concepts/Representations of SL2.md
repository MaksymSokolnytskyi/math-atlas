---
type: concept
uk: "Представлення SL₂ і спін"
ru: "Представления SL₂"
fr: "Représentations de SL₂"
nodes: [al.12.04]
aliases: [представлення SL2, старша вага, highest weight, оператори сходів, ladder operators, унітарний прийом Вейля, unitary trick, редуктивна група, reductive group, правила відбору, selection rules, ізоспін, isospin, космічна дисперсія, cosmic variance]
---

# Representations of SL2 — представлення $SL_2$ і спін

> [!thm] Класифікація (Вінберг, §12.04)
> Для кожного $n\ge0$ — рівно одне незвідне представлення $R_n$, $\dim=n+1$, ваги $n,n-2,\dots,-n$. Модель — бінарні форми степеня $n$.

## Що варто пам'ятати

- $[H,E_\pm]=\pm2E_\pm$, $[E_+,E_-]=H$.
- $R_m\otimes R_n=R_{m+n}\oplus\dots\oplus R_{|m-n|}$, крок $2$.
- $SO_3$: лише $n=2l$, розмірність $2l+1$. Непарні $n$ — спінорні.
- Комплексна група й компактна дійсна форма мають ті самі інваріантні підпростори.
- $SO_4\cong(SU_2\times SU_2)/\pm$.

## Де зустрічається

- Вінберг, [[al.12.04 Linear representations of Lie groups#^thm-sl2|§12.04]]: [[al.12.04 Linear representations of Lie groups#^task-shells|оболонки водню]], [[al.12.04 Linear representations of Lie groups#^task-aurora|полярне сяйво]], [[al.12.04 Linear representations of Lie groups#^task-sky|реліктове випромінювання]], [[al.12.04 Linear representations of Lie groups#^task-delta|піони]].
- Код: `mathkit.core.sl2_representations`; Lean: `Atlas.Al1204`.

## Пов'язане

- [[Lie algebra]] · [[Lie group]]
