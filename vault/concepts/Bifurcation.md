---
type: concept
uk: "Біфуркація"
ru: "Бифуркация"
fr: "Bifurcation"
nodes: [de.01.02]
aliases: [біфуркація, bifurcation, структурна стійкість, structural stability, груба система, біфуркація Гопфа, Hopf bifurcation, теорія катастроф, catastrophe theory]
---

# Bifurcation — біфуркація

> [!def] Означення (Арнольд, §2)
> Якісна перебудова фазового портрета при зміні параметра. *Груба* властивість — та, що зберігається за малої зміни рівнянь.

## Що варто пам'ятати

- Рівновага переживає збурення, якщо якобіан не нуль; цикл — якщо $\Phi'(A)\ne1$.
- М'яка втрата стійкості: амплітуда нового режиму росте як $\sqrt c$ (Гопф).
- Жорстка: стійкий режим зливається з нестійким і зникає стрибком; відстань між ними $\sim\sqrt\Delta$.
- Замкненість циклів Лотки — Вольтерра негруба.

## Де зустрічається

- Арнольд, [[de.01.02 Vector fields on the line#^def-robust|§01.02]]: [[de.01.02 Vector fields on the line#^ex-catastrophe|народження і смерть циклу]]; квота вилову — [[de.01.01 Phase spaces#^ex-quota|§01.01]].
- Код: `mathkit.core.line_fields.cycle_radii`; Lean: `Atlas.De0102`.

## Пов'язане

- [[Poincare map]] · [[Implicit function theorem]] · [[Ordinary differential equation]]
