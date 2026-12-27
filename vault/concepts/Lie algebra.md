---
type: concept
uk: "Алгебра Лі"
ru: "Алгебра Ли"
fr: "Algèbre de Lie"
nodes: [al.12.03, de.02.10]
aliases: [алгебра Лі, дужка Лі, Lie bracket, комутатор матриць, комутатор полів, bracket of vector fields, тотожність Якобі, Jacobi identity, приєднане представлення, adjoint representation, прецесія Томаса, Thomas precession, подвійне накриття, double cover, маятник Фуко, Foucault pendulum, геометрична фаза]
---

# Lie algebra — алгебра Лі

> [!def] Означення (Вінберг, §12.03)
> Простір з білінійною антикомутативною операцією $[\cdot,\cdot]$ і тотожністю Якобі. Для групи Лі $T(G)$ — алгебра Лі з $[A,B]=AB-BA$.

## Що варто пам'ятати

- $\exp tA\exp tB\exp(-tA)\exp(-tB)=E+t^2[A,B]+\dots$
- $\operatorname{Ad}(g)X=gXg^{-1}$, $\operatorname{ad}(A)X=[A,X]$, $\operatorname{Ad}(\exp A)=\exp\operatorname{ad}A$.
- $T(SO_3)$ — вектори з векторним добутком.
- $SU_2\to SO_3$ — на, ядро $\pm E$: повний оберт — це $-E$.
- Для полів $L_aL_b-L_bL_a=L_{[a,b]}$, $[a,b]_i=L_ab_i-L_ba_i$; нуль рівно тоді, коли потоки комутують. Для лінійних полів $Ax$, $Bx$ це $(BA-AB)x$ — знак протилежний до матричного.

## Де зустрічається

- Вінберг, [[al.12.03 Tangent Lie algebra and the adjoint representation#^def-lie-algebra|§12.03]]: [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-coning|дрон]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-ball|куля]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-belt|кабелі]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-thomas|половинка Томаса]], [[al.12.03 Tangent Lie algebra and the adjoint representation#^task-foucault|маятник Фуко]].
- Арнольд, [[de.02.10 The derivative along a vector field and first integrals#^thm-bracket|§02.10]]: [[de.02.10 The derivative along a vector field and first integrals#^thm-commute|потоки, що комутують]].
- Код: `mathkit.core.lie_brackets`, `mathkit.core.first_integrals`; Lean: `Atlas.Al1203`, `Atlas.De0210`.

## Пов'язане

- [[Lie group]] · [[Exponential map]] · [[First integral]]
