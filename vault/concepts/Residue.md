---
type: concept
uk: "Лишок"
ru: "Вычет"
fr: "Résidu"
nodes: [an.07.04, ca.02.06, ca.10.13]
aliases: [Лишок, лишок функції, residue theorem, теорема про лишки, полюс, pole, мероморфна функція, meromorphic function, істотно особлива точка, принцип аргументу]
---

# Residue — лишок

> [!def] Означення (Шварц, гл. VII, с. 376)
> Коефіцієнт $c_{-1}$ при $\frac1{z-a}$ у ряді Лорана. Інтеграл форми $f(z)\,dz$ по малому колу навколо $a$ — це $2\pi i\,c_{-1}$.

## Що варто пам'ятати

- $\int_\Gamma f\,dz=2\pi i\sum\operatorname{Res}$: решта степенів по замкненому контуру зникає.
- Лишок має форма $f\,dz$, а не функція: при заміні змінної зберігається лише він.
- На компактній поверхні, зокрема на сфері Рімана, сума всіх лишків нульова.
- Лишок $\frac{f'}{f-c}$ — кратність кореня. Тому обхід по контуру рахує корені.
- Полюси з лишками плюс поведінка на нескінченності визначають функцію: котангенс — сума, синус — добуток.

## Де зустрічається

- Шварц, [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^thm-19|§07.04]]: [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^task-beads|протон-кільце]], [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^task-howling|свист мікрофона]], [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^task-vortices|вихори]], [[an.07.04 Meromorphic functions. Poles, essential singularities, residues#^task-swap|обмін мод]].
- Шабат, [[ca.02.06 Laurent series and singular points#^thm-residue|§02.06]]: [[ca.02.06 Laurent series and singular points#^task-echo|луна]], [[ca.02.06 Laurent series and singular points#^task-queue|черга]].
- [[an.06.08 Applications of forms to algebraic topology#^thm-64|§06.08]]: лишки замкнених форм у $\mathbb R^N$.
- Код: `mathkit.core.residues`; Lean: `Atlas.An0704`.

## Пов'язане

- [[Laurent series]] · [[Cauchy integral formula]] · [[Index and topological degree]] · [[Maximum principle]]
