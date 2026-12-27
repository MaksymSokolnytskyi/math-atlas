---
type: concept
uk: "Група Галуа"
ru: "Группа Галуа"
nodes: [al.10.06]
aliases: [Група Галуа, розширення Галуа, Galois extension, сепарабельний многочлен, separable polynomial, автоморфізм Фробеніуса, Frobenius automorphism, нерухоме поле, fixed field]
---

# Galois group — група Галуа

> [!def] Означення (Вінберг, гл. 10 §6)
> Скінченне розширення $L/K$ — розширення Галуа, якщо $|\operatorname{Aut}_KL|=\dim_KL$; тоді $\operatorname{Gal}L/K=\operatorname{Aut}_KL$.

## Що варто пам'ятати

- Автоморфізмів ніколи не більше, ніж вимір. Рівність ⇔ нерухомі лише елементи $K$.
- Поле розкладу сепарабельного многочлена — розширення Галуа; група вкладається в перестановки коренів.
- Орбіта елемента = корені його мінімального многочлена.
- $\operatorname{Gal}\mathbb F_{p^n}/\mathbb F_p$ — циклічна, твірна $x\mapsto x^p$. $\operatorname{Gal}\mathbb Q(e^{2\pi i/n})/\mathbb Q\cong\mathbb Z_n^*$.
- Дискримінант — квадрат ⇔ група з парних перестановок.
- Степені множників за модулем $p$ = довжини циклів елемента групи.

## Де зустрічається

- Вінберг, [[al.10.06 Galois extensions#^def-galois|§10.06]]: [[al.10.06 Galois extensions#^task-centrifuge|центрифуга]], [[al.10.06 Galois extensions#^task-period|період три]], [[al.10.06 Galois extensions#^task-groups|група за статистикою]], [[al.10.06 Galois extensions#^task-bch|код БЧХ]].
- Код: `mathkit.core.galois`; Lean: `Atlas.Al1006`; mathlib: `IsGalois`.

## Пов'язане

- [[Algebraic extension]] · [[Group action]] · [[Simple group]] · [[Commutator subgroup]]
