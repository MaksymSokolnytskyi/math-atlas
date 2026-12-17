---
type: def
uk: "Заміна змінних і заміна функції"
ru: "Замена переменных"
fr: "Changement de variables"
nodes: [an.01.02, an.04.06]
aliases: [Заміна змінних, перенесення функції, pullback]
---

# Pullback and pushforward of functions

> [!def] Означення
> Для $f:E\to F$: заміна змінних $u:E_1\to E$ дає $u^*f=f\circ u$ (pullback); заміна функції $v:F\to F_2$ дає $v_*f=v\circ f$ (pushforward). Шварц (I, 2; 5): $f_1 = f\circ u$ і $f$ — **різні** функції.

> [!thm] (Контра)варіантність
> $(u\circ w)^*=w^*\circ u^*$, $\ (v\circ v')_*=v_*\circ v'_*$.

## Де зустрічається

- Шварц, [[an.01.02 Maps. Functions|§01.02]] (с. 16–17); т. 2, гл. VI — перенесення диференціальних форм, $\int_{u(D)}\omega=\int_D u^*\omega$.
- Гл. IV, [[an.04.06 Image (push-forward) of a measure#^def-image|§04.06]] — [[Pushforward measure|образ міри]]: функції тягнуться назад ($H^*\varphi$), міри штовхаються вперед ($H\mu$).
- ML: reparametrization trick (pullback), генератор як pushforward розподілу.
- Код: `mathkit.core.finite_maps.pullback`, `pushforward`; тест `test_pullback_is_contravariant`.

## Пов'язане

- [[Map]] · [[Image and preimage]]
