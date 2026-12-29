---
type: concept
uk: "Гамма-функція"
ru: "Гамма-функция"
fr: "Fonction Gamma"
nodes: [ca.03.07]
aliases: [гамма-функція, Euler Gamma function, факторіал]
---

# Gamma function — гамма-функція

> [!def] Означення
> $\Gamma(z)=\int_0^\infty e^{-t}t^{z-1}dt$ при $\operatorname{Re}z>0$; далі — аналітичне продовження.

## Що варто пам'ятати

- $\Gamma(z+1)=z\Gamma(z)$, $\Gamma(n+1)=n!$, $\Gamma\left(\frac12\right)=\sqrt\pi$.
- Прості полюси $0,-1,-2,\dots$ з лишками $\frac{(-1)^k}{k!}$.
- $\int_0^\infty e^{-nt}t^{z-1}dt=\Gamma(z)n^{-z}$: місток від сум до інтегралів.

## Де зустрічається

- Шабат, [[ca.03.07 The concept of analytic continuation#^thm-gamma|§03.07]]: [[ca.03.07 The concept of analytic continuation#^task-heat|похідна дробового порядку]], [[ca.03.07 The concept of analytic continuation#^task-casimir|дзета-функція й сила Казимира]].

## Пов'язане

- [[Analytic continuation]] · [[Residue]]
