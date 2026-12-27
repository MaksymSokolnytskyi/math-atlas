---
type: concept
uk: "Орієнтація"
ru: "Ориентация"
fr: "Orientation"
nodes: [an.06.02]
aliases: [Орієнтація, orientation, орієнтований простір, форма об'єму, volume form, мішаний добуток, mixed product, векторний добуток, vector product, cross product, аксіальний вектор, axial vector, псевдовектор, псевдоскаляр, хіральність, chirality]
---

# Orientation — орієнтація

> [!def] Означення (Шварц, гл. VI §2)
> Вибір одного з двох класів впорядкованих базисів дійсного простору; класи розрізняє знак визначника переходу. Рівносильно: вибір ненульової $N$-форми з точністю до додатного множника.

## Що варто пам'ятати

- Класів два, і це дві компоненти зв'язності $GL_N(\mathbb R)$.
- Комплексний простір орієнтований канонічно: $J_{\mathbb R}=|J_{\mathbb C}|^2$.
- Метрика + орієнтація = форма об'єму = мішаний добуток $N$ векторів.
- Векторний добуток $N-1$ векторів: $(Z|Y)=\xi(Y,X_1,\dots,X_{N-1})$.
- $(AX)\times(AY)=\det A\cdot A^{-\mathsf T}(X\times Y)$ — нормалі.
- Аксіальні величини ($L$, $B$, спін) змінюють знак з орієнтацією; $E\cdot B$ — псевдоскаляр.

## Де зустрічається

- Шварц, [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-two-classes|§06.02]]: [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-10|теорема 10]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11|теорема 11]].
- Код: `mathkit.core.orientation`; Lean: `Atlas.An0602`; mathlib: `Orientation`, `Module.Basis.orientation`.

## Пов'язане

- [[Exterior form]] · [[Euclidean space]] · [[Change of variables]]
