---
type: concept
uk: "Алгебраїчне розширення"
ru: "Алгебраическое расширение"
fr: "Extension algébrique"
nodes: [al.09.05]
aliases: [Алгебраїчне розширення, Algebraic extension, скінченне розширення, степінь розширення, поле розкладу, splitting field, скінченне поле, finite field, автоморфізм Фробеніуса, Frobenius, цілий елемент, integral element, ціле замикання, integral closure, кільце цілих, ring of integers, алгебраїчне число, кругове поле]
---

# Algebraic extension — алгебраїчне розширення

> [!def] Означення (Вінберг, гл. 9 §5)
> Розширення $L\supset K$, у якому кожен елемент — корінь ненульового многочлена над $K$. Степінь — $\dim_KL$.

## Що варто пам'ятати

- $K[x]/(h)$, $h$ незвідний ⇒ поле розмірності $\deg h$.
- Степені у вежі перемножуються.
- Алгебраїчні числа — поле; цілі алгебраїчні — кільце.
- Скінченне поле — рівно одне на кожне $q=p^n$: корені $x^q-x$; $\mathbb F_{p^m}\subset\mathbb F_{p^n}$ ⇔ $m\mid n$.
- Цілий елемент: старший коефіцієнт $1$ ⇔ $A[u]$ — скінченнопороджений модуль.
- $\operatorname{rk}\mathbb Z_K=\dim_{\mathbb Q}K$; у $\mathbb Q(\sqrt d)$ при $d\equiv1\ (4)$ є половинки.

## Де зустрічається

- Вінберг, [[al.09.05 Algebraic extensions#^def-finite|§09.05]]: [[al.09.05 Algebraic extensions#^thm-7|скінченні поля]], [[al.09.05 Algebraic extensions#^thm-12|цілі замикання]], [[al.09.05 Algebraic extensions#^task-crystal|квазікристали]].
- Код: `mathkit.core.algebraic_extensions`; Lean: `Atlas.Al0905`; mathlib: `Algebra.IsAlgebraic`, `IsIntegral`, `GaloisField`, `NumberField`.

## Пов'язане

- [[Field]] · [[Ideal]] · [[Noetherian ring]] · [[Module]]
