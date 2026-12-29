---
type: concept
uk: "Ріманова поверхня"
ru: "Риманова поверхность"
fr: "Surface de Riemann"
nodes: [ca.03.09, an.07.04, ca.08.09]
aliases: [ріманова поверхня, рід поверхні, genus, пучок ростків, sheaf of germs]
---

# Riemann surface — ріманова поверхня

> [!def] Означення
> Комплексний многовид виміру $1$: гаусдорфів простір, у якому кожна точка має окіл-круг, а переходи між картами конформні. Ріманова поверхня *функції* — множина всіх її ростків: на ній функція однозначна.

## Що варто пам'ятати

- $\sqrt z$ — дві площини, склеєні навхрест; разом із $0$ і $\infty$ це сфера.
- Корінь із многочлена з чотирма точками розгалуження живе на торі, з $2g+2$ точками — на поверхні роду $g$.
- Склеювання за періодами: один період — циліндр, два — тор.
- Двоперіодична функція набуває кожного значення щонайменше двічі.

## Де зустрічається

- Шабат, [[ca.03.09 The concept of a Riemann surface#^thm-components|§03.09]]; Шварц, [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^def-riemann|§07.04]].
- Задачі: [[ca.03.09 The concept of a Riemann surface#^task-screen|тінь за стіною]], [[ca.03.09 The concept of a Riemann surface#^task-pendulum|уявний період маятника]], [[ca.03.09 The concept of a Riemann surface#^task-tiles|плитка на бублику]], [[ca.03.09 The concept of a Riemann surface#^task-cells|клітини-ґратки]].
- Код: `mathkit.core.riemann_surfaces`; Lean: `Atlas.Ca0309`.

## Пов'язане

- [[Branch point]] · [[Monodromy]] · [[Riemann sphere]] · [[Differentiable manifold]]
