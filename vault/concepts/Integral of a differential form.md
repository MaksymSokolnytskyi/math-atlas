---
type: concept
uk: "Інтеграл диференціальної форми"
ru: "Интеграл от дифференциальной формы"
nodes: [an.06.06]
aliases: [Інтеграл диференціальної форми, Integral of a differential form, криволінійний інтеграл, line integral, поверхневий інтеграл, потік, flux, циркуляція, особливий многовид, singular manifold, псевдомноговид, число зачеплення, linking number]
---

# Integral of a differential form — інтеграл диференціальної форми

> [!def] Означення (Шварц, гл. VI §6)
> Нехай $\vec V$ — орієнтований $n$-вимірний многовид, $\omega$ — неперервна $n$-форма, $\Phi$ — карта, $\Phi^*\omega=f\,du_1\wedge\dots\wedge du_n$. Міра $f\theta\,|du|$ не залежить від карти й дає міру $[\omega]$ на $V$; $\int_{\vec V}\omega=[\omega](V)$.

## Що варто пам'ятати

- Форма × $\det$, міра × $|\det|$, орієнтація × $\operatorname{sgn}\det$ — тому все сходиться.
- Зміна орієнтації міняє знак. Множини меншої розмірності не важать.
- $\int_{\vec V}H^*\omega=\int_{\vec V'}\omega$ для дифеоморфізму, що зберігає орієнтацію.
- $\int_{H|V}\omega:=\int_VH^*\omega$ для довільного $H$: накладання рахуються зі знаком і кратністю.
- Степінь $1$ — робота, степінь $N-1$ — потік $\int\vec A\cdot\vec n\,dS$.
- Уздовж шляху скінченної довжини — границя сум Рімана з довільними проміжними точками; для броунівського — ні.

## Де зустрічається

- Шварц, [[an.06.06 Integration of forms on an oriented manifold#^def-integral|§06.06]]: [[an.06.06 Integration of forms on an oriented manifold#^task-planimeter|планіметр]], [[an.06.06 Integration of forms on an oriented manifold#^task-engine|цикл Карно]], [[an.06.06 Integration of forms on an oriented manifold#^task-linking|зачеплення]].
- Код: `mathkit.core.form_integrals`; Lean: `Atlas.An0606`.

## Пов'язане

- [[Differential form]] · [[Exterior derivative]] · [[Orientable manifold]] · [[Change of variables]]
