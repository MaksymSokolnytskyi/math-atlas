---
type: concept
uk: "Інтегральна формула Коші"
ru: "Интегральная формула Коши"
fr: "Formule intégrale de Cauchy"
nodes: [an.07.02, ca.02.04]
aliases: [Інтегральна формула Коші, теорема Коші, Cauchy theorem, голоморфна функція, holomorphic function, вітка логарифма, branch of the logarithm]
---

# Cauchy integral formula — інтегральна формула Коші

> [!def] Твердження (Шварц, гл. VII §2)
> $f$ голоморфна ⇔ $f\,dz$ замкнена. Тому $\int_\Gamma f\,dz=0$ для кожної межі $\Gamma$, а для $a$ всередині $\Gamma=\partial V$
> $$f(a)=\frac1{2\pi i}\int_\Gamma\frac{f(z)}{z-a}dz .$$
> Для $a$ зовні цей інтеграл дорівнює нулю.

## Що варто пам'ятати

- Контур можна рухати, поки він не зачепить особливість.
- $\int\frac{dz}z=2\pi i$: коло навколо дірки — цикл, але не межа.
- На однозв'язній області є первісна; якщо нуля в ній немає — є й логарифм.
- Довільна функція на контурі дає інтеграл Коші зі стрибком, рівним їй.
- Дискретна формула біля межі неточна; ділення на суму для $f=1$ це виправляє.

## Де зустрічається

- Шварц, [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9|§07.02]]: [[an.07.02 Holomorphic functions. Cauchy integral formulas#^task-escher|Ешер]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^task-nodes|поле біля межі]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^task-causality|причинність]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^task-wall|обернення Лапласа]].
- Шабат, [[ca.02.04 The integral#^thm-formula|§02.04]]: [[ca.02.04 The integral#^task-rotor|вітрильний ротор]], [[ca.02.04 The integral#^task-ring|кільце датчиків]], [[ca.02.04 The integral#^task-tail|хвіст затримок]], [[ca.02.04 The integral#^task-robot|робот на шнурі]].
- Код: `mathkit.core.cauchy`, `mathkit.core.path_integrals`; Lean: `Atlas.An0702`, `Atlas.Ca0204`.

## Пов'язане

- [[Wirtinger derivatives]] · [[Homology]] · [[Index and topological degree]]
