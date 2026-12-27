---
type: concept
uk: "Напівпроста алгебра"
ru: "Полупростая алгебра"
fr: "Algèbre semi-simple"
nodes: [al.11.03]
aliases: [Напівпроста алгебра, радикал алгебри, проста алгебра, simple algebra, слідова форма, trace form, теорема Веддерберна, Wedderburn–Artin theorem, комутант, центр алгебри]
---

# Semisimple algebra — напівпроста алгебра

> [!def] Означення (Вінберг, §11.3)
> Скінченновимірна асоціативна алгебра без ненульових нільпотентних ідеалів.

## Що варто пам'ятати

- При характеристиці $0$: напівпроста ⇔ слідова форма $\operatorname{tr}T(ab)$ невироджена. Її ядро — радикал.
- Напівпроста — сума простих. Над алгебраїчно замкненим полем — блочні матриці, $\dim A=\sum n_i^2$.
- Кількість блоків — вимір центра — кількість незвідних представлень.
- Комутант має ту саму будову, але блоки — розміру кратностей.
- Для $\mathbb R[t]/(h)$ сигнатура форми — кількість дійсних коренів.

## Де зустрічається

- Вінберг, [[al.11.03 Finite-dimensional associative algebras#^thm-5|§11.03]]: [[al.11.03 Finite-dimensional associative algebras#^task-dirac|матриці Дірака]], [[al.11.03 Finite-dimensional associative algebras#^task-shelter|захищений кубіт]], [[al.11.03 Finite-dimensional associative algebras#^task-equilibria|рівноваги]], [[al.11.03 Finite-dimensional associative algebras#^task-doubling|подвоєння]].
- Код: `mathkit.core.associative`; Lean: `Atlas.Al1103`.

## Пов'язане

- [[Schur's lemma]] · [[Group averaging]]
