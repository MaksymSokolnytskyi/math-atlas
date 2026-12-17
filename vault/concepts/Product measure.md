---
type: def
uk: "Тензорний добуток мір"
ru: "Тензорное произведение мер"
fr: "Mesure produit"
nodes: [an.04.08]
aliases: [Тензорний добуток мір, тензорний добуток мір, міра-добуток, добуток мір, теорема Фубіні, теорема Тонеллі, Фубіні — Тонеллі]
---

# Product measure — тензорний добуток мір

> [!def] Означення (Шварц)
> Для мір Радона $\mu$ на $X$ і $\nu$ на $Y$ (локально компактні простори) $\mu\otimes\nu$ — єдина міра Радона на $X\times Y$ з $(\mu\otimes\nu)(u\otimes v)=\mu(u)\nu(v)$, де $(u\otimes v)(x,y)=u(x)v(y)$. Будується повторним інтегруванням: $(\mu\otimes\nu)(\varphi)=\int d\mu(x)\int\varphi(x,y)\,d\nu(y)$. Позначення інтеграла: $\iint f(x,y)\,d\mu(x)\,d\nu(y)$.

## Що варто пам'ятати

- Єдиність — з теореми густини: скінченні суми $\sum u_i\otimes v_i$ рівномірно щільні в $\mathscr C_{H_0\times K_0}(X\times Y)$ (розбиття одиниці, тобто білінійна інтерполяція).
- $\delta_{(a)}\otimes\delta_{(b)}=\delta_{(a,b)}$; добуток білінійний, зберігає додатність, $\|\mu\otimes\nu\|=\|\mu\|\|\nu\|$; $\operatorname{supp}(\mu\otimes\nu)=\operatorname{supp}\mu\times\operatorname{supp}\nu$.
- **Фубіні — Лебег**: для $(\mu\otimes\nu)$-інтегровної $\vec f$ повторні інтеграли (в обох порядках) існують і дорівнюють подвійному; частинні функції інтегровні лише майже всюди.
- **Фубіні — Фату (Тонеллі)**: для вимірної $f\ge0$ рівність у $[0,+\infty]$ без жодних умов. Робочий рецепт: якщо $\int d\mu\int|f|\,d\nu<\infty$, порядок можна переставляти.
- Контрприклад без інтегровності: $(x^2-y^2)/(x^2+y^2)^2$ на $[0,1]^2$ дає $\pm\pi/4$. Без σ-скінченності: $dx\otimes{}$лічильна міра і діагональ.
- Принцип Кавальєрі: $(\mu\otimes\nu)(A)=\int\nu(A(x))\,d\mu(x)$; $A$ — нуль-множина ⇔ майже всі перерізи нульові.

## Де зустрічається

- Шварц, [[an.04.08 Product of measures. Multiple integrals#^thm-73|§04.08]] (с. 657–682): [[an.04.08 Product of measures. Multiple integrals#^thm-74|теорема густини]], [[an.04.08 Product of measures. Multiple integrals#^thm-77|Фубіні — Лебег]], [[an.04.08 Product of measures. Multiple integrals#^thm-78|Фубіні — Фату]].
- Ймовірність: закон пари незалежних величин — $P_X\otimes P_Y$; $\mu^{\otimes n}$ — закон вибірки.
- ML: mean-field $q=\bigotimes q_i$; DeepONet і low-rank наближення ядер як суми $u_i\otimes v_i$; обмін $E$ і $\int$ (reparametrization).
- Чисельні методи: тензорні квадратури $\sum w_iw_j\delta_{(x_i,y_j)}$ і прокляття вимірності.
- Код: `mathkit.core.product_measures`; Lean: `Atlas.An0408` (у mathlib — `MeasureTheory.Measure.prod`).

## Пов'язане

- [[Radon measure]] · [[Partition of unity]] · [[Cartesian product]] · [[Pushforward measure]] · [[Vague convergence of measures]]
