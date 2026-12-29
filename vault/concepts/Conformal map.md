---
type: def
uk: "Конформне відображення"
ru: "Конформное отображение"
fr: "application conforme"
nodes: [ca.01.02, an.07.01]
aliases: [Конформне відображення, конформне відображення, conformal map, conformality, кругова властивість, антиконформне відображення]
---

# Conformal map — конформне відображення

> [!def] Означення (Шабат, §2)
> $f$ конформне в точці, якщо його дотичне відображення невироджене, зберігає орієнтацію і кути. Рівносильно: існує $f'(z_0)\neq0$. Конформне в області — у кожній точці, та ще й однолисте.

## Що варто пам'ятати

- $|f'|$ — розтяг, $\arg f'$ — поворот; обидва однакові в усіх напрямках.
- Зберігати кути, квадрати чи кола — для лінійного відображення те саме.
- Де $f'=0$, кути множаться: для $z^n$ у нулі — в $n$ разів.
- Композиція конформних конформна. Тому складну область «розпрямляють» ланцюжком простих відображень.

## Де зустрічається

- Шабат, [[ca.01.02 Functions of a complex variable#^def-conformal|§01.02]]: [[ca.01.02 Functions of a complex variable#^thm-conformal|критерій]], [[ca.01.02 Functions of a complex variable#^task-north|північ на карті]], [[ca.01.02 Functions of a complex variable#^task-seepage|котлован]].
- Шварц, [[an.07.01 Real vs complex differentiability#^task-maps|§07.01, Меркатор]].
- Код: `mathkit.core.conformal`; Lean: `Atlas.Ca0102`.

## Пов'язане

- [[Wirtinger derivatives]] · [[Complex potential]] · [[Riemann sphere]]
