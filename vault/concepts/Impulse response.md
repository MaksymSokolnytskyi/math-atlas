---
type: concept
uk: "Імпульсний відгук; формула Гевісайда"
ru: "Формула Хевисайда"
fr: "Réponse impulsionnelle ; formule de Heaviside"
nodes: [an.05.04]
aliases: [Імпульсний відгук, impulse response, передавальна функція, transfer function, формула Гевісайда, Heaviside expansion, характеристичний корінь, characteristic root, асимптотична стійкість, нормальні коливання, normal modes, жорстка система, stiff system, критерій Рауса — Гурвіца]
---

# Impulse response — імпульсний відгук

> [!def] Означення (Шварц, гл. V §4)
> Для $L\big(\frac d{dx}\big)y=B$ відгук $\eta$ — розв'язок однорідного рівняння з $\eta(0)=\dots=\eta^{(p-2)}(0)=0$, $\eta^{(p-1)}(0)=1$. Тоді $y=\int_{x_0}^x\eta(x-\xi)B(\xi)d\xi$ — розв'язок з нульовими даними в $x_0$.

## Що варто пам'ятати

- Словник: $\frac1{(Z-r)^{k+1}}\leftrightarrow\frac{x^k}{k!}e^{rx}$. Коефіцієнти $\eta$ — з простих дробів $\frac1{L(Z)}$.
- Базис розв'язків — $\frac{x^k}{k!}e^{r_jx}$, $k<p_j$.
- Обмеженість при $x\to+\infty$: $\operatorname{Re}r_j\le0$, на уявній осі — лише прості корені. Згасання: $\operatorname{Re}r_j<0$.
- Резонанс — множник $x^m$, де $m$ — кратність кореня.
- Явний Ейлер стійкий при $|1+hr|\le1$; неявний — на всій лівій півплощині.

## Де зустрічається

- Шварц, [[an.05.04 Linear equations with constant coefficients#^thm-20|§05.04]]: [[an.05.04 Linear equations with constant coefficients#^thm-18|базис розв'язків]], [[an.05.04 Linear equations with constant coefficients#^thm-21|обмеженість]].
- Код: `mathkit.core.constant_ode`; Lean: `Atlas.An0504`.

## Пов'язане

- [[Matrix exponential]] · [[State-transition operator]] · [[Ordinary differential equation]]
