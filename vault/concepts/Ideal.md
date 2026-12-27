---
type: concept
uk: "Ідеал; факторкільце"
ru: "Идеал; факторкольцо"
fr: "Idéal ; anneau quotient"
nodes: [al.09.02]
aliases: [Ідеал, ideal, двосторонній ідеал, головний ідеал, principal ideal, факторкільце, quotient ring, факторалгебра, кільце головних ідеалів, principal ideal domain, PID, максимальний ідеал, китайська теорема про остачі, гауссові цілі, теорема про згортку]
---

# Ideal — ідеал

> [!def] Означення (Вінберг, гл. 9 §2)
> Адитивна підгрупа $I\subset A$ з $ax,xa\in I$ для всіх $a\in A$, $x\in I$. Рівно для таких підгруп класи $a+I$ можна множити; виходить факторкільце $A/I$.

## Що варто пам'ятати

- Ідеали — це ядра гомоморфізмів; $\operatorname{Im}f\cong A/\operatorname{Ker}f$.
- $u\mid x\iff(x)\subset(u)$. Сума ідеалів — НСД, перетин — НСК.
- Евклідове ⇒ кільце головних ідеалів ⇒ Безу $d=ax+by$.
- $A/I$ — поле ⇔ $I$ максимальний; у кільці головних ідеалів — ⇔ твірна проста.
- Взаємно прості $u,v$: $A/(uv)\cong A/(u)\oplus A/(v)$ — інтерполяція, Фур'є, модульна арифметика.
- Геометрично: ідеал — підмножина, фактор — функції на ній.
- $\mathbb R[t]/(t^2-s)$, $s=-1,0,1$: комплексні, дуальні, подвійні числа.

## Де зустрічається

- Вінберг, [[al.09.02 Ideals and quotient rings#^thm-1|§09.02]]: [[al.09.02 Ideals and quotient rings#^thm-4|теорема 4]], [[al.09.02 Ideals and quotient rings#^thm-5|теорема 5]], [[al.09.02 Ideals and quotient rings#^thm-gauss|суми двох квадратів]].
- Код: `mathkit.core.ideals`; Lean: `Atlas.Al0902`; mathlib: `Ideal`, `IsPrincipalIdealRing`, `Ideal.Quotient`.

## Пов'язане

- [[Ring]] · [[Quotient set]] · [[Quotient vector space]] · [[Finitely generated abelian group]]
