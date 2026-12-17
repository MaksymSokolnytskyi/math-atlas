---
type: def
uk: "Образ міри"
ru: "Образ меры"
fr: "Mesure image"
nodes: [an.04.06]
aliases: [Образ міри, образ міри, pushforward, перенесення міри, розподіл випадкової величини]
---

# Pushforward measure — образ міри

> [!def] Означення (Шварц)
> Для $H:X\to Y$ і міри $\vec\mu$ на $X$: $(H\vec\mu)(\varphi)=\vec\mu(\varphi\circ H)$, $\varphi\in\mathscr C(Y)$. Має сенс, якщо $H$ неперервне і власне на носії $\vec\mu$ (теорема 57), або $\mu\ge0$, $H$ — $\mu$-вимірне і $\mu(H^{-1}(K))<\infty$ для компактів $K$ (теорема 59). Позначення: $H\mu$, $d\mu(H^{-1}(y))$, $H_\#\mu$, $\mu\circ H^{-1}$.

## Що варто пам'ятати

- $H\delta_{(a)}=\delta_{(H(a))}$: маси переносяться, у спільному образі додаються, знакозмінні — скорочуються.
- Заміна змінної: $\int f\,d(H\mu)=\int f\circ H\,d\mu$; $H\mu(B)=\mu(H^{-1}(B))$; для $\mu\ge0$ повна маса зберігається.
- $\mu\mapsto H\mu$ лінійне, навіть коли $H$ нелінійне; $K(H\mu)=(K\circ H)\mu$.
- Густина: $d\mu(H^{-1}(y))=p(H^{-1}(y))\,|\det(H^{-1})'(y)|\,dy$; для неін'єктивного $H$ — сума за гілками.
- $d(x-h)=dx$, $d(x/k)=dx/|k|$.
- Стале $H$ на $(\mathbb R,dx)$ — не можна: нескінченна маса в точці.

## Де зустрічається

- Шварц, [[an.04.06 Image (push-forward) of a measure#^def-image|§04.06]] (с. 617–630): [[an.04.06 Image (push-forward) of a measure#^thm-57|теорема 57]], [[an.04.06 Image (push-forward) of a measure#^thm-60|теорема 60]], [[an.04.06 Image (push-forward) of a measure#^thm-61|транзитивність]].
- Ймовірність: розподіл випадкової величини $X$ — образ $P$ при $X$.
- ML: генератори, нормалізаційні потоки, reparametrization trick; оптимальний транспорт ($T\mu=\nu$).
- Код: `mathkit.core.image_measure`.

## Пов'язане

- [[Radon measure]] · [[Proper map]] · [[Pullback and pushforward of functions]] · [[Radon-Nikodym theorem]]
