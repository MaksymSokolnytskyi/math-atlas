---
type: concept
uk: "Граничний цикл; автоколивання"
ru: "Предельный цикл; автоколебания"
fr: "Cycle limite; auto-oscillations"
nodes: [de.02.12]
aliases: [граничний цикл, limit cycle, автоколивання, self-sustained oscillations, осцилятор ван дер Поля, van der Pol oscillator, метод усереднення, averaging, енергетичний баланс]
---

# Limit cycle — граничний цикл

> [!def] Означення
> Замкнена фазова крива, поруч із якою інших замкнених немає: сусідні криві на неї намотуються (при $t\to+\infty$ або $t\to-\infty$).

## Що варто пам'ятати

- Для системи $\dot x_1=x_2+\varepsilon f_1$, $\dot x_2=-x_1+\varepsilon f_2$ амплітуда циклу — простий корінь $F(A)=\oint f_1dx_2-f_2dx_1$; стійкий при $\varepsilon F'<0$.
- Ван дер Пол: $F=\pi\left(A^2-\frac{A^4}4\right)$, амплітуда $2$.
- У консервативної системи амплітуду задає початок, у системи з циклом — сама система.
- Біля граничного циклу перші інтеграли сталі.

## Де зустрічається

- Арнольд, [[de.02.12 The conservative system with one degree of freedom#^thm-averaging|§02.12]]: [[de.02.12 The conservative system with one degree of freedom#^ex-van-der-pol|ван дер Пол]], [[de.02.12 The conservative system with one degree of freedom#^task-clock|годинник]].
- Код: `mathkit.core.conservative`; Lean: `Atlas.De0212`.

## Пов'язане

- [[Poincare map]] · [[Phase curve]] · [[First integral]]
