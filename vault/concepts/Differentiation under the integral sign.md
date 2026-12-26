---
type: thm
uk: "Диференціювання під знаком інтеграла"
ru: "Дифференцирование под знаком интеграла"
fr: "Dérivation sous le signe somme"
nodes: [an.04.11]
aliases: [Диференціювання під знаком інтеграла, інтеграл з параметром, почленне диференціювання, формула Лейбніца, логарифмічна похідна, лема Адамара, інтеграл Діріхле]
---

# Differentiation under the integral sign — диференціювання під знаком інтеграла

> [!thm] Теорема (Шварц, 115)
> Якщо для майже кожного $t$ функція $h(\cdot,t)$ диференційовна на $\Omega$ і локально за $x$ маємо $\|\partial h/\partial x(x,t)\|\le k(t)$ з інтегровною $k$, то $\big(\int h(x,t)\,d\mu(t)\big)'=\int\frac{\partial h}{\partial x}(x,t)\,d\mu(t)$. У mathlib — `hasFDerivAt_integral_of_dominated_of_fderiv_le`.

## Що варто пам'ятати

- Контролювати треба **похідну**, а не функцію: рівномірна збіжність $f_n$ про $f_n'$ нічого не каже.
- Ряди: локально рівномірна збіжність $\sum u_n'$ плюс збіжність $\sum u_n$ в одній точці.
- Добутки: $\Pi'/\Pi=\sum u_n'/u_n$, логарифми не потрібні.
- Умовно збіжні інтеграли: замість мажоранти — рівномірна збіжність інтеграла від похідної.
- Змінні межі: формула Лейбніца з двома крайовими доданками.
- $U=f^kV$, якщо $U$ має нуль порядку $\ge k$ на $\{f=0\}$, $f'\ne0$ (лема Адамара).

## Де зустрічається

- Шварц, [[an.04.11 Functions defined by series or integrals#^thm-115|§04.11]]: [[an.04.11 Functions defined by series or integrals#^thm-111|ряди]], [[an.04.11 Functions defined by series or integrals#^thm-112|добутки]], [[an.04.11 Functions defined by series or integrals#^thm-116-117|невласні інтеграли]], [[an.04.11 Functions defined by series or integrals#^thm-118|інтеграл Діріхле]], [[an.04.11 Functions defined by series or integrals#^thm-119|подільність]].
- Код: `mathkit.core.parametric_integrals`, `mathkit.core.function_series`; Lean: `Atlas.An0411`.

## Пов'язане

- [[Uniform convergence]] · [[Lebesgue integral]] · [[Infinite product]] · [[Product measure]]
