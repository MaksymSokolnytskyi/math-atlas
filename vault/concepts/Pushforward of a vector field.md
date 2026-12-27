---
type: concept
uk: "Образ векторного поля; заміна змінних"
ru: "Действие диффеоморфизма на векторное поле; замена переменных"
fr: "Image directe d'un champ de vecteurs"
nodes: [de.01.05]
aliases: [образ векторного поля, pushforward of a vector field, заміна змінних у диференціальному рівнянні, change of variables in an ODE, спряжені потоки, conjugate flows]
---

# Pushforward of a vector field — образ векторного поля

> [!def] Означення (Арнольд, §5)
> $w=g_*v$: $\ w(y)=g_{*x}v(x)$, $x=g^{-1}y$; $g$ — дифеоморфізм.

## Що варто пам'ятати

- $\varphi$ розв'язує $\dot x=v$ ⇔ $g\circ\varphi$ розв'язує $\dot y=g_*v$.
- Вектори рухаються вперед, функції й форми — назад.
- Потоки спряжені ($h^t=fg^tf^{-1}$) ⇔ поля переходять одне в одне; власні числа в рівновагах — інваріант.
- Градієнт — не вектор: він змінюється як форма.

## Де зустрічається

- Арнольд, [[de.01.05 The action of diffeomorphisms on vector fields and direction fields#^def-pushforward|§01.05]]: [[de.01.05 The action of diffeomorphisms on vector fields and direction fields#^prop-straighten|явне випрямлення]].
- Шварц, [[an.06.03 Differential forms on an affine space#^def-pullback|§06.03]]: прообраз форми.
- Код: `mathkit.core.pushforward`; Lean: `Atlas.De0105`.

## Пов'язане

- [[Phase flow]] · [[Differentiable manifold]] · [[Implicit function theorem]]
