---
type: concept
uk: "Гомологія"
ru: "Гомология"
fr: "Homologie"
nodes: [an.06.08, al.09.01, ca.07.05, ca.09.11]
aliases: [Гомологія, гомології, гомологічні цикли, homologous cycles, когомології, cohomology, homology group, числа Бетті]
---

# Homology — гомологія

> [!def] Означення (Шварц, гл. VI §8)
> Два цикли **гомологічні**, якщо їхня різниця — межа чогось компактного (з точністю до вироджених циклів). Класи утворюють абелеву групу. Дзеркально: замкнені форми **когомологічні**, якщо їхня різниця — точна форма.

## Що варто пам'ятати

- Інтеграл замкненої форми по циклу залежить лише від двох класів. Ненульовий інтеграл доводить одразу: форма не точна, цикл не межа.
- Гомотопні ⇒ гомологічні. Навпаки — ні: комутатор двох петель гомологічний нулю, але не стягується.
- $\mathbb R^N$ без $l$ точок: у розмірності $N-1$ група $\mathbb Z^l$ — по одному циклу на діру.
- На сітці це лінійна алгебра: $H_k=\operatorname{Ker}\partial_k/\operatorname{Im}\partial_{k+1}$, числа Бетті — різниці рангів.

## Де зустрічається

- Шварц, [[an.06.08 Applications of forms to algebraic topology#^def-homology|§06.08]]: теореми 41–61, [[an.06.08 Applications of forms to algebraic topology#^task-toric|торичний код]].
- Вінберг, [[al.09.01 Finitely generated abelian groups#^task-homology|§09.01]]: обчислення через нормальну форму Сміта.
- [[al.10.02 The commutator subgroup#^task-nails|Картина на цвяхах]]: що гомологія забуває.
- Код: `mathkit.core.cycle_index`; Lean: `Atlas.An0608`.

## Пов'язане

- [[Stokes' theorem]] · [[Differential form]] · [[Index and topological degree]] · [[Commutator subgroup]]
