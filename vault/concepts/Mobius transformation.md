---
type: def
uk: "Дробово-лінійне відображення"
ru: "Дробно-линейное отображение"
fr: "homographie, transformation de Möbius"
nodes: [ca.01.03, al.07.06]
aliases: [Дробово-лінійне відображення, дробово-лінійне відображення, перетворення Мебіуса, Möbius transformation, linear fractional transformation, інверсія, симетричні точки]
---

# Möbius transformation — дробово-лінійне відображення

> [!def] Означення (Шабат, §3)
> $w=\dfrac{az+b}{cz+d}$, $ad-bc\neq0$, на всій сфері $\overline{\mathbb C}$. Композиція — добуток матриць, група — $PGL_2(\mathbb C)$.

## Що варто пам'ятати

- Взаємно однозначне й конформне на всій сфері.
- Кола й прямі переходять у кола й прямі; симетричні точки — у симетричні; двійне відношення не змінюється.
- Три точки визначають відображення. Щоб угадати формулу, шукайте нуль і полюс: вони симетричні.
- Тип руху видно з $\tau=\frac{(\operatorname{tr}m)^2}{\det m}$: поворот ($0\le\tau<4$), зсув ($4$), розтяг ($>4$), гвинт (решта).
- Півплощина → круг: $e^{i\theta}\frac{z-a}{z-\bar a}$. Круг → круг: $e^{i\theta}\frac{z-a}{1-\bar az}$.

## Де зустрічається

- Шабат, [[ca.01.03 Elementary functions#^def-mobius|§01.03]]: [[ca.01.03 Elementary functions#^thm-circles|кола]], [[ca.01.03 Elementary functions#^thm-types|типи руху]], [[ca.01.03 Elementary functions#^task-smith|діаграма Сміта]], [[ca.01.03 Elementary functions#^task-filter|цифровий фільтр]].
- Вінберг, [[al.07.06 Projective spaces#^def-3|§07.06]]: проєктивні перетворення й [[al.07.06 Projective spaces#^def-cross|двійне відношення]].
- Код: `mathkit.core.mobius`; Lean: `Atlas.Ca0103`.

## Пов'язане

- [[Riemann sphere]] · [[Conformal map]] · [[Projective space]] · [[Poincare disk]]
