---
tags: [moc, generated]
---

# Рисунки

*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*


| Рисунок | Вузол | Тип | Опис | Джерело |
|---|---|---|---|---|
| `an.01.01-de-morgan-venn` | an.01.01 | svg | Закони де Моргана на діаграмах Венна: «покрито хоча б одним кольором» = ∁(A∩B), «покрито обома» = ∁(A∪B). | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.01-grid-vs-random` | an.01.01 | svg | Сітка гіперпараметрів — добуток E×F; її проєкція на важливу вісь дає лише |E| різних значень. Випадковий пошук тих самих 9 точок дає 9 (Bergstra & Bengio, 2012). Праворуч — reshape як канонічна бієкція. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.01-indicator-masks` | an.01.01 | svg | Частини як маски {0,1}: перетин — добуток масок (transformer attention), а IoU у сегментації — |A∩B|/|A∪B|. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.01-powerset-cube` | an.01.01 | svg | 𝔓({a,b,c}) як куб: ребро = додати один елемент. Доповнення — центральна симетрія, що перевертає ⊂ у ⊃. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.01-shapley` | an.01.01 | svg | Значення Шеплі для ознаки 1 з n = 4: усереднення приростів по 2³ = 8 ребрах S → S∪{1} діаграми Гассе 𝔓({1,2,3,4}); кожен ярус важить 1/n. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.02-decision-regions` | an.01.02 | svg | Класифікатор f: ℝ² → {0,1,2}. Області рішень — прообрази f⁻¹({k}); вони утворюють розбиття, бо прообраз зберігає ∪, ∩, ∁. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.02-flow` | an.01.02 | svg | Нормалізаційний потік f = f₂ ∘ f₁ з двох коупінг-шарів (бієкцій): гауссіана → «банан». Колір точки зберігається — нічого не склеюється, тож шлях назад f⁻¹ = f₁⁻¹ ∘ f₂⁻¹ існує. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.01.02-flow-anim` | an.01.02 | gif | Той самий потік покроково: спершу вмикається f₁, потім f₂. Сітка деформується, але не рветься і не злипається. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.01.02-hashing` | an.01.02 | svg | Хеш-функція h: ключі → кошики — свідомо неін'єктивне відображення; кошик — прообраз h⁻¹({b}). Якщо ключів більше, ніж кошиків, колізія неминуча (принцип Діріхле), а за парадоксом днів народження — уже при n ≈ 1.18 √m. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.01.02-image-preimage` | an.01.02 | svg | Три місця, де образ і прообраз не «обертаються» один в одного, і чому. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.02-map-types` | an.01.02 | svg | Ін'єкції, сюр'єкції, бієкції: зверху — стрілки між скінченними множинами, знизу — функції ℝ → ℝ і «тест горизонтальною прямою»: скільки разів пряма y = c перетинає графік — стільки прообразів має c. | `src/mathkit/figures/analysis/an_01_set_theory.py` |
| `an.01.02-polar-pullback` | an.01.02 | svg | Заміна змінних u(r, θ) = (r cos θ, r sin θ). Температура T на площині і T∘u на прямокутнику (r, θ) — різні функції з однаковими значеннями у відповідних точках. Відрізок r = 0 цілком іде в початок координат: u не ін'єктивне. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.01.02-random-variable` | an.01.02 | svg | Випадкова величина X: Ω → ℝ, сума двох кубиків. Подія «X = 7» — це прообраз X⁻¹({7}) (діагональ); розподіл P_X(B) = P(X⁻¹(B)) — образ міри. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.01.02-relu-fold` | an.01.02 | svg | ReLU-мережі неін'єктивні: (а) прообраз відрізка під пилкою з ReLU — кілька відрізків; (б) (x, y) ↦ (|x|, |y|), де |x| = ReLU(x) + ReLU(−x), «складає» площину вчетверо: прообраз фігури — чотири її копії. | `src/mathkit/figures/analysis/an_01_set_theory_apps.py` |
| `an.02.12-cobweb` | an.02.12 | svg | Ітерації Пікара для cos на [0,1] і як справжня похибка лягає під оцінки a priori та a posteriori. | `src/mathkit/figures/analysis/an_02_topology.py` |
| `an.02.12-cobweb-anim` | an.02.12 | gif | Павутинка крок за кроком. | `src/mathkit/figures/analysis/an_02_topology.py` |
| `an.02.12-contraction-cloud` | an.02.12 | manim | Стиснення в ℝ²: хмара точок за кожну ітерацію стискається в k разів і стягується в x*. | `src/mathkit/figures/analysis/an_02_topology_manim.py` |
