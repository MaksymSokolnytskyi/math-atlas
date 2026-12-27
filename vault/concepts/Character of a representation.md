---
type: concept
uk: "Характер представлення"
ru: "Характер представления"
fr: "Caractère d'une représentation"
nodes: [al.11.04]
aliases: [Характер представлення, характер групи, character, таблиця характерів, character table, групова алгебра, group algebra, співвідношення ортогональності, orthogonality relations, центральна функція, class function]
---

# Character of a representation — характер представлення

> [!def] Означення (Вінберг, §11.4)
> $\chi(g)=\operatorname{tr}R(g)$. Стала на класах спряженості; $\chi(e)=\dim R$.

## Що варто пам'ятати

- Незвідних характерів стільки, скільки класів; вони ортонормовані: $\frac1n\sum\chi_i\overline{\chi_j}=\delta_{ij}$.
- Кратність $R_i$ в $R$ — $(\chi|\chi_i)$; незвідність — $(\chi|\chi)=1$.
- $\sum n_i^2=|G|$.
- Дія на множині: $\chi(g)$ — кількість нерухомих точок.
- $\chi_{RS}=\chi_R\chi_S$; $\chi_{S^2R},\chi_{\Lambda^2R}=\frac12(\chi(g)^2\pm\chi(g^2))$.
- Для циклічної групи це дискретне перетворення Фур'є.

## Де зустрічається

- Вінберг, [[al.11.04 Linear representations of finite groups#^thm-3|§11.04]]: [[al.11.04 Linear representations of finite groups#^task-methane|метан]], [[al.11.04 Linear representations of finite groups#^task-crystal|кольори іонів]], [[al.11.04 Linear representations of finite groups#^task-hydrogen|водень]], [[al.11.04 Linear representations of finite groups#^task-shuffle|тасування]].
- Код: `mathkit.core.characters`; Lean: `Atlas.Al1104`.

## Пов'язане

- [[Semisimple algebra]] · [[Schur's lemma]] · [[Group averaging]] · [[Group action]]
