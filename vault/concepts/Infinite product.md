---
type: def
uk: "Нескінченний добуток"
ru: "Бесконечное произведение"
fr: "Produit infini"
nodes: [an.02.16]
aliases: [Нескінченний добуток, добуток Ейлера, збіжний добуток]
---

# Infinite product — нескінченний добуток

> [!def] Означення
> $\prod u_n$ **збігається**, якщо часткові добутки мають скінченну границю, **відмінну від нуля**; границя 0 означає розбіжність.

## Головне

- Збіжний добуток має $u_n\to1$; при $\operatorname{Re}u_n>0$ збіжність ⟺ збіжність $\sum\ln u_n$, і $\prod u_n=e^{\sum\ln u_n}$.
- $\prod(1+v_n)$, $v_n\ne-1$, абсолютно збіжний ⟺ $\sum|v_n|<\infty$; умовної збіжності ряду $\sum v_n$ мало ($\prod(1+(-1)^k/\sqrt k)=0$).
- Добуток Ейлера $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ при $\operatorname{Re}s>1$; звідси $\zeta(s)\ne0$ і $\sum1/p=\infty$.
- Добутки функцій: $\sin\pi x=\pi x\prod(1-x^2/k^2)$ (локально рівномірно), Валліс.

## Де зустрічається

- Шварц, [[an.02.16 Infinite products of numbers and functions#^def-product|§02.16]].
- Аналіз виживання (Каплан–Маєр), якобіани ResNet $\prod(I+W_k)$, log-likelihood, статистичні суми бозе-газу, розподіл простих і RSA.

## Пов'язане

- [[Unconditional convergence]] · [[Uniform convergence]] · [[Banach space]]
