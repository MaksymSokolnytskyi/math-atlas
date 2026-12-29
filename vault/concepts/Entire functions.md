---
type: concept
uk: "Цілі функції"
ru: "Целые функции"
fr: "Fonctions entières"
nodes: [ca.05.13]
aliases: [ціла функція, entire function, теорема Міттаг-Леффлера, Mittag-Leffler theorem, добуток Вейєрштрасса, Weierstrass product, порядок цілої функції, теорема Адамара про розклад]
---

# Entire functions — цілі функції

> [!def] Означення
> Функції, голоморфні на всій площині. Кожна має вигляд $z^me^{g(z)}\prod E_{p_n}\left(\frac z{a_n}\right)$ — добуток за нулями на експоненту цілої функції.

## Що варто пам'ятати

- Нулі можна задати довільно, аби $a_n\to\infty$ (Вейєрштрасс); полюси й головні частини — теж (Міттаг-Леффлер).
- Ціна — поправки: початок ряду Тейлора, відкинутий з кожного доданка.
- Порядок росту $\rho$ обмежує густоту нулів; при $\rho<\infty$ функція визначена нулями з точністю до $e^{\text{многочлен}}$ (Адамар).
- Суми $\sum a_n^{-k}$ читаються з ряду Тейлора, без знання нулів.
- Мероморфна функція — частка двох голоморфних.

## Де зустрічається

- Шабат, [[ca.05.13 Expansions of entire and meromorphic functions#^thm-product|§05.13]]; теорема Пікара — [[ca.04.12 Boundary correspondence and the symmetry principle#^thm-picard|§04.12]].
- Задачі: [[ca.05.13 Expansions of entire and meromorphic functions#^task-floor|тепла підлога]], [[ca.05.13 Expansions of entire and meromorphic functions#^task-wire|провід на мікросхемі]], [[ca.05.13 Expansions of entire and meromorphic functions#^task-helium|вихори в гелії]], [[ca.05.13 Expansions of entire and meromorphic functions#^task-lost|втрачені відліки]].
- Код: `mathkit.core.entire`; Lean: `Atlas.Ca0513`.

## Пов'язане

- [[Power series]] · [[Gamma function]] · [[Runge theorem]] · [[Analytic continuation]]
