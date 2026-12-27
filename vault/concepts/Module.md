---
type: concept
uk: "Модуль над кільцем"
ru: "Модуль над кольцом"
fr: "Module sur un anneau"
nodes: [al.09.03]
aliases: [Модуль, module, модуль над кільцем, module over a ring, підмодуль, submodule, циклічний модуль, cyclic module, анулятор, annihilator, вільний модуль, free module, інваріантні множники, invariant factors, супровідна матриця, companion matrix, форма Сміта, Smith normal form, підпростір Крилова, персистентна гомологія]
---

# Module — модуль над кільцем

> [!def] Означення (Вінберг, гл. 9 §3)
> Абелева група $M$ з множенням на елементи кільця $A$: аксіоми векторного простору, але скаляри — з кільця.

## Що варто пам'ятати

- $\mathbb Z$-модуль — абелева група; $K[t]$-модуль — простір з оператором; підмодуль — інваріантний підпростір.
- Циклічний модуль: $A/I$. Базису може не бути ($\mathbb Z_n$).
- Над кільцем головних ідеалів: $M\cong A^r\oplus A/(u_1)\oplus\dots\oplus A/(u_m)$, $u_i\mid u_{i+1}$, єдино.
- Для оператора $u_i$ — з форми Сміта матриці $tE-A$; $u_m$ — мінімальний многочлен, $\prod u_i$ — характеристичний.
- Подібність не залежить від поля; $A\sim A^{\mathsf T}$.
- Один інваріантний множник ⇔ є циклічний вектор ⇔ досить одного входу керування.

## Де зустрічається

- Вінберг, [[al.09.03 Modules over principal ideal domains#^thm-5|§09.03]]: [[al.09.03 Modules over principal ideal domains#^thm-4|форма Сміта]], [[al.09.03 Modules over principal ideal domains#^thm-6|жорданова форма]].
- Окремий випадок — [[al.09.01 Finitely generated abelian groups#^thm-6|§09.01]].
- Код: `mathkit.core.pid_modules`; Lean: `Atlas.Al0903`; mathlib: `Module`, `Module.AEval`.

## Пов'язане

- [[Ideal]] · [[Finitely generated abelian group]] · [[Jordan normal form]] · [[Minimal polynomial]]
