---
type: concept
uk: "Алгебра Лі"
ru: "Алгебра Ли"
fr: "Algèbre de Lie"
nodes: [al.12.03]
aliases: [алгебра Лі, дужка Лі, Lie bracket, комутатор матриць, тотожність Якобі, Jacobi identity, приєднане представлення, adjoint representation, прецесія Томаса, Thomas precession, подвійне накриття, double cover, маятник Фуко, Foucault pendulum, геометрична фаза]
---

# Lie algebra — алгебра Лі

> [!def] Означення (Вінберг, §12.03)
> Простір з білінійною антикомутативною операцією $[\cdot,\cdot]$ і тотожністю Якобі. Для групи Лі $T(G)$ — алгебра Лі з $[A,B]=AB-BA$.

## Що варто пам'ятати

- $\exp tA\exp tB\exp(-tA)\exp(-tB)=E+t^2[A,B]+\dots$
- $\operatorname{Ad}(g)X=gXg^{-1}$, $\operatorname{ad}(A)X=[A,X]$, $\operatorname{Ad}(\exp A)=\exp\operatorname{ad}A$.
- $T(SO_3)$ — вектори з векторним добутком.
- $SU_2\to SO_3$ — на, ядро $\pm E$: повний оберт — це $-E$.

## Де зустрічається

- Вінберг, [[al.12.03 Tangent Lie algebra and the adjoint representation#^def-lie-algebra|§12.03]]: [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-coning|дрон]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-ball|куля]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-belt|кабелі]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-thomas|половинка Томаса]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-foucault|маятник Фуко]].
- Код: `mathkit.core.lie_brackets`; Lean: `Atlas.Al1203`.

## Пов'язане

- [[Lie group]] · [[Exponential map]]
