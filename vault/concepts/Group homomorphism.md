---
type: def
uk: "Гомоморфізм груп"
ru: "Гомоморфизм групп"
fr: "Morphisme de groupes"
nodes: [al.04.06, al.04.05]
aliases: [Гомоморфізм груп, гомоморфізм, ядро, нормальна підгрупа, фактогрупа]
---

# Group homomorphism — гомоморфізм груп; ядро, фактогрупа

> [!def] Означення
> $f:G\to H$ з $f(ab)=f(a)f(b)$. **Ядро** $\operatorname{Ker}f=f^{-1}(e)$ — нормальна підгрупа; **образ** $\operatorname{Im}f$ — підгрупа. Підгрупа $N$ **нормальна**, якщо $gN=Ng$ для всіх $g$; тоді класи утворюють **фактогрупу** $G/N$, а $g\mapsto gN$ — канонічний гомоморфізм з ядром $N$.

## Що варто пам'ятати

- $f(a)=f(b)\iff a^{-1}b\in\operatorname{Ker}f$; $f$ ін'єктивний ⇔ $\operatorname{Ker}f=\{e\}$.
- Теорема про гомоморфізм: $\operatorname{Im}f\cong G/\operatorname{Ker}f$, $|G|=|\operatorname{Im}f||\operatorname{Ker}f|$.
- Множення класів коректне ⇔ підгрупа нормальна; індекс 2 ⇒ нормальна.
- Стандартні: $\det:\mathrm{GL}_n\to K^*$ (ядро $\mathrm{SL}_n$), $\operatorname{sgn}:S_n\to\{\pm1\}$ (ядро $A_n$), $\mathbb R\to\mathbb T$ (ядро $\mathbb Z$), $S_4\to S_3$ (ядро $V_4$).
- Гомоморфізм визначається значеннями на твірних; $|\operatorname{Hom}(\mathbb Z_m,\mathbb Z_n)|=(m,n)$.

## Де зустрічається

- Вінберг, [[al.04.06 Homomorphisms#^thm-first-iso|§04.06]] (с. 183–191): властивості, теорема 1, приклади 1–19.
- Вінберг, [[al.04.05 Partition into cosets#^thm-normal|§04.05]]: нормальні підгрупи, фактогрупи.
- Шварц, [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group|§01.03]]: фактогрупа, канонічний розклад відображення.

## Пов'язане

- [[Group]] · [[Subgroup]] · [[Group action]] · [[Quotient set]] · [[Abelian group]]
