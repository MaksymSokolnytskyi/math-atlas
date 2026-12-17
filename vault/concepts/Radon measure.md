---
type: def
uk: "Міра Радона"
ru: "Мера Радона"
fr: "Mesure de Radon"
nodes: [an.04.02, an.04.04, an.04.05, an.04.06, an.04.07, an.04.09]
aliases: [Міра Радона, міра Радона, міра Дірака, атомарна міра]
---

# Radon measure — міра Радона

> [!def] Означення (Шварц)
> На локально компактному $X$: лінійна форма $\mu:\varphi\mapsto\mu(\varphi)=\int\varphi\,d\mu$ на $\mathscr C(X)$ (неперервні функції з компактним носієм), неперервна на кожному $\mathscr C_K(X)$ з sup-нормою: $|\mu(\varphi)|\le\|\mu\|_K|||\varphi|||$. На компактному $X$ — просто елемент спряженого до банахового $\mathscr C(X)$.

## Що варто пам'ятати

- Приклади: $\delta_{(a)}(\varphi)=\varphi(a)$; атомарні $\sum c_\nu\delta_{(a_\nu)}$ (ряд локально збіжний); $p\,dx$ з локально інтегровною $p$; їхні суми.
- $\|\sum c_\nu\delta_{(a_\nu)}+p\,dx\|=\sum|c_\nu|+\int|p|$ (різні $a_\nu$). Для $\|\cdot\|_K$ на $\mathscr C_K(X)$ атоми на межі $K$ не враховуються.
- Загальна норма $\|\mu\|=\sup_K\|\mu\|_K$ може бути $+\infty$ ($e^{x^2}dx$); обмежені міри — банахів простір.
- Норма залежить від поля скалярів: $\|\delta_{(a)}+i\delta_{(b)}\|=2$ над $\mathbb C$, $\sqrt2$ над $\mathbb R$.
- Для векторних мір $\|\vec p\,dx\|\le\int\|\vec p\|$, рівність не завжди (напівваріація ≠ повна варіація).
- Збіжність за нормою — надто сильна: суми Рімана $\to dx$ на кожній $\varphi$, але $\|\mu_n-dx\|\approx2$. Природна — широка збіжність.

## Де зустрічається

- Шварц, [[an.04.02 Radon measures on a locally compact space#^def-radon|§04.02]] (с. 439–489): означення, приклади, норми, векторні міри.
- Шварц, [[an.04.01 Riemann integral on the line#^def-integrable|§04.01]]: інтеграл Рімана — перший приклад, $dx$.
- Шварц, [[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext|§04.04, частина 5]]: борелівське продовження, [[Hahn decomposition|розклад Гана]].
- Шварц, [[an.04.06 Image (push-forward) of a measure#^def-image|§04.06]]: [[Pushforward measure|образ міри]] $H\mu(\varphi)=\mu(\varphi\circ H)$, $H\delta_{(a)}=\delta_{(H(a))}$.
- Шварц, [[an.04.07 Narrow convergence of Radon measures#^def-narrow|§04.07]]: [[Vague convergence of measures|широка збіжність]] мір, інтеграл Рімана відносно міри, Банах — Штейнгауз для мір.
- Шварц, [[an.04.09 Radon measures on the real line#^def-indefinite|§04.09]]: міра на прямій ↔ невизначений інтеграл (з точністю до сталої); атоми — стрибки; [[Bounded variation|обмежена варіація]] і похідна міра $dM$.

## Пов'язане

- [[Pushforward measure]] · [[Banach space]] · [[Bounded linear operator]] · [[Hahn decomposition]] · [[Radon-Nikodym theorem]] · [[Vague convergence of measures]] · [[Bounded variation]]
