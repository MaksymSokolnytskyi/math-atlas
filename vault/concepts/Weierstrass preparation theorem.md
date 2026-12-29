---
type: concept
uk: "Підготовча теорема Вейєрштрасса"
ru: "Подготовительная теорема Вейерштрасса"
fr: "Théorème de préparation de Weierstrass"
nodes: [ca.06.03]
aliases: [підготовча теорема, preparation theorem, многочлен Вейєрштрасса, Weierstrass polynomial, Vorbereitungssatz]
---

# Weierstrass preparation theorem — підготовча теорема Вейєрштрасса

> [!def] Формулювання
> Поблизу нуля $f('z,z_n)=\bigl(z_n^k+c_1('z)z_n^{k-1}+\dots+c_k('z)\bigr)\varphi$, де $c_\nu$ голоморфні, $c_\nu(0)=0$, $\varphi\ne0$.

## Що варто пам'ятати

- Кількість нулів у маленькому крузі не змінюється при малій зміні параметрів.
- Кожен нуль окремо може галузитися як $\varepsilon^{1/k}$; симетричні функції (сума, добуток) гладкі.
- При $k=1$ це теорема про неявну функцію.
- Доведення — алгоритм: інтеграли по колу дають суми степенів, тотожності Ньютона — коефіцієнти.
- Для обчислень: злиті корені не можна зберігати як коефіцієнти розкритого многочлена.

## Де зустрічається

- Шабат, [[ca.06.03 Holomorphic functions#^thm-preparation|§06.03]]; задача [[ca.06.03 Holomorphic functions#^task-smoothers|про дванадцять згладжувачів]].
- Алгебраїчний бік: [[al.03.08 Symmetric polynomials#^thm-fundamental|симетричні многочлени]].
- Код: `mathkit.core.power_domains.weierstrass`; Lean: `Atlas.Ca0603`.

## Пов'язане

- [[Implicit function theorem]] · [[Residue]] · [[Noetherian ring]] · [[Power series]] · [[Bifurcation]]
