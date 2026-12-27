---
type: concept
uk: "Усереднення за групою"
ru: "Усреднение по группе"
fr: "Moyenne sur un groupe"
nodes: [al.11.02]
aliases: [Усереднення за групою, Maschke's theorem, теорема Машке, Reynolds operator, компактна група, compact group, інваріантний скалярний добуток]
---

# Group averaging — усереднення за групою

> [!def] Прийом (Вінберг, §11.2)
> $\bar v=\frac1{|G|}\sum_{g\in G}gv$ не змінюється під дією $G$. Для компактної групи замість суми — інтеграл або центр ваги опуклої оболонки орбіти.

## Що варто пам'ятати

- Усереднена точка нерухома; усереднений проєктор дає інваріантне доповнення; усереднена форма — інваріантний скалярний добуток.
- Тому представлення скінченних і компактних груп цілком звідні (Машке), а самі групи — ортогональні в правильному базисі.
- Умови: можна ділити на $|G|$; група компактна. Зсув порушує обидві.
- $\dim V^G$ — середній слід.
- Ортогональний проєктор: симетризація моделі не збільшує похибку.

## Де зустрічається

- Вінберг, [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1|§11.02]]: [[al.11.02 Complete reducibility of representations of finite and compact groups#^task-lattice|решітка]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^task-magic|магічний кут]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^task-sphere|точки на сфері]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^task-model|симетризація моделі]].
- Код: `mathkit.core.averaging`; Lean: `Atlas.Al1102`.

## Пов'язане

- [[Schur's lemma]] · [[Group action]]
