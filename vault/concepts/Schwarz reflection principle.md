---
type: concept
uk: "Принцип симетрії"
ru: "Принцип симметрии (Римана — Шварца)"
fr: "Principe de réflexion de Schwarz"
nodes: [ca.04.12]
aliases: [принцип симетрії, принцип відбиття, reflection principle, теорема Каратеодорі, Carathéodory theorem]
---

# Schwarz reflection principle — принцип симетрії

> [!def] Твердження
> Якщо конформне відображення переводить відрізок або дугу кола на межі у відрізок або дугу, то воно продовжується через неї, а симетричні точки переходять у симетричні.

## Що варто пам'ятати

- На дійсній осі це формула $f(z)=\overline{f(\bar z)}$.
- Працює завдяки лемі: дві голоморфні функції, що неперервно стикаються на відрізку, — одна функція.
- Замість кола годиться будь-яка аналітична дуга, але лише поблизу неї.
- Повторні відбиття породжують періоди: так виникають $\operatorname{sn}$ і [[Modular function|модулярна функція]].

## Де зустрічається

- Шабат, [[ca.04.12 Boundary correspondence and the symmetry principle#^thm-reflection|§04.12]].
- Задачі: [[ca.04.12 Boundary correspondence and the symmetry principle#^task-plate|зразок неправильної форми]], [[ca.04.12 Boundary correspondence and the symmetry principle#^task-world|світ у квадраті]].
- Код: `mathkit.core.boundary_maps`; Lean: `Atlas.Ca0412`.

## Пов'язане

- [[Riemann mapping theorem]] · [[Analytic continuation]] · [[Conformal map]]
