---
type: thm
uk: "Теорема Коші — Пікара; нерівність Гронуолла"
ru: "Теорема Коши — Пикара; неравенство Гронуолла"
fr: "Théorème de Cauchy-Lipschitz ; inégalité de Gronwall"
nodes: [an.05.02]
aliases: [Теорема Коші — Пікара, теорема Коші — Ліпшиця, Picard–Lindelöf theorem, нерівність Гронуолла, послідовні наближення, перший інтеграл, апріорна оцінка, система безпеки]
---

# Picard-Lindelof theorem — теорема Коші — Пікара

> [!thm] Формулювання (Шварц, теорема 1)
> Якщо $\vec L$ неперервне й локально ліпшицеве за $y$, а простір значень повний, то задача $y'=\vec L(x,y)$, $y(x_0)=y_0$ має на інтервалі безпеки єдиний розв'язок — нерухому точку $\Phi f=y_0+\int_{x_0}^x\vec L(\xi,f)\,d\xi$.

## Що варто пам'ятати

- Ліпшиць — за єдиність, лінійний ріст — за глобальне існування.
- Гронуолл: $\|f'\|\le\mu\|f\|+\nu$ ⇒ $\|f(x)\|\le(\|f(x_0)\|+\frac\nu\mu)e^{\mu|x-x_0|}-\frac\nu\mu$.
- Без умови Ліпшиця: $y'=3y^{2/3}$ має нескінченно багато розв'язків з $y(0)=0$.
- На компактному многовиді розв'язки живуть вічно.
- У mathlib — `IsPicardLindelof`, `gronwallBound`.

## Де зустрічається

- Шварц, [[an.05.02 Existence and uniqueness theorems#^thm-1|§05.02]]: [[an.05.02 Existence and uniqueness theorems#^thm-4|глобальне існування]], [[an.05.02 Existence and uniqueness theorems#^thm-5|залежність від параметра]], [[an.05.02 Existence and uniqueness theorems#^thm-manifold|поля на многовидах]].
- Код: `mathkit.core.cauchy_problem`; Lean: `Atlas.An0502`.

## Пов'язане

- [[Ordinary differential equation]] · [[Contraction mapping]] · [[Complete metric space]]
