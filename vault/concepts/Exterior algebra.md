---
type: def
uk: "Алгебра Грассмана (зовнішня алгебра)"
ru: "Алгебра Грассмана (внешняя алгебра)"
fr: "Algèbre extérieure"
nodes: [al.08.04]
aliases: [Алгебра Грассмана, Зовнішня алгебра, Exterior algebra, Grassmann algebra, зовнішній добуток, бівектор, полівектор, плюккерові координати, многовид Грассмана, пфаффіан, формула Коші — Біне]
---

# Exterior algebra — алгебра Грассмана

> [!def] Означення (Вінберг, гл. 8 §4)
> $\Lambda(V)=\bigoplus_p\Lambda^p(V)$ — асоціативна алгебра, породжена $V$ зі співвідношеннями $x\wedge x=0$. Базис $\Lambda^p(V)$ — $e_{i_1}\wedge\dots\wedge e_{i_p}$, $i_1<\dots<i_p$.

## Що варто пам'ятати

- $\dim\Lambda^p=\binom np$, $\dim\Lambda=2^n$; $u\wedge v=(-1)^{pq}v\wedge u$.
- $a_1\wedge\dots\wedge a_p=0$ ⇔ вектори залежні; інакше це «підпростір + орієнтований об'єм».
- Координати — мінори; $\Lambda^n\mathcal A=\det\mathcal A$; $\det(\mathcal E+t\mathcal A)=\sum t^p\operatorname{tr}\Lambda^p\mathcal A$.
- $\det A=(\operatorname{pf}A)^2$ для кососиметричної $A$.
- Нормування (61): у Вінберга з $\frac1{p!}$, в аналізі зазвичай без.

## Де зустрічається

- Вінберг, [[al.08.04 The Grassmann algebra#^def-exterior-algebra|§08.04]]: [[al.08.04 The Grassmann algebra#^thm-1|підпростори]], [[al.08.04 The Grassmann algebra#^thm-2|співвідношення Плюккера]], [[al.08.04 The Grassmann algebra#^thm-3|пфаффіан]].
- Код: `mathkit.core.grassmann`; Lean: `Atlas.Al0804`.

## Пов'язане

- [[Symmetric algebra]] · [[Tensor product]] · [[Exterior form]]
