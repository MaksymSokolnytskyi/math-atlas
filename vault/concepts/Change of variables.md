---
type: thm
uk: "Заміна змінних у кратному інтегралі"
ru: "Замена переменных в кратных интегралах"
fr: "Changement de variables dans les intégrales multiples"
nodes: [an.04.10]
aliases: [Заміна змінних, заміна змінних у кратному інтегралі, якобіан як відношення об'ємів, полярні координати, сферичні координати, формула площі, нерівність Адамара]
---

# Change of variables — заміна змінних

> [!thm] Формула
> Для $C^1$-дифеоморфізму $\xi\colon\Omega\to\mathcal O$ відкритих множин $\mathbb R^n$ і інтегровної $\vec f$: $\int_{\mathcal O}\vec f(x)\,dx=\int_\Omega\vec f(\xi(t))\,|\det\xi'(t)|\,dt$. Інакше: міра Лебега на $\mathcal O$ — [[Pushforward measure|образ]] міри $|\det\xi'|\,dt$.

## Що варто пам'ятати

- $|\det|$ — відношення об'ємів: $\operatorname{mes}\xi(A)=|\Delta|\operatorname{mes}A$ для лінійного $\xi$, а для нелінійного — локально.
- Полярні координати: $r\,dr\,d\varphi$; сферичні: $r^2\sin\theta\,dr\,d\theta\,d\varphi$.
- Образ множини $\{\det\xi'=0\}$ має міру нуль (проста теорема Сарда).
- Без ін'єктивності зліва з'являється кратність $\nu(x)=\#\xi^{-1}(x)$ — *area formula*.
- $n$-площа паралелепіпеда — $\sqrt{\det((X_i|X_j))}$; вона не перевищує $\prod\|X_i\|$ (Адамар).

## Де зустрічається

- Шварц, [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102|§04.10]]: [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2|критичні точки]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2|кратність]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-hadamard|Адамар]].
- Одновимірний випадок — [[an.04.09 Radon measures on the real line#^thm-94|§04.09]]; об'єм паралелепіпеда в Вінберга — [[al.05.05 Euclidean space#^def-volume|§05.05]].
- Код: `mathkit.core.change_of_variables`; Lean: `Atlas.An0410`.

## Пов'язане

- [[Pushforward measure]] · [[Product measure]] · [[Radon measure]]
