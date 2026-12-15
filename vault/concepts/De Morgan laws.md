---
type: thm
uk: "Закони де Моргана"
ru: "Законы де Моргана"
fr: "Lois de De Morgan"
nodes: [an.01.01, an.01.06]
aliases: [Закони де Моргана]
---

# De Morgan laws — закони де Моргана

> [!thm] Формулювання
> Для будь-якої сім'ї $(A_i)_{i\in I}$ частин $E$:
> $$\complement\Big(\bigcap_i A_i\Big)=\bigcup_i\complement A_i,\qquad \complement\Big(\bigcup_i A_i\Big)=\bigcap_i\complement A_i.$$
> При $I=\emptyset$ працює завдяки домовленостям $\bigcup_\emptyset=\emptyset$, $\bigcap_\emptyset=E$.

## Де зустрічається

- Шварц, [[an.01.01 Sets. Elementary operations|§01.01]], (I, 1; 1) (с. 11) — для двох частин формулою, для сімей словами.
- Логіка: $\neg\forall = \exists\neg$, $\neg\exists=\forall\neg$ — [[an.01.06 Some basic notions of logic#^thm-negation|теорема 12, §01.06]].
- Топологія (гл. II): замкнені множини — доповнення відкритих, тому «скінченний перетин відкритих відкритий» ⇔ «скінченне об'єднання замкнених замкнене».

## Ідея доведення

Заперечення квантора $\forall i$ дає $\exists i$ із запереченням усередині; друга формула — перша для $(\complement A_i)$ плюс $\complement\complement = \mathrm{id}$.

## Пов'язане

- [[Power set]] · [[Image and preimage]] (прообраз зберігає $\complement$)
