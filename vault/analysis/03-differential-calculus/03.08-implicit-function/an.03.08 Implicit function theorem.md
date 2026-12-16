---
type: section
node: an.03.08
src: "schwartz-1 с. 293–319"
created: 2026-12-16
tags: [section]
---

# §03.08 Теорема про неявну функцію

*Implicit function theorem* · 3. Диференціальне числення · [[_progress|прогрес]] · [[_cascade|каскад]] · назад: [[an.03.07 Taylor's formula. Maxima and minima|§03.07]] · далі: [[an.03.09 Differentiable manifolds|§03.09]]

Джерело: Шварц, т. 1, с. 293–319. Сторінки: `uv run mathkit section an.03.08 --render`.

> [!en] In a nutshell
> Solve $f(x,y)=c$ for $y$ near a known solution $(a,b)$. **Theorem 25** (existence and continuity): $E$ is just a topological space, $F$ is complete, $\partial f/\partial y$ is continuous and $Q=\partial f/\partial y(a,b)$ is invertible. The proof rewrites the equation as a fixed point $Y=\Phi(\lambda,Y)=Y-Q^{-1}(f(\lambda,b+Y)-c)$. On a *closed* ball $\Phi$ is a contraction with $k=\tfrac12$, uniformly in the parameter. **Theorem 26**: a continuous implicit function is differentiable, with $g'(a)=-Q^{-1}\circ P$. **Theorem 27**: inversion $u\mapsto u^{-1}$ on $\mathcal L(F;G)$ is a homeomorphism. For Banach spaces the invertible operators form an open set, and the derivative is $du\mapsto-u^{-1}\,du\,u^{-1}$. Three proofs are given: Neumann series, the IFT applied to $uv=I$, and cofactors. **Theorem 28**: the $C^1$ implicit function theorem. **Theorem 29**: the inverse function theorem, a local $C^1$-diffeomorphism when $f'(a)$ is invertible. It leads to *open maps* and *local homeomorphisms*. The implications go one way only: $x^3$, projections, $z^2$ on $\mathbb C^*$. **Theorem 30**: a surjective $f'(a)$ (finite-dimensional target) already gives openness. **Theorem 31**: $f\in C^m\Rightarrow g\in C^m$, and $u\mapsto u^{-1}$ is a $C^\infty$-diffeomorphism. Also covered: explicit second derivatives of $z(x,y)$, the trick $m=y/x$ at a double point, and change of variables in PDEs.

## Навіщо цей розділ

Рівняння $f(x,y)=c$ рідко розв'язується явно. Але часто нам і не потрібна формула для $y(x)$. Досить знати, що розв'язок **існує, єдиний поблизу і гладкий**, і вміти рахувати його похідні. Саме це дає теорема про неявну функцію. Похідна береться з тотожності $f(x,g(x))=c$ за правилом ланцюга: $g'=-(\partial_yf)^{-1}\partial_xf$.

Шварц будує теорему у два поверхи, і це важливо. **Існування й неперервність** (теорема 25) — чисто метричний факт. Це принцип стискаючих відображень з параметром (§02.12), простір $E$ навіть не мусить бути нормованим. **Диференційовність** (теорема 26) — окремий, майже алгебраїчний крок: якщо неперервна неявна функція вже є, вона автоматично диференційовна. Склеює поверхи теорема 27 про неперервність $u\mapsto u^{-1}$.

Для прикладника тут три робочі формули:
1. $g'(a)=-Q^{-1}P$ — неявне диференціювання (DEQ, гіперградієнти, adjoint-метод, неявна репараметризація).
2. $d(u^{-1})=-u^{-1}\,du\,u^{-1}$ — похідна оберненої матриці (природний градієнт, гауссові процеси, чутливість лінійних систем).
3. $(f^{-1})'(b)=(f'(a))^{-1}$ — теорема про обернену функцію (заміна змінних у щільностях, normalizing flows, обернена кінематика).

## Розбір

### Постановка (с. 293)

> [!def] Неявна функція · с. 293 · *implicit function*
> $f:E\times F\to G$, $c\in G$. Якщо для кожного $x$ з деякої множини рівняння
> $$f(x,y)=c\tag{III, 8; 1}$$
> має єдиний розв'язок $y$, то $y=g(x)$ — функція, **неявно задана** рівнянням: $f(x,g(x))=c$ (III, 8; 2). Локальна версія: розв'язок $(a,b)$ відомий, і шукаємо єдиний $y$ біля $b$ для кожного $x$ біля $a$.
>
> *Спирається на:* [[an.01.02 Maps. Functions#^def-composition|відображення]]

^def-implicit

Локальність неминуча. Коло $x^2+y^2=1$ не є графіком жодної функції $y(x)$. Але біля кожної точки, крім $(\pm1,0)$, воно — графік, а біля $(\pm1,0)$ — графік $x(y)$.

![[an.03.08-local-graph.svg]]

### Теорема 25: існування й неперервність (с. 294–298)

> [!thm] Теорема 25 · с. 294 · *Existence and continuity of the implicit function*
> $E$ — топологічний простір, $F,G$ — афінні нормовані, $\Omega\subset E\times F$ відкрита, $(a,b)\in\Omega$, $f:\Omega\to G$ неперервна, $f(a,b)=c$. Нехай для кожного фіксованого $x$ існує $\frac{\partial f}{\partial y}(x,y)\in\mathcal L(\vec F;\vec G)$, і $\frac{\partial f}{\partial y}:\Omega\to\mathcal L(\vec F;\vec G)$ неперервна. Нехай $Q=\frac{\partial f}{\partial y}(a,b)$ оборотна, тобто бієкція з неперервною оберненою $Q^{-1}$. Нарешті, $\vec F$ повний. Тоді існують відкриті $A\ni a$ в $E$ і $B\ni b$ в $F$ такі, що для кожного $x\in A$ рівняння (III, 8; 1) має в $B$ розв'язок, і лише один. Функція $y=g(x)$ неперервна $A\to B$.
>
> *Спирається на:* [[an.02.12 Fixed-point theorem#^thm-parameter|теорема 46₂ (стиск з параметром)]] · [[an.02.12 Fixed-point theorem#^thm-banach|теорема 46]] · [[an.03.05 Mean value inequality#^thm-mvt|теорема 13]] · [[an.02.11 Complete metric spaces#^thm-closed-complete|теорема 43]] · [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps|частинні похідні]]

^thm-existence

> [!proof]- Доведення (с. 294–297)
> 1. **Зсув:** $Y=y-b$, $f_1(x,Y)=f(x,b+Y)-c$ (III, 8; 3) на $\Omega_1=\{(x,y-b)\}$. Рівняння ⇔ $f_1(x,Y)=0$ біля $(a,0)$ — *заміна змінних, нічого не втрачаємо*.
> 2. **Нормування:** $f_2=Q^{-1}\circ f_1:\Omega_1\to\vec F$ (III, 8; 5). Тоді $\frac{\partial f_2}{\partial Y}(a,0)=Q^{-1}Q=I$ (III, 8; 6), і $f_2=0\Leftrightarrow f_1=0$ — *[[an.03.04 Chain rule#^cor-linear|наслідок 1 теореми 11]]; $Q^{-1}$ ін'єктивний*.
> 3. **Нерухома точка:** $\Phi(\lambda,Y)=Y-f_2(\lambda,Y)$ (III, 8; 8). Рівняння ⇔ $\Phi(\lambda,Y)=Y$ (III, 8; 9). При цьому $\frac{\partial\Phi}{\partial Y}(a,0)=I-I=0$ — *лінійність диференціювання*.
> 4. **Стиск:** $\partial\Phi/\partial Y$ неперервна і дорівнює $0$ в $(a,0)$. Тому є окіл $A_2'\ni a$ і **замкнена** куля $B_2=\bar B(0,\beta)$ з $\|\frac{\partial\Phi}{\partial Y}(\lambda,Y)\|\le\frac12$ на $A_2'\times B_2$ (III, 8; 10) — *неперервність у $(a,0)$*.
> 5. Куля опукла, тож $\|\Phi(\lambda,Y')-\Phi(\lambda,Y'')\|\le\frac12\|Y'-Y''\|$ (III, 8; 11) — *[[an.03.05 Mean value inequality#^thm-mvt|теорема 13]] на відрізку $[Y',Y'']\subset B_2$*.
> 6. **Інваріантність:** $\Phi(a,0)=0$ і $\Phi$ неперервна, тож є окіл $A_2\subset A_2'$ з $\|\Phi(\lambda,0)\|\le\beta/2$ (III, 8; 12). Звідси при $\|Y\|\le\beta$: $\|\Phi(\lambda,Y)\|\le\frac\beta2+\frac12\|Y\|\le\beta$ (III, 8; 13), тобто $\Phi(A_2\times B_2)\subset B_2$ — *нерівність трикутника + крок 5*.
> 7. **Повнота:** $B_2$ замкнена в повному $\vec F$, отже повна — *[[an.02.11 Complete metric spaces#^thm-closed-complete|теорема 43]]*. Тут потрібна саме замкнена куля.
> 8. **Висновок:** для кожного $\lambda\in A_2$ є єдина нерухома точка $Y=\Psi(\lambda)\in B_2$, і $\Psi$ неперервна — *[[an.02.12 Fixed-point theorem#^thm-parameter|теорема 46₂]]: стиск з рівномірним $k=\frac12$ і неперервною залежністю від параметра*. Отже $g(x)=b+\Psi(x)$.
> 9. **Відкриті множини:** $B$ — внутрішність $B_2$. За неперервністю $g$ є відкрита $A\ni a$ з $g(A)\subset B$ — *[[an.02.03 Continuous maps. Homeomorphisms#^def-continuity|неперервність]]*. Єдиність у $B$ випливає з єдиності в $B_2\supset B$.

Порядок вибору околів важливий. Спершу $B_2$ (через стиск), і лише **потім** $A_2$, залежно від $\beta$. На анімації праворуч видно, як $\Phi_\lambda$ відображає золотий квадрат $B_2$ у себе з нахилом $\le\frac12$. Ліворуч нерухома точка, рухаючись з $\lambda$, малює графік $g$.

![[an.03.08-contraction-anim.webp]]

> [!gap] Чому це спрощений метод Ньютона
> Ітерація $Y_{k+1}=\Phi(\lambda,Y_k)=Y_k-Q^{-1}f_1(\lambda,Y_k)$ — це метод Ньютона з **замороженою** похідною $Q=\partial_yf(a,b)$ (chord method). Він збігається лінійно з коефіцієнтом $\le\frac12$ і не вимагає похідної в нових точках. Тому доведення одразу дає алгоритм: `core/implicit.py::contraction_solve`. Тест `test_theorem25_contraction_converges` перевіряє, що кожен крок зменшує приріст принаймні вдвічі.

^gap-chord-newton

> [!verify] с. 296–297, (III, 8; 10–13)
> Перевірте: у (III, 8; 10) стала саме $\frac12$, а в (III, 8; 12) — $\beta/2$. Від цього залежить $\frac\beta2+\frac12\beta=\beta$ у (III, 8; 13). Виноска на с. 297: кулю $B_2$ взято замкненою заради повноти, а теорему сформульовано для відкритих $A,B$.

^verify-p296-contraction

**Зауваження (с. 297–298).** Рівняння $f(x,y)=z$ з правою частиною як параметром зводиться до теореми 25 через $f_1((x,z),y)=f(x,y)-z$ (III, 8; 15). Тоді $y$ — неперервна функція **пари** $(x,z)$ біля $(a,c)$.

### Теорема 26: диференційовність (с. 298–300)

> [!thm] Теорема 26 · с. 298 · *Differentiability of the implicit function*
> $E,F,G$ — афінні нормовані, $A\times B\subset\Omega$, $g:A\to B$ тотожно задовольняє (III, 8; 2). Нехай $f$ диференційовна в $(a,b)$, $b=g(a)$, з частинними похідними $P\in\mathcal L(\vec E;\vec G)$, $Q\in\mathcal L(\vec F;\vec G)$, і $Q$ оборотна. Тоді, якщо $g$ **неперервна** в $a$, вона диференційовна в $a$, і
> $$g'(a)=-Q^{-1}\circ P=-\Big(\frac{\partial f}{\partial y}(a,b)\Big)^{-1}\circ\frac{\partial f}{\partial x}(a,b).\tag{III, 8; 16}$$
>
> *Спирається на:* [[an.03.03 Derivative of a map between affine spaces#^def-total|похідна]] · [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps|теорема 9]] · [[an.03.04 Chain rule#^thm-chain|теорема 11]]

^thm-diff

Якщо диференційовність $g$ відома наперед, формула очевидна: правило ланцюга для $f(x,g(x))=c$ дає $P+Q\circ g'(a)=0$ (III, 8; 17). Справжня робота — довести, що $g'(a)$ існує.

> [!proof]- Доведення (с. 299–300)
> 1. $dx=x-a$, $\Delta y=g(x)-b$. Диференційовність $f$ у $(a,b)$ дає $0=\Delta f=P\,dx+Q\,\Delta y+\alpha\,(\|dx\|+\|\Delta y\|)$ (III, 8; 18), де $\alpha\to0$, коли $(dx,\Delta y)\to0$ — *[[an.03.03 Derivative of a map between affine spaces#^def-total|означення похідної]] у нормі суми на $E\times F$*.
> 2. Оскільки $g$ неперервна в $a$, $\Delta y\to0$ разом з $dx$. Тому $\alpha$ залежить лише від $dx$ і прямує до 0 — *умова теореми*.
> 3. Застосовуємо $Q^{-1}$: $\Delta y=-Q^{-1}P\,dx-Q^{-1}\alpha\,(\|dx\|+\|\Delta y\|)$ (III, 8; 19).
> 4. **Апріорна оцінка:** $\|\Delta y\|\le\|Q^{-1}\|\|P\|\|dx\|+\|Q^{-1}\|\|\alpha\|(\|dx\|+\|\Delta y\|)$ (III, 8; 20). Для малих $dx$ маємо $\|Q^{-1}\|\|\alpha\|\le\frac12$, і після перенесення $\|\Delta y\|\le(2\|Q^{-1}\|\|P\|+1)\|dx\|$ (III, 8; 21) — *нерівність трикутника; $\|Q^{-1}\alpha\|\le\|Q^{-1}\|\|\alpha\|$*.
> 5. Отже $\|dx\|+\|\Delta y\|\le k\|dx\|$, і $\Delta y=-Q^{-1}P\,dx+\beta\|dx\|$ з $\|\beta\|\le k\|Q^{-1}\|\|\alpha\|\to0$ (III, 8; 22). Це і є означення похідної $-Q^{-1}P$ — *крок 4*.

Тут ліпшицевість $g$ (крок 4) виведено з самого рівняння, а не з якихось властивостей $g$, крім неперервності. Без неперервності теорема хибна. Для $x^2+y^2=1$ можна взяти $g$, що стрибає між $\pm\sqrt{1-x^2}$ у раціональних та ірраціональних точках: рівняння виконується, а похідної немає.

> [!def] Правило диференціалів · с. 300 · *differential rule*
> Щоб знайти $dy$ для $y$, неявно заданої рівнянням $f(x,y)=c$, диференціюємо: $P\,dx+Q\,dy=0$ (III, 8; 23), і розв'язуємо: $dy=-(Q^{-1}\circ P)\,dx$ (III, 8; 24).
>
> *Спирається на:* [[#^thm-diff|теорема 26]]

^def-differential-rule

Шварц підкреслює, що для повної картини потрібно знати, як $(\partial f/\partial y(x,y))^{-1}$ залежить від точки. Тому далі йде теорема про обернення операторів. Вона для неявних функцій те саме, що теорема 18 про добуток для правила ланцюга.

### Теорема 27: обернення $u\mapsto u^{-1}$ (с. 300–304)

> [!thm] Теорема 27 · с. 300 · *Inversion of operators*
> $F,G$ — нормовані, $\mathcal U$ і $\mathcal U^{-1}$ — множини оборотних елементів $\mathcal L(\vec F;\vec G)$ і $\mathcal L(\vec G;\vec F)$.
> 1. Бієкція $u\mapsto u^{-1}$ множини $\mathcal U$ на $\mathcal U^{-1}$ — гомеоморфізм.
> 2. Якщо $\vec F,\vec G$ повні, то $\mathcal U$ і $\mathcal U^{-1}$ відкриті, $u\mapsto u^{-1}$ диференційовне разом з оберненим, і його похідна в $u$ —
> $$du\mapsto-u^{-1}\circ du\circ u^{-1},\qquad\mathcal L(\vec F;\vec G)\to\mathcal L(\vec G;\vec F).\tag{III, 8; 25}$$
>
> *Спирається на:* [[an.02.14 Series in normed spaces#^thm-neumann|теорема 62 (ряд Неймана)]] · [[an.02.14 Series in normed spaces#^cor-open-units|відкритість оборотних]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete|теорема 50]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]

^thm-inverse-op

> [!proof]- Перше доведення: ряд Неймана (с. 301)
> 1. Для $u_0\in\mathcal U$ уся куля $\|du\|<\|u_0^{-1}\|^{-1}$ лежить в $\mathcal U$. Отже $\mathcal U$ відкрита; так само $\mathcal U^{-1}$ — *[[an.02.14 Series in normed spaces#^thm-neumann|теорема 62]], потрібна повнота*.
> 2. $(u_0+du)^{-1}=u_0^{-1}-u_0^{-1}du\,u_0^{-1}+u_0^{-1}du\,u_0^{-1}du\,u_0^{-1}-\dots$ (III, 8; 26) — *(II, 14; 26): $u_0+du=u_0(I+u_0^{-1}du)$, геометричний ряд*.
> 3. Залишок після лінійного члену: $\big\|(u_0+du)^{-1}-u_0^{-1}+u_0^{-1}du\,u_0^{-1}\big\|\le\dfrac{\|u_0^{-1}\|^2\|du\|^2}{\|u_0^{-1}\|^{-1}-\|du\|}$ (III, 8; 27) — *сума геометричної прогресії норм*.
> 4. Це $O(\|du\|^2)$, а $du\mapsto-u_0^{-1}du\,u_0^{-1}$ лінійне й неперервне — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]*. Отже це похідна. Диференційовність тягне неперервність, а обернене відображення — те саме з переставленими $F,G$. Тому маємо гомеоморфізм.

> [!proof]- Друге доведення: через неявну функцію для $uv=I$ (с. 302–303)
> 1. $(u,v)\mapsto uv$ білінійне неперервне, тому диференційовне; його частинна похідна за $v$ у $(u_0,u_0^{-1})$ — це $V\mapsto u_0V$. Вона оборотна з оберненою $W\mapsto u_0^{-1}W$ — *[[an.03.03 Derivative of a map between affine spaces#^thm-bilinear|теорема 9₂]]*.
> 2. Теореми 25–26 дають у околі $u_0$ єдиний **правий** обернений $u_п^{-1}$ біля $u_0^{-1}$, неперервний і диференційовний у $u_0$. Так само з $vu=I$ отримуємо **лівий** обернений $u_л^{-1}$ — *[[#^thm-existence|теорема 25]], [[#^thm-diff|теорема 26]]*.
> 3. Якщо є обидва, вони рівні: $u_л^{-1}=u_л^{-1}(uu_п^{-1})=(u_л^{-1}u)u_п^{-1}=u_п^{-1}$ — *асоціативність композиції*. Тому в околі $u_0$ все оборотне, і $\mathcal U$ відкрита.
> 4. Похідна за правилом (III, 8; 23): $du\circ v+u\circ dv=0$ (III, 8; 31) ⇒ $dv=-u^{-1}\circ du\circ u^{-1}$ (III, 8; 32) — *[[#^def-differential-rule|правило диференціалів]]*.

> [!proof]- Третє доведення: скінченна вимірність (с. 303–304)
> 1. $\dim F=\dim G=n$ (інакше $\mathcal U=\varnothing$). Матриці — це $\mathbb K^{n^2}$, а $\det$ — многочлен від $m_{ij}$, отже $C^\infty$.
> 2. $\mathcal U=\det^{-1}(\complement\{0\})$ — прообраз відкритої множини, тому відкрита — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]]*.
> 3. Елементи $M^{-1}$ — це $M_{ji}/\det M$, частки многочленів зі знаменником $\neq0$. Отже $M\mapsto M^{-1}$ належить $C^\infty$, і це навіть більше, ніж стверджує теорема.

![[an.03.08-invertible-slice.svg]]

> [!gap] Пункт 1° без повноти
> Шварц на с. 301 одразу каже: «припускаємо $F,G$ повними у всіх випадках». Отже 1° для неповних просторів формально лишається без доведення. Заповнюємо прогалину. Нехай $u_0,\ v=u_0+du\in\mathcal U$ і $\|u_0^{-1}\|\|du\|<1$.
> 1. Для $y\in\vec G$ і $x=v^{-1}y$: $\|x\|\le\|u_0^{-1}\|\|u_0x\|\le\|u_0^{-1}\|(\|vx\|+\|du\|\|x\|)$ — *$u_0x=vx-du\,x$*.
> 2. Звідси $\|v^{-1}\|\le\dfrac{\|u_0^{-1}\|}{1-\|u_0^{-1}\|\|du\|}$.
> 3. $v^{-1}-u_0^{-1}=-v^{-1}\,du\,u_0^{-1}$ — *множимо $v-u_0=du$ на $v^{-1}$ зліва і на $u_0^{-1}$ справа*. Тому $\|v^{-1}-u_0^{-1}\|\le\dfrac{\|u_0^{-1}\|^2\|du\|}{1-\|u_0^{-1}\|\|du\|}\to0$.
>
> Отже $u\mapsto u^{-1}$ неперервне на $\mathcal U$ без жодної повноти. Повнота потрібна лише для **відкритості** $\mathcal U$ (щоб $v$ взагалі був оборотний).

^gap-incomplete

> [!verify] с. 301, (III, 8; 26–27) і виноска
> Остання рівність (III, 8; 27): $\frac{\|u_0^{-1}\|^3\|du\|^2}{1-\|u_0^{-1}\|\|du\|}=\frac{\|u_0^{-1}\|^2\|du\|^2}{\|u_0^{-1}\|^{-1}-\|du\|}$. Виноска: якщо $\mathcal U\ne\varnothing$, то $\vec F$ повний ⇔ $\vec G$ повний (оборотний оператор переносить послідовності Коші). Нумерація формул стрибає з (III, 8; 27) на (III, 8; 31) — так у скані.

^verify-p301-neumann

> [!thm] Наслідок теореми 27 · с. 304 · *Derivative of an inverse family*
> Нехай $x\mapsto u(x)$ — диференційовне відображення відкритої $\Omega\subset E$ в $\mathcal L(\vec F;\vec G)$ ($F,G$ банахові), і всі $u(x)$ оборотні. Тоді $x\mapsto u^{-1}(x)$ диференційовне і
> $$(u^{-1})'(x)\cdot\vec X=-u^{-1}(x)\circ(u'(x)\cdot\vec X)\circ u^{-1}(x).\tag{III, 8; 33}$$
> Зокрема $\dfrac{d}{dt}M^{-1}=-M^{-1}\dfrac{dM}{dt}M^{-1}$ (III, 8; 34) і $(1/f)'=-f'/f^2$ (III, 8; 35).
>
> *Спирається на:* [[#^thm-inverse-op|теорема 27]] · [[an.03.04 Chain rule#^thm-chain|теорема 11]]

^cor-inverse-family

### Теорема 28: $C^1$-версія (с. 305–306)

> [!thm] Теорема 28 · с. 305 · *Implicit function theorem*
> $E,F,G$ — афінні нормовані, $f:\Omega\to G$ неперервно диференційовна на відкритій $\Omega\subset E\times F$.
> 1. Нехай $A\times B\subset\Omega$, $g:A\to B$ неперервна, задовольняє (III, 8; 2), і $\frac{\partial f}{\partial y}(x,g(x))$ оборотна для кожного $x\in A$. Тоді $g\in C^1(A)$.
> 2. Нехай $f(a,b)=c$, $\frac{\partial f}{\partial y}(a,b)$ оборотна і $\vec F$ повний. Тоді існують відкриті $A\ni a$, $B\ni b$, $A\times B\subset\Omega$, такі, що для $x\in A$ рівняння (III, 8; 1) має в $B$ єдиний розв'язок, і $g\in C^1(A;B)$ з похідною (III, 8; 16).
>
> *Спирається на:* [[#^thm-existence|теорема 25]] · [[#^thm-diff|теорема 26]] · [[#^thm-inverse-op|теорема 27]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]] · [[an.03.05 Mean value inequality#^thm-c1-partials|теорема 15]]

^thm-implicit

> [!proof]- Доведення (с. 305–306)
> 1. **(1°)** $g$ диференційовна в кожній точці, і $g'(x)=-\big(\frac{\partial f}{\partial y}(x,g(x))\big)^{-1}\circ\frac{\partial f}{\partial x}(x,g(x))$ (III, 8; 37) — *[[#^thm-diff|теорема 26]]*.
> 2. $x\mapsto\partial_xf(x,g(x))$ і $x\mapsto\partial_yf(x,g(x))$ неперервні — *композиція неперервних: $g$ і частинні похідні $f\in C^1$*.
> 3. $x\mapsto(\partial_yf(x,g(x)))^{-1}$ неперервне — *[[#^thm-inverse-op|теорема 27, 1°]]*. Композиція $(u,v)\mapsto v\circ u$ неперервна — *[[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]*. Отже $g'$ неперервна.
> 4. **(2°)** $\vec G$ повний, бо є оборотний оператор $\vec F\to\vec G$ (виноска с. 301). Тому $\mathcal U$ відкрита, і $\Omega_1=\{(x,y):\partial_yf(x,y)\in\mathcal U\}$ — відкритий окіл $(a,b)$ — *[[#^thm-inverse-op|теорема 27, 2°]], прообраз відкритої*.
> 5. Теорема 25 на $\Omega_1$ дає $A,B$ і неперервну $g$. Оскільки $(x,g(x))\in\Omega_1$, виконано умови 1°, і $g\in C^1$ — *[[#^thm-existence|теорема 25]] + крок 1–3*.

**Наслідок (с. 306).** Для банахових $F,G$ відображення $u\mapsto u^{-1}$ неперервно диференційовне разом з оберненим: це теорема 28, 1° для рівняння $uv=I$.

### Скалярний випадок: вертикальні дотичні й особливі точки (с. 306–308)

Для $E=F=G=\mathbb K$ частинна похідна-відображення — це множення на число $q=\partial f/\partial y(a,b)$, оборотне ⇔ $q\ne0$. Отримуємо шкільну теорему про неявну функцію:
$$g'(a)=-\frac{\partial f/\partial x\,(a,b)}{\partial f/\partial y\,(a,b)}.\tag{III, 8; 38}$$
Якщо $\partial_yf=0$, а $\partial_xf\ne0$, міняємо ролі: $x=h(y)$, $h'(b)=0$, і дотична вертикальна. Тоді $y$ як функцію $x$ виразити неможливо, і це видно з рисунка вгорі.

Якщо $\partial_xf=\partial_yf=0$, точка **особлива**. Вона може бути ізольованою ($x^2+y^2=0$). А може бути подвійною точкою, і тоді Шварц показує, як застосувати теорему «в обхід».

> [!thm] Гілки в подвійній точці · с. 307–308 · *branches at a double point*
> Нехай $f\in C^3$, $f(0,0)=0$, $f'(0)=0$, $f(x,y)=\frac12(rx^2+2sxy+ty^2)+\dots$ (III, 8; 38₂). Покладемо $m=y/x$, $F(x,m)=f(x,mx)$ і $G(x,m)=F(x,m)/x^2$ (клас $C^1$ — теорема 119 гл. IV). Тоді
> $$G(0,m_0)=\tfrac12(r+2sm_0+tm_0^2),\qquad\frac{\partial G}{\partial m}(0,m_0)=s+m_0t.\tag{III, 8; 38₃–38₄}$$
> Якщо тричлен $r+2sm+tm^2$ має два **різні** корені $m_1,m_2$, то $\partial G/\partial m\ne0$ у них. Теорема 28 дає дві $C^1$-гілки $y=x\mu_1(x)$, $y=x\mu_2(x)$ з дотичними нахилів $m_1,m_2$.
>
> *Спирається на:* [[#^thm-implicit|теорема 28]] · [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano|теорема 21]]

^thm-branches

Мораль Шварца: теорему можна застосовувати й там, де її умови прямо не виконано, після вдалої заміни змінних. Тричлен тут — та сама квадратична форма $rX^2+2sXY+tY^2$, що класифікувала екстремуми в §7. Два різні корені — це випадок 3 (сідло), і лінія рівня через сідло — дві криві, що перетинаються. Без коренів (випадки 1–2) точка ізольована. Подвійний корінь (вістря $y^2=x^3$) — вироджений випадок, де метод не працює.

![[an.03.08-singular-points.svg]]

> [!verify] с. 307, (III, 8; 38₃)
> У скані: $G(0,m_0)=\lim_{x\to0}\frac{F(x,m_0x)}{x^2}$. За означенням $F(x,m)=f(x,mx)$, тож має бути $\frac{F(x,m_0)}{x^2}=\frac{f(x,m_0x)}{x^2}$. Схоже на опечатку (змішано $F$ і $f$). Також перевірте, що (III, 8; 38₄) — $s+m_0t$ без множника.

^verify-p307-branches

### Скінченна вимірність (с. 308–309)

$z_i=F_i((x_k)_{k\in K},(y_j)_{j\in J})$ (III, 8; 39). Оборотність $Q$ означає $|I|=|J|$ і ненульовий **якобіан** $\det\big(\partial F_i/\partial y_j(a,b)\big)$. Тоді $y_j=G_j((x_k))$ (III, 8; 40), і матриця похідних — «частка двох матриць»:
$$\Big(\frac{\partial G_i}{\partial x_k}\Big)=-\Big(\frac{\partial F_i}{\partial y_j}\Big)^{-1}\Big(\frac{\partial F_i}{\partial x_k}\Big).\tag{III, 8; 41}$$
На практиці матрицю не обертають. Для кожного $k$ розв'язують лінійну систему $\frac{\partial F_i}{\partial x_k}dx_k+\sum_j\frac{\partial F_i}{\partial y_j}dy_j=0$ (III, 8; 42). Це в точності те, що роблять autodiff-бібліотеки для неявних шарів: один `solve` замість оберненої матриці.

### Теорема 29: обернена функція (с. 309–311)

> [!thm] Теорема 29 · с. 309 · *Inverse function theorem*
> $E,F$ — афінні **повні** нормовані, $f:\Omega\to F$ неперервно диференційовна на відкритій $\Omega\subset E$.
> 1. Якщо $f'(a)$ оборотна в $\mathcal L(\vec E;\vec F)$, то образ кожного околу $a$ — окіл $b=f(a)$. Існують відкриті $A\ni a$, $B\ni b$ такі, що $f$ — гомеоморфізм $A$ на $B$, неперервно диференційовний разом з оберненим, і
> $$(f^{-1})'(b)=(f'(a))^{-1}.\tag{III, 8; 43}$$
> 2. Якщо $f'(x)$ оборотна для всіх $x\in\Omega$, то $f$ відображає відкриті множини у відкриті, зокрема $f(\Omega)$ відкрита. Якщо ще й $f$ ін'єктивна, то $f$ — $C^1$-гомеоморфізм $\Omega$ на $f(\Omega)$.
>
> *Спирається на:* [[#^thm-implicit|теорема 28]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism|теорема 11 гл. II]] · [[an.03.04 Chain rule#^cor-inverse|наслідок 4 теореми 11]]

^thm-inverse-function

> [!proof]- Доведення (с. 310–311)
> 1. $x=g(y)$ — неявна функція рівняння $f_1(x,y)=f(x)-y=0$, $f_1:\Omega\times F\to\vec F$. Тут шукаємо $x$ через $y$, тож потрібна оборотність $\partial f_1/\partial x=f'(x)$. Маємо $\partial f_1/\partial y=-I$, обидві частинні похідні неперервні, отже $f_1\in C^1$ — *[[an.03.05 Mean value inequality#^thm-c1-partials|теорема 15]]*.
> 2. Теорема 28, 2° в $(a,b)$ дає відкриті $A_0\ni a$, $B\ni b$: для $y\in B$ рівняння $f(x)=y$ має єдиний розв'язок $x=g(y)\in A_0$, $g\in C^1$ — *[[#^thm-implicit|теорема 28]]*.
> 3. $A_0$ завеликий: $f(A_0)\supset B$, але може бути більшим. Беремо $A=A_0\cap f^{-1}(B)$ — відкриту як перетин відкритих — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open|теорема 7]]*.
> 4. $f(A)\subset B$. Також $g(B)\subset A$, бо $f(g(y))=y\in B$. Отже $f|_A$ і $g$ взаємно обернені $C^1$-гомеоморфізми.
> 5. Окіл $\mathcal V\ni a$: $f(\mathcal V\cap A)$ — окіл $b$ у $B$, отже і в $F$ ($B$ відкрита). Тим більше $f(\mathcal V)$ — окіл $b$.
> 6. Похідна з правила (III, 8; 23): $f'(a)\,dx-dy=0$ (III, 8; 44) ⇒ $dx=(f'(a))^{-1}dy$ (III, 8; 45).
> 7. **(2°)** Для відкритої $\mathcal O\subset\Omega$: за 1° $f(\mathcal O)$ — окіл кожної своєї точки, тобто відкрита. Якщо $f$ ін'єктивна, вона — неперервна бієкція на $f(\Omega)$, що переводить відкриті у відкриті, тобто гомеоморфізм — *[[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism|теорема 11 гл. II]]*. Біля кожної точки $f^{-1}=g\in C^1$.

**Зауваження (с. 311).** Наслідок 4 теореми 11 дає ту саму формулу (III, 8; 43), але логіка обернена. Там **дано** два диференційовні взаємно обернені гомеоморфізми, і з цього випливає оборотність $f'(a)$. Тут **дано** оборотність $f'(a)$, і з неї випливає існування оберненої. У координатах умова — $\dim E=\dim F$ і ненульовий якобіан.

![[an.03.08-inverse-maps.svg]]

### Відкриті відображення й локальні гомеоморфізми (с. 311–314)

> [!def] Відкрите відображення, локальний гомеоморфізм · с. 311–312 · *open map, local homeomorphism*
> Неперервне $f:\Omega\to F$ між топологічними просторами **відкрите**, якщо образ кожної відкритої множини відкритий. $f$ — **локальний гомеоморфізм**, якщо кожна $a\in\Omega$ має відкритий окіл $A$ такий, що $f(A)=B$ відкрита і $f:A\to B$ — гомеоморфізм.
>
> *Спирається на:* [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism|гомеоморфізм]]

^def-open-map

> [!thm] Твердження A–D · с. 312 · *open maps*
> - **A)** $f$ відкрите ⇔ для кожної $a$ образ кожного околу $a$ — окіл $f(a)$.
> - **B)** Локальний гомеоморфізм — відкрите відображення.
> - **C)** $E$ повний, $f\in C^1$, $f'(x)$ оборотна всюди ⇒ $f$ — локальний гомеоморфізм.
> - **D)** Відкрите ін'єктивне $f$ — гомеоморфізм $\Omega$ на $f(\Omega)$.
>
> Схема: (умови C) ⇒ локальний гомеоморфізм ⇒ відкрите ⇔ (образ околу — окіл).
>
> *Спирається на:* [[#^thm-inverse-function|теорема 29]] · [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism|теорема 11 гл. II]]

^thm-open-maps

Жодну стрілку не можна обернути, і Шварц дає контрприклад на кожну:

| Хибне обернення | Контрприклад |
|---|---|
| $C^1$-локальний гомеоморфізм ⇒ $f'$ оборотна | $x\mapsto x^3$: гомеоморфізм $\mathbb R$, $f'(0)=0$, $\sqrt[3]y$ недиференційовна в 0 |
| відкрите ⇒ локальний гомеоморфізм | проєкція $(x,y)\mapsto x$, $\mathbb R^2\to\mathbb R$ |
| у D) можна без ін'єктивності | $z\mapsto z^2$ на $\mathbb C\setminus\{0\}$: $f'(z)=2z\ne0$, але $f(z)=f(-z)$ |

> [!thm] Теорема 30 · с. 313 · *Surjective derivative ⇒ open*
> $f\in C^1$ на відкритій $\Omega$ нормованого $E$ зі значеннями в **скінченновимірному** $F$.
> 1. Якщо $f'(a)$ сюр'єктивне, то образ кожного околу $a$ — окіл $f(a)$.
> 2. Якщо $f'(x)$ сюр'єктивне для всіх $x$, то $f$ відкрите.
>
> (Скінченновимірність можна замінити повнотою $E$ і $F$.)
>
> *Спирається на:* [[#^thm-inverse-function|теорема 29]] · [[an.02.11 Complete metric spaces#^thm-balls-compact-complete|теорема 41 гл. II]] · [[#^thm-open-maps|A)]]

^thm-surjective

> [!proof]- Доведення (с. 314)
> 1. $(\vec f_i)_{i\le m}$ — базис $\vec F$. Беремо прообрази $\vec X_i$ з $f'(a)\vec X_i=\vec f_i$. Вони лінійно незалежні, бо їхні образи незалежні — *лінійність*.
> 2. $\vec E_0=\operatorname{span}(\vec X_i)$ має розмірність $m$, і $f'(a)|_{\vec E_0}$ — сюр'єкція між просторами однакової розмірності, отже бієкція.
> 3. $\vec E_0$ скінченновимірний, тож повний — *[[an.02.11 Complete metric spaces#^thm-balls-compact-complete|теорема 41]]*.
> 4. Звуження $f$ на $a+\vec E_0$ має в $a$ оборотну похідну. За теоремою 29 образ навіть $\mathcal V\cap(a+\vec E_0)$ — окіл $f(a)$ — *[[#^thm-inverse-function|теорема 29, 1°]]*.
> 5. 2° — як у теоремі 29 через критерій A). Про локальний гомеоморфізм мови немає, бо $f'(x)$ не ін'єктивне.

### Теорема 31: похідні вищих порядків (с. 314–316)

> [!thm] Теорема 31 · с. 314 · *Higher derivatives of the implicit function*
> Якщо в умовах теореми 28 $f\in C^m(\Omega)$, то неявна функція $g\in C^m(A)$.
>
> *Спирається на:* [[#^thm-implicit|теорема 28]] · [[an.03.06 Higher-order derivatives#^thm-comp-cm|теорема 19]] · [[an.03.06 Higher-order derivatives#^thm-leibniz|теорема 18]] · [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]

^thm-implicit-cm

> [!proof]- Доведення (с. 314–315) — індукція за $m$
> 1. $m=1$ — теорема 28. Нехай твердження правильне для $m-1\ge1$.
> 2. Рівняння $uv=I$ — частковий випадок з $C^\infty$-лівою частиною (білінійна неперервна). За припущенням індукції $u\mapsto u^{-1}$ належить $C^{m-1}$ на $\mathcal U$.
> 3. У (III, 8; 37): $g\in C^{m-1}$ (індукція) і $\partial_xf,\partial_yf\in C^{m-1}$, тож $x\mapsto\partial_xf(x,g(x))$, $x\mapsto\partial_yf(x,g(x))$ і $x\mapsto(\partial_yf(x,g(x)))^{-1}$ належать $C^{m-1}$ — *[[an.03.06 Higher-order derivatives#^thm-comp-cm|теорема 19]]*.
> 4. $(u,v)\mapsto v\circ u$ білінійне неперервне, тому $g'\in C^{m-1}$ — *[[an.03.06 Higher-order derivatives#^thm-leibniz|теорема 18]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation|теорема 54]]*. Отже $g\in C^m$.

> [!def] Дифеоморфізм · с. 315 · *diffeomorphism*
> Бієкція, яка разом з оберненою належить $C^m$, — **$C^m$-дифеоморфізм**.
>
> *Спирається на:* [[an.03.06 Higher-order derivatives#^def-cm|клас $C^m$]]

^def-diffeo

Наслідки (с. 315–316):
- **Наслідок 1.** $u\mapsto u^{-1}$ — $C^\infty$-дифеоморфізм $\mathcal U$ на $\mathcal U^{-1}$ (банахові $F,G$).
- **Наслідок 1₂.** $u\in C^m(\Omega;\mathcal L(\vec F;\vec G))$ з оборотними значеннями ⇒ $u^{-1}\in C^m$; зокрема $1/f\in C^m$ для $f\in C^m$ без нулів.
- **Друга похідна оберненої матриці:** $\dfrac{d^2}{dt^2}(M^{-1})=2M^{-1}\dfrac{dM}{dt}M^{-1}\dfrac{dM}{dt}M^{-1}-M^{-1}\dfrac{d^2M}{dt^2}M^{-1}$.
- **Наслідок 2.** У теоремі 29, 1° з $f\in C^m$ обернене теж $C^m$: $f$ — $C^m$-дифеоморфізм $A$ на $B$.

^cor-diffeo

### Обчислення других похідних (с. 316–318)

Загальна формула $g^{(m)}$ через похідні $f$ — «надзвичайно складна». Шварц розбирає приклад $f(x,y,z)=0$ (III, 8; 46) з $\partial f/\partial z\ne0$. Позначення Монжа: $p,q$ — перші похідні $z$, $r,s,t$ — другі.
$$p=-\frac{f_x}{f_z},\quad q=-\frac{f_y}{f_z};\qquad r=\frac{-f_{xx}f_z^2+2f_{xz}f_xf_z-f_{zz}f_x^2}{f_z^3},\tag{III, 8; 47–48}$$
$$s=\frac{-f_{xy}f_z^2+f_{xz}f_yf_z+f_{yz}f_xf_z-f_{zz}f_xf_y}{f_z^3},\qquad t=\frac{-f_{yy}f_z^2+2f_{yz}f_yf_z-f_{zz}f_y^2}{f_z^3}.$$

Три способи дістати ці формули:
1. Двічі продиференціювати за правилом ланцюга.
2. Продиференціювати $f_x+pf_z=0$ (III, 8; 49) і підставити $dz=p\,dx+q\,dy$, $dp=r\,dx+s\,dy$, $dq=s\,dx+t\,dy$ (III, 8; 50).
3. **Тейлор:** підставити $Z=pX+qY+\frac12(rX^2+2sXY+tY^2)+\dots$ (III, 8; 52) у розклад $f(x+X,y+Y,z+Z)-f=0$ (III, 8; 51) і прирівняти коефіцієнти. При $X^2,XY,Y^2$ виходить
$$f_zr+f_{xx}+f_{zz}p^2+2f_{xz}p=0,\quad f_zs+f_{zz}pq+f_{yz}p+f_{xz}q+f_{xy}=0,\quad f_zt+f_{yy}+f_{zz}q^2+2f_{yz}q=0.\tag{III, 8; 53}$$

Третій спосіб — це по суті автоматичне диференціювання в режимі «усічених рядів» (jets). Варіант (III, 8; 54–55) спершу виражає $Z$ через $XZ,YZ,Z^2$, а потім підставляє $Z\approx pX+qY$.

> [!verify] с. 316–317, (III, 8; 48) і (III, 8; 53)
> Формули для $r,s,t$ перевірено тестом `test_theorem31_second_partials_sphere` (сфера) і `test_theorem31_taylor_method_53` (випадкові похідні: (48) задовольняють (53)). Звірте зі сканом знаки й множник $2$ при $f_{xz}f_xf_z$.

^verify-p316-second

### Заміна змінних і функцій (с. 318–319)

Нехай дано рівняння в частинних похідних $F(x,y,z,p,q,r,s,t)=0$ (III, 8; 56) і одночасна заміна змінних і функції $X=X(x,y,z)$, $Y=Y(x,y,z)$, $Z=Z(x,y,z)$ (III, 8; 57). Заміна законна, коли (57) — $C^2$-дифеоморфізм, а поверхня $z=z(x,y)$ переходить у $Z=Z(X,Y)$ класу $C^2$. Тут потрібні теореми 29 і 31.

Рецепт такий. З $dZ=P\,dX+Q\,dY$ підстановкою диференціалів з (57) отримуємо $dz=p\,dx+q\,dy$, тобто $p,q$ через $x,y,z,P,Q$. Ще одне диференціювання дає $r,s,t$. Наприкінці $(x,y,z)$ виражають через $(X,Y,Z)$. Виноска Шварца: перш ніж застосовувати стандартну заміну, «треба подумати». Приклад — кривина кривої, переведена з декартових координат у полярні.

## Приклади й контрприклади

| Твердження | Умова | Що буде без неї |
|---|---|---|
| теорема 25 | $Q=\partial_yf(a,b)$ оборотна | коло в $(1,0)$: при $x>1$ розв'язків немає, при $x<1$ — два біля 0 |
| теорема 25 | $\partial_yf$ неперервна | $g(y)=y+2y^2\sin\frac1y$: $g'(0)=1$, але $g(y)=x$ має кілька розв'язків біля 0 |
| теорема 25 (не необхідна) | — | $y^3=x$: $Q=0$, проте $g=\sqrt[3]x$ існує й неперервна (але не диференційовна) |
| теорема 26 | $g$ неперервна в $a$ | «стрибаюча» $g=\pm\sqrt{1-x^2}$ на $\mathbb Q$ / $\mathbb R\setminus\mathbb Q$ |
| теорема 27, 2° | повнота | без неї $\mathcal U$ може не бути відкритою; неперервність $u^{-1}$ — [[#^gap-incomplete|прогалина]] |
| правий обернений єдиний | $u$ оборотний | $u=(1\ 0):\mathbb R^2\to\mathbb R$, $v=(1,c)^\top$ при будь-якому $c$ |
| теорема 29, 2° | ін'єктивність | $z\mapsto z^2$ на $\mathbb C^*$; $e^x(\cos y,\sin y)$ (задача 2) |
| $C^1$-гомеоморфізм ⇒ дифеоморфізм | $f'$ оборотна | $x^3$ |
| відкрите ⇒ локальний гомеоморфізм | — | проєкція $\mathbb R^2\to\mathbb R$ |
| гілки в подвійній точці | різні корені тричлена | вістря $y^2=x^3$ (подвійний корінь $m=0$) |

## Застосування

### ML/DL: неявне диференціювання

> [!ml] Deep equilibrium models і неявні шари
> DEQ (Bai, Kolter, Koltun 2019) замінює $L$ шарів однією нерухомою точкою $z^*=h_\theta(z^*,x)$. Це рівняння $f(x,z)=z-h_\theta(z,x)=0$, і теорема 25 гарантує існування й неперервність, коли $\partial_zh$ — стиск. Градієнт дає теорема 26: $\frac{dz^*}{d\theta}=(I-\partial_zh)^{-1}\partial_\theta h$. Це один лінійний розв'язок з пам'яттю $O(1)$ за глибиною, без збереження ітерацій. Так само диференціюють шари-оптимізатори (OptNet, cvxpylayers): умови KKT — це $f(x,y)=0$, і градієнт розв'язку за параметрами — $-Q^{-1}P$.

![[an.03.08-deq-gradient.svg]]

> [!ml] Гіперградієнти й meta-learning
> Оптимальні ваги $w^*(\lambda)$ задано рівнянням $\nabla_wL_{\text{train}}(w,\lambda)=0$. Тоді $\frac{dw^*}{d\lambda}=-(\nabla^2_{ww}L)^{-1}\nabla^2_{w\lambda}L$, і гіперградієнт валідаційної втрати рахується без розгортання навчання (Lorraine et al. 2020; iMAML). Гессіан $\nabla^2_{ww}L$ тут — саме $Q$, і його оборотність (строгий мінімум, §7) — умова теореми. Приклад — задача 3.

> [!ml] Normalizing flows і оборотні мережі
> Потік — дифеоморфізм $f:\mathbb R^n\to\mathbb R^n$, і щільність переноситься як $p_X(x)=p_Z(f(x))|\det f'(x)|$. Теорема 29 гарантує, що $f$ з $\det f'\ne0$ локально оборотна. Але глобальна оборотність вимагає ін'єктивності (контрприклад $z^2$). i-ResNet (Behrmann et al. 2019) забезпечує її так само, як теорема 25: $f(x)=x+h(x)$ з $\operatorname{Lip}h<1$ обертається нерухомою точкою $x=y-h(x)$, тобто стиском.

### Імовірність і статистика

> [!ml] Неявна репараметризація (implicit reparameterization)
> Щоб диференціювати $\mathbb E_{z\sim q_\theta}[\ell(z)]$ для розподілів без явної оберненої CDF (Gamma, Beta, von Mises), Figurnov et al. (2018) беруть рівняння $F(z;\theta)=u$. Скалярна формула (III, 8; 38) дає $\frac{\partial z}{\partial\theta}=-\frac{\partial F/\partial\theta}{\partial F/\partial z}=-\frac{\partial_\theta F(z;\theta)}{q_\theta(z)}$. Знаменник — щільність, тож умова $q\{\ne0\}$ — це саме $Q$ оборотне.

> [!ml] Дельта-метод і заміна змінних
> Розподіл $Y=f(X)$ для дифеоморфізму $f$ має щільність $p_X(f^{-1}(y))\,|\det(f^{-1})'(y)|$, і $(f^{-1})'=(f')^{-1}$ — це (III, 8; 43). Похідна $d(\Sigma^{-1})=-\Sigma^{-1}d\Sigma\,\Sigma^{-1}$ (III, 8; 25) — основа градієнтів log-likelihood гауссових процесів і матриці Фішера для коваріаційних параметрів.

### Scientific ML і числові методи

> [!ml] Adjoint-метод для задач з PDE-обмеженнями
> Стан $u(\theta)$ задано дискретизованим рівнянням $R(u,\theta)=0$. Тоді $\frac{dJ}{d\theta}=\partial_\theta J-\lambda^\top\partial_\theta R$, де $(\partial_uR)^\top\lambda=(\partial_uJ)^\top$. Це (III, 8; 16), де обертання $Q=\partial_uR$ замінено одним спряженим розв'язком, і саме так диференціюються solver-in-the-loop моделі, PINN-гібриди й диференційовні симулятори (JAX-MD, dolfin-adjoint).

> [!ml] Неявні схеми й продовження за параметром
> Неявний Ейлер $y_{n+1}=y_n+hf(y_{n+1})$ — рівняння $F(y_{n+1},y_n)=0$ з $\partial F/\partial y_{n+1}=I-hf'$. При малому $h$ воно оборотне, і теорема 25 дає єдиний розв'язок біля $y_n$. Обчислюється він ітерацією Ньютона, тією самою $\Phi$ з доведення. Методи продовження (AUTO, pseudo-arclength) йдуть уздовж кривої $f(x,\lambda)=0$, а в **складках** $\partial_xf$ вироджується. Там параметризують довжиною дуги, як Шварц у пункті про вертикальну дотичну.

![[an.03.08-fold-continuation.svg]]

### Фізика й інженерія

> [!ml] Термодинаміка, механіка, робототехніка
> - **Термодинаміка:** стан задано рівнянням $f(p,V,T)=0$. Три застосування (III, 8; 38) дають правило $\big(\frac{\partial p}{\partial V}\big)_T\big(\frac{\partial V}{\partial T}\big)_p\big(\frac{\partial T}{\partial p}\big)_V=-1$ (вправа 1).
> - **Перетворення Лежандра:** $p=\partial L/\partial\dot q$ обертається за $\dot q$ тоді й лише тоді, коли гессіан $\partial^2L/\partial\dot q^2$ невироджений. Це теорема 29, і без неї гамільтонова механіка не визначена (вироджені лагранжіани — калібрувальні теорії).
> - **Обернена кінематика:** кути $\theta$ маніпулятора, що дають позицію $x=k(\theta)$. Сингулярні конфігурації — це точки, де якобіан $k'(\theta)$ вироджений, тобто умова теореми 29 порушена. Біля них оберненої немає.

### CS і графіка

> [!ml] Неявні поверхні
> Signed distance fields і нейронні неявні поверхні (DeepSDF, NeRF-геометрія) задають форму рівнянням $f(x)=0$. Там, де $\nabla f\ne0$, теорема 28 (у формі теореми 30) гарантує, що це гладка поверхня, локально — графік. Нормаль — $\nabla f/\|\nabla f\|$. Особливі точки $\nabla f=0$ дають артефакти marching cubes.

## Термінологія

| Українською | English | Русский (Шварц) | Français |
|---|---|---|---|
| неявна функція | implicit function | неявная функция | fonction implicite |
| теорема про неявну функцію | implicit function theorem | теорема о неявной функции | théorème des fonctions implicites |
| обернена функція | inverse function | обратная функция | fonction réciproque |
| оборотний оператор | invertible operator | обратимый элемент | élément inversible |
| правий / лівий обернений | right / left inverse | обратный справа / слева | inverse à droite / à gauche |
| якобіан | Jacobian (determinant) | якобиан | jacobien |
| особлива точка | singular point | особая точка | point singulier |
| подвійна точка | double point (node) | двойная точка | point double |
| вістря | cusp | точка возврата | point de rebroussement |
| відкрите відображення | open map | открытое отображение | application ouverte |
| локальний гомеоморфізм | local homeomorphism | локальный гомеоморфизм | homéomorphisme local |
| дифеоморфізм | diffeomorphism | диффеоморфизм | difféomorphisme |
| заміна змінних | change of variables | замена переменных | changement de variables |

> [!verify] Терміни
> Зі скану: «неявной функции», «обратимый элемент», «обратный справа», «якобиан», «особую точку», «двойную точку», «открытым отображением», «локальным гомеоморфизмом», «$C^m$-диффеоморфизмом», «замена переменных и замена функций». «Вістря» / «точка возврата» — наш термін (у Шварца цього прикладу немає).

^verify-terms-implicit

## Код і тести

- Математика (`src/mathkit/core/implicit.py`):
  - розв'язувачі: `contraction_solve` (ітерація $\Phi$ з доведення теореми 25), `newton_solve`;
  - похідні: `implicit_derivative` ($-Q^{-1}P$), `inverse_derivative`, `inverse_matrix_second`;
  - ряд Неймана: `neumann_inverse`, `second_order_bound` (III, 8; 27);
  - особливі точки й другі похідні: `branch_slopes`, `implicit_second_partials` (III, 8; 48).
- Тести: `tests/theorems/test_an_03_08_implicit.py` — 21 тест (теореми 25–31, контрприклади, задачі).
- Рисунки: `src/mathkit/figures/analysis/an_03_differential_implicit.py` — 8 статичних і анімація.

> [!lean] Формалізація: `lean/MathAtlas/Analysis/Ch03/ImplicitFunction.lean`
> - теорема 27: `Atlas.An0308.inverse_deriv`, `Atlas.An0308.inverse_second_order`, `Atlas.An0308.units_open`;
> - (III, 8; 35): `Atlas.An0308.inv_deriv`;
> - теорема 29: `Atlas.An0308.inverse_function`, `Atlas.An0308.image_nhds`, `Atlas.An0308.local_inverse_both`;
> - теорема 28 (у формі mathlib — сюр'єктивна похідна, скінченновимірна ціль): `Atlas.An0308.implicit_function`;
> - контрприклади с. 313: `Atlas.An0308.cube_deriv_zero`, `Atlas.An0308.square_not_injective`.

У mathlib теорема про неявну функцію сформульована через **сюр'єктивну** $f':E\to F$ і її ядро. Неявна функція — це $\varphi(y,k)$ з $f(\varphi(y,k))=y$, параметризована ядром. Це ближче до теореми 30, ніж до 28: розщеплення $E=\ker f'\oplus\vec E_0$ і є крок 1–2 доведення теореми 30.

## Вправи

**1.** Рівняння $f(p,V,T)=0$ визначає кожну змінну через дві інші. Доведіть $\big(\frac{\partial p}{\partial V}\big)_T\big(\frac{\partial V}{\partial T}\big)_p\big(\frac{\partial T}{\partial p}\big)_V=-1$, припустивши, що всі частинні похідні $f$ ненульові.

> [!solution]-
> За (III, 8; 38): $\big(\frac{\partial p}{\partial V}\big)_T=-\frac{f_V}{f_p}$, $\big(\frac{\partial V}{\partial T}\big)_p=-\frac{f_T}{f_V}$, $\big(\frac{\partial T}{\partial p}\big)_V=-\frac{f_p}{f_T}$ — *[[#^thm-implicit|теорема 28]], тричі*. Добуток $(-1)^3\frac{f_Vf_Tf_p}{f_pf_Vf_T}=-1$. Інтуїція «скорочення дробів» дала б $+1$, і саме тому її не можна застосовувати до частинних похідних.

**2.** Виведіть $\frac{d^2}{dt^2}M^{-1}$ (с. 316), диференціюючи (III, 8; 34).

> [!solution]-
> $\frac{d}{dt}\big(-M^{-1}M'M^{-1}\big)=-(M^{-1})'M'M^{-1}-M^{-1}M''M^{-1}-M^{-1}M'(M^{-1})'$ — *[[an.03.06 Higher-order derivatives#^thm-leibniz|правило добутку]], некомутативно*. Підставляємо $(M^{-1})'=-M^{-1}M'M^{-1}$: перший і третій доданки дають $2M^{-1}M'M^{-1}M'M^{-1}$. Тест `test_matrix_inverse_t_derivatives`.

**3.** Доведіть, що $u\mapsto u^{-1}$ неперервне на $\mathcal U$ без припущення повноти, і поясніть, навіщо Шварцу повнота в 2°.

> [!solution]-
> Див. [[#^gap-incomplete|прогалину]]: $\|v^{-1}-u_0^{-1}\|\le\frac{\|u_0^{-1}\|^2\|du\|}{1-\|u_0^{-1}\|\|du\|}$ для оборотних $v=u_0+du$. Повнота потрібна для того, щоб будь-який $v$ з $\|du\|<\|u_0^{-1}\|^{-1}$ **був** оборотним (збіжність ряду Неймана), тобто для відкритості $\mathcal U$ і для лінійного наближення на цілій кулі.

**4.** $g(y)=y+2y^2\sin(1/y)$, $g(0)=0$. Покажіть, що $g'(0)=1$, але $g$ не ін'єктивна в жодному околі нуля. Яка умова теореми 25 порушена для $f(x,y)=g(y)-x$?

> [!solution]-
> $g'(0)=\lim\frac{y+2y^2\sin(1/y)}y=1$. При $y\ne0$: $g'(y)=1+4y\sin\frac1y-2\cos\frac1y$, і в точках $y_k=\frac1{2\pi k}$ маємо $g'(y_k)=-1<0$. Отже $g$ спадає біля $y_k\to0$ і не монотонна, тобто не ін'єктивна ні в якому околі. Порушено **неперервність** $\partial f/\partial y=g'$ у $(0,0)$; оборотність $Q=1$ є. Тест `test_counterexample_discontinuous_partial`.

**5.** Знайдіть дотичні в подвійній точці лемніскати $(x^2+y^2)^2=x^2-y^2$ методом $m=y/x$.

> [!solution]-
> Квадратична частина $f=-(x^2-y^2)+\dots$, тож $\frac12(r x^2+2sxy+ty^2)=-x^2+y^2$, тобто $r=-2$, $s=0$, $t=2$. Тричлен $-2+2m^2$ має корені $m=\pm1$, різні, і $\partial G/\partial m=s+mt=\pm2\ne0$ — *[[#^thm-branches|гілки]]*. Дві $C^1$-гілки з дотичними $y=\pm x$. Тест `test_double_point_lemniscate`.

## Задачі

*Розв'язок і рисунок — у згорнутому блоці.*

### Задача 1. Декартів лист

Крива $x^3+y^3=3xy$. Доведіть, що біля $(\frac32,\frac32)$ вона — графік $y=g(x)$, і знайдіть $g'(\frac32)$, $g''(\frac32)$. Що відбувається в початку координат?

> [!solution]- Розв'язок
> 1. $f_x=3x^2-3y$, $f_y=3y^2-3x$. У $(\frac32,\frac32)$: $f_x=f_y=\frac{27}4-\frac92=\frac94\ne0$ ⇒ теорема 28 застосовна, $g'=-f_x/f_y=-1$ — *(III, 8; 38)*.
> 2. Двовимірний аналог (III, 8; 48): $g''=-\dfrac{f_{xx}f_y^2-2f_{xy}f_xf_y+f_{yy}f_x^2}{f_y^3}$, $f_{xx}=6x=9$, $f_{xy}=-3$, $f_{yy}=9$.
> 3. Чисельник $=\frac{81}{16}(9+6+9)=\frac{243}2$, знаменник $\big(\frac94\big)^3=\frac{729}{64}$, тож $g''=-\frac{243}2\cdot\frac{64}{729}=-\frac{32}3$.
> 4. У $(0,0)$: $f_x=f_y=0$ — особлива точка. Квадратична частина $-3xy$: $r=t=0$, $s=-3$. Тричлен $2sm=-6m$ дає корінь $m=0$ (гілка $y\approx0$), а друга гілка вертикальна ($x\approx0$; міняємо ролі $x,y$).
>
> **Відповідь:** $g'=-1$, $g''=-\frac{32}3$; у нулі — подвійна точка з дотичними $y=0$ і $x=0$. Тест `test_problem1_folium`.
>
> ![[an.03.08-folium.svg]]

### Задача 2. Комплексна експонента

$f(x,y)=e^x(\cos y,\sin y)$, $\mathbb R^2\to\mathbb R^2$. Покажіть, що $f$ — локальний дифеоморфізм, але не гомеоморфізм на образ, і знайдіть $(f^{-1})'(f(0,\frac\pi4))$ для локальної оберненої.

> [!solution]- Розв'язок
> 1. $f'(x,y)=e^x\begin{psmallmatrix}\cos y&-\sin y\\\sin y&\cos y\end{psmallmatrix}$, $\det=e^{2x}\ne0$ ⇒ за теоремою 29 (2°) $f$ відкрите і локальний $C^1$-гомеоморфізм; за наслідком 2 — навіть $C^\infty$-дифеоморфізм локально — *[[#^thm-inverse-function|теорема 29]], [[#^cor-diffeo|наслідок 2]]*.
> 2. $f(x,y+2\pi)=f(x,y)$ — не ін'єктивне, тож умова D) порушена, і глобального гомеоморфізму на $f(\mathbb R^2)=\mathbb R^2\setminus\{0\}$ немає.
> 3. $(f^{-1})'(f(a))=(f'(a))^{-1}=R(\frac\pi4)^{-1}=R(-\frac\pi4)=\frac1{\sqrt2}\begin{psmallmatrix}1&1\\-1&1\end{psmallmatrix}$ — *(III, 8; 43)*. Локальна обернена — $(\ln|w|,\arg w)$ з вибраною гілкою аргументу.
>
> **Відповідь:** $\frac1{\sqrt2}\begin{psmallmatrix}1&1\\-1&1\end{psmallmatrix}$. Тест `test_problem2_exp_map`.
>
> ![[an.03.08-inverse-maps.svg]]

### Задача 3. Гіперградієнт гребеневої регресії

$w^*(\lambda)=\arg\min_w\|Xw-y\|^2+\lambda\|w\|^2$. Знайдіть $dw^*/d\lambda$ без явної формули $w^*$, лише з умови оптимальності.

> [!solution]- Розв'язок
> 1. Умова оптимальності (Ферма, §7): $F(w,\lambda)=X^\top(Xw-y)+\lambda w=0$ — *[[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat|теорема 23]]*.
> 2. $\partial_wF=X^\top X+\lambda I$ — додатно визначена при $\lambda>0$, отже оборотна; $\partial_\lambda F=w$.
> 3. За теоремою 26: $\dfrac{dw^*}{d\lambda}=-(X^\top X+\lambda I)^{-1}w^*$ — *(III, 8; 16)*.
> 4. Гіперградієнт валідаційної втрати: $\frac{d}{d\lambda}L_{\text{val}}(w^*(\lambda))=\nabla L_{\text{val}}^\top\frac{dw^*}{d\lambda}$ — правило ланцюга. Для великих моделей замість оберненої — спряжені градієнти або ряд Неймана (III, 8; 26).
>
> **Відповідь:** $-(X^\top X+\lambda I)^{-1}w^*(\lambda)$. Тест `test_problem3_ridge_hypergradient`.
>
> ![[an.03.08-deq-gradient.svg]]

## Перевірка

*Що варто пройти очима, щоб поставити `verified`. Галочки — прямо тут; зведення — [[_verify]].*

- [ ] Звірка зі сканом: [[#^verify-p296-contraction|сталі в доведенні теореми 25]], [[#^verify-p301-neumann|ряд Неймана]], [[#^verify-p307-branches|опечатка в (III, 8; 38₃)]], [[#^verify-p316-second|формули $r,s,t$]], [[#^verify-terms-implicit|терміни]].
- [ ] [[#^gap-incomplete|Неперервність $u^{-1}$ без повноти]] — наше доведення.
- [ ] [[#^gap-chord-newton|Зв'язок з методом Ньютона]] — наш коментар.
- [ ] Контрприклад $y+2y^2\sin(1/y)$ і «стрибаюча» $g$ у таблиці — наші.
- [ ] Задача 1 — арифметика $g''=-32/3$.

## Відкриті питання

- #q Теорема 30 обіцяє, що скінченновимірність $F$ можна замінити повнотою $E,F$ (теорема Банаха про відкрите відображення + доповнюваність ядра?). Чи доведе це Шварц далі, чи це лише зауваження?
- #q Теорема 119 гл. IV ($F(x,m)/x^2\in C^1$) — для гілок у подвійній точці потрібен $C^3$. Чи достатньо $C^2$ у теоремі 119, якщо вимагати лише неперервність $G$?
