---
type: thm
uk: "Розклад Гана"
ru: "Разложение Хана"
fr: "Décomposition de Hahn"
nodes: [an.04.04, an.04.05]
aliases: [Розклад Гана, розклад Жордана, диз'юнктні міри, взаємно сингулярні міри, вполне додатна множина]
---

# Hahn decomposition — розклад Гана

> [!thm] Формулювання (Шварц, теорема 50₅)
> Дійсна міра $\mu$ на локально компактному, зліченному на нескінченності $X$ розбиває $X$ на доповняльні борелівські $X^+$, $X^-$: на $X^+$ $\mu$ вполне додатна ($\mu(B)\ge0$ для кожної борелівської $B\subset X^+$ з компактним замиканням), на $X^-$ — вполне від'ємна. Розклад єдиний з точністю до вполне нульових множин.

## Що варто пам'ятати

- **Жордан:** $\mu^+=\mu|_{X^+}$, $\mu^-=-\mu|_{X^-}$, $|\mu|=\mu^++\mu^-$; $\mu^+(A)=\sup_{B\subset A}\mu(B)$ (IV, 4; 64).
- **Диз'юнктні міри:** $\mu,\nu\ge0$, $\inf(\mu,\nu)=0$ ⇔ вони зосереджені на неперетинних множинах ⇔ $\nu$ $\mu$-сингулярна; сучасне позначення $\mu\perp\nu$.
- Атомарна і дифузна міри завжди диз'юнктні, навіть коли атоми щільні: тоді носії збігаються, а «множини зосередженості» — ні.
- Для двох ймовірностей: $\|P-Q\|_{TV}=(P-Q)^+(X)=\sup_A(P(A)-Q(A))$; $X^+=\{p\ge q\}$ — область відкидання тесту Неймана — Пірсона.

## Де зустрічається

- Шварц, [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5|§04.04, частина 5]] (с. 584–590): [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4|теорема 50₄]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint|диз'юнктні міри]].
- Головне застосування — побудова щільності в [[an.04.05 Multiplying a measure by a function (densities)#^proof-52-a|теоремі Лебега — Нікодима]]: множини Гана мір $\nu-\frac k{2^n}\mu$ дають сходинки $p_n\uparrow d\nu/d\mu$.
- Передумова — розклад на рівні $\mathscr C(X)$: [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures|теорема 18]].
- mathlib: `SignedMeasure.exists_isCompl_positive_negative`, `toJordanDecomposition`, `Measure.MutuallySingular` (`⟂ₘ`).

## Ідея доведення

$\mu^+(K)=\sup_{A\subset K}\mu(A)$ досягається «в границі»: беремо майже оптимальні $A_n$ з похибкою $2^{-n}$. Тоді $\mu^-(A_n)\le2^{-n}$, і верхня границя $\bigcap_n\bigcup_{p\ge n}A_p$ має $\mu^-=0$ і повну $\mu^+$. Компакти склеюються в $X^+$ завдяки зліченності на нескінченності.

## Пов'язане

- [[Radon measure]] · [[Lebesgue integral]] · [[Supremum and infimum]] · [[Radon-Nikodym theorem]]
