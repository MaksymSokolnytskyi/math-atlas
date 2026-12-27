---
tags: [moc, generated]
---

# Каскад

*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*


Як одне будується на іншому. Стрілка $A \to B$: «$B$ спирається на $A$» — посилання на $A$ стоїть у формулюванні або доведенні $B$. Мітки й посилання — див. `src/mathkit/refs.py`.

```mermaid
flowchart TB
  subgraph an_01_01["an.01.01 Множини. Елементарні операції"]
    an_01_01_def_set["озн.: Множина, частина, множина всіх частин"]:::def
    an_01_01_ax_extensionality["аксіома: Об'ємність"]:::axiom
    an_01_01_ax_separation["аксіома: Виділення"]:::axiom
    an_01_01_ax_power_set["аксіома: Множина частин"]:::axiom
    an_01_01_thm_powerset_card["теорема: Кількість частин"]:::thm
    an_01_01_def_complement["озн.: Включення і доповнення"]:::def
    an_01_01_thm_complement_props["теорема: Дві властивості доповнення"]:::thm
    an_01_01_def_union_intersection["озн.: Об'єднання, перетин, сім'я"]:::def
    an_01_01_thm_de_morgan["теорема: Закони де Моргана"]:::thm
    an_01_01_def_cartesian_product["озн.: Декартів добуток"]:::def
  end
  subgraph an_01_02["an.01.02 Відображення. Функції"]
    an_01_02_def_map["озн.: Відображення, функція, оператор"]:::def
    an_01_02_def_injective["озн.: Ін'єкція, сюр'єкція, бієкція"]:::def
    an_01_02_def_image_preimage["озн.: Образ і прообраз"]:::def
    an_01_02_thm_image_ops["теорема: Властивості образу"]:::thm
    an_01_02_thm_image_cap_injective["теорема: Образ перетину: точна умова"]:::thm
    an_01_02_thm_preimage_ops["теорема: Прообраз зберігає все"]:::thm
    an_01_02_thm_image_preimage_exact["теорема: Образ прообразу: точні формули"]:::thm
    an_01_02_def_function_set["озн.: Множина відображень, сім'ї"]:::def
    an_01_02_def_composition["озн.: Композиція"]:::def
    an_01_02_thm_composition_props["теорема: Властивості композиції"]:::thm
    an_01_02_ax_choice["аксіома: Аксіома вибору"]:::axiom
    an_01_02_thm_one_sided_inverses["теорема: Односторонні обернені"]:::thm
    an_01_02_def_restriction["озн.: Звуження й продовження"]:::def
    an_01_02_def_change_of_variables["озн.: Заміна змінних і заміна функції"]:::def
  end
  subgraph an_01_03["an.01.03 Відношення еквівалентності. Фактормножина"]
    an_01_03_def_relation["озн.: Бінарне відношення"]:::def
    an_01_03_def_equivalence["озн.: Відношення еквівалентності"]:::def
    an_01_03_def_equivalence_class["озн.: Клас еквівалентності"]:::def
    an_01_03_thm_classes_disjoint["теорема: Класи або збігаються, або не перетинаються"]:::thm
    an_01_03_def_partition["озн.: Розбиття"]:::def
    an_01_03_thm_partition_equivalence["теорема: Еквівалентності ⟷ розбиття"]:::thm
    an_01_03_prop_kernel["твердж.: Ядро відображення"]:::prop
    an_01_03_def_quotient_set["озн.: Фактормножина і канонічна сюр'єкція"]:::def
    an_01_03_thm_quotient_universal["теорема: Універсальна властивість фактормножини"]:::thm
    an_01_03_thm_canonical_factorization["теорема: Канонічний розклад відображення"]:::thm
    an_01_03_prop_coset_equivalence["твердж.: Суміжні класи — класи еквівалентності"]:::prop
    an_01_03_def_normal_subgroup["озн.: Інваріантна підгрупа"]:::def
    an_01_03_thm_quotient_group["теорема: Фактогрупа"]:::thm
    an_01_03_def_quotient_space["озн.: Фактопростір"]:::def
    an_01_03_thm_complement_model["теорема: Доповнення — модель фактопростору"]:::thm
    an_01_03_thm_complement_exists["теорема: Існування доповнення"]:::thm
  end
  subgraph an_01_04["an.01.04 Відношення порядку"]
    an_01_04_def_order["озн.: Відношення порядку"]:::def
    an_01_04_def_total_order["озн.: Повний порядок"]:::def
    an_01_04_def_bounds["озн.: Мажоранта, мажорована частина"]:::def
    an_01_04_def_maximum["озн.: Максимум, мінімум"]:::def
    an_01_04_prop_max_unique["твердж.: Максимум єдиний"]:::prop
    an_01_04_def_supremum["озн.: Точна верхня грань"]:::def
    an_01_04_prop_sup_max["твердж.: sup єдиний; sup ∈ A ⟺ це максимум"]:::prop
    an_01_04_def_maximal["озн.: Максимальний елемент"]:::def
    an_01_04_thm_lub_real["теорема: Теорема 2"]:::thm
    an_01_04_prop_inf_from_sup["твердж.: inf як sup мінорант"]:::prop
    an_01_04_prop_powerset_lattice["твердж.: sup і inf у 𝔓"]:::prop
    an_01_04_prop_envelope["твердж.: Верхня обвідна"]:::prop
    an_01_04_prop_divisibility_lattice["твердж.: sup і inf у — НСК і НСД"]:::prop
    an_01_04_def_monotone["озн.: Зростаюче відображення"]:::def
    an_01_04_prop_mono_anti_const["твердж.: Зростає і спадає ⇒ стала"]:::prop
    an_01_04_def_interval["озн.: Інтервали й перерізи"]:::def
    an_01_04_def_extended_line["озн.: Пополнена пряма"]:::def
    an_01_04_prop_extended_complete["твердж.: У ℝ̄ кожна частина має sup і inf"]:::prop
    an_01_04_thm_preorder_quotient["теорема: Передпорядок — порядок на фактормножині"]:::thm
  end
  subgraph an_01_05["an.01.05 Потужності. Зліченні множини"]
    an_01_05_def_equipotent["озн.: Рівнопотужність"]:::def
    an_01_05_thm_bernstein["теорема: Теорема 3"]:::thm
    an_01_05_cor_trichotomy["наслідок: Наслідок"]:::cor
    an_01_05_def_cardinal["озн.: Кардинальне число"]:::def
    an_01_05_prop_surjection_card["твердж.: Сюр'єкція не збільшує потужність"]:::prop
    an_01_05_def_cardinal_ops["озн.: Арифметика потужностей"]:::def
    an_01_05_thm_cardinal_arith["теорема: Теорема 4"]:::thm
    an_01_05_thm_absorption["теорема: Теорема 5"]:::thm
    an_01_05_thm_cantor["теорема: Теорема 6"]:::thm
    an_01_05_prop_powerset_2_alpha["твердж.: Частини ↔ характеристичні функції"]:::prop
    an_01_05_def_countable["озн.: Зліченна множина"]:::def
    an_01_05_thm_aleph0_least["теорема: Теорема 7"]:::thm
    an_01_05_thm_n_times_n["теорема: ℕ × ℕ зліченна; теорема 8"]:::thm
    an_01_05_cor_countable_union["наслідок: Наслідок 1°"]:::cor
    an_01_05_cor_z_q_algebraic["наслідок: Наслідки 2°–4°"]:::cor
    an_01_05_thm_reals_uncountable["теорема: Теорема 9"]:::thm
    an_01_05_cor_transcendental["наслідок: Трансцендентні числа існують"]:::cor
    an_01_05_def_continuum["озн.: Континуум"]:::def
    an_01_05_thm_continuum_arith["теорема: Теорема 10"]:::thm
    an_01_05_cor_continuum_examples["наслідок: Наслідки 1°–5°"]:::cor
  end
  subgraph an_01_06["an.01.06 Деякі основні поняття логіки"]
    an_01_06_def_implication["озн.: Імплікація, обернена теорема, еквівалентність"]:::def
    an_01_06_thm_contrapositive["теорема: Теорема 11"]:::thm
    an_01_06_def_or_and["озн.: Зв'язки «або» і «і»"]:::def
    an_01_06_prop_logic_sets["твердж.: Словник «логіка ↔ множини»"]:::prop
    an_01_06_def_quantifiers["озн.: Квантори"]:::def
    an_01_06_def_continuity_real["озн.: Неперервність дійсної функції"]:::def
    an_01_06_thm_negation["теорема: Теорема 12"]:::thm
    an_01_06_def_uniform_continuity["озн.: Рівномірна неперервність"]:::def
    an_01_06_prop_quantifier_order["твердж.: prop-quantifier-order"]:::prop
    an_01_06_prop_skolem["твердж.: Сколемізація"]:::prop
    an_01_06_prop_strong_constant["твердж.: означає, що стала"]:::prop
    an_01_06_prop_explosion["твердж.: З суперечності випливає все"]:::prop
  end
  subgraph an_02_01["an.02.01 Метричні простори. Елементарні приклади"]
    an_02_01_def_metric["озн.: Метричний простір"]:::def
    an_02_01_prop_triangle_consequences["твердж.: Наслідки нерівності трикутника"]:::prop
    an_02_01_prop_metric_examples["твердж.: Приклади метрик"]:::prop
    an_02_01_def_balls["озн.: Сфера, відкрита й замкнена куля"]:::def
    an_02_01_def_bounded["озн.: Обмежена множина"]:::def
    an_02_01_def_norm["озн.: Норма"]:::def
    an_02_01_prop_norm_consequences["твердж.: Наслідки аксіом норми"]:::prop
    an_02_01_thm_norm_metric["теорема: Норма задає метрику, і лише такі метрики походять з норм"]:::thm
    an_02_01_def_convex["озн.: Відрізок і опукла множина"]:::def
    an_02_01_prop_balls_convex["твердж.: Кулі норми опуклі"]:::prop
    an_02_01_thm_cauchy_schwarz["теорема: Нерівність Коші — Буняковського — Шварца"]:::thm
    an_02_01_prop_standard_norms["твердж.: Три норми на і"]:::prop
  end
  subgraph an_02_02["an.02.02 Відкриті й замкнені множини. Околи, внутрішність, межа, замикання, щільність"]
    an_02_02_def_open["озн.: Відкрита частина"]:::def
    an_02_02_prop_balls_open["твердж.: Відкриті кулі відкриті, замкнені — замкнені"]:::prop
    an_02_02_thm_open_axioms["теорема: Властивості відкритих частин"]:::thm
    an_02_02_def_closed["озн.: Замкнена частина"]:::def
    an_02_02_thm_closed_axioms["теорема: Властивості замкнених частин"]:::thm
    an_02_02_def_neighbourhood["озн.: Окіл"]:::def
    an_02_02_thm_nbhd_axioms["теорема: Властивості околів"]:::thm
    an_02_02_thm_open_iff_nbhd["теорема: Теорема 1"]:::thm
    an_02_02_def_interior["озн.: Внутрішність"]:::def
    an_02_02_thm_interior["теорема: Теорема 2"]:::thm
    an_02_02_def_exterior_boundary["озн.: Зовнішність і межа"]:::def
    an_02_02_thm_boundary["теорема: Теорема 3"]:::thm
    an_02_02_def_closure["озн.: Замикання, точка дотику"]:::def
    an_02_02_thm_closure["теорема: Теорема 4"]:::thm
    an_02_02_prop_open_closed_criteria["твердж.: Критерії відкритості й замкненості"]:::prop
    an_02_02_def_dense_separable["озн.: Щільна множина, сепарабельний простір"]:::def
    an_02_02_def_subspace["озн.: Метричний підпростір"]:::def
    an_02_02_thm_subspace["теорема: Теорема 5"]:::thm
    an_02_02_thm_open_in_open["теорема: Теорема 6"]:::thm
  end
  subgraph an_02_03["an.02.03 Неперервні функції. Гомеоморфізми"]
    an_02_03_def_continuity["озн.: Неперервність у точці"]:::def
    an_02_03_thm_continuity_open["теорема: Теорема 7"]:::thm
    an_02_03_thm_continuity_closed["теорема: Теорема 8"]:::thm
    an_02_03_thm_norm_continuous["теорема: Теорема 9"]:::thm
    an_02_03_thm_composition["теорема: Теорема 10"]:::thm
    an_02_03_def_homeomorphism["озн.: Гомеоморфізм"]:::def
    an_02_03_thm_homeomorphism["теорема: Теорема 11"]:::thm
  end
  subgraph an_02_04["an.02.04 Метричні й топологічні простори"]
    an_02_04_def_equivalent["озн.: Еквівалентні метрики й норми"]:::def
    an_02_04_thm_norm_equivalence["теорема: Теорема 12"]:::thm
    an_02_04_prop_bounded_metric["твердж.: Обмежена еквівалентна метрика"]:::prop
    an_02_04_cor_three_norms["наслідок: Наслідок"]:::cor
    an_02_04_thm_finite_dim["теорема: Теорема 13"]:::thm
    an_02_04_def_topological_space["озн.: Топологічний простір"]:::def
    an_02_04_def_metrizable["озн.: Метризовний простір"]:::def
    an_02_04_def_regular["озн.: Регулярний простір"]:::def
    an_02_04_prop_closed_nbhds_intersection["твердж.: Перетин замкнених околів точки — сама точка"]:::prop
    an_02_04_def_induced["озн.: Індукована топологія"]:::def
    an_02_04_def_extended_line["озн.: Топологія"]:::def
  end
  subgraph an_02_05["an.02.05 Послідовності. Границі. Збіжність"]
    an_02_05_def_convergence["озн.: Збіжна послідовність"]:::def
    an_02_05_def_double["озн.: Подвійні послідовності"]:::def
    an_02_05_def_real_limits["озн.: Границі функцій дійсної змінної"]:::def
    an_02_05_def_limit_along["озн.: Границя вздовж множини"]:::def
    an_02_05_prop_continuity_limit["твердж.: Неперервність як границя"]:::prop
    an_02_05_thm_limit_unique["теорема: Теорема 14"]:::thm
    an_02_05_thm_closure_sequences["теорема: Теорема 15"]:::thm
    an_02_05_cor_sequentially_closed["наслідок: Наслідок"]:::cor
    an_02_05_thm_sequential_continuity["теорема: Теорема 16"]:::thm
  end
  subgraph an_02_06["an.02.06 Топологічний добуток"]
    an_02_06_def_product_topology["озн.: Топологія добутку"]:::def
    an_02_06_prop_projections["твердж.: Проєкції неперервні"]:::prop
    an_02_06_thm_product_convergence["теорема: Теорема 17"]:::thm
    an_02_06_prop_maps_into_product["твердж.: Відображення в добуток"]:::prop
    an_02_06_thm_distance_continuous["теорема: Теорема 17₂"]:::thm
    an_02_06_def_tvs["озн.: Топологічна група, топологічний векторний простір"]:::def
    an_02_06_thm_normed_tvs["теорема: Нормований простір — топологічний векторний"]:::thm
    an_02_06_def_separate["озн.: Роздільна неперервність"]:::def
  end
  subgraph an_02_07["an.02.07 Компактні простори. Елементарні властивості"]
    an_02_07_def_compact["озн.: Компактний простір"]:::def
    an_02_07_prop_finite_union["твердж.: Скінченне об'єднання компактів"]:::prop
    an_02_07_prop_compact_bounded["твердж.: Компакт обмежений"]:::prop
    an_02_07_thm_heine_borel["теорема: Теорема 18"]:::thm
    an_02_07_thm_extended_compact["теорема: Теорема 19"]:::thm
    an_02_07_thm_closed_form["теорема: Теорема 20"]:::thm
    an_02_07_cor_nested["наслідок: Наслідки 1 і 2"]:::cor
    an_02_07_thm_compact_closed["теорема: Теорема 21"]:::thm
    an_02_07_thm_closed_in_compact["теорема: Теорема 22"]:::thm
    an_02_07_thm_compact_regular["теорема: Теорема 22₂"]:::thm
    an_02_07_thm_finite_dim_compact["теорема: Теорема 23"]:::thm
    an_02_07_def_locally_compact["озн.: Локально компактний простір"]:::def
    an_02_07_def_cluster["озн.: Точка згущення послідовності"]:::def
    an_02_07_thm_subsequence["теорема: Теорема 24"]:::thm
    an_02_07_thm_bolzano_weierstrass["теорема: Теорема 25"]:::thm
    an_02_07_lem_lebesgue["лема: Лема 1"]:::lemma
    an_02_07_lem_eps_net["лема: Лема 2"]:::lemma
    an_02_07_thm_product_compact["теорема: Теорема 26"]:::thm
    an_02_07_thm_unique_cluster["теорема: Теорема 27"]:::thm
    an_02_07_def_limsup["озн.: Верхня й нижня границі"]:::def
  end
  subgraph an_02_08["an.02.08 Неперервні функції на компактах"]
    an_02_08_thm_image_compact["теорема: Теорема 28"]:::thm
    an_02_08_cor_homeo["наслідок: Неперервна бієкція компакта"]:::cor
    an_02_08_thm_extreme_value["теорема: Теорема 29"]:::thm
    an_02_08_cor_bounded["наслідок: Наслідки 1 і 2"]:::cor
    an_02_08_prop_distance_lipschitz["твердж.: Відстань до множини 1-ліпшицева"]:::prop
    an_02_08_prop_nearest_point["твердж.: Найближча точка"]:::prop
    an_02_08_prop_set_distance["твердж.: Відстань між множинами"]:::prop
    an_02_08_thm_dalembert["теорема: Теорема 30"]:::thm
    an_02_08_def_semicontinuous["озн.: Напівнеперервна функція"]:::def
    an_02_08_thm_usc_max["теорема: Теорема 30₂"]:::thm
    an_02_08_def_uniform_continuity["озн.: Рівномірна неперервність"]:::def
    an_02_08_def_holder["озн.: Умова Гельдера / Ліпшиця"]:::def
    an_02_08_thm_heine_cantor["теорема: Теорема 31"]:::thm
  end
  subgraph an_02_09["an.02.09 Зв'язні простори"]
    an_02_09_def_connected["озн.: Зв'язний простір"]:::def
    an_02_09_thm_intervals["теорема: Теорема 32"]:::thm
    an_02_09_cor_rationals["наслідок: не зв'язна"]:::cor
    an_02_09_thm_image_connected["теорема: Теорема 33"]:::thm
    an_02_09_cor_ivp["наслідок: Властивість проміжних значень"]:::cor
    an_02_09_thm_ivp_converse["теорема: Теорема 34"]:::thm
    an_02_09_def_path["озн.: Шлях"]:::def
    an_02_09_def_path_connected["озн.: Лінійно зв'язний простір"]:::def
    an_02_09_thm_path_connected["теорема: Теорема 35"]:::thm
    an_02_09_thm_customs["теорема: Теорема 36"]:::thm
  end
  subgraph an_02_10["an.02.10 Доповнення: загальна топологія зв'язних просторів"]
    an_02_10_thm_union["теорема: Теорема 36₂"]:::thm
    an_02_10_thm_closure["теорема: Теорема 36₃"]:::thm
    an_02_10_def_linked["озн.: Зв'язані точки"]:::def
    an_02_10_thm_linked_equivalence["теорема: Теорема 36₄"]:::thm
    an_02_10_def_component["озн.: Компонента зв'язності"]:::def
    an_02_10_thm_component["теорема: Теорема 36₅"]:::thm
    an_02_10_def_locally_connected["озн.: Локально зв'язний простір"]:::def
    an_02_10_thm_components_open["теорема: Теорема 36₆"]:::thm
    an_02_10_def_locally_path_connected["озн.: Локально лінійно зв'язний простір"]:::def
    an_02_10_thm_locally_path["теорема: Теорема 36₇"]:::thm
    an_02_10_prop_polygonal["твердж.: Зв'язна відкрита множина нормованого простору"]:::prop
    an_02_10_thm_not_homeomorphic["теорема: thm-not-homeomorphic"]:::thm
    an_02_10_thm_monotone_inverse["теорема: Теорема 37"]:::thm
    an_02_10_prop_injective_monotone["твердж.: Неперервна ін'єкція монотонна"]:::prop
    an_02_10_thm_ext_metrizable["теорема: Теорема 38"]:::thm
  end
  subgraph an_02_11["an.02.11 Повні метричні простори"]
    an_02_11_def_cauchy["озн.: Послідовність Коші"]:::def
    an_02_11_thm_cauchy_bounded["теорема: Теорема 39"]:::thm
    an_02_11_thm_cauchy_cluster["теорема: Теорема 40"]:::thm
    an_02_11_def_complete["озн.: Повний метричний простір"]:::def
    an_02_11_thm_balls_compact_complete["теорема: Теорема 41"]:::thm
    an_02_11_thm_complete_closed["теорема: Теорема 42"]:::thm
    an_02_11_cor_dense_incomplete["наслідок: Наслідки теореми 42"]:::cor
    an_02_11_thm_closed_complete["теорема: Теорема 43"]:::thm
    an_02_11_thm_product_complete["теорема: Теорема 44"]:::thm
    an_02_11_thm_extension["теорема: Теорема 45"]:::thm
    an_02_11_thm_riesz["теорема: Теорема 45₂"]:::thm
  end
  subgraph an_02_12["an.02.12 Теорема про нерухому точку"]
    an_02_12_def_contraction["озн.: Стиск, нерухома точка"]:::def
    an_02_12_thm_banach["теорема: Теорема 46"]:::thm
    an_02_12_thm_iterate["теорема: Зауваження 2°"]:::thm
    an_02_12_thm_parameter["теорема: Теорема 46₂"]:::thm
  end
  subgraph an_02_13["an.02.13 Нормовані векторні простори і банахові простори"]
    an_02_13_prop_findim_continuous["твердж.: Скінченновимірний випадок"]:::prop
    an_02_13_thm_bounded["теорема: Теорема 47"]:::thm
    an_02_13_prop_kernel_closed["твердж.: Ядро замкнене, образ — не обов'язково"]:::prop
    an_02_13_def_operator_norm["озн.: Норма оператора"]:::def
    an_02_13_thm_operator_space["теорема: Теорема 48"]:::thm
    an_02_13_thm_extension_linear["теорема: Теорема 49"]:::thm
    an_02_13_cor_identify["наслідок: Наслідок"]:::cor
    an_02_13_def_banach["озн.: Банахів простір"]:::def
    an_02_13_thm_L_complete["теорема: Теорема 50"]:::thm
    an_02_13_prop_product_norms["твердж.: Норми на добутку"]:::prop
    an_02_13_thm_product_linear["теорема: Теорема 51"]:::thm
    an_02_13_def_bilinear["озн.: Білінійне відображення"]:::def
    an_02_13_thm_bilinear_bounded["теорема: Теорема 52"]:::thm
    an_02_13_def_bilinear_norm["озн.: Норма білінійного відображення"]:::def
    an_02_13_thm_bilinear_space["теорема: Теорема 53"]:::thm
    an_02_13_thm_currying["теорема: Ізоморфізм"]:::thm
    an_02_13_thm_evaluation["теорема: Теорема 54"]:::thm
    an_02_13_def_multilinear["озн.: Багатолінійне відображення"]:::def
    an_02_13_thm_multilinear_currying["теорема: Теорема 54₂"]:::thm
    an_02_13_def_normed_algebra["озн.: Алгебра, нормована алгебра"]:::def
  end
  subgraph an_02_14["an.02.14 Ряди в нормованих просторах"]
    an_02_14_thm_absolute["теорема: Теорема 55"]:::thm
    an_02_14_thm_completeness_series["теорема: Теорема 56"]:::thm
    an_02_14_thm_rearrangement["теорема: Теорема 57"]:::thm
    an_02_14_def_unconditional["озн.: Безумовна збіжність"]:::def
    an_02_14_thm_net["теорема: Теорема 58"]:::thm
    an_02_14_thm_blocks["теорема: Теорема 59"]:::thm
    an_02_14_thm_linear_series["теорема: Теорема 60"]:::thm
    an_02_14_thm_bilinear_series["теорема: Теорема 61"]:::thm
    an_02_14_thm_neumann["теорема: Теорема 62"]:::thm
    an_02_14_cor_open_units["наслідок: Зауваження 1, 2"]:::cor
    an_02_14_thm_abel["теорема: Теорема 63"]:::thm
  end
  subgraph an_02_15["an.02.15 Найуживаніші функціональні простори. Поточкова і рівномірна збіжність"]
    an_02_15_prop_sup_metric["твердж.: Sup-метрика"]:::prop
    an_02_15_thm_bounded_complete["теорема: Теорема 64"]:::thm
    an_02_15_def_pointwise["озн.: Поточкова збіжність"]:::def
    an_02_15_def_uniform["озн.: Рівномірна збіжність"]:::def
    an_02_15_def_locally_uniform["озн.: Локально рівномірна збіжність"]:::def
    an_02_15_prop_locally_uniform_compact["твердж.: Локально рівномірна = рівномірна на компактах"]:::prop
    an_02_15_prop_L_closed["твердж.: замкнений у"]:::prop
    an_02_15_thm_continuity_limit["теорема: Теорема 65"]:::thm
    an_02_15_cor_bc_banach["наслідок: Наслідки 1–3"]:::cor
    an_02_15_thm_limit_interchange["теорема: Теорема 66"]:::thm
    an_02_15_thm_m_test["теорема: Ознака Вейєрштрасса"]:::thm
    an_02_15_thm_abel_power["теорема: Теорема 67"]:::thm
  end
  subgraph an_02_16["an.02.16 Нескінченні добутки чисел і функцій"]
    an_02_16_def_product["озн.: Збіжний добуток"]:::def
    an_02_16_thm_general_term["теорема: Теорема 68"]:::thm
    an_02_16_prop_cauchy_product["твердж.: Критерій Коші"]:::prop
    an_02_16_thm_log_series["теорема: Теорема 69"]:::thm
    an_02_16_thm_absolute_product["теорема: Теорема 70"]:::thm
    an_02_16_prop_locally_uniform_product["твердж.: Локально рівномірна збіжність добутку"]:::prop
    an_02_16_thm_euler["теорема: Теорема 71"]:::thm
    an_02_16_cor_zeta_nonzero["наслідок: Наслідок"]:::cor
    an_02_16_thm_euler_divergence["теорема: Теорема 72"]:::thm
    an_02_16_cor_primes["наслідок: Наслідок"]:::cor
  end
  subgraph an_03_01["an.03.01 Афінні простори"]
    an_03_01_def_affine["озн.: Афінний простір"]:::def
    an_03_01_def_affine_subspace["озн.: Афінний многовид"]:::def
    an_03_01_def_affine_map["озн.: Афінне відображення"]:::def
    an_03_01_thm_affine_normed["теорема: Теорема 1"]:::thm
    an_03_01_thm_hyperplane["теорема: Теорема 2"]:::thm
    an_03_01_def_convex["озн.: Опукла множина"]:::def
    an_03_01_def_barycenter["озн.: Барицентр"]:::def
    an_03_01_prop_convex_barycenter["твердж.: Опуклість через барицентри"]:::prop
    an_03_01_def_euclidean["озн.: Евклідів скалярний добуток"]:::def
    an_03_01_thm_cauchy_schwarz["теорема: Теорема 2₂"]:::thm
    an_03_01_def_hermitian["озн.: Напівлінійність, півторалінійність, ермітів добуток"]:::def
    an_03_01_thm_hermitian_cs["теорема: Теорема 2₃"]:::thm
    an_03_01_thm_riesz["теорема: Теорема 2₄"]:::thm
    an_03_01_thm_onb["теорема: Теорема 2₅"]:::thm
    an_03_01_def_pseudo["озн.: Узагальнений евклідів простір"]:::def
    an_03_01_thm_inertia["теорема: Теорема 2₆"]:::thm
  end
  subgraph an_03_02["an.03.02 Дійсні функції дійсної змінної. Однобічна неперервність"]
    an_03_02_def_one_sided["озн.: Неперервність справа й зліва"]:::def
    an_03_02_def_first_kind["озн.: Розрив першого роду, коливання, стрибок"]:::def
    an_03_02_thm_regulated["теорема: Теорема 3"]:::thm
    an_03_02_def_regulated["озн.: Правильна функція"]:::def
    an_03_02_def_derivative["озн.: Похідна, однобічні похідні"]:::def
    an_03_02_def_piecewise["озн.: Кусково"]:::def
    an_03_02_thm_rolle["теорема: Теорема 4"]:::thm
    an_03_02_thm_mean_value["теорема: Теорема 5"]:::thm
    an_03_02_thm_taylor["теорема: Теорема 6"]:::thm
    an_03_02_thm_monotone["теорема: Теорема 7"]:::thm
    an_03_02_thm_darboux["теорема: Властивість Дарбу"]:::thm
    an_03_02_def_convex_function["озн.: Опукла функція"]:::def
    an_03_02_thm_convex["теорема: Теорема 7₂"]:::thm
  end
  subgraph an_03_03["an.03.03 Похідна відображення афінних просторів"]
    an_03_03_def_derivative_vector["озн.: Похідний вектор"]:::def
    an_03_03_def_directional["озн.: Похідна вздовж вектора"]:::def
    an_03_03_def_jacobian["озн.: Частинні похідні, матриця Якобі, якобіан"]:::def
    an_03_03_def_total["озн.: Повна похідна, похідне відображення"]:::def
    an_03_03_thm_total["теорема: Теорема 8"]:::thm
    an_03_03_def_differential["озн.: Диференціал"]:::def
    an_03_03_def_contingent["озн.: Дотичний вектор, контингенція"]:::def
    an_03_03_thm_contingent["теорема: Теорема 8A"]:::thm
    an_03_03_def_gradient["озн.: Градієнт"]:::def
    an_03_03_thm_affine_deriv["теорема: Теорема 8₂"]:::thm
    an_03_03_thm_linearity["теорема: Теорема 8₃"]:::thm
    an_03_03_thm_product_target["теорема: Теорема 8₄"]:::thm
    an_03_03_thm_partial_maps["теорема: Теорема 9"]:::thm
    an_03_03_thm_bilinear["теорема: Теорема 9₂"]:::thm
    an_03_03_def_c1["озн.: Диференційовна, неперервно диференційовна"]:::def
    an_03_03_thm_c1["теорема: Теорема 10"]:::thm
    an_03_03_def_c1_space["озн.: Простори"]:::def
    an_03_03_thm_diff_continuous["теорема: Теорема 10₂"]:::thm
  end
  subgraph an_03_04["an.03.04 Теорема про складену функцію"]
    an_03_04_thm_chain["теорема: Теорема 11"]:::thm
    an_03_04_cor_linear["теорема: Наслідок 1"]:::thm
    an_03_04_cor_jacobian["теорема: Наслідок 2"]:::thm
    an_03_04_cor_jacobian_det["теорема: Наслідок 3"]:::thm
    an_03_04_cor_inverse["теорема: Наслідок 4"]:::thm
    an_03_04_cor_c1["теорема: Наслідок 5"]:::thm
    an_03_04_thm_bilinear_comp["теорема: Теорема 12"]:::thm
    an_03_04_prop_power["теорема: Степінь в алгебрі операторів"]:::thm
    an_03_04_thm_polar_laplacian["теорема: Лапласіан у полярних координатах"]:::thm
    an_03_04_thm_radial_laplacian["теорема: Лапласіан радіальної функції в"]:::thm
  end
  subgraph an_03_05["an.03.05 Формула скінченних приростів"]
    an_03_05_thm_mvt_real["теорема: Теорема 13A"]:::thm
    an_03_05_thm_mvt["теорема: Теорема 13"]:::thm
    an_03_05_lemma_curve["теорема: Лема"]:::thm
    an_03_05_cor_linear["теорема: Наслідок 1"]:::thm
    an_03_05_cor_lipschitz["теорема: Наслідок 2"]:::thm
    an_03_05_cor_uniform["теорема: Наслідок 3"]:::thm
    an_03_05_thm_limit_derivative["теорема: Теорема 14"]:::thm
    an_03_05_thm_c1_partials["теорема: Теорема 15"]:::thm
    an_03_05_cor_c1_coordinates["теорема: Наслідки 1–2 теореми 15"]:::thm
  end
  subgraph an_03_06["an.03.06 Похідні вищих порядків"]
    an_03_06_def_second["озн.: Друга похідна"]:::def
    an_03_06_thm_schwarz["теорема: Теорема 16"]:::thm
    an_03_06_thm_schwarz_m["теорема: Теорема 16₂"]:::thm
    an_03_06_def_multiindex["озн.: Мультиіндекси"]:::def
    an_03_06_def_cm["озн.: Клас"]:::def
    an_03_06_thm_cm_partials["теорема: Теорема 17"]:::thm
    an_03_06_thm_diff_contraction["теорема: Теорема 17₂"]:::thm
    an_03_06_thm_leibniz["теорема: Теорема 18"]:::thm
    an_03_06_thm_comp_cm["теорема: Теорема 19"]:::thm
  end
  subgraph an_03_07["an.03.07 Формула Тейлора. Максимум і мінімум"]
    an_03_07_thm_taylor_lagrange["теорема: Теорема 20A"]:::thm
    an_03_07_thm_taylor_bound["теорема: Теорема 20"]:::thm
    an_03_07_thm_taylor_peano["теорема: Теорема 21"]:::thm
    an_03_07_thm_taylor_unique["теорема: Теорема 21₂"]:::thm
    an_03_07_lemma_polarization["теорема: Лема"]:::thm
    an_03_07_thm_faa_di_bruno["теорема: Теорема 21₃"]:::thm
    an_03_07_thm_taylor_multi["теорема: Теорема 21₄"]:::thm
    an_03_07_thm_polynomial["теорема: Теорема 22"]:::thm
    an_03_07_def_extremum["озн.: Відносний максимум, екстремум, стаціонарна точка"]:::def
    an_03_07_thm_fermat["теорема: Теорема 23"]:::thm
    an_03_07_thm_extremum_test["теорема: Теорема 24"]:::thm
  end
  subgraph an_03_08["an.03.08 Теорема про неявну функцію"]
    an_03_08_def_implicit["озн.: Неявна функція"]:::def
    an_03_08_thm_existence["теорема: Теорема 25"]:::thm
    an_03_08_thm_diff["теорема: Теорема 26"]:::thm
    an_03_08_def_differential_rule["озн.: Правило диференціалів"]:::def
    an_03_08_thm_inverse_op["теорема: Теорема 27"]:::thm
    an_03_08_cor_inverse_family["теорема: Наслідок теореми 27"]:::thm
    an_03_08_thm_implicit["теорема: Теорема 28"]:::thm
    an_03_08_thm_branches["теорема: Гілки в подвійній точці"]:::thm
    an_03_08_thm_inverse_function["теорема: Теорема 29"]:::thm
    an_03_08_def_open_map["озн.: Відкрите відображення, локальний гомеоморфізм"]:::def
    an_03_08_thm_open_maps["теорема: Твердження A–D"]:::thm
    an_03_08_thm_surjective["теорема: Теорема 30"]:::thm
    an_03_08_thm_implicit_cm["теорема: Теорема 31"]:::thm
    an_03_08_def_diffeo["озн.: Дифеоморфізм"]:::def
  end
  subgraph an_03_09["an.03.09 Диференційовні многовиди"]
    an_03_09_def_manifold["озн.: Многовид класу"]:::def
    an_03_09_def_param["озн.: Параметричне представлення"]:::def
    an_03_09_thm_param["теорема: Теорема 32"]:::thm
    an_03_09_cor_coordinates["теорема: Наслідки 1, 2 теореми 32"]:::thm
    an_03_09_cor_straighten["теорема: Наслідок 2₂"]:::thm
    an_03_09_def_chart["озн.: Карта, атлас"]:::def
    an_03_09_thm_left_inverse["теорема: Теорема 33"]:::thm
    an_03_09_cor_transition["теорема: Наслідки 1, 2 теореми 33"]:::thm
    an_03_09_thm_implicit_eqs["теорема: Теорема 33₂"]:::thm
    an_03_09_cor_hypersurface["теорема: Наслідок 1 теореми 33₂"]:::thm
    an_03_09_def_abstract["озн.: Абстрактний многовид"]:::def
    an_03_09_def_ck_map["озн.: Відображення класу між многовидами"]:::def
    an_03_09_thm_ck_local["теорема: Теорема 33₃"]:::thm
    an_03_09_thm_tangent["теорема: Теорема 33₄"]:::thm
    an_03_09_cor_tangent["теорема: Наслідки теореми 33₄"]:::thm
    an_03_09_thm_constant_rank["теорема: Теорема 33₅"]:::thm
    an_03_09_prop_rank_lsc["теорема: Напівнеперервність рангу"]:::thm
    an_03_09_def_dependent["озн.: Незалежні й залежні функції"]:::def
    an_03_09_def_parametric_manifold["озн.: Параметричний многовид"]:::def
  end
  subgraph an_03_10["an.03.10 Умовні екстремуми"]
    an_03_10_thm_lagrange["теорема: Теорема 34"]:::thm
    an_03_10_rem_coordinate_free["теорема: Зауваження: безкоординатна форма"]:::thm
    an_03_10_prop_normals["твердж.: Нормалі з точки"]:::prop
    an_03_10_def_p_norm["озн.: Норма порядку, середнє порядку"]:::def
    an_03_10_thm_minkowski["теорема: Теорема 35"]:::thm
    an_03_10_thm_holder["теорема: Теорема 36"]:::thm
    an_03_10_cor_conjugate["теорема: Наслідки 1, 1₂"]:::thm
    an_03_10_cor_power_means["теорема: Наслідки 2, 2₂"]:::thm
  end
  subgraph an_03_11["an.03.11 Варіаційне числення"]
    an_03_11_def_functional["озн.: Функціонал"]:::def
    an_03_11_thm_omega_open["теорема: Теорема 37"]:::thm
    an_03_11_thm_first_variation["теорема: Теорема 38"]:::thm
    an_03_11_thm_by_parts["теорема: Теорема 39"]:::thm
    an_03_11_thm_euler["теорема: Теорема 40"]:::thm
    an_03_11_lem_haar["теорема: Лема Хаара"]:::thm
    an_03_11_cor_subinterval["теорема: Наслідок"]:::thm
    an_03_11_thm_first_integrals["теорема: Перші інтеграли"]:::thm
    an_03_11_def_geodesic["озн.: Геодезична"]:::def
    an_03_11_thm_clairaut["теорема: Теорема Клеро"]:::thm
    an_03_11_thm_isoperimetric["теорема: Теорема 41"]:::thm
    an_03_11_thm_superposition["теорема: Теорема 42"]:::thm
    an_03_11_thm_geodesic_eq["теорема: Рівняння геодезичних"]:::thm
    an_03_11_thm_variable_ends["теорема: Теорема 43 і наслідок 1"]:::thm
    an_03_11_thm_evaluation["теорема: Теорема 44"]:::thm
    an_03_11_cor_transversality["теорема: Наслідок 2"]:::thm
    an_03_11_thm_length_variation["теорема: Варіація довжини геодезичної"]:::thm
    an_03_11_thm_hamilton["теорема: Теорема 45"]:::thm
    an_03_11_thm_multiple["теорема: Теорема 46"]:::thm
  end
  subgraph an_04_01["an.04.01 Інтеграл Рімана на прямій"]
    an_04_01_def_step["озн.: Ступінчаста функція"]:::def
    an_04_01_def_step_integral["озн.: Інтеграл ступінчастої функції"]:::def
    an_04_01_thm_step["теорема: Теорема 1"]:::thm
    an_04_01_def_upper["озн.: Верхній інтеграл Рімана"]:::def
    an_04_01_thm_upper["теорема: Теорема 2"]:::thm
    an_04_01_def_integrable["озн.: Інтегровність за Ріманом"]:::def
    an_04_01_thm_integral["теорема: Теорема 3"]:::thm
    an_04_01_thm_linear["теорема: Теорема 4"]:::thm
    an_04_01_thm_norm["теорема: Теорема 5"]:::thm
    an_04_01_thm_linear_map["теорема: Теорема 6"]:::thm
    an_04_01_thm_bilinear["теорема: Теорема 7"]:::thm
    an_04_01_thm_regulated["теорема: Теорема 8"]:::thm
    an_04_01_thm_finite_discontinuities["теорема: Теорема 9"]:::thm
    an_04_01_thm_sums["теорема: Теорема 10"]:::thm
    an_04_01_def_mean["озн.: Середнє значення"]:::def
  end
  subgraph an_04_02["an.04.02 Міри Радона на локально компактному просторі"]
    an_04_02_def_radon_compact["озн.: Міра Радона на компакті"]:::def
    an_04_02_thm_atomic["теорема: Атомарна міра і її норма"]:::thm
    an_04_02_thm_norm_sum["теорема: Норма суми атомарної і розсіяної мір"]:::thm
    an_04_02_def_ck["озн.: Простори і"]:::def
    an_04_02_def_radon["озн.: Міра Радона на локально компактному просторі"]:::def
    an_04_02_def_vector_measure["озн.: Векторна міра"]:::def
    an_04_02_thm_partition["теорема: Теорема 11"]:::thm
    an_04_02_lemma_bump["теорема: Лема 1"]:::thm
    an_04_02_lemma_compact_sum["теорема: Лема 2"]:::thm
    an_04_02_lemma_exhaustion["теорема: Лема 3"]:::thm
    an_04_02_cor_urysohn["теорема: Наслідки 1, 2"]:::thm
    an_04_02_cor_separation["теорема: Наслідки 3, 6, 7"]:::thm
    an_04_02_cor_gluing["теорема: Наслідки 4, 5"]:::thm
    an_04_02_def_decomposable["озн.: Розкладна функція"]:::def
    an_04_02_cor_decomposable["теорема: Наслідок 8"]:::thm
    an_04_02_thm_tietze["теорема: Теорема 12"]:::thm
    an_04_02_def_zero_on_open["озн.: Міра, нульова на відкритій множині"]:::def
    an_04_02_thm_local_zero["теорема: Теорема 13"]:::thm
    an_04_02_def_support["озн.: Носій міри"]:::def
    an_04_02_thm_support_values["теорема: Теорема 13₂"]:::thm
    an_04_02_cor_finite_support["теорема: Наслідок: міри зі скінченним носієм"]:::thm
    an_04_02_thm_support_local["теорема: Теорема 14"]:::thm
    an_04_02_thm_summary["теорема: Теорема 15"]:::thm
    an_04_02_thm_extension["теорема: Теорема 16"]:::thm
    an_04_02_thm_gluing_measures["теорема: Теорема 17"]:::thm
    an_04_02_def_real_measure["озн.: Дійсна міра; спряжена міра"]:::def
    an_04_02_thm_real_parts["теорема: Дійсні міри й розклад"]:::thm
    an_04_02_def_positive["озн.: Додатна міра; порядок"]:::def
    an_04_02_thm_positive_estimates["теорема: Оцінки для додатних мір"]:::thm
    an_04_02_def_lattice["озн.: Решітка; повна решітка"]:::def
    an_04_02_thm_lattice_calculus["теорема: Решітка в упорядкованому векторному просторі"]:::thm
    an_04_02_thm_lattice_measures["теорема: Теорема 18"]:::thm
    an_04_02_def_majorant["озн.: Абсолютна мажоранта"]:::def
    an_04_02_thm_majorant["теорема: Існування найменшої абсолютної мажоранти"]:::thm
  end
  subgraph an_04_03["an.04.03 Продовження додатної міри. Теорія Лебега"]
    an_04_03_def_measure_space["озн.: Простір з мірою"]:::def
    an_04_03_def_outer_open["озн.: Зовнішня міра відкритої множини"]:::def
    an_04_03_thm_open_props["теорема: Властивості 1°, 2°"]:::thm
    an_04_03_def_inner_compact["озн.: Внутрішня міра компакта"]:::def
    an_04_03_def_outer_inner["озн.: Зовнішня і внутрішня міри"]:::def
    an_04_03_thm_sub_super["теорема: Зліченна під- і нададитивність"]:::thm
    an_04_03_def_pseudo["озн.: Псевдовимірна множина; міра множини"]:::def
    an_04_03_thm_pseudo["теорема: Властивості 1°–8°"]:::thm
    an_04_03_def_measurable["озн.: Вимірна множина"]:::def
    an_04_03_thm_19["теорема: Теорема 19"]:::thm
    an_04_03_rem_sup_compact["теорема: Зауваження 1"]:::thm
    an_04_03_thm_vitali["теорема: Приклад 2°: неізмірна множина"]:::thm
    an_04_03_def_sigma["озн.: σ-алгебра; борелівська σ-алгебра"]:::def
    an_04_03_thm_borel["теорема: Борелівські множини універсально вимірні"]:::thm
    an_04_03_thm_20["теорема: Теорема 20"]:::thm
    an_04_03_def_ae["озн.: Майже всюди"]:::def
    an_04_03_thm_21["теорема: Теорема 21"]:::thm
    an_04_03_def_meas_fn["озн.: μ-вимірне відображення"]:::def
    an_04_03_thm_21_22["теорема: Теореми 21₂, 22"]:::thm
    an_04_03_thm_23["теорема: Теорема 23"]:::thm
    an_04_03_def_step["озн.: μ-етажна функція"]:::def
    an_04_03_thm_23_2["теорема: Теорема 23₂"]:::thm
    an_04_03_cor_23_2["теорема: Наслідки 1–3"]:::thm
    an_04_03_def_borel_fn["озн.: Борелівське відображення"]:::def
    an_04_03_thm_borel_fn["теорема: Властивості 1°–4° і зауваження"]:::thm
    an_04_03_def_step_integral["озн.: Інтеграл етажної функції"]:::def
    an_04_03_def_upper["озн.: Верхній інтеграл"]:::def
    an_04_03_thm_24["теорема: Теорема 24"]:::thm
    an_04_03_thm_25["теорема: Теорема 25"]:::thm
    an_04_03_thm_26["теорема: Теорема 26"]:::thm
    an_04_03_def_integrable["озн.: Інтегровність"]:::def
    an_04_03_thm_27["теорема: Теорема 27 і означення інтеграла"]:::thm
    an_04_03_thm_28["теорема: Теорема 28 і наслідки"]:::thm
    an_04_03_thm_29["теорема: Теорема 29"]:::thm
    an_04_03_thm_30["теорема: Теорема 30"]:::thm
    an_04_03_lemma_30_1["теорема: Лема 1"]:::thm
    an_04_03_lemma_30_2["теорема: Лема 2"]:::thm
    an_04_03_cor_30["теорема: Наслідки теореми 30 і зауваження"]:::thm
    an_04_03_thm_31["теорема: Теорема 31"]:::thm
    an_04_03_thm_32["теорема: Теорема 32"]:::thm
  end
  subgraph an_04_04["an.04.04 Теорема Лебега про збіжність. Простір L¹"]
    an_04_04_thm_33["теорема: Теорема 33"]:::thm
    an_04_04_cor_lusin["теорема: Наслідок"]:::thm
    an_04_04_thm_34["теорема: Теорема 34"]:::thm
    an_04_04_thm_35["теорема: Теорема 35"]:::thm
    an_04_04_thm_36["теорема: Теорема 36"]:::thm
    an_04_04_lemma_36["теорема: Лема"]:::thm
    an_04_04_cor_36["теорема: Наслідки 0–2"]:::thm
    an_04_04_cor_36_series["теорема: Наслідки 3–4"]:::thm
    an_04_04_thm_37["теорема: Теорема 37"]:::thm
    an_04_04_thm_38["теорема: Теорема 38"]:::thm
    an_04_04_thm_39["теорема: Теорема 39"]:::thm
    an_04_04_cor_39["теорема: Наслідки 1–3"]:::thm
    an_04_04_cor_39_4["теорема: Наслідок 4"]:::thm
    an_04_04_prop_lsc["теорема: Властивості напівнеперервних функцій"]:::thm
    an_04_04_thm_39_2["теорема: Теорема 39₂"]:::thm
    an_04_04_thm_39_3["теорема: Теорема 39₃"]:::thm
    an_04_04_thm_39_4["теорема: Теорема 39₄"]:::thm
    an_04_04_def_np["озн.: Норма порядку"]:::def
    an_04_04_thm_40["теорема: Теорема 40"]:::thm
    an_04_04_def_lp["озн.: Простір"]:::def
    an_04_04_thm_41_42["теорема: Теореми 41–42"]:::thm
    an_04_04_thm_43["теорема: Теорема 43 і наслідок"]:::thm
    an_04_04_thm_44["теорема: Теорема 44 і наслідок"]:::thm
    an_04_04_thm_45["теорема: Теорема 45"]:::thm
    an_04_04_thm_46["теорема: Теорема 46"]:::thm
    an_04_04_cor_46["теорема: Наслідки 1–2"]:::thm
    an_04_04_cor_46_3["теорема: Наслідок 3"]:::thm
    an_04_04_cor_46_4["теорема: Наслідок 4"]:::thm
    an_04_04_def_lp_quotient["озн.: Простори"]:::def
    an_04_04_thm_47["теорема: Теорема 47"]:::thm
    an_04_04_thm_48_49["теорема: Теореми 48–49"]:::thm
    an_04_04_def_linf["озн.: Істотний супремум"]:::def
    an_04_04_thm_linf_uniform["теорема: Збіжність в"]:::thm
    an_04_04_thm_50["теорема: Теорема 50"]:::thm
    an_04_04_def_l_continuous["озн.: Простір, -збіжність, -неперервні відображення"]:::def
    an_04_04_thm_50_2["теорема: Теорема"]:::thm
    an_04_04_lemma_mc_1["теорема: Лема 1"]:::thm
    an_04_04_lemma_2_3["теорема: Леми 2–3"]:::thm
    an_04_04_cor_50_2["теорема: Наслідки 1–2"]:::thm
    an_04_04_def_borel_ext["озн.: Борелівське продовження"]:::def
    an_04_04_thm_50_3["теорема: Теорема"]:::thm
    an_04_04_thm_50_4["теорема: Теорема"]:::thm
    an_04_04_def_completely["озн.: Вполне додатна міра"]:::def
    an_04_04_thm_50_5["теорема: Теорема"]:::thm
    an_04_04_cor_disjoint["теорема: Наслідок"]:::thm
  end
  subgraph an_04_05["an.04.05 Множення міри на функцію"]
    an_04_05_def_product_cont["озн.: Означення"]:::def
    an_04_05_thm_elementary["теорема: Елементарні властивості"]:::thm
    an_04_05_def_product["озн.: Означення"]:::def
    an_04_05_thm_51["теорема: Теорема 51"]:::thm
    an_04_05_cor_51["теорема: Наслідок"]:::thm
    an_04_05_def_base["озн.: Міра з базою"]:::def
    an_04_05_thm_52_54["теорема: Теореми 52–53–54"]:::thm
    an_04_05_cor_lebesgue["теорема: Наслідок 1"]:::thm
    an_04_05_def_singular["озн.: Зосередженість векторної міри"]:::def
    an_04_05_cor_vector_lebesgue["теорема: Наслідок 2"]:::thm
    an_04_05_cor_eps_delta["теорема: Наслідок 3"]:::thm
    an_04_05_cor_continuous_test["теорема: Наслідок 4"]:::thm
    an_04_05_def_ext_vector["озн.: Інтеграл за мірою з базою"]:::def
    an_04_05_thm_54_2["теорема: Теорема 54₂"]:::thm
    an_04_05_cor_54_2["теорема: Наслідок"]:::thm
    an_04_05_thm_54_3["теорема: Теорема 54₃"]:::thm
    an_04_05_thm_54_4["теорема: Теорема 54₄"]:::thm
  end
  subgraph an_04_06["an.04.06 Образ міри при відображенні"]
    an_04_06_def_image["озн.: Образ міри"]:::def
    an_04_06_def_proper["озн.: Означення"]:::def
    an_04_06_thm_55["теорема: Теорема 55 і наслідок"]:::thm
    an_04_06_thm_56["теорема: Теорема 56"]:::thm
    an_04_06_thm_57["теорема: Теорема 57"]:::thm
    an_04_06_thm_58["теорема: Теорема 58"]:::thm
    an_04_06_thm_59["теорема: Теорема 59"]:::thm
    an_04_06_thm_60["теорема: Теорема 60"]:::thm
    an_04_06_cor_60["теорема: Наслідки 1–2"]:::thm
    an_04_06_thm_61["теорема: Теорема 61"]:::thm
    an_04_06_def_notation["озн.: Позначення"]:::def
  end
  subgraph an_04_07["an.04.07 Широка збіжність мір Радона"]
    an_04_07_def_local_norm["озн.: Локальна збіжність за нормою"]:::def
    an_04_07_ex_densities["теорема: Приклад: густини"]:::thm
    an_04_07_def_narrow["озн.: Широка збіжність"]:::def
    an_04_07_ex_1_4["теорема: Приклади 1°–4°"]:::thm
    an_04_07_def_upper_riemann["озн.: Верхній інтеграл Рімана відносно"]:::def
    an_04_07_def_riemann_integrable["озн.: -інтегровність за Ріманом"]:::def
    an_04_07_thm_62["теорема: Теорема 62"]:::thm
    an_04_07_thm_63["теорема: Теорема 63"]:::thm
    an_04_07_cor_62_63["теорема: Наслідки 1–3"]:::thm
    an_04_07_thm_64["теорема: Теорема 64"]:::thm
    an_04_07_lemma_baire["теорема: Лема"]:::thm
    an_04_07_thm_65["теорема: Теорема 65"]:::thm
    an_04_07_cor_65["теорема: Наслідки 1–2"]:::thm
    an_04_07_thm_66["теорема: Теорема 66"]:::thm
    an_04_07_cor_66["теорема: Наслідки 1–3"]:::thm
    an_04_07_thm_67["теорема: Теорема 67"]:::thm
    an_04_07_ex_dirac["теорема: Приклади 1, 1₂, 2"]:::thm
    an_04_07_thm_68["теорема: Теорема 68"]:::thm
    an_04_07_def_narrow_finite["озн.: Вузька збіжність"]:::def
    an_04_07_thm_69["теорема: Теорема 69"]:::thm
    an_04_07_thm_69_2_70["теорема: Теореми 69₂, 70 і наслідки"]:::thm
    an_04_07_thm_71["теорема: Теорема 71"]:::thm
    an_04_07_thm_72["теорема: Теорема 72"]:::thm
  end
  subgraph an_04_08["an.04.08 Тензорний добуток мір. Кратні інтеграли"]
    an_04_08_thm_73["теорема: Теорема 73"]:::thm
    an_04_08_thm_74["теорема: Теорема 74"]:::thm
    an_04_08_cor_74["теорема: Наслідок"]:::thm
    an_04_08_thm_75["теорема: Теорема 75"]:::thm
    an_04_08_thm_16["теорема: Зауваження: інший порядок інтегрування"]:::thm
    an_04_08_thm_76["теорема: Теорема 76"]:::thm
    an_04_08_thm_77["теорема: Теорема 77"]:::thm
    an_04_08_lem_77_1["теорема: Лема 1"]:::thm
    an_04_08_lem_77_2["теорема: Лема 2"]:::thm
    an_04_08_thm_78["теорема: Теорема 78"]:::thm
    an_04_08_cor_78_1["теорема: Наслідок 1"]:::thm
    an_04_08_cor_78_2["теорема: Наслідок 2"]:::thm
    an_04_08_cor_78_3["теорема: Наслідок 3"]:::thm
    an_04_08_cor_78_4["теорема: Наслідок 4"]:::thm
    an_04_08_thm_79["теорема: Теорема 79"]:::thm
    an_04_08_lem_79["теорема: Лема"]:::thm
    an_04_08_cor_79_1["теорема: Наслідок 1"]:::thm
    an_04_08_cor_79_2["теорема: Наслідок 2"]:::thm
    an_04_08_thm_80["теорема: Теорема 80"]:::thm
    an_04_08_cor_80["теорема: Наслідок"]:::thm
    an_04_08_thm_80_2["теорема: Теорема 80₂"]:::thm
    an_04_08_cor_80_2["теорема: Наслідок: одночасне наближення похідних"]:::thm
  end
  subgraph an_04_09["an.04.09 Особливі властивості мір Радона на прямій"]
    an_04_09_def_symbol["озн.: Означення"]:::def
    an_04_09_thm_81["теорема: Теорема 81"]:::thm
    an_04_09_def_indefinite["озн.: Означення"]:::def
    an_04_09_thm_82["теорема: Теорема 82"]:::thm
    an_04_09_thm_83["теорема: Теорема 83"]:::thm
    an_04_09_cor_83["теорема: Наслідки 1–2"]:::thm
    an_04_09_def_variation["озн.: Повна варіація"]:::def
    an_04_09_prop_6_2["теорема: Властивості"]:::thm
    an_04_09_thm_83_2["теорема: Теорема 83₂"]:::thm
    an_04_09_thm_84["теорема: Теорема 84"]:::thm
    an_04_09_thm_84_2["теорема: Теорема 84₂"]:::thm
    an_04_09_lem_1["теорема: Лема 1"]:::thm
    an_04_09_lem_2["теорема: Лема 2"]:::thm
    an_04_09_thm_85["теорема: Теорема 85"]:::thm
    an_04_09_thm_86["теорема: Теорема 86"]:::thm
    an_04_09_cor_86["теорема: Наслідок"]:::thm
    an_04_09_def_local_bv["озн.: Локально обмежена варіація"]:::def
    an_04_09_thm_87["теорема: Теорема 87"]:::thm
    an_04_09_cor_87["теорема: Наслідок"]:::thm
    an_04_09_thm_88["теорема: Теорема 88"]:::thm
    an_04_09_cor_88["теорема: Наслідок"]:::thm
    an_04_09_def_length["озн.: Довжина шляху"]:::def
    an_04_09_thm_length["теорема: Властивості довжини"]:::thm
    an_04_09_def_abscissa["озн.: Невласний шлях; криволінійна абсциса"]:::def
    an_04_09_thm_88_2["теорема: Теорема 88₂"]:::thm
    an_04_09_thm_89["теорема: Теорема 89"]:::thm
    an_04_09_cor_89_1["теорема: Наслідок 1"]:::thm
    an_04_09_cor_89_2["теорема: Наслідок 2"]:::thm
    an_04_09_thm_89_2["теорема: Теорема 89₂"]:::thm
    an_04_09_thm_90["теорема: Теорема 90"]:::thm
    an_04_09_cor_90_1["теорема: Наслідок 1 теореми 90"]:::thm
    an_04_09_cor_90_2["теорема: Наслідок 2 теореми 90"]:::thm
    an_04_09_thm_91["теорема: Теорема 91"]:::thm
    an_04_09_cor_91_1["теорема: Наслідок 1 теореми 91"]:::thm
    an_04_09_cor_91_2["теорема: Наслідок 2"]:::thm
    an_04_09_cor_91_3["теорема: Наслідок 3"]:::thm
    an_04_09_thm_92["теорема: Теорема 92"]:::thm
    an_04_09_thm_93["теорема: Теорема 93"]:::thm
    an_04_09_thm_94["теорема: Теорема 94"]:::thm
    an_04_09_cor_94["теорема: Наслідки 1–2"]:::thm
    an_04_09_def_improper["озн.: Невласний інтеграл"]:::def
    an_04_09_thm_97["теорема: Теорема 97"]:::thm
    an_04_09_cor_97["теорема: Наслідки 1–2 теореми 97"]:::thm
    an_04_09_thm_98["теорема: Теорема 98"]:::thm
    an_04_09_cor_98["теорема: Наслідок"]:::thm
    an_04_09_thm_99["теорема: Теорема 99"]:::thm
    an_04_09_def_pv["озн.: Головне значення"]:::def
    an_04_09_thm_100["теорема: Теорема 100"]:::thm
    an_04_09_thm_101["теорема: Теорема 101"]:::thm
  end
  subgraph an_04_10["an.04.10 Кратні інтеграли в ℝⁿ. Довжини, площі, об'єми. Заміна змінних"]
    an_04_10_thm_102["теорема: Теорема 102"]:::thm
    an_04_10_cor_102_1["теорема: Наслідок 1"]:::thm
    an_04_10_cor_102_2["теорема: Наслідок 2"]:::thm
    an_04_10_cor_102_3["теорема: Наслідки 3–4"]:::thm
    an_04_10_cor_102_5["теорема: Наслідок 5"]:::thm
    an_04_10_cor_102_5_2["теорема: Наслідок 5₂"]:::thm
    an_04_10_cor_102_6["теорема: Наслідок 6"]:::thm
    an_04_10_thm_polar["теорема: Полярні координати"]:::thm
    an_04_10_thm_spherical["теорема: Сферичні координати"]:::thm
    an_04_10_thm_102_2["теорема: Теорема 102₂"]:::thm
    an_04_10_cor_102_2_1["теорема: Наслідок 1 теореми 102₂"]:::thm
    an_04_10_cor_102_2_2["теорема: Наслідок 2 теореми 102₂"]:::thm
    an_04_10_thm_103["теорема: Теорема 103"]:::thm
    an_04_10_thm_103_2["теорема: Теорема 103₂"]:::thm
    an_04_10_def_n_area["озн.: -мірна площа в лінійному многовиді"]:::def
    an_04_10_thm_104["теорема: Теорема 104"]:::thm
    an_04_10_cor_hadamard["теорема: Наслідки 1–2"]:::thm
    an_04_10_thm_105["теорема: Теорема 105"]:::thm
    an_04_10_def_surface_area["озн.: Площа параметричного многовиду"]:::def
    an_04_10_thm_106["теорема: Теорема 106"]:::thm
    an_04_10_thm_107["теорема: Теорема 107"]:::thm
    an_04_10_cor_107["теорема: Наслідки 1–3 теореми 107"]:::thm
    an_04_10_def_solid_angle["озн.: Тілесний кут"]:::def
    an_04_10_thm_solid_angle["теорема: Формула тілесного кута"]:::thm
    an_04_10_thm_108["теорема: Теорема 108"]:::thm
    an_04_10_cor_108_2["теорема: Наслідки 1–2 теореми 108"]:::thm
    an_04_10_cor_108_4["теорема: Наслідки 3–4 теореми 108"]:::thm
  end
  subgraph an_04_11["an.04.11 Функції, задані рядами або інтегралами"]
    an_04_11_thm_110["теорема: Теорема 110"]:::thm
    an_04_11_thm_111["теорема: Теорема 111"]:::thm
    an_04_11_cor_111["теорема: Наслідки 1–2"]:::thm
    an_04_11_prop_log["твердж.: Властивості"]:::prop
    an_04_11_thm_112["теорема: Теорема 112"]:::thm
    an_04_11_thm_114["теорема: Теорема 114"]:::thm
    an_04_11_thm_115["теорема: Теорема 115"]:::thm
    an_04_11_thm_leibniz["теорема: Формула Лейбніца"]:::thm
    an_04_11_def_uniform_improper["озн.: Рівномірна збіжність невласного інтеграла"]:::def
    an_04_11_thm_116_117["теорема: Теореми 116–117"]:::thm
    an_04_11_thm_118["теорема: Теорема 118"]:::thm
    an_04_11_thm_119["теорема: Теорема 119"]:::thm
    an_04_11_cor_119["теорема: Наслідки 1–2"]:::thm
    an_04_11_thm_120["теорема: Теорема 120"]:::thm
  end
  subgraph an_05_01["an.05.01 Постановка задачі"]
    an_05_01_def_ode["озн.: Диференціальне рівняння і розв'язок"]:::def
    an_05_01_prop_c1["твердж.: Розв'язок належить до"]:::prop
    an_05_01_thm_reduction["теорема: Зведення до першого порядку"]:::thm
    an_05_01_def_regular["озн.: Регулярне рівняння"]:::def
    an_05_01_def_cauchy_condition["озн.: Умова Коші"]:::def
    an_05_01_prop_integral["твердж.: Інтегральна форма"]:::prop
  end
  subgraph an_05_02["an.05.02 Теореми існування та єдиності"]
    an_05_02_def_safety["озн.: Інтервал і куля безпеки"]:::def
    an_05_02_def_lipschitz["озн.: Локальна умова Ліпшиця за"]:::def
    an_05_02_thm_1["теорема: Теорема 1"]:::thm
    an_05_02_prop_picard["твердж.: Швидкість збіжності"]:::prop
    an_05_02_thm_volterra["теорема: Теорема 1₂"]:::thm
    an_05_02_thm_2["теорема: Теорема 2"]:::thm
    an_05_02_cor_maximal["теорема: Наслідок. Максимальний інтервал"]:::thm
    an_05_02_thm_3["теорема: Теорема 3"]:::thm
    an_05_02_thm_gronwall["теорема: Оцінка при лінійному рості"]:::thm
    an_05_02_thm_4["теорема: Теорема 4"]:::thm
    an_05_02_thm_5["теорема: Теорема 5"]:::thm
    an_05_02_thm_6["теорема: Теорема 6"]:::thm
    an_05_02_thm_8["теорема: Теорема 8"]:::thm
    an_05_02_def_first_integral["озн.: Перший інтеграл"]:::def
    an_05_02_thm_manifold["теорема: Теорема 8₂"]:::thm
    an_05_02_cor_invariant["теорема: Наслідок"]:::thm
  end
  subgraph an_05_03["an.05.03 Лінійні диференціальні рівняння"]
    an_05_03_def_linear_ode["озн.: Лінійне рівняння"]:::def
    an_05_03_thm_9["теорема: Теорема 9"]:::thm
    an_05_03_thm_10["теорема: Теорема 10"]:::thm
    an_05_03_cor_10["теорема: Наслідки 1–2"]:::thm
    an_05_03_prop_reduction["твердж.: Зниження порядку"]:::prop
    an_05_03_def_resolvent["озн.: Резольвента"]:::def
    an_05_03_thm_11["теорема: Теорема 11"]:::thm
    an_05_03_thm_12["теорема: Теорема 12"]:::thm
    an_05_03_thm_13["теорема: Теорема 13"]:::thm
    an_05_03_thm_liouville["теорема: Формула Ліувілля — Остроградського"]:::thm
    an_05_03_thm_14["теорема: Теорема 14"]:::thm
    an_05_03_thm_15["теорема: Теорема 15"]:::thm
    an_05_03_thm_green["теорема: Одна функція замість резольвенти"]:::thm
    an_05_03_prop_floquet["твердж.: Монодромія"]:::prop
    an_05_03_thm_15_2["теорема: Теорема 15₂"]:::thm
    an_05_03_prop_adjoint["твердж.: Чутливість назад у часі"]:::prop
  end
  subgraph an_05_04["an.05.04 Лінійні рівняння зі сталими коефіцієнтами"]
    an_05_04_thm_16["теорема: Теорема 16"]:::thm
    an_05_04_thm_17["теорема: Теорема 17"]:::thm
    an_05_04_def_char["озн.: Характеристичний многочлен рівняння"]:::def
    an_05_04_thm_18["теорема: Теорема 18 і наслідок"]:::thm
    an_05_04_thm_19["теорема: Теорема 19"]:::thm
    an_05_04_thm_20["теорема: Теорема 20"]:::thm
    an_05_04_thm_21["теорема: Теорема 21"]:::thm
    an_05_04_cor_21["теорема: Наслідок"]:::thm
    an_05_04_prop_modes["твердж.: Малі коливання"]:::prop
  end
  subgraph an_06_01["an.06.01 Мультилінійні альтернуючі відображення"]
    an_06_01_thm_1["теорема: Теорема 1"]:::thm
    an_06_01_def_antisymmetric["озн.: Дія перестановки, симетричність"]:::def
    an_06_01_thm_2["теорема: Теорема 2"]:::thm
    an_06_01_def_form["озн.: Альтернуюче відображення; зовнішня форма"]:::def
    an_06_01_thm_3["теорема: Теорема 3"]:::thm
    an_06_01_thm_4["теорема: Теорема 4"]:::thm
    an_06_01_thm_5["теорема: Теорема 5"]:::thm
    an_06_01_cor_5["теорема: Наслідки 1–3"]:::thm
    an_06_01_def_wedge["озн.: Зовнішній добуток"]:::def
    an_06_01_thm_6["теорема: Теорема 6"]:::thm
    an_06_01_thm_7_8["теорема: Теореми 7–8"]:::thm
    an_06_01_cor_8["теорема: Наслідки теореми 8"]:::thm
    an_06_01_thm_9["теорема: Теорема 9"]:::thm
    an_06_01_def_wedge_b["озн.: Добуток відносно білінійного відображення"]:::def
  end
  subgraph an_06_02["an.06.02 Орієнтація скінченновимірного простору над ℝ"]
    an_06_02_def_orientation["озн.: Орієнтація"]:::def
    an_06_02_thm_two_classes["теорема: Класів рівно два"]:::thm
    an_06_02_thm_forms["теорема: Орієнтувати базиси = орієнтувати форми"]:::thm
    an_06_02_thm_10["теорема: Теорема 10"]:::thm
    an_06_02_rem_jacobian["теорема: Зауваження"]:::thm
    an_06_02_def_volume_form["озн.: Фундаментальна -форма; мішаний добуток"]:::def
    an_06_02_thm_alpha["теорема: Форма, що відповідає векторам"]:::thm
    an_06_02_thm_11["теорема: Векторний добуток; теорема 11"]:::thm
  end
  subgraph an_06_03["an.06.03 Диференціальні форми в афінному просторі"]
    an_06_03_def_differential_form["озн.: Диференціальна форма"]:::def
    an_06_03_thm_12["теорема: Теорема 12"]:::thm
    an_06_03_def_wedge_forms["озн.: Зовнішній добуток форм"]:::def
    an_06_03_def_df["озн.: Диференціал функції"]:::def
    an_06_03_thm_13["теорема: Теорема 13"]:::thm
    an_06_03_def_pullback["озн.: Прообраз форми"]:::def
    an_06_03_thm_14["теорема: Теорема 14"]:::thm
    an_06_03_cor_14["теорема: Наслідки 1–2, правило"]:::thm
    an_06_03_thm_14_2["теорема: Теорема"]:::thm
    an_06_03_thm_fields["теорема: Відповідність"]:::thm
  end
  subgraph an_06_04["an.06.04 Кограниця, або зовнішній диференціал"]
    an_06_04_def_d["озн.: Зовнішній диференціал у координатах"]:::def
    an_06_04_thm_15["теорема: Теорема 15"]:::thm
    an_06_04_cor_15["теорема: Наслідки"]:::thm
    an_06_04_thm_16["теорема: Теорема 16 і наслідок"]:::thm
    an_06_04_def_closed["озн.: Замкнена форма; точна форма"]:::def
    an_06_04_thm_17["теорема: Теорема 17"]:::thm
    an_06_04_def_vector_analysis["озн.: Три операції векторного аналізу"]:::def
    an_06_04_thm_18["теорема: Теорема 18"]:::thm
    an_06_04_thm_volume["теорема: Механічний зміст дивергенції"]:::thm
    an_06_04_thm_spherical["теорема: Формули"]:::thm
    an_06_04_prop_lame["твердж.: Довільні ортогональні координати"]:::prop
    an_06_04_thm_19["теорема: Теорема 19"]:::thm
    an_06_04_prop_cone["твердж.: Зіркові області"]:::prop
    an_06_04_cor_19["теорема: Наслідки 1–2"]:::thm
  end
  subgraph an_06_05["an.06.05 Орієнтація диференційовних многовидів"]
    an_06_05_def_system["озн.: Система орієнтацій, її неперервність"]:::def
    an_06_05_thm_20["теорема: Теорема 20"]:::thm
    an_06_05_thm_21["теорема: Теорема 21 і наслідки"]:::thm
    an_06_05_def_orientable["озн.: Орієнтовний, орієнтований многовид"]:::def
    an_06_05_thm_atlas["теорема: Теорема"]:::thm
    an_06_05_thm_22["теорема: Теореми 22–23"]:::thm
    an_06_05_thm_24["теорема: Теорема 24"]:::thm
    an_06_05_thm_mobius["теорема: Теорема"]:::thm
    an_06_05_def_transverse["озн.: Трансверсальна орієнтація"]:::def
    an_06_05_thm_26["теорема: Теорема 26 і наслідки"]:::thm
    an_06_05_thm_27["теорема: Теорема 27"]:::thm
    an_06_05_thm_28["теорема: Теорема 28"]:::thm
    an_06_05_thm_29["теорема: Теорема 29"]:::thm
    an_06_05_thm_30["теорема: Теорема 30"]:::thm
    an_06_05_cor_30["наслідок: Наслідки теореми 30"]:::cor
  end
  subgraph an_06_06["an.06.06 Інтегрування форм на орієнтованому многовиді"]
    an_06_06_def_chart_measure["озн.: Міра карти"]:::def
    an_06_06_thm_31["теорема: Теорема 31 і наслідок"]:::thm
    an_06_06_def_integral["озн.: Інтеграл форми"]:::def
    an_06_06_thm_32["теорема: Теорема 32 і наслідки 1–3"]:::thm
    an_06_06_thm_33["теорема: Теорема 33 і наслідок"]:::thm
    an_06_06_thm_34["теорема: Теорема 34"]:::thm
    an_06_06_def_singular["озн.: Інтеграл по особливому многовиду"]:::def
    an_06_06_thm_35["теорема: Теорема 35 і наслідок"]:::thm
    an_06_06_def_pseudo["озн.: Псевдомноговид"]:::def
    an_06_06_thm_36["теорема: Теорема 36"]:::thm
  end
  subgraph an_06_07["an.06.07 Формула Стокса"]
    an_06_07_def_boundary["озн.: Многовид із краєм"]:::def
    an_06_07_prop_sides["твердж.: Край ділить околицю навпіл"]:::prop
    an_06_07_def_boundary_orientation["озн.: Орієнтований край"]:::def
    an_06_07_thm_37["теорема: Теорема 37"]:::thm
    an_06_07_def_projection["озн.: Регулярність відносно проєкції"]:::def
    an_06_07_thm_38["теорема: Теорема 38"]:::thm
    an_06_07_thm_39["теорема: Теорема 39"]:::thm
    an_06_07_thm_riemann["теорема: Формула Рімана"]:::thm
    an_06_07_thm_classical["теорема: Градієнт, Остроградський, Стокс"]:::thm
    an_06_07_thm_40["теорема: Теорема 40"]:::thm
    an_06_07_cor_unique["наслідок: Єдиність"]:::cor
  end
  subgraph an_06_08["an.06.08 Застосування форм до алгебраїчної топології"]
    an_06_08_def_cycle["озн.: Цикл і край"]:::def
    an_06_08_thm_41["теорема: Теорема 41"]:::thm
    an_06_08_thm_43["теорема: Теореми 42 і 43"]:::thm
    an_06_08_thm_44["теорема: Теорема 44"]:::thm
    an_06_08_thm_45["теорема: Теорема 45"]:::thm
    an_06_08_cor_45["наслідок: Наслідки"]:::cor
    an_06_08_def_homology["озн.: Гомологія"]:::def
    an_06_08_thm_47["теорема: Теореми 46–48"]:::thm
    an_06_08_thm_49["теорема: Теорема 49"]:::thm
    an_06_08_def_homotopy["озн.: Гомотопія"]:::def
    an_06_08_thm_51["теорема: Теореми 50–53"]:::thm
    an_06_08_thm_54["теорема: Теорема 54"]:::thm
    an_06_08_cor_54["наслідок: Наслідки 2–6"]:::cor
    an_06_08_def_simply["озн.: Однозв'язність, -зв'язність"]:::def
    an_06_08_thm_55["теорема: Теорема 55"]:::thm
    an_06_08_thm_57["теорема: Теореми 56 і 57"]:::thm
    an_06_08_def_solid_angle["озн.: Тілесний кут"]:::def
    an_06_08_thm_58["теорема: Теорема 58"]:::thm
    an_06_08_cor_58["наслідок: Наслідки 1–5"]:::cor
    an_06_08_thm_59["теорема: Теорема 59"]:::thm
    an_06_08_thm_60["теорема: Теорема 60"]:::thm
    an_06_08_thm_61["теорема: Теорема 61"]:::thm
    an_06_08_cor_61["наслідок: Наслідок"]:::cor
    an_06_08_def_index["озн.: Індекс циклу відносно точки"]:::def
    an_06_08_thm_62["теорема: Теорема 62 і наслідки"]:::thm
    an_06_08_thm_63["теорема: Теорема 63 і наслідки"]:::thm
    an_06_08_thm_64["теорема: Клас лишків і теорема 64"]:::thm
    an_06_08_def_degree["озн.: Топологічний степінь"]:::def
    an_06_08_thm_68["теорема: Теореми 65–68"]:::thm
    an_06_08_cor_68["наслідок: Два знамениті наслідки"]:::cor
    an_06_08_thm_69["теорема: Теорема 69"]:::thm
  end
  subgraph an_07_01["an.07.01 Диференційовність над ℝ і над ℂ"]
    an_07_01_thm_1["теорема: Теорема 1"]:::thm
    an_07_01_prop_split["твердж.: Розклад"]:::prop
    an_07_01_cor_cr["наслідок: Наслідки 1–3: умови Коші — Рімана"]:::cor
    an_07_01_cor_constant["наслідок: Наслідки 4 і 5"]:::cor
    an_07_01_def_wirtinger["озн.: Похідні за і"]:::def
    an_07_01_cor_dbar["наслідок: Наслідок 6"]:::cor
    an_07_01_thm_2["теорема: Теорема 2"]:::thm
    an_07_01_thm_3["теорема: Теорема 3"]:::thm
    an_07_01_thm_4["теорема: Теорема 4"]:::thm
  end
  subgraph an_07_02["an.07.02 Голоморфні функції. Інтегральні формули Коші"]
    an_07_02_def_holomorphic["озн.: -голоморфна функція"]:::def
    an_07_02_thm_5["теорема: Теорема 5"]:::thm
    an_07_02_thm_6["теорема: Теорема 6"]:::thm
    an_07_02_thm_7["теорема: Теорема 7"]:::thm
    an_07_02_def_log["озн.: Значення логарифма"]:::def
    an_07_02_thm_8["теорема: Теорема 8"]:::thm
    an_07_02_thm_9["теорема: Теорема 9"]:::thm
    an_07_02_cor_index["наслідок: Довільний цикл"]:::cor
    an_07_02_prop_jump["твердж.: Довільна функція на контурі"]:::prop
  end
  subgraph an_07_03["an.07.03 Наслідки другої інтегральної формули Коші"]
    an_07_03_thm_10["теорема: Теорема 10"]:::thm
    an_07_03_cor_smooth["теорема: Наслідки 1–3"]:::thm
    an_07_03_cor_exp["теорема: Наслідок 4"]:::thm
    an_07_03_cor_cauchy["теорема: Наслідок 5"]:::thm
    an_07_03_cor_cauchy_normed["теорема: Наслідок 5₂"]:::thm
    an_07_03_cor_strict["теорема: Наслідок 6"]:::thm
    an_07_03_thm_11["теорема: Теорема 11"]:::thm
    an_07_03_def_analytic["озн.: Аналітична функція"]:::def
    an_07_03_cor_analytic["теорема: Наслідки 1–2"]:::thm
    an_07_03_cor_identity["теорема: Наслідки 3–6"]:::thm
    an_07_03_thm_12["теорема: Теорема 12 і наслідок 9"]:::thm
    an_07_03_cor_maximum["теорема: Наслідки 1–4"]:::thm
    an_07_03_cor_dalembert["теорема: Наслідок 5"]:::thm
    an_07_03_cor_boundary["теорема: Наслідок 6"]:::thm
    an_07_03_cor_compact["теорема: Наслідок 7"]:::thm
    an_07_03_cor_interior["теорема: Наслідок 8"]:::thm
    an_07_03_cor_lp["теорема: Наслідок 9₂"]:::thm
    an_07_03_thm_13["теорема: Теорема 13"]:::thm
    an_07_03_cor_liouville["теорема: Наслідки"]:::thm
    an_07_03_def_spectrum["озн.: Спектр"]:::def
    an_07_03_thm_14["теорема: Теорема 14"]:::thm
    an_07_03_cor_mazur["теорема: Наслідок"]:::thm
    an_07_03_thm_15["теорема: Теорема 15 і наслідок 1"]:::thm
    an_07_03_cor_15["теорема: Наслідки 2–5"]:::thm
  end
  subgraph al_01_01["al.01.01 Вступ"]
    al_01_01_def_operation["озн.: Операція"]:::def
    al_01_01_def_operation_properties["озн.: Властивості операції"]:::def
    al_01_01_prop_composition_monoid["твердж.: Композиція відображень множини в себе"]:::prop
    al_01_01_prop_cross_product["твердж.: Векторний добуток не асоціативний"]:::prop
    al_01_01_def_isomorphism["озн.: Ізоморфізм"]:::def
    al_01_01_prop_exp_isomorphism["твердж.: Показникова функція — ізоморфізм"]:::prop
    al_01_01_prop_translations_isomorphism["твердж.: Вектори — це паралельні перенесення"]:::prop
    al_01_01_thm_isomorphism_equivalence["теорема: Ізоморфність — відношення еквівалентності"]:::thm
    al_01_01_thm_transfer["теорема: Принцип перенесення"]:::thm
  end
  subgraph al_01_02["al.01.02 Абелеві групи"]
    al_01_02_def_abelian_group["озн.: Абелева група"]:::def
    al_01_02_prop_zero_unique["твердж.: Нуль єдиний"]:::prop
    al_01_02_prop_neg_unique["твердж.: Протилежний єдиний"]:::prop
    al_01_02_thm_subtraction["теорема: Віднімання"]:::thm
    al_01_02_prop_one_sided["твердж.: Однобічні аксіоми"]:::prop
    al_01_02_thm_general_associativity["теорема: Узагальнена асоціативність"]:::thm
    al_01_02_def_abelian_group_mult["озн.: Мультиплікативна абелева група"]:::def
    al_01_02_prop_identities_inherited["твердж.: Тотожності успадковуються"]:::prop
    al_01_02_def_subgroup["озн.: Підгрупа"]:::def
    al_01_02_prop_subgroup_criterion["твердж.: Критерій підгрупи"]:::prop
    al_01_02_thm_subgroups_of_z["теорема: Підгрупи ℤ"]:::thm
    al_01_02_thm_subgroups_of_r["теорема: Підгрупи ℝ: циклічні або щільні"]:::thm
  end
  subgraph al_01_03["al.01.03 Кільця і поля"]
    al_01_03_def_ring["озн.: Кільце"]:::def
    al_01_03_prop_ring_consequences["твердж.: Наслідки аксіом кільця"]:::prop
    al_01_03_def_ring_properties["озн.: Комутативне, асоціативне кільце; одиниця"]:::def
    al_01_03_prop_unity["твердж.: Одиниця єдина; кільце з нульове"]:::prop
    al_01_03_prop_ring_examples["твердж.: Приклади кілець"]:::prop
    al_01_03_prop_boolean_ring["твердж.: Булеве кільце"]:::prop
    al_01_03_def_invertible["озн.: Оборотний елемент"]:::def
    al_01_03_def_field["озн.: Поле"]:::def
    al_01_03_prop_field_no_zero_divisors["твердж.: У полі немає дільників нуля"]:::prop
    al_01_03_def_zero_divisor["озн.: Дільник нуля; кільце без дільників нуля"]:::def
    al_01_03_thm_cancellation["теорема: Скорочення"]:::thm
    al_01_03_def_subring["озн.: Підкільце"]:::def
    al_01_03_def_subfield["озн.: Підполе"]:::def
    al_01_03_prop_subfield_criterion["твердж.: Критерій підполя"]:::prop
    al_01_03_prop_q_prime["твердж.: не має власних підполів"]:::prop
  end
  subgraph al_01_04["al.01.04 Поле комплексних чисел"]
    al_01_04_prop_unique_form["твердж.: Однозначність алгебраїчної форми"]:::prop
    al_01_04_def_complex_pairs["озн.: Поле комплексних чисел як пари"]:::def
    al_01_04_thm_construction["теорема: — поле, що містить"]:::thm
    al_01_04_prop_conjugation["твердж.: Властивості спряження"]:::prop
    al_01_04_thm_de_moivre["теорема: Множення в тригонометричній формі; формула Муавра"]:::thm
    al_01_04_thm_roots["теорема: Корені -го степеня"]:::thm
    al_01_04_prop_real_rigid["твердж.: Зауваження 1: ізоморфізм між моделями єдиний"]:::prop
    al_01_04_def_complex_axiomatic["озн.: Означення 1: поле комплексних чисел"]:::def
    al_01_04_thm_unique["теорема: Існування і єдиність"]:::thm
  end
  subgraph al_01_05["al.01.05 Кільця лишків"]
    al_01_05_def_compatible["озн.: Узгоджене відношення"]:::def
    al_01_05_prop_identities_pass["твердж.: Успадкування властивостей"]:::prop
    al_01_05_def_congruence["озн.: Порівнянність і лишки"]:::def
    al_01_05_thm_zn_ring["теорема: — кільце"]:::thm
    al_01_05_thm_field_iff_prime["теорема: Теорема 1"]:::thm
    al_01_05_prop_units["твердж.: Задача 1 Вінберга: оборотні в"]:::prop
    al_01_05_def_characteristic["озн.: Характеристика поля"]:::def
    al_01_05_prop_char_prime["твердж.: Додатна характеристика проста"]:::prop
    al_01_05_thm_frobenius["теорема: «Мрія першокурсника»"]:::thm
    al_01_05_prop_fermat["твердж.: Задача 2 Вінберга: мала теорема Ферма"]:::prop
  end
  subgraph al_01_06["al.01.06 Векторні простори"]
    al_01_06_def_vector_space["озн.: Означення 1: векторний простір"]:::def
    al_01_06_prop_consequences["твердж.: Наслідки аксіом"]:::prop
    al_01_06_def_subspace["озн.: Означення 2: підпростір"]:::def
    al_01_06_def_isomorphism_vs["озн.: Означення 3: ізоморфізм просторів"]:::def
    al_01_06_def_basis["озн.: Означення 4: базис і координати"]:::def
    al_01_06_thm_coordinates_iso["теорема: Пропозиція 1"]:::thm
  end
  subgraph al_01_07["al.01.07 Алгебри"]
    al_01_07_def_algebra["озн.: Означення 1: алгебра"]:::def
    al_01_07_prop_power_set_algebra["твердж.: Задача 1 Вінберга: — алгебра над"]:::prop
    al_01_07_thm_structure_constants["теорема: Таблиця множення базису"]:::thm
    al_01_07_def_quaternions["озн.: Приклад 6: алгебра кватерніонів"]:::def
    al_01_07_prop_gf4["твердж.: Задача 2 Вінберга: поле з 4 елементів"]:::prop
  end
  subgraph al_01_08["al.01.08 Алгебра матриць"]
    al_01_08_def_matrix_product["озн.: Добуток матриць"]:::def
    al_01_08_thm_associativity["теорема: Асоціативність"]:::thm
    al_01_08_thm_matrix_algebra["теорема: Алгебра"]:::thm
    al_01_08_prop_matrix_units["твердж.: Задачі 1–2 Вінберга: матричні одиниці і центр"]:::prop
    al_01_08_prop_matrix_models["твердж.: Задачі 3–4 Вінберга: і як алгебри матриць"]:::prop
    al_01_08_thm_transpose["теорема: Транспонування добутку"]:::thm
  end
  subgraph al_02_01["al.02.01 Системи лінійних рівнянь"]
    al_02_01_def_elementary["озн.: Означення 1, 1′"]:::def
    al_02_01_prop_equivalent["теорема: Елементарні перетворення дають еквівалентну систему"]:::thm
    al_02_01_def_echelon["озн.: Означення 2"]:::def
    al_02_01_thm_echelon["теорема: Теорема 1"]:::thm
    al_02_01_def_triangular["озн.: Означення 3 і термінологія"]:::def
    al_02_01_thm_three_cases["теорема: Три випадки"]:::thm
    al_02_01_thm_homogeneous["теорема: Теорема 2"]:::thm
    al_02_01_thm_structure["теорема: Теорема 3"]:::thm
    al_02_01_thm_elementary_matrices["теорема: Елементарні матриці"]:::thm
  end
  subgraph al_02_02["al.02.02 Базис і розмірність векторного простору"]
    al_02_02_def_dependence["озн.: Означення 1"]:::def
    al_02_02_lem_1["теорема: Лема 1"]:::thm
    al_02_02_lem_2["теорема: Лема 2"]:::thm
    al_02_02_lem_3["теорема: Лема 3"]:::thm
    al_02_02_prop_main_lemma["теорема: Пропозиція 1"]:::thm
    al_02_02_def_basis["озн.: Означення 2, 3"]:::def
    al_02_02_thm_basis_exists["теорема: Теорема 1"]:::thm
    al_02_02_thm_dimension["теорема: Теорема 2"]:::thm
    al_02_02_prop_maximal["теорема: Пропозиція 2"]:::thm
    al_02_02_thm_extend["теорема: Теорема 3"]:::thm
    al_02_02_thm_monotone["теорема: Теорема 4"]:::thm
    al_02_02_thm_classification["теорема: Теорема 5"]:::thm
    al_02_02_thm_change_coordinates["теорема: Формула заміни координат"]:::thm
  end
  subgraph al_02_03["al.02.03 Ранг матриці"]
    al_02_03_def_rank["озн.: Означення 1"]:::def
    al_02_03_prop_rank_echelon["теорема: Пропозиція 1"]:::thm
    al_02_03_thm_kronecker_capelli["теорема: Теорема 1"]:::thm
    al_02_03_thm_determinate["теорема: Теорема 2"]:::thm
    al_02_03_thm_nullity["теорема: Теорема 3"]:::thm
    al_02_03_prop_columns["теорема: Пропозиція 2 і наслідок"]:::thm
    al_02_03_prop_echelon_columns["теорема: Пропозиція 3"]:::thm
    al_02_03_thm_row_column["теорема: Теорема 4"]:::thm
    al_02_03_thm_product["теорема: Теорема 5"]:::thm
    al_02_03_def_nondegenerate["озн.: Означення 2"]:::def
    al_02_03_thm_square_system["теорема: Теорема 6"]:::thm
    al_02_03_thm_invertible["теорема: Теорема 7"]:::thm
    al_02_03_rem_one_sided["теорема: Зауваження 2"]:::thm
  end
  subgraph al_02_04["al.02.04 Визначники"]
    al_02_04_def_multilinear["озн.: Означення 1–2"]:::def
    al_02_04_rem_char2["теорема: Зауваження 1"]:::thm
    al_02_04_prop_transposition["теорема: Пропозиція 1"]:::thm
    al_02_04_def_determinant["озн.: Означення 3"]:::def
    al_02_04_thm_characterisation["теорема: Теорема 1"]:::thm
    al_02_04_prop_type1["теорема: Пропозиція 2"]:::thm
    al_02_04_prop_triangular["теорема: Пропозиція 3"]:::thm
    al_02_04_thm_nondegenerate["теорема: Теорема 2"]:::thm
    al_02_04_lem_sign["теорема: Лема 1"]:::thm
    al_02_04_thm_transpose["теорема: Теорема 3"]:::thm
    al_02_04_thm_block["теорема: Теорема 4"]:::thm
    al_02_04_lem_cofactor["теорема: Лема 2"]:::thm
    al_02_04_thm_laplace["теорема: Теорема 5"]:::thm
    al_02_04_thm_product["теорема: Теорема 6"]:::thm
  end
  subgraph al_02_05["al.02.05 Деякі застосування визначників"]
    al_02_05_thm_cramer["теорема: Теорема 1"]:::thm
    al_02_05_thm_adjugate["теорема: Теорема 2"]:::thm
    al_02_05_thm_minor_rank["теорема: Теорема 3"]:::thm
  end
  subgraph al_03_01["al.03.01 Побудова й основні властивості алгебри многочленів"]
    al_03_01_def_polynomial_algebra["озн.: Означення"]:::def
    al_03_01_thm_degree["теорема: Властивості степеня"]:::thm
    al_03_01_def_power_series["озн.: Зауваження 4"]:::def
    al_03_01_thm_infinite_field["теорема: Теорема 1"]:::thm
    al_03_01_thm_interpolation["теорема: Задача 1"]:::thm
    al_03_01_thm_division["теорема: Теорема 2"]:::thm
    al_03_01_thm_bezout["теорема: Теорема Безу"]:::thm
  end
  subgraph al_03_02["al.03.02 Загальні властивості коренів многочленів"]
    al_03_02_thm_factor["теорема: Теорема 1"]:::thm
    al_03_02_thm_root_count["теорема: Теорема 2"]:::thm
    al_03_02_def_multiplicity["озн.: Означення"]:::def
    al_03_02_thm_multiplicity_count["теорема: Теорема 3"]:::thm
    al_03_02_thm_vieta["теорема: Формули Вієта"]:::thm
    al_03_02_prop_derivative["теорема: Пропозиція 1"]:::thm
    al_03_02_prop_taylor["теорема: Пропозиція 2"]:::thm
    al_03_02_thm_multiplicity_derivative["теорема: Теорема 4 і наслідок"]:::thm
  end
  subgraph al_03_03["al.03.03 Основна теорема алгебри комплексних чисел"]
    al_03_03_thm_fta["теорема: Теорема 1"]:::thm
    al_03_03_def_alg_closed["озн.: Означення"]:::def
    al_03_03_def_convergence["озн.: Означення 1–2"]:::def
    al_03_03_lem_limits["теорема: Леми 1–3"]:::thm
    al_03_03_lem_subsequence["теорема: Лема 4"]:::thm
    al_03_03_lem_growth["теорема: Лема 5"]:::thm
    al_03_03_lem_dalembert["теорема: Лема 6"]:::thm
    al_03_03_cor_splits["теорема: Наслідки 1–2"]:::thm
  end
  subgraph al_03_04["al.03.04 Корені многочленів з дійсними коефіцієнтами"]
    al_03_04_thm_conjugate["теорема: Теорема 1"]:::thm
    al_03_04_cor_real_factorization["теорема: Наслідок"]:::thm
    al_03_04_def_sign_changes["озн.: Означення"]:::def
    al_03_04_thm_descartes["теорема: Теорема 2"]:::thm
    al_03_04_lem_parity["теорема: Лема 1"]:::thm
    al_03_04_lem_rolle["теорема: Лема 2"]:::thm
    al_03_04_lem_derivative_changes["теорема: Лема 3"]:::thm
    al_03_04_lem_reflect["теорема: Лема 4"]:::thm
  end
  subgraph al_03_05["al.03.05 Теорія подільності в евклідових кільцях"]
    al_03_05_def_integral_domain["озн.: Означення 1"]:::def
    al_03_05_def_associates["озн.: Подільність і асоційованість"]:::def
    al_03_05_def_euclidean["озн.: Означення 2"]:::def
    al_03_05_def_gcd["озн.: Означення 3"]:::def
    al_03_05_thm_euclid["теорема: Теорема 1"]:::thm
    al_03_05_def_prime["озн.: Означення 4"]:::def
    al_03_05_lem_euclid["теорема: Лема 1"]:::thm
    al_03_05_thm_ufd["теорема: Теорема 2"]:::thm
    al_03_05_cor_divisors["теорема: Наслідок"]:::thm
  end
  subgraph al_03_06["al.03.06 Многочлени з раціональними коефіцієнтами"]
    al_03_06_thm_rational_roots["теорема: Теорема 1"]:::thm
    al_03_06_cor_monic["теорема: Наслідок"]:::thm
    al_03_06_def_primitive["озн.: Означення"]:::def
    al_03_06_thm_gauss["теорема: Теорема 2"]:::thm
    al_03_06_cor_gauss["теорема: Наслідок"]:::thm
    al_03_06_thm_kronecker["теорема: Метод Кронекера"]:::thm
  end
  subgraph al_03_07["al.03.07 Многочлени від кількох змінних"]
    al_03_07_def_mv_algebra["озн.: Означення"]:::def
    al_03_07_def_homogeneous["озн.: Однорідність і степінь"]:::def
    al_03_07_prop_domain["теорема: Пропозиція 1"]:::thm
    al_03_07_thm_functions["теорема: Теорема 1"]:::thm
    al_03_07_cor_dense["теорема: Наслідок"]:::thm
    al_03_07_def_lex["озн.: Лексикографічний порядок"]:::def
    al_03_07_prop_lex["теорема: Пропозиція 2"]:::thm
    al_03_07_prop_leading["теорема: Пропозиція 3"]:::thm
  end
  subgraph al_03_08["al.03.08 Симетричні многочлени"]
    al_03_08_def_symmetric["озн.: Означення 1"]:::def
    al_03_08_thm_fundamental["теорема: Теорема 1"]:::thm
    al_03_08_lem_1["теорема: Лема 1"]:::thm
    al_03_08_lem_2["теорема: Лема 2"]:::thm
    al_03_08_thm_roots["теорема: Формула"]:::thm
  end
  subgraph al_03_09["al.03.09 Кубічні рівняння"]
    al_03_09_def_discriminant["озн.: Означення"]:::def
    al_03_09_cor_multiple["теорема: Наслідок"]:::thm
    al_03_09_thm_eq28["теорема: Формула"]:::thm
    al_03_09_thm_lagrange["теорема: Резольвенти Лагранжа"]:::thm
  end
  subgraph al_03_10["al.03.10 Поле раціональних дробів"]
    al_03_10_def_quot["озн.: Поле відношень"]:::def
    al_03_10_prop_reduced["теорема: Пропозиція 1"]:::thm
    al_03_10_prop_integer_part["теорема: Пропозиція 2"]:::thm
    al_03_10_prop_coprime["теорема: Пропозиція 3"]:::thm
    al_03_10_def_simple["озн.: Означення 1"]:::def
    al_03_10_thm_partial["теорема: Теорема 1"]:::thm
  end
  subgraph al_04_01["al.04.01 Означення й приклади"]
    al_04_01_def_transformation_group["озн.: Означення 1"]:::def
    al_04_01_def_group["озн.: Означення 2"]:::def
    al_04_01_prop_group_basics["теорема: Наслідки аксіом"]:::thm
    al_04_01_def_subgroup["озн.: Означення 3"]:::def
    al_04_01_thm_o2["теорема: Опис"]:::thm
  end
  subgraph al_04_02["al.04.02 Групи в геометрії й фізиці"]
    al_04_02_def_figure_equivalence["озн.: Рівність фігур щодо групи"]:::def
    al_04_02_prop_figure_equivalence["твердж.: Рівність фігур — еквівалентність"]:::prop
    al_04_02_def_transitive["озн.: Означення 1"]:::def
    al_04_02_prop_conj["твердж.: Формула"]:::prop
    al_04_02_thm_trans_g["теорема: Пропозиція 1"]:::thm
    al_04_02_def_affine_group["озн.: Повна афінна група"]:::def
    al_04_02_thm_motions["теорема: Пропозиція 2"]:::thm
    al_04_02_cor_euclid_affine["наслідок: Наслідок"]:::cor
    al_04_02_def_galilei["озн.: Група Галілея"]:::def
    al_04_02_def_poincare["озн.: Група Пуанкаре"]:::def
    al_04_02_prop_lorentz_boost["твердж.: Бусти Лоренца"]:::prop
  end
  subgraph al_04_03["al.04.03 Циклічні групи"]
    al_04_03_prop_exp_law["твердж.: Формула"]:::prop
    al_04_03_def_order["озн.: Порядок елемента"]:::def
    al_04_03_thm_order["теорема: Пропозиція 1"]:::thm
    al_04_03_thm_order_power["теорема: Пропозиція 2"]:::thm
    al_04_03_def_cyclic["озн.: Означення 1"]:::def
    al_04_03_thm_generators["теорема: Пропозиція 3"]:::thm
    al_04_03_thm_classification["теорема: Теорема 1"]:::thm
    al_04_03_thm_subgroups["теорема: Теорема 2"]:::thm
  end
  subgraph al_04_04["al.04.04 Системи твірних"]
    al_04_04_def_generated["озн.: Формула"]:::def
    al_04_04_prop_generated["твердж.: — найменша підгрупа, що містить"]:::prop
    al_04_04_thm_transpositions["теорема: Теорема 1"]:::thm
    al_04_04_thm_elementary["теорема: Теорема 2"]:::thm
  end
  subgraph al_04_05["al.04.05 Розбиття на суміжні класи"]
    al_04_05_def_coset["озн.: Порівнянність за модулем підгрупи; суміжні класи"]:::def
    al_04_05_thm_lagrange["теорема: Теорема 1"]:::thm
    al_04_05_cor_lagrange["наслідок: Наслідки 1–4"]:::cor
    al_04_05_thm_euler["теорема: Теорема Ейлера"]:::thm
    al_04_05_def_orbit["озн.: Орбіта; стабілізатор"]:::def
    al_04_05_thm_orbit_stabilizer["теорема: Теорема 2 і наслідок"]:::thm
    al_04_05_def_normal["озн.: Нормальна підгрупа"]:::def
    al_04_05_thm_normal["теорема: Теорема 3"]:::thm
  end
  subgraph al_04_06["al.04.06 Гомоморфізми"]
    al_04_06_def_hom["озн.: Гомоморфізм; образ; ядро"]:::def
    al_04_06_prop_hom["твердж.: Властивості 1)–5)"]:::prop
    al_04_06_def_sign["озн.: Знак підстановки"]:::def
    al_04_06_thm_sign["теорема: Приклад 6: — гомоморфізм"]:::thm
    al_04_06_prop_sign_cycles["твердж.: Задача 1: знак через цикли"]:::prop
    al_04_06_thm_first_iso["теорема: Теорема 1"]:::thm
    al_04_06_thm_sym_perm["теорема: Приклади 14, 15, 19: симетрії й підстановки"]:::thm
  end
  subgraph al_05_01["al.05.01 Підпростори"]
    al_05_01_def_compatible["озн.: Означення 1"]:::def
    al_05_01_def_sum["озн.: Означення 2"]:::def
    al_05_01_thm_1["теорема: Теорема 1"]:::thm
    al_05_01_cor_grassmann["теорема: Наслідок"]:::thm
    al_05_01_def_independent["озн.: Означення 3"]:::def
    al_05_01_def_sum_k["озн.: Означення 4"]:::def
    al_05_01_prop_1["теорема: Пропозиція 1"]:::thm
    al_05_01_def_direct_sum["озн.: Означення 5"]:::def
    al_05_01_def_grading["озн.: Градуювання"]:::def
  end
  subgraph al_05_02["al.05.02 Лінійні відображення"]
    al_05_02_def_linear["озн.: Означення 1"]:::def
    al_05_02_prop_basis["теорема: Лінійне відображення задається образами базису"]:::thm
    al_05_02_def_matrix["озн.: Матриця відображення"]:::def
    al_05_02_def_ker_im["озн.: Образ і ядро"]:::def
    al_05_02_thm_1["теорема: Теорема 1"]:::thm
    al_05_02_thm_2["теорема: Теорема 2"]:::thm
    al_05_02_prop_operations["теорема: Операції"]:::thm
    al_05_02_thm_product["теорема: Матриця добутку"]:::thm
    al_05_02_prop_inverse["теорема: Обернене відображення"]:::thm
  end
  subgraph al_05_03["al.05.03 Спряжений простір"]
    al_05_03_def_linear_function["озн.: Означення 1"]:::def
    al_05_03_prop_coefficients["теорема: Формула"]:::thm
    al_05_03_def_dual["озн.: Означення 2"]:::def
    al_05_03_def_dual_basis["озн.: Спряжений базис"]:::def
    al_05_03_thm_1["теорема: Теорема 1"]:::thm
    al_05_03_cor_1["теорема: Наслідок"]:::thm
    al_05_03_def_annihilator["озн.: Означення 3"]:::def
    al_05_03_thm_2["теорема: Теорема 2"]:::thm
    al_05_03_thm_3["теорема: Теорема 3"]:::thm
    al_05_03_thm_4["теорема: Наслідок і теорема 4"]:::thm
  end
  subgraph al_05_04["al.05.04 Білінійні й квадратичні функції"]
    al_05_04_def_bilinear["озн.: Означення 1"]:::def
    al_05_04_prop_matrix["твердж.: Матриця і заміна базису"]:::prop
    al_05_04_def_kernel["озн.: Означення 2 і формула"]:::def
    al_05_04_def_quadratic["озн.: Означення 3–4, поляризація"]:::def
    al_05_04_def_orth["озн.: Означення 5–6"]:::def
    al_05_04_prop_1["теорема: Пропозиція 1"]:::thm
    al_05_04_prop_2["теорема: Пропозиція 2"]:::thm
    al_05_04_thm_1["теорема: Теорема 1"]:::thm
    al_05_04_thm_2["теорема: Теорема 2"]:::thm
    al_05_04_def_pd["озн.: Означення 7"]:::def
    al_05_04_thm_3["теорема: Теорема 3 і закон інерції"]:::thm
    al_05_04_thm_4["теорема: Теорема 4 і наслідок"]:::thm
    al_05_04_lemma_1["теорема: Лема 1"]:::thm
    al_05_04_thm_5["теорема: Теорема 5"]:::thm
    al_05_04_thm_6["теорема: Теорема 6 і наслідок"]:::thm
  end
  subgraph al_05_05["al.05.05 Евклідів простір"]
    al_05_05_def_euclidean["озн.: Означення 1"]:::def
    al_05_05_prop_1["теорема: Пропозиція 1"]:::thm
    al_05_05_def_angle["озн.: Кут"]:::def
    al_05_05_thm_1["теорема: Означення 2 і теорема 1"]:::thm
    al_05_05_def_orthonormal["озн.: Означення 3–4"]:::def
    al_05_05_thm_projection["теорема: Розклад і формули проєкції"]:::thm
    al_05_05_thm_qr["теорема: Задача 2 Вінберга"]:::thm
    al_05_05_thm_2["теорема: Теорема 2"]:::thm
    al_05_05_thm_3["теорема: Теорема 3"]:::thm
    al_05_05_def_volume["озн.: Означення 5"]:::def
    al_05_05_thm_4_5["теорема: Теореми 4–5"]:::thm
    al_05_05_thm_6["теорема: Означення 6 і теорема 6"]:::thm
  end
  subgraph al_05_06["al.05.06 Ермітові простори"]
    al_05_06_def_sesq["озн.: Означення 1"]:::def
    al_05_06_prop_matrix["твердж.: Матриця і заміна базису"]:::prop
    al_05_06_def_hermitian["озн.: Ермітові й косоермітові функції"]:::def
    al_05_06_thm_polarization["теорема: Поляризація"]:::thm
    al_05_06_thm_normal_form["теорема: Нормальний вигляд і закон інерції"]:::thm
    al_05_06_thm_jacobi["теорема: Метод Якобі і критерій Сильвестра"]:::thm
    al_05_06_def_hermitian_space["озн.: Ермітів простір"]:::def
    al_05_06_thm_cb["теорема: Коші — Буняковський і трикутник"]:::thm
    al_05_06_def_unitary["озн.: Ортонормований базис, унітарні матриці"]:::def
    al_05_06_thm_projection["теорема: Проєкція"]:::thm
  end
  subgraph al_06_01["al.06.01 Матриця лінійного оператора"]
    al_06_01_def_operator["озн.: Означення 1"]:::def
    al_06_01_def_matrix["озн.: Означення 2"]:::def
    al_06_01_thm_matrix_determines["теорема: Оператор визначається матрицею; координати образу"]:::thm
    al_06_01_thm_5["теорема: Формула"]:::thm
    al_06_01_def_invariant["озн.: Означення 3"]:::def
    al_06_01_thm_blocks["теорема: Блочний вигляд –"]:::thm
    al_06_01_thm_algebra["теорема: Алгебра, група, ранг і визначник оператора"]:::thm
  end
  subgraph al_06_02["al.06.02 Власні вектори"]
    al_06_02_def_eigen["озн.: Означення 1"]:::def
    al_06_02_def_charpoly["озн.: Означення 2"]:::def
    al_06_02_thm_minors["теорема: Задача 1 Вінберга"]:::thm
    al_06_02_thm_1["теорема: Теорема 1 і наслідок"]:::thm
    al_06_02_def_complexification["озн.: Комплексифікація"]:::def
    al_06_02_prop_1["теорема: Пропозиція 1"]:::thm
    al_06_02_thm_2["теорема: Теорема 2"]:::thm
    al_06_02_thm_3["теорема: Теорема 3 і наслідок"]:::thm
    al_06_02_prop_2["теорема: Пропозиція 2 і наслідок"]:::thm
    al_06_02_thm_4["теорема: Теорема 4"]:::thm
  end
  subgraph al_06_03["al.06.03 Лінійні оператори й білінійні функції в евклідовому просторі"]
    al_06_03_def_phi_a["озн.: Оператор як білінійна функція"]:::def
    al_06_03_def_adjoint["озн.: Спряжений оператор"]:::def
    al_06_03_def_types["озн.: Три типи операторів"]:::def
    al_06_03_prop_1["теорема: Пропозиція 1"]:::thm
    al_06_03_thm_1["теорема: Теорема 1"]:::thm
    al_06_03_cor_1["теорема: Наслідок 1"]:::thm
    al_06_03_cor_2["теорема: Наслідок 2"]:::thm
    al_06_03_prop_2["теорема: Пропозиція 2"]:::thm
    al_06_03_thm_2["теорема: Теорема 2"]:::thm
    al_06_03_thm_3["теорема: Теорема 3"]:::thm
    al_06_03_thm_problem_1["теорема: Задача 1 Вінберга"]:::thm
    al_06_03_prop_3["теорема: Пропозиція 3"]:::thm
    al_06_03_thm_4["теорема: Теорема 4"]:::thm
    al_06_03_thm_problem_2["теорема: Задача 2 Вінберга"]:::thm
    al_06_03_def_hermitian_ops["озн.: Оператори в ермітовому просторі"]:::def
    al_06_03_def_complex_euclid["озн.: Комплексифікація евклідового простору"]:::def
  end
  subgraph al_06_04["al.06.04 Жорданова форма"]
    al_06_04_def_root["озн.: Означення 1"]:::def
    al_06_04_def_root_subspace["озн.: Кореневий підпростір"]:::def
    al_06_04_thm_problem_1["теорема: Задача 1 Вінберга"]:::thm
    al_06_04_prop_1["теорема: Пропозиція 1"]:::thm
    al_06_04_prop_2["теорема: Пропозиція 2"]:::thm
    al_06_04_thm_1["теорема: Теорема 1"]:::thm
    al_06_04_def_nilpotent["озн.: Означення 2"]:::def
    al_06_04_prop_3["теорема: Пропозиція 3"]:::thm
    al_06_04_def_cyclic["озн.: Означення 3"]:::def
    al_06_04_prop_4["теорема: Пропозиція 4"]:::thm
    al_06_04_thm_2["теорема: Теорема 2"]:::thm
    al_06_04_def_jordan["озн.: Означення 4"]:::def
    al_06_04_thm_3["теорема: Теорема 3 і наслідок"]:::thm
    al_06_04_thm_problems_2_3["теорема: Задачі 2–3 Вінберга"]:::thm
  end
  subgraph al_06_05["al.06.05 Функції від лінійного оператора"]
    al_06_05_def_minpoly["озн.: Анулюючий і мінімальний многочлени"]:::def
    al_06_05_lemma_1["теорема: Лема 1"]:::thm
    al_06_05_thm_1["теорема: Теорема 1 і наслідки 1–3"]:::thm
    al_06_05_prop_1["теорема: Пропозиція 1"]:::thm
    al_06_05_def_norm["озн.: Означення 1–2"]:::def
    al_06_05_prop_2["теорема: Пропозиція 2"]:::thm
    al_06_05_prop_3_4["теорема: Означення 3, пропозиції 3–4"]:::thm
    al_06_05_prop_5["озн.: Означення 4 і пропозиція 5"]:::def
    al_06_05_thm_2["теорема: Теорема 2"]:::thm
    al_06_05_thm_3["теорема: Теорема 3"]:::thm
    al_06_05_thm_4["теорема: Теорема 4 і група"]:::thm
    al_06_05_thm_5["теорема: Теорема 5"]:::thm
  end
  subgraph al_07_01["al.07.01 Афінні простори"]
    al_07_01_def_1["озн.: Означення 1"]:::def
    al_07_01_def_2["озн.: Означення 2"]:::def
    al_07_01_thm_1["теорема: Теорема 1"]:::thm
    al_07_01_thm_2["теорема: Теорема 2"]:::thm
    al_07_01_thm_3["теорема: Теорема 3"]:::thm
    al_07_01_def_parallel["озн.: Паралельні й мимобіжні площини"]:::def
    al_07_01_def_barycentric["озн.: Барицентрична комбінація"]:::def
    al_07_01_thm_4["теорема: Теорема 4"]:::thm
  end
  subgraph al_07_02["al.07.02 Афінні відображення"]
    al_07_02_def_1["озн.: Означення 1"]:::def
    al_07_02_prop_1["теорема: Пропозиція 1"]:::thm
    al_07_02_prop_2["теорема: Пропозиція 2"]:::thm
    al_07_02_cor_prop_2["теорема: Наслідок"]:::thm
    al_07_02_prop_3["теорема: Пропозиція 3"]:::thm
    al_07_02_def_2["озн.: Означення 2"]:::def
    al_07_02_prop_4["теорема: Пропозиція 4"]:::thm
    al_07_02_prop_5["теорема: Пропозиція 5"]:::thm
    al_07_02_thm_1["теорема: Теорема 1"]:::thm
    al_07_02_def_ratio["озн.: Просте відношення"]:::def
    al_07_02_thm_ratio["теорема: Інваріантність простого відношення"]:::thm
  end
  subgraph al_07_03["al.07.03 Опуклі множини"]
    al_07_03_def_1["озн.: Означення 1–3"]:::def
    al_07_03_prop_1["теорема: Пропозиція 1"]:::thm
    al_07_03_prop_2["теорема: Пропозиція 2"]:::thm
    al_07_03_def_simplex["озн.: Симплекс"]:::def
    al_07_03_prop_3["теорема: Пропозиція 3"]:::thm
    al_07_03_prop_4["теорема: Пропозиція 4"]:::thm
    al_07_03_cor_1["теорема: Наслідки 1–2"]:::thm
    al_07_03_def_4["озн.: Означення 4"]:::def
    al_07_03_prop_5["теорема: Пропозиція 5"]:::thm
    al_07_03_thm_1["теорема: Теорема 1"]:::thm
    al_07_03_thm_2["теорема: Теорема 2"]:::thm
    al_07_03_def_5["озн.: Означення 5"]:::def
    al_07_03_def_6["озн.: Означення 6"]:::def
    al_07_03_thm_3["теорема: Теорема 3"]:::thm
    al_07_03_thm_4["теорема: Теорема 4"]:::thm
    al_07_03_def_7["озн.: Означення 7"]:::def
    al_07_03_thm_5["теорема: Теорема 5"]:::thm
    al_07_03_prop_6["теорема: Пропозиція 6"]:::thm
    al_07_03_thm_6["теорема: Теорема 6"]:::thm
  end
  subgraph al_07_04["al.07.04 Евклідові афінні простори"]
    al_07_04_def_1["озн.: Означення 1"]:::def
    al_07_04_thm_perp["теорема: Відстань до площини"]:::thm
    al_07_04_thm_problem_1["теорема: Задача 1 Вінберга"]:::thm
    al_07_04_def_2["озн.: Означення 2"]:::def
    al_07_04_rem_1["теорема: Зауваження 1"]:::thm
    al_07_04_thm_problem_2["теорема: Задача 2 Вінберга"]:::thm
    al_07_04_thm_1["теорема: Теорема 1"]:::thm
    al_07_04_thm_problem_3["теорема: Задача 3 Вінберга"]:::thm
    al_07_04_prop_1["теорема: Пропозиція 1"]:::thm
    al_07_04_thm_problem_4["теорема: Задача 4 Вінберга"]:::thm
    al_07_04_def_sym["озн.: Група симетрій"]:::def
    al_07_04_def_3["озн.: Означення 3"]:::def
    al_07_04_thm_problem_5["теорема: Задача 5 Вінберга"]:::thm
    al_07_04_def_pseudo["озн.: Псевдоевклідів простір"]:::def
    al_07_04_thm_problem_6["теорема: Задача 6 Вінберга"]:::thm
    al_07_04_thm_problem_7["теорема: Задача 7 Вінберга"]:::thm
  end
  subgraph al_07_05["al.07.05 Квадрики"]
    al_07_05_def_1["озн.: Означення 1"]:::def
    al_07_05_lem_1["теорема: Лема 1"]:::thm
    al_07_05_def_2["озн.: Означення 2"]:::def
    al_07_05_def_3["озн.: Означення 3"]:::def
    al_07_05_def_4["озн.: Означення 4"]:::def
    al_07_05_prop_1["теорема: Пропозиція 1"]:::thm
    al_07_05_prop_2["теорема: Пропозиція 2"]:::thm
    al_07_05_prop_3["теорема: Пропозиція 3"]:::thm
    al_07_05_thm_1["теорема: Теорема 1"]:::thm
    al_07_05_cor_1["теорема: Наслідки 1–2"]:::thm
    al_07_05_def_ker["озн.: Ядро афінно-квадратичної функції"]:::def
    al_07_05_prop_4["теорема: Пропозиція 4"]:::thm
    al_07_05_prop_5["теорема: Пропозиція 5"]:::thm
    al_07_05_thm_classification["теорема: Класифікація при"]:::thm
    al_07_05_thm_2["теорема: Теорема 2"]:::thm
    al_07_05_thm_problem_1["теорема: Задача 1"]:::thm
    al_07_05_thm_problem_2["теорема: Задача 2"]:::thm
    al_07_05_prop_6["теорема: Пропозиція 6"]:::thm
    al_07_05_cor_prop_6["теорема: Наслідок"]:::thm
  end
  subgraph al_07_06["al.07.06 Проективні простори"]
    al_07_06_def_1["озн.: Означення 1"]:::def
    al_07_06_def_2["озн.: Означення 2"]:::def
    al_07_06_def_coords["озн.: Стандартні карти"]:::def
    al_07_06_thm_task1["теорема: Задача 1 Вінберга"]:::thm
    al_07_06_thm_1["теорема: Теорема 1"]:::thm
    al_07_06_thm_2["теорема: Теорема 2"]:::thm
    al_07_06_def_3["озн.: Означення 3"]:::def
    al_07_06_lem_1["теорема: Лема 1"]:::thm
    al_07_06_eq_39["теорема: Формули –"]:::thm
    al_07_06_lem_2["теорема: Лема 2"]:::thm
    al_07_06_thm_task3["теорема: Задача 3 Вінберга"]:::thm
    al_07_06_def_general["озн.: Загальне положення"]:::def
    al_07_06_thm_3["теорема: Теорема 3"]:::thm
    al_07_06_def_cross["озн.: Двійне відношення"]:::def
    al_07_06_thm_task4["теорема: Задача 4 Вінберга"]:::thm
    al_07_06_def_4["озн.: Означення 4"]:::def
    al_07_06_eq_43["теорема: Рівняння –"]:::thm
    al_07_06_thm_task6["теорема: Задача 6 Вінберга"]:::thm
    al_07_06_thm_normal["теорема: Нормальний вигляд"]:::thm
    al_07_06_thm_4["теорема: Теорема 4"]:::thm
    al_07_06_thm_5["теорема: Теорема 5"]:::thm
    al_07_06_thm_task7["теорема: Задача 7 Вінберга"]:::thm
    al_07_06_thm_task8["теорема: Задача 8 Вінберга"]:::thm
  end
  subgraph al_08_01["al.08.01 Тензорний добуток векторних просторів"]
    al_08_01_def_multilinear["озн.: Полілінійне відображення"]:::def
    al_08_01_prop_1["теорема: Пропозиція 1"]:::thm
    al_08_01_def_1["озн.: Означення 1"]:::def
    al_08_01_thm_hom["теорема: Приклади 2–3"]:::thm
    al_08_01_prop_2["теорема: Пропозиція 2"]:::thm
    al_08_01_def_decomposable["озн.: Розкладний елемент"]:::def
    al_08_01_thm_problem_1["теорема: Задача 1 Вінберга"]:::thm
    al_08_01_thm_problem_2["теорема: Задача 2 Вінберга"]:::thm
    al_08_01_def_extension["озн.: Розширення поля"]:::def
    al_08_01_thm_canonical["теорема: Комутативність, асоціативність, спряження"]:::thm
    al_08_01_def_operators["озн.: Добуток операторів"]:::def
    al_08_01_thm_trace_det["теорема: Слід, визначник, власні значення"]:::thm
    al_08_01_thm_problem_5["теорема: Задача 5 Вінберга"]:::thm
  end
  subgraph al_08_02["al.08.02 Тензорна алгебра векторного простору"]
    al_08_02_def_tensor["озн.: Тензор типу"]:::def
    al_08_02_def_multiplication["озн.: Множення тензорів"]:::def
    al_08_02_def_contraction["озн.: Згортка"]:::def
    al_08_02_thm_contractions["теорема: Приклади 2–5"]:::thm
    al_08_02_prop_coordinates["твердж.: Операції в координатах"]:::prop
    al_08_02_thm_transformation["теорема: Закон перетворення"]:::thm
    al_08_02_def_metric["озн.: Метричний тензор, спуск і підйом індексу"]:::def
    al_08_02_def_external_sum["озн.: Зовнішня пряма сума"]:::def
    al_08_02_def_tensor_algebra["озн.: Тензорна алгебра"]:::def
    al_08_02_thm_34["теорема: Множення полілінійних функцій"]:::thm
    al_08_02_thm_universal["теорема: Універсальність тензорної алгебри"]:::thm
  end
  subgraph al_08_03["al.08.03 Симетрична алгебра"]
    al_08_03_def_symmetric_map["озн.: Симетричне полілінійне відображення"]:::def
    al_08_03_def_symmetric_power["озн.: Симетричний степінь"]:::def
    al_08_03_prop_correct["твердж.: Коректність і розмірність"]:::prop
    al_08_03_prop_1["теорема: Пропозиція 1"]:::thm
    al_08_03_def_symmetric_algebra["озн.: Симетрична алгебра"]:::def
    al_08_03_thm_polynomials["теорема: як алгебра многочленів"]:::thm
    al_08_03_def_sym["озн.: Симетричний тензор, симетрування"]:::def
    al_08_03_thm_projector["теорема: — проєктор на"]:::thm
    al_08_03_prop_2["теорема: Пропозиція 2"]:::thm
    al_08_03_prop_3["теорема: Пропозиція 3. Поляризація"]:::thm
    al_08_03_thm_50["теорема: Формули –"]:::thm
    al_08_03_def_power_operator["озн.: def-power-operator"]:::def
    al_08_03_thm_53["теорема: Приклад 2 і задача 1"]:::thm
  end
  subgraph al_08_04["al.08.04 Алгебра Грассмана"]
    al_08_04_def_skew["озн.: Кососиметричне полілінійне відображення"]:::def
    al_08_04_def_exterior_power["озн.: Зовнішній степінь"]:::def
    al_08_04_prop_1["теорема: Коректність, розмірність і універсальність"]:::thm
    al_08_04_def_exterior_algebra["озн.: Алгебра Грассмана"]:::def
    al_08_04_thm_super["теорема: Суперкомутативність"]:::thm
    al_08_04_def_alt["озн.: Альтернування"]:::def
    al_08_04_prop_2["теорема: Пропозиція 2"]:::thm
    al_08_04_thm_60["теорема: Зовнішній добуток функцій"]:::thm
    al_08_04_thm_1["теорема: Теорема 1"]:::thm
    al_08_04_prop_annihilator["твердж.: Критерій розкладності"]:::prop
    al_08_04_thm_63["теорема: Мінори як координати"]:::thm
    al_08_04_thm_2["теорема: Теорема 2. Співвідношення Плюккера"]:::thm
    al_08_04_thm_operator["теорема: Функторіальність, визначник, слід"]:::thm
    al_08_04_def_pfaffian["озн.: Пфаффіан"]:::def
    al_08_04_thm_3["теорема: Теорема 3"]:::thm
  end
  subgraph al_09_01["al.09.01 Скінченнопороджені абелеві групи"]
    al_09_01_def_free["озн.: Твірні, незалежність, базис; означення 1"]:::def
    al_09_01_thm_1["теорема: Теорема 1"]:::thm
    al_09_01_thm_2["теорема: Теорема 2"]:::thm
    al_09_01_thm_3["теорема: Теорема 3"]:::thm
    al_09_01_def_lattice["озн.: Решітка; дискретна підмножина"]:::def
    al_09_01_thm_4["теорема: Теорема 4"]:::thm
    al_09_01_def_elementary["озн.: Цілі елементарні перетворення"]:::def
    al_09_01_prop_1["твердж.: Пропозиція 1"]:::prop
    al_09_01_thm_minors["теорема: Задача 3 і зауваження 2"]:::thm
    al_09_01_thm_5["теорема: Теорема 5"]:::thm
    al_09_01_prop_index["твердж.: Задачі 4–5: індекс підгрупи"]:::prop
    al_09_01_def_sum["озн.: Пряма сума"]:::def
    al_09_01_prop_2["твердж.: Пропозиція 2"]:::prop
    al_09_01_prop_crt_general["твердж.: Задача 8: загальні модулі"]:::prop
    al_09_01_def_torsion["озн.: Примарна група; кручення"]:::def
    al_09_01_thm_6["теорема: Теорема 6"]:::thm
    al_09_01_prop_3["твердж.: Означення 7, пропозиція 3 і наслідок"]:::prop
    al_09_01_thm_7["теорема: Теорема 7"]:::thm
    al_09_01_prop_units["твердж.: Задачі 11–12"]:::prop
    al_09_01_prop_x4["твердж.: Задача 13"]:::prop
  end
  subgraph al_09_02["al.09.02 Ідеали й факторкільця"]
    al_09_02_def_ideal["озн.: Ідеал"]:::def
    al_09_02_prop_1["теорема: Пропозиція 1"]:::thm
    al_09_02_def_quotient["озн.: Факторкільце"]:::def
    al_09_02_thm_1["теорема: Теорема 1"]:::thm
    al_09_02_def_sum["озн.: Означення 1–2"]:::def
    al_09_02_prop_units_n["твердж.: Задачі 1–2 Вінберга"]:::prop
    al_09_02_def_pid["озн.: Означення 3"]:::def
    al_09_02_thm_2["теорема: Теорема 2"]:::thm
    al_09_02_thm_3["теорема: Теорема 3"]:::thm
    al_09_02_thm_4["теорема: Теорема 4"]:::thm
    al_09_02_thm_gauss["теорема: Приклад 13"]:::thm
    al_09_02_thm_two_squares["теорема: Задачі 4–5 Вінберга"]:::thm
    al_09_02_thm_5["теорема: Теорема 5"]:::thm
    al_09_02_prop_fourier["твердж.: Теорема про згортку"]:::prop
  end
  subgraph al_09_03["al.09.03 Модулі над кільцями головних ідеалів"]
    al_09_03_def_module["озн.: Означення 1"]:::def
    al_09_03_def_quotient_module["озн.: Фактормодуль, гомоморфізм"]:::def
    al_09_03_thm_1["теорема: Теорема 1"]:::thm
    al_09_03_def_cyclic["озн.: Циклічний модуль, анулятор"]:::def
    al_09_03_thm_2["теорема: Теорема 2"]:::thm
    al_09_03_def_free["озн.: Базис, вільний модуль"]:::def
    al_09_03_thm_3["теорема: Теорема 3"]:::thm
    al_09_03_thm_4["теорема: Теорема 4"]:::thm
    al_09_03_def_primary["озн.: Означення 2"]:::def
    al_09_03_thm_5["теорема: Теорема 5"]:::thm
    al_09_03_thm_6["теорема: Теорема 6"]:::thm
    al_09_03_thm_problems_1_2["теорема: Задачі 1–2 Вінберга"]:::thm
    al_09_03_prop_relation["твердж.: Як обчислити інваріантні множники"]:::prop
    al_09_03_prop_real["твердж.: Задача 3 Вінберга"]:::prop
  end
  subgraph al_09_04["al.09.04 Нетерові кільця"]
    al_09_04_def_noetherian["озн.: Означення 1"]:::def
    al_09_04_prop_1["теорема: Пропозиція 1"]:::thm
    al_09_04_thm_1["теорема: Теорема 1"]:::thm
    al_09_04_thm_2["теорема: Теорема 2"]:::thm
    al_09_04_cor_2["теорема: Наслідки 1–2, зауваження 2"]:::thm
    al_09_04_def_groebner["озн.: Старший моном, базис Ґребнера"]:::def
    al_09_04_prop_groebner["твердж.: Що дає такий базис"]:::prop
    al_09_04_def_radical["озн.: Нільпотенти, радикал"]:::def
    al_09_04_def_prime["озн.: Означення 2; максимальний ідеал"]:::def
    al_09_04_prop_2["теорема: Пропозиція 2 і наслідок"]:::thm
    al_09_04_thm_3["теорема: Теорема 3"]:::thm
  end
  subgraph al_09_05["al.09.05 Алгебраїчні розширення"]
    al_09_05_def_finite["озн.: Означення 1"]:::def
    al_09_05_thm_1["теорема: Теорема 1"]:::thm
    al_09_05_def_minimal["озн.: Мінімальний многочлен, степінь елемента"]:::def
    al_09_05_thm_2["теорема: Теорема 2"]:::thm
    al_09_05_thm_3["теорема: Теорема 3"]:::thm
    al_09_05_thm_5["теорема: Теореми 4–5"]:::thm
    al_09_05_prop_sum["твердж.: Як знайти многочлен для"]:::prop
    al_09_05_def_splitting["озн.: Означення 2"]:::def
    al_09_05_thm_6["теорема: Теорема 6"]:::thm
    al_09_05_thm_7["теорема: Теорема 7"]:::thm
    al_09_05_def_trace["озн.: Слід елемента"]:::def
    al_09_05_def_integral["озн.: Цілий елемент; означення 3"]:::def
    al_09_05_thm_8_11["теорема: Теореми 8–11"]:::thm
    al_09_05_def_normal["озн.: Нормальне кільце"]:::def
    al_09_05_thm_12["теорема: Теорема 12"]:::thm
    al_09_05_thm_integers["теорема: Кільце цілих; задачі 2–3"]:::thm
  end
  subgraph al_09_06["al.09.06 Скінченнопороджені алгебри й афінні алгебраїчні многовиди"]
    al_09_06_def_transcendence["озн.: Означення 1"]:::def
    al_09_06_prop_1_2["твердж.: Пропозиції 1–2, наслідок"]:::prop
    al_09_06_prop_3["твердж.: Пропозиція 3"]:::prop
    al_09_06_thm_1["теорема: Теорема 1"]:::thm
    al_09_06_thm_2["теорема: Теорема 2"]:::thm
    al_09_06_thm_3["теорема: Теорема 3 і наслідок"]:::thm
    al_09_06_thm_4["теорема: Теорема 4"]:::thm
    al_09_06_prop_points["твердж.: Точки ↔ гомоморфізми"]:::prop
    al_09_06_thm_5["теорема: Теорема 5"]:::thm
    al_09_06_cor_certificate["теорема: Наслідок"]:::thm
    al_09_06_def_variety["озн.: Означення 2; алгебра многочленів на"]:::def
    al_09_06_prop_dictionary["твердж.: Словник"]:::prop
    al_09_06_def_zariski["озн.: Топологія Зариського; означення 3–4"]:::def
    al_09_06_thm_6["теорема: Теорема 6"]:::thm
    al_09_06_prop_4["твердж.: Пропозиція 4"]:::prop
    al_09_06_def_dimension["озн.: Означення 5"]:::def
    al_09_06_thm_7["теорема: Теорема 7"]:::thm
  end
  subgraph al_09_07["al.09.07 Розклад на прості множники"]
    al_09_07_thm_1["теорема: Теорема 1"]:::thm
    al_09_07_thm_2["теорема: Теорема 2"]:::thm
    al_09_07_def_factorial["озн.: Означення 1"]:::def
    al_09_07_thm_3["теорема: Теорема 3"]:::thm
    al_09_07_lemma_1["лема: Лема 1"]:::lemma
    al_09_07_thm_4["теорема: Теорема 4 і наслідок"]:::thm
    al_09_07_lemma_2["лема: Лема 2"]:::lemma
    al_09_07_thm_5["теорема: Теорема 5"]:::thm
    al_09_07_def_valuation["озн.: Нормування, прості дивізори"]:::def
    al_09_07_thm_6["теорема: Теорема 6, лема 3, наслідки"]:::thm
    al_09_07_thm_dedekind["теорема: Єдиність розкладу ідеалів"]:::thm
  end
  subgraph al_10_01["al.10.01 Прямі й напівпрямі добутки"]
    al_10_01_def_direct["озн.: Означення 1–2"]:::def
    al_10_01_lemma_1["лема: Лема 1"]:::lemma
    al_10_01_prop_1["теорема: Пропозиція 1"]:::thm
    al_10_01_def_aut["озн.: Автоморфізми, центр"]:::def
    al_10_01_thm_inner["теорема: Внутрішні автоморфізми"]:::thm
    al_10_01_def_semidirect["озн.: Означення 4"]:::def
    al_10_01_thm_external["теорема: Зовнішній напівпрямий добуток"]:::thm
  end
  subgraph al_10_02["al.10.02 Комутант"]
    al_10_02_def_commutator["озн.: Комутатор, комутант"]:::def
    al_10_02_prop_basic["твердж.: Властивості"]:::prop
    al_10_02_thm_1["теорема: Теорема 1"]:::thm
    al_10_02_prop_1["твердж.: Речення 1"]:::prop
    al_10_02_prop_2["твердж.: Речення 2"]:::prop
    al_10_02_def_solvable["озн.: Розв'язна група"]:::def
    al_10_02_prop_solvable["твердж.: Успадкування"]:::prop
  end
  subgraph al_10_03["al.10.03 Дії"]
    al_10_03_def_action["озн.: Дія"]:::def
    al_10_03_prop_functions["твердж.: Дія на функціях"]:::prop
    al_10_03_def_orbits["озн.: Орбіта, транзитивність, спряжені елементи"]:::def
    al_10_03_def_stabilizer["озн.: Стабілізатор; ізоморфізм дій"]:::def
    al_10_03_thm_1["теорема: Теорема 1 і наслідки"]:::thm
    al_10_03_lem_burnside["лема: Задача 2 автора: формула Бернсайда"]:::lemma
    al_10_03_def_centralizer["озн.: Централізатор, нормалізатор"]:::def
  end
  subgraph al_10_04["al.10.04 Теореми Силова"]
    al_10_04_lem_count["лема: Лічба за модулем"]:::lemma
    al_10_04_thm_1["теорема: Теорема 1"]:::thm
    al_10_04_cor_1["наслідок: Наслідки 1 і 2"]:::cor
    al_10_04_def_sylow["озн.: Силовська -підгрупа"]:::def
    al_10_04_thm_2["теорема: Теорема 2"]:::thm
    al_10_04_thm_3["теорема: Теорема 3"]:::thm
    al_10_04_thm_4["теорема: Теорема 4"]:::thm
  end
  subgraph al_10_05["al.10.05 Прості групи"]
    al_10_05_def_simple["озн.: Означення 1"]:::def
    al_10_05_prop_abelian["твердж.: Абелеві атоми"]:::prop
    al_10_05_def_series["озн.: Композиційний ряд"]:::def
    al_10_05_thm_jordan_holder["теорема: Теорема Жордана — Гьольдера"]:::thm
    al_10_05_lem_1["лема: Лема 1"]:::lemma
    al_10_05_prop_1["теорема: Речення 1"]:::thm
    al_10_05_def_psl["озн.: def-psl"]:::def
    al_10_05_thm_so3["теорема: Простота"]:::thm
  end
  subgraph al_10_06["al.10.06 Розширення Галуа"]
    al_10_06_prop_1["твердж.: Речення 1"]:::prop
    al_10_06_thm_1["теорема: Теорема 1"]:::thm
    al_10_06_lem_1["лема: Лема 1"]:::lemma
    al_10_06_def_galois["озн.: Означення 1"]:::def
    al_10_06_def_separable["озн.: Сепарабельний многочлен"]:::def
    al_10_06_prop_2["твердж.: Речення 2 і 3"]:::prop
    al_10_06_thm_2["теорема: Теорема 2"]:::thm
  end
  subgraph al_10_07["al.10.07 Основна теорема теорії Галуа"]
    al_10_07_thm_1["теорема: Теорема 1"]:::thm
    al_10_07_def_radicals["озн.: Розв'язність у радикалах"]:::def
    al_10_07_thm_2["теорема: Теорема 2"]:::thm
    al_10_07_cor_general["наслідок: Загальне рівняння"]:::cor
    al_10_07_thm_3["теорема: Теорема 3"]:::thm
    al_10_07_thm_fta["теорема: Основна теорема алгебри ще раз"]:::thm
  end
  subgraph al_11_01["al.11.01 Інваріантні підпростори"]
    al_11_01_def_representation["озн.: Означення 1"]:::def
    al_11_01_def_morphism["озн.: Означення 2"]:::def
    al_11_01_prop_1["теорема: Пропозиція 1"]:::thm
    al_11_01_def_irreducible["озн.: Підпредставлення, факторпредставлення, незвідність"]:::def
    al_11_01_prop_2["теорема: Пропозиція 2"]:::thm
    al_11_01_ex_standard["теорема: Приклади 3–5"]:::thm
    al_11_01_thm_1["теорема: Теорема 1"]:::thm
    al_11_01_thm_schur["теорема: Теорема 2"]:::thm
    al_11_01_cor_schur["теорема: Наслідки 1–2"]:::thm
    al_11_01_def_completely_reducible["озн.: Означення 4"]:::def
    al_11_01_prop_3["теорема: Пропозиція 3"]:::thm
    al_11_01_thm_3["теорема: Теорема 3"]:::thm
    al_11_01_cor_sum["теорема: Означення 5, наслідки 1–2"]:::thm
    al_11_01_def_isotypic["озн.: Означення 6"]:::def
    al_11_01_thm_isotypic["теорема: Компоненти не залежать від розкладу"]:::thm
    al_11_01_thm_4["теорема: Теорема 4"]:::thm
    al_11_01_thm_burnside["теорема: Теорема 5"]:::thm
    al_11_01_prop_4["теорема: Пропозиція 4 і наслідок"]:::thm
  end
  subgraph al_11_02["al.11.02 Повна звідність представлень скінченних і компактних груп"]
    al_11_02_lem_1["теорема: Лема 1"]:::thm
    al_11_02_thm_1["теорема: Теорема 1 і наслідок"]:::thm
    al_11_02_ex_cube["теорема: Приклад 1"]:::thm
    al_11_02_def_topological["озн.: Означення 1"]:::def
    al_11_02_def_centre["озн.: Центр ваги опуклої множини"]:::def
    al_11_02_prop_centre["теорема: Властивості центра ваги"]:::thm
    al_11_02_lem_2["теорема: Лема 2"]:::thm
    al_11_02_thm_2["теорема: Теорема 2 і наслідок"]:::thm
    al_11_02_ex_abelian["теорема: Приклад 2"]:::thm
    al_11_02_thm_3["теорема: Теорема 3"]:::thm
    al_11_02_cor_3["теорема: Наслідок"]:::thm
    al_11_02_prop_trace["теорема: Скільки інваріантів?"]:::thm
  end
  an_01_01_ax_power_set --> an_01_01_thm_powerset_card
  an_01_01_def_set --> an_01_01_thm_powerset_card
  an_01_01_ax_separation --> an_01_01_def_complement
  an_01_01_def_complement --> an_01_01_thm_complement_props
  an_01_01_ax_extensionality --> an_01_01_thm_complement_props
  an_01_01_ax_separation --> an_01_01_def_union_intersection
  an_01_01_def_union_intersection --> an_01_01_thm_de_morgan
  an_01_01_def_complement --> an_01_01_thm_de_morgan
  an_01_01_thm_complement_props --> an_01_01_thm_de_morgan
  an_01_01_ax_extensionality --> an_01_01_thm_de_morgan
  an_01_01_def_cartesian_product --> an_01_02_def_map
  an_01_02_def_map --> an_01_02_def_injective
  an_01_02_def_map --> an_01_02_def_image_preimage
  an_01_01_ax_separation --> an_01_02_def_image_preimage
  an_01_01_def_set --> an_01_02_def_image_preimage
  an_01_02_def_image_preimage --> an_01_02_thm_image_ops
  an_01_01_def_union_intersection --> an_01_02_thm_image_ops
  an_01_01_ax_extensionality --> an_01_02_thm_image_ops
  an_01_02_thm_image_ops --> an_01_02_thm_image_cap_injective
  an_01_02_def_injective --> an_01_02_thm_image_cap_injective
  an_01_02_def_image_preimage --> an_01_02_thm_preimage_ops
  an_01_01_def_union_intersection --> an_01_02_thm_preimage_ops
  an_01_01_def_complement --> an_01_02_thm_preimage_ops
  an_01_01_ax_extensionality --> an_01_02_thm_preimage_ops
  an_01_02_def_image_preimage --> an_01_02_thm_image_preimage_exact
  an_01_02_def_injective --> an_01_02_thm_image_preimage_exact
  an_01_02_def_map --> an_01_02_def_function_set
  an_01_02_def_composition --> an_01_02_thm_composition_props
  an_01_02_def_image_preimage --> an_01_02_thm_composition_props
  an_01_02_def_injective --> an_01_02_thm_composition_props
  an_01_02_def_map --> an_01_02_ax_choice
  an_01_01_def_cartesian_product --> an_01_02_ax_choice
  an_01_02_thm_composition_props --> an_01_02_thm_one_sided_inverses
  an_01_02_def_injective --> an_01_02_thm_one_sided_inverses
  an_01_02_ax_choice --> an_01_02_thm_one_sided_inverses
  an_01_02_def_composition --> an_01_02_def_change_of_variables
  an_01_01_def_cartesian_product --> an_01_03_def_relation
  an_01_01_def_set --> an_01_03_def_relation
  an_01_03_def_relation --> an_01_03_def_equivalence
  an_01_03_def_equivalence --> an_01_03_def_equivalence_class
  an_01_01_ax_separation --> an_01_03_def_equivalence_class
  an_01_03_def_equivalence_class --> an_01_03_thm_classes_disjoint
  an_01_03_def_equivalence --> an_01_03_thm_classes_disjoint
  an_01_01_ax_extensionality --> an_01_03_thm_classes_disjoint
  an_01_01_def_union_intersection --> an_01_03_def_partition
  an_01_03_thm_classes_disjoint --> an_01_03_thm_partition_equivalence
  an_01_03_def_partition --> an_01_03_thm_partition_equivalence
  an_01_02_thm_composition_props --> an_01_03_thm_partition_equivalence
  an_01_03_def_equivalence --> an_01_03_prop_kernel
  an_01_02_def_image_preimage --> an_01_03_prop_kernel
  an_01_02_def_injective --> an_01_03_prop_kernel
  an_01_03_def_equivalence_class --> an_01_03_def_quotient_set
  an_01_01_ax_power_set --> an_01_03_def_quotient_set
  an_01_02_def_map --> an_01_03_def_quotient_set
  an_01_03_def_quotient_set --> an_01_03_thm_quotient_universal
  an_01_03_thm_classes_disjoint --> an_01_03_thm_quotient_universal
  an_01_02_def_composition --> an_01_03_thm_quotient_universal
  an_01_02_thm_one_sided_inverses --> an_01_03_thm_quotient_universal
  an_01_03_prop_kernel --> an_01_03_thm_canonical_factorization
  an_01_03_thm_quotient_universal --> an_01_03_thm_canonical_factorization
  an_01_02_def_restriction --> an_01_03_thm_canonical_factorization
  an_01_02_def_injective --> an_01_03_thm_canonical_factorization
  an_01_03_def_equivalence --> an_01_03_prop_coset_equivalence
  an_01_03_prop_coset_equivalence --> an_01_03_def_normal_subgroup
  an_01_03_prop_coset_equivalence --> an_01_03_thm_quotient_group
  an_01_03_def_normal_subgroup --> an_01_03_thm_quotient_group
  an_01_03_thm_quotient_universal --> an_01_03_thm_quotient_group
  an_01_03_thm_quotient_group --> an_01_03_def_quotient_space
  an_01_03_thm_quotient_universal --> an_01_03_def_quotient_space
  an_01_03_def_quotient_space --> an_01_03_thm_complement_model
  an_01_02_def_restriction --> an_01_03_thm_complement_model
  an_01_02_def_injective --> an_01_03_thm_complement_model
  an_01_02_ax_choice --> an_01_03_thm_complement_exists
  an_01_03_thm_complement_model --> an_01_03_thm_complement_exists
  an_01_03_def_relation --> an_01_04_def_order
  an_01_04_def_order --> an_01_04_def_total_order
  an_01_04_def_order --> an_01_04_def_bounds
  an_01_04_def_bounds --> an_01_04_def_maximum
  an_01_04_def_maximum --> an_01_04_prop_max_unique
  an_01_04_def_order --> an_01_04_prop_max_unique
  an_01_04_def_bounds --> an_01_04_def_supremum
  an_01_04_def_maximum --> an_01_04_def_supremum
  an_01_04_prop_max_unique --> an_01_04_prop_sup_max
  an_01_04_def_supremum --> an_01_04_prop_sup_max
  an_01_04_def_maximum --> an_01_04_prop_sup_max
  an_01_04_def_order --> an_01_04_def_maximal
  an_01_04_def_supremum --> an_01_04_thm_lub_real
  an_01_04_def_total_order --> an_01_04_thm_lub_real
  an_01_04_thm_lub_real --> an_01_04_prop_inf_from_sup
  an_01_04_def_supremum --> an_01_04_prop_inf_from_sup
  an_01_01_def_union_intersection --> an_01_04_prop_powerset_lattice
  an_01_04_def_supremum --> an_01_04_prop_powerset_lattice
  an_01_01_thm_de_morgan --> an_01_04_prop_powerset_lattice
  an_01_04_thm_lub_real --> an_01_04_prop_envelope
  an_01_04_def_supremum --> an_01_04_prop_envelope
  an_01_04_def_supremum --> an_01_04_prop_divisibility_lattice
  an_01_04_def_order --> an_01_04_def_monotone
  an_01_02_def_map --> an_01_04_def_monotone
  an_01_04_def_monotone --> an_01_04_prop_mono_anti_const
  an_01_04_def_total_order --> an_01_04_prop_mono_anti_const
  an_01_04_def_order --> an_01_04_prop_mono_anti_const
  an_01_04_def_order --> an_01_04_def_interval
  an_01_04_def_total_order --> an_01_04_def_extended_line
  an_01_04_def_extended_line --> an_01_04_prop_extended_complete
  an_01_04_thm_lub_real --> an_01_04_prop_extended_complete
  an_01_03_def_equivalence --> an_01_04_thm_preorder_quotient
  an_01_03_def_quotient_set --> an_01_04_thm_preorder_quotient
  an_01_04_def_order --> an_01_04_thm_preorder_quotient
  an_01_03_thm_quotient_universal --> an_01_04_thm_preorder_quotient
  an_01_03_thm_classes_disjoint --> an_01_04_thm_preorder_quotient
  an_01_02_def_injective --> an_01_05_def_equipotent
  an_01_02_def_composition --> an_01_05_def_equipotent
  an_01_05_def_equipotent --> an_01_05_thm_bernstein
  an_01_02_ax_choice --> an_01_05_thm_bernstein
  an_01_05_thm_bernstein --> an_01_05_cor_trichotomy
  an_01_05_def_equipotent --> an_01_05_def_cardinal
  an_01_03_def_equivalence_class --> an_01_05_def_cardinal
  an_01_02_thm_one_sided_inverses --> an_01_05_prop_surjection_card
  an_01_02_ax_choice --> an_01_05_prop_surjection_card
  an_01_03_def_quotient_set --> an_01_05_prop_surjection_card
  an_01_05_def_equipotent --> an_01_05_prop_surjection_card
  an_01_01_def_cartesian_product --> an_01_05_def_cardinal_ops
  an_01_02_def_function_set --> an_01_05_def_cardinal_ops
  an_01_05_def_cardinal --> an_01_05_def_cardinal_ops
  an_01_05_def_cardinal_ops --> an_01_05_thm_cardinal_arith
  an_01_02_def_restriction --> an_01_05_thm_cardinal_arith
  an_01_05_thm_cardinal_arith --> an_01_05_thm_absorption
  an_01_02_ax_choice --> an_01_05_thm_absorption
  an_01_01_ax_power_set --> an_01_05_thm_cantor
  an_01_02_def_injective --> an_01_05_thm_cantor
  an_01_01_ax_separation --> an_01_05_thm_cantor
  an_01_05_thm_bernstein --> an_01_05_thm_cantor
  an_01_05_cor_trichotomy --> an_01_05_thm_cantor
  an_01_05_def_cardinal_ops --> an_01_05_prop_powerset_2_alpha
  an_01_01_thm_powerset_card --> an_01_05_prop_powerset_2_alpha
  an_01_01_ax_extensionality --> an_01_05_prop_powerset_2_alpha
  an_01_05_def_equipotent --> an_01_05_def_countable
  an_01_05_thm_bernstein --> an_01_05_thm_aleph0_least
  an_01_02_ax_choice --> an_01_05_thm_aleph0_least
  an_01_05_def_countable --> an_01_05_thm_n_times_n
  an_01_05_def_cardinal_ops --> an_01_05_thm_n_times_n
  an_01_05_thm_cardinal_arith --> an_01_05_thm_n_times_n
  an_01_05_thm_bernstein --> an_01_05_thm_n_times_n
  an_01_05_thm_n_times_n --> an_01_05_cor_countable_union
  an_01_05_prop_surjection_card --> an_01_05_cor_countable_union
  an_01_02_ax_choice --> an_01_05_cor_countable_union
  an_01_05_cor_countable_union --> an_01_05_cor_z_q_algebraic
  an_01_05_thm_n_times_n --> an_01_05_cor_z_q_algebraic
  an_01_05_prop_surjection_card --> an_01_05_cor_z_q_algebraic
  an_01_05_def_countable --> an_01_05_thm_reals_uncountable
  an_01_04_thm_lub_real --> an_01_05_thm_reals_uncountable
  an_01_05_cor_z_q_algebraic --> an_01_05_cor_transcendental
  an_01_05_thm_reals_uncountable --> an_01_05_cor_transcendental
  an_01_05_cor_countable_union --> an_01_05_cor_transcendental
  an_01_05_thm_bernstein --> an_01_05_def_continuum
  an_01_05_prop_powerset_2_alpha --> an_01_05_def_continuum
  an_01_05_thm_cardinal_arith --> an_01_05_def_continuum
  an_01_05_thm_n_times_n --> an_01_05_def_continuum
  an_01_05_def_continuum --> an_01_05_thm_continuum_arith
  an_01_05_thm_cardinal_arith --> an_01_05_thm_continuum_arith
  an_01_05_thm_n_times_n --> an_01_05_thm_continuum_arith
  an_01_05_thm_bernstein --> an_01_05_thm_continuum_arith
  an_01_05_thm_continuum_arith --> an_01_05_cor_continuum_examples
  an_01_05_thm_cantor --> an_01_05_cor_continuum_examples
  an_01_05_cor_z_q_algebraic --> an_01_05_cor_continuum_examples
  an_01_05_thm_bernstein --> an_01_05_cor_continuum_examples
  an_01_06_def_implication --> an_01_06_thm_contrapositive
  an_01_01_def_union_intersection --> an_01_06_prop_logic_sets
  an_01_01_def_complement --> an_01_06_prop_logic_sets
  an_01_01_ax_separation --> an_01_06_prop_logic_sets
  an_01_06_def_or_and --> an_01_06_prop_logic_sets
  an_01_06_def_implication --> an_01_06_def_quantifiers
  an_01_06_def_or_and --> an_01_06_def_quantifiers
  an_01_06_def_quantifiers --> an_01_06_def_continuity_real
  an_01_06_def_quantifiers --> an_01_06_thm_negation
  an_01_01_thm_de_morgan --> an_01_06_thm_negation
  an_01_06_def_continuity_real --> an_01_06_def_uniform_continuity
  an_01_06_def_quantifiers --> an_01_06_def_uniform_continuity
  an_01_06_def_quantifiers --> an_01_06_prop_quantifier_order
  an_01_06_def_uniform_continuity --> an_01_06_prop_quantifier_order
  an_01_02_ax_choice --> an_01_06_prop_skolem
  an_01_06_def_quantifiers --> an_01_06_prop_skolem
  an_01_04_thm_lub_real --> an_01_06_prop_skolem
  an_01_06_prop_quantifier_order --> an_01_06_prop_strong_constant
  an_01_04_thm_lub_real --> an_01_06_prop_strong_constant
  an_01_06_def_or_and --> an_01_06_prop_explosion
  an_01_06_def_implication --> an_01_06_prop_explosion
  an_01_01_def_cartesian_product --> an_02_01_def_metric
  an_01_02_def_map --> an_02_01_def_metric
  an_01_04_def_total_order --> an_02_01_def_metric
  an_02_01_def_metric --> an_02_01_prop_triangle_consequences
  an_02_01_thm_cauchy_schwarz --> an_02_01_prop_metric_examples
  an_02_01_def_metric --> an_02_01_prop_metric_examples
  an_01_02_def_injective --> an_02_01_prop_metric_examples
  an_02_01_def_metric --> an_02_01_def_balls
  an_01_01_ax_separation --> an_02_01_def_balls
  an_02_01_def_balls --> an_02_01_def_bounded
  an_02_01_def_norm --> an_02_01_prop_norm_consequences
  an_02_01_def_norm --> an_02_01_thm_norm_metric
  an_02_01_def_metric --> an_02_01_thm_norm_metric
  an_02_01_def_norm --> an_02_01_prop_balls_convex
  an_02_01_def_convex --> an_02_01_prop_balls_convex
  an_02_01_thm_norm_metric --> an_02_01_prop_balls_convex
  an_01_04_def_total_order --> an_02_01_thm_cauchy_schwarz
  an_02_01_def_norm --> an_02_01_prop_standard_norms
  an_02_01_thm_cauchy_schwarz --> an_02_01_prop_standard_norms
  an_02_01_thm_norm_metric --> an_02_01_prop_standard_norms
  an_02_01_def_balls --> an_02_02_def_open
  an_01_06_def_quantifiers --> an_02_02_def_open
  an_02_02_def_open --> an_02_02_prop_balls_open
  an_02_01_def_metric --> an_02_02_prop_balls_open
  an_02_02_def_closed --> an_02_02_prop_balls_open
  an_02_01_prop_triangle_consequences --> an_02_02_prop_balls_open
  an_02_02_def_open --> an_02_02_thm_open_axioms
  an_02_02_prop_balls_open --> an_02_02_thm_open_axioms
  an_02_02_def_open --> an_02_02_def_closed
  an_01_01_def_complement --> an_02_02_def_closed
  an_02_02_thm_open_axioms --> an_02_02_thm_closed_axioms
  an_01_01_thm_de_morgan --> an_02_02_thm_closed_axioms
  an_02_02_def_open --> an_02_02_def_neighbourhood
  an_02_01_def_balls --> an_02_02_def_neighbourhood
  an_02_02_def_neighbourhood --> an_02_02_thm_nbhd_axioms
  an_02_02_thm_open_axioms --> an_02_02_thm_nbhd_axioms
  an_02_02_def_neighbourhood --> an_02_02_thm_open_iff_nbhd
  an_02_02_def_open --> an_02_02_thm_open_iff_nbhd
  an_02_02_thm_open_axioms --> an_02_02_def_interior
  an_02_02_def_interior --> an_02_02_thm_interior
  an_02_02_prop_balls_open --> an_02_02_thm_interior
  an_02_02_def_neighbourhood --> an_02_02_thm_interior
  an_02_02_def_interior --> an_02_02_def_exterior_boundary
  an_02_02_def_closed --> an_02_02_def_exterior_boundary
  an_02_02_def_exterior_boundary --> an_02_02_thm_boundary
  an_02_02_thm_interior --> an_02_02_thm_boundary
  an_02_02_thm_closed_axioms --> an_02_02_def_closure
  an_02_02_def_closure --> an_02_02_thm_closure
  an_02_02_thm_boundary --> an_02_02_thm_closure
  an_01_01_thm_de_morgan --> an_02_02_thm_closure
  an_01_01_thm_complement_props --> an_02_02_thm_closure
  an_02_02_def_interior --> an_02_02_prop_open_closed_criteria
  an_02_02_def_closure --> an_02_02_prop_open_closed_criteria
  an_02_02_def_closure --> an_02_02_def_dense_separable
  an_01_05_def_countable --> an_02_02_def_dense_separable
  an_02_01_def_metric --> an_02_02_def_subspace
  an_01_02_def_restriction --> an_02_02_def_subspace
  an_02_02_def_subspace --> an_02_02_thm_subspace
  an_02_02_def_open --> an_02_02_thm_subspace
  an_02_02_thm_open_axioms --> an_02_02_thm_subspace
  an_02_02_def_neighbourhood --> an_02_02_thm_subspace
  an_02_02_thm_subspace --> an_02_02_thm_open_in_open
  an_02_02_thm_open_axioms --> an_02_02_thm_open_in_open
  an_02_02_thm_closed_axioms --> an_02_02_thm_open_in_open
  an_02_01_def_balls --> an_02_03_def_continuity
  an_02_02_def_neighbourhood --> an_02_03_def_continuity
  an_01_02_def_image_preimage --> an_02_03_def_continuity
  an_01_06_def_continuity_real --> an_02_03_def_continuity
  an_01_02_thm_image_preimage_exact --> an_02_03_def_continuity
  an_02_02_thm_nbhd_axioms --> an_02_03_def_continuity
  an_02_03_def_continuity --> an_02_03_thm_continuity_open
  an_02_02_thm_open_iff_nbhd --> an_02_03_thm_continuity_open
  an_02_03_thm_continuity_open --> an_02_03_thm_continuity_closed
  an_01_02_thm_preimage_ops --> an_02_03_thm_continuity_closed
  an_02_01_prop_norm_consequences --> an_02_03_thm_norm_continuous
  an_02_03_def_continuity --> an_02_03_thm_norm_continuous
  an_02_03_def_continuity --> an_02_03_thm_composition
  an_01_02_def_composition --> an_02_03_thm_composition
  an_01_02_thm_composition_props --> an_02_03_thm_composition
  an_02_03_thm_continuity_open --> an_02_03_thm_composition
  an_02_03_def_continuity --> an_02_03_def_homeomorphism
  an_01_02_def_injective --> an_02_03_def_homeomorphism
  an_02_03_def_homeomorphism --> an_02_03_thm_homeomorphism
  an_02_03_thm_continuity_open --> an_02_03_thm_homeomorphism
  an_02_03_thm_continuity_closed --> an_02_03_thm_homeomorphism
  an_02_02_def_open --> an_02_04_def_equivalent
  an_02_01_def_norm --> an_02_04_def_equivalent
  an_02_03_def_homeomorphism --> an_02_04_def_equivalent
  an_02_04_def_equivalent --> an_02_04_thm_norm_equivalence
  an_02_01_def_balls --> an_02_04_thm_norm_equivalence
  an_02_02_def_open --> an_02_04_thm_norm_equivalence
  an_01_06_def_quantifiers --> an_02_04_thm_norm_equivalence
  an_02_01_def_metric --> an_02_04_prop_bounded_metric
  an_02_04_def_equivalent --> an_02_04_prop_bounded_metric
  an_02_01_def_bounded --> an_02_04_prop_bounded_metric
  an_02_01_prop_standard_norms --> an_02_04_cor_three_norms
  an_02_04_thm_norm_equivalence --> an_02_04_cor_three_norms
  an_02_04_thm_norm_equivalence --> an_02_04_thm_finite_dim
  an_02_02_thm_open_axioms --> an_02_04_def_topological_space
  an_02_04_def_topological_space --> an_02_04_def_metrizable
  an_02_04_def_equivalent --> an_02_04_def_metrizable
  an_02_02_def_neighbourhood --> an_02_04_def_regular
  an_02_02_prop_balls_open --> an_02_04_def_regular
  an_02_04_def_topological_space --> an_02_04_prop_closed_nbhds_intersection
  an_02_02_thm_subspace --> an_02_04_def_induced
  an_02_04_def_topological_space --> an_02_04_def_induced
  an_02_04_def_topological_space --> an_02_04_def_extended_line
  an_02_04_def_induced --> an_02_04_def_extended_line
  an_02_02_def_neighbourhood --> an_02_05_def_convergence
  an_02_04_def_topological_space --> an_02_05_def_convergence
  an_01_06_def_quantifiers --> an_02_05_def_convergence
  an_02_05_def_convergence --> an_02_05_def_double
  an_02_05_def_convergence --> an_02_05_def_real_limits
  an_02_02_def_closure --> an_02_05_def_limit_along
  an_02_04_def_extended_line --> an_02_05_def_limit_along
  an_02_05_def_convergence --> an_02_05_def_limit_along
  an_02_03_def_continuity --> an_02_05_prop_continuity_limit
  an_02_05_def_limit_along --> an_02_05_prop_continuity_limit
  an_02_04_def_topological_space --> an_02_05_thm_limit_unique
  an_02_05_def_convergence --> an_02_05_thm_limit_unique
  an_02_02_thm_closure --> an_02_05_thm_closure_sequences
  an_02_05_def_convergence --> an_02_05_thm_closure_sequences
  an_02_04_def_metrizable --> an_02_05_thm_closure_sequences
  an_01_02_ax_choice --> an_02_05_thm_closure_sequences
  an_02_05_thm_closure_sequences --> an_02_05_cor_sequentially_closed
  an_02_02_prop_open_closed_criteria --> an_02_05_cor_sequentially_closed
  an_02_03_def_continuity --> an_02_05_thm_sequential_continuity
  an_02_05_def_convergence --> an_02_05_thm_sequential_continuity
  an_01_06_def_quantifiers --> an_02_05_thm_sequential_continuity
  an_02_04_def_topological_space --> an_02_06_def_product_topology
  an_01_01_def_cartesian_product --> an_02_06_def_product_topology
  an_02_02_thm_open_iff_nbhd --> an_02_06_def_product_topology
  an_02_06_def_product_topology --> an_02_06_prop_projections
  an_02_03_thm_continuity_open --> an_02_06_prop_projections
  an_02_06_def_product_topology --> an_02_06_thm_product_convergence
  an_02_06_prop_projections --> an_02_06_thm_product_convergence
  an_02_05_def_convergence --> an_02_06_thm_product_convergence
  an_02_05_thm_sequential_continuity --> an_02_06_thm_product_convergence
  an_02_05_thm_limit_unique --> an_02_06_thm_product_convergence
  an_02_06_prop_projections --> an_02_06_prop_maps_into_product
  an_02_03_thm_composition --> an_02_06_prop_maps_into_product
  an_02_06_def_product_topology --> an_02_06_prop_maps_into_product
  an_02_01_prop_triangle_consequences --> an_02_06_thm_distance_continuous
  an_02_06_def_product_topology --> an_02_06_thm_distance_continuous
  an_02_06_def_product_topology --> an_02_06_def_tvs
  al_01_02_def_abelian_group --> an_02_06_def_tvs
  an_02_03_def_continuity --> an_02_06_def_tvs
  an_02_01_def_norm --> an_02_06_thm_normed_tvs
  an_02_05_thm_sequential_continuity --> an_02_06_thm_normed_tvs
  an_02_06_thm_product_convergence --> an_02_06_thm_normed_tvs
  an_02_03_def_continuity --> an_02_06_def_separate
  an_01_02_def_restriction --> an_02_06_def_separate
  an_02_04_def_topological_space --> an_02_07_def_compact
  an_02_04_def_induced --> an_02_07_def_compact
  an_02_02_def_closure --> an_02_07_def_compact
  an_02_07_def_compact --> an_02_07_prop_finite_union
  an_02_02_thm_subspace --> an_02_07_prop_finite_union
  an_02_02_thm_closure --> an_02_07_prop_finite_union
  an_02_07_def_compact --> an_02_07_prop_compact_bounded
  an_02_01_def_bounded --> an_02_07_prop_compact_bounded
  an_02_02_prop_balls_open --> an_02_07_prop_compact_bounded
  an_02_07_def_compact --> an_02_07_thm_heine_borel
  an_01_04_thm_lub_real --> an_02_07_thm_heine_borel
  an_02_05_def_convergence --> an_02_07_thm_heine_borel
  an_02_04_def_extended_line --> an_02_07_thm_extended_compact
  an_02_07_thm_heine_borel --> an_02_07_thm_extended_compact
  an_02_07_def_compact --> an_02_07_thm_closed_form
  an_01_01_thm_de_morgan --> an_02_07_thm_closed_form
  an_02_02_def_closed --> an_02_07_thm_closed_form
  an_02_07_thm_closed_form --> an_02_07_cor_nested
  an_01_06_thm_contrapositive --> an_02_07_cor_nested
  an_02_07_cor_nested --> an_02_07_thm_compact_closed
  an_02_02_thm_closure --> an_02_07_thm_compact_closed
  an_02_02_thm_subspace --> an_02_07_thm_compact_closed
  an_02_07_thm_closed_form --> an_02_07_thm_closed_in_compact
  an_02_02_thm_open_in_open --> an_02_07_thm_closed_in_compact
  an_02_04_def_regular --> an_02_07_thm_compact_regular
  an_02_04_prop_closed_nbhds_intersection --> an_02_07_thm_compact_regular
  an_02_07_thm_closed_form --> an_02_07_thm_compact_regular
  an_02_07_thm_closed_in_compact --> an_02_07_thm_compact_regular
  an_02_07_prop_compact_bounded --> an_02_07_thm_finite_dim_compact
  an_02_07_thm_compact_closed --> an_02_07_thm_finite_dim_compact
  an_02_07_thm_heine_borel --> an_02_07_thm_finite_dim_compact
  an_02_07_thm_closed_in_compact --> an_02_07_thm_finite_dim_compact
  an_02_04_thm_finite_dim --> an_02_07_thm_finite_dim_compact
  an_02_07_thm_compact_regular --> an_02_07_def_locally_compact
  an_02_07_thm_finite_dim_compact --> an_02_07_def_locally_compact
  an_02_02_thm_open_in_open --> an_02_07_def_locally_compact
  an_02_02_def_neighbourhood --> an_02_07_def_cluster
  an_02_05_def_convergence --> an_02_07_def_cluster
  an_02_07_def_cluster --> an_02_07_thm_subsequence
  an_02_04_def_metrizable --> an_02_07_thm_subsequence
  an_02_05_def_convergence --> an_02_07_thm_subsequence
  an_02_07_cor_nested --> an_02_07_thm_bolzano_weierstrass
  an_02_07_thm_subsequence --> an_02_07_thm_bolzano_weierstrass
  an_02_07_lem_lebesgue --> an_02_07_thm_bolzano_weierstrass
  an_02_07_lem_eps_net --> an_02_07_thm_bolzano_weierstrass
  an_02_02_thm_closure --> an_02_07_thm_bolzano_weierstrass
  an_02_07_def_cluster --> an_02_07_lem_lebesgue
  an_02_02_def_open --> an_02_07_lem_lebesgue
  an_02_01_def_metric --> an_02_07_lem_lebesgue
  an_02_07_def_cluster --> an_02_07_lem_eps_net
  an_02_01_def_metric --> an_02_07_lem_eps_net
  an_02_07_thm_bolzano_weierstrass --> an_02_07_thm_product_compact
  an_02_07_thm_subsequence --> an_02_07_thm_product_compact
  an_02_06_thm_product_convergence --> an_02_07_thm_product_compact
  an_02_07_def_cluster --> an_02_07_thm_unique_cluster
  an_02_07_thm_closed_in_compact --> an_02_07_thm_unique_cluster
  an_02_07_thm_bolzano_weierstrass --> an_02_07_thm_unique_cluster
  an_02_05_thm_limit_unique --> an_02_07_thm_unique_cluster
  an_02_07_thm_extended_compact --> an_02_07_def_limsup
  an_02_07_thm_closed_in_compact --> an_02_07_def_limsup
  an_02_07_thm_bolzano_weierstrass --> an_02_07_def_limsup
  an_01_04_def_supremum --> an_02_07_def_limsup
  an_02_07_def_compact --> an_02_08_thm_image_compact
  an_02_03_thm_continuity_open --> an_02_08_thm_image_compact
  an_02_08_thm_image_compact --> an_02_08_cor_homeo
  an_02_07_thm_closed_in_compact --> an_02_08_cor_homeo
  an_02_07_thm_compact_closed --> an_02_08_cor_homeo
  an_02_03_thm_homeomorphism --> an_02_08_cor_homeo
  an_02_03_thm_continuity_closed --> an_02_08_cor_homeo
  an_02_08_thm_image_compact --> an_02_08_thm_extreme_value
  an_02_07_thm_compact_closed --> an_02_08_thm_extreme_value
  an_01_04_prop_extended_complete --> an_02_08_thm_extreme_value
  an_02_07_cor_nested --> an_02_08_thm_extreme_value
  an_02_07_thm_bolzano_weierstrass --> an_02_08_thm_extreme_value
  an_02_08_thm_extreme_value --> an_02_08_cor_bounded
  an_02_03_thm_continuity_open --> an_02_08_cor_bounded
  an_02_01_def_metric --> an_02_08_prop_distance_lipschitz
  an_01_04_def_supremum --> an_02_08_prop_distance_lipschitz
  an_02_08_prop_distance_lipschitz --> an_02_08_prop_nearest_point
  an_02_08_thm_extreme_value --> an_02_08_prop_nearest_point
  an_02_07_thm_closed_in_compact --> an_02_08_prop_nearest_point
  an_02_07_thm_finite_dim_compact --> an_02_08_prop_nearest_point
  an_02_06_thm_distance_continuous --> an_02_08_prop_nearest_point
  an_02_08_prop_distance_lipschitz --> an_02_08_prop_set_distance
  an_02_08_thm_extreme_value --> an_02_08_prop_set_distance
  an_02_08_prop_nearest_point --> an_02_08_prop_set_distance
  an_02_08_thm_extreme_value --> an_02_08_thm_dalembert
  an_02_07_thm_finite_dim_compact --> an_02_08_thm_dalembert
  an_02_03_def_continuity --> an_02_08_def_semicontinuous
  an_02_04_def_extended_line --> an_02_08_def_semicontinuous
  an_02_08_def_semicontinuous --> an_02_08_thm_usc_max
  an_02_07_def_compact --> an_02_08_thm_usc_max
  an_01_06_def_uniform_continuity --> an_02_08_def_uniform_continuity
  an_02_03_def_continuity --> an_02_08_def_uniform_continuity
  an_02_08_def_uniform_continuity --> an_02_08_def_holder
  an_02_08_def_uniform_continuity --> an_02_08_thm_heine_cantor
  an_02_07_thm_bolzano_weierstrass --> an_02_08_thm_heine_cantor
  an_02_07_thm_subsequence --> an_02_08_thm_heine_cantor
  an_02_05_thm_sequential_continuity --> an_02_08_thm_heine_cantor
  an_01_06_def_quantifiers --> an_02_08_thm_heine_cantor
  an_02_04_def_topological_space --> an_02_09_def_connected
  an_02_02_def_closed --> an_02_09_def_connected
  an_02_04_def_induced --> an_02_09_def_connected
  an_02_09_def_connected --> an_02_09_thm_intervals
  an_01_04_def_interval --> an_02_09_thm_intervals
  an_01_04_prop_extended_complete --> an_02_09_thm_intervals
  an_02_04_def_extended_line --> an_02_09_thm_intervals
  an_02_09_thm_intervals --> an_02_09_cor_rationals
  an_02_09_def_connected --> an_02_09_thm_image_connected
  an_02_03_thm_continuity_open --> an_02_09_thm_image_connected
  an_02_09_thm_image_connected --> an_02_09_cor_ivp
  an_02_09_thm_intervals --> an_02_09_cor_ivp
  an_02_09_def_connected --> an_02_09_thm_ivp_converse
  an_02_03_thm_continuity_open --> an_02_09_thm_ivp_converse
  an_02_03_def_continuity --> an_02_09_def_path
  an_01_04_def_interval --> an_02_09_def_path
  an_02_09_def_path --> an_02_09_def_path_connected
  an_02_09_def_path --> an_02_09_thm_path_connected
  an_02_09_thm_image_connected --> an_02_09_thm_path_connected
  an_02_09_thm_intervals --> an_02_09_thm_path_connected
  an_02_02_thm_subspace --> an_02_09_thm_path_connected
  an_02_09_def_connected --> an_02_09_thm_customs
  an_02_09_thm_image_connected --> an_02_09_thm_customs
  an_02_02_thm_boundary --> an_02_09_thm_customs
  an_02_09_def_connected --> an_02_10_thm_union
  an_02_02_thm_subspace --> an_02_10_thm_union
  an_02_09_def_connected --> an_02_10_thm_closure
  an_02_02_thm_open_in_open --> an_02_10_thm_closure
  an_02_02_def_closure --> an_02_10_thm_closure
  an_02_09_def_connected --> an_02_10_def_linked
  an_02_09_thm_path_connected --> an_02_10_def_linked
  an_01_03_def_equivalence --> an_02_10_thm_linked_equivalence
  an_02_10_thm_union --> an_02_10_thm_linked_equivalence
  an_02_10_def_linked --> an_02_10_def_component
  an_02_10_thm_linked_equivalence --> an_02_10_def_component
  an_01_03_thm_partition_equivalence --> an_02_10_def_component
  an_02_10_thm_union --> an_02_10_thm_component
  an_02_10_thm_closure --> an_02_10_thm_component
  an_02_10_def_linked --> an_02_10_thm_component
  an_02_02_def_neighbourhood --> an_02_10_def_locally_connected
  an_02_09_def_connected --> an_02_10_def_locally_connected
  an_02_10_def_locally_connected --> an_02_10_thm_components_open
  an_02_10_thm_component --> an_02_10_thm_components_open
  an_02_02_thm_open_iff_nbhd --> an_02_10_thm_components_open
  an_02_10_thm_linked_equivalence --> an_02_10_thm_components_open
  an_02_09_thm_path_connected --> an_02_10_def_locally_path_connected
  an_02_09_def_path_connected --> an_02_10_def_locally_path_connected
  an_02_10_def_locally_connected --> an_02_10_def_locally_path_connected
  an_02_10_def_locally_path_connected --> an_02_10_thm_locally_path
  an_02_09_def_path --> an_02_10_thm_locally_path
  an_02_10_thm_component --> an_02_10_thm_locally_path
  an_02_09_def_connected --> an_02_10_thm_locally_path
  an_02_09_thm_path_connected --> an_02_10_thm_locally_path
  an_02_10_thm_locally_path --> an_02_10_prop_polygonal
  an_02_01_prop_balls_convex --> an_02_10_prop_polygonal
  an_02_09_thm_intervals --> an_02_10_thm_not_homeomorphic
  an_02_09_thm_image_connected --> an_02_10_thm_not_homeomorphic
  an_02_03_def_homeomorphism --> an_02_10_thm_not_homeomorphic
  an_02_09_thm_path_connected --> an_02_10_thm_not_homeomorphic
  an_02_09_cor_ivp --> an_02_10_thm_monotone_inverse
  an_02_03_thm_homeomorphism --> an_02_10_thm_monotone_inverse
  an_01_04_def_monotone --> an_02_10_thm_monotone_inverse
  an_02_05_def_real_limits --> an_02_10_thm_monotone_inverse
  an_02_09_cor_ivp --> an_02_10_prop_injective_monotone
  an_02_10_thm_monotone_inverse --> an_02_10_thm_ext_metrizable
  an_02_04_def_metrizable --> an_02_10_thm_ext_metrizable
  an_02_01_def_metric --> an_02_10_thm_ext_metrizable
  an_02_03_def_homeomorphism --> an_02_10_thm_ext_metrizable
  an_02_05_def_convergence --> an_02_11_def_cauchy
  an_02_01_def_metric --> an_02_11_def_cauchy
  an_02_11_def_cauchy --> an_02_11_thm_cauchy_bounded
  an_02_01_def_bounded --> an_02_11_thm_cauchy_bounded
  an_02_11_def_cauchy --> an_02_11_thm_cauchy_cluster
  an_02_07_def_cluster --> an_02_11_thm_cauchy_cluster
  an_02_11_def_cauchy --> an_02_11_def_complete
  an_02_11_thm_cauchy_bounded --> an_02_11_thm_balls_compact_complete
  an_02_07_thm_bolzano_weierstrass --> an_02_11_thm_balls_compact_complete
  an_02_11_thm_cauchy_cluster --> an_02_11_thm_balls_compact_complete
  an_02_07_thm_finite_dim_compact --> an_02_11_thm_balls_compact_complete
  an_02_07_thm_closed_in_compact --> an_02_11_thm_balls_compact_complete
  an_02_05_thm_closure_sequences --> an_02_11_thm_complete_closed
  an_02_05_thm_limit_unique --> an_02_11_thm_complete_closed
  an_02_11_thm_complete_closed --> an_02_11_cor_dense_incomplete
  an_02_02_def_dense_separable --> an_02_11_cor_dense_incomplete
  an_02_11_thm_balls_compact_complete --> an_02_11_cor_dense_incomplete
  an_02_05_thm_closure_sequences --> an_02_11_thm_closed_complete
  an_02_11_def_complete --> an_02_11_thm_closed_complete
  an_02_06_def_product_topology --> an_02_11_thm_product_complete
  an_02_06_thm_product_convergence --> an_02_11_thm_product_complete
  an_02_08_def_uniform_continuity --> an_02_11_thm_extension
  an_02_02_def_dense_separable --> an_02_11_thm_extension
  an_02_05_thm_closure_sequences --> an_02_11_thm_extension
  an_02_05_thm_sequential_continuity --> an_02_11_thm_extension
  an_02_06_thm_distance_continuous --> an_02_11_thm_extension
  an_02_07_def_locally_compact --> an_02_11_thm_riesz
  an_02_07_thm_finite_dim_compact --> an_02_11_thm_riesz
  an_02_11_cor_dense_incomplete --> an_02_11_thm_riesz
  an_02_07_prop_compact_bounded --> an_02_11_thm_riesz
  an_02_07_def_compact --> an_02_11_thm_riesz
  an_02_01_def_metric --> an_02_12_def_contraction
  an_02_08_def_holder --> an_02_12_def_contraction
  an_02_08_def_uniform_continuity --> an_02_12_def_contraction
  an_02_12_def_contraction --> an_02_12_thm_banach
  an_02_11_def_cauchy --> an_02_12_thm_banach
  an_02_11_def_complete --> an_02_12_thm_banach
  an_02_05_thm_sequential_continuity --> an_02_12_thm_banach
  an_02_05_thm_limit_unique --> an_02_12_thm_banach
  an_02_12_thm_banach --> an_02_12_thm_iterate
  an_02_12_thm_banach --> an_02_12_thm_parameter
  an_02_03_def_continuity --> an_02_12_thm_parameter
  an_02_04_thm_finite_dim --> an_02_13_prop_findim_continuous
  an_02_04_thm_norm_equivalence --> an_02_13_prop_findim_continuous
  an_02_08_def_holder --> an_02_13_prop_findim_continuous
  an_02_03_def_continuity --> an_02_13_thm_bounded
  an_02_01_def_norm --> an_02_13_thm_bounded
  an_02_08_def_holder --> an_02_13_thm_bounded
  an_02_03_thm_continuity_closed --> an_02_13_prop_kernel_closed
  an_02_13_thm_bounded --> an_02_13_def_operator_norm
  an_02_13_def_operator_norm --> an_02_13_thm_operator_space
  an_02_01_def_norm --> an_02_13_thm_operator_space
  an_02_03_thm_composition --> an_02_13_thm_operator_space
  an_02_13_thm_bounded --> an_02_13_thm_operator_space
  an_02_13_thm_bounded --> an_02_13_thm_extension_linear
  an_02_11_thm_extension --> an_02_13_thm_extension_linear
  an_02_06_thm_normed_tvs --> an_02_13_thm_extension_linear
  an_02_03_thm_norm_continuous --> an_02_13_thm_extension_linear
  an_02_13_thm_extension_linear --> an_02_13_cor_identify
  an_02_11_def_complete --> an_02_13_def_banach
  an_02_11_thm_balls_compact_complete --> an_02_13_def_banach
  an_02_13_thm_operator_space --> an_02_13_thm_L_complete
  an_02_11_def_cauchy --> an_02_13_thm_L_complete
  an_02_13_thm_bounded --> an_02_13_thm_L_complete
  an_02_06_def_product_topology --> an_02_13_prop_product_norms
  an_02_04_def_equivalent --> an_02_13_prop_product_norms
  an_02_13_prop_product_norms --> an_02_13_thm_product_linear
  an_02_13_thm_bounded --> an_02_13_thm_product_linear
  an_02_13_thm_product_linear --> an_02_13_def_bilinear
  an_02_13_def_bilinear --> an_02_13_thm_bilinear_bounded
  an_02_06_def_product_topology --> an_02_13_thm_bilinear_bounded
  an_02_08_def_uniform_continuity --> an_02_13_thm_bilinear_bounded
  an_02_13_thm_bilinear_bounded --> an_02_13_def_bilinear_norm
  an_02_13_thm_operator_space --> an_02_13_thm_bilinear_space
  an_02_13_thm_L_complete --> an_02_13_thm_bilinear_space
  an_02_13_def_bilinear_norm --> an_02_13_thm_currying
  an_02_13_thm_operator_space --> an_02_13_thm_currying
  an_02_13_thm_bilinear_bounded --> an_02_13_thm_currying
  an_02_13_def_operator_norm --> an_02_13_thm_evaluation
  an_02_13_thm_operator_space --> an_02_13_thm_evaluation
  an_02_13_thm_bilinear_bounded --> an_02_13_thm_evaluation
  an_02_13_def_bilinear --> an_02_13_def_multilinear
  an_02_13_thm_bilinear_space --> an_02_13_def_multilinear
  an_02_13_thm_currying --> an_02_13_thm_multilinear_currying
  al_01_03_def_ring --> an_02_13_def_normed_algebra
  an_02_13_thm_operator_space --> an_02_13_def_normed_algebra
  an_02_13_thm_L_complete --> an_02_13_def_normed_algebra
  an_02_13_thm_evaluation --> an_02_13_def_normed_algebra
  an_02_11_def_cauchy --> an_02_14_thm_absolute
  an_02_11_def_complete --> an_02_14_thm_absolute
  an_02_03_thm_norm_continuous --> an_02_14_thm_absolute
  an_02_14_thm_absolute --> an_02_14_thm_rearrangement
  an_02_14_def_unconditional --> an_02_14_thm_net
  an_02_14_thm_absolute --> an_02_14_thm_blocks
  an_02_14_thm_rearrangement --> an_02_14_thm_blocks
  an_02_14_thm_net --> an_02_14_thm_blocks
  an_02_13_thm_bounded --> an_02_14_thm_linear_series
  an_02_13_def_operator_norm --> an_02_14_thm_linear_series
  an_02_05_thm_sequential_continuity --> an_02_14_thm_linear_series
  an_02_13_def_bilinear_norm --> an_02_14_thm_bilinear_series
  an_02_14_thm_blocks --> an_02_14_thm_bilinear_series
  an_02_14_thm_linear_series --> an_02_14_thm_bilinear_series
  an_02_14_thm_absolute --> an_02_14_thm_neumann
  an_02_14_thm_linear_series --> an_02_14_thm_neumann
  an_02_13_thm_L_complete --> an_02_14_thm_neumann
  an_02_13_thm_evaluation --> an_02_14_thm_neumann
  an_02_14_thm_neumann --> an_02_14_cor_open_units
  an_02_13_def_normed_algebra --> an_02_14_cor_open_units
  an_02_14_thm_absolute --> an_02_14_thm_abel
  an_02_13_def_bilinear_norm --> an_02_14_thm_abel
  an_02_01_def_metric --> an_02_15_prop_sup_metric
  an_02_01_def_bounded --> an_02_15_prop_sup_metric
  an_02_15_prop_sup_metric --> an_02_15_thm_bounded_complete
  an_02_11_def_complete --> an_02_15_thm_bounded_complete
  an_02_03_thm_norm_continuous --> an_02_15_thm_bounded_complete
  an_02_05_def_convergence --> an_02_15_def_pointwise
  an_01_06_prop_quantifier_order --> an_02_15_def_pointwise
  an_02_15_def_pointwise --> an_02_15_def_uniform
  an_02_15_prop_sup_metric --> an_02_15_def_uniform
  an_02_15_def_uniform --> an_02_15_def_locally_uniform
  an_02_07_def_compact --> an_02_15_prop_locally_uniform_compact
  an_02_07_def_locally_compact --> an_02_15_prop_locally_uniform_compact
  an_02_15_thm_bounded_complete --> an_02_15_prop_L_closed
  an_02_11_thm_closed_complete --> an_02_15_prop_L_closed
  an_02_13_thm_L_complete --> an_02_15_prop_L_closed
  an_02_13_thm_bounded --> an_02_15_prop_L_closed
  an_02_15_def_locally_uniform --> an_02_15_thm_continuity_limit
  an_02_03_def_continuity --> an_02_15_thm_continuity_limit
  an_02_08_def_uniform_continuity --> an_02_15_thm_continuity_limit
  an_02_15_thm_bounded_complete --> an_02_15_cor_bc_banach
  an_02_11_thm_closed_complete --> an_02_15_cor_bc_banach
  an_02_08_thm_extreme_value --> an_02_15_cor_bc_banach
  an_02_15_thm_continuity_limit --> an_02_15_cor_bc_banach
  an_02_15_thm_continuity_limit --> an_02_15_thm_limit_interchange
  an_02_11_def_complete --> an_02_15_thm_limit_interchange
  an_02_05_def_limit_along --> an_02_15_thm_limit_interchange
  an_02_14_thm_absolute --> an_02_15_thm_m_test
  an_02_15_thm_bounded_complete --> an_02_15_thm_m_test
  an_02_15_thm_continuity_limit --> an_02_15_thm_m_test
  an_02_14_thm_abel --> an_02_15_thm_abel_power
  an_02_15_thm_continuity_limit --> an_02_15_thm_abel_power
  an_02_05_def_convergence --> an_02_16_def_product
  an_02_16_def_product --> an_02_16_thm_general_term
  an_02_11_def_cauchy --> an_02_16_prop_cauchy_product
  an_02_11_def_complete --> an_02_16_prop_cauchy_product
  an_02_16_prop_cauchy_product --> an_02_16_thm_log_series
  an_02_16_thm_general_term --> an_02_16_thm_log_series
  an_02_03_def_continuity --> an_02_16_thm_log_series
  an_02_16_thm_log_series --> an_02_16_thm_absolute_product
  an_02_16_thm_general_term --> an_02_16_thm_absolute_product
  an_02_15_def_locally_uniform --> an_02_16_prop_locally_uniform_product
  an_02_15_thm_continuity_limit --> an_02_16_prop_locally_uniform_product
  an_02_16_thm_absolute_product --> an_02_16_thm_euler
  an_02_14_thm_bilinear_series --> an_02_16_thm_euler
  an_02_14_thm_blocks --> an_02_16_thm_euler
  an_02_16_thm_euler --> an_02_16_cor_zeta_nonzero
  an_02_16_def_product --> an_02_16_cor_zeta_nonzero
  an_02_16_thm_euler --> an_02_16_thm_euler_divergence
  an_02_14_thm_bilinear_series --> an_02_16_thm_euler_divergence
  an_02_16_thm_euler_divergence --> an_02_16_cor_primes
  an_02_16_thm_absolute_product --> an_02_16_cor_primes
  al_01_06_def_vector_space --> an_03_01_def_affine
  an_03_01_def_affine --> an_03_01_def_affine_subspace
  al_01_06_def_subspace --> an_03_01_def_affine_subspace
  an_03_01_def_affine --> an_03_01_def_affine_map
  an_02_11_def_complete --> an_03_01_thm_affine_normed
  an_02_03_def_homeomorphism --> an_03_01_thm_affine_normed
  an_02_13_thm_bounded --> an_03_01_thm_affine_normed
  an_03_01_def_affine_subspace --> an_03_01_thm_affine_normed
  an_02_11_thm_complete_closed --> an_03_01_thm_affine_normed
  an_03_01_def_affine_map --> an_03_01_thm_hyperplane
  an_02_13_thm_bounded --> an_03_01_thm_hyperplane
  an_02_02_def_dense_separable --> an_03_01_thm_hyperplane
  an_02_03_thm_continuity_closed --> an_03_01_thm_hyperplane
  an_03_01_def_affine --> an_03_01_def_convex
  an_03_01_def_affine --> an_03_01_def_barycenter
  an_03_01_def_convex --> an_03_01_prop_convex_barycenter
  an_03_01_def_barycenter --> an_03_01_prop_convex_barycenter
  an_02_13_def_bilinear --> an_03_01_def_euclidean
  an_03_01_def_euclidean --> an_03_01_thm_cauchy_schwarz
  an_02_01_thm_cauchy_schwarz --> an_03_01_thm_cauchy_schwarz
  an_03_01_def_euclidean --> an_03_01_def_hermitian
  an_03_01_thm_cauchy_schwarz --> an_03_01_thm_hermitian_cs
  an_03_01_def_hermitian --> an_03_01_thm_hermitian_cs
  an_03_01_def_hermitian --> an_03_01_thm_riesz
  an_03_01_thm_riesz --> an_03_01_thm_onb
  an_03_01_thm_hyperplane --> an_03_01_thm_onb
  an_03_01_def_hermitian --> an_03_01_def_pseudo
  an_03_01_def_pseudo --> an_03_01_thm_inertia
  an_02_03_def_continuity --> an_03_02_def_one_sided
  an_02_05_def_limit_along --> an_03_02_def_one_sided
  an_03_02_def_one_sided --> an_03_02_def_first_kind
  an_03_01_def_affine --> an_03_02_def_first_kind
  an_03_02_def_first_kind --> an_03_02_thm_regulated
  an_02_07_thm_bolzano_weierstrass --> an_03_02_thm_regulated
  an_03_02_thm_regulated --> an_03_02_def_regulated
  an_02_05_def_limit_along --> an_03_02_def_derivative
  an_03_02_def_one_sided --> an_03_02_def_derivative
  an_03_02_def_regulated --> an_03_02_def_piecewise
  an_02_08_thm_extreme_value --> an_03_02_thm_rolle
  an_03_02_def_derivative --> an_03_02_thm_rolle
  an_03_02_thm_rolle --> an_03_02_thm_mean_value
  an_03_02_thm_rolle --> an_03_02_thm_taylor
  an_03_02_thm_mean_value --> an_03_02_thm_monotone
  an_03_02_thm_mean_value --> an_03_02_thm_darboux
  an_03_01_def_convex --> an_03_02_def_convex_function
  an_03_02_def_convex_function --> an_03_02_thm_convex
  an_03_02_thm_regulated --> an_03_02_thm_convex
  an_03_02_thm_rolle --> an_03_02_thm_convex
  an_03_02_def_derivative --> an_03_03_def_derivative_vector
  an_03_01_def_affine --> an_03_03_def_derivative_vector
  an_02_05_def_limit_along --> an_03_03_def_derivative_vector
  an_02_04_thm_norm_equivalence --> an_03_03_def_derivative_vector
  an_03_03_def_derivative_vector --> an_03_03_def_directional
  an_02_03_def_continuity --> an_03_03_def_directional
  an_03_03_def_directional --> an_03_03_def_jacobian
  an_02_13_def_operator_norm --> an_03_03_def_total
  an_02_04_thm_norm_equivalence --> an_03_03_def_total
  an_03_03_def_total --> an_03_03_thm_total
  an_03_03_def_directional --> an_03_03_thm_total
  an_03_03_def_total --> an_03_03_def_differential
  an_02_05_def_real_limits --> an_03_03_def_contingent
  an_03_03_def_contingent --> an_03_03_thm_contingent
  an_03_03_def_total --> an_03_03_thm_contingent
  an_02_06_thm_product_convergence --> an_03_03_thm_contingent
  an_03_01_thm_riesz --> an_03_03_def_gradient
  an_03_03_def_total --> an_03_03_def_gradient
  an_03_01_def_affine_map --> an_03_03_thm_affine_deriv
  an_03_03_def_total --> an_03_03_thm_affine_deriv
  an_03_03_def_total --> an_03_03_thm_linearity
  an_02_06_prop_maps_into_product --> an_03_03_thm_product_target
  an_02_13_prop_product_norms --> an_03_03_thm_product_target
  an_02_06_thm_product_convergence --> an_03_03_thm_product_target
  an_02_13_thm_product_linear --> an_03_03_thm_product_target
  an_03_03_def_total --> an_03_03_thm_partial_maps
  an_02_13_thm_product_linear --> an_03_03_thm_partial_maps
  an_02_13_def_bilinear_norm --> an_03_03_thm_bilinear
  an_03_03_thm_affine_deriv --> an_03_03_thm_bilinear
  an_03_03_thm_partial_maps --> an_03_03_thm_bilinear
  an_02_13_thm_bilinear_bounded --> an_03_03_thm_bilinear
  an_03_03_def_total --> an_03_03_def_c1
  an_02_13_thm_operator_space --> an_03_03_def_c1
  an_02_13_thm_evaluation --> an_03_03_thm_c1
  an_02_06_thm_product_convergence --> an_03_03_thm_c1
  an_02_15_thm_bounded_complete --> an_03_03_def_c1_space
  an_03_03_def_c1_space --> an_03_03_thm_diff_continuous
  an_03_03_def_total --> an_03_04_thm_chain
  an_03_03_thm_total --> an_03_04_thm_chain
  an_03_04_thm_chain --> an_03_04_cor_linear
  an_03_03_thm_affine_deriv --> an_03_04_cor_linear
  an_03_04_thm_chain --> an_03_04_cor_jacobian
  an_03_03_def_jacobian --> an_03_04_cor_jacobian
  an_03_04_cor_jacobian --> an_03_04_cor_jacobian_det
  an_03_04_thm_chain --> an_03_04_cor_inverse
  an_03_03_thm_affine_deriv --> an_03_04_cor_inverse
  an_03_04_thm_chain --> an_03_04_cor_c1
  an_02_13_thm_bilinear_bounded --> an_03_04_cor_c1
  an_03_03_def_c1 --> an_03_04_cor_c1
  an_02_06_prop_maps_into_product --> an_03_04_cor_c1
  an_02_13_thm_evaluation --> an_03_04_cor_c1
  an_03_04_thm_chain --> an_03_04_thm_bilinear_comp
  an_03_03_thm_product_target --> an_03_04_thm_bilinear_comp
  an_03_03_thm_bilinear --> an_03_04_thm_bilinear_comp
  an_03_04_cor_c1 --> an_03_04_thm_bilinear_comp
  an_03_04_thm_bilinear_comp --> an_03_04_prop_power
  an_02_13_thm_evaluation --> an_03_04_prop_power
  an_03_04_cor_jacobian --> an_03_04_thm_polar_laplacian
  an_03_04_thm_chain --> an_03_04_thm_radial_laplacian
  an_03_04_thm_bilinear_comp --> an_03_04_thm_radial_laplacian
  an_03_02_thm_mean_value --> an_03_05_thm_mvt_real
  an_03_04_thm_chain --> an_03_05_thm_mvt_real
  an_03_05_lemma_curve --> an_03_05_thm_mvt
  an_03_04_thm_chain --> an_03_05_thm_mvt
  an_03_03_def_total --> an_03_05_lemma_curve
  an_03_05_thm_mvt --> an_03_05_cor_linear
  an_03_05_thm_mvt --> an_03_05_cor_lipschitz
  an_03_01_def_convex --> an_03_05_cor_lipschitz
  an_02_08_def_uniform_continuity --> an_03_05_cor_lipschitz
  an_03_05_cor_linear --> an_03_05_cor_uniform
  an_02_08_def_uniform_continuity --> an_03_05_cor_uniform
  an_03_05_cor_linear --> an_03_05_thm_limit_derivative
  an_03_03_thm_partial_maps --> an_03_05_thm_c1_partials
  an_03_05_cor_linear --> an_03_05_thm_c1_partials
  an_02_13_thm_product_linear --> an_03_05_thm_c1_partials
  an_03_05_thm_c1_partials --> an_03_05_cor_c1_coordinates
  an_03_03_thm_product_target --> an_03_05_cor_c1_coordinates
  an_02_13_thm_currying --> an_03_06_def_second
  an_03_03_def_directional --> an_03_06_def_second
  an_03_04_cor_linear --> an_03_06_def_second
  an_03_06_def_second --> an_03_06_thm_schwarz
  an_03_05_cor_linear --> an_03_06_thm_schwarz
  an_03_03_def_total --> an_03_06_thm_schwarz
  an_03_04_thm_chain --> an_03_06_thm_schwarz
  an_03_06_thm_schwarz --> an_03_06_thm_schwarz_m
  an_03_06_thm_schwarz_m --> an_03_06_def_multiindex
  an_03_03_def_c1 --> an_03_06_def_cm
  an_03_03_thm_diff_continuous --> an_03_06_def_cm
  an_03_05_thm_c1_partials --> an_03_06_thm_cm_partials
  an_03_03_thm_product_target --> an_03_06_thm_cm_partials
  an_02_04_thm_norm_equivalence --> an_03_06_thm_cm_partials
  an_03_06_def_cm --> an_03_06_thm_diff_contraction
  an_03_03_thm_bilinear --> an_03_06_thm_leibniz
  an_03_04_cor_linear --> an_03_06_thm_leibniz
  an_02_13_thm_evaluation --> an_03_06_thm_leibniz
  an_03_06_def_multiindex --> an_03_06_thm_leibniz
  an_03_04_thm_chain --> an_03_06_thm_comp_cm
  an_03_04_cor_c1 --> an_03_06_thm_comp_cm
  an_03_06_thm_leibniz --> an_03_06_thm_comp_cm
  an_03_02_thm_taylor --> an_03_07_thm_taylor_lagrange
  an_03_06_def_second --> an_03_07_thm_taylor_lagrange
  an_03_04_thm_chain --> an_03_07_thm_taylor_lagrange
  an_03_05_thm_mvt --> an_03_07_thm_taylor_bound
  an_03_05_lemma_curve --> an_03_07_thm_taylor_bound
  an_03_06_thm_schwarz_m --> an_03_07_thm_taylor_bound
  an_03_05_thm_mvt --> an_03_07_thm_taylor_peano
  an_03_06_thm_schwarz_m --> an_03_07_thm_taylor_peano
  an_03_07_thm_taylor_peano --> an_03_07_thm_taylor_unique
  an_03_07_lemma_polarization --> an_03_07_thm_taylor_unique
  an_03_06_thm_schwarz_m --> an_03_07_lemma_polarization
  an_03_07_thm_taylor_unique --> an_03_07_thm_faa_di_bruno
  an_03_06_thm_comp_cm --> an_03_07_thm_faa_di_bruno
  an_03_06_def_multiindex --> an_03_07_thm_taylor_multi
  an_03_06_thm_schwarz_m --> an_03_07_thm_taylor_multi
  an_03_07_thm_taylor_bound --> an_03_07_thm_polynomial
  an_03_05_thm_mvt --> an_03_07_thm_polynomial
  an_03_02_thm_rolle --> an_03_07_thm_fermat
  an_03_07_def_extremum --> an_03_07_thm_fermat
  an_03_07_thm_taylor_peano --> an_03_07_thm_extremum_test
  an_03_07_lemma_polarization --> an_03_07_thm_extremum_test
  an_02_08_thm_extreme_value --> an_03_07_thm_extremum_test
  an_01_02_def_composition --> an_03_08_def_implicit
  an_02_12_thm_parameter --> an_03_08_thm_existence
  an_02_12_thm_banach --> an_03_08_thm_existence
  an_03_05_thm_mvt --> an_03_08_thm_existence
  an_02_11_thm_closed_complete --> an_03_08_thm_existence
  an_03_03_thm_partial_maps --> an_03_08_thm_existence
  an_03_04_cor_linear --> an_03_08_thm_existence
  an_02_03_def_continuity --> an_03_08_thm_existence
  an_03_03_def_total --> an_03_08_thm_diff
  an_03_03_thm_partial_maps --> an_03_08_thm_diff
  an_03_04_thm_chain --> an_03_08_thm_diff
  an_03_08_thm_diff --> an_03_08_def_differential_rule
  an_02_14_thm_neumann --> an_03_08_thm_inverse_op
  an_02_14_cor_open_units --> an_03_08_thm_inverse_op
  an_02_13_thm_L_complete --> an_03_08_thm_inverse_op
  an_02_13_thm_evaluation --> an_03_08_thm_inverse_op
  an_03_03_thm_bilinear --> an_03_08_thm_inverse_op
  an_03_08_thm_existence --> an_03_08_thm_inverse_op
  an_03_08_thm_diff --> an_03_08_thm_inverse_op
  an_03_08_def_differential_rule --> an_03_08_thm_inverse_op
  an_02_03_thm_continuity_open --> an_03_08_thm_inverse_op
  an_03_08_thm_inverse_op --> an_03_08_cor_inverse_family
  an_03_04_thm_chain --> an_03_08_cor_inverse_family
  an_03_08_thm_existence --> an_03_08_thm_implicit
  an_03_08_thm_diff --> an_03_08_thm_implicit
  an_03_08_thm_inverse_op --> an_03_08_thm_implicit
  an_02_13_thm_evaluation --> an_03_08_thm_implicit
  an_03_05_thm_c1_partials --> an_03_08_thm_implicit
  an_03_08_thm_implicit --> an_03_08_thm_branches
  an_03_07_thm_taylor_peano --> an_03_08_thm_branches
  an_03_08_thm_implicit --> an_03_08_thm_inverse_function
  an_02_03_thm_homeomorphism --> an_03_08_thm_inverse_function
  an_03_04_cor_inverse --> an_03_08_thm_inverse_function
  an_03_05_thm_c1_partials --> an_03_08_thm_inverse_function
  an_02_03_thm_continuity_open --> an_03_08_thm_inverse_function
  an_02_03_def_homeomorphism --> an_03_08_def_open_map
  an_03_08_thm_inverse_function --> an_03_08_thm_open_maps
  an_02_03_thm_homeomorphism --> an_03_08_thm_open_maps
  an_03_08_thm_inverse_function --> an_03_08_thm_surjective
  an_02_11_thm_balls_compact_complete --> an_03_08_thm_surjective
  an_03_08_thm_open_maps --> an_03_08_thm_surjective
  an_03_08_thm_implicit --> an_03_08_thm_implicit_cm
  an_03_06_thm_comp_cm --> an_03_08_thm_implicit_cm
  an_03_06_thm_leibniz --> an_03_08_thm_implicit_cm
  an_02_13_thm_evaluation --> an_03_08_thm_implicit_cm
  an_03_06_def_cm --> an_03_08_def_diffeo
  an_03_03_thm_contingent --> an_03_09_def_manifold
  an_03_06_def_cm --> an_03_09_def_manifold
  an_02_03_def_homeomorphism --> an_03_09_def_param
  an_03_03_def_jacobian --> an_03_09_def_param
  an_03_09_def_manifold --> an_03_09_thm_param
  an_03_09_def_param --> an_03_09_thm_param
  an_03_08_thm_inverse_function --> an_03_09_thm_param
  an_03_06_thm_comp_cm --> an_03_09_thm_param
  an_03_09_thm_param --> an_03_09_cor_coordinates
  an_03_04_cor_inverse --> an_03_09_cor_coordinates
  an_03_04_thm_chain --> an_03_09_cor_coordinates
  an_03_09_thm_param --> an_03_09_cor_straighten
  an_03_04_cor_inverse --> an_03_09_cor_straighten
  an_03_09_def_param --> an_03_09_def_chart
  an_03_09_thm_param --> an_03_09_thm_left_inverse
  an_03_09_thm_left_inverse --> an_03_09_cor_transition
  an_03_06_thm_comp_cm --> an_03_09_cor_transition
  an_03_04_cor_inverse --> an_03_09_cor_transition
  an_03_08_thm_implicit --> an_03_09_thm_implicit_eqs
  an_03_08_thm_implicit_cm --> an_03_09_thm_implicit_eqs
  an_03_08_thm_inverse_function --> an_03_09_thm_implicit_eqs
  an_03_09_cor_straighten --> an_03_09_thm_implicit_eqs
  an_03_09_thm_implicit_eqs --> an_03_09_cor_hypersurface
  an_03_09_cor_transition --> an_03_09_def_abstract
  an_02_03_def_homeomorphism --> an_03_09_def_abstract
  an_03_09_def_abstract --> an_03_09_def_ck_map
  an_03_06_def_cm --> an_03_09_def_ck_map
  an_03_09_def_ck_map --> an_03_09_thm_ck_local
  an_03_09_def_abstract --> an_03_09_thm_ck_local
  an_03_06_thm_comp_cm --> an_03_09_thm_ck_local
  an_03_03_thm_contingent --> an_03_09_thm_tangent
  an_03_09_def_manifold --> an_03_09_thm_tangent
  an_03_09_thm_tangent --> an_03_09_cor_tangent
  an_03_04_thm_chain --> an_03_09_cor_tangent
  an_03_09_thm_left_inverse --> an_03_09_cor_tangent
  an_03_03_def_total --> an_03_09_cor_tangent
  an_03_08_thm_implicit --> an_03_09_thm_constant_rank
  an_03_08_thm_implicit_cm --> an_03_09_thm_constant_rank
  an_03_07_thm_polynomial --> an_03_09_thm_constant_rank
  an_02_09_def_connected --> an_03_09_thm_constant_rank
  an_03_08_def_differential_rule --> an_03_09_thm_constant_rank
  an_03_05_thm_c1_partials --> an_03_09_prop_rank_lsc
  an_03_09_thm_constant_rank --> an_03_09_def_dependent
  an_03_08_thm_surjective --> an_03_09_def_dependent
  an_02_09_def_path --> an_03_09_def_parametric_manifold
  an_03_09_def_ck_map --> an_03_09_def_parametric_manifold
  an_03_08_thm_implicit --> an_03_10_thm_lagrange
  an_03_07_thm_fermat --> an_03_10_thm_lagrange
  an_03_04_thm_chain --> an_03_10_thm_lagrange
  an_03_10_thm_lagrange --> an_03_10_rem_coordinate_free
  an_03_10_thm_lagrange --> an_03_10_prop_normals
  an_02_08_prop_nearest_point --> an_03_10_prop_normals
  an_02_08_thm_extreme_value --> an_03_10_prop_normals
  an_02_01_def_convex --> an_03_10_def_p_norm
  an_03_10_thm_lagrange --> an_03_10_thm_minkowski
  an_02_07_thm_finite_dim_compact --> an_03_10_thm_minkowski
  an_02_08_thm_extreme_value --> an_03_10_thm_minkowski
  an_03_05_thm_limit_derivative --> an_03_10_thm_minkowski
  an_03_05_thm_c1_partials --> an_03_10_thm_minkowski
  an_03_10_thm_lagrange --> an_03_10_thm_holder
  an_03_10_thm_minkowski --> an_03_10_thm_holder
  an_03_10_thm_holder --> an_03_10_cor_conjugate
  an_02_01_thm_cauchy_schwarz --> an_03_10_cor_conjugate
  an_03_10_thm_holder --> an_03_10_cor_power_means
  an_03_03_def_c1_space --> an_03_11_def_functional
  an_02_08_thm_image_compact --> an_03_11_thm_omega_open
  an_02_08_prop_set_distance --> an_03_11_thm_omega_open
  an_03_05_thm_mvt --> an_03_11_thm_first_variation
  an_02_08_thm_heine_cantor --> an_03_11_thm_first_variation
  an_03_11_thm_omega_open --> an_03_11_thm_first_variation
  an_03_11_thm_first_variation --> an_03_11_thm_by_parts
  an_03_04_thm_bilinear_comp --> an_03_11_thm_by_parts
  an_03_04_cor_c1 --> an_03_11_thm_by_parts
  an_03_07_thm_fermat --> an_03_11_thm_euler
  an_03_11_thm_by_parts --> an_03_11_thm_euler
  an_03_11_lem_haar --> an_03_11_thm_euler
  an_03_11_thm_euler --> an_03_11_cor_subinterval
  an_03_11_thm_euler --> an_03_11_thm_first_integrals
  an_03_09_def_chart --> an_03_11_def_geodesic
  an_03_11_thm_euler --> an_03_11_def_geodesic
  an_03_11_cor_subinterval --> an_03_11_def_geodesic
  an_03_11_thm_first_integrals --> an_03_11_thm_clairaut
  an_03_10_thm_lagrange --> an_03_11_thm_isoperimetric
  an_03_11_thm_euler --> an_03_11_thm_isoperimetric
  an_03_04_cor_c1 --> an_03_11_thm_superposition
  an_03_04_thm_bilinear_comp --> an_03_11_thm_superposition
  an_03_11_thm_superposition --> an_03_11_thm_geodesic_eq
  an_03_11_lem_haar --> an_03_11_thm_geodesic_eq
  an_03_09_thm_tangent --> an_03_11_thm_geodesic_eq
  an_03_11_thm_by_parts --> an_03_11_thm_variable_ends
  an_03_05_thm_c1_partials --> an_03_11_thm_variable_ends
  an_03_11_thm_evaluation --> an_03_11_thm_variable_ends
  an_03_03_thm_affine_deriv --> an_03_11_thm_evaluation
  an_03_05_thm_mvt --> an_03_11_thm_evaluation
  an_03_05_thm_c1_partials --> an_03_11_thm_evaluation
  an_03_11_thm_variable_ends --> an_03_11_cor_transversality
  an_03_11_thm_euler --> an_03_11_cor_transversality
  an_03_11_cor_transversality --> an_03_11_thm_length_variation
  an_03_11_thm_geodesic_eq --> an_03_11_thm_length_variation
  an_03_11_thm_euler --> an_03_11_thm_hamilton
  an_03_08_thm_inverse_function --> an_03_11_thm_hamilton
  an_03_11_thm_first_variation --> an_03_11_thm_multiple
  an_03_11_lem_haar --> an_03_11_thm_multiple
  an_04_01_def_step --> an_04_01_def_step_integral
  an_04_01_def_step_integral --> an_04_01_thm_step
  an_04_01_def_step --> an_04_01_thm_step
  an_04_01_thm_step --> an_04_01_def_upper
  an_04_01_def_upper --> an_04_01_thm_upper
  an_04_01_thm_step --> an_04_01_thm_upper
  an_04_01_def_upper --> an_04_01_def_integrable
  an_02_13_def_banach --> an_04_01_def_integrable
  an_04_01_def_integrable --> an_04_01_thm_integral
  an_04_01_thm_step --> an_04_01_thm_integral
  an_04_01_thm_upper --> an_04_01_thm_integral
  an_02_11_def_complete --> an_04_01_thm_integral
  an_02_11_def_cauchy --> an_04_01_thm_integral
  an_04_01_thm_integral --> an_04_01_thm_linear
  an_04_01_thm_upper --> an_04_01_thm_linear
  an_04_01_thm_step --> an_04_01_thm_linear
  an_04_01_thm_integral --> an_04_01_thm_norm
  an_04_01_thm_step --> an_04_01_thm_norm
  an_02_03_thm_norm_continuous --> an_04_01_thm_norm
  an_02_13_def_operator_norm --> an_04_01_thm_linear_map
  an_04_01_thm_integral --> an_04_01_thm_linear_map
  an_02_13_def_bilinear_norm --> an_04_01_thm_bilinear
  an_04_01_thm_integral --> an_04_01_thm_bilinear
  an_04_01_thm_norm --> an_04_01_thm_bilinear
  an_02_13_thm_bilinear_bounded --> an_04_01_thm_bilinear
  an_03_02_def_regulated --> an_04_01_thm_regulated
  an_02_15_thm_limit_interchange --> an_04_01_thm_regulated
  an_02_07_thm_heine_borel --> an_04_01_thm_regulated
  an_04_01_def_upper --> an_04_01_thm_finite_discontinuities
  an_04_01_thm_norm --> an_04_01_thm_sums
  an_04_01_thm_sums --> an_04_01_def_mean
  an_02_13_thm_bounded --> an_04_02_def_radon_compact
  an_04_02_def_radon_compact --> an_04_02_thm_atomic
  an_02_14_thm_absolute --> an_04_02_thm_atomic
  an_02_14_thm_linear_series --> an_04_02_thm_atomic
  an_04_02_thm_atomic --> an_04_02_thm_norm_sum
  an_04_01_def_integrable --> an_04_02_thm_norm_sum
  an_04_01_thm_norm --> an_04_02_thm_norm_sum
  an_02_07_def_locally_compact --> an_04_02_def_ck
  an_02_15_cor_bc_banach --> an_04_02_def_ck
  an_02_11_thm_closed_complete --> an_04_02_def_ck
  an_04_02_def_ck --> an_04_02_def_radon
  an_04_02_def_radon_compact --> an_04_02_def_radon
  an_04_02_def_radon --> an_04_02_def_vector_measure
  an_02_14_thm_absolute --> an_04_02_def_vector_measure
  an_04_01_thm_norm --> an_04_02_def_vector_measure
  an_02_07_def_locally_compact --> an_04_02_thm_partition
  an_03_09_def_abstract --> an_04_02_thm_partition
  an_02_07_def_locally_compact --> an_04_02_lemma_bump
  an_02_04_def_metrizable --> an_04_02_lemma_bump
  an_03_05_thm_limit_derivative --> an_04_02_lemma_bump
  an_03_09_thm_ck_local --> an_04_02_lemma_bump
  an_04_02_lemma_bump --> an_04_02_lemma_compact_sum
  an_02_07_def_compact --> an_04_02_lemma_compact_sum
  an_02_07_def_compact --> an_04_02_lemma_exhaustion
  an_04_02_thm_partition --> an_04_02_cor_urysohn
  an_04_02_thm_partition --> an_04_02_cor_separation
  an_04_02_cor_urysohn --> an_04_02_cor_separation
  an_04_02_thm_partition --> an_04_02_cor_gluing
  an_03_09_cor_straighten --> an_04_02_cor_gluing
  an_04_02_def_ck --> an_04_02_def_decomposable
  an_04_02_thm_partition --> an_04_02_cor_decomposable
  an_02_03_def_continuity --> an_04_02_cor_decomposable
  an_02_07_def_compact --> an_04_02_cor_decomposable
  an_04_02_thm_partition --> an_04_02_thm_tietze
  an_04_02_def_radon --> an_04_02_def_zero_on_open
  an_04_02_def_ck --> an_04_02_def_zero_on_open
  an_04_02_def_zero_on_open --> an_04_02_thm_local_zero
  an_04_02_lemma_compact_sum --> an_04_02_thm_local_zero
  an_04_02_thm_local_zero --> an_04_02_def_support
  an_02_02_def_closure --> an_04_02_def_support
  an_04_02_def_support --> an_04_02_thm_support_values
  an_04_02_cor_urysohn --> an_04_02_thm_support_values
  an_04_02_def_radon --> an_04_02_thm_support_values
  an_04_02_thm_support_values --> an_04_02_cor_finite_support
  an_04_02_cor_separation --> an_04_02_cor_finite_support
  an_04_02_def_support --> an_04_02_thm_support_local
  an_04_02_thm_norm_sum --> an_04_02_thm_summary
  an_04_02_cor_urysohn --> an_04_02_thm_extension
  an_04_02_thm_support_values --> an_04_02_thm_extension
  an_04_02_def_support --> an_04_02_thm_extension
  an_04_02_def_radon --> an_04_02_thm_extension
  an_04_02_thm_local_zero --> an_04_02_thm_gluing_measures
  an_04_02_thm_partition --> an_04_02_thm_gluing_measures
  an_04_02_def_radon --> an_04_02_def_real_measure
  an_04_02_def_real_measure --> an_04_02_thm_real_parts
  an_04_02_def_real_measure --> an_04_02_def_positive
  an_04_02_def_positive --> an_04_02_thm_positive_estimates
  an_04_02_cor_decomposable --> an_04_02_thm_positive_estimates
  an_04_02_def_lattice --> an_04_02_thm_lattice_calculus
  an_04_02_thm_lattice_calculus --> an_04_02_thm_lattice_measures
  an_04_02_thm_positive_estimates --> an_04_02_thm_lattice_measures
  an_04_02_cor_urysohn --> an_04_02_thm_lattice_measures
  an_04_02_def_vector_measure --> an_04_02_def_majorant
  an_04_02_thm_lattice_measures --> an_04_02_def_majorant
  an_04_02_thm_summary --> an_04_02_thm_majorant
  an_04_02_def_majorant --> an_04_02_thm_majorant
  an_04_02_cor_separation --> an_04_02_thm_majorant
  an_04_02_lemma_bump --> an_04_02_thm_majorant
  an_02_07_def_locally_compact --> an_04_03_def_measure_space
  an_04_02_def_radon --> an_04_03_def_measure_space
  an_04_02_def_positive --> an_04_03_def_measure_space
  an_04_03_def_measure_space --> an_04_03_def_outer_open
  an_04_02_thm_positive_estimates --> an_04_03_def_outer_open
  an_04_03_def_outer_open --> an_04_03_thm_open_props
  an_04_02_thm_partition --> an_04_03_thm_open_props
  an_02_07_def_compact --> an_04_03_thm_open_props
  an_04_02_cor_urysohn --> an_04_03_def_inner_compact
  an_04_03_def_outer_open --> an_04_03_def_inner_compact
  an_04_03_def_outer_open --> an_04_03_def_outer_inner
  an_04_03_def_inner_compact --> an_04_03_def_outer_inner
  an_04_03_def_outer_inner --> an_04_03_thm_sub_super
  an_04_03_thm_open_props --> an_04_03_thm_sub_super
  an_04_02_cor_separation --> an_04_03_thm_sub_super
  an_04_03_def_outer_inner --> an_04_03_def_pseudo
  an_04_03_def_pseudo --> an_04_03_thm_pseudo
  an_04_03_thm_sub_super --> an_04_03_thm_pseudo
  an_04_03_def_inner_compact --> an_04_03_thm_pseudo
  an_04_03_def_pseudo --> an_04_03_def_measurable
  an_04_03_def_measure_space --> an_04_03_def_measurable
  an_04_03_thm_pseudo --> an_04_03_thm_19
  an_04_03_def_measurable --> an_04_03_thm_19
  an_04_03_thm_19 --> an_04_03_rem_sup_compact
  an_04_03_thm_sub_super --> an_04_03_rem_sup_compact
  an_01_02_ax_choice --> an_04_03_thm_vitali
  an_04_03_thm_19 --> an_04_03_thm_vitali
  an_04_03_thm_sub_super --> an_04_03_thm_vitali
  an_01_05_thm_absorption --> an_04_03_thm_vitali
  an_04_03_thm_19 --> an_04_03_def_sigma
  an_04_03_thm_19 --> an_04_03_thm_borel
  an_04_03_def_sigma --> an_04_03_thm_borel
  an_04_03_def_outer_inner --> an_04_03_thm_20
  an_04_03_thm_19 --> an_04_03_thm_20
  an_04_03_thm_20 --> an_04_03_def_ae
  an_04_03_thm_20 --> an_04_03_thm_21
  an_04_03_def_measurable --> an_04_03_def_meas_fn
  an_04_03_thm_19 --> an_04_03_def_meas_fn
  an_04_03_def_meas_fn --> an_04_03_thm_21_22
  an_04_03_thm_20 --> an_04_03_thm_21_22
  an_04_03_thm_21_22 --> an_04_03_thm_23
  an_04_03_thm_19 --> an_04_03_thm_23
  an_04_03_def_measurable --> an_04_03_def_step
  an_04_03_thm_23 --> an_04_03_thm_23_2
  an_04_03_def_step --> an_04_03_thm_23_2
  an_04_02_lemma_exhaustion --> an_04_03_thm_23_2
  an_04_03_thm_23_2 --> an_04_03_cor_23_2
  an_04_03_thm_21_22 --> an_04_03_cor_23_2
  an_04_03_thm_21 --> an_04_03_cor_23_2
  an_04_03_def_sigma --> an_04_03_def_borel_fn
  an_04_03_thm_borel --> an_04_03_def_borel_fn
  an_04_03_thm_23_2 --> an_04_03_thm_borel_fn
  an_04_03_thm_23 --> an_04_03_thm_borel_fn
  an_04_03_thm_19 --> an_04_03_thm_borel_fn
  an_04_03_def_step --> an_04_03_def_step_integral
  an_04_03_thm_19 --> an_04_03_def_step_integral
  an_04_01_def_step_integral --> an_04_03_def_step_integral
  an_04_03_def_step_integral --> an_04_03_def_upper
  an_04_01_def_upper --> an_04_03_def_upper
  an_04_02_lemma_exhaustion --> an_04_03_def_upper
  an_04_03_def_upper --> an_04_03_thm_24
  an_04_03_def_ae --> an_04_03_thm_24
  an_04_03_def_step_integral --> an_04_03_thm_24
  an_04_03_thm_20 --> an_04_03_thm_24
  an_04_03_def_upper --> an_04_03_thm_25
  an_04_01_thm_upper --> an_04_03_thm_25
  an_04_03_rem_sup_compact --> an_04_03_thm_25
  an_04_03_thm_25 --> an_04_03_thm_26
  an_04_03_thm_20 --> an_04_03_thm_26
  an_04_03_def_ae --> an_04_03_thm_26
  an_04_03_thm_24 --> an_04_03_def_integrable
  an_04_03_def_upper --> an_04_03_def_integrable
  an_04_01_def_integrable --> an_04_03_def_integrable
  an_04_03_def_integrable --> an_04_03_thm_27
  an_04_01_thm_integral --> an_04_03_thm_27
  an_02_11_def_complete --> an_04_03_thm_27
  an_04_03_thm_25 --> an_04_03_thm_27
  an_04_03_thm_27 --> an_04_03_thm_28
  an_04_01_thm_linear --> an_04_03_thm_28
  an_04_03_thm_19 --> an_04_03_thm_28
  an_04_03_thm_25 --> an_04_03_thm_28
  an_04_01_thm_norm --> an_04_03_thm_29
  an_04_03_thm_27 --> an_04_03_thm_29
  an_04_03_thm_27 --> an_04_03_thm_30
  an_04_03_def_outer_open --> an_04_03_thm_30
  an_04_03_def_inner_compact --> an_04_03_thm_30
  an_04_02_cor_urysohn --> an_04_03_thm_30
  an_04_02_cor_decomposable --> an_04_03_thm_30
  an_04_03_thm_borel --> an_04_03_thm_30
  an_04_03_def_outer_open --> an_04_03_lemma_30_1
  an_04_03_def_outer_inner --> an_04_03_lemma_30_1
  an_04_02_cor_urysohn --> an_04_03_lemma_30_1
  an_04_03_thm_19 --> an_04_03_lemma_30_2
  an_04_02_cor_urysohn --> an_04_03_lemma_30_2
  an_04_03_def_inner_compact --> an_04_03_lemma_30_2
  an_04_03_def_outer_open --> an_04_03_lemma_30_2
  an_04_02_thm_extension --> an_04_03_cor_30
  an_04_03_thm_30 --> an_04_03_cor_30
  an_04_03_def_outer_inner --> an_04_03_cor_30
  an_04_02_def_support --> an_04_03_cor_30
  an_04_03_thm_19 --> an_04_03_cor_30
  an_04_01_def_upper --> an_04_03_thm_31
  an_04_03_def_upper --> an_04_03_thm_31
  an_04_03_thm_27 --> an_04_03_thm_31
  an_04_03_thm_20 --> an_04_03_thm_31
  an_04_03_lemma_30_2 --> an_04_03_thm_32
  an_04_03_thm_25 --> an_04_03_thm_32
  an_04_03_thm_23 --> an_04_04_thm_33
  an_04_03_thm_19 --> an_04_04_thm_33
  an_04_03_thm_21_22 --> an_04_04_thm_33
  an_02_15_def_uniform --> an_04_04_thm_33
  an_04_03_cor_23_2 --> an_04_04_thm_33
  an_04_03_def_measurable --> an_04_04_thm_33
  an_04_04_thm_33 --> an_04_04_cor_lusin
  an_04_03_thm_23_2 --> an_04_04_cor_lusin
  an_04_03_def_meas_fn --> an_04_04_cor_lusin
  an_02_15_thm_continuity_limit --> an_04_04_cor_lusin
  an_04_03_thm_sub_super --> an_04_04_cor_lusin
  an_04_04_thm_33 --> an_04_04_thm_34
  an_04_03_def_integrable --> an_04_04_thm_34
  an_04_03_thm_27 --> an_04_04_thm_34
  an_04_03_thm_24 --> an_04_04_thm_34
  an_04_03_thm_29 --> an_04_04_thm_34
  an_04_03_thm_23 --> an_04_04_thm_34
  an_04_04_thm_33 --> an_04_04_thm_35
  an_04_04_thm_34 --> an_04_04_thm_35
  an_04_03_def_integrable --> an_04_04_thm_35
  an_04_03_thm_25 --> an_04_04_thm_35
  an_04_03_def_upper --> an_04_04_thm_36
  an_04_04_thm_34 --> an_04_04_thm_36
  an_04_03_thm_25 --> an_04_04_thm_36
  an_04_03_thm_28 --> an_04_04_lemma_36
  an_04_03_thm_29 --> an_04_04_lemma_36
  an_04_03_def_upper --> an_04_04_lemma_36
  an_04_04_thm_34 --> an_04_04_lemma_36
  an_04_04_thm_36 --> an_04_04_cor_36
  an_04_03_def_integrable --> an_04_04_cor_36
  an_04_03_thm_26 --> an_04_04_cor_36_series
  an_04_04_thm_36 --> an_04_04_cor_36_series
  an_04_03_thm_25 --> an_04_04_cor_36_series
  an_04_04_cor_36 --> an_04_04_cor_36_series
  an_04_04_cor_36_series --> an_04_04_thm_37
  an_04_03_thm_26 --> an_04_04_thm_37
  an_02_14_thm_absolute --> an_04_04_thm_37
  an_04_03_thm_27 --> an_04_04_thm_37
  an_04_03_thm_24 --> an_04_04_thm_37
  an_04_03_thm_29 --> an_04_04_thm_37
  an_04_04_thm_37 --> an_04_04_thm_38
  an_04_03_thm_26 --> an_04_04_thm_38
  an_04_03_thm_25 --> an_04_04_thm_38
  an_04_04_thm_38 --> an_04_04_thm_39
  an_04_04_thm_34 --> an_04_04_thm_39
  an_04_04_thm_35 --> an_04_04_thm_39
  an_04_04_cor_36 --> an_04_04_thm_39
  an_04_03_thm_23_2 --> an_04_04_thm_39
  an_04_03_thm_29 --> an_04_04_thm_39
  an_04_03_thm_23 --> an_04_04_thm_39
  an_04_03_thm_21_22 --> an_04_04_thm_39
  an_04_04_thm_39 --> an_04_04_cor_39
  an_04_03_def_upper --> an_04_04_cor_39
  an_04_04_thm_36 --> an_04_04_cor_39
  an_04_04_thm_39 --> an_04_04_cor_39_4
  an_04_03_thm_23_2 --> an_04_04_cor_39_4
  an_02_08_def_semicontinuous --> an_04_04_prop_lsc
  an_04_03_def_borel_fn --> an_04_04_prop_lsc
  an_04_04_prop_lsc --> an_04_04_thm_39_2
  an_04_03_def_upper --> an_04_04_thm_39_2
  an_04_03_def_outer_open --> an_04_04_thm_39_2
  an_02_15_def_uniform --> an_04_04_thm_39_2
  an_04_03_thm_30 --> an_04_04_thm_39_2
  an_04_03_def_upper --> an_04_04_thm_39_3
  an_04_04_lemma_36 --> an_04_04_thm_39_3
  an_04_04_thm_36 --> an_04_04_thm_39_3
  an_04_04_prop_lsc --> an_04_04_thm_39_3
  an_04_03_def_outer_inner --> an_04_04_thm_39_3
  an_04_04_thm_39_2 --> an_04_04_thm_39_4
  an_02_07_def_compact --> an_04_04_thm_39_4
  an_04_03_def_upper --> an_04_04_def_np
  an_03_10_def_p_norm --> an_04_04_def_np
  an_03_10_thm_minkowski --> an_04_04_thm_40
  an_04_04_thm_36 --> an_04_04_thm_40
  an_04_03_def_upper --> an_04_04_thm_40
  an_04_04_def_np --> an_04_04_def_lp
  an_04_03_def_integrable --> an_04_04_def_lp
  an_04_03_thm_32 --> an_04_04_def_lp
  an_04_04_thm_40 --> an_04_04_thm_41_42
  an_04_03_thm_29 --> an_04_04_thm_41_42
  an_04_03_thm_26 --> an_04_04_thm_41_42
  an_04_04_thm_37 --> an_04_04_thm_43
  an_04_04_thm_38 --> an_04_04_thm_43
  an_04_04_thm_40 --> an_04_04_thm_43
  an_04_03_thm_26 --> an_04_04_thm_43
  an_04_04_thm_39 --> an_04_04_thm_44
  an_04_03_thm_21_22 --> an_04_04_thm_44
  an_02_13_def_operator_norm --> an_04_04_thm_45
  an_04_04_def_lp --> an_04_04_thm_45
  an_03_10_thm_holder --> an_04_04_thm_46
  an_02_13_def_bilinear_norm --> an_04_04_thm_46
  an_04_03_cor_23_2 --> an_04_04_thm_46
  an_04_04_thm_44 --> an_04_04_thm_46
  an_04_04_thm_46 --> an_04_04_cor_46
  an_03_10_cor_conjugate --> an_04_04_cor_46
  an_03_01_thm_hermitian_cs --> an_04_04_cor_46
  an_04_04_thm_46 --> an_04_04_cor_46_3
  an_04_04_thm_44 --> an_04_04_cor_46_3
  an_04_04_thm_46 --> an_04_04_cor_46_4
  an_04_04_thm_44 --> an_04_04_cor_46_4
  an_03_01_def_barycenter --> an_04_04_cor_46_4
  an_03_02_def_convex_function --> an_04_04_cor_46_4
  an_04_04_thm_41_42 --> an_04_04_def_lp_quotient
  an_04_03_thm_26 --> an_04_04_def_lp_quotient
  an_01_03_def_quotient_space --> an_04_04_def_lp_quotient
  an_02_14_thm_completeness_series --> an_04_04_thm_47
  an_04_04_thm_43 --> an_04_04_thm_47
  an_04_03_thm_29 --> an_04_04_thm_48_49
  an_04_04_def_lp --> an_04_04_thm_48_49
  an_04_03_thm_32 --> an_04_04_thm_48_49
  an_04_03_thm_26 --> an_04_04_thm_48_49
  an_04_03_def_measurable --> an_04_04_def_linf
  an_04_04_def_lp_quotient --> an_04_04_def_linf
  an_04_04_def_linf --> an_04_04_thm_linf_uniform
  an_04_04_thm_43 --> an_04_04_thm_linf_uniform
  an_04_04_cor_46_4 --> an_04_04_thm_50
  an_04_04_thm_35 --> an_04_04_thm_50
  an_04_04_thm_34 --> an_04_04_thm_50
  an_04_04_cor_46_3 --> an_04_04_thm_50
  an_04_03_def_upper --> an_04_04_thm_50
  an_04_04_thm_34 --> an_04_04_def_l_continuous
  an_04_03_thm_borel_fn --> an_04_04_def_l_continuous
  an_04_04_lemma_mc_1 --> an_04_04_thm_50_2
  an_04_04_lemma_2_3 --> an_04_04_thm_50_2
  an_04_04_def_l_continuous --> an_04_04_thm_50_2
  an_04_03_def_sigma --> an_04_04_lemma_mc_1
  an_04_03_thm_borel --> an_04_04_lemma_mc_1
  an_04_03_cor_23_2 --> an_04_04_lemma_2_3
  an_04_04_def_l_continuous --> an_04_04_lemma_2_3
  an_04_04_lemma_mc_1 --> an_04_04_lemma_2_3
  an_04_04_thm_50_2 --> an_04_04_cor_50_2
  an_04_04_lemma_2_3 --> an_04_04_cor_50_2
  an_04_02_def_vector_measure --> an_04_04_def_borel_ext
  an_04_04_thm_50_2 --> an_04_04_def_borel_ext
  an_04_02_thm_lattice_measures --> an_04_04_thm_50_3
  an_04_04_def_borel_ext --> an_04_04_thm_50_3
  an_04_02_thm_lattice_measures --> an_04_04_thm_50_4
  an_04_03_rem_sup_compact --> an_04_04_thm_50_4
  an_04_03_cor_23_2 --> an_04_04_thm_50_4
  an_04_03_def_outer_open --> an_04_04_thm_50_4
  an_04_04_thm_50_4 --> an_04_04_def_completely
  an_04_03_def_outer_inner --> an_04_04_def_completely
  an_04_04_thm_50_4 --> an_04_04_thm_50_5
  an_04_04_def_completely --> an_04_04_thm_50_5
  an_04_04_thm_50_5 --> an_04_04_cor_disjoint
  an_04_02_thm_lattice_calculus --> an_04_04_cor_disjoint
  an_04_02_def_radon --> an_04_05_def_product_cont
  an_04_02_def_vector_measure --> an_04_05_def_product_cont
  an_04_02_def_ck --> an_04_05_def_product_cont
  an_04_02_def_support --> an_04_05_thm_elementary
  an_04_05_def_product_cont --> an_04_05_thm_elementary
  an_04_03_def_integrable --> an_04_05_def_product
  an_04_04_thm_39 --> an_04_05_def_product
  an_04_03_cor_23_2 --> an_04_05_def_product
  an_04_05_def_product --> an_04_05_thm_51
  an_04_03_def_upper --> an_04_05_thm_51
  an_04_05_thm_51 --> an_04_05_cor_51
  an_04_05_def_product --> an_04_05_def_base
  an_04_04_thm_50_5 --> an_04_05_thm_52_54
  an_04_04_thm_50_3 --> an_04_05_thm_52_54
  an_04_02_thm_majorant --> an_04_05_thm_52_54
  an_04_02_thm_lattice_measures --> an_04_05_thm_52_54
  an_04_04_thm_35 --> an_04_05_thm_52_54
  an_04_04_cor_39_4 --> an_04_05_thm_52_54
  an_04_05_thm_52_54 --> an_04_05_cor_lebesgue
  an_04_04_thm_36 --> an_04_05_cor_lebesgue
  an_04_04_cor_disjoint --> an_04_05_cor_lebesgue
  an_04_02_thm_lattice_measures --> an_04_05_cor_lebesgue
  an_04_05_cor_lebesgue --> an_04_05_cor_vector_lebesgue
  an_04_05_cor_51 --> an_04_05_cor_vector_lebesgue
  an_04_05_thm_52_54 --> an_04_05_cor_eps_delta
  an_04_04_thm_35 --> an_04_05_cor_eps_delta
  an_04_05_cor_eps_delta --> an_04_05_cor_continuous_test
  an_04_02_thm_lattice_measures --> an_04_05_cor_continuous_test
  an_04_05_thm_51 --> an_04_05_def_ext_vector
  an_04_05_def_base --> an_04_05_def_ext_vector
  an_04_04_thm_46 --> an_04_05_def_ext_vector
  an_04_05_thm_52_54 --> an_04_05_thm_54_2
  an_04_05_thm_51 --> an_04_05_thm_54_2
  an_04_05_cor_51 --> an_04_05_thm_54_2
  an_04_05_thm_52_54 --> an_04_05_cor_54_2
  an_04_03_cor_23_2 --> an_04_05_cor_54_2
  an_04_04_cor_39 --> an_04_05_cor_54_2
  an_04_05_thm_52_54 --> an_04_05_thm_54_3
  an_04_05_thm_51 --> an_04_05_thm_54_3
  an_04_04_cor_46 --> an_04_05_thm_54_4
  an_04_05_thm_52_54 --> an_04_05_thm_54_4
  an_04_04_thm_48_49 --> an_04_05_thm_54_4
  an_04_04_thm_50_5 --> an_04_05_thm_54_4
  an_04_02_def_radon --> an_04_06_def_image
  an_04_02_def_vector_measure --> an_04_06_def_image
  an_02_07_def_compact --> an_04_06_def_proper
  an_02_07_def_locally_compact --> an_04_06_def_proper
  an_04_06_def_proper --> an_04_06_thm_55
  an_02_07_thm_compact_closed --> an_04_06_thm_55
  an_02_07_thm_closed_in_compact --> an_04_06_thm_55
  an_04_06_def_proper --> an_04_06_thm_56
  an_02_08_thm_image_compact --> an_04_06_thm_56
  an_02_07_def_locally_compact --> an_04_06_thm_56
  an_02_07_thm_closed_in_compact --> an_04_06_thm_56
  an_02_07_thm_compact_closed --> an_04_06_thm_56
  an_04_06_def_image --> an_04_06_thm_57
  an_04_06_def_proper --> an_04_06_thm_57
  an_04_02_thm_extension --> an_04_06_thm_57
  an_04_02_def_support --> an_04_06_thm_57
  an_04_06_thm_57 --> an_04_06_thm_58
  an_04_06_thm_56 --> an_04_06_thm_58
  an_04_02_thm_extension --> an_04_06_thm_58
  an_04_02_def_positive --> an_04_06_thm_58
  an_04_03_def_meas_fn --> an_04_06_thm_59
  an_04_03_thm_21_22 --> an_04_06_thm_59
  an_04_04_thm_39 --> an_04_06_thm_59
  an_04_06_thm_59 --> an_04_06_thm_60
  an_04_03_def_integrable --> an_04_06_thm_60
  an_04_03_def_upper --> an_04_06_thm_60
  an_04_06_thm_60 --> an_04_06_cor_60
  an_04_06_thm_57 --> an_04_06_thm_61
  an_04_06_thm_58 --> an_04_06_thm_61
  an_04_06_thm_59 --> an_04_06_thm_61
  an_04_06_cor_60 --> an_04_06_thm_61
  an_04_06_thm_60 --> an_04_06_thm_61
  an_02_07_thm_closed_in_compact --> an_04_06_thm_61
  an_04_06_thm_60 --> an_04_06_def_notation
  an_04_05_thm_51 --> an_04_06_def_notation
  an_04_02_def_radon --> an_04_07_def_local_norm
  an_04_02_def_vector_measure --> an_04_07_def_local_norm
  an_04_04_thm_35 --> an_04_07_ex_densities
  an_04_02_def_ck --> an_04_07_def_narrow
  an_04_07_def_local_norm --> an_04_07_def_narrow
  an_04_07_def_narrow --> an_04_07_ex_1_4
  an_04_06_def_image --> an_04_07_ex_1_4
  an_04_06_def_notation --> an_04_07_ex_1_4
  an_04_04_thm_34 --> an_04_07_ex_1_4
  an_04_01_thm_sums --> an_04_07_ex_1_4
  an_02_08_thm_heine_cantor --> an_04_07_ex_1_4
  an_04_02_def_radon --> an_04_07_ex_1_4
  an_04_04_thm_35 --> an_04_07_ex_1_4
  an_04_02_def_positive --> an_04_07_def_upper_riemann
  an_04_01_def_upper --> an_04_07_def_upper_riemann
  an_04_07_def_upper_riemann --> an_04_07_def_riemann_integrable
  an_04_02_def_decomposable --> an_04_07_def_riemann_integrable
  an_04_07_def_narrow --> an_04_07_thm_62
  an_04_07_def_riemann_integrable --> an_04_07_thm_62
  an_04_07_def_riemann_integrable --> an_04_07_thm_63
  an_04_04_cor_lusin --> an_04_07_thm_63
  an_04_03_thm_32 --> an_04_07_thm_63
  an_04_04_thm_39_2 --> an_04_07_thm_63
  an_04_04_prop_lsc --> an_04_07_thm_63
  an_04_07_thm_62 --> an_04_07_cor_62_63
  an_04_07_thm_63 --> an_04_07_cor_62_63
  an_04_07_def_narrow --> an_04_07_thm_64
  an_04_01_thm_regulated --> an_04_07_thm_64
  an_04_07_lemma_baire --> an_04_07_thm_65
  an_02_13_def_banach --> an_04_07_thm_65
  an_02_11_thm_cauchy_bounded --> an_04_07_thm_65
  an_04_07_thm_65 --> an_04_07_cor_65
  an_04_02_def_ck --> an_04_07_cor_65
  an_02_15_def_uniform --> an_04_07_thm_66
  an_02_07_thm_heine_borel --> an_04_07_thm_66
  an_04_07_thm_66 --> an_04_07_cor_66
  an_04_07_cor_65 --> an_04_07_cor_66
  an_02_07_thm_heine_borel --> an_04_07_cor_66
  an_04_07_def_narrow --> an_04_07_thm_67
  an_04_07_thm_67 --> an_04_07_ex_dirac
  an_04_04_thm_35 --> an_04_07_ex_dirac
  an_04_07_ex_1_4 --> an_04_07_ex_dirac
  an_04_07_ex_dirac --> an_04_07_thm_68
  an_04_04_thm_35 --> an_04_07_thm_68
  an_04_07_def_narrow --> an_04_07_def_narrow_finite
  an_04_05_cor_54_2 --> an_04_07_def_narrow_finite
  an_04_07_thm_65 --> an_04_07_thm_69
  an_02_15_cor_bc_banach --> an_04_07_thm_69
  an_04_07_thm_62 --> an_04_07_thm_69_2_70
  an_04_07_thm_63 --> an_04_07_thm_69_2_70
  an_04_07_def_narrow_finite --> an_04_07_thm_69_2_70
  an_04_07_def_narrow --> an_04_07_thm_71
  an_04_07_def_narrow_finite --> an_04_07_thm_71
  an_04_07_cor_66 --> an_04_07_thm_72
  an_04_07_thm_71 --> an_04_07_thm_72
  an_04_08_thm_74 --> an_04_08_thm_73
  an_04_08_thm_75 --> an_04_08_thm_73
  an_04_02_def_radon --> an_04_08_thm_73
  an_04_02_thm_partition --> an_04_08_thm_74
  an_02_08_thm_heine_cantor --> an_04_08_thm_74
  an_04_08_thm_74 --> an_04_08_cor_74
  an_04_02_def_radon --> an_04_08_cor_74
  an_04_07_thm_66 --> an_04_08_thm_75
  an_04_02_def_radon --> an_04_08_thm_75
  an_04_02_def_ck --> an_04_08_thm_75
  an_04_08_thm_75 --> an_04_08_thm_16
  an_04_08_cor_74 --> an_04_08_thm_16
  an_04_02_thm_local_zero --> an_04_08_thm_76
  an_04_02_thm_support_local --> an_04_08_thm_76
  an_04_02_def_support --> an_04_08_thm_76
  an_04_08_lem_77_1 --> an_04_08_thm_77
  an_04_08_lem_77_2 --> an_04_08_thm_77
  an_04_04_thm_38 --> an_04_08_thm_77
  an_04_08_thm_75 --> an_04_08_thm_77
  an_04_04_thm_39_4 --> an_04_08_lem_77_1
  an_04_04_prop_lsc --> an_04_08_lem_77_1
  an_04_08_thm_75 --> an_04_08_lem_77_1
  an_04_02_cor_urysohn --> an_04_08_lem_77_1
  an_04_08_lem_77_1 --> an_04_08_lem_77_2
  an_04_04_thm_39_3 --> an_04_08_lem_77_2
  an_04_08_thm_77 --> an_04_08_thm_78
  an_04_04_thm_36 --> an_04_08_thm_78
  an_04_04_thm_39 --> an_04_08_thm_78
  an_04_08_thm_78 --> an_04_08_cor_78_1
  an_04_04_thm_39 --> an_04_08_cor_78_1
  an_04_08_thm_78 --> an_04_08_cor_78_2
  an_04_04_thm_39 --> an_04_08_cor_78_2
  an_04_08_thm_77 --> an_04_08_cor_78_2
  an_04_03_thm_26 --> an_04_08_cor_78_3
  an_04_03_thm_23_2 --> an_04_08_cor_78_4
  an_04_08_cor_78_3 --> an_04_08_cor_78_4
  an_04_03_thm_borel --> an_04_08_cor_78_4
  an_04_08_lem_79 --> an_04_08_thm_79
  an_04_08_thm_77 --> an_04_08_thm_79
  an_04_08_thm_78 --> an_04_08_thm_79
  an_04_04_thm_45 --> an_04_08_thm_79
  an_04_03_def_outer_open --> an_04_08_lem_79
  an_04_08_thm_79 --> an_04_08_cor_79_1
  an_04_08_thm_79 --> an_04_08_cor_79_2
  an_04_05_def_product --> an_04_08_cor_79_2
  an_04_08_cor_74 --> an_04_08_cor_79_2
  an_04_08_thm_75 --> an_04_08_thm_80
  an_04_07_cor_66 --> an_04_08_thm_80
  an_04_07_cor_65 --> an_04_08_thm_80
  an_04_07_thm_68 --> an_04_08_cor_80
  an_04_08_thm_80 --> an_04_08_cor_80
  an_04_02_cor_decomposable --> an_04_08_thm_80_2
  an_04_08_cor_80 --> an_04_08_thm_80_2
  an_04_07_cor_66 --> an_04_08_thm_80_2
  an_04_08_thm_80_2 --> an_04_08_cor_80_2
  an_04_05_def_base --> an_04_09_def_symbol
  an_04_05_def_product --> an_04_09_def_symbol
  an_04_09_def_symbol --> an_04_09_thm_81
  an_04_09_def_symbol --> an_04_09_def_indefinite
  an_04_09_thm_81 --> an_04_09_thm_82
  an_04_04_thm_35 --> an_04_09_thm_83
  an_04_05_def_base --> an_04_09_thm_83
  an_04_05_def_product --> an_04_09_thm_83
  an_04_09_thm_83 --> an_04_09_cor_83
  an_03_02_def_regulated --> an_04_09_cor_83
  an_04_01_thm_regulated --> an_04_09_cor_83
  an_04_03_thm_23 --> an_04_09_cor_83
  an_04_09_prop_6_2 --> an_04_09_thm_83_2
  an_04_09_def_variation --> an_04_09_thm_84
  an_03_02_def_regulated --> an_04_09_thm_84
  an_04_09_lem_1 --> an_04_09_thm_84_2
  an_04_09_lem_2 --> an_04_09_thm_84_2
  an_04_09_thm_83_2 --> an_04_09_thm_84_2
  an_04_09_def_variation --> an_04_09_thm_85
  an_04_09_thm_83_2 --> an_04_09_thm_86
  an_04_09_thm_86 --> an_04_09_cor_86
  an_04_09_thm_83_2 --> an_04_09_cor_86
  an_04_09_def_indefinite --> an_04_09_thm_87
  an_04_03_thm_32 --> an_04_09_thm_87
  an_04_04_thm_36 --> an_04_09_thm_87
  an_04_09_lem_1 --> an_04_09_thm_87
  an_04_09_thm_87 --> an_04_09_cor_87
  an_04_09_cor_83 --> an_04_09_cor_87
  an_04_09_thm_86 --> an_04_09_thm_88
  an_04_09_thm_84_2 --> an_04_09_thm_88
  an_02_10_thm_monotone_inverse --> an_04_09_thm_88
  an_04_06_thm_60 --> an_04_09_thm_88
  an_04_02_def_majorant --> an_04_09_thm_88
  an_04_05_thm_52_54 --> an_04_09_thm_88
  an_04_09_thm_88 --> an_04_09_cor_88
  an_04_05_thm_52_54 --> an_04_09_cor_88
  an_04_09_def_variation --> an_04_09_def_length
  an_04_09_thm_86 --> an_04_09_def_length
  an_04_09_thm_83_2 --> an_04_09_thm_length
  an_04_09_def_local_bv --> an_04_09_def_abscissa
  an_04_09_thm_84_2 --> an_04_09_def_abscissa
  an_04_09_def_abscissa --> an_04_09_thm_88_2
  an_04_08_thm_73 --> an_04_09_thm_88_2
  an_04_09_def_indefinite --> an_04_09_thm_89
  an_04_09_thm_81 --> an_04_09_thm_89
  an_04_09_thm_89 --> an_04_09_cor_89_1
  an_04_09_thm_82 --> an_04_09_cor_89_1
  an_03_07_thm_polynomial --> an_04_09_cor_89_1
  an_04_09_cor_89_1 --> an_04_09_cor_89_2
  an_04_09_thm_87 --> an_04_09_cor_89_2
  an_04_09_cor_87 --> an_04_09_cor_89_2
  an_04_09_def_abscissa --> an_04_09_cor_89_2
  an_04_09_cor_89_2 --> an_04_09_thm_89_2
  an_03_08_thm_inverse_function --> an_04_09_thm_89_2
  an_03_04_thm_chain --> an_04_09_thm_89_2
  an_03_05_cor_linear --> an_04_09_thm_89_2
  an_04_09_thm_89 --> an_04_09_thm_90
  an_03_05_cor_lipschitz --> an_04_09_cor_90_1
  an_04_09_thm_90 --> an_04_09_cor_90_1
  an_04_09_cor_88 --> an_04_09_cor_90_1
  an_04_09_def_abscissa --> an_04_09_cor_90_2
  an_04_09_thm_90 --> an_04_09_cor_90_2
  an_04_09_thm_89_2 --> an_04_09_cor_90_2
  an_04_09_cor_89_1 --> an_04_09_thm_91
  an_03_07_thm_polynomial --> an_04_09_thm_91
  an_04_08_thm_77 --> an_04_09_thm_91
  an_04_08_thm_16 --> an_04_09_thm_91
  an_04_09_thm_91 --> an_04_09_cor_91_1
  an_04_09_cor_91_1 --> an_04_09_cor_91_2
  an_04_09_cor_91_2 --> an_04_09_cor_91_3
  an_03_06_thm_comp_cm --> an_04_09_cor_91_3
  an_03_07_thm_taylor_lagrange --> an_04_09_cor_91_3
  an_03_07_thm_taylor_bound --> an_04_09_cor_91_3
  an_03_07_thm_taylor_peano --> an_04_09_cor_91_3
  an_03_04_thm_bilinear_comp --> an_04_09_thm_92
  an_04_09_cor_89_1 --> an_04_09_thm_92
  an_04_05_thm_52_54 --> an_04_09_thm_92
  an_04_05_cor_51 --> an_04_09_thm_92
  an_04_08_thm_79 --> an_04_09_thm_92
  an_04_08_thm_77 --> an_04_09_thm_92
  an_04_05_def_ext_vector --> an_04_09_thm_92
  an_04_09_thm_89 --> an_04_09_thm_93
  an_04_09_cor_89_1 --> an_04_09_thm_93
  an_03_04_thm_chain --> an_04_09_thm_93
  an_04_09_thm_93 --> an_04_09_thm_94
  an_04_02_thm_partition --> an_04_09_thm_94
  an_02_10_thm_monotone_inverse --> an_04_09_thm_94
  an_04_09_thm_94 --> an_04_09_cor_94
  an_04_06_def_image --> an_04_09_cor_94
  an_04_06_thm_60 --> an_04_09_cor_94
  an_04_05_thm_51 --> an_04_09_cor_94
  an_04_09_def_indefinite --> an_04_09_def_improper
  an_04_09_def_symbol --> an_04_09_def_improper
  an_04_04_thm_36 --> an_04_09_thm_97
  an_04_04_thm_35 --> an_04_09_thm_97
  an_04_03_def_measurable --> an_04_09_thm_97
  an_04_09_thm_97 --> an_04_09_cor_97
  an_04_09_thm_89 --> an_04_09_cor_97
  an_04_09_thm_92 --> an_04_09_thm_98
  an_04_09_def_improper --> an_04_09_thm_98
  an_04_09_thm_98 --> an_04_09_cor_98
  an_04_09_thm_88 --> an_04_09_cor_98
  an_04_09_thm_87 --> an_04_09_cor_98
  an_04_09_cor_94 --> an_04_09_thm_99
  an_04_09_def_improper --> an_04_09_thm_99
  an_04_09_def_improper --> an_04_09_def_pv
  an_04_09_def_pv --> an_04_09_thm_100
  an_04_09_thm_93 --> an_04_09_thm_100
  an_04_04_thm_35 --> an_04_09_thm_101
  an_04_09_cor_97 --> an_04_09_thm_101
  an_04_09_thm_100 --> an_04_09_thm_101
  an_04_09_thm_94 --> an_04_10_thm_102
  an_04_08_thm_77 --> an_04_10_thm_102
  an_03_08_thm_implicit --> an_04_10_thm_102
  an_04_02_thm_partition --> an_04_10_thm_102
  an_03_04_cor_jacobian_det --> an_04_10_thm_102
  an_04_10_thm_102 --> an_04_10_cor_102_1
  an_04_06_def_image --> an_04_10_cor_102_1
  an_04_06_def_notation --> an_04_10_cor_102_1
  an_04_10_cor_102_1 --> an_04_10_cor_102_2
  an_04_06_thm_60 --> an_04_10_cor_102_2
  an_04_05_thm_51 --> an_04_10_cor_102_2
  an_04_10_cor_102_2 --> an_04_10_cor_102_3
  an_04_03_def_measurable --> an_04_10_cor_102_3
  an_04_10_cor_102_3 --> an_04_10_cor_102_5
  an_04_08_cor_78_3 --> an_04_10_cor_102_5
  an_04_10_cor_102_5 --> an_04_10_cor_102_5_2
  an_04_10_cor_102_3 --> an_04_10_cor_102_6
  an_04_10_cor_102_2 --> an_04_10_thm_polar
  an_04_10_cor_102_2 --> an_04_10_thm_spherical
  al_05_05_def_orthonormal --> an_04_10_thm_spherical
  an_04_10_cor_102_5 --> an_04_10_thm_102_2
  an_04_10_thm_102_2 --> an_04_10_cor_102_2_1
  an_03_09_def_abstract --> an_04_10_cor_102_2_1
  an_03_09_def_ck_map --> an_04_10_cor_102_2_1
  an_04_10_thm_102_2 --> an_04_10_cor_102_2_2
  an_04_10_cor_102_2 --> an_04_10_cor_102_2_2
  an_04_06_def_proper --> an_04_10_cor_102_2_2
  an_04_04_thm_36 --> an_04_10_cor_102_2_2
  an_04_10_cor_102_1 --> an_04_10_thm_103
  al_05_05_def_orthonormal --> an_04_10_thm_103
  an_04_10_cor_102_5_2 --> an_04_10_thm_103_2
  an_04_10_thm_103 --> an_04_10_thm_103_2
  an_04_10_thm_103 --> an_04_10_def_n_area
  an_04_10_def_n_area --> an_04_10_thm_104
  an_04_10_cor_102_5_2 --> an_04_10_thm_104
  an_04_10_thm_104 --> an_04_10_cor_hadamard
  an_04_10_cor_102_5 --> an_04_10_thm_105
  an_04_10_def_n_area --> an_04_10_thm_105
  an_04_10_def_n_area --> an_04_10_def_surface_area
  an_03_09_def_parametric_manifold --> an_04_10_def_surface_area
  an_04_10_def_surface_area --> an_04_10_thm_106
  an_04_10_cor_102_2 --> an_04_10_thm_106
  an_03_04_cor_jacobian_det --> an_04_10_thm_106
  an_04_10_thm_106 --> an_04_10_thm_107
  an_04_02_thm_gluing_measures --> an_04_10_thm_107
  an_03_09_cor_transition --> an_04_10_thm_107
  an_03_09_def_abstract --> an_04_10_thm_107
  an_04_10_thm_107 --> an_04_10_cor_107
  an_04_10_cor_102_2_1 --> an_04_10_cor_107
  an_02_07_thm_finite_dim_compact --> an_04_10_cor_107
  an_04_10_thm_107 --> an_04_10_def_solid_angle
  an_04_10_def_solid_angle --> an_04_10_thm_solid_angle
  an_04_10_thm_105 --> an_04_10_thm_solid_angle
  an_04_10_cor_107 --> an_04_10_thm_solid_angle
  an_04_10_thm_104 --> an_04_10_thm_108
  an_04_10_cor_102_2 --> an_04_10_thm_108
  an_04_08_thm_77 --> an_04_10_thm_108
  an_03_08_thm_implicit --> an_04_10_thm_108
  an_04_02_thm_partition --> an_04_10_thm_108
  an_03_09_thm_tangent --> an_04_10_thm_108
  an_04_10_thm_108 --> an_04_10_cor_108_2
  an_04_10_cor_107 --> an_04_10_cor_108_2
  an_04_06_thm_60 --> an_04_10_cor_108_2
  an_04_05_thm_51 --> an_04_10_cor_108_2
  an_04_10_cor_108_2 --> an_04_10_cor_108_4
  an_04_09_cor_97 --> an_04_10_cor_108_4
  an_04_04_thm_35 --> an_04_11_thm_110
  an_03_05_thm_mvt --> an_04_11_thm_111
  an_03_05_cor_linear --> an_04_11_thm_111
  an_02_15_thm_continuity_limit --> an_04_11_thm_111
  an_02_15_def_locally_uniform --> an_04_11_thm_111
  an_04_11_thm_111 --> an_04_11_cor_111
  an_02_15_cor_bc_banach --> an_04_11_cor_111
  an_02_13_thm_bilinear_space --> an_04_11_cor_111
  an_03_04_thm_chain --> an_04_11_prop_log
  an_04_09_thm_89 --> an_04_11_prop_log
  an_03_05_thm_mvt --> an_04_11_prop_log
  an_04_11_prop_log --> an_04_11_thm_112
  an_04_11_thm_111 --> an_04_11_thm_112
  an_02_16_def_product --> an_04_11_thm_112
  an_02_16_prop_locally_uniform_product --> an_04_11_thm_112
  an_04_04_thm_35 --> an_04_11_thm_114
  an_03_05_cor_linear --> an_04_11_thm_115
  an_04_04_thm_35 --> an_04_11_thm_115
  an_04_11_thm_114 --> an_04_11_thm_115
  an_02_13_thm_L_complete --> an_04_11_thm_115
  an_04_11_thm_115 --> an_04_11_thm_leibniz
  an_04_09_thm_89 --> an_04_11_thm_leibniz
  an_03_05_thm_c1_partials --> an_04_11_thm_leibniz
  an_03_04_thm_chain --> an_04_11_thm_leibniz
  an_04_09_def_improper --> an_04_11_def_uniform_improper
  an_02_15_def_uniform --> an_04_11_def_uniform_improper
  an_04_11_def_uniform_improper --> an_04_11_thm_116_117
  an_02_15_thm_continuity_limit --> an_04_11_thm_116_117
  an_04_11_thm_115 --> an_04_11_thm_116_117
  an_04_11_thm_111 --> an_04_11_thm_116_117
  an_04_11_thm_116_117 --> an_04_11_thm_118
  an_04_11_thm_115 --> an_04_11_thm_118
  an_04_09_cor_98 --> an_04_11_thm_118
  an_04_04_thm_35 --> an_04_11_thm_118
  an_04_09_cor_91_2 --> an_04_11_thm_119
  an_04_11_thm_115 --> an_04_11_thm_119
  an_04_11_thm_119 --> an_04_11_cor_119
  an_03_09_cor_hypersurface --> an_04_11_cor_119
  an_03_07_thm_faa_di_bruno --> an_04_11_cor_119
  an_04_09_cor_91_2 --> an_04_11_thm_120
  an_04_11_thm_115 --> an_04_11_thm_120
  an_03_01_def_affine --> an_05_01_def_ode
  an_03_03_def_derivative_vector --> an_05_01_def_ode
  an_02_03_def_continuity --> an_05_01_def_ode
  an_05_01_def_ode --> an_05_01_prop_c1
  an_02_03_thm_composition --> an_05_01_prop_c1
  an_03_06_thm_comp_cm --> an_05_01_prop_c1
  an_05_01_def_ode --> an_05_01_thm_reduction
  an_03_03_thm_product_target --> an_05_01_thm_reduction
  an_03_06_def_second --> an_05_01_thm_reduction
  an_05_01_def_ode --> an_05_01_def_regular
  an_05_01_thm_reduction --> an_05_01_def_regular
  an_05_01_def_ode --> an_05_01_def_cauchy_condition
  an_05_01_thm_reduction --> an_05_01_def_cauchy_condition
  an_02_13_def_banach --> an_05_01_prop_integral
  an_05_01_def_cauchy_condition --> an_05_01_prop_integral
  an_04_09_cor_89_1 --> an_05_01_prop_integral
  an_05_01_prop_c1 --> an_05_01_prop_integral
  an_05_01_def_ode --> an_05_02_def_safety
  an_05_01_def_ode --> an_05_02_def_lipschitz
  an_05_02_def_safety --> an_05_02_thm_1
  an_05_02_def_lipschitz --> an_05_02_thm_1
  an_05_01_prop_integral --> an_05_02_thm_1
  an_02_12_thm_iterate --> an_05_02_thm_1
  an_02_15_thm_bounded_complete --> an_05_02_thm_1
  an_05_02_thm_1 --> an_05_02_prop_picard
  an_05_02_thm_1 --> an_05_02_thm_volterra
  an_05_02_thm_1 --> an_05_02_thm_2
  an_02_09_thm_intervals --> an_05_02_thm_2
  an_05_02_thm_2 --> an_05_02_cor_maximal
  an_03_05_thm_limit_derivative --> an_05_02_cor_maximal
  an_05_01_def_ode --> an_05_02_thm_3
  an_03_03_def_derivative_vector --> an_05_02_thm_3
  an_05_02_thm_3 --> an_05_02_thm_gronwall
  an_05_02_thm_1 --> an_05_02_thm_4
  an_05_02_thm_2 --> an_05_02_thm_4
  an_05_02_thm_gronwall --> an_05_02_thm_4
  an_05_02_thm_1 --> an_05_02_thm_5
  an_02_12_thm_parameter --> an_05_02_thm_5
  an_05_02_thm_4 --> an_05_02_thm_6
  an_05_02_thm_gronwall --> an_05_02_thm_6
  an_05_01_prop_c1 --> an_05_02_thm_8
  an_03_06_thm_comp_cm --> an_05_02_thm_8
  an_05_01_def_ode --> an_05_02_def_first_integral
  an_05_02_thm_1 --> an_05_02_thm_manifold
  an_05_02_thm_2 --> an_05_02_thm_manifold
  an_05_02_thm_5 --> an_05_02_thm_manifold
  an_03_09_thm_left_inverse --> an_05_02_thm_manifold
  an_05_02_thm_manifold --> an_05_02_cor_invariant
  an_05_02_thm_1 --> an_05_02_cor_invariant
  an_02_09_thm_intervals --> an_05_02_cor_invariant
  an_05_01_def_ode --> an_05_03_def_linear_ode
  an_02_13_thm_operator_space --> an_05_03_def_linear_ode
  an_05_02_thm_4 --> an_05_03_thm_9
  an_05_02_thm_8 --> an_05_03_thm_9
  an_05_03_thm_9 --> an_05_03_thm_10
  an_03_03_thm_linearity --> an_05_03_thm_10
  an_05_03_thm_10 --> an_05_03_cor_10
  al_02_02_thm_dimension --> an_05_03_cor_10
  an_05_03_def_linear_ode --> an_05_03_prop_reduction
  an_05_03_thm_10 --> an_05_03_def_resolvent
  an_05_02_thm_6 --> an_05_03_def_resolvent
  an_05_03_def_resolvent --> an_05_03_thm_11
  an_05_03_thm_9 --> an_05_03_thm_12
  an_02_13_thm_L_complete --> an_05_03_thm_12
  an_05_03_thm_11 --> an_05_03_thm_13
  an_05_03_thm_12 --> an_05_03_thm_13
  an_03_08_thm_inverse_op --> an_05_03_thm_13
  an_05_03_thm_12 --> an_05_03_thm_liouville
  al_08_04_thm_operator --> an_05_03_thm_liouville
  an_05_03_thm_10 --> an_05_03_thm_14
  an_05_03_thm_12 --> an_05_03_thm_15
  an_03_04_thm_bilinear_comp --> an_05_03_thm_15
  an_04_01_thm_linear_map --> an_05_03_thm_15
  an_05_03_thm_15 --> an_05_03_thm_green
  an_05_03_thm_11 --> an_05_03_prop_floquet
  an_05_03_thm_12 --> an_05_03_prop_floquet
  an_05_03_thm_15 --> an_05_03_thm_15_2
  an_03_08_thm_implicit --> an_05_03_thm_15_2
  an_03_11_thm_superposition --> an_05_03_thm_15_2
  an_05_02_thm_2 --> an_05_03_thm_15_2
  an_05_03_thm_15_2 --> an_05_03_prop_adjoint
  an_05_03_thm_15 --> an_05_03_prop_adjoint
  an_05_03_thm_13 --> an_05_03_prop_adjoint
  an_02_14_thm_bilinear_series --> an_05_04_thm_16
  an_04_11_cor_111 --> an_05_04_thm_16
  an_05_03_thm_12 --> an_05_04_thm_16
  an_05_03_thm_15 --> an_05_04_thm_16
  al_06_05_thm_4 --> an_05_04_thm_16
  an_05_04_thm_16 --> an_05_04_thm_17
  al_06_04_thm_1 --> an_05_04_thm_17
  al_06_04_prop_1 --> an_05_04_thm_17
  an_02_08_thm_dalembert --> an_05_04_def_char
  an_05_03_def_linear_ode --> an_05_04_def_char
  an_05_04_def_char --> an_05_04_thm_18
  an_05_03_cor_10 --> an_05_04_thm_18
  an_05_03_thm_green --> an_05_04_thm_19
  an_05_04_thm_16 --> an_05_04_thm_19
  an_05_04_thm_18 --> an_05_04_thm_20
  al_03_10_thm_partial --> an_05_04_thm_20
  an_05_04_thm_17 --> an_05_04_thm_21
  an_05_04_thm_18 --> an_05_04_thm_21
  an_05_04_thm_21 --> an_05_04_cor_21
  an_05_04_cor_21 --> an_05_04_prop_modes
  al_04_06_thm_sign --> an_06_01_thm_1
  al_02_04_prop_transposition --> an_06_01_thm_1
  an_06_01_thm_1 --> an_06_01_def_antisymmetric
  an_06_01_def_antisymmetric --> an_06_01_thm_2
  an_06_01_def_antisymmetric --> an_06_01_def_form
  al_08_04_def_skew --> an_06_01_def_form
  an_06_01_def_form --> an_06_01_thm_3
  an_06_01_thm_2 --> an_06_01_thm_4
  al_02_04_def_determinant --> an_06_01_thm_4
  an_06_01_thm_3 --> an_06_01_thm_5
  an_06_01_thm_4 --> an_06_01_thm_5
  an_06_01_thm_5 --> an_06_01_cor_5
  an_06_01_thm_2 --> an_06_01_def_wedge
  an_06_01_thm_4 --> an_06_01_def_wedge
  an_06_01_thm_5 --> an_06_01_thm_6
  an_06_01_def_wedge --> an_06_01_thm_6
  an_06_01_thm_6 --> an_06_01_thm_7_8
  an_06_01_def_wedge --> an_06_01_thm_7_8
  al_08_04_thm_super --> an_06_01_thm_7_8
  an_06_01_thm_7_8 --> an_06_01_cor_8
  an_06_01_thm_3 --> an_06_01_cor_8
  an_06_01_def_wedge --> an_06_01_thm_9
  an_06_01_cor_8 --> an_06_01_thm_9
  al_08_04_thm_1 --> an_06_01_thm_9
  an_06_01_def_wedge --> an_06_01_def_wedge_b
  al_02_04_thm_product --> an_06_02_def_orientation
  an_01_03_def_equivalence --> an_06_02_def_orientation
  an_06_02_def_orientation --> an_06_02_thm_two_classes
  an_06_01_cor_5 --> an_06_02_thm_forms
  an_06_01_thm_6 --> an_06_02_thm_forms
  an_06_02_thm_forms --> an_06_02_thm_10
  an_06_02_thm_10 --> an_06_02_rem_jacobian
  an_03_03_def_jacobian --> an_06_02_rem_jacobian
  an_06_02_thm_forms --> an_06_02_def_volume_form
  al_05_05_def_orthonormal --> an_06_02_def_volume_form
  an_04_10_cor_102_5_2 --> an_06_02_def_volume_form
  an_06_02_def_volume_form --> an_06_02_thm_alpha
  an_06_01_thm_6 --> an_06_02_thm_alpha
  an_06_02_thm_alpha --> an_06_02_thm_11
  an_03_01_thm_riesz --> an_06_02_thm_11
  an_04_10_thm_104 --> an_06_02_thm_11
  al_02_04_thm_laplace --> an_06_02_thm_11
  an_06_01_def_form --> an_06_03_def_differential_form
  an_03_06_def_cm --> an_06_03_def_differential_form
  an_06_03_def_differential_form --> an_06_03_thm_12
  an_06_01_thm_5 --> an_06_03_thm_12
  an_03_03_thm_product_target --> an_06_03_thm_12
  an_06_01_def_wedge --> an_06_03_def_wedge_forms
  an_06_01_thm_7_8 --> an_06_03_def_wedge_forms
  an_03_03_def_total --> an_06_03_def_df
  an_06_03_thm_12 --> an_06_03_def_df
  an_06_03_def_df --> an_06_03_thm_13
  an_06_03_thm_12 --> an_06_03_thm_13
  an_06_01_thm_9 --> an_06_03_thm_13
  an_06_03_def_differential_form --> an_06_03_def_pullback
  an_03_03_def_total --> an_06_03_def_pullback
  an_06_03_def_pullback --> an_06_03_thm_14
  an_06_03_def_wedge_forms --> an_06_03_thm_14
  an_06_03_def_df --> an_06_03_thm_14
  an_03_04_thm_chain --> an_06_03_thm_14
  an_06_03_thm_14 --> an_06_03_cor_14
  an_06_03_thm_13 --> an_06_03_cor_14
  an_06_03_def_pullback --> an_06_03_thm_14_2
  an_03_06_thm_comp_cm --> an_06_03_thm_14_2
  an_06_03_thm_12 --> an_06_03_thm_fields
  an_06_02_thm_alpha --> an_06_03_thm_fields
  an_06_02_thm_11 --> an_06_03_thm_fields
  an_06_03_thm_12 --> an_06_04_def_d
  an_06_03_def_df --> an_06_04_def_d
  an_06_04_def_d --> an_06_04_thm_15
  an_03_06_thm_schwarz --> an_06_04_thm_15
  an_03_03_thm_bilinear --> an_06_04_thm_15
  an_06_04_thm_15 --> an_06_04_cor_15
  an_06_04_thm_15 --> an_06_04_thm_16
  an_06_04_thm_15 --> an_06_04_def_closed
  an_06_03_thm_14 --> an_06_04_thm_17
  an_06_04_cor_15 --> an_06_04_thm_17
  an_06_03_thm_fields --> an_06_04_def_vector_analysis
  an_06_04_def_d --> an_06_04_def_vector_analysis
  an_06_04_thm_15 --> an_06_04_thm_18
  an_06_04_def_vector_analysis --> an_06_04_thm_18
  an_04_10_thm_102 --> an_06_04_thm_volume
  an_04_11_thm_115 --> an_06_04_thm_volume
  an_06_04_thm_17 --> an_06_04_thm_spherical
  an_06_04_def_vector_analysis --> an_06_04_thm_spherical
  an_06_04_thm_spherical --> an_06_04_prop_lame
  an_06_04_thm_15 --> an_06_04_thm_19
  an_06_04_def_closed --> an_06_04_thm_19
  an_04_11_thm_115 --> an_06_04_thm_19
  an_06_04_def_closed --> an_06_04_prop_cone
  an_04_11_thm_115 --> an_06_04_prop_cone
  an_06_04_thm_19 --> an_06_04_cor_19
  an_06_04_def_vector_analysis --> an_06_04_cor_19
  an_03_09_def_chart --> an_06_05_def_system
  an_03_09_thm_tangent --> an_06_05_def_system
  an_06_02_def_orientation --> an_06_05_def_system
  an_06_05_def_system --> an_06_05_thm_20
  an_03_09_cor_transition --> an_06_05_thm_20
  an_06_05_thm_20 --> an_06_05_thm_21
  an_02_09_def_connected --> an_06_05_thm_21
  an_06_05_def_system --> an_06_05_def_orientable
  an_06_05_thm_20 --> an_06_05_thm_atlas
  an_06_05_def_orientable --> an_06_05_thm_atlas
  an_06_05_thm_20 --> an_06_05_thm_22
  an_06_02_thm_forms --> an_06_05_thm_22
  an_06_03_def_differential_form --> an_06_05_thm_22
  an_06_02_thm_10 --> an_06_05_thm_24
  an_06_05_thm_22 --> an_06_05_thm_24
  an_06_05_thm_22 --> an_06_05_thm_mobius
  an_03_09_thm_tangent --> an_06_05_def_transverse
  an_06_05_def_transverse --> an_06_05_thm_26
  an_03_09_cor_hypersurface --> an_06_05_thm_26
  an_03_03_def_gradient --> an_06_05_thm_26
  an_03_09_cor_straighten --> an_06_05_thm_27
  an_06_05_thm_27 --> an_06_05_thm_28
  an_02_10_thm_union --> an_06_05_thm_28
  an_02_10_def_component --> an_06_05_thm_28
  an_06_05_thm_27 --> an_06_05_thm_29
  an_03_04_thm_chain --> an_06_05_thm_29
  an_06_05_thm_22 --> an_06_05_thm_30
  an_06_05_thm_26 --> an_06_05_thm_30
  an_06_02_def_orientation --> an_06_05_thm_30
  an_06_05_thm_30 --> an_06_05_cor_30
  an_06_05_thm_28 --> an_06_05_cor_30
  an_06_05_thm_mobius --> an_06_05_cor_30
  an_06_02_thm_11 --> an_06_05_cor_30
  an_06_03_def_pullback --> an_06_06_def_chart_measure
  an_06_05_def_system --> an_06_06_def_chart_measure
  an_04_05_def_product --> an_06_06_def_chart_measure
  an_04_10_cor_102_1 --> an_06_06_thm_31
  an_06_03_thm_14 --> an_06_06_thm_31
  an_04_02_thm_gluing_measures --> an_06_06_thm_31
  an_06_06_thm_31 --> an_06_06_def_integral
  an_04_05_def_ext_vector --> an_06_06_def_integral
  an_06_06_thm_31 --> an_06_06_thm_32
  an_04_10_thm_107 --> an_06_06_thm_32
  an_04_10_cor_107 --> an_06_06_thm_32
  an_06_01_thm_2 --> an_06_06_thm_32
  an_06_06_thm_32 --> an_06_06_thm_33
  an_06_05_thm_26 --> an_06_06_thm_33
  an_06_03_thm_fields --> an_06_06_thm_33
  an_06_06_thm_31 --> an_06_06_thm_34
  an_06_03_thm_14 --> an_06_06_thm_34
  an_06_06_def_integral --> an_06_06_def_singular
  an_06_03_def_pullback --> an_06_06_def_singular
  an_06_06_thm_34 --> an_06_06_thm_35
  an_06_06_def_singular --> an_06_06_thm_35
  an_06_06_thm_32 --> an_06_06_def_pseudo
  an_06_06_def_integral --> an_06_06_def_pseudo
  an_06_06_def_singular --> an_06_06_thm_36
  an_04_09_thm_88 --> an_06_06_thm_36
  an_04_09_def_length --> an_06_06_thm_36
  an_06_06_def_pseudo --> an_06_07_def_boundary
  an_03_09_def_manifold --> an_06_07_def_boundary
  an_06_05_thm_27 --> an_06_07_prop_sides
  an_06_05_thm_28 --> an_06_07_prop_sides
  an_06_07_def_boundary --> an_06_07_prop_sides
  an_06_05_thm_29 --> an_06_07_def_boundary_orientation
  an_06_05_thm_30 --> an_06_07_def_boundary_orientation
  an_06_07_prop_sides --> an_06_07_def_boundary_orientation
  an_06_07_def_boundary_orientation --> an_06_07_thm_37
  an_06_04_thm_17 --> an_06_07_thm_37
  an_06_06_def_singular --> an_06_07_thm_37
  an_04_08_thm_77 --> an_06_07_thm_37
  an_04_02_thm_partition --> an_06_07_thm_37
  an_03_09_cor_straighten --> an_06_07_thm_37
  an_06_07_def_boundary --> an_06_07_def_projection
  an_04_10_def_surface_area --> an_06_07_def_projection
  an_06_07_def_projection --> an_06_07_thm_38
  an_06_07_thm_37 --> an_06_07_thm_38
  an_04_08_thm_77 --> an_06_07_thm_38
  an_06_06_thm_32 --> an_06_07_thm_38
  an_03_09_thm_tangent --> an_06_07_thm_38
  an_06_06_thm_36 --> an_06_07_thm_39
  an_03_05_thm_mvt --> an_06_07_thm_39
  an_04_09_def_length --> an_06_07_thm_39
  an_06_07_thm_38 --> an_06_07_thm_riemann
  an_06_04_thm_15 --> an_06_07_thm_riemann
  an_06_07_thm_38 --> an_06_07_thm_classical
  an_06_07_thm_39 --> an_06_07_thm_classical
  an_06_03_thm_fields --> an_06_07_thm_classical
  an_06_04_def_vector_analysis --> an_06_07_thm_classical
  an_06_06_thm_33 --> an_06_07_thm_classical
  an_06_07_thm_classical --> an_06_07_thm_40
  an_06_04_thm_18 --> an_06_07_thm_40
  an_06_07_thm_40 --> an_06_07_cor_unique
  an_04_03_thm_26 --> an_06_07_cor_unique
  an_06_06_def_singular --> an_06_08_def_cycle
  an_06_07_def_boundary --> an_06_08_def_cycle
  an_06_04_def_closed --> an_06_08_def_cycle
  an_06_07_thm_37 --> an_06_08_thm_41
  an_06_08_def_cycle --> an_06_08_thm_41
  an_06_07_thm_37 --> an_06_08_thm_43
  an_06_03_def_differential_form --> an_06_08_thm_43
  an_06_08_thm_41 --> an_06_08_thm_44
  an_06_06_thm_35 --> an_06_08_thm_45
  an_02_09_thm_path_connected --> an_06_08_thm_45
  an_03_05_thm_c1_partials --> an_06_08_thm_45
  an_06_08_thm_45 --> an_06_08_cor_45
  an_06_08_def_cycle --> an_06_08_def_homology
  an_06_08_def_homology --> an_06_08_thm_47
  an_06_07_def_boundary_orientation --> an_06_08_thm_47
  an_06_08_thm_41 --> an_06_08_thm_49
  an_06_08_def_homology --> an_06_08_thm_49
  an_06_06_thm_35 --> an_06_08_thm_49
  an_02_09_def_path --> an_06_08_def_homotopy
  an_06_08_def_homotopy --> an_06_08_thm_51
  an_04_02_thm_partition --> an_06_08_thm_51
  an_02_08_prop_set_distance --> an_06_08_thm_51
  an_06_08_thm_51 --> an_06_08_thm_54
  an_06_08_thm_47 --> an_06_08_thm_54
  an_06_08_thm_49 --> an_06_08_thm_54
  an_06_08_thm_54 --> an_06_08_cor_54
  an_06_08_thm_51 --> an_06_08_cor_54
  an_06_07_thm_39 --> an_06_08_cor_54
  an_06_08_def_homotopy --> an_06_08_def_simply
  an_06_08_def_homotopy --> an_06_08_thm_55
  an_02_08_thm_heine_cantor --> an_06_08_thm_55
  an_06_08_thm_51 --> an_06_08_thm_57
  an_04_10_thm_102_2 --> an_06_08_thm_57
  an_04_10_def_solid_angle --> an_06_08_def_solid_angle
  an_06_03_thm_fields --> an_06_08_def_solid_angle
  an_06_08_def_solid_angle --> an_06_08_thm_58
  an_06_08_thm_58 --> an_06_08_cor_58
  an_06_08_thm_41 --> an_06_08_cor_58
  an_06_08_thm_57 --> an_06_08_cor_58
  an_06_08_thm_55 --> an_06_08_cor_58
  an_06_08_thm_45 --> an_06_08_thm_59
  an_06_08_thm_54 --> an_06_08_thm_59
  an_06_08_def_simply --> an_06_08_thm_59
  an_06_08_def_homology --> an_06_08_thm_60
  an_06_08_thm_60 --> an_06_08_thm_61
  an_06_08_thm_58 --> an_06_08_thm_61
  an_06_08_thm_51 --> an_06_08_thm_61
  an_03_08_thm_inverse_function --> an_06_08_thm_61
  an_04_10_thm_102_2 --> an_06_08_thm_61
  an_06_08_thm_61 --> an_06_08_cor_61
  an_06_08_cor_54 --> an_06_08_cor_61
  an_06_08_thm_61 --> an_06_08_def_index
  an_06_08_def_index --> an_06_08_thm_62
  an_06_08_thm_51 --> an_06_08_thm_62
  an_06_08_thm_54 --> an_06_08_thm_62
  an_06_08_thm_61 --> an_06_08_thm_63
  an_06_08_thm_62 --> an_06_08_thm_63
  an_06_05_thm_28 --> an_06_08_thm_63
  an_06_08_thm_61 --> an_06_08_thm_64
  an_06_08_thm_49 --> an_06_08_thm_64
  an_06_08_def_index --> an_06_08_def_degree
  an_06_07_def_boundary --> an_06_08_def_degree
  an_06_08_def_degree --> an_06_08_thm_68
  an_06_08_thm_62 --> an_06_08_thm_68
  an_06_08_thm_61 --> an_06_08_thm_68
  an_06_08_thm_68 --> an_06_08_cor_68
  an_02_04_def_equivalent --> an_06_08_cor_68
  an_06_08_def_index --> an_06_08_thm_69
  an_06_08_thm_62 --> an_06_08_thm_69
  an_06_08_thm_58 --> an_06_08_thm_69
  al_01_06_def_basis --> an_07_01_thm_1
  an_07_01_thm_1 --> an_07_01_prop_split
  an_07_01_thm_1 --> an_07_01_cor_cr
  an_03_03_def_total --> an_07_01_cor_cr
  an_07_01_cor_cr --> an_07_01_cor_constant
  an_03_05_cor_linear --> an_07_01_cor_constant
  an_03_03_def_total --> an_07_01_def_wirtinger
  an_07_01_prop_split --> an_07_01_def_wirtinger
  an_07_01_def_wirtinger --> an_07_01_cor_dbar
  an_07_01_cor_cr --> an_07_01_cor_dbar
  an_06_04_def_d --> an_07_01_thm_2
  an_07_01_def_wirtinger --> an_07_01_thm_2
  an_07_01_cor_dbar --> an_07_01_thm_3
  an_03_06_thm_schwarz --> an_07_01_thm_3
  an_06_08_thm_59 --> an_07_01_thm_4
  an_07_01_cor_cr --> an_07_01_thm_4
  an_03_03_def_total --> an_07_02_def_holomorphic
  an_07_01_thm_2 --> an_07_02_thm_5
  an_07_01_cor_dbar --> an_07_02_thm_5
  an_07_02_thm_5 --> an_07_02_thm_6
  an_06_08_thm_41 --> an_07_02_thm_6
  an_06_08_thm_43 --> an_07_02_thm_6
  an_07_02_thm_5 --> an_07_02_thm_7
  an_06_08_thm_59 --> an_07_02_thm_7
  an_07_01_cor_dbar --> an_07_02_thm_7
  an_07_02_def_log --> an_07_02_thm_8
  an_07_02_thm_7 --> an_07_02_thm_8
  an_03_08_thm_inverse_function --> an_07_02_thm_8
  an_07_02_thm_6 --> an_07_02_thm_9
  an_06_08_thm_64 --> an_07_02_cor_index
  an_06_08_def_index --> an_07_02_cor_index
  an_07_02_thm_9 --> an_07_02_prop_jump
  an_07_02_thm_9 --> an_07_03_thm_10
  an_04_11_thm_115 --> an_07_03_thm_10
  an_07_03_thm_10 --> an_07_03_cor_smooth
  an_07_01_thm_3 --> an_07_03_cor_smooth
  an_07_01_thm_4 --> an_07_03_cor_smooth
  an_07_03_thm_10 --> an_07_03_cor_exp
  an_07_02_thm_7 --> an_07_03_cor_exp
  an_04_11_prop_log --> an_07_03_cor_exp
  an_07_03_thm_10 --> an_07_03_cor_cauchy
  an_07_03_cor_cauchy --> an_07_03_cor_cauchy_normed
  an_03_06_def_cm --> an_07_03_cor_cauchy_normed
  an_07_03_cor_cauchy --> an_07_03_cor_strict
  an_07_03_thm_10 --> an_07_03_thm_11
  an_07_02_thm_9 --> an_07_03_thm_11
  an_03_07_thm_taylor_unique --> an_07_03_def_analytic
  an_07_03_thm_11 --> an_07_03_cor_analytic
  an_07_01_thm_4 --> an_07_03_cor_analytic
  an_07_03_thm_11 --> an_07_03_cor_identity
  an_07_03_cor_analytic --> an_07_03_cor_identity
  an_02_10_def_component --> an_07_03_cor_identity
  an_07_02_thm_9 --> an_07_03_thm_12
  an_07_01_thm_4 --> an_07_03_thm_12
  an_07_03_thm_12 --> an_07_03_cor_maximum
  an_07_03_cor_identity --> an_07_03_cor_maximum
  an_07_03_cor_exp --> an_07_03_cor_maximum
  an_07_03_cor_maximum --> an_07_03_cor_dalembert
  an_02_08_thm_extreme_value --> an_07_03_cor_dalembert
  an_02_08_thm_dalembert --> an_07_03_cor_dalembert
  an_06_08_cor_68 --> an_07_03_cor_dalembert
  an_07_03_thm_12 --> an_07_03_cor_boundary
  an_02_08_thm_extreme_value --> an_07_03_cor_boundary
  an_07_03_cor_boundary --> an_07_03_cor_compact
  an_07_03_cor_boundary --> an_07_03_cor_interior
  an_07_03_cor_cauchy --> an_07_03_cor_interior
  an_07_03_cor_cauchy_normed --> an_07_03_cor_interior
  an_07_03_thm_12 --> an_07_03_cor_lp
  an_07_03_cor_cauchy_normed --> an_07_03_thm_13
  an_07_03_cor_analytic --> an_07_03_thm_13
  an_07_03_thm_13 --> an_07_03_cor_liouville
  an_07_01_thm_4 --> an_07_03_cor_liouville
  an_02_13_def_normed_algebra --> an_07_03_def_spectrum
  an_07_03_thm_13 --> an_07_03_thm_14
  an_02_14_thm_neumann --> an_07_03_thm_14
  an_02_14_cor_open_units --> an_07_03_thm_14
  an_03_08_thm_inverse_op --> an_07_03_thm_14
  an_07_03_thm_14 --> an_07_03_cor_mazur
  an_07_03_cor_boundary --> an_07_03_thm_15
  an_07_03_cor_interior --> an_07_03_thm_15
  an_04_11_thm_111 --> an_07_03_thm_15
  an_02_15_thm_bounded_complete --> an_07_03_thm_15
  an_07_03_thm_15 --> an_07_03_cor_15
  an_02_15_cor_bc_banach --> an_07_03_cor_15
  an_01_02_def_map --> al_01_01_def_operation
  an_01_01_def_cartesian_product --> al_01_01_def_operation
  al_01_01_def_operation --> al_01_01_def_operation_properties
  an_01_02_def_composition --> al_01_01_prop_composition_monoid
  an_01_02_thm_composition_props --> al_01_01_prop_composition_monoid
  al_01_01_def_operation_properties --> al_01_01_prop_composition_monoid
  al_01_01_def_operation_properties --> al_01_01_prop_cross_product
  al_01_01_def_operation --> al_01_01_def_isomorphism
  an_01_02_def_injective --> al_01_01_def_isomorphism
  al_01_01_def_isomorphism --> al_01_01_prop_exp_isomorphism
  al_01_01_def_isomorphism --> al_01_01_prop_translations_isomorphism
  al_01_01_prop_composition_monoid --> al_01_01_prop_translations_isomorphism
  al_01_01_def_isomorphism --> al_01_01_thm_isomorphism_equivalence
  an_01_02_thm_composition_props --> al_01_01_thm_isomorphism_equivalence
  an_01_03_def_equivalence --> al_01_01_thm_isomorphism_equivalence
  al_01_01_def_isomorphism --> al_01_01_thm_transfer
  al_01_01_def_operation_properties --> al_01_01_thm_transfer
  al_01_01_thm_isomorphism_equivalence --> al_01_01_thm_transfer
  al_01_01_def_operation --> al_01_02_def_abelian_group
  al_01_01_def_operation_properties --> al_01_02_def_abelian_group
  al_01_02_def_abelian_group --> al_01_02_prop_zero_unique
  al_01_02_prop_one_sided --> al_01_02_prop_zero_unique
  al_01_02_def_abelian_group --> al_01_02_prop_neg_unique
  al_01_02_prop_zero_unique --> al_01_02_prop_neg_unique
  al_01_02_def_abelian_group --> al_01_02_thm_subtraction
  al_01_01_def_operation --> al_01_02_thm_subtraction
  al_01_02_def_abelian_group --> al_01_02_prop_one_sided
  al_01_01_def_operation_properties --> al_01_02_thm_general_associativity
  al_01_02_def_abelian_group --> al_01_02_def_abelian_group_mult
  al_01_01_def_operation_properties --> al_01_02_prop_identities_inherited
  al_01_02_def_abelian_group --> al_01_02_prop_identities_inherited
  al_01_02_def_abelian_group --> al_01_02_def_subgroup
  al_01_02_def_abelian_group_mult --> al_01_02_def_subgroup
  al_01_02_def_subgroup --> al_01_02_prop_subgroup_criterion
  al_01_02_prop_identities_inherited --> al_01_02_prop_subgroup_criterion
  al_01_02_thm_subtraction --> al_01_02_prop_subgroup_criterion
  al_01_02_prop_neg_unique --> al_01_02_prop_subgroup_criterion
  al_01_02_def_subgroup --> al_01_02_thm_subgroups_of_z
  al_01_02_prop_subgroup_criterion --> al_01_02_thm_subgroups_of_z
  al_01_02_def_subgroup --> al_01_02_thm_subgroups_of_r
  al_01_02_thm_subgroups_of_z --> al_01_02_thm_subgroups_of_r
  an_01_04_def_supremum --> al_01_02_thm_subgroups_of_r
  an_01_04_prop_extended_complete --> al_01_02_thm_subgroups_of_r
  al_01_02_def_abelian_group --> al_01_03_def_ring
  al_01_01_def_operation --> al_01_03_def_ring
  al_01_03_def_ring --> al_01_03_prop_ring_consequences
  al_01_02_thm_subtraction --> al_01_03_prop_ring_consequences
  al_01_02_prop_neg_unique --> al_01_03_prop_ring_consequences
  al_01_03_def_ring --> al_01_03_def_ring_properties
  al_01_01_def_operation_properties --> al_01_03_def_ring_properties
  al_01_03_def_ring_properties --> al_01_03_prop_unity
  al_01_03_prop_ring_consequences --> al_01_03_prop_unity
  al_01_03_def_ring --> al_01_03_prop_ring_examples
  al_01_01_prop_cross_product --> al_01_03_prop_ring_examples
  al_01_03_def_ring --> al_01_03_prop_boolean_ring
  an_01_01_def_union_intersection --> al_01_03_prop_boolean_ring
  an_01_01_def_complement --> al_01_03_prop_boolean_ring
  al_01_01_thm_transfer --> al_01_03_prop_boolean_ring
  al_01_03_def_ring_properties --> al_01_03_def_invertible
  al_01_02_prop_neg_unique --> al_01_03_def_invertible
  al_01_03_def_ring_properties --> al_01_03_def_field
  al_01_03_def_invertible --> al_01_03_def_field
  al_01_03_prop_unity --> al_01_03_def_field
  al_01_03_def_field --> al_01_03_prop_field_no_zero_divisors
  al_01_03_prop_ring_consequences --> al_01_03_prop_field_no_zero_divisors
  al_01_02_def_abelian_group_mult --> al_01_03_prop_field_no_zero_divisors
  al_01_03_def_ring --> al_01_03_def_zero_divisor
  an_01_06_def_quantifiers --> al_01_03_def_zero_divisor
  al_01_03_def_zero_divisor --> al_01_03_thm_cancellation
  al_01_03_prop_ring_consequences --> al_01_03_thm_cancellation
  al_01_03_def_ring --> al_01_03_def_subring
  al_01_02_def_subgroup --> al_01_03_def_subring
  al_01_03_def_subring --> al_01_03_def_subfield
  al_01_03_def_field --> al_01_03_def_subfield
  al_01_03_def_subfield --> al_01_03_prop_subfield_criterion
  al_01_02_prop_subgroup_criterion --> al_01_03_prop_subfield_criterion
  al_01_03_def_subfield --> al_01_03_prop_q_prime
  al_01_03_prop_subfield_criterion --> al_01_03_prop_q_prime
  al_01_03_def_field --> al_01_04_prop_unique_form
  al_01_03_prop_field_no_zero_divisors --> al_01_04_prop_unique_form
  al_01_03_def_ring --> al_01_04_def_complex_pairs
  al_01_02_def_abelian_group --> al_01_04_def_complex_pairs
  al_01_04_def_complex_pairs --> al_01_04_thm_construction
  al_01_03_def_field --> al_01_04_thm_construction
  al_01_01_def_isomorphism --> al_01_04_thm_construction
  al_01_01_def_isomorphism --> al_01_04_prop_conjugation
  al_01_04_thm_construction --> al_01_04_thm_de_moivre
  al_01_03_def_field --> al_01_04_thm_de_moivre
  al_01_04_thm_de_moivre --> al_01_04_thm_roots
  al_01_01_def_isomorphism --> al_01_04_prop_real_rigid
  al_01_03_def_subfield --> al_01_04_def_complex_axiomatic
  al_01_04_thm_construction --> al_01_04_thm_unique
  al_01_04_def_complex_axiomatic --> al_01_04_thm_unique
  al_01_01_def_isomorphism --> al_01_04_thm_unique
  al_01_04_prop_unique_form --> al_01_04_thm_unique
  an_01_03_def_quotient_set --> al_01_05_def_compatible
  al_01_01_def_operation --> al_01_05_def_compatible
  al_01_05_def_compatible --> al_01_05_prop_identities_pass
  an_01_03_def_equivalence --> al_01_05_def_congruence
  al_01_05_def_compatible --> al_01_05_thm_zn_ring
  al_01_05_prop_identities_pass --> al_01_05_thm_zn_ring
  al_01_03_def_ring --> al_01_05_thm_zn_ring
  al_01_05_thm_zn_ring --> al_01_05_thm_field_iff_prime
  al_01_03_def_field --> al_01_05_thm_field_iff_prime
  al_01_03_prop_field_no_zero_divisors --> al_01_05_thm_field_iff_prime
  al_01_05_thm_zn_ring --> al_01_05_prop_units
  al_01_03_def_invertible --> al_01_05_prop_units
  al_01_03_def_field --> al_01_05_def_characteristic
  al_01_05_def_characteristic --> al_01_05_prop_char_prime
  al_01_03_prop_field_no_zero_divisors --> al_01_05_prop_char_prime
  al_01_05_def_characteristic --> al_01_05_thm_frobenius
  al_01_05_prop_char_prime --> al_01_05_thm_frobenius
  al_01_05_thm_frobenius --> al_01_05_prop_fermat
  al_01_02_def_abelian_group --> al_01_06_def_vector_space
  al_01_03_def_field --> al_01_06_def_vector_space
  al_01_06_def_vector_space --> al_01_06_prop_consequences
  al_01_03_prop_ring_consequences --> al_01_06_prop_consequences
  al_01_02_prop_neg_unique --> al_01_06_prop_consequences
  al_01_06_def_vector_space --> al_01_06_def_subspace
  al_01_02_def_subgroup --> al_01_06_def_subspace
  al_01_01_def_isomorphism --> al_01_06_def_isomorphism_vs
  al_01_06_def_vector_space --> al_01_06_def_basis
  al_01_06_def_basis --> al_01_06_thm_coordinates_iso
  al_01_06_def_isomorphism_vs --> al_01_06_thm_coordinates_iso
  al_01_06_def_vector_space --> al_01_07_def_algebra
  al_01_03_def_ring --> al_01_07_def_algebra
  al_01_03_prop_boolean_ring --> al_01_07_prop_power_set_algebra
  al_01_07_def_algebra --> al_01_07_prop_power_set_algebra
  al_01_07_def_algebra --> al_01_07_thm_structure_constants
  al_01_06_def_basis --> al_01_07_thm_structure_constants
  al_01_07_thm_structure_constants --> al_01_07_def_quaternions
  al_01_07_thm_structure_constants --> al_01_07_prop_gf4
  al_01_03_def_field --> al_01_07_prop_gf4
  al_01_06_def_vector_space --> al_01_08_def_matrix_product
  al_01_08_def_matrix_product --> al_01_08_thm_associativity
  al_01_07_def_algebra --> al_01_08_thm_matrix_algebra
  al_01_08_thm_associativity --> al_01_08_thm_matrix_algebra
  al_01_07_thm_structure_constants --> al_01_08_prop_matrix_units
  al_01_08_def_matrix_product --> al_01_08_prop_matrix_units
  al_01_07_def_quaternions --> al_01_08_prop_matrix_models
  al_01_07_thm_structure_constants --> al_01_08_prop_matrix_models
  al_01_08_def_matrix_product --> al_01_08_thm_transpose
  al_01_03_def_field --> al_02_01_def_elementary
  al_02_01_def_elementary --> al_02_01_prop_equivalent
  al_01_03_def_field --> al_02_01_prop_equivalent
  al_02_01_def_elementary --> al_02_01_thm_echelon
  al_02_01_def_echelon --> al_02_01_thm_echelon
  al_01_03_def_field --> al_02_01_thm_echelon
  al_02_01_def_echelon --> al_02_01_def_triangular
  al_02_01_thm_echelon --> al_02_01_thm_three_cases
  al_02_01_prop_equivalent --> al_02_01_thm_three_cases
  al_02_01_def_triangular --> al_02_01_thm_three_cases
  al_02_01_thm_three_cases --> al_02_01_thm_homogeneous
  al_02_01_thm_echelon --> al_02_01_thm_homogeneous
  al_02_01_prop_equivalent --> al_02_01_thm_homogeneous
  al_01_06_def_subspace --> al_02_01_thm_structure
  al_01_08_def_matrix_product --> al_02_01_thm_structure
  al_01_08_prop_matrix_units --> al_02_01_thm_elementary_matrices
  al_01_08_thm_associativity --> al_02_01_thm_elementary_matrices
  al_02_01_def_elementary --> al_02_01_thm_elementary_matrices
  al_01_06_def_vector_space --> al_02_02_def_dependence
  al_02_02_def_dependence --> al_02_02_lem_1
  al_01_03_def_field --> al_02_02_lem_1
  al_02_02_lem_1 --> al_02_02_lem_2
  al_02_02_def_dependence --> al_02_02_lem_2
  al_02_02_def_dependence --> al_02_02_lem_3
  al_02_01_thm_homogeneous --> al_02_02_prop_main_lemma
  al_01_06_def_basis --> al_02_02_def_basis
  al_02_02_lem_3 --> al_02_02_def_basis
  al_02_02_lem_1 --> al_02_02_thm_basis_exists
  al_02_02_def_basis --> al_02_02_thm_basis_exists
  al_02_02_prop_main_lemma --> al_02_02_thm_dimension
  al_02_02_def_basis --> al_02_02_thm_dimension
  al_02_02_lem_2 --> al_02_02_prop_maximal
  al_02_02_def_basis --> al_02_02_prop_maximal
  al_02_02_prop_maximal --> al_02_02_thm_extend
  al_02_02_prop_main_lemma --> al_02_02_thm_extend
  al_02_02_prop_maximal --> al_02_02_thm_monotone
  al_02_02_thm_extend --> al_02_02_thm_monotone
  al_02_02_prop_main_lemma --> al_02_02_thm_monotone
  al_01_06_thm_coordinates_iso --> al_02_02_thm_classification
  al_01_06_def_isomorphism_vs --> al_02_02_thm_classification
  al_02_02_lem_3 --> al_02_02_thm_change_coordinates
  al_01_08_thm_associativity --> al_02_02_thm_change_coordinates
  al_02_02_thm_dimension --> al_02_03_def_rank
  al_02_03_def_rank --> al_02_03_prop_rank_echelon
  al_02_01_thm_echelon --> al_02_03_prop_rank_echelon
  al_02_01_def_echelon --> al_02_03_prop_rank_echelon
  al_02_03_prop_rank_echelon --> al_02_03_thm_kronecker_capelli
  al_02_01_thm_three_cases --> al_02_03_thm_kronecker_capelli
  al_02_03_prop_rank_echelon --> al_02_03_thm_determinate
  al_02_01_thm_three_cases --> al_02_03_thm_determinate
  al_02_03_prop_rank_echelon --> al_02_03_thm_nullity
  al_02_01_thm_structure --> al_02_03_thm_nullity
  al_02_02_def_basis --> al_02_03_thm_nullity
  al_02_01_prop_equivalent --> al_02_03_prop_columns
  al_02_02_prop_maximal --> al_02_03_prop_columns
  al_02_02_thm_monotone --> al_02_03_prop_echelon_columns
  al_02_01_thm_three_cases --> al_02_03_prop_echelon_columns
  al_02_03_prop_rank_echelon --> al_02_03_thm_row_column
  al_02_03_prop_columns --> al_02_03_thm_row_column
  al_02_03_prop_echelon_columns --> al_02_03_thm_row_column
  al_01_08_def_matrix_product --> al_02_03_thm_product
  al_02_03_thm_row_column --> al_02_03_thm_product
  al_02_02_thm_monotone --> al_02_03_thm_product
  al_02_03_def_rank --> al_02_03_def_nondegenerate
  al_02_03_thm_row_column --> al_02_03_def_nondegenerate
  al_02_03_thm_determinate --> al_02_03_thm_square_system
  al_02_03_thm_kronecker_capelli --> al_02_03_thm_square_system
  al_02_03_thm_product --> al_02_03_thm_invertible
  al_02_03_thm_square_system --> al_02_03_thm_invertible
  al_01_08_thm_associativity --> al_02_03_thm_invertible
  al_01_03_def_invertible --> al_02_03_thm_invertible
  al_02_03_thm_row_column --> al_02_03_thm_invertible
  al_02_03_thm_invertible --> al_02_03_rem_one_sided
  al_02_03_thm_product --> al_02_03_rem_one_sided
  al_01_06_def_vector_space --> al_02_04_def_multilinear
  al_02_04_def_multilinear --> al_02_04_rem_char2
  al_02_04_prop_transposition --> al_02_04_def_determinant
  al_02_04_def_determinant --> al_02_04_thm_characterisation
  al_02_04_def_multilinear --> al_02_04_thm_characterisation
  al_02_04_prop_transposition --> al_02_04_thm_characterisation
  al_02_04_rem_char2 --> al_02_04_thm_characterisation
  al_02_04_thm_characterisation --> al_02_04_prop_type1
  al_02_04_def_determinant --> al_02_04_prop_triangular
  al_02_04_prop_type1 --> al_02_04_thm_nondegenerate
  al_02_04_prop_triangular --> al_02_04_thm_nondegenerate
  al_02_03_def_nondegenerate --> al_02_04_thm_nondegenerate
  al_02_03_prop_rank_echelon --> al_02_04_thm_nondegenerate
  al_02_04_prop_transposition --> al_02_04_lem_sign
  al_02_04_def_determinant --> al_02_04_lem_sign
  al_02_04_lem_sign --> al_02_04_thm_transpose
  al_01_08_thm_transpose --> al_02_04_thm_transpose
  al_02_04_thm_characterisation --> al_02_04_thm_block
  al_02_04_thm_transpose --> al_02_04_thm_block
  al_02_04_prop_triangular --> al_02_04_thm_block
  al_02_04_thm_block --> al_02_04_lem_cofactor
  al_02_04_thm_characterisation --> al_02_04_lem_cofactor
  al_02_04_lem_cofactor --> al_02_04_thm_laplace
  al_02_04_thm_characterisation --> al_02_04_thm_laplace
  al_02_04_thm_transpose --> al_02_04_thm_laplace
  al_02_04_thm_characterisation --> al_02_04_thm_product
  al_01_08_def_matrix_product --> al_02_04_thm_product
  al_02_04_prop_type1 --> al_02_05_thm_cramer
  al_02_04_thm_nondegenerate --> al_02_05_thm_cramer
  al_02_03_thm_square_system --> al_02_05_thm_cramer
  al_02_01_prop_equivalent --> al_02_05_thm_cramer
  al_02_04_prop_triangular --> al_02_05_thm_cramer
  al_02_05_thm_cramer --> al_02_05_thm_adjugate
  al_02_04_thm_laplace --> al_02_05_thm_adjugate
  al_02_03_thm_invertible --> al_02_05_thm_adjugate
  al_02_03_def_rank --> al_02_05_thm_minor_rank
  al_02_03_thm_row_column --> al_02_05_thm_minor_rank
  al_02_04_thm_nondegenerate --> al_02_05_thm_minor_rank
  al_02_02_prop_main_lemma --> al_02_05_thm_minor_rank
  al_01_07_def_algebra --> al_03_01_def_polynomial_algebra
  al_01_07_thm_structure_constants --> al_03_01_def_polynomial_algebra
  al_02_02_def_basis --> al_03_01_def_polynomial_algebra
  al_03_01_def_polynomial_algebra --> al_03_01_thm_degree
  al_01_03_prop_field_no_zero_divisors --> al_03_01_thm_degree
  al_03_01_def_polynomial_algebra --> al_03_01_def_power_series
  al_02_04_thm_nondegenerate --> al_03_01_thm_infinite_field
  al_02_01_thm_homogeneous --> al_03_01_thm_infinite_field
  al_02_05_thm_cramer --> al_03_01_thm_interpolation
  al_03_01_thm_degree --> al_03_01_thm_division
  al_01_03_def_field --> al_03_01_thm_division
  al_03_01_thm_division --> al_03_01_thm_bezout
  al_03_01_thm_bezout --> al_03_02_thm_factor
  al_03_02_thm_factor --> al_03_02_thm_root_count
  al_03_01_thm_degree --> al_03_02_thm_root_count
  al_01_03_prop_field_no_zero_divisors --> al_03_02_thm_root_count
  al_03_02_thm_factor --> al_03_02_def_multiplicity
  al_03_02_thm_root_count --> al_03_02_thm_multiplicity_count
  al_03_02_def_multiplicity --> al_03_02_thm_multiplicity_count
  al_03_02_thm_multiplicity_count --> al_03_02_thm_vieta
  al_03_01_def_polynomial_algebra --> al_03_02_thm_vieta
  al_03_01_def_polynomial_algebra --> al_03_02_prop_derivative
  al_02_02_def_basis --> al_03_02_prop_derivative
  al_03_02_prop_derivative --> al_03_02_prop_taylor
  al_01_05_def_characteristic --> al_03_02_prop_taylor
  al_03_02_prop_taylor --> al_03_02_thm_multiplicity_derivative
  al_03_02_def_multiplicity --> al_03_02_thm_multiplicity_derivative
  al_03_03_lem_dalembert --> al_03_03_thm_fta
  al_03_03_lem_subsequence --> al_03_03_thm_fta
  al_03_03_lem_growth --> al_03_03_thm_fta
  al_03_02_thm_factor --> al_03_03_def_alg_closed
  an_02_05_def_convergence --> al_03_03_def_convergence
  al_03_03_def_convergence --> al_03_03_lem_limits
  an_02_07_thm_bolzano_weierstrass --> al_03_03_lem_subsequence
  al_03_03_lem_limits --> al_03_03_lem_subsequence
  al_03_03_lem_limits --> al_03_03_lem_growth
  al_03_02_prop_taylor --> al_03_03_lem_dalembert
  al_01_04_thm_roots --> al_03_03_lem_dalembert
  al_03_03_thm_fta --> al_03_03_cor_splits
  al_03_02_thm_multiplicity_count --> al_03_03_cor_splits
  al_01_04_prop_conjugation --> al_03_04_thm_conjugate
  al_03_02_thm_multiplicity_derivative --> al_03_04_thm_conjugate
  al_03_04_thm_conjugate --> al_03_04_cor_real_factorization
  al_03_03_cor_splits --> al_03_04_cor_real_factorization
  al_03_02_def_multiplicity --> al_03_04_def_sign_changes
  al_03_04_lem_parity --> al_03_04_thm_descartes
  al_03_04_lem_rolle --> al_03_04_thm_descartes
  al_03_04_lem_derivative_changes --> al_03_04_thm_descartes
  al_03_04_lem_reflect --> al_03_04_thm_descartes
  al_03_02_thm_multiplicity_derivative --> al_03_04_lem_parity
  an_03_02_thm_rolle --> al_03_04_lem_rolle
  al_03_02_thm_multiplicity_derivative --> al_03_04_lem_rolle
  al_03_04_def_sign_changes --> al_03_04_lem_derivative_changes
  al_03_02_prop_derivative --> al_03_04_lem_derivative_changes
  al_03_04_def_sign_changes --> al_03_04_lem_reflect
  al_03_04_lem_rolle --> al_03_04_lem_reflect
  al_03_04_lem_derivative_changes --> al_03_04_lem_reflect
  al_03_04_lem_parity --> al_03_04_lem_reflect
  al_01_03_def_zero_divisor --> al_03_05_def_integral_domain
  al_03_05_def_integral_domain --> al_03_05_def_associates
  al_01_03_def_invertible --> al_03_05_def_associates
  al_03_05_def_integral_domain --> al_03_05_def_euclidean
  al_03_01_thm_division --> al_03_05_def_euclidean
  al_03_05_def_associates --> al_03_05_def_gcd
  al_03_05_def_euclidean --> al_03_05_thm_euclid
  al_03_05_def_gcd --> al_03_05_thm_euclid
  al_03_05_def_associates --> al_03_05_def_prime
  al_03_05_thm_euclid --> al_03_05_lem_euclid
  al_03_05_def_prime --> al_03_05_lem_euclid
  al_03_05_lem_euclid --> al_03_05_thm_ufd
  al_03_05_def_euclidean --> al_03_05_thm_ufd
  al_03_05_thm_ufd --> al_03_05_cor_divisors
  al_03_05_thm_euclid --> al_03_06_thm_rational_roots
  al_03_05_thm_ufd --> al_03_06_thm_rational_roots
  al_03_05_lem_euclid --> al_03_06_thm_rational_roots
  al_03_06_thm_rational_roots --> al_03_06_cor_monic
  al_01_05_thm_zn_ring --> al_03_06_def_primitive
  al_03_06_def_primitive --> al_03_06_thm_gauss
  al_03_01_thm_degree --> al_03_06_thm_gauss
  al_03_06_thm_gauss --> al_03_06_cor_gauss
  al_03_06_cor_gauss --> al_03_06_thm_kronecker
  al_03_01_thm_interpolation --> al_03_06_thm_kronecker
  al_03_07_def_mv_algebra --> al_03_07_def_homogeneous
  al_03_01_thm_degree --> al_03_07_prop_domain
  al_03_01_thm_infinite_field --> al_03_07_thm_functions
  al_03_07_thm_functions --> al_03_07_cor_dense
  al_03_07_prop_domain --> al_03_07_cor_dense
  al_03_07_def_lex --> al_03_07_prop_lex
  al_03_07_prop_lex --> al_03_07_prop_leading
  al_03_08_lem_1 --> al_03_08_thm_fundamental
  al_03_08_lem_2 --> al_03_08_thm_fundamental
  al_03_07_prop_leading --> al_03_08_thm_fundamental
  al_03_08_def_symmetric --> al_03_08_lem_1
  al_03_07_def_lex --> al_03_08_lem_1
  al_03_07_prop_leading --> al_03_08_lem_2
  al_03_08_thm_fundamental --> al_03_08_thm_roots
  al_03_02_thm_vieta --> al_03_08_thm_roots
  al_03_08_thm_roots --> al_03_09_def_discriminant
  al_03_09_def_discriminant --> al_03_09_cor_multiple
  al_03_03_cor_splits --> al_03_09_cor_multiple
  al_03_09_def_discriminant --> al_03_09_thm_eq28
  al_03_08_lem_2 --> al_03_09_thm_eq28
  al_03_08_thm_fundamental --> al_03_09_thm_lagrange
  al_01_04_thm_roots --> al_03_09_thm_lagrange
  an_01_03_def_quotient_set --> al_03_10_def_quot
  al_03_05_def_integral_domain --> al_03_10_def_quot
  al_03_05_thm_euclid --> al_03_10_prop_reduced
  al_03_10_def_quot --> al_03_10_prop_reduced
  al_03_01_thm_division --> al_03_10_prop_integer_part
  al_03_05_thm_euclid --> al_03_10_prop_coprime
  al_03_10_prop_integer_part --> al_03_10_prop_coprime
  al_03_05_lem_euclid --> al_03_10_prop_coprime
  al_03_05_def_prime --> al_03_10_def_simple
  al_03_10_prop_coprime --> al_03_10_thm_partial
  al_03_05_thm_ufd --> al_03_10_thm_partial
  al_01_01_prop_composition_monoid --> al_04_01_def_transformation_group
  al_01_02_def_abelian_group_mult --> al_04_01_def_group
  al_04_01_def_group --> al_04_01_prop_group_basics
  al_01_02_prop_zero_unique --> al_04_01_prop_group_basics
  al_01_02_prop_neg_unique --> al_04_01_prop_group_basics
  al_01_02_def_subgroup --> al_04_01_def_subgroup
  al_04_01_def_group --> al_04_01_def_subgroup
  al_02_04_def_determinant --> al_04_01_thm_o2
  al_04_01_def_transformation_group --> al_04_02_def_figure_equivalence
  al_04_02_def_figure_equivalence --> al_04_02_prop_figure_equivalence
  an_01_03_def_equivalence --> al_04_02_prop_figure_equivalence
  al_04_01_def_transformation_group --> al_04_02_prop_figure_equivalence
  al_04_02_def_figure_equivalence --> al_04_02_def_transitive
  al_04_02_prop_conj --> al_04_02_thm_trans_g
  al_04_01_def_subgroup --> al_04_02_thm_trans_g
  al_04_02_thm_trans_g --> al_04_02_def_affine_group
  an_03_01_def_affine_map --> al_04_02_def_affine_group
  al_04_02_thm_trans_g --> al_04_02_thm_motions
  al_04_01_thm_o2 --> al_04_02_thm_motions
  al_04_02_thm_motions --> al_04_02_cor_euclid_affine
  al_04_02_def_figure_equivalence --> al_04_02_cor_euclid_affine
  al_04_02_thm_trans_g --> al_04_02_def_galilei
  al_04_02_thm_trans_g --> al_04_02_def_poincare
  an_03_01_def_pseudo --> al_04_02_def_poincare
  al_04_02_def_poincare --> al_04_02_prop_lorentz_boost
  al_04_01_def_group --> al_04_03_prop_exp_law
  al_01_02_thm_general_associativity --> al_04_03_prop_exp_law
  al_04_03_prop_exp_law --> al_04_03_def_order
  al_04_03_def_order --> al_04_03_thm_order
  al_04_03_prop_exp_law --> al_04_03_thm_order
  al_01_05_def_congruence --> al_04_03_thm_order
  al_04_03_thm_order --> al_04_03_thm_order_power
  al_03_05_def_gcd --> al_04_03_thm_order_power
  al_03_05_lem_euclid --> al_04_03_thm_order_power
  al_04_03_thm_order --> al_04_03_def_cyclic
  al_04_03_thm_order_power --> al_04_03_thm_generators
  al_04_03_thm_order --> al_04_03_thm_classification
  al_04_03_prop_exp_law --> al_04_03_thm_classification
  al_01_05_thm_zn_ring --> al_04_03_thm_classification
  al_04_03_thm_order --> al_04_03_thm_subgroups
  al_04_01_def_subgroup --> al_04_03_thm_subgroups
  al_01_02_thm_subgroups_of_z --> al_04_03_thm_subgroups
  al_04_01_def_subgroup --> al_04_04_def_generated
  al_01_02_thm_general_associativity --> al_04_04_def_generated
  al_04_04_def_generated --> al_04_04_prop_generated
  al_04_01_def_subgroup --> al_04_04_prop_generated
  al_04_01_prop_group_basics --> al_04_04_prop_generated
  al_04_04_def_generated --> al_04_04_thm_transpositions
  al_02_01_thm_elementary_matrices --> al_04_04_thm_elementary
  al_02_01_thm_echelon --> al_04_04_thm_elementary
  al_02_03_def_nondegenerate --> al_04_04_thm_elementary
  al_04_01_def_subgroup --> al_04_05_def_coset
  an_01_03_prop_coset_equivalence --> al_04_05_def_coset
  al_04_05_def_coset --> al_04_05_thm_lagrange
  al_04_05_thm_lagrange --> al_04_05_cor_lagrange
  al_04_03_thm_order --> al_04_05_cor_lagrange
  al_04_03_def_order --> al_04_05_cor_lagrange
  al_04_05_cor_lagrange --> al_04_05_thm_euler
  al_01_05_prop_units --> al_04_05_thm_euler
  al_04_02_def_figure_equivalence --> al_04_05_def_orbit
  al_04_02_def_transitive --> al_04_05_def_orbit
  al_04_05_def_orbit --> al_04_05_thm_orbit_stabilizer
  al_04_05_thm_lagrange --> al_04_05_thm_orbit_stabilizer
  al_04_05_def_coset --> al_04_05_def_normal
  an_01_03_def_normal_subgroup --> al_04_05_def_normal
  al_04_05_def_normal --> al_04_05_thm_normal
  al_01_05_def_compatible --> al_04_05_thm_normal
  an_01_03_thm_quotient_group --> al_04_05_thm_normal
  al_04_01_def_group --> al_04_06_def_hom
  al_04_01_def_subgroup --> al_04_06_def_hom
  al_04_06_def_hom --> al_04_06_prop_hom
  al_04_05_def_coset --> al_04_06_prop_hom
  al_04_05_def_normal --> al_04_06_prop_hom
  al_02_04_prop_transposition --> al_04_06_def_sign
  al_04_06_def_sign --> al_04_06_thm_sign
  al_02_04_prop_transposition --> al_04_06_thm_sign
  al_04_06_thm_sign --> al_04_06_prop_sign_cycles
  al_04_06_prop_hom --> al_04_06_thm_first_iso
  al_04_05_thm_normal --> al_04_06_thm_first_iso
  al_04_05_thm_orbit_stabilizer --> al_04_06_thm_first_iso
  al_04_06_thm_first_iso --> al_04_06_thm_sym_perm
  al_04_04_thm_transpositions --> al_04_06_thm_sym_perm
  al_04_05_thm_orbit_stabilizer --> al_04_06_thm_sym_perm
  al_04_02_thm_motions --> al_04_06_thm_sym_perm
  al_01_06_def_subspace --> al_05_01_def_compatible
  al_02_02_def_basis --> al_05_01_def_compatible
  al_01_06_def_subspace --> al_05_01_def_sum
  al_05_01_def_compatible --> al_05_01_thm_1
  al_02_02_thm_extend --> al_05_01_thm_1
  al_02_02_def_dependence --> al_05_01_thm_1
  al_05_01_thm_1 --> al_05_01_cor_grassmann
  al_02_02_def_dependence --> al_05_01_def_independent
  al_05_01_def_sum --> al_05_01_def_sum_k
  al_05_01_def_independent --> al_05_01_prop_1
  al_02_02_def_basis --> al_05_01_prop_1
  al_02_02_thm_dimension --> al_05_01_prop_1
  al_05_01_def_independent --> al_05_01_def_direct_sum
  al_05_01_def_sum_k --> al_05_01_def_direct_sum
  al_03_07_def_homogeneous --> al_05_01_def_grading
  al_05_01_def_direct_sum --> al_05_01_def_grading
  al_01_07_def_algebra --> al_05_01_def_grading
  al_01_06_def_isomorphism_vs --> al_05_02_def_linear
  al_04_06_prop_hom --> al_05_02_def_linear
  al_01_06_def_vector_space --> al_05_02_def_linear
  al_04_06_def_hom --> al_05_02_def_linear
  al_05_02_def_linear --> al_05_02_prop_basis
  al_01_06_def_basis --> al_05_02_prop_basis
  al_01_06_thm_coordinates_iso --> al_05_02_prop_basis
  al_02_02_thm_change_coordinates --> al_05_02_def_matrix
  al_05_02_prop_basis --> al_05_02_def_matrix
  al_01_08_def_matrix_product --> al_05_02_def_matrix
  al_04_06_prop_hom --> al_05_02_def_ker_im
  al_05_02_def_linear --> al_05_02_def_ker_im
  al_01_06_def_subspace --> al_05_02_def_ker_im
  al_05_02_def_matrix --> al_05_02_thm_1
  al_02_03_def_rank --> al_05_02_thm_1
  al_02_03_thm_row_column --> al_05_02_thm_1
  al_01_06_thm_coordinates_iso --> al_05_02_thm_1
  al_02_02_thm_extend --> al_05_02_thm_2
  al_05_02_def_ker_im --> al_05_02_thm_2
  al_05_02_def_linear --> al_05_02_prop_operations
  al_05_02_def_matrix --> al_05_02_thm_product
  al_01_08_def_matrix_product --> al_05_02_thm_product
  al_05_02_def_ker_im --> al_05_02_prop_inverse
  al_05_02_thm_product --> al_05_02_prop_inverse
  al_02_03_thm_invertible --> al_05_02_prop_inverse
  al_05_02_def_linear --> al_05_03_def_linear_function
  al_01_06_def_vector_space --> al_05_03_def_linear_function
  al_05_02_prop_basis --> al_05_03_prop_coefficients
  al_05_03_def_linear_function --> al_05_03_prop_coefficients
  al_01_06_def_basis --> al_05_03_prop_coefficients
  al_01_06_thm_coordinates_iso --> al_05_03_prop_coefficients
  al_05_02_prop_operations --> al_05_03_def_dual
  al_01_06_def_subspace --> al_05_03_def_dual
  al_05_03_prop_coefficients --> al_05_03_def_dual_basis
  al_02_02_def_basis --> al_05_03_def_dual_basis
  al_02_02_thm_dimension --> al_05_03_def_dual_basis
  al_05_03_def_dual_basis --> al_05_03_thm_1
  al_01_06_def_isomorphism_vs --> al_05_03_thm_1
  al_05_02_prop_basis --> al_05_03_thm_1
  al_05_03_thm_1 --> al_05_03_cor_1
  al_05_03_def_dual_basis --> al_05_03_cor_1
  al_05_03_def_dual --> al_05_03_def_annihilator
  al_05_03_thm_1 --> al_05_03_def_annihilator
  al_01_06_def_subspace --> al_05_03_def_annihilator
  al_02_02_thm_extend --> al_05_03_thm_2
  al_05_03_def_dual_basis --> al_05_03_thm_2
  al_05_03_prop_coefficients --> al_05_03_thm_2
  al_05_03_thm_2 --> al_05_03_thm_3
  al_05_03_thm_1 --> al_05_03_thm_3
  al_05_03_thm_3 --> al_05_03_thm_4
  al_02_03_thm_nullity --> al_05_03_thm_4
  al_05_03_def_annihilator --> al_05_03_thm_4
  al_05_03_thm_2 --> al_05_03_thm_4
  al_05_03_def_linear_function --> al_05_04_def_bilinear
  al_05_04_def_bilinear --> al_05_04_prop_matrix
  al_05_02_def_matrix --> al_05_04_prop_matrix
  al_05_04_prop_matrix --> al_05_04_def_kernel
  al_02_03_thm_nullity --> al_05_04_def_kernel
  al_02_03_thm_product --> al_05_04_def_kernel
  al_05_04_prop_matrix --> al_05_04_def_quadratic
  al_01_05_def_characteristic --> al_05_04_def_quadratic
  al_02_04_prop_transposition --> al_05_04_def_quadratic
  al_05_04_def_kernel --> al_05_04_def_orth
  al_05_04_def_orth --> al_05_04_prop_1
  al_02_03_thm_nullity --> al_05_04_prop_1
  al_05_03_thm_2 --> al_05_04_prop_1
  al_05_04_def_orth --> al_05_04_prop_2
  al_05_01_def_direct_sum --> al_05_04_prop_2
  al_05_01_thm_1 --> al_05_04_prop_2
  al_05_04_def_quadratic --> al_05_04_thm_1
  al_05_04_prop_2 --> al_05_04_thm_1
  al_05_04_prop_matrix --> al_05_04_thm_2
  al_02_04_thm_product --> al_05_04_thm_2
  al_02_04_prop_triangular --> al_05_04_thm_2
  al_05_04_def_quadratic --> al_05_04_def_pd
  al_05_04_def_pd --> al_05_04_thm_3
  al_05_01_thm_1 --> al_05_04_thm_3
  al_05_04_thm_2 --> al_05_04_thm_4
  al_05_04_thm_3 --> al_05_04_thm_4
  al_03_04_def_sign_changes --> al_05_04_thm_4
  al_05_04_thm_1 --> al_05_04_lemma_1
  al_04_05_thm_lagrange --> al_05_04_lemma_1
  al_05_04_lemma_1 --> al_05_04_thm_5
  al_05_04_prop_2 --> al_05_04_thm_5
  al_05_04_prop_matrix --> al_05_04_thm_5
  al_05_04_prop_2 --> al_05_04_thm_6
  al_05_04_def_kernel --> al_05_04_thm_6
  al_05_04_def_pd --> al_05_05_def_euclidean
  al_05_04_def_bilinear --> al_05_05_def_euclidean
  al_05_04_thm_4 --> al_05_05_prop_1
  al_05_05_def_euclidean --> al_05_05_prop_1
  al_05_04_prop_matrix --> al_05_05_prop_1
  al_05_05_prop_1 --> al_05_05_def_angle
  al_05_05_prop_1 --> al_05_05_thm_1
  al_05_04_thm_4 --> al_05_05_thm_1
  al_02_04_thm_product --> al_05_05_thm_1
  al_05_04_prop_matrix --> al_05_05_def_orthonormal
  al_05_04_thm_3 --> al_05_05_def_orthonormal
  al_05_04_prop_2 --> al_05_05_thm_projection
  al_05_05_def_euclidean --> al_05_05_thm_projection
  al_05_05_thm_1 --> al_05_05_thm_projection
  al_05_05_thm_projection --> al_05_05_thm_qr
  al_05_05_def_orthonormal --> al_05_05_thm_qr
  al_05_05_thm_projection --> al_05_05_thm_2
  al_05_04_thm_2 --> al_05_05_thm_3
  al_05_05_thm_2 --> al_05_05_thm_3
  al_05_05_thm_1 --> al_05_05_thm_3
  al_05_05_thm_2 --> al_05_05_def_volume
  al_05_05_thm_3 --> al_05_05_thm_4_5
  al_05_05_def_orthonormal --> al_05_05_thm_4_5
  al_02_04_thm_product --> al_05_05_thm_4_5
  al_02_02_thm_classification --> al_05_05_thm_6
  al_05_05_def_orthonormal --> al_05_05_thm_6
  al_05_04_def_bilinear --> al_05_06_def_sesq
  al_05_06_def_sesq --> al_05_06_prop_matrix
  al_05_04_prop_matrix --> al_05_06_prop_matrix
  al_05_06_prop_matrix --> al_05_06_def_hermitian
  al_05_06_def_hermitian --> al_05_06_thm_polarization
  al_05_04_thm_1 --> al_05_06_thm_normal_form
  al_05_04_thm_3 --> al_05_06_thm_normal_form
  al_05_04_thm_4 --> al_05_06_thm_jacobi
  al_02_04_thm_product --> al_05_06_thm_jacobi
  al_05_06_thm_normal_form --> al_05_06_def_hermitian_space
  al_05_05_def_euclidean --> al_05_06_def_hermitian_space
  al_05_05_prop_1 --> al_05_06_thm_cb
  al_05_06_thm_jacobi --> al_05_06_thm_cb
  al_05_06_prop_matrix --> al_05_06_def_unitary
  al_05_05_def_orthonormal --> al_05_06_def_unitary
  al_05_05_thm_projection --> al_05_06_thm_projection
  al_05_05_thm_2 --> al_05_06_thm_projection
  al_05_05_thm_3 --> al_05_06_thm_projection
  al_05_02_def_linear --> al_06_01_def_operator
  al_06_01_def_operator --> al_06_01_def_matrix
  al_05_02_def_matrix --> al_06_01_def_matrix
  al_02_02_thm_change_coordinates --> al_06_01_def_matrix
  al_05_02_prop_basis --> al_06_01_thm_matrix_determines
  al_02_02_lem_3 --> al_06_01_thm_matrix_determines
  al_06_01_def_matrix --> al_06_01_thm_5
  al_02_02_thm_change_coordinates --> al_06_01_thm_5
  al_06_01_def_operator --> al_06_01_def_invariant
  al_05_01_def_compatible --> al_06_01_def_invariant
  al_06_01_def_invariant --> al_06_01_thm_blocks
  al_02_02_thm_extend --> al_06_01_thm_blocks
  al_05_01_def_direct_sum --> al_06_01_thm_blocks
  al_05_02_prop_operations --> al_06_01_thm_algebra
  al_05_02_thm_product --> al_06_01_thm_algebra
  al_05_02_thm_1 --> al_06_01_thm_algebra
  al_05_02_thm_2 --> al_06_01_thm_algebra
  al_02_04_thm_product --> al_06_01_thm_algebra
  al_06_01_thm_5 --> al_06_01_thm_algebra
  al_06_01_def_invariant --> al_06_02_def_eigen
  al_06_01_thm_blocks --> al_06_02_def_eigen
  al_06_01_thm_algebra --> al_06_02_def_charpoly
  al_02_04_def_determinant --> al_06_02_def_charpoly
  al_06_02_def_charpoly --> al_06_02_thm_minors
  al_02_04_def_multilinear --> al_06_02_thm_minors
  al_06_02_def_charpoly --> al_06_02_thm_1
  al_02_04_thm_nondegenerate --> al_06_02_thm_1
  al_03_03_thm_fta --> al_06_02_thm_1
  al_06_01_thm_algebra --> al_06_02_thm_1
  al_01_04_def_complex_pairs --> al_06_02_def_complexification
  al_06_02_def_complexification --> al_06_02_prop_1
  al_06_02_def_eigen --> al_06_02_prop_1
  al_06_02_thm_1 --> al_06_02_thm_2
  al_06_02_prop_1 --> al_06_02_thm_2
  al_03_03_thm_fta --> al_06_02_thm_2
  al_05_01_def_independent --> al_06_02_thm_3
  al_06_02_def_eigen --> al_06_02_thm_3
  al_02_02_thm_dimension --> al_06_02_thm_3
  al_06_01_thm_blocks --> al_06_02_prop_2
  al_02_04_thm_block --> al_06_02_prop_2
  al_03_02_def_multiplicity --> al_06_02_prop_2
  al_06_02_thm_3 --> al_06_02_thm_4
  al_06_02_prop_2 --> al_06_02_thm_4
  al_03_02_thm_multiplicity_count --> al_06_02_thm_4
  al_03_02_thm_factor --> al_06_02_thm_4
  al_05_04_def_bilinear --> al_06_03_def_phi_a
  al_05_04_prop_matrix --> al_06_03_def_phi_a
  al_05_05_def_orthonormal --> al_06_03_def_phi_a
  al_06_01_def_matrix --> al_06_03_def_phi_a
  al_06_03_def_phi_a --> al_06_03_def_adjoint
  al_06_03_def_adjoint --> al_06_03_def_types
  al_05_04_def_quadratic --> al_06_03_def_types
  al_05_05_def_orthonormal --> al_06_03_def_types
  al_06_03_def_types --> al_06_03_prop_1
  al_06_01_def_invariant --> al_06_03_prop_1
  al_05_04_prop_2 --> al_06_03_prop_1
  al_06_01_thm_algebra --> al_06_03_prop_1
  al_06_03_prop_1 --> al_06_03_thm_1
  al_06_02_thm_2 --> al_06_03_thm_1
  al_06_02_thm_1 --> al_06_03_thm_1
  al_06_03_thm_1 --> al_06_03_cor_1
  al_06_02_thm_4 --> al_06_03_cor_1
  al_06_03_thm_1 --> al_06_03_cor_2
  al_06_03_def_phi_a --> al_06_03_cor_2
  al_05_04_def_quadratic --> al_06_03_cor_2
  al_06_03_def_types --> al_06_03_prop_2
  an_03_10_thm_lagrange --> al_06_03_prop_2
  al_06_03_prop_1 --> al_06_03_thm_2
  al_06_02_thm_2 --> al_06_03_thm_2
  al_06_03_prop_1 --> al_06_03_thm_3
  al_04_01_thm_o2 --> al_06_03_thm_3
  al_06_03_thm_3 --> al_06_03_thm_problem_1
  al_06_03_def_types --> al_06_03_thm_problem_1
  al_06_03_prop_1 --> al_06_03_thm_problem_1
  al_06_03_thm_1 --> al_06_03_prop_3
  al_06_03_cor_1 --> al_06_03_prop_3
  al_06_03_prop_3 --> al_06_03_thm_4
  al_06_03_def_types --> al_06_03_thm_4
  al_06_03_thm_4 --> al_06_03_thm_problem_2
  al_06_03_thm_1 --> al_06_03_thm_problem_2
  al_05_06_def_hermitian_space --> al_06_03_def_hermitian_ops
  al_05_06_def_unitary --> al_06_03_def_hermitian_ops
  al_06_03_def_adjoint --> al_06_03_def_hermitian_ops
  al_06_02_def_complexification --> al_06_03_def_complex_euclid
  al_05_06_def_hermitian_space --> al_06_03_def_complex_euclid
  al_06_02_def_eigen --> al_06_04_def_root
  al_06_01_thm_algebra --> al_06_04_def_root
  al_06_04_def_root --> al_06_04_def_root_subspace
  al_06_01_def_invariant --> al_06_04_def_root_subspace
  al_06_04_def_root_subspace --> al_06_04_thm_problem_1
  al_06_04_def_root_subspace --> al_06_04_prop_1
  al_06_01_thm_blocks --> al_06_04_prop_1
  al_06_02_prop_2 --> al_06_04_prop_1
  al_06_02_thm_3 --> al_06_04_prop_2
  al_06_04_def_root_subspace --> al_06_04_prop_2
  al_06_04_prop_1 --> al_06_04_thm_1
  al_06_04_prop_2 --> al_06_04_thm_1
  al_06_04_def_root --> al_06_04_def_nilpotent
  al_06_04_def_nilpotent --> al_06_04_prop_3
  al_06_04_prop_3 --> al_06_04_def_cyclic
  al_06_01_def_matrix --> al_06_04_def_cyclic
  al_06_04_prop_3 --> al_06_04_prop_4
  al_06_04_def_cyclic --> al_06_04_prop_4
  al_06_04_prop_4 --> al_06_04_thm_2
  al_06_04_def_cyclic --> al_06_04_thm_2
  al_06_04_def_cyclic --> al_06_04_def_jordan
  al_06_04_thm_1 --> al_06_04_thm_3
  al_06_04_thm_2 --> al_06_04_thm_3
  al_06_01_thm_blocks --> al_06_04_thm_3
  al_06_04_thm_3 --> al_06_04_thm_problems_2_3
  al_06_04_def_nilpotent --> al_06_04_thm_problems_2_3
  al_06_01_thm_algebra --> al_06_05_def_minpoly
  al_03_01_thm_division --> al_06_05_def_minpoly
  al_06_04_def_cyclic --> al_06_05_lemma_1
  al_06_05_def_minpoly --> al_06_05_lemma_1
  al_06_05_lemma_1 --> al_06_05_thm_1
  al_06_04_thm_3 --> al_06_05_thm_1
  al_06_05_def_minpoly --> al_06_05_thm_1
  al_06_02_prop_2 --> al_06_05_thm_1
  al_03_02_thm_multiplicity_count --> al_06_05_prop_1
  al_03_02_thm_multiplicity_derivative --> al_06_05_prop_1
  al_05_02_thm_2 --> al_06_05_prop_1
  an_02_13_def_operator_norm --> al_06_05_def_norm
  al_06_05_def_norm --> al_06_05_prop_2
  an_02_08_thm_heine_cantor --> al_06_05_prop_2
  an_02_14_thm_absolute --> al_06_05_prop_3_4
  an_02_14_thm_rearrangement --> al_06_05_prop_3_4
  al_06_05_prop_2 --> al_06_05_prop_3_4
  al_06_05_prop_2 --> al_06_05_prop_5
  an_02_13_def_operator_norm --> al_06_05_prop_5
  al_06_05_prop_5 --> al_06_05_thm_2
  al_06_05_prop_3_4 --> al_06_05_thm_2
  an_02_14_thm_absolute --> al_06_05_thm_2
  al_06_05_prop_1 --> al_06_05_thm_3
  al_06_05_thm_2 --> al_06_05_thm_3
  al_06_05_thm_1 --> al_06_05_thm_3
  al_06_05_prop_3_4 --> al_06_05_thm_4
  al_06_05_thm_2 --> al_06_05_thm_4
  al_06_05_thm_4 --> al_06_05_thm_5
  al_06_05_prop_5 --> al_06_05_thm_5
  al_06_05_prop_3_4 --> al_06_05_thm_5
  al_01_06_def_vector_space --> al_07_01_def_1
  an_03_01_def_affine --> al_07_01_def_1
  al_07_01_def_1 --> al_07_01_def_2
  al_01_06_def_subspace --> al_07_01_def_2
  an_03_01_def_affine_subspace --> al_07_01_def_2
  al_07_01_def_2 --> al_07_01_thm_1
  al_02_02_thm_extend --> al_07_01_thm_1
  al_02_01_thm_structure --> al_07_01_thm_2
  al_05_03_thm_4 --> al_07_01_thm_2
  al_07_01_def_2 --> al_07_01_thm_3
  al_05_01_def_sum --> al_07_01_thm_3
  al_07_01_thm_3 --> al_07_01_def_parallel
  al_07_01_def_1 --> al_07_01_def_barycentric
  an_03_01_def_barycenter --> al_07_01_def_barycentric
  al_07_01_def_2 --> al_07_01_thm_4
  al_07_01_def_barycentric --> al_07_01_thm_4
  al_07_01_def_1 --> al_07_02_def_1
  al_07_02_def_1 --> al_07_02_prop_1
  al_07_02_prop_2 --> al_07_02_cor_prop_2
  al_07_01_def_barycentric --> al_07_02_prop_3
  al_07_02_def_1 --> al_07_02_def_2
  al_07_01_def_barycentric --> al_07_02_prop_4
  al_07_02_def_1 --> al_07_02_prop_5
  al_04_02_prop_conj --> al_07_02_prop_5
  al_07_01_thm_1 --> al_07_02_thm_1
  al_07_01_def_barycentric --> al_07_02_def_ratio
  al_07_02_def_1 --> al_07_02_thm_ratio
  al_07_01_def_barycentric --> al_07_03_def_1
  al_07_03_def_1 --> al_07_03_prop_1
  al_07_03_prop_1 --> al_07_03_prop_2
  al_07_03_prop_2 --> al_07_03_def_simplex
  al_07_01_def_barycentric --> al_07_03_def_simplex
  al_07_03_def_simplex --> al_07_03_prop_3
  al_07_01_thm_1 --> al_07_03_prop_3
  al_07_03_def_1 --> al_07_03_prop_4
  al_07_03_prop_4 --> al_07_03_cor_1
  al_07_03_cor_1 --> al_07_03_def_4
  al_07_03_cor_1 --> al_07_03_prop_5
  al_07_03_prop_5 --> al_07_03_thm_1
  al_07_03_prop_4 --> al_07_03_thm_1
  al_07_03_thm_1 --> al_07_03_thm_2
  al_07_03_prop_4 --> al_07_03_thm_2
  al_07_03_thm_2 --> al_07_03_def_5
  al_07_03_thm_1 --> al_07_03_thm_3
  al_07_03_def_6 --> al_07_03_thm_3
  al_07_03_thm_3 --> al_07_03_thm_4
  al_07_03_thm_2 --> al_07_03_thm_4
  al_07_03_prop_5 --> al_07_03_thm_5
  al_07_03_def_7 --> al_07_03_thm_5
  al_07_03_thm_5 --> al_07_03_prop_6
  al_07_03_def_6 --> al_07_03_prop_6
  al_07_03_thm_3 --> al_07_03_thm_6
  al_07_03_prop_6 --> al_07_03_thm_6
  al_07_02_prop_3 --> al_07_03_thm_6
  al_07_01_def_1 --> al_07_04_def_1
  al_05_05_def_euclidean --> al_07_04_def_1
  an_02_01_def_metric --> al_07_04_def_1
  al_05_05_thm_2 --> al_07_04_thm_perp
  al_05_05_thm_projection --> al_07_04_thm_perp
  al_07_04_thm_perp --> al_07_04_thm_problem_1
  al_07_02_def_1 --> al_07_04_def_2
  al_07_02_prop_2 --> al_07_04_def_2
  al_06_03_def_types --> al_07_04_def_2
  al_07_02_thm_1 --> al_07_04_thm_problem_2
  al_07_04_def_2 --> al_07_04_thm_1
  al_05_04_def_orth --> al_07_04_thm_1
  al_06_03_thm_3 --> al_07_04_thm_1
  al_07_04_thm_1 --> al_07_04_thm_problem_3
  al_06_03_thm_3 --> al_07_04_prop_1
  al_07_04_prop_1 --> al_07_04_thm_problem_4
  al_07_04_def_2 --> al_07_04_def_sym
  al_04_02_thm_motions --> al_07_04_def_sym
  al_04_06_thm_first_iso --> al_07_04_def_sym
  al_07_03_def_7 --> al_07_04_def_3
  al_07_03_def_5 --> al_07_04_def_3
  al_07_04_def_sym --> al_07_04_def_3
  al_05_04_thm_3 --> al_07_04_def_pseudo
  al_07_04_def_2 --> al_07_04_def_pseudo
  al_05_04_def_quadratic --> al_07_04_thm_problem_7
  al_07_04_def_pseudo --> al_07_04_thm_problem_7
  al_07_01_def_1 --> al_07_05_def_1
  al_05_04_def_quadratic --> al_07_05_def_1
  al_07_02_def_2 --> al_07_05_def_1
  al_07_05_def_1 --> al_07_05_lem_1
  al_07_05_lem_1 --> al_07_05_def_2
  al_07_01_def_2 --> al_07_05_def_2
  al_07_05_def_1 --> al_07_05_def_3
  al_07_05_def_3 --> al_07_05_def_4
  al_07_05_lem_1 --> al_07_05_prop_1
  al_03_02_thm_root_count --> al_07_05_prop_1
  al_07_05_def_4 --> al_07_05_prop_2
  al_07_05_prop_1 --> al_07_05_prop_2
  al_07_05_prop_2 --> al_07_05_prop_3
  al_07_01_thm_4 --> al_07_05_prop_3
  al_07_05_def_3 --> al_07_05_prop_3
  al_07_05_prop_3 --> al_07_05_thm_1
  al_07_05_prop_2 --> al_07_05_thm_1
  al_03_07_cor_dense --> al_07_05_thm_1
  al_03_07_prop_domain --> al_07_05_thm_1
  al_07_05_thm_1 --> al_07_05_cor_1
  al_05_04_def_quadratic --> al_07_05_def_ker
  al_07_05_lem_1 --> al_07_05_prop_4
  al_07_05_def_ker --> al_07_05_prop_4
  al_07_05_cor_1 --> al_07_05_prop_5
  al_07_05_prop_4 --> al_07_05_prop_5
  al_07_02_prop_1 --> al_07_05_prop_5
  al_05_04_thm_3 --> al_07_05_thm_classification
  al_07_05_thm_1 --> al_07_05_thm_classification
  al_07_05_thm_classification --> al_07_05_thm_2
  al_07_04_def_pseudo --> al_07_05_thm_2
  al_05_05_thm_projection --> al_07_05_thm_2
  al_05_04_thm_3 --> al_07_05_thm_2
  al_07_05_prop_1 --> al_07_05_thm_problem_2
  al_07_04_def_1 --> al_07_05_prop_6
  al_07_05_prop_6 --> al_07_05_cor_prop_6
  al_06_03_thm_1 --> al_07_05_cor_prop_6
  al_05_01_def_sum --> al_07_06_def_1
  al_07_01_def_2 --> al_07_06_def_2
  al_07_06_def_1 --> al_07_06_def_2
  al_07_06_def_2 --> al_07_06_def_coords
  al_05_01_cor_grassmann --> al_07_06_thm_task1
  al_07_06_def_1 --> al_07_06_thm_1
  al_07_01_thm_1 --> al_07_06_thm_1
  al_05_01_cor_grassmann --> al_07_06_thm_2
  al_07_06_def_1 --> al_07_06_def_3
  al_06_02_def_eigen --> al_07_06_lem_1
  al_06_02_thm_3 --> al_07_06_lem_1
  al_07_06_def_coords --> al_07_06_eq_39
  al_07_06_def_3 --> al_07_06_eq_39
  al_07_02_def_1 --> al_07_06_lem_2
  al_07_01_def_1 --> al_07_06_lem_2
  al_06_02_thm_1 --> al_07_06_thm_task3
  al_07_06_lem_2 --> al_07_06_thm_task3
  al_07_06_def_general --> al_07_06_thm_3
  al_07_06_lem_1 --> al_07_06_thm_3
  al_07_06_thm_3 --> al_07_06_def_cross
  al_07_06_def_coords --> al_07_06_def_cross
  al_07_06_def_cross --> al_07_06_thm_task4
  al_07_05_def_3 --> al_07_06_def_4
  al_05_04_def_quadratic --> al_07_06_def_4
  al_07_06_def_4 --> al_07_06_eq_43
  al_07_06_def_coords --> al_07_06_eq_43
  al_07_05_thm_classification --> al_07_06_thm_task6
  al_07_06_eq_43 --> al_07_06_thm_task6
  al_07_05_prop_1 --> al_07_06_thm_task6
  al_05_04_thm_1 --> al_07_06_thm_normal
  al_05_04_thm_3 --> al_07_06_thm_normal
  al_07_05_thm_1 --> al_07_06_thm_normal
  al_07_06_thm_2 --> al_07_06_thm_4
  al_07_06_thm_normal --> al_07_06_thm_4
  al_07_05_thm_2 --> al_07_06_thm_5
  al_07_06_def_3 --> al_07_06_thm_5
  al_07_05_def_ker --> al_07_06_thm_5
  al_07_06_thm_5 --> al_07_06_thm_task7
  al_07_06_thm_task6 --> al_07_06_thm_task7
  al_07_06_lem_2 --> al_07_06_thm_task7
  al_07_05_thm_problem_1 --> al_07_06_thm_task8
  al_07_05_thm_2 --> al_07_06_thm_task8
  al_07_06_thm_normal --> al_07_06_thm_task8
  al_05_02_def_linear --> al_08_01_def_multilinear
  al_05_04_def_bilinear --> al_08_01_def_multilinear
  al_08_01_def_multilinear --> al_08_01_prop_1
  al_01_06_def_basis --> al_08_01_prop_1
  al_08_01_prop_1 --> al_08_01_def_1
  al_08_01_def_1 --> al_08_01_thm_hom
  al_05_03_def_dual_basis --> al_08_01_thm_hom
  al_05_02_def_matrix --> al_08_01_thm_hom
  al_08_01_prop_1 --> al_08_01_thm_hom
  al_05_04_prop_matrix --> al_08_01_thm_hom
  al_08_01_def_1 --> al_08_01_prop_2
  al_05_02_prop_basis --> al_08_01_prop_2
  al_08_01_def_1 --> al_08_01_def_decomposable
  al_02_03_def_rank --> al_08_01_def_decomposable
  al_08_01_prop_2 --> al_08_01_thm_problem_1
  al_05_03_def_dual --> al_08_01_thm_problem_1
  al_08_01_prop_1 --> al_08_01_thm_problem_2
  al_02_03_thm_row_column --> al_08_01_thm_problem_2
  al_08_01_def_1 --> al_08_01_def_extension
  al_08_01_prop_2 --> al_08_01_def_extension
  al_08_01_prop_2 --> al_08_01_thm_canonical
  al_08_01_thm_hom --> al_08_01_thm_canonical
  al_08_01_prop_2 --> al_08_01_def_operators
  al_05_02_def_matrix --> al_08_01_def_operators
  al_08_01_def_operators --> al_08_01_thm_trace_det
  al_02_04_thm_block --> al_08_01_thm_trace_det
  al_02_04_thm_product --> al_08_01_thm_trace_det
  al_06_04_thm_3 --> al_08_01_thm_trace_det
  al_08_01_def_operators --> al_08_01_thm_problem_5
  al_08_01_def_1 --> al_08_01_thm_problem_5
  al_08_01_def_1 --> al_08_02_def_tensor
  al_08_01_thm_canonical --> al_08_02_def_tensor
  al_05_03_def_dual --> al_08_02_def_tensor
  al_08_02_def_tensor --> al_08_02_def_multiplication
  al_08_01_prop_2 --> al_08_02_def_multiplication
  al_08_01_prop_2 --> al_08_02_def_contraction
  al_08_02_def_contraction --> al_08_02_thm_contractions
  al_08_01_thm_hom --> al_08_02_thm_contractions
  al_08_02_def_multiplication --> al_08_02_prop_coordinates
  al_08_02_def_contraction --> al_08_02_prop_coordinates
  al_08_02_def_tensor --> al_08_02_thm_transformation
  al_05_03_def_dual_basis --> al_08_02_thm_transformation
  al_08_02_def_contraction --> al_08_02_def_metric
  al_05_05_def_euclidean --> al_08_02_def_metric
  al_05_01_def_direct_sum --> al_08_02_def_external_sum
  al_05_01_def_grading --> al_08_02_def_tensor_algebra
  al_08_02_def_external_sum --> al_08_02_def_tensor_algebra
  al_08_02_def_multiplication --> al_08_02_def_tensor_algebra
  al_01_07_def_algebra --> al_08_02_def_tensor_algebra
  al_08_02_def_tensor_algebra --> al_08_02_thm_34
  al_08_01_thm_canonical --> al_08_02_thm_34
  al_08_02_def_tensor_algebra --> al_08_02_thm_universal
  al_08_01_prop_2 --> al_08_02_thm_universal
  al_08_01_def_multilinear --> al_08_03_def_symmetric_map
  al_08_03_def_symmetric_map --> al_08_03_def_symmetric_power
  al_08_03_def_symmetric_power --> al_08_03_prop_correct
  al_08_03_def_symmetric_power --> al_08_03_prop_1
  al_08_03_prop_1 --> al_08_03_def_symmetric_algebra
  al_08_02_def_external_sum --> al_08_03_def_symmetric_algebra
  al_08_03_def_symmetric_algebra --> al_08_03_thm_polynomials
  al_08_02_def_tensor_algebra --> al_08_03_def_sym
  al_08_03_def_sym --> al_08_03_thm_projector
  al_08_03_prop_1 --> al_08_03_prop_2
  al_08_03_thm_projector --> al_08_03_prop_2
  al_08_03_prop_2 --> al_08_03_prop_3
  al_08_03_thm_polynomials --> al_08_03_prop_3
  al_05_04_def_quadratic --> al_08_03_prop_3
  al_08_03_def_sym --> al_08_03_thm_50
  al_08_02_thm_34 --> al_08_03_thm_50
  al_08_03_prop_1 --> al_08_03_def_power_operator
  al_08_01_def_operators --> al_08_03_def_power_operator
  al_08_03_def_power_operator --> al_08_03_thm_53
  al_08_01_def_multilinear --> al_08_04_def_skew
  al_02_04_prop_transposition --> al_08_04_def_skew
  al_08_04_def_skew --> al_08_04_def_exterior_power
  al_08_04_def_exterior_power --> al_08_04_prop_1
  al_08_04_prop_1 --> al_08_04_def_exterior_algebra
  al_08_02_def_external_sum --> al_08_04_def_exterior_algebra
  al_08_04_def_exterior_algebra --> al_08_04_thm_super
  al_08_03_def_sym --> al_08_04_def_alt
  al_08_04_def_alt --> al_08_04_prop_2
  al_08_04_prop_1 --> al_08_04_prop_2
  al_08_04_prop_2 --> al_08_04_thm_60
  al_08_02_thm_34 --> al_08_04_thm_60
  al_02_04_def_determinant --> al_08_04_thm_60
  al_08_04_def_exterior_power --> al_08_04_thm_1
  al_05_01_thm_1 --> al_08_04_thm_1
  al_08_04_thm_1 --> al_08_04_prop_annihilator
  al_08_04_thm_1 --> al_08_04_thm_63
  al_02_04_def_determinant --> al_08_04_thm_63
  al_07_06_def_1 --> al_08_04_thm_63
  al_08_04_thm_63 --> al_08_04_thm_2
  al_02_04_thm_laplace --> al_08_04_thm_2
  al_08_04_prop_1 --> al_08_04_thm_operator
  al_08_04_thm_63 --> al_08_04_thm_operator
  al_06_01_thm_algebra --> al_08_04_thm_operator
  al_08_04_def_exterior_algebra --> al_08_04_def_pfaffian
  al_08_04_def_pfaffian --> al_08_04_thm_3
  al_08_04_thm_operator --> al_08_04_thm_3
  al_05_04_thm_6 --> al_08_04_thm_3
  al_02_04_thm_product --> al_08_04_thm_3
  al_02_02_def_dependence --> al_09_01_def_free
  al_09_01_def_free --> al_09_01_thm_1
  al_02_02_prop_main_lemma --> al_09_01_thm_1
  al_09_01_thm_1 --> al_09_01_thm_2
  al_02_04_thm_product --> al_09_01_thm_2
  al_09_01_def_free --> al_09_01_thm_3
  al_04_03_thm_subgroups --> al_09_01_thm_3
  al_09_01_def_free --> al_09_01_def_lattice
  al_09_01_thm_3 --> al_09_01_thm_4
  al_04_05_cor_lagrange --> al_09_01_thm_4
  al_09_01_def_elementary --> al_09_01_prop_1
  al_09_01_prop_1 --> al_09_01_thm_minors
  al_02_04_prop_type1 --> al_09_01_thm_minors
  al_09_01_thm_3 --> al_09_01_thm_5
  al_09_01_prop_1 --> al_09_01_thm_5
  al_09_01_thm_minors --> al_09_01_thm_5
  al_09_01_thm_5 --> al_09_01_prop_index
  al_08_02_def_external_sum --> al_09_01_def_sum
  al_09_01_def_sum --> al_09_01_prop_2
  al_04_06_def_hom --> al_09_01_prop_2
  al_09_01_prop_2 --> al_09_01_prop_crt_general
  al_09_01_thm_5 --> al_09_01_thm_6
  al_09_01_prop_2 --> al_09_01_thm_6
  al_04_06_thm_first_iso --> al_09_01_thm_6
  al_09_01_thm_6 --> al_09_01_prop_3
  al_04_03_def_order --> al_09_01_prop_3
  al_09_01_prop_3 --> al_09_01_thm_7
  al_03_02_thm_root_count --> al_09_01_thm_7
  al_09_01_thm_7 --> al_09_01_prop_units
  al_04_03_thm_order_power --> al_09_01_prop_units
  al_09_01_thm_7 --> al_09_01_prop_x4
  al_01_03_def_ring --> al_09_02_def_ideal
  al_04_05_def_coset --> al_09_02_def_ideal
  al_09_02_def_ideal --> al_09_02_prop_1
  al_01_05_def_compatible --> al_09_02_prop_1
  al_04_05_thm_normal --> al_09_02_def_quotient
  al_09_02_prop_1 --> al_09_02_def_quotient
  al_01_05_prop_identities_pass --> al_09_02_def_quotient
  al_04_06_thm_first_iso --> al_09_02_thm_1
  al_09_02_def_quotient --> al_09_02_thm_1
  al_09_01_def_sum --> al_09_02_def_sum
  al_09_02_def_ideal --> al_09_02_def_sum
  al_09_01_prop_units --> al_09_02_prop_units_n
  al_03_05_def_integral_domain --> al_09_02_def_pid
  al_09_02_def_ideal --> al_09_02_def_pid
  al_03_05_def_euclidean --> al_09_02_thm_2
  al_09_02_def_pid --> al_09_02_thm_3
  al_03_05_def_gcd --> al_09_02_thm_3
  al_09_02_thm_3 --> al_09_02_thm_4
  al_03_05_def_prime --> al_09_02_thm_4
  al_01_05_thm_field_iff_prime --> al_09_02_thm_4
  al_09_02_thm_4 --> al_09_02_thm_gauss
  al_09_01_thm_7 --> al_09_02_thm_gauss
  al_09_02_thm_gauss --> al_09_02_thm_two_squares
  al_03_05_thm_ufd --> al_09_02_thm_two_squares
  al_09_02_thm_3 --> al_09_02_thm_5
  al_09_02_thm_1 --> al_09_02_thm_5
  al_01_04_thm_roots --> al_09_02_prop_fourier
  al_01_03_def_ring_properties --> al_09_03_def_module
  al_01_06_def_vector_space --> al_09_03_def_module
  al_09_03_def_module --> al_09_03_def_quotient_module
  al_09_02_def_quotient --> al_09_03_def_quotient_module
  al_04_06_thm_first_iso --> al_09_03_thm_1
  al_09_03_def_module --> al_09_03_def_cyclic
  al_09_02_def_ideal --> al_09_03_def_cyclic
  al_09_03_thm_1 --> al_09_03_thm_2
  al_09_03_def_cyclic --> al_09_03_def_free
  al_09_01_def_free --> al_09_03_def_free
  al_09_02_thm_4 --> al_09_03_thm_3
  al_09_01_thm_3 --> al_09_03_thm_4
  al_09_01_prop_1 --> al_09_03_thm_4
  al_09_02_thm_3 --> al_09_03_thm_4
  al_09_03_def_cyclic --> al_09_03_def_primary
  al_09_01_def_torsion --> al_09_03_def_primary
  al_09_03_thm_4 --> al_09_03_thm_5
  al_09_02_thm_5 --> al_09_03_thm_5
  al_09_01_thm_6 --> al_09_03_thm_5
  al_09_03_thm_5 --> al_09_03_thm_6
  al_06_04_thm_3 --> al_09_03_thm_6
  al_09_03_thm_5 --> al_09_03_thm_problems_1_2
  al_06_05_def_minpoly --> al_09_03_thm_problems_1_2
  al_06_05_thm_1 --> al_09_03_thm_problems_1_2
  al_09_03_thm_1 --> al_09_03_prop_relation
  al_09_03_thm_4 --> al_09_03_prop_relation
  al_09_03_thm_5 --> al_09_03_prop_real
  al_09_02_def_ideal --> al_09_04_def_noetherian
  al_09_04_def_noetherian --> al_09_04_prop_1
  al_09_02_def_quotient --> al_09_04_prop_1
  al_09_04_prop_1 --> al_09_04_thm_1
  al_09_03_thm_2 --> al_09_04_thm_1
  al_09_04_thm_1 --> al_09_04_thm_2
  al_09_04_def_noetherian --> al_09_04_thm_2
  al_09_04_thm_2 --> al_09_04_cor_2
  al_09_04_prop_1 --> al_09_04_cor_2
  al_03_07_def_lex --> al_09_04_def_groebner
  al_09_04_cor_2 --> al_09_04_def_groebner
  al_09_04_def_groebner --> al_09_04_prop_groebner
  al_09_04_thm_2 --> al_09_04_prop_groebner
  al_09_02_def_ideal --> al_09_04_def_radical
  al_09_04_def_noetherian --> al_09_04_def_prime
  al_03_05_def_prime --> al_09_04_def_prime
  al_09_04_def_prime --> al_09_04_prop_2
  al_09_04_cor_2 --> al_09_04_thm_3
  al_09_04_prop_2 --> al_09_04_thm_3
  al_09_04_def_radical --> al_09_04_thm_3
  al_01_03_def_subfield --> al_09_05_def_finite
  al_02_02_thm_dimension --> al_09_05_def_finite
  al_09_02_thm_4 --> al_09_05_thm_1
  al_09_05_def_finite --> al_09_05_thm_1
  al_09_02_def_pid --> al_09_05_def_minimal
  al_09_05_def_minimal --> al_09_05_thm_2
  al_09_05_thm_1 --> al_09_05_thm_2
  al_09_02_thm_1 --> al_09_05_thm_2
  al_09_05_def_finite --> al_09_05_thm_3
  al_09_05_thm_3 --> al_09_05_thm_5
  al_09_05_thm_2 --> al_09_05_thm_5
  al_09_05_thm_1 --> al_09_05_prop_sum
  al_08_01_thm_trace_det --> al_09_05_prop_sum
  al_09_05_thm_1 --> al_09_05_def_splitting
  al_09_05_def_splitting --> al_09_05_thm_6
  al_09_05_thm_6 --> al_09_05_thm_7
  al_01_05_thm_frobenius --> al_09_05_thm_7
  al_04_05_cor_lagrange --> al_09_05_thm_7
  al_03_02_thm_multiplicity_derivative --> al_09_05_thm_7
  al_09_01_thm_7 --> al_09_05_thm_7
  al_09_05_def_finite --> al_09_05_def_trace
  al_09_03_def_module --> al_09_05_def_integral
  al_09_05_def_integral --> al_09_05_thm_8_11
  al_09_04_thm_1 --> al_09_05_thm_8_11
  al_09_05_thm_8_11 --> al_09_05_def_normal
  al_03_10_def_quot --> al_09_05_def_normal
  al_09_05_def_normal --> al_09_05_thm_12
  al_09_05_def_trace --> al_09_05_thm_12
  al_09_05_thm_8_11 --> al_09_05_thm_12
  al_09_04_thm_1 --> al_09_05_thm_12
  al_09_05_thm_12 --> al_09_05_thm_integers
  al_09_01_thm_6 --> al_09_05_thm_integers
  al_09_05_def_minimal --> al_09_06_def_transcendence
  al_09_06_def_transcendence --> al_09_06_prop_1_2
  al_09_05_thm_5 --> al_09_06_prop_1_2
  al_09_06_def_transcendence --> al_09_06_prop_3
  al_09_05_thm_5 --> al_09_06_prop_3
  al_09_06_prop_3 --> al_09_06_thm_1
  al_09_06_def_transcendence --> al_09_06_thm_2
  al_09_05_def_integral --> al_09_06_thm_2
  al_09_05_thm_8_11 --> al_09_06_thm_2
  al_09_06_thm_2 --> al_09_06_thm_3
  al_09_05_thm_3 --> al_09_06_thm_3
  al_09_06_thm_3 --> al_09_06_thm_4
  al_09_02_def_ideal --> al_09_06_prop_points
  al_09_06_thm_4 --> al_09_06_thm_5
  al_09_06_prop_points --> al_09_06_thm_5
  al_09_04_def_radical --> al_09_06_thm_5
  al_09_06_thm_5 --> al_09_06_cor_certificate
  al_09_04_thm_2 --> al_09_06_def_variety
  al_09_02_def_ideal --> al_09_06_def_variety
  al_09_06_thm_5 --> al_09_06_prop_dictionary
  al_09_06_def_variety --> al_09_06_prop_dictionary
  al_09_06_def_variety --> al_09_06_def_zariski
  an_02_02_thm_open_axioms --> al_09_06_def_zariski
  al_09_06_def_zariski --> al_09_06_thm_6
  al_09_06_def_zariski --> al_09_06_prop_4
  al_09_06_thm_1 --> al_09_06_def_dimension
  al_09_06_thm_6 --> al_09_06_def_dimension
  al_09_06_def_dimension --> al_09_06_thm_7
  al_09_04_def_noetherian --> al_09_07_thm_1
  al_03_05_def_prime --> al_09_07_thm_1
  al_03_05_thm_ufd --> al_09_07_thm_2
  al_09_04_def_prime --> al_09_07_thm_2
  al_09_02_def_pid --> al_09_07_def_factorial
  al_09_07_thm_2 --> al_09_07_def_factorial
  al_09_02_thm_3 --> al_09_07_def_factorial
  al_09_05_def_normal --> al_09_07_thm_3
  al_09_07_def_factorial --> al_09_07_thm_3
  al_03_06_thm_rational_roots --> al_09_07_thm_3
  al_03_06_thm_gauss --> al_09_07_lemma_1
  al_09_07_thm_2 --> al_09_07_lemma_1
  al_09_07_lemma_1 --> al_09_07_thm_4
  al_03_07_thm_functions --> al_09_07_lemma_2
  al_09_07_thm_4 --> al_09_07_thm_5
  al_09_06_thm_5 --> al_09_07_thm_5
  al_09_06_thm_7 --> al_09_07_thm_5
  al_09_04_def_prime --> al_09_07_def_valuation
  al_09_05_def_normal --> al_09_07_def_valuation
  al_09_05_thm_integers --> al_09_07_thm_6
  al_09_04_def_prime --> al_09_07_thm_6
  al_09_07_thm_6 --> al_09_07_thm_dedekind
  al_04_01_def_group --> al_10_01_def_direct
  al_09_01_def_sum --> al_10_01_def_direct
  al_04_05_def_normal --> al_10_01_lemma_1
  al_10_01_lemma_1 --> al_10_01_prop_1
  al_10_01_def_direct --> al_10_01_prop_1
  al_04_06_def_hom --> al_10_01_def_aut
  al_10_01_def_aut --> al_10_01_thm_inner
  al_04_06_thm_first_iso --> al_10_01_thm_inner
  al_04_05_def_normal --> al_10_01_def_semidirect
  al_10_01_def_semidirect --> al_10_01_thm_external
  al_10_01_def_aut --> al_10_01_thm_external
  al_04_06_thm_first_iso --> al_10_01_thm_external
  al_04_04_def_generated --> al_10_02_def_commutator
  al_10_02_def_commutator --> al_10_02_prop_basic
  al_04_06_prop_hom --> al_10_02_prop_basic
  al_10_01_thm_inner --> al_10_02_prop_basic
  al_10_02_prop_basic --> al_10_02_thm_1
  al_04_06_thm_first_iso --> al_10_02_thm_1
  al_04_04_thm_transpositions --> al_10_02_prop_1
  al_04_06_def_sign --> al_10_02_prop_1
  al_04_04_thm_elementary --> al_10_02_prop_2
  al_02_04_prop_type1 --> al_10_02_prop_2
  al_10_02_def_commutator --> al_10_02_def_solvable
  al_10_02_def_solvable --> al_10_02_prop_solvable
  al_10_02_prop_basic --> al_10_02_prop_solvable
  al_04_06_def_hom --> al_10_03_def_action
  al_10_03_def_action --> al_10_03_prop_functions
  al_10_03_def_action --> al_10_03_def_orbits
  al_04_05_def_orbit --> al_10_03_def_orbits
  al_10_03_def_action --> al_10_03_def_stabilizer
  al_04_05_def_coset --> al_10_03_def_stabilizer
  al_10_03_def_stabilizer --> al_10_03_thm_1
  al_04_05_thm_orbit_stabilizer --> al_10_03_thm_1
  al_10_03_thm_1 --> al_10_03_lem_burnside
  al_10_03_thm_1 --> al_10_03_def_centralizer
  al_10_03_def_orbits --> al_10_03_def_centralizer
  al_10_03_thm_1 --> al_10_04_lem_count
  al_10_04_lem_count --> al_10_04_thm_1
  al_10_03_def_centralizer --> al_10_04_thm_1
  al_10_04_thm_1 --> al_10_04_cor_1
  al_10_02_prop_solvable --> al_10_04_cor_1
  al_10_04_def_sylow --> al_10_04_thm_2
  al_10_03_def_centralizer --> al_10_04_thm_2
  al_09_01_thm_6 --> al_10_04_thm_2
  al_09_01_def_torsion --> al_10_04_thm_2
  al_10_04_thm_2 --> al_10_04_thm_3
  al_10_04_lem_count --> al_10_04_thm_3
  al_10_04_thm_3 --> al_10_04_thm_4
  al_10_03_def_centralizer --> al_10_04_thm_4
  al_04_05_def_normal --> al_10_05_def_simple
  al_10_05_def_simple --> al_10_05_prop_abelian
  al_10_02_def_solvable --> al_10_05_prop_abelian
  al_04_03_thm_subgroups --> al_10_05_prop_abelian
  al_10_05_def_simple --> al_10_05_def_series
  al_10_05_def_series --> al_10_05_thm_jordan_holder
  al_04_06_thm_first_iso --> al_10_05_thm_jordan_holder
  al_04_06_prop_sign_cycles --> al_10_05_lem_1
  al_10_05_lem_1 --> al_10_05_prop_1
  al_10_05_def_simple --> al_10_05_def_psl
  al_10_05_def_simple --> al_10_05_thm_so3
  al_09_05_thm_3 --> al_10_06_prop_1
  al_10_06_prop_1 --> al_10_06_thm_1
  al_09_01_thm_7 --> al_10_06_thm_1
  al_10_06_prop_1 --> al_10_06_def_galois
  al_10_06_thm_1 --> al_10_06_def_galois
  al_09_05_def_splitting --> al_10_06_def_separable
  al_10_06_def_separable --> al_10_06_prop_2
  al_09_05_thm_6 --> al_10_06_thm_2
  al_10_06_prop_1 --> al_10_06_thm_2
  al_10_06_thm_1 --> al_10_07_thm_1
  al_10_06_def_galois --> al_10_07_thm_1
  al_04_06_thm_first_iso --> al_10_07_thm_1
  al_09_05_def_finite --> al_10_07_def_radicals
  al_10_02_def_solvable --> al_10_07_thm_2
  al_10_07_thm_1 --> al_10_07_thm_2
  al_10_07_def_radicals --> al_10_07_thm_2
  al_10_02_prop_solvable --> al_10_07_thm_2
  al_10_06_thm_2 --> al_10_07_thm_2
  al_10_07_thm_2 --> al_10_07_cor_general
  al_10_07_thm_1 --> al_10_07_thm_3
  al_09_05_thm_3 --> al_10_07_thm_3
  al_10_05_thm_jordan_holder --> al_10_07_thm_3
  al_10_04_cor_1 --> al_10_07_thm_3
  al_10_07_thm_1 --> al_10_07_thm_fta
  al_10_07_thm_3 --> al_10_07_thm_fta
  al_10_04_thm_2 --> al_10_07_thm_fta
  al_06_01_thm_algebra --> al_11_01_def_representation
  al_04_06_thm_first_iso --> al_11_01_def_representation
  al_11_01_def_representation --> al_11_01_def_morphism
  al_05_02_def_linear --> al_11_01_def_morphism
  al_11_01_def_morphism --> al_11_01_prop_1
  al_02_03_thm_nullity --> al_11_01_prop_1
  al_08_01_def_extension --> al_11_01_prop_1
  al_06_01_def_invariant --> al_11_01_def_irreducible
  al_11_01_def_representation --> al_11_01_def_irreducible
  al_06_02_def_complexification --> al_11_01_prop_2
  al_11_01_def_irreducible --> al_11_01_prop_2
  al_11_01_def_irreducible --> al_11_01_ex_standard
  al_11_01_prop_2 --> al_11_01_ex_standard
  al_11_01_def_irreducible --> al_11_01_thm_1
  al_05_02_def_ker_im --> al_11_01_thm_1
  al_11_01_thm_1 --> al_11_01_thm_schur
  al_06_02_thm_1 --> al_11_01_thm_schur
  al_11_01_thm_schur --> al_11_01_cor_schur
  al_11_01_thm_1 --> al_11_01_cor_schur
  al_11_01_def_irreducible --> al_11_01_def_completely_reducible
  al_05_01_def_direct_sum --> al_11_01_def_completely_reducible
  al_11_01_def_completely_reducible --> al_11_01_prop_3
  al_11_01_def_completely_reducible --> al_11_01_thm_3
  al_11_01_prop_3 --> al_11_01_thm_3
  al_11_01_thm_3 --> al_11_01_cor_sum
  al_11_01_thm_3 --> al_11_01_def_isotypic
  al_11_01_def_morphism --> al_11_01_def_isotypic
  al_11_01_thm_1 --> al_11_01_thm_isotypic
  al_11_01_def_isotypic --> al_11_01_thm_isotypic
  al_11_01_cor_schur --> al_11_01_thm_4
  al_11_01_thm_3 --> al_11_01_thm_4
  al_08_01_def_1 --> al_11_01_thm_4
  al_11_01_thm_4 --> al_11_01_thm_burnside
  al_08_01_thm_hom --> al_11_01_thm_burnside
  al_11_01_thm_isotypic --> al_11_01_prop_4
  al_11_01_thm_schur --> al_11_01_prop_4
  al_07_02_prop_3 --> al_11_02_lem_1
  al_07_01_def_barycentric --> al_11_02_lem_1
  al_11_02_lem_1 --> al_11_02_thm_1
  al_11_01_def_completely_reducible --> al_11_02_thm_1
  al_07_01_thm_2 --> al_11_02_thm_1
  al_11_02_thm_1 --> al_11_02_ex_cube
  al_06_02_prop_1 --> al_11_02_ex_cube
  an_02_06_def_tvs --> al_11_02_def_topological
  an_02_07_def_compact --> al_11_02_def_topological
  al_07_03_prop_3 --> al_11_02_def_centre
  al_11_02_def_centre --> al_11_02_prop_centre
  al_07_03_thm_2 --> al_11_02_prop_centre
  al_11_02_prop_centre --> al_11_02_lem_2
  al_11_02_def_topological --> al_11_02_lem_2
  al_07_03_prop_2 --> al_11_02_lem_2
  al_11_02_lem_2 --> al_11_02_thm_2
  al_11_02_thm_1 --> al_11_02_thm_2
  al_11_02_thm_2 --> al_11_02_ex_abelian
  al_11_01_cor_schur --> al_11_02_ex_abelian
  al_11_02_lem_2 --> al_11_02_thm_3
  al_05_05_def_euclidean --> al_11_02_thm_3
  al_11_02_thm_3 --> al_11_02_cor_3
  al_05_05_def_orthonormal --> al_11_02_cor_3
  al_11_02_lem_1 --> al_11_02_prop_trace
  classDef axiom fill:#f3ead7,stroke:#b08a2e
  classDef def fill:#e6eef6,stroke:#2f5d8a
  classDef thm fill:#ececec,stroke:#2b2b2b,stroke-width:2px
  classDef lemma fill:#ececec,stroke:#2b2b2b
  classDef prop fill:#ececec,stroke:#2b2b2b
  classDef cor fill:#f4f4f4,stroke:#2b2b2b
```

## [[an.01.01 Sets. Elementary operations\|an.01.01 Множини. Елементарні операції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | озн. | — | [[an.01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] |
| [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | аксіома | — | [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.05 Cardinality. Countable sets#^prop-powerset-2-alpha\|Частини ↔ характеристичні функції]] |
| [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | аксіома | — | [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]], [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] |
| [[an.01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]] | аксіома | — | [[an.01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]] |
| [[an.01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]] | теорема | [[an.01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[an.01.05 Cardinality. Countable sets#^prop-powerset-2-alpha\|Частини ↔ характеристичні функції]] |
| [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]] | озн. | [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]] |
| [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]] | теорема | [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] |
| [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | озн. | [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]] |
| [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | теорема | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]] |
| [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | озн. | — | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]], [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[al.01.01 Introduction#^def-operation\|Операція]] |

## [[an.01.02 Maps. Functions\|an.01.02 Відображення. Функції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[al.01.01 Introduction#^def-operation\|Операція]] |
| [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]], [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]], [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] |
| [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] |
| [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] |
| [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] | теорема | [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] |
| [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] |
| [[an.01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]] |
| [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | озн. | — | [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.03.08 Implicit function theorem#^def-implicit\|Неявна функція]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] |
| [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | теорема | [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] |
| [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | аксіома | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]], [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]], [[an.01.05 Cardinality. Countable sets#^thm-aleph0-least\|Теорема 7]], [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]], [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali\|Приклад 2°: неізмірна множина]] |
| [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | теорема | [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]] |
| [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | озн. | — | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]], [[an.02.06 Product topology#^def-separate\|Роздільна неперервність]] |
| [[an.01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]] | озн. | [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | — |

## [[an.01.03 Equivalence relations. Quotient set\|an.01.03 Відношення еквівалентності. Фактормножина]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.04 Order relations#^def-order\|Відношення порядку]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]], [[an.02.10 Supplement general topology of connected spaces#^thm-linked-equivalence\|Теорема 36₄]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]], [[al.01.05 Residue rings#^def-congruence\|Порівнянність і лишки]], [[al.04.02 Groups in geometry and physics#^prop-figure-equivalence\|Рівність фігур — еквівалентність]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.05 Cardinality. Countable sets#^def-cardinal\|Кардинальне число]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]] | озн. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]] |
| [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] | твердж. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]], [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]], [[al.03.10 The field of rational functions#^def-quot\|Поле відношень]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | твердж. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp-quotient\|Простори]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] | теорема | [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | — |

## [[an.01.04 Order relations\|an.01.04 Відношення порядку]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.04 Order relations#^def-order\|Відношення порядку]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[an.01.04 Order relations#^def-total-order\|Повний порядок]], [[an.01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]], [[an.01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[an.01.04 Order relations#^def-maximal\|Максимальний елемент]], [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]], [[an.01.04 Order relations#^def-interval\|Інтервали й перерізи]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]], [[an.01.04 Order relations#^def-extended-line\|Пополнена пряма]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]] |
| [[an.01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] |
| [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]] | озн. | [[an.01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]] | [[an.01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] |
| [[an.01.04 Order relations#^prop-max-unique\|Максимум єдиний]] | твердж. | [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]], [[an.01.04 Order relations#^def-order\|Відношення порядку]] | [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] |
| [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | озн. | [[an.01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]], [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]] | [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[an.01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]], [[an.02.07 Compact spaces. Elementary properties#^def-limsup\|Верхня й нижня границі]], [[an.02.08 Continuous functions on compact spaces#^prop-distance-lipschitz\|Відстань до множини 1-ліпшицева]], [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
| [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] | твердж. | [[an.01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]] | — |
| [[an.01.04 Order relations#^def-maximal\|Максимальний елемент]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | теорема | [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]], [[an.01.05 Cardinality. Countable sets#^thm-reals-uncountable\|Теорема 9]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]], [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] |
| [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]] | твердж. | [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]] | твердж. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | — |
| [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]] | твердж. | [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]] | твердж. | [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]], [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]] |
| [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]] | твердж. | [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]], [[an.01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[an.01.04 Order relations#^def-interval\|Інтервали й перерізи]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]], [[an.02.09 Connected spaces#^def-path\|Шлях]] |
| [[an.01.04 Order relations#^def-extended-line\|Пополнена пряма]] | озн. | [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] |
| [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] | твердж. | [[an.01.04 Order relations#^def-extended-line\|Пополнена пряма]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]], [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
| [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.04 Order relations#^def-order\|Відношення порядку]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | — |

## [[an.01.05 Cardinality. Countable sets\|an.01.05 Потужності. Зліченні множини]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]] | озн. | [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.05 Cardinality. Countable sets#^def-cardinal\|Кардинальне число]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]], [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]] |
| [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]] | теорема | [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.01.05 Cardinality. Countable sets#^cor-trichotomy\|Наслідок]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]], [[an.01.05 Cardinality. Countable sets#^thm-aleph0-least\|Теорема 7]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]], [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]], [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples\|Наслідки 1°–5°]] |
| [[an.01.05 Cardinality. Countable sets#^cor-trichotomy\|Наслідок]] | наслідок | [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]] | [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]] |
| [[an.01.05 Cardinality. Countable sets#^def-cardinal\|Кардинальне число]] | озн. | [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] | [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]] |
| [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]] | твердж. | [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]] | [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]], [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]] |
| [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]], [[an.01.05 Cardinality. Countable sets#^def-cardinal\|Кардинальне число]] | [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.05 Cardinality. Countable sets#^prop-powerset-2-alpha\|Частини ↔ характеристичні функції]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]] |
| [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]] | теорема | [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]], [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]] |
| [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]] | теорема | [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali\|Приклад 2°: неізмірна множина]] |
| [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]] | теорема | [[an.01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.05 Cardinality. Countable sets#^cor-trichotomy\|Наслідок]] | [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples\|Наслідки 1°–5°]] |
| [[an.01.05 Cardinality. Countable sets#^prop-powerset-2-alpha\|Частини ↔ характеристичні функції]] | твердж. | [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]], [[an.01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]] |
| [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]] | озн. | [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]] | [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^thm-reals-uncountable\|Теорема 9]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]] |
| [[an.01.05 Cardinality. Countable sets#^thm-aleph0-least\|Теорема 7]] | теорема | [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | — |
| [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]] | теорема | [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]], [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]], [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]] | [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]], [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]], [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]], [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]] |
| [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]] | наслідок | [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]], [[an.01.05 Cardinality. Countable sets#^cor-transcendental\|Трансцендентні числа існують]] |
| [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]] | наслідок | [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]] | [[an.01.05 Cardinality. Countable sets#^cor-transcendental\|Трансцендентні числа існують]], [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples\|Наслідки 1°–5°]] |
| [[an.01.05 Cardinality. Countable sets#^thm-reals-uncountable\|Теорема 9]] | теорема | [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | [[an.01.05 Cardinality. Countable sets#^cor-transcendental\|Трансцендентні числа існують]] |
| [[an.01.05 Cardinality. Countable sets#^cor-transcendental\|Трансцендентні числа існують]] | наслідок | [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]], [[an.01.05 Cardinality. Countable sets#^thm-reals-uncountable\|Теорема 9]], [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]] | — |
| [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]] | озн. | [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.05 Cardinality. Countable sets#^prop-powerset-2-alpha\|Частини ↔ характеристичні функції]], [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]] | [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]] |
| [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]] | теорема | [[an.01.05 Cardinality. Countable sets#^def-continuum\|Континуум]], [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.05 Cardinality. Countable sets#^thm-n-times-n\|ℕ × ℕ зліченна; теорема 8]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]] | [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples\|Наслідки 1°–5°]] |
| [[an.01.05 Cardinality. Countable sets#^cor-continuum-examples\|Наслідки 1°–5°]] | наслідок | [[an.01.05 Cardinality. Countable sets#^thm-continuum-arith\|Теорема 10]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]], [[an.01.05 Cardinality. Countable sets#^cor-z-q-algebraic\|Наслідки 2°–4°]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]] | — |

## [[an.01.06 Some basic notions of logic\|an.01.06 Деякі основні поняття логіки]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]] | озн. | — | [[an.01.06 Some basic notions of logic#^thm-contrapositive\|Теорема 11]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.06 Some basic notions of logic#^prop-explosion\|З суперечності випливає все]] |
| [[an.01.06 Some basic notions of logic#^thm-contrapositive\|Теорема 11]] | теорема | [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]] | [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]] |
| [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | озн. | — | [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.06 Some basic notions of logic#^prop-explosion\|З суперечності випливає все]] |
| [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]] | твердж. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | — |
| [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | озн. | [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]], [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]], [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]], [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]], [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[al.01.03 Rings and fields#^def-zero-divisor\|Дільник нуля; кільце без дільників нуля]] |
| [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]] | озн. | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] |
| [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]] | теорема | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | — |
| [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]] | озн. | [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] |
| [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]] | твердж. | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-pointwise\|Поточкова збіжність]] |
| [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]] | твердж. | [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | — |
| [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]] | твердж. | [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | — |
| [[an.01.06 Some basic notions of logic#^prop-explosion\|З суперечності випливає все]] | твердж. | [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]], [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]] | — |

## [[an.02.01 Metric spaces. Elementary examples\|an.02.01 Метричні простори. Елементарні приклади]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]], [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]], [[an.02.04 Metric spaces and topological spaces#^prop-bounded-metric\|Обмежена еквівалентна метрика]], [[an.02.07 Compact spaces. Elementary properties#^lem-lebesgue\|Лема 1]], [[an.02.07 Compact spaces. Elementary properties#^lem-eps-net\|Лема 2]], [[an.02.08 Continuous functions on compact spaces#^prop-distance-lipschitz\|Відстань до множини 1-ліпшицева]], [[an.02.10 Supplement general topology of connected spaces#^thm-ext-metrizable\|Теорема 38]], [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.12 Fixed-point theorem#^def-contraction\|Стиск, нерухома точка]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-sup-metric\|Sup-метрика]], [[al.07.04 Euclidean affine spaces#^def-1\|Означення 1]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.06 Product topology#^thm-distance-continuous\|Теорема 17₂]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] |
| [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | [[an.02.04 Metric spaces and topological spaces#^prop-bounded-metric\|Обмежена еквівалентна метрика]], [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]], [[an.02.11 Complete metric spaces#^thm-cauchy-bounded\|Теорема 39]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-sup-metric\|Sup-метрика]] |
| [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]] | озн. | — | [[an.02.01 Metric spaces. Elementary examples#^prop-norm-consequences\|Наслідки аксіом норми]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]], [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]], [[an.02.06 Product topology#^thm-normed-tvs\|Нормований простір — топологічний векторний]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-norm-consequences\|Наслідки аксіом норми]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] |
| [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | теорема | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] |
| [[an.02.01 Metric spaces. Elementary examples#^def-convex\|Відрізок і опукла множина]] | озн. | — | [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]], [[an.03.10 Constrained extrema#^def-p-norm\|Норма порядку, середнє порядку]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^def-convex\|Відрізок і опукла множина]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | [[an.02.10 Supplement general topology of connected spaces#^prop-polygonal\|Зв'язна відкрита множина нормованого простору]] |
| [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]] | теорема | [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]], [[an.03.01 Affine spaces#^thm-cauchy-schwarz\|Теорема 2₂]], [[an.03.10 Constrained extrema#^cor-conjugate\|Наслідки 1, 1₂]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | [[an.02.04 Metric spaces and topological spaces#^cor-three-norms\|Наслідок]] |

## [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density\|an.02.02 Відкриті й замкнені множини. Околи, внутрішність, межа, замикання, щільність]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]], [[an.02.07 Compact spaces. Elementary properties#^lem-lebesgue\|Лема 1]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | твердж. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]], [[an.02.04 Metric spaces and topological spaces#^def-regular\|Регулярний простір]], [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]], [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-zariski\|Топологія Зариського; означення 3–4]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.04 Metric spaces and topological spaces#^def-regular\|Регулярний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.10 Supplement general topology of connected spaces#^def-locally-connected\|Локально зв'язний простір]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.10 Supplement general topology of connected spaces#^thm-components-open\|Теорема 36₆]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.09 Connected spaces#^thm-customs\|Теорема 36]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.10 Supplement general topology of connected spaces#^thm-closure\|Теорема 36₃]], [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]] | [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.07 Compact spaces. Elementary properties#^prop-finite-union\|Скінченне об'єднання компактів]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]] | твердж. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | [[an.02.05 Sequences. Limits. Convergence#^cor-sequentially-closed\|Наслідок]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]] | [[an.02.11 Complete metric spaces#^cor-dense-incomplete\|Наслідки теореми 42]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]], [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]], [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]], [[an.02.07 Compact spaces. Elementary properties#^prop-finite-union\|Скінченне об'єднання компактів]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.10 Supplement general topology of connected spaces#^thm-closure\|Теорема 36₃]] |

## [[an.02.03 Continuous maps. Homeomorphisms\|an.02.03 Неперервні функції. Гомеоморфізми]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]], [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[an.02.05 Sequences. Limits. Convergence#^prop-continuity-limit\|Неперервність як границя]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.06 Product topology#^def-tvs\|Топологічна група, топологічний векторний простір]], [[an.02.06 Product topology#^def-separate\|Роздільна неперервність]], [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous\|Напівнеперервна функція]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]], [[an.02.09 Connected spaces#^def-path\|Шлях]], [[an.02.12 Fixed-point theorem#^thm-parameter\|Теорема 46₂]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.02.16 Infinite products of numbers and functions#^thm-log-series\|Теорема 69]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-one-sided\|Неперервність справа й зліва]], [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]], [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.02.06 Product topology#^prop-projections\|Проєкції неперервні]], [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.08 Continuous functions on compact spaces#^cor-bounded\|Наслідки 1 і 2]], [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.09 Connected spaces#^thm-ivp-converse\|Теорема 34]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-kernel-closed\|Ядро замкнене, образ — не обов'язково]], [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] | теорема | [[an.02.01 Metric spaces. Elementary examples#^prop-norm-consequences\|Наслідки аксіом норми]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]], [[an.02.10 Supplement general topology of connected spaces#^thm-not-homeomorphic\|thm-not-homeomorphic]], [[an.02.10 Supplement general topology of connected spaces#^thm-ext-metrizable\|Теорема 38]], [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]], [[an.03.08 Implicit function theorem#^def-open-map\|Відкрите відображення, локальний гомеоморфізм]], [[an.03.09 Differentiable manifolds#^def-param\|Параметричне представлення]], [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]] |
| [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] | [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]], [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.08 Implicit function theorem#^thm-open-maps\|Твердження A–D]] |

## [[an.02.04 Metric spaces and topological spaces\|an.02.04 Метричні й топологічні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]] | [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]], [[an.02.04 Metric spaces and topological spaces#^prop-bounded-metric\|Обмежена еквівалентна метрика]], [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms\|Норми на добутку]], [[an.06.08 Applications of forms to algebraic topology#^cor-68\|Два знамениті наслідки]] |
| [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | теорема | [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.02.04 Metric spaces and topological spaces#^cor-three-norms\|Наслідок]], [[an.02.04 Metric spaces and topological spaces#^thm-finite-dim\|Теорема 13]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-findim-continuous\|Скінченновимірний випадок]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.03.06 Higher-order derivatives#^thm-cm-partials\|Теорема 17]] |
| [[an.02.04 Metric spaces and topological spaces#^prop-bounded-metric\|Обмежена еквівалентна метрика]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]], [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]] | — |
| [[an.02.04 Metric spaces and topological spaces#^cor-three-norms\|Наслідок]] | наслідок | [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | — |
| [[an.02.04 Metric spaces and topological spaces#^thm-finite-dim\|Теорема 13]] | теорема | [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-findim-continuous\|Скінченновимірний випадок]] |
| [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.02.04 Metric spaces and topological spaces#^prop-closed-nbhds-intersection\|Перетин замкнених околів точки — сама точка]], [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]], [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] |
| [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]] | озн. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]] | [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.10 Supplement general topology of connected spaces#^thm-ext-metrizable\|Теорема 38]], [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]] |
| [[an.02.04 Metric spaces and topological spaces#^def-regular\|Регулярний простір]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]] |
| [[an.02.04 Metric spaces and topological spaces#^prop-closed-nbhds-intersection\|Перетин замкнених околів точки — сама точка]] | твердж. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]] | [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]] |
| [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]] | [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] |
| [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]] | озн. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]] | [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]], [[an.02.07 Compact spaces. Elementary properties#^thm-extended-compact\|Теорема 19]], [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous\|Напівнеперервна функція]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] |

## [[an.02.05 Sequences. Limits. Convergence\|an.02.05 Послідовності. Границі. Збіжність]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.02.05 Sequences. Limits. Convergence#^def-double\|Подвійні послідовності]], [[an.02.05 Sequences. Limits. Convergence#^def-real-limits\|Границі функцій дійсної змінної]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]], [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]], [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-pointwise\|Поточкова збіжність]], [[an.02.16 Infinite products of numbers and functions#^def-product\|Збіжний добуток]], [[al.03.03 Fundamental theorem of algebra#^def-convergence\|Означення 1–2]] |
| [[an.02.05 Sequences. Limits. Convergence#^def-double\|Подвійні послідовності]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | — |
| [[an.02.05 Sequences. Limits. Convergence#^def-real-limits\|Границі функцій дійсної змінної]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]], [[an.03.03 Derivative of a map between affine spaces#^def-contingent\|Дотичний вектор, контингенція]] |
| [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.05 Sequences. Limits. Convergence#^prop-continuity-limit\|Неперервність як границя]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange\|Теорема 66]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-one-sided\|Неперервність справа й зліва]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative\|Похідна, однобічні похідні]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]] |
| [[an.02.05 Sequences. Limits. Convergence#^prop-continuity-limit\|Неперервність як границя]] | твердж. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]] | — |
| [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]] | теорема | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.07 Compact spaces. Elementary properties#^thm-unique-cluster\|Теорема 27]], [[an.02.11 Complete metric spaces#^thm-complete-closed\|Теорема 42]], [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]] |
| [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.02.05 Sequences. Limits. Convergence#^cor-sequentially-closed\|Наслідок]], [[an.02.11 Complete metric spaces#^thm-complete-closed\|Теорема 42]], [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]] |
| [[an.02.05 Sequences. Limits. Convergence#^cor-sequentially-closed\|Наслідок]] | наслідок | [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]] | — |
| [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.06 Product topology#^thm-normed-tvs\|Нормований простір — топологічний векторний]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]], [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]] |

## [[an.02.06 Product topology\|an.02.06 Топологічний добуток]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]] | озн. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]] | [[an.02.06 Product topology#^prop-projections\|Проєкції неперервні]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]], [[an.02.06 Product topology#^thm-distance-continuous\|Теорема 17₂]], [[an.02.06 Product topology#^def-tvs\|Топологічна група, топологічний векторний простір]], [[an.02.11 Complete metric spaces#^thm-product-complete\|Теорема 44]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms\|Норми на добутку]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] |
| [[an.02.06 Product topology#^prop-projections\|Проєкції неперервні]] | твердж. | [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]] |
| [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | теорема | [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.06 Product topology#^prop-projections\|Проєкції неперервні]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]] | [[an.02.06 Product topology#^thm-normed-tvs\|Нормований простір — топологічний векторний]], [[an.02.07 Compact spaces. Elementary properties#^thm-product-compact\|Теорема 26]], [[an.02.11 Complete metric spaces#^thm-product-complete\|Теорема 44]], [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.03.03 Derivative of a map between affine spaces#^thm-c1\|Теорема 10]] |
| [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]] | твердж. | [[an.02.06 Product topology#^prop-projections\|Проєкції неперервні]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]] | [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]] |
| [[an.02.06 Product topology#^thm-distance-continuous\|Теорема 17₂]] | теорема | [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]] | [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]] |
| [[an.02.06 Product topology#^def-tvs\|Топологічна група, топологічний векторний простір]] | озн. | [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-topological\|Означення 1]] |
| [[an.02.06 Product topology#^thm-normed-tvs\|Нормований простір — топологічний векторний]] | теорема | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]] |
| [[an.02.06 Product topology#^def-separate\|Роздільна неперервність]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | — |

## [[an.02.07 Compact spaces. Elementary properties\|an.02.07 Компактні простори. Елементарні властивості]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | озн. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | [[an.02.07 Compact spaces. Elementary properties#^prop-finite-union\|Скінченне об'єднання компактів]], [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]], [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.08 Continuous functions on compact spaces#^thm-usc-max\|Теорема 30₂]], [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-locally-uniform-compact\|Локально рівномірна = рівномірна на компактах]], [[an.04.02 Radon measures on a locally compact space#^lemma-compact-sum\|Лема 2]], [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion\|Лема 3]], [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-open-props\|Властивості 1°, 2°]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4\|Теорема 39₄]], [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-topological\|Означення 1]] |
| [[an.02.07 Compact spaces. Elementary properties#^prop-finite-union\|Скінченне об'єднання компактів]] | твердж. | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] | — |
| [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]] | твердж. | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.07 Compact spaces. Elementary properties#^thm-extended-compact\|Теорема 19]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]], [[an.04.07 Narrow convergence of Radon measures#^thm-66\|Теорема 66]], [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-extended-compact\|Теорема 19]] | теорема | [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] | [[an.02.07 Compact spaces. Elementary properties#^def-limsup\|Верхня й нижня границі]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] | [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]] |
| [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]] | наслідок | [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]], [[an.01.06 Some basic notions of logic#^thm-contrapositive\|Теорема 11]] | [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] | [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.04.06 Image (push-forward) of a measure#^thm-55\|Теорема 55 і наслідок]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] | [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.07 Compact spaces. Elementary properties#^thm-unique-cluster\|Теорема 27]], [[an.02.07 Compact spaces. Elementary properties#^def-limsup\|Верхня й нижня границі]], [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]], [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]], [[an.04.06 Image (push-forward) of a measure#^thm-55\|Теорема 55 і наслідок]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]], [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]] | теорема | [[an.02.04 Metric spaces and topological spaces#^def-regular\|Регулярний простір]], [[an.02.04 Metric spaces and topological spaces#^prop-closed-nbhds-intersection\|Перетин замкнених околів точки — сама точка]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-form\|Теорема 20]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]] | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.04 Metric spaces and topological spaces#^thm-finite-dim\|Теорема 13]] | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.08 Continuous functions on compact spaces#^thm-dalembert\|Теорема 30]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]], [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]], [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]] |
| [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]] | озн. | [[an.02.07 Compact spaces. Elementary properties#^thm-compact-regular\|Теорема 22₂]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] | [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-locally-uniform-compact\|Локально рівномірна = рівномірна на компактах]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]], [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]] |
| [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.07 Compact spaces. Elementary properties#^lem-lebesgue\|Лема 1]], [[an.02.07 Compact spaces. Elementary properties#^lem-eps-net\|Лема 2]], [[an.02.07 Compact spaces. Elementary properties#^thm-unique-cluster\|Теорема 27]], [[an.02.11 Complete metric spaces#^thm-cauchy-cluster\|Теорема 40]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.07 Compact spaces. Elementary properties#^thm-product-compact\|Теорема 26]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.07 Compact spaces. Elementary properties#^lem-lebesgue\|Лема 1]], [[an.02.07 Compact spaces. Elementary properties#^lem-eps-net\|Лема 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] | [[an.02.07 Compact spaces. Elementary properties#^thm-product-compact\|Теорема 26]], [[an.02.07 Compact spaces. Elementary properties#^thm-unique-cluster\|Теорема 27]], [[an.02.07 Compact spaces. Elementary properties#^def-limsup\|Верхня й нижня границі]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-regulated\|Теорема 3]], [[al.03.03 Fundamental theorem of algebra#^lem-subsequence\|Лема 4]] |
| [[an.02.07 Compact spaces. Elementary properties#^lem-lebesgue\|Лема 1]] | лема | [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] |
| [[an.02.07 Compact spaces. Elementary properties#^lem-eps-net\|Лема 2]] | лема | [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] |
| [[an.02.07 Compact spaces. Elementary properties#^thm-product-compact\|Теорема 26]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | — |
| [[an.02.07 Compact spaces. Elementary properties#^thm-unique-cluster\|Теорема 27]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]] | — |
| [[an.02.07 Compact spaces. Elementary properties#^def-limsup\|Верхня й нижня границі]] | озн. | [[an.02.07 Compact spaces. Elementary properties#^thm-extended-compact\|Теорема 19]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |

## [[an.02.08 Continuous functions on compact spaces\|an.02.08 Неперервні функції на компактах]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.03.11 Calculus of variations#^thm-omega-open\|Теорема 37]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]] |
| [[an.02.08 Continuous functions on compact spaces#^cor-homeo\|Неперервна бієкція компакта]] | наслідок | [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] | — |
| [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]] | теорема | [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]], [[an.02.07 Compact spaces. Elementary properties#^cor-nested\|Наслідки 1 і 2]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] | [[an.02.08 Continuous functions on compact spaces#^cor-bounded\|Наслідки 1 і 2]], [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]], [[an.02.08 Continuous functions on compact spaces#^thm-dalembert\|Теорема 30]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-extremum-test\|Теорема 24]], [[an.03.10 Constrained extrema#^prop-normals\|Нормалі з точки]], [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-dalembert\|Наслідок 5]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]] |
| [[an.02.08 Continuous functions on compact spaces#^cor-bounded\|Наслідки 1 і 2]] | наслідок | [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | — |
| [[an.02.08 Continuous functions on compact spaces#^prop-distance-lipschitz\|Відстань до множини 1-ліпшицева]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]] |
| [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]] | твердж. | [[an.02.08 Continuous functions on compact spaces#^prop-distance-lipschitz\|Відстань до множини 1-ліпшицева]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.06 Product topology#^thm-distance-continuous\|Теорема 17₂]] | [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]], [[an.03.10 Constrained extrema#^prop-normals\|Нормалі з точки]] |
| [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]] | твердж. | [[an.02.08 Continuous functions on compact spaces#^prop-distance-lipschitz\|Відстань до множини 1-ліпшицева]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]] | [[an.03.11 Calculus of variations#^thm-omega-open\|Теорема 37]], [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]] |
| [[an.02.08 Continuous functions on compact spaces#^thm-dalembert\|Теорема 30]] | теорема | [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]] | [[an.05.04 Linear equations with constant coefficients#^def-char\|Характеристичний многочлен рівняння]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-dalembert\|Наслідок 5]] |
| [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous\|Напівнеперервна функція]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]] | [[an.02.08 Continuous functions on compact spaces#^thm-usc-max\|Теорема 30₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]] |
| [[an.02.08 Continuous functions on compact spaces#^thm-usc-max\|Теорема 30₂]] | теорема | [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous\|Напівнеперервна функція]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | — |
| [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | озн. | [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.02.08 Continuous functions on compact spaces#^def-holder\|Умова Гельдера / Ліпшиця]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]], [[an.02.12 Fixed-point theorem#^def-contraction\|Стиск, нерухома точка]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.03.05 Mean value inequality#^cor-lipschitz\|Наслідок 2]], [[an.03.05 Mean value inequality#^cor-uniform\|Наслідок 3]] |
| [[an.02.08 Continuous functions on compact spaces#^def-holder\|Умова Гельдера / Ліпшиця]] | озн. | [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.02.12 Fixed-point theorem#^def-contraction\|Стиск, нерухома точка]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-findim-continuous\|Скінченновимірний випадок]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] |
| [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]] | теорема | [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.07 Compact spaces. Elementary properties#^thm-subsequence\|Теорема 24]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.08 Product of measures. Multiple integrals#^thm-74\|Теорема 74]], [[an.06.08 Applications of forms to algebraic topology#^thm-55\|Теорема 55]], [[al.06.05 Functions of a linear operator#^prop-2\|Пропозиція 2]] |

## [[an.02.09 Connected spaces\|an.02.09 Зв'язні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] | озн. | [[an.02.04 Metric spaces and topological spaces#^def-topological-space\|Топологічний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[an.02.04 Metric spaces and topological spaces#^def-induced\|Індукована топологія]] | [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]], [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.09 Connected spaces#^thm-ivp-converse\|Теорема 34]], [[an.02.09 Connected spaces#^thm-customs\|Теорема 36]], [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]], [[an.02.10 Supplement general topology of connected spaces#^thm-closure\|Теорема 36₃]], [[an.02.10 Supplement general topology of connected spaces#^def-linked\|Зв'язані точки]], [[an.02.10 Supplement general topology of connected spaces#^def-locally-connected\|Локально зв'язний простір]], [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]], [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]], [[an.06.05 Orientation of differentiable manifolds#^thm-21\|Теорема 21 і наслідки]] |
| [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.01.04 Order relations#^def-interval\|Інтервали й перерізи]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]], [[an.02.04 Metric spaces and topological spaces#^def-extended-line\|Топологія]] | [[an.02.09 Connected spaces#^cor-rationals\|не зв'язна]], [[an.02.09 Connected spaces#^cor-ivp\|Властивість проміжних значень]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.02.10 Supplement general topology of connected spaces#^thm-not-homeomorphic\|thm-not-homeomorphic]], [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]], [[an.05.02 Existence and uniqueness theorems#^cor-invariant\|Наслідок]] |
| [[an.02.09 Connected spaces#^cor-rationals\|не зв'язна]] | наслідок | [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] | — |
| [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.02.09 Connected spaces#^cor-ivp\|Властивість проміжних значень]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.02.09 Connected spaces#^thm-customs\|Теорема 36]], [[an.02.10 Supplement general topology of connected spaces#^thm-not-homeomorphic\|thm-not-homeomorphic]] |
| [[an.02.09 Connected spaces#^cor-ivp\|Властивість проміжних значень]] | наслідок | [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] | [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]], [[an.02.10 Supplement general topology of connected spaces#^prop-injective-monotone\|Неперервна ін'єкція монотонна]] |
| [[an.02.09 Connected spaces#^thm-ivp-converse\|Теорема 34]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | — |
| [[an.02.09 Connected spaces#^def-path\|Шлях]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.01.04 Order relations#^def-interval\|Інтервали й перерізи]] | [[an.02.09 Connected spaces#^def-path-connected\|Лінійно зв'язний простір]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]], [[an.03.09 Differentiable manifolds#^def-parametric-manifold\|Параметричний многовид]], [[an.06.08 Applications of forms to algebraic topology#^def-homotopy\|Гомотопія]] |
| [[an.02.09 Connected spaces#^def-path-connected\|Лінійно зв'язний простір]] | озн. | [[an.02.09 Connected spaces#^def-path\|Шлях]] | [[an.02.10 Supplement general topology of connected spaces#^def-locally-path-connected\|Локально лінійно зв'язний простір]] |
| [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]] | теорема | [[an.02.09 Connected spaces#^def-path\|Шлях]], [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] | [[an.02.10 Supplement general topology of connected spaces#^def-linked\|Зв'язані точки]], [[an.02.10 Supplement general topology of connected spaces#^def-locally-path-connected\|Локально лінійно зв'язний простір]], [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]], [[an.02.10 Supplement general topology of connected spaces#^thm-not-homeomorphic\|thm-not-homeomorphic]], [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]] |
| [[an.02.09 Connected spaces#^thm-customs\|Теорема 36]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] | — |

## [[an.02.10 Supplement general topology of connected spaces\|an.02.10 Доповнення: загальна топологія зв'язних просторів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] | [[an.02.10 Supplement general topology of connected spaces#^thm-linked-equivalence\|Теорема 36₄]], [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]], [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]] |
| [[an.02.10 Supplement general topology of connected spaces#^thm-closure\|Теорема 36₃]] | теорема | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]] |
| [[an.02.10 Supplement general topology of connected spaces#^def-linked\|Зв'язані точки]] | озн. | [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]] | [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]], [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]] |
| [[an.02.10 Supplement general topology of connected spaces#^thm-linked-equivalence\|Теорема 36₄]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]] | [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]], [[an.02.10 Supplement general topology of connected spaces#^thm-components-open\|Теорема 36₆]] |
| [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]] | озн. | [[an.02.10 Supplement general topology of connected spaces#^def-linked\|Зв'язані точки]], [[an.02.10 Supplement general topology of connected spaces#^thm-linked-equivalence\|Теорема 36₄]], [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] | [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-identity\|Наслідки 3–6]] |
| [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]] | теорема | [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]], [[an.02.10 Supplement general topology of connected spaces#^thm-closure\|Теорема 36₃]], [[an.02.10 Supplement general topology of connected spaces#^def-linked\|Зв'язані точки]] | [[an.02.10 Supplement general topology of connected spaces#^thm-components-open\|Теорема 36₆]], [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]] |
| [[an.02.10 Supplement general topology of connected spaces#^def-locally-connected\|Локально зв'язний простір]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] | [[an.02.10 Supplement general topology of connected spaces#^thm-components-open\|Теорема 36₆]], [[an.02.10 Supplement general topology of connected spaces#^def-locally-path-connected\|Локально лінійно зв'язний простір]] |
| [[an.02.10 Supplement general topology of connected spaces#^thm-components-open\|Теорема 36₆]] | теорема | [[an.02.10 Supplement general topology of connected spaces#^def-locally-connected\|Локально зв'язний простір]], [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]], [[an.02.10 Supplement general topology of connected spaces#^thm-linked-equivalence\|Теорема 36₄]] | — |
| [[an.02.10 Supplement general topology of connected spaces#^def-locally-path-connected\|Локально лінійно зв'язний простір]] | озн. | [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.02.09 Connected spaces#^def-path-connected\|Лінійно зв'язний простір]], [[an.02.10 Supplement general topology of connected spaces#^def-locally-connected\|Локально зв'язний простір]] | [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]] |
| [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]] | теорема | [[an.02.10 Supplement general topology of connected spaces#^def-locally-path-connected\|Локально лінійно зв'язний простір]], [[an.02.09 Connected spaces#^def-path\|Шлях]], [[an.02.10 Supplement general topology of connected spaces#^thm-component\|Теорема 36₅]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]] | [[an.02.10 Supplement general topology of connected spaces#^prop-polygonal\|Зв'язна відкрита множина нормованого простору]] |
| [[an.02.10 Supplement general topology of connected spaces#^prop-polygonal\|Зв'язна відкрита множина нормованого простору]] | твердж. | [[an.02.10 Supplement general topology of connected spaces#^thm-locally-path\|Теорема 36₇]], [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]] | — |
| [[an.02.10 Supplement general topology of connected spaces#^thm-not-homeomorphic\|thm-not-homeomorphic]] | теорема | [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]], [[an.02.09 Connected spaces#^thm-image-connected\|Теорема 33]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]] | — |
| [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]] | теорема | [[an.02.09 Connected spaces#^cor-ivp\|Властивість проміжних значень]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.02.05 Sequences. Limits. Convergence#^def-real-limits\|Границі функцій дійсної змінної]] | [[an.02.10 Supplement general topology of connected spaces#^thm-ext-metrizable\|Теорема 38]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]] |
| [[an.02.10 Supplement general topology of connected spaces#^prop-injective-monotone\|Неперервна ін'єкція монотонна]] | твердж. | [[an.02.09 Connected spaces#^cor-ivp\|Властивість проміжних значень]] | — |
| [[an.02.10 Supplement general topology of connected spaces#^thm-ext-metrizable\|Теорема 38]] | теорема | [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]], [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]] | — |

## [[an.02.11 Complete metric spaces\|an.02.11 Повні метричні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.11 Complete metric spaces#^thm-cauchy-bounded\|Теорема 39]], [[an.02.11 Complete metric spaces#^thm-cauchy-cluster\|Теорема 40]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.16 Infinite products of numbers and functions#^prop-cauchy-product\|Критерій Коші]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]] |
| [[an.02.11 Complete metric spaces#^thm-cauchy-bounded\|Теорема 39]] | теорема | [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]] | [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]], [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]] |
| [[an.02.11 Complete metric spaces#^thm-cauchy-cluster\|Теорема 40]] | теорема | [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.07 Compact spaces. Elementary properties#^def-cluster\|Точка згущення послідовності]] | [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]] |
| [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]] | озн. | [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]] | [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]], [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]], [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange\|Теорема 66]], [[an.02.16 Infinite products of numbers and functions#^prop-cauchy-product\|Критерій Коші]], [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]] |
| [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]] | теорема | [[an.02.11 Complete metric spaces#^thm-cauchy-bounded\|Теорема 39]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[an.02.11 Complete metric spaces#^thm-cauchy-cluster\|Теорема 40]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]] | [[an.02.11 Complete metric spaces#^cor-dense-incomplete\|Наслідки теореми 42]], [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]], [[an.03.08 Implicit function theorem#^thm-surjective\|Теорема 30]] |
| [[an.02.11 Complete metric spaces#^thm-complete-closed\|Теорема 42]] | теорема | [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]] | [[an.02.11 Complete metric spaces#^cor-dense-incomplete\|Наслідки теореми 42]], [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]] |
| [[an.02.11 Complete metric spaces#^cor-dense-incomplete\|Наслідки теореми 42]] | наслідок | [[an.02.11 Complete metric spaces#^thm-complete-closed\|Теорема 42]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]] | [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]] |
| [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]] | теорема | [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-L-closed\|замкнений у]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] |
| [[an.02.11 Complete metric spaces#^thm-product-complete\|Теорема 44]] | теорема | [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | — |
| [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]] | теорема | [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]], [[an.02.05 Sequences. Limits. Convergence#^thm-closure-sequences\|Теорема 15]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.06 Product topology#^thm-distance-continuous\|Теорема 17₂]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]] |
| [[an.02.11 Complete metric spaces#^thm-riesz\|Теорема 45₂]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.11 Complete metric spaces#^cor-dense-incomplete\|Наслідки теореми 42]], [[an.02.07 Compact spaces. Elementary properties#^prop-compact-bounded\|Компакт обмежений]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | — |

## [[an.02.12 Fixed-point theorem\|an.02.12 Теорема про нерухому точку]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.12 Fixed-point theorem#^def-contraction\|Стиск, нерухома точка]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.08 Continuous functions on compact spaces#^def-holder\|Умова Гельдера / Ліпшиця]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]] |
| [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]] | теорема | [[an.02.12 Fixed-point theorem#^def-contraction\|Стиск, нерухома точка]], [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]], [[an.02.05 Sequences. Limits. Convergence#^thm-limit-unique\|Теорема 14]] | [[an.02.12 Fixed-point theorem#^thm-iterate\|Зауваження 2°]], [[an.02.12 Fixed-point theorem#^thm-parameter\|Теорема 46₂]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]] |
| [[an.02.12 Fixed-point theorem#^thm-iterate\|Зауваження 2°]] | теорема | [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]] | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] |
| [[an.02.12 Fixed-point theorem#^thm-parameter\|Теорема 46₂]] | теорема | [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.05.02 Existence and uniqueness theorems#^thm-5\|Теорема 5]] |

## [[an.02.13 Normed vector spaces and Banach spaces\|an.02.13 Нормовані векторні простори і банахові простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.13 Normed vector spaces and Banach spaces#^prop-findim-continuous\|Скінченновимірний випадок]] | твердж. | [[an.02.04 Metric spaces and topological spaces#^thm-finite-dim\|Теорема 13]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]], [[an.02.08 Continuous functions on compact spaces#^def-holder\|Умова Гельдера / Ліпшиця]] | — |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | теорема | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.08 Continuous functions on compact spaces#^def-holder\|Умова Гельдера / Ліпшиця]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-L-closed\|замкнений у]], [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]], [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]], [[an.04.02 Radon measures on a locally compact space#^def-radon-compact\|Міра Радона на компакті]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^prop-kernel-closed\|Ядро замкнене, образ — не обов'язково]] | твердж. | [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] | — |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.04.01 Riemann integral on the line#^thm-linear-map\|Теорема 6]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45\|Теорема 45]], [[al.06.05 Functions of a linear operator#^def-norm\|Означення 1–2]], [[al.06.05 Functions of a linear operator#^prop-5\|Означення 4 і пропозиція 5]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-space\|Теорема 53]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]], [[an.03.03 Derivative of a map between affine spaces#^def-c1\|Диференційовна, неперервно диференційовна]], [[an.05.03 Linear differential equations#^def-linear-ode\|Лінійне рівняння]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.02.11 Complete metric spaces#^thm-extension\|Теорема 45]], [[an.02.06 Product topology#^thm-normed-tvs\|Нормований простір — топологічний векторний]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] | [[an.02.13 Normed vector spaces and Banach spaces#^cor-identify\|Наслідок]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^cor-identify\|Наслідок]] | наслідок | [[an.02.13 Normed vector spaces and Banach spaces#^thm-extension-linear\|Теорема 49]] | — |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]] | озн. | [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]] | [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]], [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]], [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-space\|Теорема 53]], [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]], [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-L-closed\|замкнений у]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms\|Норми на добутку]] | твердж. | [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms\|Норми на добутку]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear\|Білінійне відображення]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear\|Білінійне відображення]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]], [[an.02.13 Normed vector spaces and Banach spaces#^def-multilinear\|Багатолінійне відображення]], [[an.03.01 Affine spaces#^def-euclidean\|Евклідів скалярний добуток]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear\|Білінійне відображення]], [[an.02.06 Product topology#^def-product-topology\|Топологія добутку]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.04.01 Riemann integral on the line#^thm-bilinear\|Теорема 7]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]], [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]], [[an.02.14 Series in normed spaces#^thm-abel\|Теорема 63]], [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.04.01 Riemann integral on the line#^thm-bilinear\|Теорема 7]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-space\|Теорема 53]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-multilinear\|Багатолінійне відображення]], [[an.04.11 Functions defined by series or integrals#^cor-111\|Наслідки 1–2]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | [[an.02.13 Normed vector spaces and Banach spaces#^thm-multilinear-currying\|Теорема 54₂]], [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]], [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.03.03 Derivative of a map between affine spaces#^thm-c1\|Теорема 10]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.03.04 Chain rule#^prop-power\|Степінь в алгебрі операторів]], [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]] |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-multilinear\|Багатолінійне відображення]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear\|Білінійне відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-space\|Теорема 53]] | — |
| [[an.02.13 Normed vector spaces and Banach spaces#^thm-multilinear-currying\|Теорема 54₂]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]] | — |
| [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | [[an.02.14 Series in normed spaces#^cor-open-units\|Зауваження 1, 2]], [[an.07.03 Consequences of Cauchy's second integral formula#^def-spectrum\|Спектр]] |

## [[an.02.14 Series in normed spaces\|an.02.14 Ряди в нормованих просторах]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]] | теорема | [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] | [[an.02.14 Series in normed spaces#^thm-rearrangement\|Теорема 57]], [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]], [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.02.14 Series in normed spaces#^thm-abel\|Теорема 63]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-m-test\|Ознака Вейєрштрасса]], [[an.04.02 Radon measures on a locally compact space#^thm-atomic\|Атомарна міра і її норма]], [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]], [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]], [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]] |
| [[an.02.14 Series in normed spaces#^thm-completeness-series\|Теорема 56]] | теорема | — | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-47\|Теорема 47]] |
| [[an.02.14 Series in normed spaces#^thm-rearrangement\|Теорема 57]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]] | [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]], [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]] |
| [[an.02.14 Series in normed spaces#^def-unconditional\|Безумовна збіжність]] | озн. | — | [[an.02.14 Series in normed spaces#^thm-net\|Теорема 58]] |
| [[an.02.14 Series in normed spaces#^thm-net\|Теорема 58]] | теорема | [[an.02.14 Series in normed spaces#^def-unconditional\|Безумовна збіжність]] | [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]] |
| [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.14 Series in normed spaces#^thm-rearrangement\|Теорема 57]], [[an.02.14 Series in normed spaces#^thm-net\|Теорема 58]] | [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]], [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]] |
| [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.02.05 Sequences. Limits. Convergence#^thm-sequential-continuity\|Теорема 16]] | [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]], [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.04.02 Radon measures on a locally compact space#^thm-atomic\|Атомарна міра і її норма]] |
| [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]] | [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]], [[an.02.16 Infinite products of numbers and functions#^thm-euler-divergence\|Теорема 72]], [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] |
| [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | [[an.02.14 Series in normed spaces#^cor-open-units\|Зауваження 1, 2]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] |
| [[an.02.14 Series in normed spaces#^cor-open-units\|Зауваження 1, 2]] | наслідок | [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]] | [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] |
| [[an.02.14 Series in normed spaces#^thm-abel\|Теорема 63]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-abel-power\|Теорема 67]] |

## [[an.02.15 Common function spaces. Pointwise and uniform convergence\|an.02.15 Найуживаніші функціональні простори. Поточкова і рівномірна збіжність]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-sup-metric\|Sup-метрика]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]] | теорема | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-sup-metric\|Sup-метрика]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-L-closed\|замкнений у]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-m-test\|Ознака Вейєрштрасса]], [[an.03.03 Derivative of a map between affine spaces#^def-c1-space\|Простори]], [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-pointwise\|Поточкова збіжність]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]], [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]] | озн. | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-pointwise\|Поточкова збіжність]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-sup-metric\|Sup-метрика]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform\|Локально рівномірна збіжність]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.04.07 Narrow convergence of Radon measures#^thm-66\|Теорема 66]], [[an.04.11 Functions defined by series or integrals#^def-uniform-improper\|Рівномірна збіжність невласного інтеграла]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform\|Локально рівномірна збіжність]] | озн. | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.02.16 Infinite products of numbers and functions#^prop-locally-uniform-product\|Локально рівномірна збіжність добутку]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-locally-uniform-compact\|Локально рівномірна = рівномірна на компактах]] | твердж. | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]] | — |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^prop-L-closed\|замкнений у]] | твердж. | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | — |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]] | теорема | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform\|Локально рівномірна збіжність]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange\|Теорема 66]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-m-test\|Ознака Вейєрштрасса]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-abel-power\|Теорема 67]], [[an.02.16 Infinite products of numbers and functions#^prop-locally-uniform-product\|Локально рівномірна збіжність добутку]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]] | наслідок | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]] | [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]], [[an.04.07 Narrow convergence of Radon measures#^thm-69\|Теорема 69]], [[an.04.11 Functions defined by series or integrals#^cor-111\|Наслідки 1–2]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-15\|Наслідки 2–5]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange\|Теорема 66]] | теорема | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]] | [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]] |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-m-test\|Ознака Вейєрштрасса]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]] | — |
| [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-abel-power\|Теорема 67]] | теорема | [[an.02.14 Series in normed spaces#^thm-abel\|Теорема 63]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]] | — |

## [[an.02.16 Infinite products of numbers and functions\|an.02.16 Нескінченні добутки чисел і функцій]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.16 Infinite products of numbers and functions#^def-product\|Збіжний добуток]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[an.02.16 Infinite products of numbers and functions#^thm-general-term\|Теорема 68]], [[an.02.16 Infinite products of numbers and functions#^cor-zeta-nonzero\|Наслідок]], [[an.04.11 Functions defined by series or integrals#^thm-112\|Теорема 112]] |
| [[an.02.16 Infinite products of numbers and functions#^thm-general-term\|Теорема 68]] | теорема | [[an.02.16 Infinite products of numbers and functions#^def-product\|Збіжний добуток]] | [[an.02.16 Infinite products of numbers and functions#^thm-log-series\|Теорема 69]], [[an.02.16 Infinite products of numbers and functions#^thm-absolute-product\|Теорема 70]] |
| [[an.02.16 Infinite products of numbers and functions#^prop-cauchy-product\|Критерій Коші]] | твердж. | [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]] | [[an.02.16 Infinite products of numbers and functions#^thm-log-series\|Теорема 69]] |
| [[an.02.16 Infinite products of numbers and functions#^thm-log-series\|Теорема 69]] | теорема | [[an.02.16 Infinite products of numbers and functions#^prop-cauchy-product\|Критерій Коші]], [[an.02.16 Infinite products of numbers and functions#^thm-general-term\|Теорема 68]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.02.16 Infinite products of numbers and functions#^thm-absolute-product\|Теорема 70]] |
| [[an.02.16 Infinite products of numbers and functions#^thm-absolute-product\|Теорема 70]] | теорема | [[an.02.16 Infinite products of numbers and functions#^thm-log-series\|Теорема 69]], [[an.02.16 Infinite products of numbers and functions#^thm-general-term\|Теорема 68]] | [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]], [[an.02.16 Infinite products of numbers and functions#^cor-primes\|Наслідок]] |
| [[an.02.16 Infinite products of numbers and functions#^prop-locally-uniform-product\|Локально рівномірна збіжність добутку]] | твердж. | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform\|Локально рівномірна збіжність]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]] | [[an.04.11 Functions defined by series or integrals#^thm-112\|Теорема 112]] |
| [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]] | теорема | [[an.02.16 Infinite products of numbers and functions#^thm-absolute-product\|Теорема 70]], [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]], [[an.02.14 Series in normed spaces#^thm-blocks\|Теорема 59]] | [[an.02.16 Infinite products of numbers and functions#^cor-zeta-nonzero\|Наслідок]], [[an.02.16 Infinite products of numbers and functions#^thm-euler-divergence\|Теорема 72]] |
| [[an.02.16 Infinite products of numbers and functions#^cor-zeta-nonzero\|Наслідок]] | наслідок | [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]], [[an.02.16 Infinite products of numbers and functions#^def-product\|Збіжний добуток]] | — |
| [[an.02.16 Infinite products of numbers and functions#^thm-euler-divergence\|Теорема 72]] | теорема | [[an.02.16 Infinite products of numbers and functions#^thm-euler\|Теорема 71]], [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]] | [[an.02.16 Infinite products of numbers and functions#^cor-primes\|Наслідок]] |
| [[an.02.16 Infinite products of numbers and functions#^cor-primes\|Наслідок]] | наслідок | [[an.02.16 Infinite products of numbers and functions#^thm-euler-divergence\|Теорема 72]], [[an.02.16 Infinite products of numbers and functions#^thm-absolute-product\|Теорема 70]] | — |

## [[an.03.01 Affine spaces\|an.03.01 Афінні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[an.03.01 Affine spaces#^def-affine-subspace\|Афінний многовид]], [[an.03.01 Affine spaces#^def-affine-map\|Афінне відображення]], [[an.03.01 Affine spaces#^def-convex\|Опукла множина]], [[an.03.01 Affine spaces#^def-barycenter\|Барицентр]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-first-kind\|Розрив першого роду, коливання, стрибок]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]], [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[al.07.01 Affine spaces#^def-1\|Означення 1]] |
| [[an.03.01 Affine spaces#^def-affine-subspace\|Афінний многовид]] | озн. | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]], [[al.07.01 Affine spaces#^def-2\|Означення 2]] |
| [[an.03.01 Affine spaces#^def-affine-map\|Афінне відображення]] | озн. | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]], [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]], [[al.04.02 Groups in geometry and physics#^def-affine-group\|Повна афінна група]] |
| [[an.03.01 Affine spaces#^thm-affine-normed\|Теорема 1]] | теорема | [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.03.01 Affine spaces#^def-affine-subspace\|Афінний многовид]], [[an.02.11 Complete metric spaces#^thm-complete-closed\|Теорема 42]] | — |
| [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]] | теорема | [[an.03.01 Affine spaces#^def-affine-map\|Афінне відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-closed\|Теорема 8]] | [[an.03.01 Affine spaces#^thm-onb\|Теорема 2₅]] |
| [[an.03.01 Affine spaces#^def-convex\|Опукла множина]] | озн. | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | [[an.03.01 Affine spaces#^prop-convex-barycenter\|Опуклість через барицентри]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-convex-function\|Опукла функція]], [[an.03.05 Mean value inequality#^cor-lipschitz\|Наслідок 2]] |
| [[an.03.01 Affine spaces#^def-barycenter\|Барицентр]] | озн. | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | [[an.03.01 Affine spaces#^prop-convex-barycenter\|Опуклість через барицентри]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]], [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] |
| [[an.03.01 Affine spaces#^prop-convex-barycenter\|Опуклість через барицентри]] | твердж. | [[an.03.01 Affine spaces#^def-convex\|Опукла множина]], [[an.03.01 Affine spaces#^def-barycenter\|Барицентр]] | — |
| [[an.03.01 Affine spaces#^def-euclidean\|Евклідів скалярний добуток]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear\|Білінійне відображення]] | [[an.03.01 Affine spaces#^thm-cauchy-schwarz\|Теорема 2₂]], [[an.03.01 Affine spaces#^def-hermitian\|Напівлінійність, півторалінійність, ермітів добуток]] |
| [[an.03.01 Affine spaces#^thm-cauchy-schwarz\|Теорема 2₂]] | теорема | [[an.03.01 Affine spaces#^def-euclidean\|Евклідів скалярний добуток]], [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]] | [[an.03.01 Affine spaces#^thm-hermitian-cs\|Теорема 2₃]] |
| [[an.03.01 Affine spaces#^def-hermitian\|Напівлінійність, півторалінійність, ермітів добуток]] | озн. | [[an.03.01 Affine spaces#^def-euclidean\|Евклідів скалярний добуток]] | [[an.03.01 Affine spaces#^thm-hermitian-cs\|Теорема 2₃]], [[an.03.01 Affine spaces#^thm-riesz\|Теорема 2₄]], [[an.03.01 Affine spaces#^def-pseudo\|Узагальнений евклідів простір]] |
| [[an.03.01 Affine spaces#^thm-hermitian-cs\|Теорема 2₃]] | теорема | [[an.03.01 Affine spaces#^thm-cauchy-schwarz\|Теорема 2₂]], [[an.03.01 Affine spaces#^def-hermitian\|Напівлінійність, півторалінійність, ермітів добуток]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46\|Наслідки 1–2]] |
| [[an.03.01 Affine spaces#^thm-riesz\|Теорема 2₄]] | теорема | [[an.03.01 Affine spaces#^def-hermitian\|Напівлінійність, півторалінійність, ермітів добуток]] | [[an.03.01 Affine spaces#^thm-onb\|Теорема 2₅]], [[an.03.03 Derivative of a map between affine spaces#^def-gradient\|Градієнт]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]] |
| [[an.03.01 Affine spaces#^thm-onb\|Теорема 2₅]] | теорема | [[an.03.01 Affine spaces#^thm-riesz\|Теорема 2₄]], [[an.03.01 Affine spaces#^thm-hyperplane\|Теорема 2]] | — |
| [[an.03.01 Affine spaces#^def-pseudo\|Узагальнений евклідів простір]] | озн. | [[an.03.01 Affine spaces#^def-hermitian\|Напівлінійність, півторалінійність, ермітів добуток]] | [[an.03.01 Affine spaces#^thm-inertia\|Теорема 2₆]], [[al.04.02 Groups in geometry and physics#^def-poincare\|Група Пуанкаре]] |
| [[an.03.01 Affine spaces#^thm-inertia\|Теорема 2₆]] | теорема | [[an.03.01 Affine spaces#^def-pseudo\|Узагальнений евклідів простір]] | — |

## [[an.03.02 Real functions of a real variable. One-sided continuity\|an.03.02 Дійсні функції дійсної змінної. Однобічна неперервність]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-one-sided\|Неперервність справа й зліва]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-first-kind\|Розрив першого роду, коливання, стрибок]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative\|Похідна, однобічні похідні]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-first-kind\|Розрив першого роду, коливання, стрибок]] | озн. | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-one-sided\|Неперервність справа й зліва]], [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-regulated\|Теорема 3]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-regulated\|Теорема 3]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-first-kind\|Розрив першого роду, коливання, стрибок]], [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-convex\|Теорема 7₂]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]] | озн. | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-regulated\|Теорема 3]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-piecewise\|Кусково]], [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]], [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]], [[an.04.09 Radon measures on the real line#^thm-84\|Теорема 84]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative\|Похідна, однобічні похідні]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-one-sided\|Неперервність справа й зліва]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-piecewise\|Кусково]] | озн. | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]] | — |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]] | теорема | [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative\|Похідна, однобічні похідні]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value\|Теорема 5]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-taylor\|Теорема 6]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-convex\|Теорема 7₂]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat\|Теорема 23]], [[al.03.04 Roots of polynomials with real coefficients#^lem-rolle\|Лема 2]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value\|Теорема 5]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-monotone\|Теорема 7]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-darboux\|Властивість Дарбу]], [[an.03.05 Mean value inequality#^thm-mvt-real\|Теорема 13A]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-taylor\|Теорема 6]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange\|Теорема 20A]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-monotone\|Теорема 7]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value\|Теорема 5]] | — |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-darboux\|Властивість Дарбу]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value\|Теорема 5]] | — |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^def-convex-function\|Опукла функція]] | озн. | [[an.03.01 Affine spaces#^def-convex\|Опукла множина]] | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-convex\|Теорема 7₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]] |
| [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-convex\|Теорема 7₂]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-convex-function\|Опукла функція]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-regulated\|Теорема 3]], [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]] | — |

## [[an.03.03 Derivative of a map between affine spaces\|an.03.03 Похідна відображення афінних просторів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]] | озн. | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-derivative\|Похідна, однобічні похідні]], [[an.03.01 Affine spaces#^def-affine\|Афінний простір]], [[an.02.05 Sequences. Limits. Convergence#^def-limit-along\|Границя вздовж множини]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]], [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.05.02 Existence and uniqueness theorems#^thm-3\|Теорема 3]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.03.03 Derivative of a map between affine spaces#^def-jacobian\|Частинні похідні, матриця Якобі, якобіан]], [[an.03.03 Derivative of a map between affine spaces#^thm-total\|Теорема 8]], [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-jacobian\|Частинні похідні, матриця Якобі, якобіан]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]] | [[an.03.04 Chain rule#^cor-jacobian\|Наслідок 2]], [[an.03.09 Differentiable manifolds#^def-param\|Параметричне представлення]], [[an.06.02 Orientation of a finite-dimensional real vector space#^rem-jacobian\|Зауваження]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | [[an.03.03 Derivative of a map between affine spaces#^thm-total\|Теорема 8]], [[an.03.03 Derivative of a map between affine spaces#^def-differential\|Диференціал]], [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]], [[an.03.03 Derivative of a map between affine spaces#^def-gradient\|Градієнт]], [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]], [[an.03.03 Derivative of a map between affine spaces#^thm-linearity\|Теорема 8₃]], [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.03.03 Derivative of a map between affine spaces#^def-c1\|Диференційовна, неперервно диференційовна]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.05 Mean value inequality#^lemma-curve\|Лема]], [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]], [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]], [[an.03.09 Differentiable manifolds#^cor-tangent\|Наслідки теореми 33₄]], [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]], [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]], [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]], [[an.07.01 Real vs complex differentiability#^def-wirtinger\|Похідні за і]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^def-holomorphic\|-голоморфна функція]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-total\|Теорема 8]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]] | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-differential\|Диференціал]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | — |
| [[an.03.03 Derivative of a map between affine spaces#^def-contingent\|Дотичний вектор, контингенція]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-real-limits\|Границі функцій дійсної змінної]] | [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-contingent\|Дотичний вектор, контингенція]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-gradient\|Градієнт]] | озн. | [[an.03.01 Affine spaces#^thm-riesz\|Теорема 2₄]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]] | теорема | [[an.03.01 Affine spaces#^def-affine-map\|Афінне відображення]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]], [[an.03.11 Calculus of variations#^thm-evaluation\|Теорема 44]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-linearity\|Теорема 8₃]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]] | теорема | [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]], [[an.02.13 Normed vector spaces and Banach spaces#^prop-product-norms\|Норми на добутку]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]] | [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.03.05 Mean value inequality#^cor-c1-coordinates\|Наслідки 1–2 теореми 15]], [[an.03.06 Higher-order derivatives#^thm-cm-partials\|Теорема 17]], [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]], [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]] | [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]], [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] |
| [[an.03.03 Derivative of a map between affine spaces#^def-c1\|Диференційовна, неперервно диференційовна]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]] | [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-c1\|Теорема 10]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.02.06 Product topology#^thm-product-convergence\|Теорема 17]] | — |
| [[an.03.03 Derivative of a map between affine spaces#^def-c1-space\|Простори]] | озн. | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]] | [[an.03.03 Derivative of a map between affine spaces#^thm-diff-continuous\|Теорема 10₂]], [[an.03.11 Calculus of variations#^def-functional\|Функціонал]] |
| [[an.03.03 Derivative of a map between affine spaces#^thm-diff-continuous\|Теорема 10₂]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-c1-space\|Простори]] | [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] |

## [[an.03.04 Chain rule\|an.03.04 Теорема про складену функцію]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.03.03 Derivative of a map between affine spaces#^thm-total\|Теорема 8]] | [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]], [[an.03.04 Chain rule#^cor-jacobian\|Наслідок 2]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.03.04 Chain rule#^thm-radial-laplacian\|Лапласіан радіальної функції в]], [[an.03.05 Mean value inequality#^thm-mvt-real\|Теорема 13A]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange\|Теорема 20A]], [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]], [[an.03.08 Implicit function theorem#^cor-inverse-family\|Наслідок теореми 27]], [[an.03.09 Differentiable manifolds#^cor-coordinates\|Наслідки 1, 2 теореми 32]], [[an.03.09 Differentiable manifolds#^cor-tangent\|Наслідки теореми 33₄]], [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]], [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]], [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]], [[an.04.11 Functions defined by series or integrals#^thm-leibniz\|Формула Лейбніца]], [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.06.05 Orientation of differentiable manifolds#^thm-29\|Теорема 29]] |
| [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]] | [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]], [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]] |
| [[an.03.04 Chain rule#^cor-jacobian\|Наслідок 2]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.03 Derivative of a map between affine spaces#^def-jacobian\|Частинні похідні, матриця Якобі, якобіан]] | [[an.03.04 Chain rule#^cor-jacobian-det\|Наслідок 3]], [[an.03.04 Chain rule#^thm-polar-laplacian\|Лапласіан у полярних координатах]] |
| [[an.03.04 Chain rule#^cor-jacobian-det\|Наслідок 3]] | теорема | [[an.03.04 Chain rule#^cor-jacobian\|Наслідок 2]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-106\|Теорема 106]] |
| [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]] | [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.09 Differentiable manifolds#^cor-coordinates\|Наслідки 1, 2 теореми 32]], [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]], [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]] |
| [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]], [[an.03.03 Derivative of a map between affine spaces#^def-c1\|Диференційовна, неперервно диференційовна]], [[an.02.06 Product topology#^prop-maps-into-product\|Відображення в добуток]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]], [[an.03.11 Calculus of variations#^thm-superposition\|Теорема 42]] |
| [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]] | [[an.03.04 Chain rule#^prop-power\|Степінь в алгебрі операторів]], [[an.03.04 Chain rule#^thm-radial-laplacian\|Лапласіан радіальної функції в]], [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]], [[an.03.11 Calculus of variations#^thm-superposition\|Теорема 42]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]], [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]] |
| [[an.03.04 Chain rule#^prop-power\|Степінь в алгебрі операторів]] | теорема | [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | — |
| [[an.03.04 Chain rule#^thm-polar-laplacian\|Лапласіан у полярних координатах]] | теорема | [[an.03.04 Chain rule#^cor-jacobian\|Наслідок 2]] | — |
| [[an.03.04 Chain rule#^thm-radial-laplacian\|Лапласіан радіальної функції в]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]] | — |

## [[an.03.05 Mean value inequality\|an.03.05 Формула скінченних приростів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.05 Mean value inequality#^thm-mvt-real\|Теорема 13A]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-mean-value\|Теорема 5]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | — |
| [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]] | теорема | [[an.03.05 Mean value inequality#^lemma-curve\|Лема]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.03.05 Mean value inequality#^cor-lipschitz\|Наслідок 2]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]], [[an.03.11 Calculus of variations#^thm-evaluation\|Теорема 44]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]], [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]] |
| [[an.03.05 Mean value inequality#^lemma-curve\|Лема]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]] |
| [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]] | [[an.03.05 Mean value inequality#^cor-uniform\|Наслідок 3]], [[an.03.05 Mean value inequality#^thm-limit-derivative\|Теорема 14]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]], [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.07.01 Real vs complex differentiability#^cor-constant\|Наслідки 4 і 5]] |
| [[an.03.05 Mean value inequality#^cor-lipschitz\|Наслідок 2]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.01 Affine spaces#^def-convex\|Опукла множина]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.04.09 Radon measures on the real line#^cor-90-1\|Наслідок 1 теореми 90]] |
| [[an.03.05 Mean value inequality#^cor-uniform\|Наслідок 3]] | теорема | [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.02.08 Continuous functions on compact spaces#^def-uniform-continuity\|Рівномірна неперервність]] | — |
| [[an.03.05 Mean value inequality#^thm-limit-derivative\|Теорема 14]] | теорема | [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]] | [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]], [[an.05.02 Existence and uniqueness theorems#^cor-maximal\|Наслідок. Максимальний інтервал]] |
| [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-product-linear\|Теорема 51]] | [[an.03.05 Mean value inequality#^cor-c1-coordinates\|Наслідки 1–2 теореми 15]], [[an.03.06 Higher-order derivatives#^thm-cm-partials\|Теорема 17]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.09 Differentiable manifolds#^prop-rank-lsc\|Напівнеперервність рангу]], [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.03.11 Calculus of variations#^thm-variable-ends\|Теорема 43 і наслідок 1]], [[an.03.11 Calculus of variations#^thm-evaluation\|Теорема 44]], [[an.04.11 Functions defined by series or integrals#^thm-leibniz\|Формула Лейбніца]], [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]] |
| [[an.03.05 Mean value inequality#^cor-c1-coordinates\|Наслідки 1–2 теореми 15]] | теорема | [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]] | — |

## [[an.03.06 Higher-order derivatives\|an.03.06 Похідні вищих порядків]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^thm-currying\|Ізоморфізм]], [[an.03.03 Derivative of a map between affine spaces#^def-directional\|Похідна вздовж вектора]], [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]] | [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange\|Теорема 20A]], [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]] |
| [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]] | теорема | [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]], [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]], [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]], [[an.07.01 Real vs complex differentiability#^thm-3\|Теорема 3]] |
| [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | теорема | [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]] | [[an.03.06 Higher-order derivatives#^def-multiindex\|Мультиіндекси]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]], [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization\|Лема]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-multi\|Теорема 21₄]] |
| [[an.03.06 Higher-order derivatives#^def-multiindex\|Мультиіндекси]] | озн. | [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-multi\|Теорема 21₄]] |
| [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-c1\|Диференційовна, неперервно диференційовна]], [[an.03.03 Derivative of a map between affine spaces#^thm-diff-continuous\|Теорема 10₂]] | [[an.03.06 Higher-order derivatives#^thm-diff-contraction\|Теорема 17₂]], [[an.03.08 Implicit function theorem#^def-diffeo\|Дифеоморфізм]], [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]], [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]], [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy-normed\|Наслідок 5₂]] |
| [[an.03.06 Higher-order derivatives#^thm-cm-partials\|Теорема 17]] | теорема | [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.02.04 Metric spaces and topological spaces#^thm-norm-equivalence\|Теорема 12]] | — |
| [[an.03.06 Higher-order derivatives#^thm-diff-contraction\|Теорема 17₂]] | теорема | [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | — |
| [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.03.06 Higher-order derivatives#^def-multiindex\|Мультиіндекси]] | [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]] |
| [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | теорема | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-faa-di-bruno\|Теорема 21₃]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]], [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]], [[an.03.09 Differentiable manifolds#^thm-ck-local\|Теорема 33₃]], [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]], [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]], [[an.05.02 Existence and uniqueness theorems#^thm-8\|Теорема 8]], [[an.06.03 Differential forms on an affine space#^thm-14-2\|Теорема]] |

## [[an.03.07 Taylor's formula. Maxima and minima\|an.03.07 Формула Тейлора. Максимум і мінімум]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange\|Теорема 20A]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-taylor\|Теорема 6]], [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.05 Mean value inequality#^lemma-curve\|Лема]], [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]], [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-unique\|Теорема 21₂]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-extremum-test\|Теорема 24]], [[an.03.08 Implicit function theorem#^thm-branches\|Гілки в подвійній точці]], [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-unique\|Теорема 21₂]] | теорема | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]], [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization\|Лема]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-faa-di-bruno\|Теорема 21₃]], [[an.07.03 Consequences of Cauchy's second integral formula#^def-analytic\|Аналітична функція]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization\|Лема]] | теорема | [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-unique\|Теорема 21₂]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-extremum-test\|Теорема 24]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-faa-di-bruno\|Теорема 21₃]] | теорема | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-unique\|Теорема 21₂]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | [[an.04.11 Functions defined by series or integrals#^cor-119\|Наслідки 1–2]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-multi\|Теорема 21₄]] | теорема | [[an.03.06 Higher-order derivatives#^def-multiindex\|Мультиіндекси]], [[an.03.06 Higher-order derivatives#^thm-schwarz-m\|Теорема 16₂]] | — |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]] | теорема | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]] | [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]], [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^def-extremum\|Відносний максимум, екстремум, стаціонарна точка]] | озн. | — | [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat\|Теорема 23]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat\|Теорема 23]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]], [[an.03.07 Taylor's formula. Maxima and minima#^def-extremum\|Відносний максимум, екстремум, стаціонарна точка]] | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] |
| [[an.03.07 Taylor's formula. Maxima and minima#^thm-extremum-test\|Теорема 24]] | теорема | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]], [[an.03.07 Taylor's formula. Maxima and minima#^lemma-polarization\|Лема]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]] | — |

## [[an.03.08 Implicit function theorem\|an.03.08 Теорема про неявну функцію]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.08 Implicit function theorem#^def-implicit\|Неявна функція]] | озн. | [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | — |
| [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]] | теорема | [[an.02.12 Fixed-point theorem#^thm-parameter\|Теорема 46₂]], [[an.02.12 Fixed-point theorem#^thm-banach\|Теорема 46]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]], [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.03.04 Chain rule#^cor-linear\|Наслідок 1]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]] |
| [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.03.03 Derivative of a map between affine spaces#^thm-partial-maps\|Теорема 9]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.03.08 Implicit function theorem#^def-differential-rule\|Правило диференціалів]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]] |
| [[an.03.08 Implicit function theorem#^def-differential-rule\|Правило диференціалів]] | озн. | [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]] | [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]] |
| [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]] | теорема | [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.02.14 Series in normed spaces#^cor-open-units\|Зауваження 1, 2]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]], [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]], [[an.03.08 Implicit function theorem#^def-differential-rule\|Правило диференціалів]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.03.08 Implicit function theorem#^cor-inverse-family\|Наслідок теореми 27]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.05.03 Linear differential equations#^thm-13\|Теорема 13]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] |
| [[an.03.08 Implicit function theorem#^cor-inverse-family\|Наслідок теореми 27]] | теорема | [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | — |
| [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]] | теорема | [[an.03.08 Implicit function theorem#^thm-existence\|Теорема 25]], [[an.03.08 Implicit function theorem#^thm-diff\|Теорема 26]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | [[an.03.08 Implicit function theorem#^thm-branches\|Гілки в подвійній точці]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]], [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]], [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]], [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]] |
| [[an.03.08 Implicit function theorem#^thm-branches\|Гілки в подвійній точці]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]] | — |
| [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-continuity-open\|Теорема 7]] | [[an.03.08 Implicit function theorem#^thm-open-maps\|Твердження A–D]], [[an.03.08 Implicit function theorem#^thm-surjective\|Теорема 30]], [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]], [[an.03.11 Calculus of variations#^thm-hamilton\|Теорема 45]], [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]], [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-8\|Теорема 8]] |
| [[an.03.08 Implicit function theorem#^def-open-map\|Відкрите відображення, локальний гомеоморфізм]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]] | — |
| [[an.03.08 Implicit function theorem#^thm-open-maps\|Твердження A–D]] | теорема | [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-homeomorphism\|Теорема 11]] | [[an.03.08 Implicit function theorem#^thm-surjective\|Теорема 30]] |
| [[an.03.08 Implicit function theorem#^thm-surjective\|Теорема 30]] | теорема | [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.02.11 Complete metric spaces#^thm-balls-compact-complete\|Теорема 41]], [[an.03.08 Implicit function theorem#^thm-open-maps\|Твердження A–D]] | [[an.03.09 Differentiable manifolds#^def-dependent\|Незалежні й залежні функції]] |
| [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.06 Higher-order derivatives#^thm-leibniz\|Теорема 18]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-evaluation\|Теорема 54]] | [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]], [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]] |
| [[an.03.08 Implicit function theorem#^def-diffeo\|Дифеоморфізм]] | озн. | [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | — |

## [[an.03.09 Differentiable manifolds\|an.03.09 Диференційовні многовиди]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]], [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]], [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]] |
| [[an.03.09 Differentiable manifolds#^def-param\|Параметричне представлення]] | озн. | [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]], [[an.03.03 Derivative of a map between affine spaces#^def-jacobian\|Частинні похідні, матриця Якобі, якобіан]] | [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.09 Differentiable manifolds#^def-chart\|Карта, атлас]] |
| [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]] | теорема | [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]], [[an.03.09 Differentiable manifolds#^def-param\|Параметричне представлення]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | [[an.03.09 Differentiable manifolds#^cor-coordinates\|Наслідки 1, 2 теореми 32]], [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]], [[an.03.09 Differentiable manifolds#^thm-left-inverse\|Теорема 33]] |
| [[an.03.09 Differentiable manifolds#^cor-coordinates\|Наслідки 1, 2 теореми 32]] | теорема | [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | — |
| [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]] | теорема | [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]] | [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]], [[an.04.02 Radon measures on a locally compact space#^cor-gluing\|Наслідки 4, 5]], [[an.06.05 Orientation of differentiable manifolds#^thm-27\|Теорема 27]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]] |
| [[an.03.09 Differentiable manifolds#^def-chart\|Карта, атлас]] | озн. | [[an.03.09 Differentiable manifolds#^def-param\|Параметричне представлення]] | [[an.03.11 Calculus of variations#^def-geodesic\|Геодезична]], [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]] |
| [[an.03.09 Differentiable manifolds#^thm-left-inverse\|Теорема 33]] | теорема | [[an.03.09 Differentiable manifolds#^thm-param\|Теорема 32]] | [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]], [[an.03.09 Differentiable manifolds#^cor-tangent\|Наслідки теореми 33₄]], [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]] |
| [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]] | теорема | [[an.03.09 Differentiable manifolds#^thm-left-inverse\|Теорема 33]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.04 Chain rule#^cor-inverse\|Наслідок 4]] | [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]], [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]] |
| [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]] | [[an.03.09 Differentiable manifolds#^cor-hypersurface\|Наслідок 1 теореми 33₂]] |
| [[an.03.09 Differentiable manifolds#^cor-hypersurface\|Наслідок 1 теореми 33₂]] | теорема | [[an.03.09 Differentiable manifolds#^thm-implicit-eqs\|Теорема 33₂]] | [[an.04.11 Functions defined by series or integrals#^cor-119\|Наслідки 1–2]], [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]] |
| [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]] | озн. | [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]], [[an.02.03 Continuous maps. Homeomorphisms#^def-homeomorphism\|Гомеоморфізм]] | [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]], [[an.03.09 Differentiable manifolds#^thm-ck-local\|Теорема 33₃]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-1\|Наслідок 1 теореми 102₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]] |
| [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]] | озн. | [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]], [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | [[an.03.09 Differentiable manifolds#^thm-ck-local\|Теорема 33₃]], [[an.03.09 Differentiable manifolds#^def-parametric-manifold\|Параметричний многовид]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-1\|Наслідок 1 теореми 102₂]] |
| [[an.03.09 Differentiable manifolds#^thm-ck-local\|Теорема 33₃]] | теорема | [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]], [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]] |
| [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^thm-contingent\|Теорема 8A]], [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]] | [[an.03.09 Differentiable manifolds#^cor-tangent\|Наслідки теореми 33₄]], [[an.03.11 Calculus of variations#^thm-geodesic-eq\|Рівняння геодезичних]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]], [[an.06.05 Orientation of differentiable manifolds#^def-transverse\|Трансверсальна орієнтація]], [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]] |
| [[an.03.09 Differentiable manifolds#^cor-tangent\|Наслідки теореми 33₄]] | теорема | [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.09 Differentiable manifolds#^thm-left-inverse\|Теорема 33]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | — |
| [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.08 Implicit function theorem#^thm-implicit-cm\|Теорема 31]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]], [[an.03.08 Implicit function theorem#^def-differential-rule\|Правило диференціалів]] | [[an.03.09 Differentiable manifolds#^def-dependent\|Незалежні й залежні функції]] |
| [[an.03.09 Differentiable manifolds#^prop-rank-lsc\|Напівнеперервність рангу]] | теорема | [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | — |
| [[an.03.09 Differentiable manifolds#^def-dependent\|Незалежні й залежні функції]] | озн. | [[an.03.09 Differentiable manifolds#^thm-constant-rank\|Теорема 33₅]], [[an.03.08 Implicit function theorem#^thm-surjective\|Теорема 30]] | — |
| [[an.03.09 Differentiable manifolds#^def-parametric-manifold\|Параметричний многовид]] | озн. | [[an.02.09 Connected spaces#^def-path\|Шлях]], [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-surface-area\|Площа параметричного многовиду]] |

## [[an.03.10 Constrained extrema\|an.03.10 Умовні екстремуми]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]] | теорема | [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat\|Теорема 23]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.03.10 Constrained extrema#^rem-coordinate-free\|Зауваження: безкоординатна форма]], [[an.03.10 Constrained extrema#^prop-normals\|Нормалі з точки]], [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]], [[an.03.11 Calculus of variations#^thm-isoperimetric\|Теорема 41]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-2\|Пропозиція 2]] |
| [[an.03.10 Constrained extrema#^rem-coordinate-free\|Зауваження: безкоординатна форма]] | теорема | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]] | — |
| [[an.03.10 Constrained extrema#^prop-normals\|Нормалі з точки]] | твердж. | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.02.08 Continuous functions on compact spaces#^prop-nearest-point\|Найближча точка]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]] | — |
| [[an.03.10 Constrained extrema#^def-p-norm\|Норма порядку, середнє порядку]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-convex\|Відрізок і опукла множина]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-np\|Норма порядку]] |
| [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]] | теорема | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.03.05 Mean value inequality#^thm-limit-derivative\|Теорема 14]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]] |
| [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]] | теорема | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]] | [[an.03.10 Constrained extrema#^cor-conjugate\|Наслідки 1, 1₂]], [[an.03.10 Constrained extrema#^cor-power-means\|Наслідки 2, 2₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]] |
| [[an.03.10 Constrained extrema#^cor-conjugate\|Наслідки 1, 1₂]] | теорема | [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]], [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46\|Наслідки 1–2]] |
| [[an.03.10 Constrained extrema#^cor-power-means\|Наслідки 2, 2₂]] | теорема | [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]] | — |

## [[an.03.11 Calculus of variations\|an.03.11 Варіаційне числення]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.03.11 Calculus of variations#^def-functional\|Функціонал]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-c1-space\|Простори]] | — |
| [[an.03.11 Calculus of variations#^thm-omega-open\|Теорема 37]] | теорема | [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]] | [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]] |
| [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[an.03.11 Calculus of variations#^thm-omega-open\|Теорема 37]] | [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]], [[an.03.11 Calculus of variations#^thm-multiple\|Теорема 46]] |
| [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]] | теорема | [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]], [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]] | [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]], [[an.03.11 Calculus of variations#^thm-variable-ends\|Теорема 43 і наслідок 1]] |
| [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] | теорема | [[an.03.07 Taylor's formula. Maxima and minima#^thm-fermat\|Теорема 23]], [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]], [[an.03.11 Calculus of variations#^lem-haar\|Лема Хаара]] | [[an.03.11 Calculus of variations#^cor-subinterval\|Наслідок]], [[an.03.11 Calculus of variations#^thm-first-integrals\|Перші інтеграли]], [[an.03.11 Calculus of variations#^def-geodesic\|Геодезична]], [[an.03.11 Calculus of variations#^thm-isoperimetric\|Теорема 41]], [[an.03.11 Calculus of variations#^cor-transversality\|Наслідок 2]], [[an.03.11 Calculus of variations#^thm-hamilton\|Теорема 45]] |
| [[an.03.11 Calculus of variations#^lem-haar\|Лема Хаара]] | теорема | — | [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]], [[an.03.11 Calculus of variations#^thm-geodesic-eq\|Рівняння геодезичних]], [[an.03.11 Calculus of variations#^thm-multiple\|Теорема 46]] |
| [[an.03.11 Calculus of variations#^cor-subinterval\|Наслідок]] | теорема | [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] | [[an.03.11 Calculus of variations#^def-geodesic\|Геодезична]] |
| [[an.03.11 Calculus of variations#^thm-first-integrals\|Перші інтеграли]] | теорема | [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] | [[an.03.11 Calculus of variations#^thm-clairaut\|Теорема Клеро]] |
| [[an.03.11 Calculus of variations#^def-geodesic\|Геодезична]] | озн. | [[an.03.09 Differentiable manifolds#^def-chart\|Карта, атлас]], [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]], [[an.03.11 Calculus of variations#^cor-subinterval\|Наслідок]] | — |
| [[an.03.11 Calculus of variations#^thm-clairaut\|Теорема Клеро]] | теорема | [[an.03.11 Calculus of variations#^thm-first-integrals\|Перші інтеграли]] | — |
| [[an.03.11 Calculus of variations#^thm-isoperimetric\|Теорема 41]] | теорема | [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]], [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] | — |
| [[an.03.11 Calculus of variations#^thm-superposition\|Теорема 42]] | теорема | [[an.03.04 Chain rule#^cor-c1\|Наслідок 5]], [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]] | [[an.03.11 Calculus of variations#^thm-geodesic-eq\|Рівняння геодезичних]], [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]] |
| [[an.03.11 Calculus of variations#^thm-geodesic-eq\|Рівняння геодезичних]] | теорема | [[an.03.11 Calculus of variations#^thm-superposition\|Теорема 42]], [[an.03.11 Calculus of variations#^lem-haar\|Лема Хаара]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] | [[an.03.11 Calculus of variations#^thm-length-variation\|Варіація довжини геодезичної]] |
| [[an.03.11 Calculus of variations#^thm-variable-ends\|Теорема 43 і наслідок 1]] | теорема | [[an.03.11 Calculus of variations#^thm-by-parts\|Теорема 39]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.11 Calculus of variations#^thm-evaluation\|Теорема 44]] | [[an.03.11 Calculus of variations#^cor-transversality\|Наслідок 2]] |
| [[an.03.11 Calculus of variations#^thm-evaluation\|Теорема 44]] | теорема | [[an.03.03 Derivative of a map between affine spaces#^thm-affine-deriv\|Теорема 8₂]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | [[an.03.11 Calculus of variations#^thm-variable-ends\|Теорема 43 і наслідок 1]] |
| [[an.03.11 Calculus of variations#^cor-transversality\|Наслідок 2]] | теорема | [[an.03.11 Calculus of variations#^thm-variable-ends\|Теорема 43 і наслідок 1]], [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]] | [[an.03.11 Calculus of variations#^thm-length-variation\|Варіація довжини геодезичної]] |
| [[an.03.11 Calculus of variations#^thm-length-variation\|Варіація довжини геодезичної]] | теорема | [[an.03.11 Calculus of variations#^cor-transversality\|Наслідок 2]], [[an.03.11 Calculus of variations#^thm-geodesic-eq\|Рівняння геодезичних]] | — |
| [[an.03.11 Calculus of variations#^thm-hamilton\|Теорема 45]] | теорема | [[an.03.11 Calculus of variations#^thm-euler\|Теорема 40]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]] | — |
| [[an.03.11 Calculus of variations#^thm-multiple\|Теорема 46]] | теорема | [[an.03.11 Calculus of variations#^thm-first-variation\|Теорема 38]], [[an.03.11 Calculus of variations#^lem-haar\|Лема Хаара]] | — |

## [[an.04.01 Riemann integral on the line\|an.04.01 Інтеграл Рімана на прямій]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.01 Riemann integral on the line#^def-step\|Ступінчаста функція]] | озн. | — | [[an.04.01 Riemann integral on the line#^def-step-integral\|Інтеграл ступінчастої функції]], [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]] |
| [[an.04.01 Riemann integral on the line#^def-step-integral\|Інтеграл ступінчастої функції]] | озн. | [[an.04.01 Riemann integral on the line#^def-step\|Ступінчаста функція]] | [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]] |
| [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]] | теорема | [[an.04.01 Riemann integral on the line#^def-step-integral\|Інтеграл ступінчастої функції]], [[an.04.01 Riemann integral on the line#^def-step\|Ступінчаста функція]] | [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]], [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.01 Riemann integral on the line#^thm-linear\|Теорема 4]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] |
| [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]] | озн. | [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]] | [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]], [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]], [[an.04.01 Riemann integral on the line#^thm-finite-discontinuities\|Теорема 9]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31\|Теорема 31]], [[an.04.07 Narrow convergence of Radon measures#^def-upper-riemann\|Верхній інтеграл Рімана відносно]] |
| [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]] | теорема | [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]], [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]] | [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.01 Riemann integral on the line#^thm-linear\|Теорема 4]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] |
| [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]] | озн. | [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]], [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]] | [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.02 Radon measures on a locally compact space#^thm-norm-sum\|Норма суми атомарної і розсіяної мір]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]] |
| [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]] | теорема | [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]], [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]], [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.02.11 Complete metric spaces#^def-cauchy\|Послідовність Коші]] | [[an.04.01 Riemann integral on the line#^thm-linear\|Теорема 4]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]], [[an.04.01 Riemann integral on the line#^thm-linear-map\|Теорема 6]], [[an.04.01 Riemann integral on the line#^thm-bilinear\|Теорема 7]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]] |
| [[an.04.01 Riemann integral on the line#^thm-linear\|Теорема 4]] | теорема | [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]], [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]] |
| [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] | теорема | [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.01 Riemann integral on the line#^thm-step\|Теорема 1]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-norm-continuous\|Теорема 9]] | [[an.04.01 Riemann integral on the line#^thm-bilinear\|Теорема 7]], [[an.04.01 Riemann integral on the line#^thm-sums\|Теорема 10]], [[an.04.02 Radon measures on a locally compact space#^thm-norm-sum\|Норма суми атомарної і розсіяної мір]], [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]] |
| [[an.04.01 Riemann integral on the line#^thm-linear-map\|Теорема 6]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]] | [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]] |
| [[an.04.01 Riemann integral on the line#^thm-bilinear\|Теорема 7]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-bounded\|Теорема 52]] | — |
| [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-limit-interchange\|Теорема 66]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] | [[an.04.07 Narrow convergence of Radon measures#^thm-64\|Теорема 64]], [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]] |
| [[an.04.01 Riemann integral on the line#^thm-finite-discontinuities\|Теорема 9]] | теорема | [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]] | — |
| [[an.04.01 Riemann integral on the line#^thm-sums\|Теорема 10]] | теорема | [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] | [[an.04.01 Riemann integral on the line#^def-mean\|Середнє значення]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]] |
| [[an.04.01 Riemann integral on the line#^def-mean\|Середнє значення]] | озн. | [[an.04.01 Riemann integral on the line#^thm-sums\|Теорема 10]] | — |

## [[an.04.02 Radon measures on a locally compact space\|an.04.02 Міри Радона на локально компактному просторі]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.02 Radon measures on a locally compact space#^def-radon-compact\|Міра Радона на компакті]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^thm-bounded\|Теорема 47]] | [[an.04.02 Radon measures on a locally compact space#^thm-atomic\|Атомарна міра і її норма]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-atomic\|Атомарна міра і її норма]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-radon-compact\|Міра Радона на компакті]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.14 Series in normed spaces#^thm-linear-series\|Теорема 60]] | [[an.04.02 Radon measures on a locally compact space#^thm-norm-sum\|Норма суми атомарної і розсіяної мір]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-norm-sum\|Норма суми атомарної і розсіяної мір]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-atomic\|Атомарна міра і її норма]], [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] | [[an.04.02 Radon measures on a locally compact space#^thm-summary\|Теорема 15]] |
| [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | озн. | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.02.11 Complete metric spaces#^thm-closed-complete\|Теорема 43]] | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-decomposable\|Розкладна функція]], [[an.04.02 Radon measures on a locally compact space#^def-zero-on-open\|Міра, нульова на відкритій множині]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product-cont\|Означення]], [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.07 Narrow convergence of Radon measures#^cor-65\|Наслідки 1–2]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]] |
| [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]], [[an.04.02 Radon measures on a locally compact space#^def-radon-compact\|Міра Радона на компакті]] | [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.02 Radon measures on a locally compact space#^def-zero-on-open\|Міра, нульова на відкритій множині]], [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.02 Radon measures on a locally compact space#^def-real-measure\|Дійсна міра; спряжена міра]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product-cont\|Означення]], [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.07 Narrow convergence of Radon measures#^def-local-norm\|Локальна збіжність за нормою]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.08 Product of measures. Multiple integrals#^thm-73\|Теорема 73]], [[an.04.08 Product of measures. Multiple integrals#^cor-74\|Наслідок]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]] |
| [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]] | [[an.04.02 Radon measures on a locally compact space#^def-majorant\|Абсолютна мажоранта]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext\|Борелівське продовження]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product-cont\|Означення]], [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.07 Narrow convergence of Radon measures#^def-local-norm\|Локальна збіжність за нормою]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]] | [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]], [[an.04.02 Radon measures on a locally compact space#^cor-gluing\|Наслідки 4, 5]], [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]], [[an.04.02 Radon measures on a locally compact space#^thm-tietze\|Теорема 12]], [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures\|Теорема 17]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-open-props\|Властивості 1°, 2°]], [[an.04.08 Product of measures. Multiple integrals#^thm-74\|Теорема 74]], [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]] |
| [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.04 Metric spaces and topological spaces#^def-metrizable\|Метризовний простір]], [[an.03.05 Mean value inequality#^thm-limit-derivative\|Теорема 14]], [[an.03.09 Differentiable manifolds#^thm-ck-local\|Теорема 33₃]] | [[an.04.02 Radon measures on a locally compact space#^lemma-compact-sum\|Лема 2]], [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]] |
| [[an.04.02 Radon measures on a locally compact space#^lemma-compact-sum\|Лема 2]] | теорема | [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]] |
| [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion\|Лема 3]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] |
| [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]] | [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]], [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-1\|Лема 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]], [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]] |
| [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]] | [[an.04.02 Radon measures on a locally compact space#^cor-finite-support\|Наслідок: міри зі скінченним носієм]], [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]] |
| [[an.04.02 Radon measures on a locally compact space#^cor-gluing\|Наслідки 4, 5]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]] | — |
| [[an.04.02 Radon measures on a locally compact space#^def-decomposable\|Розкладна функція]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | [[an.04.07 Narrow convergence of Radon measures#^def-riemann-integrable\|-інтегровність за Ріманом]] |
| [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates\|Оцінки для додатних мір]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.08 Product of measures. Multiple integrals#^thm-80-2\|Теорема 80₂]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-tietze\|Теорема 12]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]] | — |
| [[an.04.02 Radon measures on a locally compact space#^def-zero-on-open\|Міра, нульова на відкритій множині]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-zero-on-open\|Міра, нульова на відкритій множині]], [[an.04.02 Radon measures on a locally compact space#^lemma-compact-sum\|Лема 2]] | [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]], [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures\|Теорема 17]], [[an.04.08 Product of measures. Multiple integrals#^thm-76\|Теорема 76]] |
| [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]] | озн. | [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]], [[an.04.02 Radon measures on a locally compact space#^thm-support-local\|Теорема 14]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-elementary\|Елементарні властивості]], [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.08 Product of measures. Multiple integrals#^thm-76\|Теорема 76]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | [[an.04.02 Radon measures on a locally compact space#^cor-finite-support\|Наслідок: міри зі скінченним носієм]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]] |
| [[an.04.02 Radon measures on a locally compact space#^cor-finite-support\|Наслідок: міри зі скінченним носієм]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]], [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]] | — |
| [[an.04.02 Radon measures on a locally compact space#^thm-support-local\|Теорема 14]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]] | [[an.04.08 Product of measures. Multiple integrals#^thm-76\|Теорема 76]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-summary\|Теорема 15]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-norm-sum\|Норма суми атомарної і розсіяної мір]] | [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]] | теорема | [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.02 Radon measures on a locally compact space#^thm-support-values\|Теорема 13₂]], [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]], [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures\|Теорема 17]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]], [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]] |
| [[an.04.02 Radon measures on a locally compact space#^def-real-measure\|Дійсна міра; спряжена міра]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | [[an.04.02 Radon measures on a locally compact space#^thm-real-parts\|Дійсні міри й розклад]], [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-real-parts\|Дійсні міри й розклад]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-real-measure\|Дійсна міра; спряжена міра]] | — |
| [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-real-measure\|Дійсна міра; спряжена міра]] | [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates\|Оцінки для додатних мір]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]], [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]], [[an.04.07 Narrow convergence of Radon measures#^def-upper-riemann\|Верхній інтеграл Рімана відносно]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates\|Оцінки для додатних мір]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]], [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]] | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] |
| [[an.04.02 Radon measures on a locally compact space#^def-lattice\|Решітка; повна решітка]] | озн. | — | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus\|Решітка в упорядкованому векторному просторі]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus\|Решітка в упорядкованому векторному просторі]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-lattice\|Решітка; повна решітка]] | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint\|Наслідок]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus\|Решітка в упорядкованому векторному просторі]], [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates\|Оцінки для додатних мір]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]] | [[an.04.02 Radon measures on a locally compact space#^def-majorant\|Абсолютна мажоранта]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-continuous-test\|Наслідок 4]] |
| [[an.04.02 Radon measures on a locally compact space#^def-majorant\|Абсолютна мажоранта]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]] | [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]] |
| [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-summary\|Теорема 15]], [[an.04.02 Radon measures on a locally compact space#^def-majorant\|Абсолютна мажоранта]], [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]], [[an.04.02 Radon measures on a locally compact space#^lemma-bump\|Лема 1]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] |

## [[an.04.03 Extension of a positive measure. Lebesgue theory\|an.04.03 Продовження додатної міри. Теорія Лебега]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]] | озн. | [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]], [[an.04.02 Radon measures on a locally compact space#^thm-positive-estimates\|Оцінки для додатних мір]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-open-props\|Властивості 1°, 2°]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-1\|Лема 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]], [[an.04.08 Product of measures. Multiple integrals#^lem-79\|Лема]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-open-props\|Властивості 1°, 2°]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]] | озн. | [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-pseudo\|Властивості 1°–8°]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-pseudo\|Псевдовимірна множина; міра множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-1\|Лема 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-completely\|Вполне додатна міра]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-open-props\|Властивості 1°, 2°]], [[an.04.02 Radon measures on a locally compact space#^cor-separation\|Наслідки 3, 6, 7]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-pseudo\|Властивості 1°–8°]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact\|Зауваження 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali\|Приклад 2°: неізмірна множина]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-pseudo\|Псевдовимірна множина; міра множини]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-pseudo\|Властивості 1°–8°]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-pseudo\|Властивості 1°–8°]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-pseudo\|Псевдовимірна множина; міра множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-pseudo\|Псевдовимірна множина; міра множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measure-space\|Простір з мірою]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step\|μ-етажна функція]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-linf\|Істотний супремум]], [[an.04.09 Radon measures on the real line#^thm-97\|Теорема 97]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-3\|Наслідки 3–4]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-pseudo\|Властивості 1°–8°]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact\|Зауваження 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali\|Приклад 2°: неізмірна множина]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma\|σ-алгебра; борелівська σ-алгебра]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn\|Властивості 1°–4° і зауваження]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact\|Зауваження 1]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-vitali\|Приклад 2°: неізмірна множина]] | теорема | [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]], [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]] | — |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma\|σ-алгебра; борелівська σ-алгебра]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-borel-fn\|Борелівське відображення]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-mc-1\|Лема 1]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma\|σ-алгебра; борелівська σ-алгебра]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-borel-fn\|Борелівське відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-mc-1\|Лема 1]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-4\|Наслідок 4]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-ae\|Майже всюди]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21\|Теорема 21]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31\|Теорема 31]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-ae\|Майже всюди]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21\|Теорема 21]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]], [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]], [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn\|Властивості 1°–4° і зауваження]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step\|μ-етажна функція]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step\|μ-етажна функція]], [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion\|Лема 3]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn\|Властивості 1°–4° і зауваження]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4\|Наслідок 4]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-4\|Наслідок 4]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21\|Теорема 21]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2\|Наслідок]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-borel-fn\|Борелівське відображення]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma\|σ-алгебра; борелівська σ-алгебра]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn\|Властивості 1°–4° і зауваження]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous\|Простір, -збіжність, -неперервні відображення]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step\|μ-етажна функція]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.01 Riemann integral on the line#^def-step-integral\|Інтеграл ступінчастої функції]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]], [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]], [[an.04.02 Radon measures on a locally compact space#^lemma-exhaustion\|Лема 3]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31\|Теорема 31]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-np\|Норма порядку]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-ae\|Майже всюди]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-step-integral\|Інтеграл етажної функції]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.01 Riemann integral on the line#^thm-upper\|Теорема 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact\|Зауваження 1]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-ae\|Майже всюди]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-41-42\|Теореми 41–42]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp-quotient\|Простори]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-3\|Наслідок 3]], [[an.06.07 Stokes' formula#^cor-unique\|Єдиність]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.01 Riemann integral on the line#^def-integrable\|Інтегровність за Ріманом]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36\|Наслідки 0–2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.01 Riemann integral on the line#^thm-integral\|Теорема 3]], [[an.02.11 Complete metric spaces#^def-complete\|Повний метричний простір]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31\|Теорема 31]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.01 Riemann integral on the line#^thm-linear\|Теорема 4]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]] | теорема | [[an.04.01 Riemann integral on the line#^thm-norm\|Теорема 5]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-41-42\|Теореми 41–42]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-1\|Лема 1]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]] | — |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-inner-compact\|Внутрішня міра компакта]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]] |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-30\|Наслідки теореми 30 і зауваження]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]], [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]] | — |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-31\|Теорема 31]] | теорема | [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-20\|Теорема 20]] | — |
| [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^lemma-30-2\|Лема 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]], [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]] |

## [[an.04.04 Lebesgue convergence theorem. The space L1\|an.04.04 Теорема Лебега про збіжність. Простір L¹]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-19\|Теорема 19]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-sub-super\|Зліченна під- і нададитивність]] | [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous\|Простір, -збіжність, -неперервні відображення]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-33\|Теорема 33]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-eps-delta\|Наслідок 3]], [[an.04.07 Narrow convergence of Radon measures#^ex-densities\|Приклад: густини]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.07 Narrow convergence of Radon measures#^ex-dirac\|Приклади 1, 1₂, 2]], [[an.04.07 Narrow convergence of Radon measures#^thm-68\|Теорема 68]], [[an.04.09 Radon measures on the real line#^thm-83\|Теорема 83]], [[an.04.09 Radon measures on the real line#^thm-97\|Теорема 97]], [[an.04.09 Radon measures on the real line#^thm-101\|Теорема 101]], [[an.04.11 Functions defined by series or integrals#^thm-110\|Теорема 110]], [[an.04.11 Functions defined by series or integrals#^thm-114\|Теорема 114]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.04.11 Functions defined by series or integrals#^thm-118\|Теорема 118]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36\|Наслідки 0–2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]], [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]], [[an.04.09 Radon measures on the real line#^thm-97\|Теорема 97]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2\|Наслідок 2 теореми 102₂]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-28\|Теорема 28 і наслідки]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36\|Наслідки 0–2]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36\|Наслідки 0–2]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36-series\|Наслідки 3–4]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-27\|Теорема 27 і означення інтеграла]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-24\|Теорема 24]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-25\|Теорема 25]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-36\|Наслідки 0–2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4\|Наслідок 4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]], [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]], [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-1\|Наслідок 1]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-2\|Наслідок 2]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39\|Наслідки 1–3]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2\|Наслідок]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4\|Наслідок 4]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]] | теорема | [[an.02.08 Continuous functions on compact spaces#^def-semicontinuous\|Напівнеперервна функція]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-borel-fn\|Борелівське відображення]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]], [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-30\|Теорема 30]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4\|Теорема 39₄]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-36\|Лема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]] | [[an.04.08 Product of measures. Multiple integrals#^lem-77-2\|Лема 2]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4\|Теорема 39₄]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-np\|Норма порядку]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]], [[an.03.10 Constrained extrema#^def-p-norm\|Норма порядку, середнє порядку]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]] | теорема | [[an.03.10 Constrained extrema#^thm-minkowski\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-41-42\|Теореми 41–42]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]] | озн. | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-np\|Норма порядку]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45\|Теорема 45]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-41-42\|Теореми 41–42]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp-quotient\|Простори]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-37\|Теорема 37]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-40\|Теорема 40]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-47\|Теорема 47]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-linf-uniform\|Збіжність в]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-3\|Наслідок 3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45\|Теорема 45]] | теорема | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]] | [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]] | теорема | [[an.03.10 Constrained extrema#^thm-holder\|Теорема 36]], [[an.02.13 Normed vector spaces and Banach spaces#^def-bilinear-norm\|Норма білінійного відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46\|Наслідки 1–2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-3\|Наслідок 3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]], [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46\|Наслідки 1–2]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]], [[an.03.10 Constrained extrema#^cor-conjugate\|Наслідки 1, 1₂]], [[an.03.01 Affine spaces#^thm-hermitian-cs\|Теорема 2₃]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4\|Теорема 54₄]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-3\|Наслідок 3]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-44\|Теорема 44 і наслідок]], [[an.03.01 Affine spaces#^def-barycenter\|Барицентр]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-convex-function\|Опукла функція]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp-quotient\|Простори]] | озн. | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-41-42\|Теореми 41–42]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-linf\|Істотний супремум]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-47\|Теорема 47]] | теорема | [[an.02.14 Series in normed spaces#^thm-completeness-series\|Теорема 56]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]] | — |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-29\|Теорема 29]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp\|Простір]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4\|Теорема 54₄]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-linf\|Істотний супремум]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-lp-quotient\|Простори]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-linf-uniform\|Збіжність в]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-linf-uniform\|Збіжність в]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-linf\|Істотний супремум]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-43\|Теорема 43 і наслідок]] | — |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50\|Теорема 50]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-4\|Наслідок 4]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46-3\|Наслідок 3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] | — |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous\|Простір, -збіжність, -неперервні відображення]] | озн. | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel-fn\|Властивості 1°–4° і зауваження]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-mc-1\|Лема 1]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous\|Простір, -збіжність, -неперервні відображення]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-50-2\|Наслідки 1–2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext\|Борелівське продовження]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-mc-1\|Лема 1]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-sigma\|σ-алгебра; борелівська σ-алгебра]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-l-continuous\|Простір, -збіжність, -неперервні відображення]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-mc-1\|Лема 1]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-50-2\|Наслідки 1–2]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-50-2\|Наслідки 1–2]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^lemma-2-3\|Леми 2–3]] | — |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext\|Борелівське продовження]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-2\|Теорема]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3\|Теорема]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3\|Теорема]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-borel-ext\|Борелівське продовження]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^rem-sup-compact\|Зауваження 1]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^def-completely\|Вполне додатна міра]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^def-completely\|Вполне додатна міра]] | озн. | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-inner\|Зовнішня і внутрішня міри]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-4\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^def-completely\|Вполне додатна міра]] | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint\|Наслідок]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4\|Теорема 54₄]] |
| [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint\|Наслідок]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-calculus\|Решітка в упорядкованому векторному просторі]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]] |

## [[an.04.05 Multiplying a measure by a function (densities)\|an.04.05 Множення міри на функцію]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.05 Multiplying a measure by a function (densities)#^def-product-cont\|Означення]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-elementary\|Елементарні властивості]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-elementary\|Елементарні властивості]] | теорема | [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product-cont\|Означення]] | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]] | озн. | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]] | [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]], [[an.04.05 Multiplying a measure by a function (densities)#^def-base\|Міра з базою]], [[an.04.08 Product of measures. Multiple integrals#^cor-79-2\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]], [[an.04.09 Radon measures on the real line#^thm-83\|Теорема 83]], [[an.06.06 Integration of forms on an oriented manifold#^def-chart-measure\|Міра карти]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-51\|Наслідок]], [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2\|Теорема 54₂]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-3\|Теорема 54₃]], [[an.04.06 Image (push-forward) of a measure#^def-notation\|Позначення]], [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-51\|Наслідок]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-vector-lebesgue\|Наслідок 2]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2\|Теорема 54₂]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^def-base\|Міра з базою]] | озн. | [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]] | [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]], [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]], [[an.04.09 Radon measures on the real line#^thm-83\|Теорема 83]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-3\|Теорема]], [[an.04.02 Radon measures on a locally compact space#^thm-majorant\|Існування найменшої абсолютної мажоранти]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39-4\|Наслідок 4]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-eps-delta\|Наслідок 3]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2\|Теорема 54₂]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2\|Наслідок]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-3\|Теорема 54₃]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4\|Теорема 54₄]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^cor-88\|Наслідок]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-disjoint\|Наслідок]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-vector-lebesgue\|Наслідок 2]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^def-singular\|Зосередженість векторної міри]] | озн. | — | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-vector-lebesgue\|Наслідок 2]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^cor-lebesgue\|Наслідок 1]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-51\|Наслідок]] | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-eps-delta\|Наслідок 3]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | [[an.04.05 Multiplying a measure by a function (densities)#^cor-continuous-test\|Наслідок 4]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-continuous-test\|Наслідок 4]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^cor-eps-delta\|Наслідок 3]], [[an.04.02 Radon measures on a locally compact space#^thm-lattice-measures\|Теорема 18]] | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]] | озн. | [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]], [[an.04.05 Multiplying a measure by a function (densities)#^def-base\|Міра з базою]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-46\|Теорема 46]] | [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]], [[an.06.06 Integration of forms on an oriented manifold#^def-integral\|Інтеграл форми]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-2\|Теорема 54₂]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-51\|Наслідок]] | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2\|Наслідок]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^cor-23-2\|Наслідки 1–3]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-39\|Наслідки 1–3]] | [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite\|Вузька збіжність]] |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-3\|Теорема 54₃]] | теорема | [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | — |
| [[an.04.05 Multiplying a measure by a function (densities)#^thm-54-4\|Теорема 54₄]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-46\|Наслідки 1–2]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-48-49\|Теореми 48–49]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-50-5\|Теорема]] | — |

## [[an.04.06 Image (push-forward) of a measure\|an.04.06 Образ міри при відображенні]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]] | [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]] |
| [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]] | озн. | [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]], [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]] | [[an.04.06 Image (push-forward) of a measure#^thm-55\|Теорема 55 і наслідок]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]], [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2\|Наслідок 2 теореми 102₂]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-55\|Теорема 55 і наслідок]] | теорема | [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]] | — |
| [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]] | теорема | [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[an.02.08 Continuous functions on compact spaces#^thm-image-compact\|Теорема 28]], [[an.02.07 Compact spaces. Elementary properties#^def-locally-compact\|Локально компактний простір]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]], [[an.02.07 Compact spaces. Elementary properties#^thm-compact-closed\|Теорема 21]] | [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]] | теорема | [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]] | [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]], [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]] | теорема | [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.06 Image (push-forward) of a measure#^thm-56\|Теорема 56]], [[an.04.02 Radon measures on a locally compact space#^thm-extension\|Теорема 16]], [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]] | [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-meas-fn\|μ-вимірне відображення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-21-22\|Теореми 21₂, 22]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]] | [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]] | теорема | [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-integrable\|Інтегровність]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-upper\|Верхній інтеграл]] | [[an.04.06 Image (push-forward) of a measure#^cor-60\|Наслідки 1–2]], [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]], [[an.04.06 Image (push-forward) of a measure#^def-notation\|Позначення]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]] |
| [[an.04.06 Image (push-forward) of a measure#^cor-60\|Наслідки 1–2]] | теорема | [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]] | [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] |
| [[an.04.06 Image (push-forward) of a measure#^thm-61\|Теорема 61]] | теорема | [[an.04.06 Image (push-forward) of a measure#^thm-57\|Теорема 57]], [[an.04.06 Image (push-forward) of a measure#^thm-58\|Теорема 58]], [[an.04.06 Image (push-forward) of a measure#^thm-59\|Теорема 59]], [[an.04.06 Image (push-forward) of a measure#^cor-60\|Наслідки 1–2]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.02.07 Compact spaces. Elementary properties#^thm-closed-in-compact\|Теорема 22]] | — |
| [[an.04.06 Image (push-forward) of a measure#^def-notation\|Позначення]] | озн. | [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]] |

## [[an.04.07 Narrow convergence of Radon measures\|an.04.07 Широка збіжність мір Радона]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.07 Narrow convergence of Radon measures#^def-local-norm\|Локальна збіжність за нормою]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-vector-measure\|Векторна міра]] | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]] |
| [[an.04.07 Narrow convergence of Radon measures#^ex-densities\|Приклад: густини]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | — |
| [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]], [[an.04.07 Narrow convergence of Radon measures#^def-local-norm\|Локальна збіжність за нормою]] | [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]], [[an.04.07 Narrow convergence of Radon measures#^thm-62\|Теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-64\|Теорема 64]], [[an.04.07 Narrow convergence of Radon measures#^thm-67\|Теорема 67]], [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite\|Вузька збіжність]], [[an.04.07 Narrow convergence of Radon measures#^thm-71\|Теорема 71]] |
| [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.06 Image (push-forward) of a measure#^def-notation\|Позначення]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-34\|Теорема 34]], [[an.04.01 Riemann integral on the line#^thm-sums\|Теорема 10]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | [[an.04.07 Narrow convergence of Radon measures#^ex-dirac\|Приклади 1, 1₂, 2]] |
| [[an.04.07 Narrow convergence of Radon measures#^def-upper-riemann\|Верхній інтеграл Рімана відносно]] | озн. | [[an.04.02 Radon measures on a locally compact space#^def-positive\|Додатна міра; порядок]], [[an.04.01 Riemann integral on the line#^def-upper\|Верхній інтеграл Рімана]] | [[an.04.07 Narrow convergence of Radon measures#^def-riemann-integrable\|-інтегровність за Ріманом]] |
| [[an.04.07 Narrow convergence of Radon measures#^def-riemann-integrable\|-інтегровність за Ріманом]] | озн. | [[an.04.07 Narrow convergence of Radon measures#^def-upper-riemann\|Верхній інтеграл Рімана відносно]], [[an.04.02 Radon measures on a locally compact space#^def-decomposable\|Розкладна функція]] | [[an.04.07 Narrow convergence of Radon measures#^thm-62\|Теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-62\|Теорема 62]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.07 Narrow convergence of Radon measures#^def-riemann-integrable\|-інтегровність за Ріманом]] | [[an.04.07 Narrow convergence of Radon measures#^cor-62-63\|Наслідки 1–3]], [[an.04.07 Narrow convergence of Radon measures#^thm-69-2-70\|Теореми 69₂, 70 і наслідки]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-riemann-integrable\|-інтегровність за Ріманом]], [[an.04.04 Lebesgue convergence theorem. The space L1#^cor-lusin\|Наслідок]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-2\|Теорема 39₂]], [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]] | [[an.04.07 Narrow convergence of Radon measures#^cor-62-63\|Наслідки 1–3]], [[an.04.07 Narrow convergence of Radon measures#^thm-69-2-70\|Теореми 69₂, 70 і наслідки]] |
| [[an.04.07 Narrow convergence of Radon measures#^cor-62-63\|Наслідки 1–3]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-62\|Теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]] | — |
| [[an.04.07 Narrow convergence of Radon measures#^thm-64\|Теорема 64]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]] | — |
| [[an.04.07 Narrow convergence of Radon measures#^lemma-baire\|Лема]] | теорема | — | [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^lemma-baire\|Лема]], [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]], [[an.02.11 Complete metric spaces#^thm-cauchy-bounded\|Теорема 39]] | [[an.04.07 Narrow convergence of Radon measures#^cor-65\|Наслідки 1–2]], [[an.04.07 Narrow convergence of Radon measures#^thm-69\|Теорема 69]] |
| [[an.04.07 Narrow convergence of Radon measures#^cor-65\|Наслідки 1–2]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]], [[an.04.08 Product of measures. Multiple integrals#^thm-80\|Теорема 80]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-66\|Теорема 66]] | теорема | [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] | [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]] |
| [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-66\|Теорема 66]], [[an.04.07 Narrow convergence of Radon measures#^cor-65\|Наслідки 1–2]], [[an.02.07 Compact spaces. Elementary properties#^thm-heine-borel\|Теорема 18]] | [[an.04.07 Narrow convergence of Radon measures#^thm-72\|Теорема 72]], [[an.04.08 Product of measures. Multiple integrals#^thm-80\|Теорема 80]], [[an.04.08 Product of measures. Multiple integrals#^thm-80-2\|Теорема 80₂]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-67\|Теорема 67]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]] | [[an.04.07 Narrow convergence of Radon measures#^ex-dirac\|Приклади 1, 1₂, 2]] |
| [[an.04.07 Narrow convergence of Radon measures#^ex-dirac\|Приклади 1, 1₂, 2]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-67\|Теорема 67]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.07 Narrow convergence of Radon measures#^ex-1-4\|Приклади 1°–4°]] | [[an.04.07 Narrow convergence of Radon measures#^thm-68\|Теорема 68]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-68\|Теорема 68]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^ex-dirac\|Приклади 1, 1₂, 2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | [[an.04.08 Product of measures. Multiple integrals#^cor-80\|Наслідок]] |
| [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite\|Вузька збіжність]] | озн. | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-54-2\|Наслідок]] | [[an.04.07 Narrow convergence of Radon measures#^thm-69-2-70\|Теореми 69₂, 70 і наслідки]], [[an.04.07 Narrow convergence of Radon measures#^thm-71\|Теорема 71]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-69\|Теорема 69]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-65\|Теорема 65]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]] | — |
| [[an.04.07 Narrow convergence of Radon measures#^thm-69-2-70\|Теореми 69₂, 70 і наслідки]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-62\|Теорема 62]], [[an.04.07 Narrow convergence of Radon measures#^thm-63\|Теорема 63]], [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite\|Вузька збіжність]] | — |
| [[an.04.07 Narrow convergence of Radon measures#^thm-71\|Теорема 71]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^def-narrow\|Широка збіжність]], [[an.04.07 Narrow convergence of Radon measures#^def-narrow-finite\|Вузька збіжність]] | [[an.04.07 Narrow convergence of Radon measures#^thm-72\|Теорема 72]] |
| [[an.04.07 Narrow convergence of Radon measures#^thm-72\|Теорема 72]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]], [[an.04.07 Narrow convergence of Radon measures#^thm-71\|Теорема 71]] | — |

## [[an.04.08 Product of measures. Multiple integrals\|an.04.08 Тензорний добуток мір. Кратні інтеграли]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.08 Product of measures. Multiple integrals#^thm-73\|Теорема 73]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-74\|Теорема 74]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | [[an.04.09 Radon measures on the real line#^thm-88-2\|Теорема 88₂]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-74\|Теорема 74]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]] | [[an.04.08 Product of measures. Multiple integrals#^thm-73\|Теорема 73]], [[an.04.08 Product of measures. Multiple integrals#^cor-74\|Наслідок]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-74\|Наслідок]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-74\|Теорема 74]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]] | [[an.04.08 Product of measures. Multiple integrals#^thm-16\|Зауваження: інший порядок інтегрування]], [[an.04.08 Product of measures. Multiple integrals#^cor-79-2\|Наслідок 2]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-66\|Теорема 66]], [[an.04.02 Radon measures on a locally compact space#^def-radon\|Міра Радона на локально компактному просторі]], [[an.04.02 Radon measures on a locally compact space#^def-ck\|Простори і]] | [[an.04.08 Product of measures. Multiple integrals#^thm-73\|Теорема 73]], [[an.04.08 Product of measures. Multiple integrals#^thm-16\|Зауваження: інший порядок інтегрування]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]], [[an.04.08 Product of measures. Multiple integrals#^thm-80\|Теорема 80]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-16\|Зауваження: інший порядок інтегрування]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]], [[an.04.08 Product of measures. Multiple integrals#^cor-74\|Наслідок]] | [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-76\|Теорема 76]] | теорема | [[an.04.02 Radon measures on a locally compact space#^thm-local-zero\|Теорема 13]], [[an.04.02 Radon measures on a locally compact space#^thm-support-local\|Теорема 14]], [[an.04.02 Radon measures on a locally compact space#^def-support\|Носій міри]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]], [[an.04.08 Product of measures. Multiple integrals#^lem-77-2\|Лема 2]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-38\|Теорема 38]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]] | [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-2\|Наслідок 2]], [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]], [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]] |
| [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-4\|Теорема 39₄]], [[an.04.04 Lebesgue convergence theorem. The space L1#^prop-lsc\|Властивості напівнеперервних функцій]], [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]], [[an.04.02 Radon measures on a locally compact space#^cor-urysohn\|Наслідки 1, 2]] | [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.08 Product of measures. Multiple integrals#^lem-77-2\|Лема 2]] |
| [[an.04.08 Product of measures. Multiple integrals#^lem-77-2\|Лема 2]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^lem-77-1\|Лема 1]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39-3\|Теорема 39₃]] | [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]] | [[an.04.08 Product of measures. Multiple integrals#^cor-78-1\|Наслідок 1]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-2\|Наслідок 2]], [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-78-1\|Наслідок 1]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^cor-78-2\|Наслідок 2]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-39\|Теорема 39]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^cor-78-3\|Наслідок 3]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | [[an.04.08 Product of measures. Multiple integrals#^cor-78-4\|Наслідок 4]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-78-4\|Наслідок 4]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23-2\|Теорема 23₂]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-3\|Наслідок 3]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-borel\|Борелівські множини універсально вимірні]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^lem-79\|Лема]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.08 Product of measures. Multiple integrals#^thm-78\|Теорема 78]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-45\|Теорема 45]] | [[an.04.08 Product of measures. Multiple integrals#^cor-79-1\|Наслідок 1]], [[an.04.08 Product of measures. Multiple integrals#^cor-79-2\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]] |
| [[an.04.08 Product of measures. Multiple integrals#^lem-79\|Лема]] | теорема | [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-outer-open\|Зовнішня міра відкритої множини]] | [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-79-1\|Наслідок 1]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^cor-79-2\|Наслідок 2]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]], [[an.04.08 Product of measures. Multiple integrals#^cor-74\|Наслідок]] | — |
| [[an.04.08 Product of measures. Multiple integrals#^thm-80\|Теорема 80]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-75\|Теорема 75]], [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]], [[an.04.07 Narrow convergence of Radon measures#^cor-65\|Наслідки 1–2]] | [[an.04.08 Product of measures. Multiple integrals#^cor-80\|Наслідок]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-80\|Наслідок]] | теорема | [[an.04.07 Narrow convergence of Radon measures#^thm-68\|Теорема 68]], [[an.04.08 Product of measures. Multiple integrals#^thm-80\|Теорема 80]] | [[an.04.08 Product of measures. Multiple integrals#^thm-80-2\|Теорема 80₂]] |
| [[an.04.08 Product of measures. Multiple integrals#^thm-80-2\|Теорема 80₂]] | теорема | [[an.04.02 Radon measures on a locally compact space#^cor-decomposable\|Наслідок 8]], [[an.04.08 Product of measures. Multiple integrals#^cor-80\|Наслідок]], [[an.04.07 Narrow convergence of Radon measures#^cor-66\|Наслідки 1–3]] | [[an.04.08 Product of measures. Multiple integrals#^cor-80-2\|Наслідок: одночасне наближення похідних]] |
| [[an.04.08 Product of measures. Multiple integrals#^cor-80-2\|Наслідок: одночасне наближення похідних]] | теорема | [[an.04.08 Product of measures. Multiple integrals#^thm-80-2\|Теорема 80₂]] | — |

## [[an.04.09 Radon measures on the real line\|an.04.09 Особливі властивості мір Радона на прямій]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]] | озн. | [[an.04.05 Multiplying a measure by a function (densities)#^def-base\|Міра з базою]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]] | [[an.04.09 Radon measures on the real line#^thm-81\|Теорема 81]], [[an.04.09 Radon measures on the real line#^def-indefinite\|Означення]], [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] |
| [[an.04.09 Radon measures on the real line#^thm-81\|Теорема 81]] | теорема | [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]] | [[an.04.09 Radon measures on the real line#^thm-82\|Теорема 82]], [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]] |
| [[an.04.09 Radon measures on the real line#^def-indefinite\|Означення]] | озн. | [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]] | [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]], [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]], [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] |
| [[an.04.09 Radon measures on the real line#^thm-82\|Теорема 82]] | теорема | [[an.04.09 Radon measures on the real line#^thm-81\|Теорема 81]] | [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]] |
| [[an.04.09 Radon measures on the real line#^thm-83\|Теорема 83]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.05 Multiplying a measure by a function (densities)#^def-base\|Міра з базою]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]] | [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]] |
| [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]] | теорема | [[an.04.09 Radon measures on the real line#^thm-83\|Теорема 83]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]], [[an.04.01 Riemann integral on the line#^thm-regulated\|Теорема 8]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-23\|Теорема 23]] | [[an.04.09 Radon measures on the real line#^cor-87\|Наслідок]] |
| [[an.04.09 Radon measures on the real line#^def-variation\|Повна варіація]] | озн. | — | [[an.04.09 Radon measures on the real line#^thm-84\|Теорема 84]], [[an.04.09 Radon measures on the real line#^thm-85\|Теорема 85]], [[an.04.09 Radon measures on the real line#^def-length\|Довжина шляху]] |
| [[an.04.09 Radon measures on the real line#^prop-6-2\|Властивості]] | теорема | — | [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] |
| [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] | теорема | [[an.04.09 Radon measures on the real line#^prop-6-2\|Властивості]] | [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]], [[an.04.09 Radon measures on the real line#^thm-86\|Теорема 86]], [[an.04.09 Radon measures on the real line#^cor-86\|Наслідок]], [[an.04.09 Radon measures on the real line#^thm-length\|Властивості довжини]] |
| [[an.04.09 Radon measures on the real line#^thm-84\|Теорема 84]] | теорема | [[an.04.09 Radon measures on the real line#^def-variation\|Повна варіація]], [[an.03.02 Real functions of a real variable. One-sided continuity#^def-regulated\|Правильна функція]] | — |
| [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]] | теорема | [[an.04.09 Radon measures on the real line#^lem-1\|Лема 1]], [[an.04.09 Radon measures on the real line#^lem-2\|Лема 2]], [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] | [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]] |
| [[an.04.09 Radon measures on the real line#^lem-1\|Лема 1]] | теорема | — | [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]], [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]] |
| [[an.04.09 Radon measures on the real line#^lem-2\|Лема 2]] | теорема | — | [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]] |
| [[an.04.09 Radon measures on the real line#^thm-85\|Теорема 85]] | теорема | [[an.04.09 Radon measures on the real line#^def-variation\|Повна варіація]] | — |
| [[an.04.09 Radon measures on the real line#^thm-86\|Теорема 86]] | теорема | [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] | [[an.04.09 Radon measures on the real line#^cor-86\|Наслідок]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^def-length\|Довжина шляху]] |
| [[an.04.09 Radon measures on the real line#^cor-86\|Наслідок]] | теорема | [[an.04.09 Radon measures on the real line#^thm-86\|Теорема 86]], [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] | — |
| [[an.04.09 Radon measures on the real line#^def-local-bv\|Локально обмежена варіація]] | озн. | — | [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]] |
| [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]] | теорема | [[an.04.09 Radon measures on the real line#^def-indefinite\|Означення]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-32\|Теорема 32]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.09 Radon measures on the real line#^lem-1\|Лема 1]] | [[an.04.09 Radon measures on the real line#^cor-87\|Наслідок]], [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^cor-98\|Наслідок]] |
| [[an.04.09 Radon measures on the real line#^cor-87\|Наслідок]] | теорема | [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]], [[an.04.09 Radon measures on the real line#^cor-83\|Наслідки 1–2]] | [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]] |
| [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]] | теорема | [[an.04.09 Radon measures on the real line#^thm-86\|Теорема 86]], [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]], [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.02 Radon measures on a locally compact space#^def-majorant\|Абсолютна мажоранта]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] | [[an.04.09 Radon measures on the real line#^cor-88\|Наслідок]], [[an.04.09 Radon measures on the real line#^cor-98\|Наслідок]], [[an.06.06 Integration of forms on an oriented manifold#^thm-36\|Теорема 36]] |
| [[an.04.09 Radon measures on the real line#^cor-88\|Наслідок]] | теорема | [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]] | [[an.04.09 Radon measures on the real line#^cor-90-1\|Наслідок 1 теореми 90]] |
| [[an.04.09 Radon measures on the real line#^def-length\|Довжина шляху]] | озн. | [[an.04.09 Radon measures on the real line#^def-variation\|Повна варіація]], [[an.04.09 Radon measures on the real line#^thm-86\|Теорема 86]] | [[an.06.06 Integration of forms on an oriented manifold#^thm-36\|Теорема 36]], [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]] |
| [[an.04.09 Radon measures on the real line#^thm-length\|Властивості довжини]] | теорема | [[an.04.09 Radon measures on the real line#^thm-83-2\|Теорема 83₂]] | — |
| [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]] | озн. | [[an.04.09 Radon measures on the real line#^def-local-bv\|Локально обмежена варіація]], [[an.04.09 Radon measures on the real line#^thm-84-2\|Теорема 84₂]] | [[an.04.09 Radon measures on the real line#^thm-88-2\|Теорема 88₂]], [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^cor-90-2\|Наслідок 2 теореми 90]] |
| [[an.04.09 Radon measures on the real line#^thm-88-2\|Теорема 88₂]] | теорема | [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]], [[an.04.08 Product of measures. Multiple integrals#^thm-73\|Теорема 73]] | — |
| [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]] | теорема | [[an.04.09 Radon measures on the real line#^def-indefinite\|Означення]], [[an.04.09 Radon measures on the real line#^thm-81\|Теорема 81]] | [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.04.09 Radon measures on the real line#^thm-90\|Теорема 90]], [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]], [[an.04.09 Radon measures on the real line#^cor-97\|Наслідки 1–2 теореми 97]], [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]], [[an.04.11 Functions defined by series or integrals#^thm-leibniz\|Формула Лейбніца]] |
| [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]] | теорема | [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]], [[an.04.09 Radon measures on the real line#^thm-82\|Теорема 82]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]] | [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]], [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]], [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]], [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]] |
| [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]] | теорема | [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]], [[an.04.09 Radon measures on the real line#^cor-87\|Наслідок]], [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]] | [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]] |
| [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]] | теорема | [[an.04.09 Radon measures on the real line#^cor-89-2\|Наслідок 2]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]] | [[an.04.09 Radon measures on the real line#^cor-90-2\|Наслідок 2 теореми 90]] |
| [[an.04.09 Radon measures on the real line#^thm-90\|Теорема 90]] | теорема | [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]] | [[an.04.09 Radon measures on the real line#^cor-90-1\|Наслідок 1 теореми 90]], [[an.04.09 Radon measures on the real line#^cor-90-2\|Наслідок 2 теореми 90]] |
| [[an.04.09 Radon measures on the real line#^cor-90-1\|Наслідок 1 теореми 90]] | теорема | [[an.03.05 Mean value inequality#^cor-lipschitz\|Наслідок 2]], [[an.04.09 Radon measures on the real line#^thm-90\|Теорема 90]], [[an.04.09 Radon measures on the real line#^cor-88\|Наслідок]] | — |
| [[an.04.09 Radon measures on the real line#^cor-90-2\|Наслідок 2 теореми 90]] | теорема | [[an.04.09 Radon measures on the real line#^def-abscissa\|Невласний шлях; криволінійна абсциса]], [[an.04.09 Radon measures on the real line#^thm-90\|Теорема 90]], [[an.04.09 Radon measures on the real line#^thm-89-2\|Теорема 89₂]] | — |
| [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]] | теорема | [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-polynomial\|Теорема 22]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.08 Product of measures. Multiple integrals#^thm-16\|Зауваження: інший порядок інтегрування]] | [[an.04.09 Radon measures on the real line#^cor-91-1\|Наслідок 1 теореми 91]] |
| [[an.04.09 Radon measures on the real line#^cor-91-1\|Наслідок 1 теореми 91]] | теорема | [[an.04.09 Radon measures on the real line#^thm-91\|Теорема 91]] | [[an.04.09 Radon measures on the real line#^cor-91-2\|Наслідок 2]] |
| [[an.04.09 Radon measures on the real line#^cor-91-2\|Наслідок 2]] | теорема | [[an.04.09 Radon measures on the real line#^cor-91-1\|Наслідок 1 теореми 91]] | [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]], [[an.04.11 Functions defined by series or integrals#^thm-119\|Теорема 119]], [[an.04.11 Functions defined by series or integrals#^thm-120\|Теорема 120]] |
| [[an.04.09 Radon measures on the real line#^cor-91-3\|Наслідок 3]] | теорема | [[an.04.09 Radon measures on the real line#^cor-91-2\|Наслідок 2]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-lagrange\|Теорема 20A]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-bound\|Теорема 20]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-peano\|Теорема 21]] | — |
| [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]] | теорема | [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-52-54\|Теореми 52–53–54]], [[an.04.05 Multiplying a measure by a function (densities)#^cor-51\|Наслідок]], [[an.04.08 Product of measures. Multiple integrals#^thm-79\|Теорема 79]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]] | [[an.04.09 Radon measures on the real line#^thm-98\|Теорема 98]] |
| [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]] | теорема | [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]], [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]], [[an.04.09 Radon measures on the real line#^thm-100\|Теорема 100]] |
| [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]] | теорема | [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.02.10 Supplement general topology of connected spaces#^thm-monotone-inverse\|Теорема 37]] | [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]] |
| [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]] | теорема | [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]], [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | [[an.04.09 Radon measures on the real line#^thm-99\|Теорема 99]] |
| [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] | озн. | [[an.04.09 Radon measures on the real line#^def-indefinite\|Означення]], [[an.04.09 Radon measures on the real line#^def-symbol\|Означення]] | [[an.04.09 Radon measures on the real line#^thm-98\|Теорема 98]], [[an.04.09 Radon measures on the real line#^thm-99\|Теорема 99]], [[an.04.09 Radon measures on the real line#^def-pv\|Головне значення]], [[an.04.11 Functions defined by series or integrals#^def-uniform-improper\|Рівномірна збіжність невласного інтеграла]] |
| [[an.04.09 Radon measures on the real line#^thm-97\|Теорема 97]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | [[an.04.09 Radon measures on the real line#^cor-97\|Наслідки 1–2 теореми 97]] |
| [[an.04.09 Radon measures on the real line#^cor-97\|Наслідки 1–2 теореми 97]] | теорема | [[an.04.09 Radon measures on the real line#^thm-97\|Теорема 97]], [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]] | [[an.04.09 Radon measures on the real line#^thm-101\|Теорема 101]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-4\|Наслідки 3–4 теореми 108]] |
| [[an.04.09 Radon measures on the real line#^thm-98\|Теорема 98]] | теорема | [[an.04.09 Radon measures on the real line#^thm-92\|Теорема 92]], [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] | [[an.04.09 Radon measures on the real line#^cor-98\|Наслідок]] |
| [[an.04.09 Radon measures on the real line#^cor-98\|Наслідок]] | теорема | [[an.04.09 Radon measures on the real line#^thm-98\|Теорема 98]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^thm-87\|Теорема 87]] | [[an.04.11 Functions defined by series or integrals#^thm-118\|Теорема 118]] |
| [[an.04.09 Radon measures on the real line#^thm-99\|Теорема 99]] | теорема | [[an.04.09 Radon measures on the real line#^cor-94\|Наслідки 1–2]], [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] | — |
| [[an.04.09 Radon measures on the real line#^def-pv\|Головне значення]] | озн. | [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]] | [[an.04.09 Radon measures on the real line#^thm-100\|Теорема 100]] |
| [[an.04.09 Radon measures on the real line#^thm-100\|Теорема 100]] | теорема | [[an.04.09 Radon measures on the real line#^def-pv\|Головне значення]], [[an.04.09 Radon measures on the real line#^thm-93\|Теорема 93]] | [[an.04.09 Radon measures on the real line#^thm-101\|Теорема 101]] |
| [[an.04.09 Radon measures on the real line#^thm-101\|Теорема 101]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.09 Radon measures on the real line#^cor-97\|Наслідки 1–2 теореми 97]], [[an.04.09 Radon measures on the real line#^thm-100\|Теорема 100]] | — |

## [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables\|an.04.10 Кратні інтеграли в ℝⁿ. Довжини, площі, об'єми. Заміна змінних]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]] | теорема | [[an.04.09 Radon measures on the real line#^thm-94\|Теорема 94]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.03.04 Chain rule#^cor-jacobian-det\|Наслідок 3]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]], [[an.06.04 Coboundary (exterior derivative)#^thm-volume\|Механічний зміст дивергенції]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.06 Image (push-forward) of a measure#^def-image\|Образ міри]], [[an.04.06 Image (push-forward) of a measure#^def-notation\|Позначення]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103\|Теорема 103]], [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-3\|Наслідки 3–4]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-polar\|Полярні координати]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-spherical\|Сферичні координати]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2\|Наслідок 2 теореми 102₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-106\|Теорема 106]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-3\|Наслідки 3–4]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^def-measurable\|Вимірна множина]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-6\|Наслідок 6]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-3\|Наслідки 3–4]], [[an.04.08 Product of measures. Multiple integrals#^cor-78-3\|Наслідок 3]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5-2\|Наслідок 5₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-105\|Теорема 105]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5-2\|Наслідок 5₂]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103-2\|Теорема 103₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-volume-form\|Фундаментальна -форма; мішаний добуток]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-6\|Наслідок 6]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-3\|Наслідки 3–4]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-polar\|Полярні координати]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-spherical\|Сферичні координати]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-1\|Наслідок 1 теореми 102₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2\|Наслідок 2 теореми 102₂]], [[an.06.08 Applications of forms to algebraic topology#^thm-57\|Теореми 56 і 57]], [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-1\|Наслідок 1 теореми 102₂]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]], [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]], [[an.03.09 Differentiable manifolds#^def-ck-map\|Відображення класу між многовидами]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-2\|Наслідок 2 теореми 102₂]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.06 Image (push-forward) of a measure#^def-proper\|Означення]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-36\|Теорема 36]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103\|Теорема 103]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103-2\|Теорема 103₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-n-area\|-мірна площа в лінійному многовиді]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103-2\|Теорема 103₂]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5-2\|Наслідок 5₂]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103\|Теорема 103]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-n-area\|-мірна площа в лінійному многовиді]] | озн. | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103\|Теорема 103]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-105\|Теорема 105]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-surface-area\|Площа параметричного многовиду]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-n-area\|-мірна площа в лінійному многовиді]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5-2\|Наслідок 5₂]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-hadamard\|Наслідки 1–2]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-hadamard\|Наслідки 1–2]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-105\|Теорема 105]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5\|Наслідок 5]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-n-area\|-мірна площа в лінійному многовиді]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-solid-angle\|Формула тілесного кута]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-surface-area\|Площа параметричного многовиду]] | озн. | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-n-area\|-мірна площа в лінійному многовиді]], [[an.03.09 Differentiable manifolds#^def-parametric-manifold\|Параметричний многовид]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-106\|Теорема 106]], [[an.06.07 Stokes' formula#^def-projection\|Регулярність відносно проєкції]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-106\|Теорема 106]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-surface-area\|Площа параметричного многовиду]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.03.04 Chain rule#^cor-jacobian-det\|Наслідок 3]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-106\|Теорема 106]], [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures\|Теорема 17]], [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]], [[an.03.09 Differentiable manifolds#^def-abstract\|Абстрактний многовид]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-solid-angle\|Тілесний кут]], [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2-1\|Наслідок 1 теореми 102₂]], [[an.02.07 Compact spaces. Elementary properties#^thm-finite-dim-compact\|Теорема 23]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-solid-angle\|Формула тілесного кута]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]], [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-solid-angle\|Тілесний кут]] | озн. | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-solid-angle\|Формула тілесного кута]], [[an.06.08 Applications of forms to algebraic topology#^def-solid-angle\|Тілесний кут]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-solid-angle\|Формула тілесного кута]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-solid-angle\|Тілесний кут]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-105\|Теорема 105]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]] | — |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-2\|Наслідок 2]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-108\|Теорема 108]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]], [[an.04.06 Image (push-forward) of a measure#^thm-60\|Теорема 60]], [[an.04.05 Multiplying a measure by a function (densities)#^thm-51\|Теорема 51]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-4\|Наслідки 3–4 теореми 108]] |
| [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-4\|Наслідки 3–4 теореми 108]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-108-2\|Наслідки 1–2 теореми 108]], [[an.04.09 Radon measures on the real line#^cor-97\|Наслідки 1–2 теореми 97]] | — |

## [[an.04.11 Functions defined by series or integrals\|an.04.11 Функції, задані рядами або інтегралами]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.04.11 Functions defined by series or integrals#^thm-110\|Теорема 110]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | — |
| [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]] | теорема | [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-locally-uniform\|Локально рівномірна збіжність]] | [[an.04.11 Functions defined by series or integrals#^cor-111\|Наслідки 1–2]], [[an.04.11 Functions defined by series or integrals#^thm-112\|Теорема 112]], [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]] |
| [[an.04.11 Functions defined by series or integrals#^cor-111\|Наслідки 1–2]] | теорема | [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-bilinear-space\|Теорема 53]] | [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] |
| [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]] | твердж. | [[an.03.04 Chain rule#^thm-chain\|Теорема 11]], [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]] | [[an.04.11 Functions defined by series or integrals#^thm-112\|Теорема 112]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-exp\|Наслідок 4]] |
| [[an.04.11 Functions defined by series or integrals#^thm-112\|Теорема 112]] | теорема | [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.02.16 Infinite products of numbers and functions#^def-product\|Збіжний добуток]], [[an.02.16 Infinite products of numbers and functions#^prop-locally-uniform-product\|Локально рівномірна збіжність добутку]] | — |
| [[an.04.11 Functions defined by series or integrals#^thm-114\|Теорема 114]] | теорема | [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] |
| [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | теорема | [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]], [[an.04.11 Functions defined by series or integrals#^thm-114\|Теорема 114]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]] | [[an.04.11 Functions defined by series or integrals#^thm-leibniz\|Формула Лейбніца]], [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]], [[an.04.11 Functions defined by series or integrals#^thm-118\|Теорема 118]], [[an.04.11 Functions defined by series or integrals#^thm-119\|Теорема 119]], [[an.04.11 Functions defined by series or integrals#^thm-120\|Теорема 120]], [[an.06.04 Coboundary (exterior derivative)#^thm-volume\|Механічний зміст дивергенції]], [[an.06.04 Coboundary (exterior derivative)#^thm-19\|Теорема 19]], [[an.06.04 Coboundary (exterior derivative)#^prop-cone\|Зіркові області]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]] |
| [[an.04.11 Functions defined by series or integrals#^thm-leibniz\|Формула Лейбніца]] | теорема | [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.04.09 Radon measures on the real line#^thm-89\|Теорема 89]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | — |
| [[an.04.11 Functions defined by series or integrals#^def-uniform-improper\|Рівномірна збіжність невласного інтеграла]] | озн. | [[an.04.09 Radon measures on the real line#^def-improper\|Невласний інтеграл]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^def-uniform\|Рівномірна збіжність]] | [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]] |
| [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]] | теорема | [[an.04.11 Functions defined by series or integrals#^def-uniform-improper\|Рівномірна збіжність невласного інтеграла]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-continuity-limit\|Теорема 65]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]] | [[an.04.11 Functions defined by series or integrals#^thm-118\|Теорема 118]] |
| [[an.04.11 Functions defined by series or integrals#^thm-118\|Теорема 118]] | теорема | [[an.04.11 Functions defined by series or integrals#^thm-116-117\|Теореми 116–117]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]], [[an.04.09 Radon measures on the real line#^cor-98\|Наслідок]], [[an.04.04 Lebesgue convergence theorem. The space L1#^thm-35\|Теорема 35]] | — |
| [[an.04.11 Functions defined by series or integrals#^thm-119\|Теорема 119]] | теорема | [[an.04.09 Radon measures on the real line#^cor-91-2\|Наслідок 2]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | [[an.04.11 Functions defined by series or integrals#^cor-119\|Наслідки 1–2]] |
| [[an.04.11 Functions defined by series or integrals#^cor-119\|Наслідки 1–2]] | теорема | [[an.04.11 Functions defined by series or integrals#^thm-119\|Теорема 119]], [[an.03.09 Differentiable manifolds#^cor-hypersurface\|Наслідок 1 теореми 33₂]], [[an.03.07 Taylor's formula. Maxima and minima#^thm-faa-di-bruno\|Теорема 21₃]] | — |
| [[an.04.11 Functions defined by series or integrals#^thm-120\|Теорема 120]] | теорема | [[an.04.09 Radon measures on the real line#^cor-91-2\|Наслідок 2]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | — |

## [[an.05.01 Setting of the problem\|an.05.01 Постановка задачі]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]] | озн. | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]], [[an.02.03 Continuous maps. Homeomorphisms#^def-continuity\|Неперервність у точці]] | [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]], [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]], [[an.05.01 Setting of the problem#^def-regular\|Регулярне рівняння]], [[an.05.01 Setting of the problem#^def-cauchy-condition\|Умова Коші]], [[an.05.02 Existence and uniqueness theorems#^def-safety\|Інтервал і куля безпеки]], [[an.05.02 Existence and uniqueness theorems#^def-lipschitz\|Локальна умова Ліпшиця за]], [[an.05.02 Existence and uniqueness theorems#^thm-3\|Теорема 3]], [[an.05.02 Existence and uniqueness theorems#^def-first-integral\|Перший інтеграл]], [[an.05.03 Linear differential equations#^def-linear-ode\|Лінійне рівняння]] |
| [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]] | твердж. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.02.03 Continuous maps. Homeomorphisms#^thm-composition\|Теорема 10]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]], [[an.05.02 Existence and uniqueness theorems#^thm-8\|Теорема 8]] |
| [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]] | теорема | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]], [[an.03.06 Higher-order derivatives#^def-second\|Друга похідна]] | [[an.05.01 Setting of the problem#^def-regular\|Регулярне рівняння]], [[an.05.01 Setting of the problem#^def-cauchy-condition\|Умова Коші]] |
| [[an.05.01 Setting of the problem#^def-regular\|Регулярне рівняння]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]] | — |
| [[an.05.01 Setting of the problem#^def-cauchy-condition\|Умова Коші]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.05.01 Setting of the problem#^thm-reduction\|Зведення до першого порядку]] | [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]] |
| [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]] | твердж. | [[an.02.13 Normed vector spaces and Banach spaces#^def-banach\|Банахів простір]], [[an.05.01 Setting of the problem#^def-cauchy-condition\|Умова Коші]], [[an.04.09 Radon measures on the real line#^cor-89-1\|Наслідок 1]], [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]] | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] |

## [[an.05.02 Existence and uniqueness theorems\|an.05.02 Теореми існування та єдиності]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.05.02 Existence and uniqueness theorems#^def-safety\|Інтервал і куля безпеки]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]] | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] |
| [[an.05.02 Existence and uniqueness theorems#^def-lipschitz\|Локальна умова Ліпшиця за]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]] | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] | теорема | [[an.05.02 Existence and uniqueness theorems#^def-safety\|Інтервал і куля безпеки]], [[an.05.02 Existence and uniqueness theorems#^def-lipschitz\|Локальна умова Ліпшиця за]], [[an.05.01 Setting of the problem#^prop-integral\|Інтегральна форма]], [[an.02.12 Fixed-point theorem#^thm-iterate\|Зауваження 2°]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]] | [[an.05.02 Existence and uniqueness theorems#^prop-picard\|Швидкість збіжності]], [[an.05.02 Existence and uniqueness theorems#^thm-volterra\|Теорема 1₂]], [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]], [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]], [[an.05.02 Existence and uniqueness theorems#^thm-5\|Теорема 5]], [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]], [[an.05.02 Existence and uniqueness theorems#^cor-invariant\|Наслідок]] |
| [[an.05.02 Existence and uniqueness theorems#^prop-picard\|Швидкість збіжності]] | твердж. | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] | — |
| [[an.05.02 Existence and uniqueness theorems#^thm-volterra\|Теорема 1₂]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]] | — |
| [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] | [[an.05.02 Existence and uniqueness theorems#^cor-maximal\|Наслідок. Максимальний інтервал]], [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]], [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]], [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]] |
| [[an.05.02 Existence and uniqueness theorems#^cor-maximal\|Наслідок. Максимальний інтервал]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]], [[an.03.05 Mean value inequality#^thm-limit-derivative\|Теорема 14]] | — |
| [[an.05.02 Existence and uniqueness theorems#^thm-3\|Теорема 3]] | теорема | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.03.03 Derivative of a map between affine spaces#^def-derivative-vector\|Похідний вектор]] | [[an.05.02 Existence and uniqueness theorems#^thm-gronwall\|Оцінка при лінійному рості]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-gronwall\|Оцінка при лінійному рості]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-3\|Теорема 3]] | [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]], [[an.05.02 Existence and uniqueness theorems#^thm-6\|Теорема 6]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]], [[an.05.02 Existence and uniqueness theorems#^thm-gronwall\|Оцінка при лінійному рості]] | [[an.05.02 Existence and uniqueness theorems#^thm-6\|Теорема 6]], [[an.05.03 Linear differential equations#^thm-9\|Теорема 9]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-5\|Теорема 5]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.02.12 Fixed-point theorem#^thm-parameter\|Теорема 46₂]] | [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-6\|Теорема 6]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]], [[an.05.02 Existence and uniqueness theorems#^thm-gronwall\|Оцінка при лінійному рості]] | [[an.05.03 Linear differential equations#^def-resolvent\|Резольвента]] |
| [[an.05.02 Existence and uniqueness theorems#^thm-8\|Теорема 8]] | теорема | [[an.05.01 Setting of the problem#^prop-c1\|Розв'язок належить до]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | [[an.05.03 Linear differential equations#^thm-9\|Теорема 9]] |
| [[an.05.02 Existence and uniqueness theorems#^def-first-integral\|Перший інтеграл]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]] | — |
| [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]], [[an.05.02 Existence and uniqueness theorems#^thm-5\|Теорема 5]], [[an.03.09 Differentiable manifolds#^thm-left-inverse\|Теорема 33]] | [[an.05.02 Existence and uniqueness theorems#^cor-invariant\|Наслідок]] |
| [[an.05.02 Existence and uniqueness theorems#^cor-invariant\|Наслідок]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-manifold\|Теорема 8₂]], [[an.05.02 Existence and uniqueness theorems#^thm-1\|Теорема 1]], [[an.02.09 Connected spaces#^thm-intervals\|Теорема 32]] | — |

## [[an.05.03 Linear differential equations\|an.05.03 Лінійні диференціальні рівняння]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.05.03 Linear differential equations#^def-linear-ode\|Лінійне рівняння]] | озн. | [[an.05.01 Setting of the problem#^def-ode\|Диференціальне рівняння і розв'язок]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-operator-space\|Теорема 48]] | [[an.05.03 Linear differential equations#^prop-reduction\|Зниження порядку]], [[an.05.04 Linear equations with constant coefficients#^def-char\|Характеристичний многочлен рівняння]] |
| [[an.05.03 Linear differential equations#^thm-9\|Теорема 9]] | теорема | [[an.05.02 Existence and uniqueness theorems#^thm-4\|Теорема 4]], [[an.05.02 Existence and uniqueness theorems#^thm-8\|Теорема 8]] | [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]], [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]] |
| [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]] | теорема | [[an.05.03 Linear differential equations#^thm-9\|Теорема 9]], [[an.03.03 Derivative of a map between affine spaces#^thm-linearity\|Теорема 8₃]] | [[an.05.03 Linear differential equations#^cor-10\|Наслідки 1–2]], [[an.05.03 Linear differential equations#^def-resolvent\|Резольвента]], [[an.05.03 Linear differential equations#^thm-14\|Теорема 14]] |
| [[an.05.03 Linear differential equations#^cor-10\|Наслідки 1–2]] | теорема | [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | [[an.05.04 Linear equations with constant coefficients#^thm-18\|Теорема 18 і наслідок]] |
| [[an.05.03 Linear differential equations#^prop-reduction\|Зниження порядку]] | твердж. | [[an.05.03 Linear differential equations#^def-linear-ode\|Лінійне рівняння]] | — |
| [[an.05.03 Linear differential equations#^def-resolvent\|Резольвента]] | озн. | [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]], [[an.05.02 Existence and uniqueness theorems#^thm-6\|Теорема 6]] | [[an.05.03 Linear differential equations#^thm-11\|Теорема 11]] |
| [[an.05.03 Linear differential equations#^thm-11\|Теорема 11]] | теорема | [[an.05.03 Linear differential equations#^def-resolvent\|Резольвента]] | [[an.05.03 Linear differential equations#^thm-13\|Теорема 13]], [[an.05.03 Linear differential equations#^prop-floquet\|Монодромія]] |
| [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]] | теорема | [[an.05.03 Linear differential equations#^thm-9\|Теорема 9]], [[an.02.13 Normed vector spaces and Banach spaces#^thm-L-complete\|Теорема 50]] | [[an.05.03 Linear differential equations#^thm-13\|Теорема 13]], [[an.05.03 Linear differential equations#^thm-liouville\|Формула Ліувілля — Остроградського]], [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]], [[an.05.03 Linear differential equations#^prop-floquet\|Монодромія]], [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] |
| [[an.05.03 Linear differential equations#^thm-13\|Теорема 13]] | теорема | [[an.05.03 Linear differential equations#^thm-11\|Теорема 11]], [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]] | [[an.05.03 Linear differential equations#^prop-adjoint\|Чутливість назад у часі]] |
| [[an.05.03 Linear differential equations#^thm-liouville\|Формула Ліувілля — Остроградського]] | теорема | [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]], [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]] | — |
| [[an.05.03 Linear differential equations#^thm-14\|Теорема 14]] | теорема | [[an.05.03 Linear differential equations#^thm-10\|Теорема 10]] | — |
| [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]] | теорема | [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]], [[an.03.04 Chain rule#^thm-bilinear-comp\|Теорема 12]], [[an.04.01 Riemann integral on the line#^thm-linear-map\|Теорема 6]] | [[an.05.03 Linear differential equations#^thm-green\|Одна функція замість резольвенти]], [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]], [[an.05.03 Linear differential equations#^prop-adjoint\|Чутливість назад у часі]], [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] |
| [[an.05.03 Linear differential equations#^thm-green\|Одна функція замість резольвенти]] | теорема | [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]] | [[an.05.04 Linear equations with constant coefficients#^thm-19\|Теорема 19]] |
| [[an.05.03 Linear differential equations#^prop-floquet\|Монодромія]] | твердж. | [[an.05.03 Linear differential equations#^thm-11\|Теорема 11]], [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]] | — |
| [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]] | теорема | [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]], [[an.03.08 Implicit function theorem#^thm-implicit\|Теорема 28]], [[an.03.11 Calculus of variations#^thm-superposition\|Теорема 42]], [[an.05.02 Existence and uniqueness theorems#^thm-2\|Теорема 2]] | [[an.05.03 Linear differential equations#^prop-adjoint\|Чутливість назад у часі]] |
| [[an.05.03 Linear differential equations#^prop-adjoint\|Чутливість назад у часі]] | твердж. | [[an.05.03 Linear differential equations#^thm-15-2\|Теорема 15₂]], [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]], [[an.05.03 Linear differential equations#^thm-13\|Теорема 13]] | — |

## [[an.05.04 Linear equations with constant coefficients\|an.05.04 Лінійні рівняння зі сталими коефіцієнтами]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] | теорема | [[an.02.14 Series in normed spaces#^thm-bilinear-series\|Теорема 61]], [[an.04.11 Functions defined by series or integrals#^cor-111\|Наслідки 1–2]], [[an.05.03 Linear differential equations#^thm-12\|Теорема 12]], [[an.05.03 Linear differential equations#^thm-15\|Теорема 15]], [[al.06.05 Functions of a linear operator#^thm-4\|Теорема 4 і група]] | [[an.05.04 Linear equations with constant coefficients#^thm-17\|Теорема 17]], [[an.05.04 Linear equations with constant coefficients#^thm-19\|Теорема 19]] |
| [[an.05.04 Linear equations with constant coefficients#^thm-17\|Теорема 17]] | теорема | [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]], [[al.06.04 Jordan normal form#^thm-1\|Теорема 1]], [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]] | [[an.05.04 Linear equations with constant coefficients#^thm-21\|Теорема 21]] |
| [[an.05.04 Linear equations with constant coefficients#^def-char\|Характеристичний многочлен рівняння]] | озн. | [[an.02.08 Continuous functions on compact spaces#^thm-dalembert\|Теорема 30]], [[an.05.03 Linear differential equations#^def-linear-ode\|Лінійне рівняння]] | [[an.05.04 Linear equations with constant coefficients#^thm-18\|Теорема 18 і наслідок]] |
| [[an.05.04 Linear equations with constant coefficients#^thm-18\|Теорема 18 і наслідок]] | теорема | [[an.05.04 Linear equations with constant coefficients#^def-char\|Характеристичний многочлен рівняння]], [[an.05.03 Linear differential equations#^cor-10\|Наслідки 1–2]] | [[an.05.04 Linear equations with constant coefficients#^thm-20\|Теорема 20]], [[an.05.04 Linear equations with constant coefficients#^thm-21\|Теорема 21]] |
| [[an.05.04 Linear equations with constant coefficients#^thm-19\|Теорема 19]] | теорема | [[an.05.03 Linear differential equations#^thm-green\|Одна функція замість резольвенти]], [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]] | — |
| [[an.05.04 Linear equations with constant coefficients#^thm-20\|Теорема 20]] | теорема | [[an.05.04 Linear equations with constant coefficients#^thm-18\|Теорема 18 і наслідок]], [[al.03.10 The field of rational functions#^thm-partial\|Теорема 1]] | — |
| [[an.05.04 Linear equations with constant coefficients#^thm-21\|Теорема 21]] | теорема | [[an.05.04 Linear equations with constant coefficients#^thm-17\|Теорема 17]], [[an.05.04 Linear equations with constant coefficients#^thm-18\|Теорема 18 і наслідок]] | [[an.05.04 Linear equations with constant coefficients#^cor-21\|Наслідок]] |
| [[an.05.04 Linear equations with constant coefficients#^cor-21\|Наслідок]] | теорема | [[an.05.04 Linear equations with constant coefficients#^thm-21\|Теорема 21]] | [[an.05.04 Linear equations with constant coefficients#^prop-modes\|Малі коливання]] |
| [[an.05.04 Linear equations with constant coefficients#^prop-modes\|Малі коливання]] | твердж. | [[an.05.04 Linear equations with constant coefficients#^cor-21\|Наслідок]] | — |

## [[an.06.01 Alternating multilinear maps\|an.06.01 Мультилінійні альтернуючі відображення]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.01 Alternating multilinear maps#^thm-1\|Теорема 1]] | теорема | [[al.04.06 Homomorphisms#^thm-sign\|Приклад 6: — гомоморфізм]], [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[an.06.01 Alternating multilinear maps#^def-antisymmetric\|Дія перестановки, симетричність]] |
| [[an.06.01 Alternating multilinear maps#^def-antisymmetric\|Дія перестановки, симетричність]] | озн. | [[an.06.01 Alternating multilinear maps#^thm-1\|Теорема 1]] | [[an.06.01 Alternating multilinear maps#^thm-2\|Теорема 2]], [[an.06.01 Alternating multilinear maps#^def-form\|Альтернуюче відображення; зовнішня форма]] |
| [[an.06.01 Alternating multilinear maps#^thm-2\|Теорема 2]] | теорема | [[an.06.01 Alternating multilinear maps#^def-antisymmetric\|Дія перестановки, симетричність]] | [[an.06.01 Alternating multilinear maps#^thm-4\|Теорема 4]], [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]], [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]] |
| [[an.06.01 Alternating multilinear maps#^def-form\|Альтернуюче відображення; зовнішня форма]] | озн. | [[an.06.01 Alternating multilinear maps#^def-antisymmetric\|Дія перестановки, симетричність]], [[al.08.04 The Grassmann algebra#^def-skew\|Кососиметричне полілінійне відображення]] | [[an.06.01 Alternating multilinear maps#^thm-3\|Теорема 3]], [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]] |
| [[an.06.01 Alternating multilinear maps#^thm-3\|Теорема 3]] | теорема | [[an.06.01 Alternating multilinear maps#^def-form\|Альтернуюче відображення; зовнішня форма]] | [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]], [[an.06.01 Alternating multilinear maps#^cor-8\|Наслідки теореми 8]] |
| [[an.06.01 Alternating multilinear maps#^thm-4\|Теорема 4]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-2\|Теорема 2]], [[al.02.04 Determinants#^def-determinant\|Означення 3]] | [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]], [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]] |
| [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-3\|Теорема 3]], [[an.06.01 Alternating multilinear maps#^thm-4\|Теорема 4]] | [[an.06.01 Alternating multilinear maps#^cor-5\|Наслідки 1–3]], [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]], [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]] |
| [[an.06.01 Alternating multilinear maps#^cor-5\|Наслідки 1–3]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]] |
| [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]] | озн. | [[an.06.01 Alternating multilinear maps#^thm-2\|Теорема 2]], [[an.06.01 Alternating multilinear maps#^thm-4\|Теорема 4]] | [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]], [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]], [[an.06.01 Alternating multilinear maps#^thm-9\|Теорема 9]], [[an.06.01 Alternating multilinear maps#^def-wedge-b\|Добуток відносно білінійного відображення]], [[an.06.03 Differential forms on an affine space#^def-wedge-forms\|Зовнішній добуток форм]] |
| [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]], [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]] | [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha\|Форма, що відповідає векторам]] |
| [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]], [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]], [[al.08.04 The Grassmann algebra#^thm-super\|Суперкомутативність]] | [[an.06.01 Alternating multilinear maps#^cor-8\|Наслідки теореми 8]], [[an.06.03 Differential forms on an affine space#^def-wedge-forms\|Зовнішній добуток форм]] |
| [[an.06.01 Alternating multilinear maps#^cor-8\|Наслідки теореми 8]] | теорема | [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]], [[an.06.01 Alternating multilinear maps#^thm-3\|Теорема 3]] | [[an.06.01 Alternating multilinear maps#^thm-9\|Теорема 9]] |
| [[an.06.01 Alternating multilinear maps#^thm-9\|Теорема 9]] | теорема | [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]], [[an.06.01 Alternating multilinear maps#^cor-8\|Наслідки теореми 8]], [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]] | [[an.06.03 Differential forms on an affine space#^thm-13\|Теорема 13]] |
| [[an.06.01 Alternating multilinear maps#^def-wedge-b\|Добуток відносно білінійного відображення]] | озн. | [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]] | — |

## [[an.06.02 Orientation of a finite-dimensional real vector space\|an.06.02 Орієнтація скінченновимірного простору над ℝ]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]] | озн. | [[al.02.04 Determinants#^thm-product\|Теорема 6]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-two-classes\|Класів рівно два]], [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]], [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]] |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-two-classes\|Класів рівно два]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]] | — |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]] | теорема | [[an.06.01 Alternating multilinear maps#^cor-5\|Наслідки 1–3]], [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-10\|Теорема 10]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-volume-form\|Фундаментальна -форма; мішаний добуток]], [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]] |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-10\|Теорема 10]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^rem-jacobian\|Зауваження]], [[an.06.05 Orientation of differentiable manifolds#^thm-24\|Теорема 24]] |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^rem-jacobian\|Зауваження]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-10\|Теорема 10]], [[an.03.03 Derivative of a map between affine spaces#^def-jacobian\|Частинні похідні, матриця Якобі, якобіан]] | — |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^def-volume-form\|Фундаментальна -форма; мішаний добуток]] | озн. | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-5-2\|Наслідок 5₂]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha\|Форма, що відповідає векторам]] |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha\|Форма, що відповідає векторам]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^def-volume-form\|Фундаментальна -форма; мішаний добуток]], [[an.06.01 Alternating multilinear maps#^thm-6\|Теорема 6]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]], [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]] |
| [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha\|Форма, що відповідає векторам]], [[an.03.01 Affine spaces#^thm-riesz\|Теорема 2₄]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-104\|Теорема 104]], [[al.02.04 Determinants#^thm-laplace\|Теорема 5]] | [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]], [[an.06.05 Orientation of differentiable manifolds#^cor-30\|Наслідки теореми 30]] |

## [[an.06.03 Differential forms on an affine space\|an.06.03 Диференціальні форми в афінному просторі]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]] | озн. | [[an.06.01 Alternating multilinear maps#^def-form\|Альтернуюче відображення; зовнішня форма]], [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]], [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]], [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]], [[an.06.08 Applications of forms to algebraic topology#^thm-43\|Теореми 42 і 43]] |
| [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]] | теорема | [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]], [[an.06.01 Alternating multilinear maps#^thm-5\|Теорема 5]], [[an.03.03 Derivative of a map between affine spaces#^thm-product-target\|Теорема 8₄]] | [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]], [[an.06.03 Differential forms on an affine space#^thm-13\|Теорема 13]], [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]], [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]] |
| [[an.06.03 Differential forms on an affine space#^def-wedge-forms\|Зовнішній добуток форм]] | озн. | [[an.06.01 Alternating multilinear maps#^def-wedge\|Зовнішній добуток]], [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]] | [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]] |
| [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]] | [[an.06.03 Differential forms on an affine space#^thm-13\|Теорема 13]], [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]] |
| [[an.06.03 Differential forms on an affine space#^thm-13\|Теорема 13]] | теорема | [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]], [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]], [[an.06.01 Alternating multilinear maps#^thm-9\|Теорема 9]] | [[an.06.03 Differential forms on an affine space#^cor-14\|Наслідки 1–2, правило]] |
| [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]] | озн. | [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.06.03 Differential forms on an affine space#^thm-14-2\|Теорема]], [[an.06.06 Integration of forms on an oriented manifold#^def-chart-measure\|Міра карти]], [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]] |
| [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]] | теорема | [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]], [[an.06.03 Differential forms on an affine space#^def-wedge-forms\|Зовнішній добуток форм]], [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.06.03 Differential forms on an affine space#^cor-14\|Наслідки 1–2, правило]], [[an.06.04 Coboundary (exterior derivative)#^thm-17\|Теорема 17]], [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]], [[an.06.06 Integration of forms on an oriented manifold#^thm-34\|Теорема 34]] |
| [[an.06.03 Differential forms on an affine space#^cor-14\|Наслідки 1–2, правило]] | теорема | [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.06.03 Differential forms on an affine space#^thm-13\|Теорема 13]] | — |
| [[an.06.03 Differential forms on an affine space#^thm-14-2\|Теорема]] | теорема | [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]], [[an.03.06 Higher-order derivatives#^thm-comp-cm\|Теорема 19]] | — |
| [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]] | теорема | [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-alpha\|Форма, що відповідає векторам]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]] | [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]], [[an.06.06 Integration of forms on an oriented manifold#^thm-33\|Теорема 33 і наслідок]], [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]], [[an.06.08 Applications of forms to algebraic topology#^def-solid-angle\|Тілесний кут]] |

## [[an.06.04 Coboundary (exterior derivative)\|an.06.04 Кограниця, або зовнішній диференціал]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]] | озн. | [[an.06.03 Differential forms on an affine space#^thm-12\|Теорема 12]], [[an.06.03 Differential forms on an affine space#^def-df\|Диференціал функції]] | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]], [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]], [[an.07.01 Real vs complex differentiability#^thm-2\|Теорема 2]] |
| [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]], [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]], [[an.03.03 Derivative of a map between affine spaces#^thm-bilinear\|Теорема 9₂]] | [[an.06.04 Coboundary (exterior derivative)#^cor-15\|Наслідки]], [[an.06.04 Coboundary (exterior derivative)#^thm-16\|Теорема 16 і наслідок]], [[an.06.04 Coboundary (exterior derivative)#^def-closed\|Замкнена форма; точна форма]], [[an.06.04 Coboundary (exterior derivative)#^thm-18\|Теорема 18]], [[an.06.04 Coboundary (exterior derivative)#^thm-19\|Теорема 19]], [[an.06.07 Stokes' formula#^thm-riemann\|Формула Рімана]] |
| [[an.06.04 Coboundary (exterior derivative)#^cor-15\|Наслідки]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] | [[an.06.04 Coboundary (exterior derivative)#^thm-17\|Теорема 17]] |
| [[an.06.04 Coboundary (exterior derivative)#^thm-16\|Теорема 16 і наслідок]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] | — |
| [[an.06.04 Coboundary (exterior derivative)#^def-closed\|Замкнена форма; точна форма]] | озн. | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] | [[an.06.04 Coboundary (exterior derivative)#^thm-19\|Теорема 19]], [[an.06.04 Coboundary (exterior derivative)#^prop-cone\|Зіркові області]], [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]] |
| [[an.06.04 Coboundary (exterior derivative)#^thm-17\|Теорема 17]] | теорема | [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.06.04 Coboundary (exterior derivative)#^cor-15\|Наслідки]] | [[an.06.04 Coboundary (exterior derivative)#^thm-spherical\|Формули]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]] |
| [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]] | озн. | [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]], [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]] | [[an.06.04 Coboundary (exterior derivative)#^thm-18\|Теорема 18]], [[an.06.04 Coboundary (exterior derivative)#^thm-spherical\|Формули]], [[an.06.04 Coboundary (exterior derivative)#^cor-19\|Наслідки 1–2]], [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]] |
| [[an.06.04 Coboundary (exterior derivative)#^thm-18\|Теорема 18]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]], [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]] | [[an.06.07 Stokes' formula#^thm-40\|Теорема 40]] |
| [[an.06.04 Coboundary (exterior derivative)#^thm-volume\|Механічний зміст дивергенції]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102\|Теорема 102]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | — |
| [[an.06.04 Coboundary (exterior derivative)#^thm-spherical\|Формули]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-17\|Теорема 17]], [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]] | [[an.06.04 Coboundary (exterior derivative)#^prop-lame\|Довільні ортогональні координати]] |
| [[an.06.04 Coboundary (exterior derivative)#^prop-lame\|Довільні ортогональні координати]] | твердж. | [[an.06.04 Coboundary (exterior derivative)#^thm-spherical\|Формули]] | — |
| [[an.06.04 Coboundary (exterior derivative)#^thm-19\|Теорема 19]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]], [[an.06.04 Coboundary (exterior derivative)#^def-closed\|Замкнена форма; точна форма]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | [[an.06.04 Coboundary (exterior derivative)#^cor-19\|Наслідки 1–2]] |
| [[an.06.04 Coboundary (exterior derivative)#^prop-cone\|Зіркові області]] | твердж. | [[an.06.04 Coboundary (exterior derivative)#^def-closed\|Замкнена форма; точна форма]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | — |
| [[an.06.04 Coboundary (exterior derivative)#^cor-19\|Наслідки 1–2]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^thm-19\|Теорема 19]], [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]] | — |

## [[an.06.05 Orientation of differentiable manifolds\|an.06.05 Орієнтація диференційовних многовидів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]] | озн. | [[an.03.09 Differentiable manifolds#^def-chart\|Карта, атлас]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]] | [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]], [[an.06.05 Orientation of differentiable manifolds#^def-orientable\|Орієнтовний, орієнтований многовид]], [[an.06.06 Integration of forms on an oriented manifold#^def-chart-measure\|Міра карти]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]], [[an.03.09 Differentiable manifolds#^cor-transition\|Наслідки 1, 2 теореми 33]] | [[an.06.05 Orientation of differentiable manifolds#^thm-21\|Теорема 21 і наслідки]], [[an.06.05 Orientation of differentiable manifolds#^thm-atlas\|Теорема]], [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-21\|Теорема 21 і наслідки]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]], [[an.02.09 Connected spaces#^def-connected\|Зв'язний простір]] | — |
| [[an.06.05 Orientation of differentiable manifolds#^def-orientable\|Орієнтовний, орієнтований многовид]] | озн. | [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]] | [[an.06.05 Orientation of differentiable manifolds#^thm-atlas\|Теорема]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-atlas\|Теорема]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]], [[an.06.05 Orientation of differentiable manifolds#^def-orientable\|Орієнтовний, орієнтований многовид]] | — |
| [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-20\|Теорема 20]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-forms\|Орієнтувати базиси = орієнтувати форми]], [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]] | [[an.06.05 Orientation of differentiable manifolds#^thm-24\|Теорема 24]], [[an.06.05 Orientation of differentiable manifolds#^thm-mobius\|Теорема]], [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-24\|Теорема 24]] | теорема | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-10\|Теорема 10]], [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]] | — |
| [[an.06.05 Orientation of differentiable manifolds#^thm-mobius\|Теорема]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]] | [[an.06.05 Orientation of differentiable manifolds#^cor-30\|Наслідки теореми 30]] |
| [[an.06.05 Orientation of differentiable manifolds#^def-transverse\|Трансверсальна орієнтація]] | озн. | [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] | [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^def-transverse\|Трансверсальна орієнтація]], [[an.03.09 Differentiable manifolds#^cor-hypersurface\|Наслідок 1 теореми 33₂]], [[an.03.03 Derivative of a map between affine spaces#^def-gradient\|Градієнт]] | [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]], [[an.06.06 Integration of forms on an oriented manifold#^thm-33\|Теорема 33 і наслідок]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-27\|Теорема 27]] | теорема | [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]] | [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]], [[an.06.05 Orientation of differentiable manifolds#^thm-29\|Теорема 29]], [[an.06.07 Stokes' formula#^prop-sides\|Край ділить околицю навпіл]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-27\|Теорема 27]], [[an.02.10 Supplement general topology of connected spaces#^thm-union\|Теорема 36₂]], [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]] | [[an.06.05 Orientation of differentiable manifolds#^cor-30\|Наслідки теореми 30]], [[an.06.07 Stokes' formula#^prop-sides\|Край ділить околицю навпіл]], [[an.06.08 Applications of forms to algebraic topology#^thm-63\|Теорема 63 і наслідки]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-29\|Теорема 29]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-27\|Теорема 27]], [[an.03.04 Chain rule#^thm-chain\|Теорема 11]] | [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]] |
| [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]] | теорема | [[an.06.05 Orientation of differentiable manifolds#^thm-22\|Теореми 22–23]], [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]] | [[an.06.05 Orientation of differentiable manifolds#^cor-30\|Наслідки теореми 30]], [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]] |
| [[an.06.05 Orientation of differentiable manifolds#^cor-30\|Наслідки теореми 30]] | наслідок | [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]], [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]], [[an.06.05 Orientation of differentiable manifolds#^thm-mobius\|Теорема]], [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]] | — |

## [[an.06.06 Integration of forms on an oriented manifold\|an.06.06 Інтегрування форм на орієнтованому многовиді]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.06 Integration of forms on an oriented manifold#^def-chart-measure\|Міра карти]] | озн. | [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]], [[an.06.05 Orientation of differentiable manifolds#^def-system\|Система орієнтацій, її неперервність]], [[an.04.05 Multiplying a measure by a function (densities)#^def-product\|Означення]] | — |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]] | теорема | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-102-1\|Наслідок 1]], [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]], [[an.04.02 Radon measures on a locally compact space#^thm-gluing-measures\|Теорема 17]] | [[an.06.06 Integration of forms on an oriented manifold#^def-integral\|Інтеграл форми]], [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]], [[an.06.06 Integration of forms on an oriented manifold#^thm-34\|Теорема 34]] |
| [[an.06.06 Integration of forms on an oriented manifold#^def-integral\|Інтеграл форми]] | озн. | [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]], [[an.04.05 Multiplying a measure by a function (densities)#^def-ext-vector\|Інтеграл за мірою з базою]] | [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]], [[an.06.06 Integration of forms on an oriented manifold#^def-pseudo\|Псевдомноговид]] |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-107\|Теорема 107]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^cor-107\|Наслідки 1–3 теореми 107]], [[an.06.01 Alternating multilinear maps#^thm-2\|Теорема 2]] | [[an.06.06 Integration of forms on an oriented manifold#^thm-33\|Теорема 33 і наслідок]], [[an.06.06 Integration of forms on an oriented manifold#^def-pseudo\|Псевдомноговид]], [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]] |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-33\|Теорема 33 і наслідок]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]], [[an.06.05 Orientation of differentiable manifolds#^thm-26\|Теорема 26 і наслідки]], [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]] | [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]] |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-34\|Теорема 34]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-31\|Теорема 31 і наслідок]], [[an.06.03 Differential forms on an affine space#^thm-14\|Теорема 14]] | [[an.06.06 Integration of forms on an oriented manifold#^thm-35\|Теорема 35 і наслідок]] |
| [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]] | озн. | [[an.06.06 Integration of forms on an oriented manifold#^def-integral\|Інтеграл форми]], [[an.06.03 Differential forms on an affine space#^def-pullback\|Прообраз форми]] | [[an.06.06 Integration of forms on an oriented manifold#^thm-35\|Теорема 35 і наслідок]], [[an.06.06 Integration of forms on an oriented manifold#^thm-36\|Теорема 36]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]] |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-35\|Теорема 35 і наслідок]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-34\|Теорема 34]], [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]] | [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]], [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]] |
| [[an.06.06 Integration of forms on an oriented manifold#^def-pseudo\|Псевдомноговид]] | озн. | [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]], [[an.06.06 Integration of forms on an oriented manifold#^def-integral\|Інтеграл форми]] | [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]] |
| [[an.06.06 Integration of forms on an oriented manifold#^thm-36\|Теорема 36]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]], [[an.04.09 Radon measures on the real line#^thm-88\|Теорема 88]], [[an.04.09 Radon measures on the real line#^def-length\|Довжина шляху]] | [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]] |

## [[an.06.07 Stokes' formula\|an.06.07 Формула Стокса]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]] | озн. | [[an.06.06 Integration of forms on an oriented manifold#^def-pseudo\|Псевдомноговид]], [[an.03.09 Differentiable manifolds#^def-manifold\|Многовид класу]] | [[an.06.07 Stokes' formula#^prop-sides\|Край ділить околицю навпіл]], [[an.06.07 Stokes' formula#^def-projection\|Регулярність відносно проєкції]], [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]], [[an.06.08 Applications of forms to algebraic topology#^def-degree\|Топологічний степінь]] |
| [[an.06.07 Stokes' formula#^prop-sides\|Край ділить околицю навпіл]] | твердж. | [[an.06.05 Orientation of differentiable manifolds#^thm-27\|Теорема 27]], [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]], [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]] | [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]] |
| [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]] | озн. | [[an.06.05 Orientation of differentiable manifolds#^thm-29\|Теорема 29]], [[an.06.05 Orientation of differentiable manifolds#^thm-30\|Теорема 30]], [[an.06.07 Stokes' formula#^prop-sides\|Край ділить околицю навпіл]] | [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.08 Applications of forms to algebraic topology#^thm-47\|Теореми 46–48]] |
| [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]] | теорема | [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]], [[an.06.04 Coboundary (exterior derivative)#^thm-17\|Теорема 17]], [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.03.09 Differentiable manifolds#^cor-straighten\|Наслідок 2₂]] | [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]], [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]], [[an.06.08 Applications of forms to algebraic topology#^thm-43\|Теореми 42 і 43]] |
| [[an.06.07 Stokes' formula#^def-projection\|Регулярність відносно проєкції]] | озн. | [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-surface-area\|Площа параметричного многовиду]] | [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]] |
| [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]] | теорема | [[an.06.07 Stokes' formula#^def-projection\|Регулярність відносно проєкції]], [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.04.08 Product of measures. Multiple integrals#^thm-77\|Теорема 77]], [[an.06.06 Integration of forms on an oriented manifold#^thm-32\|Теорема 32 і наслідки 1–3]], [[an.03.09 Differentiable manifolds#^thm-tangent\|Теорема 33₄]] | [[an.06.07 Stokes' formula#^thm-riemann\|Формула Рімана]], [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]] |
| [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-36\|Теорема 36]], [[an.03.05 Mean value inequality#^thm-mvt\|Теорема 13]], [[an.04.09 Radon measures on the real line#^def-length\|Довжина шляху]] | [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]], [[an.06.08 Applications of forms to algebraic topology#^cor-54\|Наслідки 2–6]] |
| [[an.06.07 Stokes' formula#^thm-riemann\|Формула Рімана]] | теорема | [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]], [[an.06.04 Coboundary (exterior derivative)#^thm-15\|Теорема 15]] | — |
| [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]] | теорема | [[an.06.07 Stokes' formula#^thm-38\|Теорема 38]], [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]], [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]], [[an.06.04 Coboundary (exterior derivative)#^def-vector-analysis\|Три операції векторного аналізу]], [[an.06.06 Integration of forms on an oriented manifold#^thm-33\|Теорема 33 і наслідок]] | [[an.06.07 Stokes' formula#^thm-40\|Теорема 40]] |
| [[an.06.07 Stokes' formula#^thm-40\|Теорема 40]] | теорема | [[an.06.07 Stokes' formula#^thm-classical\|Градієнт, Остроградський, Стокс]], [[an.06.04 Coboundary (exterior derivative)#^thm-18\|Теорема 18]] | [[an.06.07 Stokes' formula#^cor-unique\|Єдиність]] |
| [[an.06.07 Stokes' formula#^cor-unique\|Єдиність]] | наслідок | [[an.06.07 Stokes' formula#^thm-40\|Теорема 40]], [[an.04.03 Extension of a positive measure. Lebesgue theory#^thm-26\|Теорема 26]] | — |

## [[an.06.08 Applications of forms to algebraic topology\|an.06.08 Застосування форм до алгебраїчної топології]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]] | озн. | [[an.06.06 Integration of forms on an oriented manifold#^def-singular\|Інтеграл по особливому многовиду]], [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]], [[an.06.04 Coboundary (exterior derivative)#^def-closed\|Замкнена форма; точна форма]] | [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]], [[an.06.08 Applications of forms to algebraic topology#^def-homology\|Гомологія]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]] | теорема | [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]] | [[an.06.08 Applications of forms to algebraic topology#^thm-44\|Теорема 44]], [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]], [[an.06.08 Applications of forms to algebraic topology#^cor-58\|Наслідки 1–5]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6\|Теорема 6]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-43\|Теореми 42 і 43]] | теорема | [[an.06.07 Stokes' formula#^thm-37\|Теорема 37]], [[an.06.03 Differential forms on an affine space#^def-differential-form\|Диференціальна форма]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6\|Теорема 6]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-44\|Теорема 44]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]] | — |
| [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]] | теорема | [[an.06.06 Integration of forms on an oriented manifold#^thm-35\|Теорема 35 і наслідок]], [[an.02.09 Connected spaces#^thm-path-connected\|Теорема 35]], [[an.03.05 Mean value inequality#^thm-c1-partials\|Теорема 15]] | [[an.06.08 Applications of forms to algebraic topology#^cor-45\|Наслідки]], [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]] |
| [[an.06.08 Applications of forms to algebraic topology#^cor-45\|Наслідки]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]] | — |
| [[an.06.08 Applications of forms to algebraic topology#^def-homology\|Гомологія]] | озн. | [[an.06.08 Applications of forms to algebraic topology#^def-cycle\|Цикл і край]] | [[an.06.08 Applications of forms to algebraic topology#^thm-47\|Теореми 46–48]], [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]], [[an.06.08 Applications of forms to algebraic topology#^thm-60\|Теорема 60]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-47\|Теореми 46–48]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-homology\|Гомологія]], [[an.06.07 Stokes' formula#^def-boundary-orientation\|Орієнтований край]] | [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]], [[an.06.08 Applications of forms to algebraic topology#^def-homology\|Гомологія]], [[an.06.06 Integration of forms on an oriented manifold#^thm-35\|Теорема 35 і наслідок]] | [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]], [[an.06.08 Applications of forms to algebraic topology#^thm-64\|Клас лишків і теорема 64]] |
| [[an.06.08 Applications of forms to algebraic topology#^def-homotopy\|Гомотопія]] | озн. | [[an.02.09 Connected spaces#^def-path\|Шлях]] | [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.06.08 Applications of forms to algebraic topology#^def-simply\|Однозв'язність, -зв'язність]], [[an.06.08 Applications of forms to algebraic topology#^thm-55\|Теорема 55]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-homotopy\|Гомотопія]], [[an.04.02 Radon measures on a locally compact space#^thm-partition\|Теорема 11]], [[an.02.08 Continuous functions on compact spaces#^prop-set-distance\|Відстань між множинами]] | [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]], [[an.06.08 Applications of forms to algebraic topology#^cor-54\|Наслідки 2–6]], [[an.06.08 Applications of forms to algebraic topology#^thm-57\|Теореми 56 і 57]], [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.06.08 Applications of forms to algebraic topology#^thm-47\|Теореми 46–48]], [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]] | [[an.06.08 Applications of forms to algebraic topology#^cor-54\|Наслідки 2–6]], [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]], [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]] |
| [[an.06.08 Applications of forms to algebraic topology#^cor-54\|Наслідки 2–6]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]], [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.06.07 Stokes' formula#^thm-39\|Теорема 39]] | [[an.06.08 Applications of forms to algebraic topology#^cor-61\|Наслідок]] |
| [[an.06.08 Applications of forms to algebraic topology#^def-simply\|Однозв'язність, -зв'язність]] | озн. | [[an.06.08 Applications of forms to algebraic topology#^def-homotopy\|Гомотопія]] | [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-55\|Теорема 55]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-homotopy\|Гомотопія]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]] | [[an.06.08 Applications of forms to algebraic topology#^cor-58\|Наслідки 1–5]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-57\|Теореми 56 і 57]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]] | [[an.06.08 Applications of forms to algebraic topology#^cor-58\|Наслідки 1–5]] |
| [[an.06.08 Applications of forms to algebraic topology#^def-solid-angle\|Тілесний кут]] | озн. | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^def-solid-angle\|Тілесний кут]], [[an.06.03 Differential forms on an affine space#^thm-fields\|Відповідність]] | [[an.06.08 Applications of forms to algebraic topology#^thm-58\|Теорема 58]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-58\|Теорема 58]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-solid-angle\|Тілесний кут]] | [[an.06.08 Applications of forms to algebraic topology#^cor-58\|Наслідки 1–5]], [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.06.08 Applications of forms to algebraic topology#^thm-69\|Теорема 69]] |
| [[an.06.08 Applications of forms to algebraic topology#^cor-58\|Наслідки 1–5]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-58\|Теорема 58]], [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]], [[an.06.08 Applications of forms to algebraic topology#^thm-57\|Теореми 56 і 57]], [[an.06.08 Applications of forms to algebraic topology#^thm-55\|Теорема 55]] | — |
| [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-45\|Теорема 45]], [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]], [[an.06.08 Applications of forms to algebraic topology#^def-simply\|Однозв'язність, -зв'язність]] | [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-60\|Теорема 60]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-homology\|Гомологія]] | [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-60\|Теорема 60]], [[an.06.08 Applications of forms to algebraic topology#^thm-58\|Теорема 58]], [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-102-2\|Теорема 102₂]] | [[an.06.08 Applications of forms to algebraic topology#^cor-61\|Наслідок]], [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]], [[an.06.08 Applications of forms to algebraic topology#^thm-63\|Теорема 63 і наслідки]], [[an.06.08 Applications of forms to algebraic topology#^thm-64\|Клас лишків і теорема 64]], [[an.06.08 Applications of forms to algebraic topology#^thm-68\|Теореми 65–68]] |
| [[an.06.08 Applications of forms to algebraic topology#^cor-61\|Наслідок]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.06.08 Applications of forms to algebraic topology#^cor-54\|Наслідки 2–6]] | — |
| [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]] | озн. | [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]] | [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]], [[an.06.08 Applications of forms to algebraic topology#^def-degree\|Топологічний степінь]], [[an.06.08 Applications of forms to algebraic topology#^thm-69\|Теорема 69]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^cor-index\|Довільний цикл]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]], [[an.06.08 Applications of forms to algebraic topology#^thm-51\|Теореми 50–53]], [[an.06.08 Applications of forms to algebraic topology#^thm-54\|Теорема 54]] | [[an.06.08 Applications of forms to algebraic topology#^thm-63\|Теорема 63 і наслідки]], [[an.06.08 Applications of forms to algebraic topology#^thm-68\|Теореми 65–68]], [[an.06.08 Applications of forms to algebraic topology#^thm-69\|Теорема 69]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-63\|Теорема 63 і наслідки]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]], [[an.06.05 Orientation of differentiable manifolds#^thm-28\|Теорема 28]] | — |
| [[an.06.08 Applications of forms to algebraic topology#^thm-64\|Клас лишків і теорема 64]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]], [[an.06.08 Applications of forms to algebraic topology#^thm-49\|Теорема 49]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^cor-index\|Довільний цикл]] |
| [[an.06.08 Applications of forms to algebraic topology#^def-degree\|Топологічний степінь]] | озн. | [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]], [[an.06.07 Stokes' formula#^def-boundary\|Многовид із краєм]] | [[an.06.08 Applications of forms to algebraic topology#^thm-68\|Теореми 65–68]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-68\|Теореми 65–68]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-degree\|Топологічний степінь]], [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]], [[an.06.08 Applications of forms to algebraic topology#^thm-61\|Теорема 61]] | [[an.06.08 Applications of forms to algebraic topology#^cor-68\|Два знамениті наслідки]] |
| [[an.06.08 Applications of forms to algebraic topology#^cor-68\|Два знамениті наслідки]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-68\|Теореми 65–68]], [[an.02.04 Metric spaces and topological spaces#^def-equivalent\|Еквівалентні метрики й норми]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-dalembert\|Наслідок 5]] |
| [[an.06.08 Applications of forms to algebraic topology#^thm-69\|Теорема 69]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]], [[an.06.08 Applications of forms to algebraic topology#^thm-62\|Теорема 62 і наслідки]], [[an.06.08 Applications of forms to algebraic topology#^thm-58\|Теорема 58]] | — |

## [[an.07.01 Real vs complex differentiability\|an.07.01 Диференційовність над ℝ і над ℂ]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.07.01 Real vs complex differentiability#^thm-1\|Теорема 1]] | теорема | [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]] | [[an.07.01 Real vs complex differentiability#^prop-split\|Розклад]], [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]] |
| [[an.07.01 Real vs complex differentiability#^prop-split\|Розклад]] | твердж. | [[an.07.01 Real vs complex differentiability#^thm-1\|Теорема 1]] | [[an.07.01 Real vs complex differentiability#^def-wirtinger\|Похідні за і]] |
| [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]] | наслідок | [[an.07.01 Real vs complex differentiability#^thm-1\|Теорема 1]], [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | [[an.07.01 Real vs complex differentiability#^cor-constant\|Наслідки 4 і 5]], [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]], [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] |
| [[an.07.01 Real vs complex differentiability#^cor-constant\|Наслідки 4 і 5]] | наслідок | [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]], [[an.03.05 Mean value inequality#^cor-linear\|Наслідок 1]] | — |
| [[an.07.01 Real vs complex differentiability#^def-wirtinger\|Похідні за і]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]], [[an.07.01 Real vs complex differentiability#^prop-split\|Розклад]] | [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]], [[an.07.01 Real vs complex differentiability#^thm-2\|Теорема 2]] |
| [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]] | наслідок | [[an.07.01 Real vs complex differentiability#^def-wirtinger\|Похідні за і]], [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]] | [[an.07.01 Real vs complex differentiability#^thm-3\|Теорема 3]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-5\|Теорема 5]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]] |
| [[an.07.01 Real vs complex differentiability#^thm-2\|Теорема 2]] | теорема | [[an.06.04 Coboundary (exterior derivative)#^def-d\|Зовнішній диференціал у координатах]], [[an.07.01 Real vs complex differentiability#^def-wirtinger\|Похідні за і]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-5\|Теорема 5]] |
| [[an.07.01 Real vs complex differentiability#^thm-3\|Теорема 3]] | теорема | [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]], [[an.03.06 Higher-order derivatives#^thm-schwarz\|Теорема 16]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-smooth\|Наслідки 1–3]] |
| [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] | теорема | [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]], [[an.07.01 Real vs complex differentiability#^cor-cr\|Наслідки 1–3: умови Коші — Рімана]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-smooth\|Наслідки 1–3]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-analytic\|Наслідки 1–2]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-liouville\|Наслідки]] |

## [[an.07.02 Holomorphic functions. Cauchy integral formulas\|an.07.02 Голоморфні функції. Інтегральні формули Коші]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^def-holomorphic\|-голоморфна функція]] | озн. | [[an.03.03 Derivative of a map between affine spaces#^def-total\|Повна похідна, похідне відображення]] | — |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-5\|Теорема 5]] | теорема | [[an.07.01 Real vs complex differentiability#^thm-2\|Теорема 2]], [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6\|Теорема 6]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]] |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6\|Теорема 6]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-5\|Теорема 5]], [[an.06.08 Applications of forms to algebraic topology#^thm-41\|Теорема 41]], [[an.06.08 Applications of forms to algebraic topology#^thm-43\|Теореми 42 і 43]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]] |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-5\|Теорема 5]], [[an.06.08 Applications of forms to algebraic topology#^thm-59\|Теорема 59]], [[an.07.01 Real vs complex differentiability#^cor-dbar\|Наслідок 6]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-8\|Теорема 8]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-exp\|Наслідок 4]] |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^def-log\|Значення логарифма]] | озн. | — | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-8\|Теорема 8]] |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-8\|Теорема 8]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^def-log\|Значення логарифма]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]], [[an.03.08 Implicit function theorem#^thm-inverse-function\|Теорема 29]] | — |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-6\|Теорема 6]] | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^prop-jump\|Довільна функція на контурі]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11\|Теорема 11]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]] |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^cor-index\|Довільний цикл]] | наслідок | [[an.06.08 Applications of forms to algebraic topology#^thm-64\|Клас лишків і теорема 64]], [[an.06.08 Applications of forms to algebraic topology#^def-index\|Індекс циклу відносно точки]] | — |
| [[an.07.02 Holomorphic functions. Cauchy integral formulas#^prop-jump\|Довільна функція на контурі]] | твердж. | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]] | — |

## [[an.07.03 Consequences of Cauchy's second integral formula\|an.07.03 Наслідки другої інтегральної формули Коші]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]], [[an.04.11 Functions defined by series or integrals#^thm-115\|Теорема 115]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-smooth\|Наслідки 1–3]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-exp\|Наслідок 4]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy\|Наслідок 5]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11\|Теорема 11]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-smooth\|Наслідки 1–3]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]], [[an.07.01 Real vs complex differentiability#^thm-3\|Теорема 3]], [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-exp\|Наслідок 4]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-7\|Теорема 7]], [[an.04.11 Functions defined by series or integrals#^prop-log\|Властивості]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-maximum\|Наслідки 1–4]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy\|Наслідок 5]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy-normed\|Наслідок 5₂]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-strict\|Наслідок 6]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-interior\|Наслідок 8]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy-normed\|Наслідок 5₂]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy\|Наслідок 5]], [[an.03.06 Higher-order derivatives#^def-cm\|Клас]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-interior\|Наслідок 8]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-13\|Теорема 13]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-strict\|Наслідок 6]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy\|Наслідок 5]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11\|Теорема 11]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-10\|Теорема 10]], [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-analytic\|Наслідки 1–2]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-identity\|Наслідки 3–6]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^def-analytic\|Аналітична функція]] | озн. | [[an.03.07 Taylor's formula. Maxima and minima#^thm-taylor-unique\|Теорема 21₂]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-analytic\|Наслідки 1–2]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11\|Теорема 11]], [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-identity\|Наслідки 3–6]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-13\|Теорема 13]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-identity\|Наслідки 3–6]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-11\|Теорема 11]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-analytic\|Наслідки 1–2]], [[an.02.10 Supplement general topology of connected spaces#^def-component\|Компонента зв'язності]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-maximum\|Наслідки 1–4]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]] | теорема | [[an.07.02 Holomorphic functions. Cauchy integral formulas#^thm-9\|Теорема 9]], [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-maximum\|Наслідки 1–4]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-lp\|Наслідок 9₂]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-maximum\|Наслідки 1–4]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-identity\|Наслідки 3–6]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-exp\|Наслідок 4]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-dalembert\|Наслідок 5]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-dalembert\|Наслідок 5]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-maximum\|Наслідки 1–4]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]], [[an.02.08 Continuous functions on compact spaces#^thm-dalembert\|Теорема 30]], [[an.06.08 Applications of forms to algebraic topology#^cor-68\|Два знамениті наслідки]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]], [[an.02.08 Continuous functions on compact spaces#^thm-extreme-value\|Теорема 29]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-compact\|Наслідок 7]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-interior\|Наслідок 8]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-compact\|Наслідок 7]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-interior\|Наслідок 8]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy\|Наслідок 5]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy-normed\|Наслідок 5₂]] | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-lp\|Наслідок 9₂]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-12\|Теорема 12 і наслідок 9]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-13\|Теорема 13]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-cauchy-normed\|Наслідок 5₂]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-analytic\|Наслідки 1–2]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-liouville\|Наслідки]], [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-liouville\|Наслідки]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-13\|Теорема 13]], [[an.07.01 Real vs complex differentiability#^thm-4\|Теорема 4]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^def-spectrum\|Спектр]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-13\|Теорема 13]], [[an.02.14 Series in normed spaces#^thm-neumann\|Теорема 62]], [[an.02.14 Series in normed spaces#^cor-open-units\|Зауваження 1, 2]], [[an.03.08 Implicit function theorem#^thm-inverse-op\|Теорема 27]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-mazur\|Наслідок]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-mazur\|Наслідок]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-14\|Теорема 14]] | — |
| [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-boundary\|Наслідок 6]], [[an.07.03 Consequences of Cauchy's second integral formula#^cor-interior\|Наслідок 8]], [[an.04.11 Functions defined by series or integrals#^thm-111\|Теорема 111]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^thm-bounded-complete\|Теорема 64]] | [[an.07.03 Consequences of Cauchy's second integral formula#^cor-15\|Наслідки 2–5]] |
| [[an.07.03 Consequences of Cauchy's second integral formula#^cor-15\|Наслідки 2–5]] | теорема | [[an.07.03 Consequences of Cauchy's second integral formula#^thm-15\|Теорема 15 і наслідок 1]], [[an.02.15 Common function spaces. Pointwise and uniform convergence#^cor-bc-banach\|Наслідки 1–3]] | — |

## [[al.01.01 Introduction\|al.01.01 Вступ]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.01 Introduction#^def-operation\|Операція]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]] |
| [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]] | [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[al.01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]], [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]], [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]] |
| [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | твердж. | [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]], [[al.04.01 Definition and examples#^def-transformation-group\|Означення 1]] |
| [[al.01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]] | твердж. | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.01.03 Rings and fields#^prop-ring-examples\|Приклади кілець]] |
| [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[al.01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]], [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]], [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]], [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]], [[al.01.04 The field of complex numbers#^prop-conjugation\|Властивості спряження]], [[al.01.04 The field of complex numbers#^prop-real-rigid\|Зауваження 1: ізоморфізм між моделями єдиний]], [[al.01.04 The field of complex numbers#^thm-unique\|Існування і єдиність]], [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]] |
| [[al.01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | — |
| [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | — |
| [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | теорема | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] | теорема | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]] |

## [[al.01.02 Abelian groups\|al.01.02 Абелеві групи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[an.02.06 Product topology#^def-tvs\|Топологічна група, топологічний векторний простір]], [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]], [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]], [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.04 The field of complex numbers#^def-complex-pairs\|Поле комплексних чисел як пари]], [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] |
| [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]] | [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]], [[al.04.01 Definition and examples#^prop-group-basics\|Наслідки аксіом]] |
| [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]], [[al.01.06 Vector spaces#^prop-consequences\|Наслідки аксіом]], [[al.04.01 Definition and examples#^prop-group-basics\|Наслідки аксіом]] |
| [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]] | теорема | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.01 Introduction#^def-operation\|Операція]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]] |
| [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] |
| [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]] | теорема | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]], [[al.04.04 Generating sets#^def-generated\|Формула]] |
| [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]], [[al.04.01 Definition and examples#^def-group\|Означення 2]] |
| [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]] | твердж. | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] |
| [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]], [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]], [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]], [[al.01.03 Rings and fields#^def-subring\|Підкільце]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]] |
| [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] | твердж. | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]], [[al.01.03 Rings and fields#^prop-subfield-criterion\|Критерій підполя]] |
| [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]] | теорема | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] | [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]], [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]] |
| [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] | теорема | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] | — |

## [[al.01.03 Rings and fields\|al.01.03 Кільця і поля]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.03 Rings and fields#^def-ring\|Кільце]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.01 Introduction#^def-operation\|Операція]] | [[an.02.13 Normed vector spaces and Banach spaces#^def-normed-algebra\|Алгебра, нормована алгебра]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]], [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]], [[al.01.03 Rings and fields#^prop-ring-examples\|Приклади кілець]], [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]], [[al.01.03 Rings and fields#^def-zero-divisor\|Дільник нуля; кільце без дільників нуля]], [[al.01.03 Rings and fields#^def-subring\|Підкільце]], [[al.01.04 The field of complex numbers#^def-complex-pairs\|Поле комплексних чисел як пари]], [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]], [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] |
| [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]] | твердж. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | [[al.01.03 Rings and fields#^prop-unity\|Одиниця єдина; кільце з нульове]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]], [[al.01.03 Rings and fields#^thm-cancellation\|Скорочення]], [[al.01.06 Vector spaces#^prop-consequences\|Наслідки аксіом]] |
| [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.01.03 Rings and fields#^prop-unity\|Одиниця єдина; кільце з нульове]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]], [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]] |
| [[al.01.03 Rings and fields#^prop-unity\|Одиниця єдина; кільце з нульове]] | твердж. | [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]] | [[al.01.03 Rings and fields#^def-field\|Поле]] |
| [[al.01.03 Rings and fields#^prop-ring-examples\|Приклади кілець]] | твердж. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]] | — |
| [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]] | твердж. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] | [[al.01.07 Algebras#^prop-power-set-algebra\|Задача 1 Вінберга: — алгебра над]] |
| [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]] | озн. | [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.01.05 Residue rings#^prop-units\|Задача 1 Вінберга: оборотні в]], [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]], [[al.03.05 Divisibility in Euclidean rings#^def-associates\|Подільність і асоційованість]] |
| [[al.01.03 Rings and fields#^def-field\|Поле]] | озн. | [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]], [[al.01.03 Rings and fields#^prop-unity\|Одиниця єдина; кільце з нульове]] | [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]], [[al.01.03 Rings and fields#^def-subfield\|Підполе]], [[al.01.04 The field of complex numbers#^prop-unique-form\|Однозначність алгебраїчної форми]], [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]], [[al.01.04 The field of complex numbers#^thm-de-moivre\|Множення в тригонометричній формі; формула Муавра]], [[al.01.05 Residue rings#^thm-field-iff-prime\|Теорема 1]], [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]], [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[al.01.07 Algebras#^prop-gf4\|Задача 2 Вінберга: поле з 4 елементів]], [[al.02.01 Systems of linear equations#^def-elementary\|Означення 1, 1′]], [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]], [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.02 Basis and dimension of a vector space#^lem-1\|Лема 1]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] |
| [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | твердж. | [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]], [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | [[al.01.04 The field of complex numbers#^prop-unique-form\|Однозначність алгебраїчної форми]], [[al.01.05 Residue rings#^thm-field-iff-prime\|Теорема 1]], [[al.01.05 Residue rings#^prop-char-prime\|Додатна характеристика проста]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]], [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]] |
| [[al.01.03 Rings and fields#^def-zero-divisor\|Дільник нуля; кільце без дільників нуля]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[al.01.03 Rings and fields#^thm-cancellation\|Скорочення]], [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]] |
| [[al.01.03 Rings and fields#^thm-cancellation\|Скорочення]] | теорема | [[al.01.03 Rings and fields#^def-zero-divisor\|Дільник нуля; кільце без дільників нуля]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]] | — |
| [[al.01.03 Rings and fields#^def-subring\|Підкільце]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] | [[al.01.03 Rings and fields#^def-subfield\|Підполе]] |
| [[al.01.03 Rings and fields#^def-subfield\|Підполе]] | озн. | [[al.01.03 Rings and fields#^def-subring\|Підкільце]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.01.03 Rings and fields#^prop-subfield-criterion\|Критерій підполя]], [[al.01.03 Rings and fields#^prop-q-prime\|не має власних підполів]], [[al.01.04 The field of complex numbers#^def-complex-axiomatic\|Означення 1: поле комплексних чисел]], [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] |
| [[al.01.03 Rings and fields#^prop-subfield-criterion\|Критерій підполя]] | твердж. | [[al.01.03 Rings and fields#^def-subfield\|Підполе]], [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] | [[al.01.03 Rings and fields#^prop-q-prime\|не має власних підполів]] |
| [[al.01.03 Rings and fields#^prop-q-prime\|не має власних підполів]] | твердж. | [[al.01.03 Rings and fields#^def-subfield\|Підполе]], [[al.01.03 Rings and fields#^prop-subfield-criterion\|Критерій підполя]] | — |

## [[al.01.04 The field of complex numbers\|al.01.04 Поле комплексних чисел]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.04 The field of complex numbers#^prop-unique-form\|Однозначність алгебраїчної форми]] | твердж. | [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | [[al.01.04 The field of complex numbers#^thm-unique\|Існування і єдиність]] |
| [[al.01.04 The field of complex numbers#^def-complex-pairs\|Поле комплексних чисел як пари]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]], [[al.06.02 Eigenvectors#^def-complexification\|Комплексифікація]] |
| [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]] | теорема | [[al.01.04 The field of complex numbers#^def-complex-pairs\|Поле комплексних чисел як пари]], [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | [[al.01.04 The field of complex numbers#^thm-de-moivre\|Множення в тригонометричній формі; формула Муавра]], [[al.01.04 The field of complex numbers#^thm-unique\|Існування і єдиність]] |
| [[al.01.04 The field of complex numbers#^prop-conjugation\|Властивості спряження]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-conjugate\|Теорема 1]] |
| [[al.01.04 The field of complex numbers#^thm-de-moivre\|Множення в тригонометричній формі; формула Муавра]] | теорема | [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.01.04 The field of complex numbers#^thm-roots\|Корені -го степеня]] |
| [[al.01.04 The field of complex numbers#^thm-roots\|Корені -го степеня]] | теорема | [[al.01.04 The field of complex numbers#^thm-de-moivre\|Множення в тригонометричній формі; формула Муавра]] | [[al.03.03 Fundamental theorem of algebra#^lem-dalembert\|Лема 6]], [[al.03.09 Cubic equations#^thm-lagrange\|Резольвенти Лагранжа]], [[al.09.02 Ideals and quotient rings#^prop-fourier\|Теорема про згортку]] |
| [[al.01.04 The field of complex numbers#^prop-real-rigid\|Зауваження 1: ізоморфізм між моделями єдиний]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | — |
| [[al.01.04 The field of complex numbers#^def-complex-axiomatic\|Означення 1: поле комплексних чисел]] | озн. | [[al.01.03 Rings and fields#^def-subfield\|Підполе]] | [[al.01.04 The field of complex numbers#^thm-unique\|Існування і єдиність]] |
| [[al.01.04 The field of complex numbers#^thm-unique\|Існування і єдиність]] | теорема | [[al.01.04 The field of complex numbers#^thm-construction\|— поле, що містить]], [[al.01.04 The field of complex numbers#^def-complex-axiomatic\|Означення 1: поле комплексних чисел]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.04 The field of complex numbers#^prop-unique-form\|Однозначність алгебраїчної форми]] | — |

## [[al.01.05 Residue rings\|al.01.05 Кільця лишків]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[al.01.01 Introduction#^def-operation\|Операція]] | [[al.01.05 Residue rings#^prop-identities-pass\|Успадкування властивостей]], [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]], [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]], [[al.09.02 Ideals and quotient rings#^prop-1\|Пропозиція 1]] |
| [[al.01.05 Residue rings#^prop-identities-pass\|Успадкування властивостей]] | твердж. | [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]] | [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]], [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] |
| [[al.01.05 Residue rings#^def-congruence\|Порівнянність і лишки]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]] |
| [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]] | теорема | [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]], [[al.01.05 Residue rings#^prop-identities-pass\|Успадкування властивостей]], [[al.01.03 Rings and fields#^def-ring\|Кільце]] | [[al.01.05 Residue rings#^thm-field-iff-prime\|Теорема 1]], [[al.01.05 Residue rings#^prop-units\|Задача 1 Вінберга: оборотні в]], [[al.03.06 Polynomials with rational coefficients#^def-primitive\|Означення]], [[al.04.03 Cyclic groups#^thm-classification\|Теорема 1]] |
| [[al.01.05 Residue rings#^thm-field-iff-prime\|Теорема 1]] | теорема | [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]], [[al.01.03 Rings and fields#^def-field\|Поле]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]] |
| [[al.01.05 Residue rings#^prop-units\|Задача 1 Вінберга: оборотні в]] | твердж. | [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]] | [[al.04.05 Partition into cosets#^thm-euler\|Теорема Ейлера]] |
| [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]] | озн. | [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.01.05 Residue rings#^prop-char-prime\|Додатна характеристика проста]], [[al.01.05 Residue rings#^thm-frobenius\|«Мрія першокурсника»]], [[al.03.02 General properties of polynomial roots#^prop-taylor\|Пропозиція 2]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] |
| [[al.01.05 Residue rings#^prop-char-prime\|Додатна характеристика проста]] | твердж. | [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | [[al.01.05 Residue rings#^thm-frobenius\|«Мрія першокурсника»]] |
| [[al.01.05 Residue rings#^thm-frobenius\|«Мрія першокурсника»]] | теорема | [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]], [[al.01.05 Residue rings#^prop-char-prime\|Додатна характеристика проста]] | [[al.01.05 Residue rings#^prop-fermat\|Задача 2 Вінберга: мала теорема Ферма]], [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]] |
| [[al.01.05 Residue rings#^prop-fermat\|Задача 2 Вінберга: мала теорема Ферма]] | твердж. | [[al.01.05 Residue rings#^thm-frobenius\|«Мрія першокурсника»]] | — |

## [[al.01.06 Vector spaces\|al.01.06 Векторні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[an.03.01 Affine spaces#^def-affine\|Афінний простір]], [[al.01.06 Vector spaces#^prop-consequences\|Наслідки аксіом]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]], [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]], [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]], [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]], [[al.02.04 Determinants#^def-multilinear\|Означення 1–2]], [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.05.03 The dual space#^def-linear-function\|Означення 1]], [[al.07.01 Affine spaces#^def-1\|Означення 1]], [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]] |
| [[al.01.06 Vector spaces#^prop-consequences\|Наслідки аксіом]] | твердж. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[al.01.03 Rings and fields#^prop-ring-consequences\|Наслідки аксіом кільця]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | — |
| [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] | [[an.03.01 Affine spaces#^def-affine-subspace\|Афінний многовид]], [[al.02.01 Systems of linear equations#^thm-structure\|Теорема 3]], [[al.05.01 Subspaces#^def-compatible\|Означення 1]], [[al.05.01 Subspaces#^def-sum\|Означення 2]], [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]], [[al.05.03 The dual space#^def-dual\|Означення 2]], [[al.05.03 The dual space#^def-annihilator\|Означення 3]], [[al.07.01 Affine spaces#^def-2\|Означення 2]] |
| [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]] | озн. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]], [[al.02.02 Basis and dimension of a vector space#^thm-classification\|Теорема 5]], [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.05.03 The dual space#^thm-1\|Теорема 1]] |
| [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[an.07.01 Real vs complex differentiability#^thm-1\|Теорема 1]], [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]], [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]], [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.05.03 The dual space#^prop-coefficients\|Формула]], [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]] |
| [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]] | теорема | [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]], [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]] | [[al.02.02 Basis and dimension of a vector space#^thm-classification\|Теорема 5]], [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.05.02 Linear maps#^thm-1\|Теорема 1]], [[al.05.03 The dual space#^prop-coefficients\|Формула]] |

## [[al.01.07 Algebras\|al.01.07 Алгебри]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[al.01.03 Rings and fields#^def-ring\|Кільце]] | [[al.01.07 Algebras#^prop-power-set-algebra\|Задача 1 Вінберга: — алгебра над]], [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]], [[al.01.08 The matrix algebra#^thm-matrix-algebra\|Алгебра]], [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]], [[al.05.01 Subspaces#^def-grading\|Градуювання]], [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]] |
| [[al.01.07 Algebras#^prop-power-set-algebra\|Задача 1 Вінберга: — алгебра над]] | твердж. | [[al.01.03 Rings and fields#^prop-boolean-ring\|Булеве кільце]], [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]] | — |
| [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]] | теорема | [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]], [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]] | [[al.01.07 Algebras#^def-quaternions\|Приклад 6: алгебра кватерніонів]], [[al.01.07 Algebras#^prop-gf4\|Задача 2 Вінберга: поле з 4 елементів]], [[al.01.08 The matrix algebra#^prop-matrix-units\|Задачі 1–2 Вінберга: матричні одиниці і центр]], [[al.01.08 The matrix algebra#^prop-matrix-models\|Задачі 3–4 Вінберга: і як алгебри матриць]], [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]] |
| [[al.01.07 Algebras#^def-quaternions\|Приклад 6: алгебра кватерніонів]] | озн. | [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]] | [[al.01.08 The matrix algebra#^prop-matrix-models\|Задачі 3–4 Вінберга: і як алгебри матриць]] |
| [[al.01.07 Algebras#^prop-gf4\|Задача 2 Вінберга: поле з 4 елементів]] | твердж. | [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]], [[al.01.03 Rings and fields#^def-field\|Поле]] | — |

## [[al.01.08 The matrix algebra\|al.01.08 Алгебра матриць]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]], [[al.01.08 The matrix algebra#^prop-matrix-units\|Задачі 1–2 Вінберга: матричні одиниці і центр]], [[al.01.08 The matrix algebra#^thm-transpose\|Транспонування добутку]], [[al.02.01 Systems of linear equations#^thm-structure\|Теорема 3]], [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]], [[al.02.04 Determinants#^thm-product\|Теорема 6]], [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.05.02 Linear maps#^thm-product\|Матриця добутку]] |
| [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]] | теорема | [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.01.08 The matrix algebra#^thm-matrix-algebra\|Алгебра]], [[al.02.01 Systems of linear equations#^thm-elementary-matrices\|Елементарні матриці]], [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]], [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]] |
| [[al.01.08 The matrix algebra#^thm-matrix-algebra\|Алгебра]] | теорема | [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]], [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]] | — |
| [[al.01.08 The matrix algebra#^prop-matrix-units\|Задачі 1–2 Вінберга: матричні одиниці і центр]] | твердж. | [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.02.01 Systems of linear equations#^thm-elementary-matrices\|Елементарні матриці]] |
| [[al.01.08 The matrix algebra#^prop-matrix-models\|Задачі 3–4 Вінберга: і як алгебри матриць]] | твердж. | [[al.01.07 Algebras#^def-quaternions\|Приклад 6: алгебра кватерніонів]], [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]] | — |
| [[al.01.08 The matrix algebra#^thm-transpose\|Транспонування добутку]] | теорема | [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.02.04 Determinants#^thm-transpose\|Теорема 3]] |

## [[al.02.01 Systems of linear equations\|al.02.01 Системи лінійних рівнянь]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.02.01 Systems of linear equations#^def-elementary\|Означення 1, 1′]] | озн. | [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]], [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.01 Systems of linear equations#^thm-elementary-matrices\|Елементарні матриці]] |
| [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]] | теорема | [[al.02.01 Systems of linear equations#^def-elementary\|Означення 1, 1′]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]], [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]], [[al.02.03 Rank of a matrix#^prop-columns\|Пропозиція 2 і наслідок]], [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]] |
| [[al.02.01 Systems of linear equations#^def-echelon\|Означення 2]] | озн. | — | [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.01 Systems of linear equations#^def-triangular\|Означення 3 і термінологія]], [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]] |
| [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]] | теорема | [[al.02.01 Systems of linear equations#^def-elementary\|Означення 1, 1′]], [[al.02.01 Systems of linear equations#^def-echelon\|Означення 2]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]], [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]], [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.04.04 Generating sets#^thm-elementary\|Теорема 2]] |
| [[al.02.01 Systems of linear equations#^def-triangular\|Означення 3 і термінологія]] | озн. | [[al.02.01 Systems of linear equations#^def-echelon\|Означення 2]] | [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]] |
| [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]] | теорема | [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]], [[al.02.01 Systems of linear equations#^def-triangular\|Означення 3 і термінологія]] | [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]], [[al.02.03 Rank of a matrix#^thm-kronecker-capelli\|Теорема 1]], [[al.02.03 Rank of a matrix#^thm-determinate\|Теорема 2]], [[al.02.03 Rank of a matrix#^prop-echelon-columns\|Пропозиція 3]] |
| [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]] | теорема | [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]], [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]] | [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-infinite-field\|Теорема 1]] |
| [[al.02.01 Systems of linear equations#^thm-structure\|Теорема 3]] | теорема | [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.07.01 Affine spaces#^thm-2\|Теорема 2]] |
| [[al.02.01 Systems of linear equations#^thm-elementary-matrices\|Елементарні матриці]] | теорема | [[al.01.08 The matrix algebra#^prop-matrix-units\|Задачі 1–2 Вінберга: матричні одиниці і центр]], [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]], [[al.02.01 Systems of linear equations#^def-elementary\|Означення 1, 1′]] | [[al.04.04 Generating sets#^thm-elementary\|Теорема 2]] |

## [[al.02.02 Basis and dimension of a vector space\|al.02.02 Базис і розмірність векторного простору]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[al.02.02 Basis and dimension of a vector space#^lem-1\|Лема 1]], [[al.02.02 Basis and dimension of a vector space#^lem-2\|Лема 2]], [[al.02.02 Basis and dimension of a vector space#^lem-3\|Лема 3]], [[al.05.01 Subspaces#^thm-1\|Теорема 1]], [[al.05.01 Subspaces#^def-independent\|Означення 3]], [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]] |
| [[al.02.02 Basis and dimension of a vector space#^lem-1\|Лема 1]] | теорема | [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.02.02 Basis and dimension of a vector space#^lem-2\|Лема 2]], [[al.02.02 Basis and dimension of a vector space#^thm-basis-exists\|Теорема 1]] |
| [[al.02.02 Basis and dimension of a vector space#^lem-2\|Лема 2]] | теорема | [[al.02.02 Basis and dimension of a vector space#^lem-1\|Лема 1]], [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]] |
| [[al.02.02 Basis and dimension of a vector space#^lem-3\|Лема 3]] | теорема | [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]], [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]], [[al.06.01 The matrix of a linear operator#^thm-matrix-determines\|Оператор визначається матрицею; координати образу]] |
| [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]] | теорема | [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]] | [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]], [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]], [[al.02.05 Some applications of determinants#^thm-minor-rank\|Теорема 3]], [[al.09.01 Finitely generated abelian groups#^thm-1\|Теорема 1]] |
| [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | озн. | [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]], [[al.02.02 Basis and dimension of a vector space#^lem-3\|Лема 3]] | [[al.02.02 Basis and dimension of a vector space#^thm-basis-exists\|Теорема 1]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]], [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]], [[al.03.02 General properties of polynomial roots#^prop-derivative\|Пропозиція 1]], [[al.05.01 Subspaces#^def-compatible\|Означення 1]], [[al.05.01 Subspaces#^prop-1\|Пропозиція 1]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]] |
| [[al.02.02 Basis and dimension of a vector space#^thm-basis-exists\|Теорема 1]] | теорема | [[al.02.02 Basis and dimension of a vector space#^lem-1\|Лема 1]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | — |
| [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | теорема | [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[an.05.03 Linear differential equations#^cor-10\|Наслідки 1–2]], [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]], [[al.05.01 Subspaces#^prop-1\|Пропозиція 1]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]], [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]], [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] |
| [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]] | теорема | [[al.02.02 Basis and dimension of a vector space#^lem-2\|Лема 2]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]], [[al.02.03 Rank of a matrix#^prop-columns\|Пропозиція 2 і наслідок]] |
| [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]] | теорема | [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]], [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]] | [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]], [[al.05.01 Subspaces#^thm-1\|Теорема 1]], [[al.05.02 Linear maps#^thm-2\|Теорема 2]], [[al.05.03 The dual space#^thm-2\|Теорема 2]], [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]], [[al.07.01 Affine spaces#^thm-1\|Теорема 1]] |
| [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]] | теорема | [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]], [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]] | [[al.02.03 Rank of a matrix#^prop-echelon-columns\|Пропозиція 3]], [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]] |
| [[al.02.02 Basis and dimension of a vector space#^thm-classification\|Теорема 5]] | теорема | [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]], [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]] | [[al.05.05 Euclidean space#^thm-6\|Означення 6 і теорема 6]] |
| [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]] | теорема | [[al.02.02 Basis and dimension of a vector space#^lem-3\|Лема 3]], [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]] | [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]], [[al.06.01 The matrix of a linear operator#^thm-5\|Формула]] |

## [[al.02.03 Rank of a matrix\|al.02.03 Ранг матриці]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]] | озн. | [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.02.03 Rank of a matrix#^def-nondegenerate\|Означення 2]], [[al.02.05 Some applications of determinants#^thm-minor-rank\|Теорема 3]], [[al.05.02 Linear maps#^thm-1\|Теорема 1]], [[al.08.01 Tensor product of vector spaces#^def-decomposable\|Розкладний елемент]] |
| [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]] | теорема | [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]], [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.01 Systems of linear equations#^def-echelon\|Означення 2]] | [[al.02.03 Rank of a matrix#^thm-kronecker-capelli\|Теорема 1]], [[al.02.03 Rank of a matrix#^thm-determinate\|Теорема 2]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]], [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]] |
| [[al.02.03 Rank of a matrix#^thm-kronecker-capelli\|Теорема 1]] | теорема | [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]] | [[al.02.03 Rank of a matrix#^thm-square-system\|Теорема 6]] |
| [[al.02.03 Rank of a matrix#^thm-determinate\|Теорема 2]] | теорема | [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]] | [[al.02.03 Rank of a matrix#^thm-square-system\|Теорема 6]] |
| [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]] | теорема | [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.02.01 Systems of linear equations#^thm-structure\|Теорема 3]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]], [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]], [[al.05.04 Bilinear and quadratic functions#^prop-1\|Пропозиція 1]], [[al.11.01 Invariant subspaces#^prop-1\|Пропозиція 1]] |
| [[al.02.03 Rank of a matrix#^prop-columns\|Пропозиція 2 і наслідок]] | теорема | [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]], [[al.02.02 Basis and dimension of a vector space#^prop-maximal\|Пропозиція 2]] | [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] |
| [[al.02.03 Rank of a matrix#^prop-echelon-columns\|Пропозиція 3]] | теорема | [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]], [[al.02.01 Systems of linear equations#^thm-three-cases\|Три випадки]] | [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] |
| [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] | теорема | [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]], [[al.02.03 Rank of a matrix#^prop-columns\|Пропозиція 2 і наслідок]], [[al.02.03 Rank of a matrix#^prop-echelon-columns\|Пропозиція 3]] | [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]], [[al.02.03 Rank of a matrix#^def-nondegenerate\|Означення 2]], [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]], [[al.02.05 Some applications of determinants#^thm-minor-rank\|Теорема 3]], [[al.05.02 Linear maps#^thm-1\|Теорема 1]], [[al.08.01 Tensor product of vector spaces#^thm-problem-2\|Задача 2 Вінберга]] |
| [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]] | теорема | [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]], [[al.02.02 Basis and dimension of a vector space#^thm-monotone\|Теорема 4]] | [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]], [[al.02.03 Rank of a matrix#^rem-one-sided\|Зауваження 2]], [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]] |
| [[al.02.03 Rank of a matrix#^def-nondegenerate\|Означення 2]] | озн. | [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] | [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.04.04 Generating sets#^thm-elementary\|Теорема 2]] |
| [[al.02.03 Rank of a matrix#^thm-square-system\|Теорема 6]] | теорема | [[al.02.03 Rank of a matrix#^thm-determinate\|Теорема 2]], [[al.02.03 Rank of a matrix#^thm-kronecker-capelli\|Теорема 1]] | [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]], [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]] |
| [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]] | теорема | [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]], [[al.02.03 Rank of a matrix#^thm-square-system\|Теорема 6]], [[al.01.08 The matrix algebra#^thm-associativity\|Асоціативність]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] | [[al.02.03 Rank of a matrix#^rem-one-sided\|Зауваження 2]], [[al.02.05 Some applications of determinants#^thm-adjugate\|Теорема 2]], [[al.05.02 Linear maps#^prop-inverse\|Обернене відображення]] |
| [[al.02.03 Rank of a matrix#^rem-one-sided\|Зауваження 2]] | теорема | [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]], [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]] | — |

## [[al.02.04 Determinants\|al.02.04 Визначники]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.02.04 Determinants#^def-multilinear\|Означення 1–2]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[al.02.04 Determinants#^rem-char2\|Зауваження 1]], [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.06.02 Eigenvectors#^thm-minors\|Задача 1 Вінберга]] |
| [[al.02.04 Determinants#^rem-char2\|Зауваження 1]] | теорема | [[al.02.04 Determinants#^def-multilinear\|Означення 1–2]] | [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]] |
| [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | теорема | — | [[an.06.01 Alternating multilinear maps#^thm-1\|Теорема 1]], [[al.02.04 Determinants#^def-determinant\|Означення 3]], [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.02.04 Determinants#^lem-sign\|Лема 1]], [[al.04.06 Homomorphisms#^def-sign\|Знак підстановки]], [[al.04.06 Homomorphisms#^thm-sign\|Приклад 6: — гомоморфізм]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.08.04 The Grassmann algebra#^def-skew\|Кососиметричне полілінійне відображення]] |
| [[al.02.04 Determinants#^def-determinant\|Означення 3]] | озн. | [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[an.06.01 Alternating multilinear maps#^thm-4\|Теорема 4]], [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]], [[al.02.04 Determinants#^lem-sign\|Лема 1]], [[al.04.01 Definition and examples#^thm-o2\|Опис]], [[al.06.02 Eigenvectors#^def-charpoly\|Означення 2]], [[al.08.04 The Grassmann algebra#^thm-60\|Зовнішній добуток функцій]], [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]] |
| [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]] | теорема | [[al.02.04 Determinants#^def-determinant\|Означення 3]], [[al.02.04 Determinants#^def-multilinear\|Означення 1–2]], [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]], [[al.02.04 Determinants#^rem-char2\|Зауваження 1]] | [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]], [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.02.04 Determinants#^lem-cofactor\|Лема 2]], [[al.02.04 Determinants#^thm-laplace\|Теорема 5]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] |
| [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]] | теорема | [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]] | [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]], [[al.09.01 Finitely generated abelian groups#^thm-minors\|Задача 3 і зауваження 2]], [[al.10.02 The commutator subgroup#^prop-2\|Речення 2]] |
| [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]] | теорема | [[al.02.04 Determinants#^def-determinant\|Означення 3]] | [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]], [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]] |
| [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]] | теорема | [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]], [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]], [[al.02.03 Rank of a matrix#^def-nondegenerate\|Означення 2]], [[al.02.03 Rank of a matrix#^prop-rank-echelon\|Пропозиція 1]] | [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]], [[al.02.05 Some applications of determinants#^thm-minor-rank\|Теорема 3]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-infinite-field\|Теорема 1]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]] |
| [[al.02.04 Determinants#^lem-sign\|Лема 1]] | теорема | [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]], [[al.02.04 Determinants#^def-determinant\|Означення 3]] | [[al.02.04 Determinants#^thm-transpose\|Теорема 3]] |
| [[al.02.04 Determinants#^thm-transpose\|Теорема 3]] | теорема | [[al.02.04 Determinants#^lem-sign\|Лема 1]], [[al.01.08 The matrix algebra#^thm-transpose\|Транспонування добутку]] | [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.02.04 Determinants#^thm-laplace\|Теорема 5]] |
| [[al.02.04 Determinants#^thm-block\|Теорема 4]] | теорема | [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.02.04 Determinants#^thm-transpose\|Теорема 3]], [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]] | [[al.02.04 Determinants#^lem-cofactor\|Лема 2]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]], [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]] |
| [[al.02.04 Determinants#^lem-cofactor\|Лема 2]] | теорема | [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]] | [[al.02.04 Determinants#^thm-laplace\|Теорема 5]] |
| [[al.02.04 Determinants#^thm-laplace\|Теорема 5]] | теорема | [[al.02.04 Determinants#^lem-cofactor\|Лема 2]], [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.02.04 Determinants#^thm-transpose\|Теорема 3]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^thm-11\|Векторний добуток; теорема 11]], [[al.02.05 Some applications of determinants#^thm-adjugate\|Теорема 2]], [[al.08.04 The Grassmann algebra#^thm-2\|Теорема 2. Співвідношення Плюккера]] |
| [[al.02.04 Determinants#^thm-product\|Теорема 6]] | теорема | [[al.02.04 Determinants#^thm-characterisation\|Теорема 1]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[an.06.02 Orientation of a finite-dimensional real vector space#^def-orientation\|Орієнтація]], [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]], [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]], [[al.05.05 Euclidean space#^thm-4-5\|Теореми 4–5]], [[al.05.06 Hermitian spaces#^thm-jacobi\|Метод Якобі і критерій Сильвестра]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]], [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]], [[al.08.04 The Grassmann algebra#^thm-3\|Теорема 3]], [[al.09.01 Finitely generated abelian groups#^thm-2\|Теорема 2]] |

## [[al.02.05 Some applications of determinants\|al.02.05 Деякі застосування визначників]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]] | теорема | [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]], [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.02.03 Rank of a matrix#^thm-square-system\|Теорема 6]], [[al.02.01 Systems of linear equations#^prop-equivalent\|Елементарні перетворення дають еквівалентну систему]], [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]] | [[al.02.05 Some applications of determinants#^thm-adjugate\|Теорема 2]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-interpolation\|Задача 1]] |
| [[al.02.05 Some applications of determinants#^thm-adjugate\|Теорема 2]] | теорема | [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]], [[al.02.04 Determinants#^thm-laplace\|Теорема 5]], [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]] | — |
| [[al.02.05 Some applications of determinants#^thm-minor-rank\|Теорема 3]] | теорема | [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]], [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]] | — |

## [[al.03.01 Construction and basic properties of the polynomial algebra\|al.03.01 Побудова й основні властивості алгебри многочленів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]] | озн. | [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]], [[al.01.07 Algebras#^thm-structure-constants\|Таблиця множення базису]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]], [[al.03.01 Construction and basic properties of the polynomial algebra#^def-power-series\|Зауваження 4]], [[al.03.02 General properties of polynomial roots#^thm-vieta\|Формули Вієта]], [[al.03.02 General properties of polynomial roots#^prop-derivative\|Пропозиція 1]] |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]], [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]], [[al.03.06 Polynomials with rational coefficients#^thm-gauss\|Теорема 2]], [[al.03.07 Polynomials in several variables#^prop-domain\|Пропозиція 1]] |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^def-power-series\|Зауваження 4]] | озн. | [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]] | — |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-infinite-field\|Теорема 1]] | теорема | [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.02.01 Systems of linear equations#^thm-homogeneous\|Теорема 2]] | [[al.03.07 Polynomials in several variables#^thm-functions\|Теорема 1]] |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-interpolation\|Задача 1]] | теорема | [[al.02.05 Some applications of determinants#^thm-cramer\|Теорема 1]] | [[al.03.06 Polynomials with rational coefficients#^thm-kronecker\|Метод Кронекера]] |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]], [[al.01.03 Rings and fields#^def-field\|Поле]] | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-bezout\|Теорема Безу]], [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]], [[al.03.10 The field of rational functions#^prop-integer-part\|Пропозиція 2]], [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]] |
| [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-bezout\|Теорема Безу]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] | [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]] |

## [[al.03.02 General properties of polynomial roots\|al.03.02 Загальні властивості коренів многочленів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-bezout\|Теорема Безу]] | [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]], [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]], [[al.03.03 Fundamental theorem of algebra#^def-alg-closed\|Означення]], [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]] |
| [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]] | теорема | [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]], [[al.01.03 Rings and fields#^prop-field-no-zero-divisors\|У полі немає дільників нуля]] | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]], [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]], [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] |
| [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]] | озн. | [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]] | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]], [[al.03.04 Roots of polynomials with real coefficients#^def-sign-changes\|Означення]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]] |
| [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]] | теорема | [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]], [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]] | [[al.03.02 General properties of polynomial roots#^thm-vieta\|Формули Вієта]], [[al.03.03 Fundamental theorem of algebra#^cor-splits\|Наслідки 1–2]], [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]], [[al.06.05 Functions of a linear operator#^prop-1\|Пропозиція 1]] |
| [[al.03.02 General properties of polynomial roots#^thm-vieta\|Формули Вієта]] | теорема | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]], [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]] | [[al.03.08 Symmetric polynomials#^thm-roots\|Формула]] |
| [[al.03.02 General properties of polynomial roots#^prop-derivative\|Пропозиція 1]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^def-polynomial-algebra\|Означення]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[al.03.02 General properties of polynomial roots#^prop-taylor\|Пропозиція 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-derivative-changes\|Лема 3]] |
| [[al.03.02 General properties of polynomial roots#^prop-taylor\|Пропозиція 2]] | теорема | [[al.03.02 General properties of polynomial roots#^prop-derivative\|Пропозиція 1]], [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]] | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]], [[al.03.03 Fundamental theorem of algebra#^lem-dalembert\|Лема 6]] |
| [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]] | теорема | [[al.03.02 General properties of polynomial roots#^prop-taylor\|Пропозиція 2]], [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-conjugate\|Теорема 1]], [[al.03.04 Roots of polynomials with real coefficients#^lem-parity\|Лема 1]], [[al.03.04 Roots of polynomials with real coefficients#^lem-rolle\|Лема 2]], [[al.06.05 Functions of a linear operator#^prop-1\|Пропозиція 1]], [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]] |

## [[al.03.03 Fundamental theorem of algebra\|al.03.03 Основна теорема алгебри комплексних чисел]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]] | теорема | [[al.03.03 Fundamental theorem of algebra#^lem-dalembert\|Лема 6]], [[al.03.03 Fundamental theorem of algebra#^lem-subsequence\|Лема 4]], [[al.03.03 Fundamental theorem of algebra#^lem-growth\|Лема 5]] | [[al.03.03 Fundamental theorem of algebra#^cor-splits\|Наслідки 1–2]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]], [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]] |
| [[al.03.03 Fundamental theorem of algebra#^def-alg-closed\|Означення]] | озн. | [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]] | — |
| [[al.03.03 Fundamental theorem of algebra#^def-convergence\|Означення 1–2]] | озн. | [[an.02.05 Sequences. Limits. Convergence#^def-convergence\|Збіжна послідовність]] | [[al.03.03 Fundamental theorem of algebra#^lem-limits\|Леми 1–3]] |
| [[al.03.03 Fundamental theorem of algebra#^lem-limits\|Леми 1–3]] | теорема | [[al.03.03 Fundamental theorem of algebra#^def-convergence\|Означення 1–2]] | [[al.03.03 Fundamental theorem of algebra#^lem-subsequence\|Лема 4]], [[al.03.03 Fundamental theorem of algebra#^lem-growth\|Лема 5]] |
| [[al.03.03 Fundamental theorem of algebra#^lem-subsequence\|Лема 4]] | теорема | [[an.02.07 Compact spaces. Elementary properties#^thm-bolzano-weierstrass\|Теорема 25]], [[al.03.03 Fundamental theorem of algebra#^lem-limits\|Леми 1–3]] | [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]] |
| [[al.03.03 Fundamental theorem of algebra#^lem-growth\|Лема 5]] | теорема | [[al.03.03 Fundamental theorem of algebra#^lem-limits\|Леми 1–3]] | [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]] |
| [[al.03.03 Fundamental theorem of algebra#^lem-dalembert\|Лема 6]] | теорема | [[al.03.02 General properties of polynomial roots#^prop-taylor\|Пропозиція 2]], [[al.01.04 The field of complex numbers#^thm-roots\|Корені -го степеня]] | [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]] |
| [[al.03.03 Fundamental theorem of algebra#^cor-splits\|Наслідки 1–2]] | теорема | [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]] | [[al.03.04 Roots of polynomials with real coefficients#^cor-real-factorization\|Наслідок]], [[al.03.09 Cubic equations#^cor-multiple\|Наслідок]] |

## [[al.03.04 Roots of polynomials with real coefficients\|al.03.04 Корені многочленів з дійсними коефіцієнтами]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.04 Roots of polynomials with real coefficients#^thm-conjugate\|Теорема 1]] | теорема | [[al.01.04 The field of complex numbers#^prop-conjugation\|Властивості спряження]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]] | [[al.03.04 Roots of polynomials with real coefficients#^cor-real-factorization\|Наслідок]] |
| [[al.03.04 Roots of polynomials with real coefficients#^cor-real-factorization\|Наслідок]] | теорема | [[al.03.04 Roots of polynomials with real coefficients#^thm-conjugate\|Теорема 1]], [[al.03.03 Fundamental theorem of algebra#^cor-splits\|Наслідки 1–2]] | — |
| [[al.03.04 Roots of polynomials with real coefficients#^def-sign-changes\|Означення]] | озн. | [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]] | [[al.03.04 Roots of polynomials with real coefficients#^lem-derivative-changes\|Лема 3]], [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]], [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]] |
| [[al.03.04 Roots of polynomials with real coefficients#^thm-descartes\|Теорема 2]] | теорема | [[al.03.04 Roots of polynomials with real coefficients#^lem-parity\|Лема 1]], [[al.03.04 Roots of polynomials with real coefficients#^lem-rolle\|Лема 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-derivative-changes\|Лема 3]], [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]] | — |
| [[al.03.04 Roots of polynomials with real coefficients#^lem-parity\|Лема 1]] | теорема | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-descartes\|Теорема 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]] |
| [[al.03.04 Roots of polynomials with real coefficients#^lem-rolle\|Лема 2]] | теорема | [[an.03.02 Real functions of a real variable. One-sided continuity#^thm-rolle\|Теорема 4]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-descartes\|Теорема 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]] |
| [[al.03.04 Roots of polynomials with real coefficients#^lem-derivative-changes\|Лема 3]] | теорема | [[al.03.04 Roots of polynomials with real coefficients#^def-sign-changes\|Означення]], [[al.03.02 General properties of polynomial roots#^prop-derivative\|Пропозиція 1]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-descartes\|Теорема 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]] |
| [[al.03.04 Roots of polynomials with real coefficients#^lem-reflect\|Лема 4]] | теорема | [[al.03.04 Roots of polynomials with real coefficients#^def-sign-changes\|Означення]], [[al.03.04 Roots of polynomials with real coefficients#^lem-rolle\|Лема 2]], [[al.03.04 Roots of polynomials with real coefficients#^lem-derivative-changes\|Лема 3]], [[al.03.04 Roots of polynomials with real coefficients#^lem-parity\|Лема 1]] | [[al.03.04 Roots of polynomials with real coefficients#^thm-descartes\|Теорема 2]] |

## [[al.03.05 Divisibility in Euclidean rings\|al.03.05 Теорія подільності в евклідових кільцях]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]] | озн. | [[al.01.03 Rings and fields#^def-zero-divisor\|Дільник нуля; кільце без дільників нуля]] | [[al.03.05 Divisibility in Euclidean rings#^def-associates\|Подільність і асоційованість]], [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]], [[al.03.10 The field of rational functions#^def-quot\|Поле відношень]], [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]] |
| [[al.03.05 Divisibility in Euclidean rings#^def-associates\|Подільність і асоційованість]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]], [[al.01.03 Rings and fields#^def-invertible\|Оборотний елемент]] | [[al.03.05 Divisibility in Euclidean rings#^def-gcd\|Означення 3]], [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] |
| [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]], [[al.09.02 Ideals and quotient rings#^thm-2\|Теорема 2]] |
| [[al.03.05 Divisibility in Euclidean rings#^def-gcd\|Означення 3]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-associates\|Подільність і асоційованість]] | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]], [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]] |
| [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]], [[al.03.05 Divisibility in Euclidean rings#^def-gcd\|Означення 3]] | [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]], [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]], [[al.03.10 The field of rational functions#^prop-reduced\|Пропозиція 1]], [[al.03.10 The field of rational functions#^prop-coprime\|Пропозиція 3]] |
| [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-associates\|Подільність і асоційованість]] | [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]], [[al.03.10 The field of rational functions#^def-simple\|Означення 1]], [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]], [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]], [[al.09.07 Factorization into primes#^thm-1\|Теорема 1]] |
| [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] | [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]], [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]], [[al.03.10 The field of rational functions#^prop-coprime\|Пропозиція 3]], [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]] |
| [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]], [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]] | [[al.03.05 Divisibility in Euclidean rings#^cor-divisors\|Наслідок]], [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]], [[al.03.10 The field of rational functions#^thm-partial\|Теорема 1]], [[al.09.02 Ideals and quotient rings#^thm-two-squares\|Задачі 4–5 Вінберга]], [[al.09.07 Factorization into primes#^thm-2\|Теорема 2]] |
| [[al.03.05 Divisibility in Euclidean rings#^cor-divisors\|Наслідок]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]] | — |

## [[al.03.06 Polynomials with rational coefficients\|al.03.06 Многочлени з раціональними коефіцієнтами]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]], [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]] | [[al.03.06 Polynomials with rational coefficients#^cor-monic\|Наслідок]], [[al.09.07 Factorization into primes#^thm-3\|Теорема 3]] |
| [[al.03.06 Polynomials with rational coefficients#^cor-monic\|Наслідок]] | теорема | [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]] | — |
| [[al.03.06 Polynomials with rational coefficients#^def-primitive\|Означення]] | озн. | [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]] | [[al.03.06 Polynomials with rational coefficients#^thm-gauss\|Теорема 2]] |
| [[al.03.06 Polynomials with rational coefficients#^thm-gauss\|Теорема 2]] | теорема | [[al.03.06 Polynomials with rational coefficients#^def-primitive\|Означення]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]] | [[al.03.06 Polynomials with rational coefficients#^cor-gauss\|Наслідок]], [[al.09.07 Factorization into primes#^lemma-1\|Лема 1]] |
| [[al.03.06 Polynomials with rational coefficients#^cor-gauss\|Наслідок]] | теорема | [[al.03.06 Polynomials with rational coefficients#^thm-gauss\|Теорема 2]] | [[al.03.06 Polynomials with rational coefficients#^thm-kronecker\|Метод Кронекера]] |
| [[al.03.06 Polynomials with rational coefficients#^thm-kronecker\|Метод Кронекера]] | теорема | [[al.03.06 Polynomials with rational coefficients#^cor-gauss\|Наслідок]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-interpolation\|Задача 1]] | — |

## [[al.03.07 Polynomials in several variables\|al.03.07 Многочлени від кількох змінних]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.07 Polynomials in several variables#^def-mv-algebra\|Означення]] | озн. | — | [[al.03.07 Polynomials in several variables#^def-homogeneous\|Однорідність і степінь]] |
| [[al.03.07 Polynomials in several variables#^def-homogeneous\|Однорідність і степінь]] | озн. | [[al.03.07 Polynomials in several variables#^def-mv-algebra\|Означення]] | [[al.05.01 Subspaces#^def-grading\|Градуювання]] |
| [[al.03.07 Polynomials in several variables#^prop-domain\|Пропозиція 1]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-degree\|Властивості степеня]] | [[al.03.07 Polynomials in several variables#^cor-dense\|Наслідок]], [[al.07.05 Quadrics#^thm-1\|Теорема 1]] |
| [[al.03.07 Polynomials in several variables#^thm-functions\|Теорема 1]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-infinite-field\|Теорема 1]] | [[al.03.07 Polynomials in several variables#^cor-dense\|Наслідок]], [[al.09.07 Factorization into primes#^lemma-2\|Лема 2]] |
| [[al.03.07 Polynomials in several variables#^cor-dense\|Наслідок]] | теорема | [[al.03.07 Polynomials in several variables#^thm-functions\|Теорема 1]], [[al.03.07 Polynomials in several variables#^prop-domain\|Пропозиція 1]] | [[al.07.05 Quadrics#^thm-1\|Теорема 1]] |
| [[al.03.07 Polynomials in several variables#^def-lex\|Лексикографічний порядок]] | озн. | — | [[al.03.07 Polynomials in several variables#^prop-lex\|Пропозиція 2]], [[al.03.08 Symmetric polynomials#^lem-1\|Лема 1]], [[al.09.04 Noetherian rings#^def-groebner\|Старший моном, базис Ґребнера]] |
| [[al.03.07 Polynomials in several variables#^prop-lex\|Пропозиція 2]] | теорема | [[al.03.07 Polynomials in several variables#^def-lex\|Лексикографічний порядок]] | [[al.03.07 Polynomials in several variables#^prop-leading\|Пропозиція 3]] |
| [[al.03.07 Polynomials in several variables#^prop-leading\|Пропозиція 3]] | теорема | [[al.03.07 Polynomials in several variables#^prop-lex\|Пропозиція 2]] | [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]], [[al.03.08 Symmetric polynomials#^lem-2\|Лема 2]] |

## [[al.03.08 Symmetric polynomials\|al.03.08 Симетричні многочлени]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.08 Symmetric polynomials#^def-symmetric\|Означення 1]] | озн. | — | [[al.03.08 Symmetric polynomials#^lem-1\|Лема 1]] |
| [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]] | теорема | [[al.03.08 Symmetric polynomials#^lem-1\|Лема 1]], [[al.03.08 Symmetric polynomials#^lem-2\|Лема 2]], [[al.03.07 Polynomials in several variables#^prop-leading\|Пропозиція 3]] | [[al.03.08 Symmetric polynomials#^thm-roots\|Формула]], [[al.03.09 Cubic equations#^thm-lagrange\|Резольвенти Лагранжа]] |
| [[al.03.08 Symmetric polynomials#^lem-1\|Лема 1]] | теорема | [[al.03.08 Symmetric polynomials#^def-symmetric\|Означення 1]], [[al.03.07 Polynomials in several variables#^def-lex\|Лексикографічний порядок]] | [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]] |
| [[al.03.08 Symmetric polynomials#^lem-2\|Лема 2]] | теорема | [[al.03.07 Polynomials in several variables#^prop-leading\|Пропозиція 3]] | [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]], [[al.03.09 Cubic equations#^thm-eq28\|Формула]] |
| [[al.03.08 Symmetric polynomials#^thm-roots\|Формула]] | теорема | [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]], [[al.03.02 General properties of polynomial roots#^thm-vieta\|Формули Вієта]] | [[al.03.09 Cubic equations#^def-discriminant\|Означення]] |

## [[al.03.09 Cubic equations\|al.03.09 Кубічні рівняння]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.09 Cubic equations#^def-discriminant\|Означення]] | озн. | [[al.03.08 Symmetric polynomials#^thm-roots\|Формула]] | [[al.03.09 Cubic equations#^cor-multiple\|Наслідок]], [[al.03.09 Cubic equations#^thm-eq28\|Формула]] |
| [[al.03.09 Cubic equations#^cor-multiple\|Наслідок]] | теорема | [[al.03.09 Cubic equations#^def-discriminant\|Означення]], [[al.03.03 Fundamental theorem of algebra#^cor-splits\|Наслідки 1–2]] | — |
| [[al.03.09 Cubic equations#^thm-eq28\|Формула]] | теорема | [[al.03.09 Cubic equations#^def-discriminant\|Означення]], [[al.03.08 Symmetric polynomials#^lem-2\|Лема 2]] | — |
| [[al.03.09 Cubic equations#^thm-lagrange\|Резольвенти Лагранжа]] | теорема | [[al.03.08 Symmetric polynomials#^thm-fundamental\|Теорема 1]], [[al.01.04 The field of complex numbers#^thm-roots\|Корені -го степеня]] | — |

## [[al.03.10 The field of rational functions\|al.03.10 Поле раціональних дробів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.03.10 The field of rational functions#^def-quot\|Поле відношень]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]] | [[al.03.10 The field of rational functions#^prop-reduced\|Пропозиція 1]], [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]] |
| [[al.03.10 The field of rational functions#^prop-reduced\|Пропозиція 1]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.03.10 The field of rational functions#^def-quot\|Поле відношень]] | — |
| [[al.03.10 The field of rational functions#^prop-integer-part\|Пропозиція 2]] | теорема | [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] | [[al.03.10 The field of rational functions#^prop-coprime\|Пропозиція 3]] |
| [[al.03.10 The field of rational functions#^prop-coprime\|Пропозиція 3]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-euclid\|Теорема 1]], [[al.03.10 The field of rational functions#^prop-integer-part\|Пропозиція 2]], [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]] | [[al.03.10 The field of rational functions#^thm-partial\|Теорема 1]] |
| [[al.03.10 The field of rational functions#^def-simple\|Означення 1]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] | — |
| [[al.03.10 The field of rational functions#^thm-partial\|Теорема 1]] | теорема | [[al.03.10 The field of rational functions#^prop-coprime\|Пропозиція 3]], [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]] | [[an.05.04 Linear equations with constant coefficients#^thm-20\|Теорема 20]] |

## [[al.04.01 Definition and examples\|al.04.01 Означення й приклади]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.01 Definition and examples#^def-transformation-group\|Означення 1]] | озн. | [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]], [[al.04.02 Groups in geometry and physics#^prop-figure-equivalence\|Рівність фігур — еквівалентність]] |
| [[al.04.01 Definition and examples#^def-group\|Означення 2]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | [[al.04.01 Definition and examples#^prop-group-basics\|Наслідки аксіом]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]], [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]], [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]], [[al.10.01 Direct and semidirect products#^def-direct\|Означення 1–2]] |
| [[al.04.01 Definition and examples#^prop-group-basics\|Наслідки аксіом]] | теорема | [[al.04.01 Definition and examples#^def-group\|Означення 2]], [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | [[al.04.04 Generating sets#^prop-generated\|— найменша підгрупа, що містить]] |
| [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]] | озн. | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.04.01 Definition and examples#^def-group\|Означення 2]] | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]], [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]], [[al.04.04 Generating sets#^def-generated\|Формула]], [[al.04.04 Generating sets#^prop-generated\|— найменша підгрупа, що містить]], [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]], [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] |
| [[al.04.01 Definition and examples#^thm-o2\|Опис]] | теорема | [[al.02.04 Determinants#^def-determinant\|Означення 3]] | [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]] |

## [[al.04.02 Groups in geometry and physics\|al.04.02 Групи в геометрії й фізиці]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]] | озн. | [[al.04.01 Definition and examples#^def-transformation-group\|Означення 1]] | [[al.04.02 Groups in geometry and physics#^prop-figure-equivalence\|Рівність фігур — еквівалентність]], [[al.04.02 Groups in geometry and physics#^def-transitive\|Означення 1]], [[al.04.02 Groups in geometry and physics#^cor-euclid-affine\|Наслідок]], [[al.04.05 Partition into cosets#^def-orbit\|Орбіта; стабілізатор]] |
| [[al.04.02 Groups in geometry and physics#^prop-figure-equivalence\|Рівність фігур — еквівалентність]] | твердж. | [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[al.04.01 Definition and examples#^def-transformation-group\|Означення 1]] | — |
| [[al.04.02 Groups in geometry and physics#^def-transitive\|Означення 1]] | озн. | [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]] | [[al.04.05 Partition into cosets#^def-orbit\|Орбіта; стабілізатор]] |
| [[al.04.02 Groups in geometry and physics#^prop-conj\|Формула]] | твердж. | — | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]], [[al.07.02 Affine maps#^prop-5\|Пропозиція 5]] |
| [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]] | теорема | [[al.04.02 Groups in geometry and physics#^prop-conj\|Формула]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]] | [[al.04.02 Groups in geometry and physics#^def-affine-group\|Повна афінна група]], [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]], [[al.04.02 Groups in geometry and physics#^def-galilei\|Група Галілея]], [[al.04.02 Groups in geometry and physics#^def-poincare\|Група Пуанкаре]] |
| [[al.04.02 Groups in geometry and physics#^def-affine-group\|Повна афінна група]] | озн. | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]], [[an.03.01 Affine spaces#^def-affine-map\|Афінне відображення]] | — |
| [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]] | теорема | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]], [[al.04.01 Definition and examples#^thm-o2\|Опис]] | [[al.04.02 Groups in geometry and physics#^cor-euclid-affine\|Наслідок]], [[al.04.06 Homomorphisms#^thm-sym-perm\|Приклади 14, 15, 19: симетрії й підстановки]], [[al.07.04 Euclidean affine spaces#^def-sym\|Група симетрій]] |
| [[al.04.02 Groups in geometry and physics#^cor-euclid-affine\|Наслідок]] | наслідок | [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]], [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]] | — |
| [[al.04.02 Groups in geometry and physics#^def-galilei\|Група Галілея]] | озн. | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]] | — |
| [[al.04.02 Groups in geometry and physics#^def-poincare\|Група Пуанкаре]] | озн. | [[al.04.02 Groups in geometry and physics#^thm-trans-g\|Пропозиція 1]], [[an.03.01 Affine spaces#^def-pseudo\|Узагальнений евклідів простір]] | [[al.04.02 Groups in geometry and physics#^prop-lorentz-boost\|Бусти Лоренца]] |
| [[al.04.02 Groups in geometry and physics#^prop-lorentz-boost\|Бусти Лоренца]] | твердж. | [[al.04.02 Groups in geometry and physics#^def-poincare\|Група Пуанкаре]] | — |

## [[al.04.03 Cyclic groups\|al.04.03 Циклічні групи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]] | твердж. | [[al.04.01 Definition and examples#^def-group\|Означення 2]], [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]] | [[al.04.03 Cyclic groups#^def-order\|Порядок елемента]], [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.04.03 Cyclic groups#^thm-classification\|Теорема 1]] |
| [[al.04.03 Cyclic groups#^def-order\|Порядок елемента]] | озн. | [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]] | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]], [[al.09.01 Finitely generated abelian groups#^prop-3\|Означення 7, пропозиція 3 і наслідок]] |
| [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]] | теорема | [[al.04.03 Cyclic groups#^def-order\|Порядок елемента]], [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]], [[al.01.05 Residue rings#^def-congruence\|Порівнянність і лишки]] | [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]], [[al.04.03 Cyclic groups#^def-cyclic\|Означення 1]], [[al.04.03 Cyclic groups#^thm-classification\|Теорема 1]], [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]], [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]] |
| [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]] | теорема | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.03.05 Divisibility in Euclidean rings#^def-gcd\|Означення 3]], [[al.03.05 Divisibility in Euclidean rings#^lem-euclid\|Лема 1]] | [[al.04.03 Cyclic groups#^thm-generators\|Пропозиція 3]], [[al.09.01 Finitely generated abelian groups#^prop-units\|Задачі 11–12]] |
| [[al.04.03 Cyclic groups#^def-cyclic\|Означення 1]] | озн. | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]] | — |
| [[al.04.03 Cyclic groups#^thm-generators\|Пропозиція 3]] | теорема | [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]] | — |
| [[al.04.03 Cyclic groups#^thm-classification\|Теорема 1]] | теорема | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.04.03 Cyclic groups#^prop-exp-law\|Формула]], [[al.01.05 Residue rings#^thm-zn-ring\|— кільце]] | — |
| [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]] | теорема | [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]], [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]] | [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]], [[al.10.05 Simple groups#^prop-abelian\|Абелеві атоми]] |

## [[al.04.04 Generating sets\|al.04.04 Системи твірних]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.04 Generating sets#^def-generated\|Формула]] | озн. | [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]], [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]] | [[al.04.04 Generating sets#^prop-generated\|— найменша підгрупа, що містить]], [[al.04.04 Generating sets#^thm-transpositions\|Теорема 1]], [[al.10.02 The commutator subgroup#^def-commutator\|Комутатор, комутант]] |
| [[al.04.04 Generating sets#^prop-generated\|— найменша підгрупа, що містить]] | твердж. | [[al.04.04 Generating sets#^def-generated\|Формула]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]], [[al.04.01 Definition and examples#^prop-group-basics\|Наслідки аксіом]] | — |
| [[al.04.04 Generating sets#^thm-transpositions\|Теорема 1]] | теорема | [[al.04.04 Generating sets#^def-generated\|Формула]] | [[al.04.06 Homomorphisms#^thm-sym-perm\|Приклади 14, 15, 19: симетрії й підстановки]], [[al.10.02 The commutator subgroup#^prop-1\|Речення 1]] |
| [[al.04.04 Generating sets#^thm-elementary\|Теорема 2]] | теорема | [[al.02.01 Systems of linear equations#^thm-elementary-matrices\|Елементарні матриці]], [[al.02.01 Systems of linear equations#^thm-echelon\|Теорема 1]], [[al.02.03 Rank of a matrix#^def-nondegenerate\|Означення 2]] | [[al.10.02 The commutator subgroup#^prop-2\|Речення 2]] |

## [[al.04.05 Partition into cosets\|al.04.05 Розбиття на суміжні класи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]] | озн. | [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]], [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | [[al.04.05 Partition into cosets#^thm-lagrange\|Теорема 1]], [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]], [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]], [[al.10.03 Group actions#^def-stabilizer\|Стабілізатор; ізоморфізм дій]] |
| [[al.04.05 Partition into cosets#^thm-lagrange\|Теорема 1]] | теорема | [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]] | [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]], [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]], [[al.05.04 Bilinear and quadratic functions#^lemma-1\|Лема 1]] |
| [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]] | наслідок | [[al.04.05 Partition into cosets#^thm-lagrange\|Теорема 1]], [[al.04.03 Cyclic groups#^thm-order\|Пропозиція 1]], [[al.04.03 Cyclic groups#^def-order\|Порядок елемента]] | [[al.04.05 Partition into cosets#^thm-euler\|Теорема Ейлера]], [[al.09.01 Finitely generated abelian groups#^thm-4\|Теорема 4]], [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]] |
| [[al.04.05 Partition into cosets#^thm-euler\|Теорема Ейлера]] | теорема | [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]], [[al.01.05 Residue rings#^prop-units\|Задача 1 Вінберга: оборотні в]] | — |
| [[al.04.05 Partition into cosets#^def-orbit\|Орбіта; стабілізатор]] | озн. | [[al.04.02 Groups in geometry and physics#^def-figure-equivalence\|Рівність фігур щодо групи]], [[al.04.02 Groups in geometry and physics#^def-transitive\|Означення 1]] | [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]], [[al.10.03 Group actions#^def-orbits\|Орбіта, транзитивність, спряжені елементи]] |
| [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]] | теорема | [[al.04.05 Partition into cosets#^def-orbit\|Орбіта; стабілізатор]], [[al.04.05 Partition into cosets#^thm-lagrange\|Теорема 1]] | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]], [[al.04.06 Homomorphisms#^thm-sym-perm\|Приклади 14, 15, 19: симетрії й підстановки]], [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]] |
| [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] | озн. | [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]], [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]] | [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]], [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.10.01 Direct and semidirect products#^lemma-1\|Лема 1]], [[al.10.01 Direct and semidirect products#^def-semidirect\|Означення 4]], [[al.10.05 Simple groups#^def-simple\|Означення 1]] |
| [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]] | теорема | [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]], [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]], [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] |

## [[al.04.06 Homomorphisms\|al.04.06 Гомоморфізми]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] | озн. | [[al.04.01 Definition and examples#^def-group\|Означення 2]], [[al.04.01 Definition and examples#^def-subgroup\|Означення 3]] | [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.09.01 Finitely generated abelian groups#^prop-2\|Пропозиція 2]], [[al.10.01 Direct and semidirect products#^def-aut\|Автоморфізми, центр]], [[al.10.03 Group actions#^def-action\|Дія]] |
| [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]] | твердж. | [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]], [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]], [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]], [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]], [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]] |
| [[al.04.06 Homomorphisms#^def-sign\|Знак підстановки]] | озн. | [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[al.04.06 Homomorphisms#^thm-sign\|Приклад 6: — гомоморфізм]], [[al.10.02 The commutator subgroup#^prop-1\|Речення 1]] |
| [[al.04.06 Homomorphisms#^thm-sign\|Приклад 6: — гомоморфізм]] | теорема | [[al.04.06 Homomorphisms#^def-sign\|Знак підстановки]], [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[an.06.01 Alternating multilinear maps#^thm-1\|Теорема 1]], [[al.04.06 Homomorphisms#^prop-sign-cycles\|Задача 1: знак через цикли]] |
| [[al.04.06 Homomorphisms#^prop-sign-cycles\|Задача 1: знак через цикли]] | твердж. | [[al.04.06 Homomorphisms#^thm-sign\|Приклад 6: — гомоморфізм]] | [[al.10.05 Simple groups#^lem-1\|Лема 1]] |
| [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | теорема | [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]], [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]] | [[al.04.06 Homomorphisms#^thm-sym-perm\|Приклади 14, 15, 19: симетрії й підстановки]], [[al.07.04 Euclidean affine spaces#^def-sym\|Група симетрій]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]], [[al.09.02 Ideals and quotient rings#^thm-1\|Теорема 1]], [[al.09.03 Modules over principal ideal domains#^thm-1\|Теорема 1]], [[al.10.01 Direct and semidirect products#^thm-inner\|Внутрішні автоморфізми]], [[al.10.01 Direct and semidirect products#^thm-external\|Зовнішній напівпрямий добуток]], [[al.10.02 The commutator subgroup#^thm-1\|Теорема 1]], [[al.10.05 Simple groups#^thm-jordan-holder\|Теорема Жордана — Гьольдера]], [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]], [[al.11.01 Invariant subspaces#^def-representation\|Означення 1]] |
| [[al.04.06 Homomorphisms#^thm-sym-perm\|Приклади 14, 15, 19: симетрії й підстановки]] | теорема | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]], [[al.04.04 Generating sets#^thm-transpositions\|Теорема 1]], [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]], [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]] | — |

## [[al.05.01 Subspaces\|al.05.01 Підпростори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.01 Subspaces#^def-compatible\|Означення 1]] | озн. | [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]] | [[al.05.01 Subspaces#^thm-1\|Теорема 1]], [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]] |
| [[al.05.01 Subspaces#^def-sum\|Означення 2]] | озн. | [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | [[al.05.01 Subspaces#^def-sum-k\|Означення 4]], [[al.07.01 Affine spaces#^thm-3\|Теорема 3]], [[al.07.06 Projective spaces#^def-1\|Означення 1]] |
| [[al.05.01 Subspaces#^thm-1\|Теорема 1]] | теорема | [[al.05.01 Subspaces#^def-compatible\|Означення 1]], [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | [[al.05.01 Subspaces#^cor-grassmann\|Наслідок]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]] |
| [[al.05.01 Subspaces#^cor-grassmann\|Наслідок]] | теорема | [[al.05.01 Subspaces#^thm-1\|Теорема 1]] | [[al.07.06 Projective spaces#^thm-task1\|Задача 1 Вінберга]], [[al.07.06 Projective spaces#^thm-2\|Теорема 2]] |
| [[al.05.01 Subspaces#^def-independent\|Означення 3]] | озн. | [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | [[al.05.01 Subspaces#^prop-1\|Пропозиція 1]], [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]], [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]] |
| [[al.05.01 Subspaces#^def-sum-k\|Означення 4]] | озн. | [[al.05.01 Subspaces#^def-sum\|Означення 2]] | [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]] |
| [[al.05.01 Subspaces#^prop-1\|Пропозиція 1]] | теорема | [[al.05.01 Subspaces#^def-independent\|Означення 3]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | — |
| [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]] | озн. | [[al.05.01 Subspaces#^def-independent\|Означення 3]], [[al.05.01 Subspaces#^def-sum-k\|Означення 4]] | [[al.05.01 Subspaces#^def-grading\|Градуювання]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]], [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]], [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]] |
| [[al.05.01 Subspaces#^def-grading\|Градуювання]] | озн. | [[al.03.07 Polynomials in several variables#^def-homogeneous\|Однорідність і степінь]], [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]], [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]] | [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]] |

## [[al.05.02 Linear maps\|al.05.02 Лінійні відображення]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.02 Linear maps#^def-linear\|Означення 1]] | озн. | [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]], [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] | [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]], [[al.05.02 Linear maps#^prop-operations\|Операції]], [[al.05.03 The dual space#^def-linear-function\|Означення 1]], [[al.06.01 The matrix of a linear operator#^def-operator\|Означення 1]], [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]], [[al.11.01 Invariant subspaces#^def-morphism\|Означення 2]] |
| [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]] | теорема | [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]], [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]] | [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.05.03 The dual space#^prop-coefficients\|Формула]], [[al.05.03 The dual space#^thm-1\|Теорема 1]], [[al.06.01 The matrix of a linear operator#^thm-matrix-determines\|Оператор визначається матрицею; координати образу]], [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] |
| [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]] | озн. | [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]], [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.05.02 Linear maps#^thm-1\|Теорема 1]], [[al.05.02 Linear maps#^thm-product\|Матриця добутку]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]], [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]] |
| [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]] | озн. | [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | [[al.05.02 Linear maps#^thm-2\|Теорема 2]], [[al.05.02 Linear maps#^prop-inverse\|Обернене відображення]], [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]] |
| [[al.05.02 Linear maps#^thm-1\|Теорема 1]] | теорема | [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]], [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]] | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] |
| [[al.05.02 Linear maps#^thm-2\|Теорема 2]] | теорема | [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]] | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]], [[al.06.05 Functions of a linear operator#^prop-1\|Пропозиція 1]] |
| [[al.05.02 Linear maps#^prop-operations\|Операції]] | теорема | [[al.05.02 Linear maps#^def-linear\|Означення 1]] | [[al.05.03 The dual space#^def-dual\|Означення 2]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] |
| [[al.05.02 Linear maps#^thm-product\|Матриця добутку]] | теорема | [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.01.08 The matrix algebra#^def-matrix-product\|Добуток матриць]] | [[al.05.02 Linear maps#^prop-inverse\|Обернене відображення]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] |
| [[al.05.02 Linear maps#^prop-inverse\|Обернене відображення]] | теорема | [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]], [[al.05.02 Linear maps#^thm-product\|Матриця добутку]], [[al.02.03 Rank of a matrix#^thm-invertible\|Теорема 7]] | — |

## [[al.05.03 The dual space\|al.05.03 Спряжений простір]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.03 The dual space#^def-linear-function\|Означення 1]] | озн. | [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[al.05.03 The dual space#^prop-coefficients\|Формула]], [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]] |
| [[al.05.03 The dual space#^prop-coefficients\|Формула]] | теорема | [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.05.03 The dual space#^def-linear-function\|Означення 1]], [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]], [[al.01.06 Vector spaces#^thm-coordinates-iso\|Пропозиція 1]] | [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]], [[al.05.03 The dual space#^thm-2\|Теорема 2]] |
| [[al.05.03 The dual space#^def-dual\|Означення 2]] | озн. | [[al.05.02 Linear maps#^prop-operations\|Операції]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | [[al.05.03 The dual space#^def-annihilator\|Означення 3]], [[al.08.01 Tensor product of vector spaces#^thm-problem-1\|Задача 1 Вінберга]], [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]] |
| [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]] | озн. | [[al.05.03 The dual space#^prop-coefficients\|Формула]], [[al.02.02 Basis and dimension of a vector space#^def-basis\|Означення 2, 3]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | [[al.05.03 The dual space#^thm-1\|Теорема 1]], [[al.05.03 The dual space#^cor-1\|Наслідок]], [[al.05.03 The dual space#^thm-2\|Теорема 2]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]], [[al.08.02 The tensor algebra of a vector space#^thm-transformation\|Закон перетворення]] |
| [[al.05.03 The dual space#^thm-1\|Теорема 1]] | теорема | [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]], [[al.01.06 Vector spaces#^def-isomorphism-vs\|Означення 3: ізоморфізм просторів]], [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]] | [[al.05.03 The dual space#^cor-1\|Наслідок]], [[al.05.03 The dual space#^def-annihilator\|Означення 3]], [[al.05.03 The dual space#^thm-3\|Теорема 3]] |
| [[al.05.03 The dual space#^cor-1\|Наслідок]] | теорема | [[al.05.03 The dual space#^thm-1\|Теорема 1]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]] | — |
| [[al.05.03 The dual space#^def-annihilator\|Означення 3]] | озн. | [[al.05.03 The dual space#^def-dual\|Означення 2]], [[al.05.03 The dual space#^thm-1\|Теорема 1]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]] | [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]] |
| [[al.05.03 The dual space#^thm-2\|Теорема 2]] | теорема | [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]], [[al.05.03 The dual space#^prop-coefficients\|Формула]] | [[al.05.03 The dual space#^thm-3\|Теорема 3]], [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]], [[al.05.04 Bilinear and quadratic functions#^prop-1\|Пропозиція 1]] |
| [[al.05.03 The dual space#^thm-3\|Теорема 3]] | теорема | [[al.05.03 The dual space#^thm-2\|Теорема 2]], [[al.05.03 The dual space#^thm-1\|Теорема 1]] | [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]] |
| [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]] | теорема | [[al.05.03 The dual space#^thm-3\|Теорема 3]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.05.03 The dual space#^def-annihilator\|Означення 3]], [[al.05.03 The dual space#^thm-2\|Теорема 2]] | [[al.07.01 Affine spaces#^thm-2\|Теорема 2]] |

## [[al.05.04 Bilinear and quadratic functions\|al.05.04 Білінійні й квадратичні функції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]] | озн. | [[al.05.03 The dual space#^def-linear-function\|Означення 1]] | [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]], [[al.05.06 Hermitian spaces#^def-sesq\|Означення 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]], [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]] |
| [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]] | твердж. | [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]], [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]] | [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]], [[al.05.04 Bilinear and quadratic functions#^thm-5\|Теорема 5]], [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]], [[al.05.06 Hermitian spaces#^prop-matrix\|Матриця і заміна базису]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]] |
| [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]] | озн. | [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.02.03 Rank of a matrix#^thm-product\|Теорема 5]] | [[al.05.04 Bilinear and quadratic functions#^def-orth\|Означення 5–6]], [[al.05.04 Bilinear and quadratic functions#^thm-6\|Теорема 6 і наслідок]] |
| [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | озн. | [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.01.05 Residue rings#^def-characteristic\|Характеристика поля]], [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]], [[al.05.04 Bilinear and quadratic functions#^def-pd\|Означення 7]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-2\|Наслідок 2]], [[al.07.04 Euclidean affine spaces#^thm-problem-7\|Задача 7 Вінберга]], [[al.07.05 Quadrics#^def-1\|Означення 1]], [[al.07.05 Quadrics#^def-ker\|Ядро афінно-квадратичної функції]], [[al.07.06 Projective spaces#^def-4\|Означення 4]], [[al.08.03 The symmetric algebra#^prop-3\|Пропозиція 3. Поляризація]] |
| [[al.05.04 Bilinear and quadratic functions#^def-orth\|Означення 5–6]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]] | [[al.05.04 Bilinear and quadratic functions#^prop-1\|Пропозиція 1]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.07.04 Euclidean affine spaces#^thm-1\|Теорема 1]] |
| [[al.05.04 Bilinear and quadratic functions#^prop-1\|Пропозиція 1]] | теорема | [[al.05.04 Bilinear and quadratic functions#^def-orth\|Означення 5–6]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.05.03 The dual space#^thm-2\|Теорема 2]] | — |
| [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]] | теорема | [[al.05.04 Bilinear and quadratic functions#^def-orth\|Означення 5–6]], [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]], [[al.05.01 Subspaces#^thm-1\|Теорема 1]] | [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]], [[al.05.04 Bilinear and quadratic functions#^thm-5\|Теорема 5]], [[al.05.04 Bilinear and quadratic functions#^thm-6\|Теорема 6 і наслідок]], [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]] |
| [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]] | теорема | [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]] | [[al.05.04 Bilinear and quadratic functions#^lemma-1\|Лема 1]], [[al.05.06 Hermitian spaces#^thm-normal-form\|Нормальний вигляд і закон інерції]], [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] |
| [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]] | теорема | [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.02.04 Determinants#^thm-product\|Теорема 6]], [[al.02.04 Determinants#^prop-triangular\|Пропозиція 3]] | [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]], [[al.05.05 Euclidean space#^thm-3\|Теорема 3]] |
| [[al.05.04 Bilinear and quadratic functions#^def-pd\|Означення 7]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]] |
| [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]] | теорема | [[al.05.04 Bilinear and quadratic functions#^def-pd\|Означення 7]], [[al.05.01 Subspaces#^thm-1\|Теорема 1]] | [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]], [[al.05.06 Hermitian spaces#^thm-normal-form\|Нормальний вигляд і закон інерції]], [[al.07.04 Euclidean affine spaces#^def-pseudo\|Псевдоевклідів простір]], [[al.07.05 Quadrics#^thm-classification\|Класифікація при]], [[al.07.05 Quadrics#^thm-2\|Теорема 2]], [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] |
| [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.03.04 Roots of polynomials with real coefficients#^def-sign-changes\|Означення]] | [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]], [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]], [[al.05.06 Hermitian spaces#^thm-jacobi\|Метод Якобі і критерій Сильвестра]] |
| [[al.05.04 Bilinear and quadratic functions#^lemma-1\|Лема 1]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]], [[al.04.05 Partition into cosets#^thm-lagrange\|Теорема 1]] | [[al.05.04 Bilinear and quadratic functions#^thm-5\|Теорема 5]] |
| [[al.05.04 Bilinear and quadratic functions#^thm-5\|Теорема 5]] | теорема | [[al.05.04 Bilinear and quadratic functions#^lemma-1\|Лема 1]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]] | — |
| [[al.05.04 Bilinear and quadratic functions#^thm-6\|Теорема 6 і наслідок]] | теорема | [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.05.04 Bilinear and quadratic functions#^def-kernel\|Означення 2 і формула]] | [[al.08.04 The Grassmann algebra#^thm-3\|Теорема 3]] |

## [[al.05.05 Euclidean space\|al.05.05 Евклідів простір]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-pd\|Означення 7]], [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]] | [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]], [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.05.06 Hermitian spaces#^def-hermitian-space\|Ермітів простір]], [[al.07.04 Euclidean affine spaces#^def-1\|Означення 1]], [[al.08.02 The tensor algebra of a vector space#^def-metric\|Метричний тензор, спуск і підйом індексу]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-3\|Теорема 3]] |
| [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]] | [[al.05.05 Euclidean space#^def-angle\|Кут]], [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]], [[al.05.06 Hermitian spaces#^thm-cb\|Коші — Буняковський і трикутник]] |
| [[al.05.05 Euclidean space#^def-angle\|Кут]] | озн. | [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]] | — |
| [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]] | теорема | [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]], [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] | [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.05.05 Euclidean space#^thm-3\|Теорема 3]] |
| [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | озн. | [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]] | [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-spherical\|Сферичні координати]], [[an.04.10 Multiple integrals in Rn. Lengths, areas, volumes. Change of variables#^thm-103\|Теорема 103]], [[an.06.02 Orientation of a finite-dimensional real vector space#^def-volume-form\|Фундаментальна -форма; мішаний добуток]], [[al.05.05 Euclidean space#^thm-qr\|Задача 2 Вінберга]], [[al.05.05 Euclidean space#^thm-4-5\|Теореми 4–5]], [[al.05.05 Euclidean space#^thm-6\|Означення 6 і теорема 6]], [[al.05.06 Hermitian spaces#^def-unitary\|Ортонормований базис, унітарні матриці]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^cor-3\|Наслідок]] |
| [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]] | теорема | [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]], [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]] | [[al.05.05 Euclidean space#^thm-qr\|Задача 2 Вінберга]], [[al.05.05 Euclidean space#^thm-2\|Теорема 2]], [[al.05.06 Hermitian spaces#^thm-projection\|Проєкція]], [[al.07.04 Euclidean affine spaces#^thm-perp\|Відстань до площини]], [[al.07.05 Quadrics#^thm-2\|Теорема 2]] |
| [[al.05.05 Euclidean space#^thm-qr\|Задача 2 Вінберга]] | теорема | [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | — |
| [[al.05.05 Euclidean space#^thm-2\|Теорема 2]] | теорема | [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]] | [[al.05.05 Euclidean space#^thm-3\|Теорема 3]], [[al.05.05 Euclidean space#^def-volume\|Означення 5]], [[al.05.06 Hermitian spaces#^thm-projection\|Проєкція]], [[al.07.04 Euclidean affine spaces#^thm-perp\|Відстань до площини]] |
| [[al.05.05 Euclidean space#^thm-3\|Теорема 3]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-2\|Теорема 2]], [[al.05.05 Euclidean space#^thm-2\|Теорема 2]], [[al.05.05 Euclidean space#^thm-1\|Означення 2 і теорема 1]] | [[al.05.05 Euclidean space#^thm-4-5\|Теореми 4–5]], [[al.05.06 Hermitian spaces#^thm-projection\|Проєкція]] |
| [[al.05.05 Euclidean space#^def-volume\|Означення 5]] | озн. | [[al.05.05 Euclidean space#^thm-2\|Теорема 2]] | — |
| [[al.05.05 Euclidean space#^thm-4-5\|Теореми 4–5]] | теорема | [[al.05.05 Euclidean space#^thm-3\|Теорема 3]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] | — |
| [[al.05.05 Euclidean space#^thm-6\|Означення 6 і теорема 6]] | теорема | [[al.02.02 Basis and dimension of a vector space#^thm-classification\|Теорема 5]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | — |

## [[al.05.06 Hermitian spaces\|al.05.06 Ермітові простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.05.06 Hermitian spaces#^def-sesq\|Означення 1]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]] | [[al.05.06 Hermitian spaces#^prop-matrix\|Матриця і заміна базису]] |
| [[al.05.06 Hermitian spaces#^prop-matrix\|Матриця і заміна базису]] | твердж. | [[al.05.06 Hermitian spaces#^def-sesq\|Означення 1]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]] | [[al.05.06 Hermitian spaces#^def-hermitian\|Ермітові й косоермітові функції]], [[al.05.06 Hermitian spaces#^def-unitary\|Ортонормований базис, унітарні матриці]] |
| [[al.05.06 Hermitian spaces#^def-hermitian\|Ермітові й косоермітові функції]] | озн. | [[al.05.06 Hermitian spaces#^prop-matrix\|Матриця і заміна базису]] | [[al.05.06 Hermitian spaces#^thm-polarization\|Поляризація]] |
| [[al.05.06 Hermitian spaces#^thm-polarization\|Поляризація]] | теорема | [[al.05.06 Hermitian spaces#^def-hermitian\|Ермітові й косоермітові функції]] | — |
| [[al.05.06 Hermitian spaces#^thm-normal-form\|Нормальний вигляд і закон інерції]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]] | [[al.05.06 Hermitian spaces#^def-hermitian-space\|Ермітів простір]] |
| [[al.05.06 Hermitian spaces#^thm-jacobi\|Метод Якобі і критерій Сильвестра]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-4\|Теорема 4 і наслідок]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] | [[al.05.06 Hermitian spaces#^thm-cb\|Коші — Буняковський і трикутник]] |
| [[al.05.06 Hermitian spaces#^def-hermitian-space\|Ермітів простір]] | озн. | [[al.05.06 Hermitian spaces#^thm-normal-form\|Нормальний вигляд і закон інерції]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-hermitian-ops\|Оператори в ермітовому просторі]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-complex-euclid\|Комплексифікація евклідового простору]] |
| [[al.05.06 Hermitian spaces#^thm-cb\|Коші — Буняковський і трикутник]] | теорема | [[al.05.05 Euclidean space#^prop-1\|Пропозиція 1]], [[al.05.06 Hermitian spaces#^thm-jacobi\|Метод Якобі і критерій Сильвестра]] | — |
| [[al.05.06 Hermitian spaces#^def-unitary\|Ортонормований базис, унітарні матриці]] | озн. | [[al.05.06 Hermitian spaces#^prop-matrix\|Матриця і заміна базису]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-hermitian-ops\|Оператори в ермітовому просторі]] |
| [[al.05.06 Hermitian spaces#^thm-projection\|Проєкція]] | теорема | [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.05.05 Euclidean space#^thm-2\|Теорема 2]], [[al.05.05 Euclidean space#^thm-3\|Теорема 3]] | — |

## [[al.06.01 The matrix of a linear operator\|al.06.01 Матриця лінійного оператора]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.06.01 The matrix of a linear operator#^def-operator\|Означення 1]] | озн. | [[al.05.02 Linear maps#^def-linear\|Означення 1]] | [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]], [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]] |
| [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]] | озн. | [[al.06.01 The matrix of a linear operator#^def-operator\|Означення 1]], [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]] | [[al.06.01 The matrix of a linear operator#^thm-5\|Формула]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]], [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]] |
| [[al.06.01 The matrix of a linear operator#^thm-matrix-determines\|Оператор визначається матрицею; координати образу]] | теорема | [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]], [[al.02.02 Basis and dimension of a vector space#^lem-3\|Лема 3]] | — |
| [[al.06.01 The matrix of a linear operator#^thm-5\|Формула]] | теорема | [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]], [[al.02.02 Basis and dimension of a vector space#^thm-change-coordinates\|Формула заміни координат]] | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] |
| [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]] | озн. | [[al.06.01 The matrix of a linear operator#^def-operator\|Означення 1]], [[al.05.01 Subspaces#^def-compatible\|Означення 1]] | [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]], [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]], [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]] |
| [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]] | теорема | [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]], [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]], [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]] | [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]], [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]], [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] |
| [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] | теорема | [[al.05.02 Linear maps#^prop-operations\|Операції]], [[al.05.02 Linear maps#^thm-product\|Матриця добутку]], [[al.05.02 Linear maps#^thm-1\|Теорема 1]], [[al.05.02 Linear maps#^thm-2\|Теорема 2]], [[al.02.04 Determinants#^thm-product\|Теорема 6]], [[al.06.01 The matrix of a linear operator#^thm-5\|Формула]] | [[al.06.02 Eigenvectors#^def-charpoly\|Означення 2]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.06.04 Jordan normal form#^def-root\|Означення 1]], [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]], [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]], [[al.11.01 Invariant subspaces#^def-representation\|Означення 1]] |

## [[al.06.02 Eigenvectors\|al.06.02 Власні вектори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]] | озн. | [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]], [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]] | [[al.06.02 Eigenvectors#^prop-1\|Пропозиція 1]], [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]], [[al.06.04 Jordan normal form#^def-root\|Означення 1]], [[al.07.06 Projective spaces#^lem-1\|Лема 1]] |
| [[al.06.02 Eigenvectors#^def-charpoly\|Означення 2]] | озн. | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]], [[al.02.04 Determinants#^def-determinant\|Означення 3]] | [[al.06.02 Eigenvectors#^thm-minors\|Задача 1 Вінберга]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]] |
| [[al.06.02 Eigenvectors#^thm-minors\|Задача 1 Вінберга]] | теорема | [[al.06.02 Eigenvectors#^def-charpoly\|Означення 2]], [[al.02.04 Determinants#^def-multilinear\|Означення 1–2]] | — |
| [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]] | теорема | [[al.06.02 Eigenvectors#^def-charpoly\|Означення 2]], [[al.02.04 Determinants#^thm-nondegenerate\|Теорема 2]], [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] | [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.07.06 Projective spaces#^thm-task3\|Задача 3 Вінберга]], [[al.11.01 Invariant subspaces#^thm-schur\|Теорема 2]] |
| [[al.06.02 Eigenvectors#^def-complexification\|Комплексифікація]] | озн. | [[al.01.04 The field of complex numbers#^def-complex-pairs\|Поле комплексних чисел як пари]] | [[al.06.02 Eigenvectors#^prop-1\|Пропозиція 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-complex-euclid\|Комплексифікація евклідового простору]], [[al.11.01 Invariant subspaces#^prop-2\|Пропозиція 2]] |
| [[al.06.02 Eigenvectors#^prop-1\|Пропозиція 1]] | теорема | [[al.06.02 Eigenvectors#^def-complexification\|Комплексифікація]], [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]] | [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-cube\|Приклад 1]] |
| [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]] | теорема | [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]], [[al.06.02 Eigenvectors#^prop-1\|Пропозиція 1]], [[al.03.03 Fundamental theorem of algebra#^thm-fta\|Теорема 1]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-2\|Теорема 2]] |
| [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]] | теорема | [[al.05.01 Subspaces#^def-independent\|Означення 3]], [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]], [[al.06.04 Jordan normal form#^prop-2\|Пропозиція 2]], [[al.07.06 Projective spaces#^lem-1\|Лема 1]] |
| [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]] | теорема | [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]], [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.03.02 General properties of polynomial roots#^def-multiplicity\|Означення]] | [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]], [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]], [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]] |
| [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]] | теорема | [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]], [[al.03.02 General properties of polynomial roots#^thm-factor\|Теорема 1]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-1\|Наслідок 1]] |

## [[al.06.03 Linear operators and bilinear functions in Euclidean space\|al.06.03 Лінійні оператори й білінійні функції в евклідовому просторі]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]], [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-adjoint\|Спряжений оператор]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-2\|Наслідок 2]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-adjoint\|Спряжений оператор]] | озн. | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-hermitian-ops\|Оператори в ермітовому просторі]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]] | озн. | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-adjoint\|Спряжений оператор]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-2\|Пропозиція 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-1\|Задача 1 Вінберга]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4\|Теорема 4]], [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]], [[al.05.04 Bilinear and quadratic functions#^prop-2\|Пропозиція 2]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-2\|Теорема 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-1\|Задача 1 Вінберга]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-1\|Наслідок 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-2\|Наслідок 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-3\|Пропозиція 3]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-2\|Задача 2 Вінберга]], [[al.07.05 Quadrics#^cor-prop-6\|Наслідок]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-1\|Наслідок 1]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.06.02 Eigenvectors#^thm-4\|Теорема 4]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-3\|Пропозиція 3]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-2\|Наслідок 2]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-phi-a\|Оператор як білінійна функція]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-2\|Пропозиція 2]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[an.03.10 Constrained extrema#^thm-lagrange\|Теорема 34]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-2\|Теорема 2]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.06.02 Eigenvectors#^thm-2\|Теорема 2]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]], [[al.04.01 Definition and examples#^thm-o2\|Опис]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-1\|Задача 1 Вінберга]], [[al.07.04 Euclidean affine spaces#^thm-1\|Теорема 1]], [[al.07.04 Euclidean affine spaces#^prop-1\|Пропозиція 1]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-1\|Задача 1 Вінберга]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-1\|Пропозиція 1]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-3\|Пропозиція 3]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^cor-1\|Наслідок 1]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4\|Теорема 4]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4\|Теорема 4]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^prop-3\|Пропозиція 3]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]] | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-2\|Задача 2 Вінберга]] |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-problem-2\|Задача 2 Вінберга]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-4\|Теорема 4]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-hermitian-ops\|Оператори в ермітовому просторі]] | озн. | [[al.05.06 Hermitian spaces#^def-hermitian-space\|Ермітів простір]], [[al.05.06 Hermitian spaces#^def-unitary\|Ортонормований базис, унітарні матриці]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-adjoint\|Спряжений оператор]] | — |
| [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-complex-euclid\|Комплексифікація евклідового простору]] | озн. | [[al.06.02 Eigenvectors#^def-complexification\|Комплексифікація]], [[al.05.06 Hermitian spaces#^def-hermitian-space\|Ермітів простір]] | — |

## [[al.06.04 Jordan normal form\|al.06.04 Жорданова форма]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.06.04 Jordan normal form#^def-root\|Означення 1]] | озн. | [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] | [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]], [[al.06.04 Jordan normal form#^def-nilpotent\|Означення 2]] |
| [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]] | озн. | [[al.06.04 Jordan normal form#^def-root\|Означення 1]], [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]] | [[al.06.04 Jordan normal form#^thm-problem-1\|Задача 1 Вінберга]], [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]], [[al.06.04 Jordan normal form#^prop-2\|Пропозиція 2]] |
| [[al.06.04 Jordan normal form#^thm-problem-1\|Задача 1 Вінберга]] | теорема | [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]] | — |
| [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]] | теорема | [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]], [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]] | [[an.05.04 Linear equations with constant coefficients#^thm-17\|Теорема 17]], [[al.06.04 Jordan normal form#^thm-1\|Теорема 1]] |
| [[al.06.04 Jordan normal form#^prop-2\|Пропозиція 2]] | теорема | [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]], [[al.06.04 Jordan normal form#^def-root-subspace\|Кореневий підпростір]] | [[al.06.04 Jordan normal form#^thm-1\|Теорема 1]] |
| [[al.06.04 Jordan normal form#^thm-1\|Теорема 1]] | теорема | [[al.06.04 Jordan normal form#^prop-1\|Пропозиція 1]], [[al.06.04 Jordan normal form#^prop-2\|Пропозиція 2]] | [[an.05.04 Linear equations with constant coefficients#^thm-17\|Теорема 17]], [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] |
| [[al.06.04 Jordan normal form#^def-nilpotent\|Означення 2]] | озн. | [[al.06.04 Jordan normal form#^def-root\|Означення 1]] | [[al.06.04 Jordan normal form#^prop-3\|Пропозиція 3]], [[al.06.04 Jordan normal form#^thm-problems-2-3\|Задачі 2–3 Вінберга]] |
| [[al.06.04 Jordan normal form#^prop-3\|Пропозиція 3]] | теорема | [[al.06.04 Jordan normal form#^def-nilpotent\|Означення 2]] | [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]], [[al.06.04 Jordan normal form#^prop-4\|Пропозиція 4]] |
| [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]] | озн. | [[al.06.04 Jordan normal form#^prop-3\|Пропозиція 3]], [[al.06.01 The matrix of a linear operator#^def-matrix\|Означення 2]] | [[al.06.04 Jordan normal form#^prop-4\|Пропозиція 4]], [[al.06.04 Jordan normal form#^thm-2\|Теорема 2]], [[al.06.04 Jordan normal form#^def-jordan\|Означення 4]], [[al.06.05 Functions of a linear operator#^lemma-1\|Лема 1]] |
| [[al.06.04 Jordan normal form#^prop-4\|Пропозиція 4]] | теорема | [[al.06.04 Jordan normal form#^prop-3\|Пропозиція 3]], [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]] | [[al.06.04 Jordan normal form#^thm-2\|Теорема 2]] |
| [[al.06.04 Jordan normal form#^thm-2\|Теорема 2]] | теорема | [[al.06.04 Jordan normal form#^prop-4\|Пропозиція 4]], [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]] | [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] |
| [[al.06.04 Jordan normal form#^def-jordan\|Означення 4]] | озн. | [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]] | — |
| [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] | теорема | [[al.06.04 Jordan normal form#^thm-1\|Теорема 1]], [[al.06.04 Jordan normal form#^thm-2\|Теорема 2]], [[al.06.01 The matrix of a linear operator#^thm-blocks\|Блочний вигляд –]] | [[al.06.04 Jordan normal form#^thm-problems-2-3\|Задачі 2–3 Вінберга]], [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]], [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]], [[al.09.03 Modules over principal ideal domains#^thm-6\|Теорема 6]] |
| [[al.06.04 Jordan normal form#^thm-problems-2-3\|Задачі 2–3 Вінберга]] | теорема | [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]], [[al.06.04 Jordan normal form#^def-nilpotent\|Означення 2]] | — |

## [[al.06.05 Functions of a linear operator\|al.06.05 Функції від лінійного оператора]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]] | озн. | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]], [[al.03.01 Construction and basic properties of the polynomial algebra#^thm-division\|Теорема 2]] | [[al.06.05 Functions of a linear operator#^lemma-1\|Лема 1]], [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]], [[al.09.03 Modules over principal ideal domains#^thm-problems-1-2\|Задачі 1–2 Вінберга]] |
| [[al.06.05 Functions of a linear operator#^lemma-1\|Лема 1]] | теорема | [[al.06.04 Jordan normal form#^def-cyclic\|Означення 3]], [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]] | [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]] |
| [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]] | теорема | [[al.06.05 Functions of a linear operator#^lemma-1\|Лема 1]], [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]], [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]], [[al.06.02 Eigenvectors#^prop-2\|Пропозиція 2 і наслідок]] | [[al.06.05 Functions of a linear operator#^thm-3\|Теорема 3]], [[al.09.03 Modules over principal ideal domains#^thm-problems-1-2\|Задачі 1–2 Вінберга]] |
| [[al.06.05 Functions of a linear operator#^prop-1\|Пропозиція 1]] | теорема | [[al.03.02 General properties of polynomial roots#^thm-multiplicity-count\|Теорема 3]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]], [[al.05.02 Linear maps#^thm-2\|Теорема 2]] | [[al.06.05 Functions of a linear operator#^thm-3\|Теорема 3]] |
| [[al.06.05 Functions of a linear operator#^def-norm\|Означення 1–2]] | озн. | [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]] | [[al.06.05 Functions of a linear operator#^prop-2\|Пропозиція 2]] |
| [[al.06.05 Functions of a linear operator#^prop-2\|Пропозиція 2]] | теорема | [[al.06.05 Functions of a linear operator#^def-norm\|Означення 1–2]], [[an.02.08 Continuous functions on compact spaces#^thm-heine-cantor\|Теорема 31]] | [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]], [[al.06.05 Functions of a linear operator#^prop-5\|Означення 4 і пропозиція 5]] |
| [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]] | теорема | [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]], [[an.02.14 Series in normed spaces#^thm-rearrangement\|Теорема 57]], [[al.06.05 Functions of a linear operator#^prop-2\|Пропозиція 2]] | [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]], [[al.06.05 Functions of a linear operator#^thm-4\|Теорема 4 і група]], [[al.06.05 Functions of a linear operator#^thm-5\|Теорема 5]] |
| [[al.06.05 Functions of a linear operator#^prop-5\|Означення 4 і пропозиція 5]] | озн. | [[al.06.05 Functions of a linear operator#^prop-2\|Пропозиція 2]], [[an.02.13 Normed vector spaces and Banach spaces#^def-operator-norm\|Норма оператора]] | [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]], [[al.06.05 Functions of a linear operator#^thm-5\|Теорема 5]] |
| [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]] | теорема | [[al.06.05 Functions of a linear operator#^prop-5\|Означення 4 і пропозиція 5]], [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]], [[an.02.14 Series in normed spaces#^thm-absolute\|Теорема 55]] | [[al.06.05 Functions of a linear operator#^thm-3\|Теорема 3]], [[al.06.05 Functions of a linear operator#^thm-4\|Теорема 4 і група]] |
| [[al.06.05 Functions of a linear operator#^thm-3\|Теорема 3]] | теорема | [[al.06.05 Functions of a linear operator#^prop-1\|Пропозиція 1]], [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]], [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]] | — |
| [[al.06.05 Functions of a linear operator#^thm-4\|Теорема 4 і група]] | теорема | [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]], [[al.06.05 Functions of a linear operator#^thm-2\|Теорема 2]] | [[an.05.04 Linear equations with constant coefficients#^thm-16\|Теорема 16]], [[al.06.05 Functions of a linear operator#^thm-5\|Теорема 5]] |
| [[al.06.05 Functions of a linear operator#^thm-5\|Теорема 5]] | теорема | [[al.06.05 Functions of a linear operator#^thm-4\|Теорема 4 і група]], [[al.06.05 Functions of a linear operator#^prop-5\|Означення 4 і пропозиція 5]], [[al.06.05 Functions of a linear operator#^prop-3-4\|Означення 3, пропозиції 3–4]] | — |

## [[al.07.01 Affine spaces\|al.07.01 Афінні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.01 Affine spaces#^def-1\|Означення 1]] | озн. | [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]], [[an.03.01 Affine spaces#^def-affine\|Афінний простір]] | [[al.07.01 Affine spaces#^def-2\|Означення 2]], [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]], [[al.07.02 Affine maps#^def-1\|Означення 1]], [[al.07.04 Euclidean affine spaces#^def-1\|Означення 1]], [[al.07.05 Quadrics#^def-1\|Означення 1]], [[al.07.06 Projective spaces#^lem-2\|Лема 2]] |
| [[al.07.01 Affine spaces#^def-2\|Означення 2]] | озн. | [[al.07.01 Affine spaces#^def-1\|Означення 1]], [[al.01.06 Vector spaces#^def-subspace\|Означення 2: підпростір]], [[an.03.01 Affine spaces#^def-affine-subspace\|Афінний многовид]] | [[al.07.01 Affine spaces#^thm-1\|Теорема 1]], [[al.07.01 Affine spaces#^thm-3\|Теорема 3]], [[al.07.01 Affine spaces#^thm-4\|Теорема 4]], [[al.07.05 Quadrics#^def-2\|Означення 2]], [[al.07.06 Projective spaces#^def-2\|Означення 2]] |
| [[al.07.01 Affine spaces#^thm-1\|Теорема 1]] | теорема | [[al.07.01 Affine spaces#^def-2\|Означення 2]], [[al.02.02 Basis and dimension of a vector space#^thm-extend\|Теорема 3]] | [[al.07.02 Affine maps#^thm-1\|Теорема 1]], [[al.07.03 Convex sets#^prop-3\|Пропозиція 3]], [[al.07.06 Projective spaces#^thm-1\|Теорема 1]] |
| [[al.07.01 Affine spaces#^thm-2\|Теорема 2]] | теорема | [[al.02.01 Systems of linear equations#^thm-structure\|Теорема 3]], [[al.05.03 The dual space#^thm-4\|Наслідок і теорема 4]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]] |
| [[al.07.01 Affine spaces#^thm-3\|Теорема 3]] | теорема | [[al.07.01 Affine spaces#^def-2\|Означення 2]], [[al.05.01 Subspaces#^def-sum\|Означення 2]] | [[al.07.01 Affine spaces#^def-parallel\|Паралельні й мимобіжні площини]] |
| [[al.07.01 Affine spaces#^def-parallel\|Паралельні й мимобіжні площини]] | озн. | [[al.07.01 Affine spaces#^thm-3\|Теорема 3]] | — |
| [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | озн. | [[al.07.01 Affine spaces#^def-1\|Означення 1]], [[an.03.01 Affine spaces#^def-barycenter\|Барицентр]] | [[al.07.01 Affine spaces#^thm-4\|Теорема 4]], [[al.07.02 Affine maps#^prop-3\|Пропозиція 3]], [[al.07.02 Affine maps#^prop-4\|Пропозиція 4]], [[al.07.02 Affine maps#^def-ratio\|Просте відношення]], [[al.07.03 Convex sets#^def-1\|Означення 1–3]], [[al.07.03 Convex sets#^def-simplex\|Симплекс]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-1\|Лема 1]] |
| [[al.07.01 Affine spaces#^thm-4\|Теорема 4]] | теорема | [[al.07.01 Affine spaces#^def-2\|Означення 2]], [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | [[al.07.05 Quadrics#^prop-3\|Пропозиція 3]] |

## [[al.07.02 Affine maps\|al.07.02 Афінні відображення]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.02 Affine maps#^def-1\|Означення 1]] | озн. | [[al.07.01 Affine spaces#^def-1\|Означення 1]] | [[al.07.02 Affine maps#^prop-1\|Пропозиція 1]], [[al.07.02 Affine maps#^def-2\|Означення 2]], [[al.07.02 Affine maps#^prop-5\|Пропозиція 5]], [[al.07.02 Affine maps#^thm-ratio\|Інваріантність простого відношення]], [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]], [[al.07.06 Projective spaces#^lem-2\|Лема 2]] |
| [[al.07.02 Affine maps#^prop-1\|Пропозиція 1]] | теорема | [[al.07.02 Affine maps#^def-1\|Означення 1]] | [[al.07.05 Quadrics#^prop-5\|Пропозиція 5]] |
| [[al.07.02 Affine maps#^prop-2\|Пропозиція 2]] | теорема | — | [[al.07.02 Affine maps#^cor-prop-2\|Наслідок]], [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]] |
| [[al.07.02 Affine maps#^cor-prop-2\|Наслідок]] | теорема | [[al.07.02 Affine maps#^prop-2\|Пропозиція 2]] | — |
| [[al.07.02 Affine maps#^prop-3\|Пропозиція 3]] | теорема | [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | [[al.07.03 Convex sets#^thm-6\|Теорема 6]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-1\|Лема 1]] |
| [[al.07.02 Affine maps#^def-2\|Означення 2]] | озн. | [[al.07.02 Affine maps#^def-1\|Означення 1]] | [[al.07.05 Quadrics#^def-1\|Означення 1]] |
| [[al.07.02 Affine maps#^prop-4\|Пропозиція 4]] | теорема | [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | — |
| [[al.07.02 Affine maps#^prop-5\|Пропозиція 5]] | теорема | [[al.07.02 Affine maps#^def-1\|Означення 1]], [[al.04.02 Groups in geometry and physics#^prop-conj\|Формула]] | — |
| [[al.07.02 Affine maps#^thm-1\|Теорема 1]] | теорема | [[al.07.01 Affine spaces#^thm-1\|Теорема 1]] | [[al.07.04 Euclidean affine spaces#^thm-problem-2\|Задача 2 Вінберга]] |
| [[al.07.02 Affine maps#^def-ratio\|Просте відношення]] | озн. | [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | — |
| [[al.07.02 Affine maps#^thm-ratio\|Інваріантність простого відношення]] | теорема | [[al.07.02 Affine maps#^def-1\|Означення 1]] | — |

## [[al.07.03 Convex sets\|al.07.03 Опуклі множини]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.03 Convex sets#^def-1\|Означення 1–3]] | озн. | [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | [[al.07.03 Convex sets#^prop-1\|Пропозиція 1]], [[al.07.03 Convex sets#^prop-4\|Пропозиція 4]] |
| [[al.07.03 Convex sets#^prop-1\|Пропозиція 1]] | теорема | [[al.07.03 Convex sets#^def-1\|Означення 1–3]] | [[al.07.03 Convex sets#^prop-2\|Пропозиція 2]] |
| [[al.07.03 Convex sets#^prop-2\|Пропозиція 2]] | теорема | [[al.07.03 Convex sets#^prop-1\|Пропозиція 1]] | [[al.07.03 Convex sets#^def-simplex\|Симплекс]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]] |
| [[al.07.03 Convex sets#^def-simplex\|Симплекс]] | озн. | [[al.07.03 Convex sets#^prop-2\|Пропозиція 2]], [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | [[al.07.03 Convex sets#^prop-3\|Пропозиція 3]] |
| [[al.07.03 Convex sets#^prop-3\|Пропозиція 3]] | теорема | [[al.07.03 Convex sets#^def-simplex\|Симплекс]], [[al.07.01 Affine spaces#^thm-1\|Теорема 1]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-centre\|Центр ваги опуклої множини]] |
| [[al.07.03 Convex sets#^prop-4\|Пропозиція 4]] | теорема | [[al.07.03 Convex sets#^def-1\|Означення 1–3]] | [[al.07.03 Convex sets#^cor-1\|Наслідки 1–2]], [[al.07.03 Convex sets#^thm-1\|Теорема 1]], [[al.07.03 Convex sets#^thm-2\|Теорема 2]] |
| [[al.07.03 Convex sets#^cor-1\|Наслідки 1–2]] | теорема | [[al.07.03 Convex sets#^prop-4\|Пропозиція 4]] | [[al.07.03 Convex sets#^def-4\|Означення 4]], [[al.07.03 Convex sets#^prop-5\|Пропозиція 5]] |
| [[al.07.03 Convex sets#^def-4\|Означення 4]] | озн. | [[al.07.03 Convex sets#^cor-1\|Наслідки 1–2]] | — |
| [[al.07.03 Convex sets#^prop-5\|Пропозиція 5]] | теорема | [[al.07.03 Convex sets#^cor-1\|Наслідки 1–2]] | [[al.07.03 Convex sets#^thm-1\|Теорема 1]], [[al.07.03 Convex sets#^thm-5\|Теорема 5]] |
| [[al.07.03 Convex sets#^thm-1\|Теорема 1]] | теорема | [[al.07.03 Convex sets#^prop-5\|Пропозиція 5]], [[al.07.03 Convex sets#^prop-4\|Пропозиція 4]] | [[al.07.03 Convex sets#^thm-2\|Теорема 2]], [[al.07.03 Convex sets#^thm-3\|Теорема 3]] |
| [[al.07.03 Convex sets#^thm-2\|Теорема 2]] | теорема | [[al.07.03 Convex sets#^thm-1\|Теорема 1]], [[al.07.03 Convex sets#^prop-4\|Пропозиція 4]] | [[al.07.03 Convex sets#^def-5\|Означення 5]], [[al.07.03 Convex sets#^thm-4\|Теорема 4]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-centre\|Властивості центра ваги]] |
| [[al.07.03 Convex sets#^def-5\|Означення 5]] | озн. | [[al.07.03 Convex sets#^thm-2\|Теорема 2]] | [[al.07.04 Euclidean affine spaces#^def-3\|Означення 3]] |
| [[al.07.03 Convex sets#^def-6\|Означення 6]] | озн. | — | [[al.07.03 Convex sets#^thm-3\|Теорема 3]], [[al.07.03 Convex sets#^prop-6\|Пропозиція 6]] |
| [[al.07.03 Convex sets#^thm-3\|Теорема 3]] | теорема | [[al.07.03 Convex sets#^thm-1\|Теорема 1]], [[al.07.03 Convex sets#^def-6\|Означення 6]] | [[al.07.03 Convex sets#^thm-4\|Теорема 4]], [[al.07.03 Convex sets#^thm-6\|Теорема 6]] |
| [[al.07.03 Convex sets#^thm-4\|Теорема 4]] | теорема | [[al.07.03 Convex sets#^thm-3\|Теорема 3]], [[al.07.03 Convex sets#^thm-2\|Теорема 2]] | — |
| [[al.07.03 Convex sets#^def-7\|Означення 7]] | озн. | — | [[al.07.03 Convex sets#^thm-5\|Теорема 5]], [[al.07.04 Euclidean affine spaces#^def-3\|Означення 3]] |
| [[al.07.03 Convex sets#^thm-5\|Теорема 5]] | теорема | [[al.07.03 Convex sets#^prop-5\|Пропозиція 5]], [[al.07.03 Convex sets#^def-7\|Означення 7]] | [[al.07.03 Convex sets#^prop-6\|Пропозиція 6]] |
| [[al.07.03 Convex sets#^prop-6\|Пропозиція 6]] | теорема | [[al.07.03 Convex sets#^thm-5\|Теорема 5]], [[al.07.03 Convex sets#^def-6\|Означення 6]] | [[al.07.03 Convex sets#^thm-6\|Теорема 6]] |
| [[al.07.03 Convex sets#^thm-6\|Теорема 6]] | теорема | [[al.07.03 Convex sets#^thm-3\|Теорема 3]], [[al.07.03 Convex sets#^prop-6\|Пропозиція 6]], [[al.07.02 Affine maps#^prop-3\|Пропозиція 3]] | — |

## [[al.07.04 Euclidean affine spaces\|al.07.04 Евклідові афінні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.04 Euclidean affine spaces#^def-1\|Означення 1]] | озн. | [[al.07.01 Affine spaces#^def-1\|Означення 1]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[al.07.05 Quadrics#^prop-6\|Пропозиція 6]] |
| [[al.07.04 Euclidean affine spaces#^thm-perp\|Відстань до площини]] | теорема | [[al.05.05 Euclidean space#^thm-2\|Теорема 2]], [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]] | [[al.07.04 Euclidean affine spaces#^thm-problem-1\|Задача 1 Вінберга]] |
| [[al.07.04 Euclidean affine spaces#^thm-problem-1\|Задача 1 Вінберга]] | теорема | [[al.07.04 Euclidean affine spaces#^thm-perp\|Відстань до площини]] | — |
| [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]] | озн. | [[al.07.02 Affine maps#^def-1\|Означення 1]], [[al.07.02 Affine maps#^prop-2\|Пропозиція 2]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^def-types\|Три типи операторів]] | [[al.07.04 Euclidean affine spaces#^thm-1\|Теорема 1]], [[al.07.04 Euclidean affine spaces#^def-sym\|Група симетрій]], [[al.07.04 Euclidean affine spaces#^def-pseudo\|Псевдоевклідів простір]] |
| [[al.07.04 Euclidean affine spaces#^rem-1\|Зауваження 1]] | теорема | — | — |
| [[al.07.04 Euclidean affine spaces#^thm-problem-2\|Задача 2 Вінберга]] | теорема | [[al.07.02 Affine maps#^thm-1\|Теорема 1]] | — |
| [[al.07.04 Euclidean affine spaces#^thm-1\|Теорема 1]] | теорема | [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]], [[al.05.04 Bilinear and quadratic functions#^def-orth\|Означення 5–6]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]] | [[al.07.04 Euclidean affine spaces#^thm-problem-3\|Задача 3 Вінберга]] |
| [[al.07.04 Euclidean affine spaces#^thm-problem-3\|Задача 3 Вінберга]] | теорема | [[al.07.04 Euclidean affine spaces#^thm-1\|Теорема 1]] | — |
| [[al.07.04 Euclidean affine spaces#^prop-1\|Пропозиція 1]] | теорема | [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-3\|Теорема 3]] | [[al.07.04 Euclidean affine spaces#^thm-problem-4\|Задача 4 Вінберга]] |
| [[al.07.04 Euclidean affine spaces#^thm-problem-4\|Задача 4 Вінберга]] | теорема | [[al.07.04 Euclidean affine spaces#^prop-1\|Пропозиція 1]] | — |
| [[al.07.04 Euclidean affine spaces#^def-sym\|Група симетрій]] | озн. | [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]], [[al.04.02 Groups in geometry and physics#^thm-motions\|Пропозиція 2]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.07.04 Euclidean affine spaces#^def-3\|Означення 3]] |
| [[al.07.04 Euclidean affine spaces#^def-3\|Означення 3]] | озн. | [[al.07.03 Convex sets#^def-7\|Означення 7]], [[al.07.03 Convex sets#^def-5\|Означення 5]], [[al.07.04 Euclidean affine spaces#^def-sym\|Група симетрій]] | — |
| [[al.07.04 Euclidean affine spaces#^thm-problem-5\|Задача 5 Вінберга]] | теорема | — | — |
| [[al.07.04 Euclidean affine spaces#^def-pseudo\|Псевдоевклідів простір]] | озн. | [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.07.04 Euclidean affine spaces#^def-2\|Означення 2]] | [[al.07.04 Euclidean affine spaces#^thm-problem-7\|Задача 7 Вінберга]], [[al.07.05 Quadrics#^thm-2\|Теорема 2]] |
| [[al.07.04 Euclidean affine spaces#^thm-problem-6\|Задача 6 Вінберга]] | теорема | — | — |
| [[al.07.04 Euclidean affine spaces#^thm-problem-7\|Задача 7 Вінберга]] | теорема | [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.07.04 Euclidean affine spaces#^def-pseudo\|Псевдоевклідів простір]] | — |

## [[al.07.05 Quadrics\|al.07.05 Квадрики]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.05 Quadrics#^def-1\|Означення 1]] | озн. | [[al.07.01 Affine spaces#^def-1\|Означення 1]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]], [[al.07.02 Affine maps#^def-2\|Означення 2]] | [[al.07.05 Quadrics#^lem-1\|Лема 1]], [[al.07.05 Quadrics#^def-3\|Означення 3]] |
| [[al.07.05 Quadrics#^lem-1\|Лема 1]] | теорема | [[al.07.05 Quadrics#^def-1\|Означення 1]] | [[al.07.05 Quadrics#^def-2\|Означення 2]], [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]], [[al.07.05 Quadrics#^prop-4\|Пропозиція 4]] |
| [[al.07.05 Quadrics#^def-2\|Означення 2]] | озн. | [[al.07.05 Quadrics#^lem-1\|Лема 1]], [[al.07.01 Affine spaces#^def-2\|Означення 2]] | — |
| [[al.07.05 Quadrics#^def-3\|Означення 3]] | озн. | [[al.07.05 Quadrics#^def-1\|Означення 1]] | [[al.07.05 Quadrics#^def-4\|Означення 4]], [[al.07.05 Quadrics#^prop-3\|Пропозиція 3]], [[al.07.06 Projective spaces#^def-4\|Означення 4]] |
| [[al.07.05 Quadrics#^def-4\|Означення 4]] | озн. | [[al.07.05 Quadrics#^def-3\|Означення 3]] | [[al.07.05 Quadrics#^prop-2\|Пропозиція 2]] |
| [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]] | теорема | [[al.07.05 Quadrics#^lem-1\|Лема 1]], [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]] | [[al.07.05 Quadrics#^prop-2\|Пропозиція 2]], [[al.07.05 Quadrics#^thm-problem-2\|Задача 2]], [[al.07.06 Projective spaces#^thm-task6\|Задача 6 Вінберга]] |
| [[al.07.05 Quadrics#^prop-2\|Пропозиція 2]] | теорема | [[al.07.05 Quadrics#^def-4\|Означення 4]], [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]] | [[al.07.05 Quadrics#^prop-3\|Пропозиція 3]], [[al.07.05 Quadrics#^thm-1\|Теорема 1]] |
| [[al.07.05 Quadrics#^prop-3\|Пропозиція 3]] | теорема | [[al.07.05 Quadrics#^prop-2\|Пропозиція 2]], [[al.07.01 Affine spaces#^thm-4\|Теорема 4]], [[al.07.05 Quadrics#^def-3\|Означення 3]] | [[al.07.05 Quadrics#^thm-1\|Теорема 1]] |
| [[al.07.05 Quadrics#^thm-1\|Теорема 1]] | теорема | [[al.07.05 Quadrics#^prop-3\|Пропозиція 3]], [[al.07.05 Quadrics#^prop-2\|Пропозиція 2]], [[al.03.07 Polynomials in several variables#^cor-dense\|Наслідок]], [[al.03.07 Polynomials in several variables#^prop-domain\|Пропозиція 1]] | [[al.07.05 Quadrics#^cor-1\|Наслідки 1–2]], [[al.07.05 Quadrics#^thm-classification\|Класифікація при]], [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] |
| [[al.07.05 Quadrics#^cor-1\|Наслідки 1–2]] | теорема | [[al.07.05 Quadrics#^thm-1\|Теорема 1]] | [[al.07.05 Quadrics#^prop-5\|Пропозиція 5]] |
| [[al.07.05 Quadrics#^def-ker\|Ядро афінно-квадратичної функції]] | озн. | [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | [[al.07.05 Quadrics#^prop-4\|Пропозиція 4]], [[al.07.06 Projective spaces#^thm-5\|Теорема 5]] |
| [[al.07.05 Quadrics#^prop-4\|Пропозиція 4]] | теорема | [[al.07.05 Quadrics#^lem-1\|Лема 1]], [[al.07.05 Quadrics#^def-ker\|Ядро афінно-квадратичної функції]] | [[al.07.05 Quadrics#^prop-5\|Пропозиція 5]] |
| [[al.07.05 Quadrics#^prop-5\|Пропозиція 5]] | теорема | [[al.07.05 Quadrics#^cor-1\|Наслідки 1–2]], [[al.07.05 Quadrics#^prop-4\|Пропозиція 4]], [[al.07.02 Affine maps#^prop-1\|Пропозиція 1]] | — |
| [[al.07.05 Quadrics#^thm-classification\|Класифікація при]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.07.05 Quadrics#^thm-1\|Теорема 1]] | [[al.07.05 Quadrics#^thm-2\|Теорема 2]], [[al.07.06 Projective spaces#^thm-task6\|Задача 6 Вінберга]] |
| [[al.07.05 Quadrics#^thm-2\|Теорема 2]] | теорема | [[al.07.05 Quadrics#^thm-classification\|Класифікація при]], [[al.07.04 Euclidean affine spaces#^def-pseudo\|Псевдоевклідів простір]], [[al.05.05 Euclidean space#^thm-projection\|Розклад і формули проєкції]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]] | [[al.07.06 Projective spaces#^thm-5\|Теорема 5]], [[al.07.06 Projective spaces#^thm-task8\|Задача 8 Вінберга]] |
| [[al.07.05 Quadrics#^thm-problem-1\|Задача 1]] | теорема | — | [[al.07.06 Projective spaces#^thm-task8\|Задача 8 Вінберга]] |
| [[al.07.05 Quadrics#^thm-problem-2\|Задача 2]] | теорема | [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]] | — |
| [[al.07.05 Quadrics#^prop-6\|Пропозиція 6]] | теорема | [[al.07.04 Euclidean affine spaces#^def-1\|Означення 1]] | [[al.07.05 Quadrics#^cor-prop-6\|Наслідок]] |
| [[al.07.05 Quadrics#^cor-prop-6\|Наслідок]] | теорема | [[al.07.05 Quadrics#^prop-6\|Пропозиція 6]], [[al.06.03 Linear operators and bilinear functions in Euclidean space#^thm-1\|Теорема 1]] | — |

## [[al.07.06 Projective spaces\|al.07.06 Проективні простори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.07.06 Projective spaces#^def-1\|Означення 1]] | озн. | [[al.05.01 Subspaces#^def-sum\|Означення 2]] | [[al.07.06 Projective spaces#^def-2\|Означення 2]], [[al.07.06 Projective spaces#^thm-1\|Теорема 1]], [[al.07.06 Projective spaces#^def-3\|Означення 3]], [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]] |
| [[al.07.06 Projective spaces#^def-2\|Означення 2]] | озн. | [[al.07.01 Affine spaces#^def-2\|Означення 2]], [[al.07.06 Projective spaces#^def-1\|Означення 1]] | [[al.07.06 Projective spaces#^def-coords\|Стандартні карти]] |
| [[al.07.06 Projective spaces#^def-coords\|Стандартні карти]] | озн. | [[al.07.06 Projective spaces#^def-2\|Означення 2]] | [[al.07.06 Projective spaces#^eq-39\|Формули –]], [[al.07.06 Projective spaces#^def-cross\|Двійне відношення]], [[al.07.06 Projective spaces#^eq-43\|Рівняння –]] |
| [[al.07.06 Projective spaces#^thm-task1\|Задача 1 Вінберга]] | теорема | [[al.05.01 Subspaces#^cor-grassmann\|Наслідок]] | — |
| [[al.07.06 Projective spaces#^thm-1\|Теорема 1]] | теорема | [[al.07.06 Projective spaces#^def-1\|Означення 1]], [[al.07.01 Affine spaces#^thm-1\|Теорема 1]] | — |
| [[al.07.06 Projective spaces#^thm-2\|Теорема 2]] | теорема | [[al.05.01 Subspaces#^cor-grassmann\|Наслідок]] | [[al.07.06 Projective spaces#^thm-4\|Теорема 4]] |
| [[al.07.06 Projective spaces#^def-3\|Означення 3]] | озн. | [[al.07.06 Projective spaces#^def-1\|Означення 1]] | [[al.07.06 Projective spaces#^eq-39\|Формули –]], [[al.07.06 Projective spaces#^thm-5\|Теорема 5]] |
| [[al.07.06 Projective spaces#^lem-1\|Лема 1]] | теорема | [[al.06.02 Eigenvectors#^def-eigen\|Означення 1]], [[al.06.02 Eigenvectors#^thm-3\|Теорема 3 і наслідок]] | [[al.07.06 Projective spaces#^thm-3\|Теорема 3]] |
| [[al.07.06 Projective spaces#^eq-39\|Формули –]] | теорема | [[al.07.06 Projective spaces#^def-coords\|Стандартні карти]], [[al.07.06 Projective spaces#^def-3\|Означення 3]] | — |
| [[al.07.06 Projective spaces#^lem-2\|Лема 2]] | теорема | [[al.07.02 Affine maps#^def-1\|Означення 1]], [[al.07.01 Affine spaces#^def-1\|Означення 1]] | [[al.07.06 Projective spaces#^thm-task3\|Задача 3 Вінберга]], [[al.07.06 Projective spaces#^thm-task7\|Задача 7 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-task3\|Задача 3 Вінберга]] | теорема | [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]], [[al.07.06 Projective spaces#^lem-2\|Лема 2]] | — |
| [[al.07.06 Projective spaces#^def-general\|Загальне положення]] | озн. | — | [[al.07.06 Projective spaces#^thm-3\|Теорема 3]] |
| [[al.07.06 Projective spaces#^thm-3\|Теорема 3]] | теорема | [[al.07.06 Projective spaces#^def-general\|Загальне положення]], [[al.07.06 Projective spaces#^lem-1\|Лема 1]] | [[al.07.06 Projective spaces#^def-cross\|Двійне відношення]] |
| [[al.07.06 Projective spaces#^def-cross\|Двійне відношення]] | озн. | [[al.07.06 Projective spaces#^thm-3\|Теорема 3]], [[al.07.06 Projective spaces#^def-coords\|Стандартні карти]] | [[al.07.06 Projective spaces#^thm-task4\|Задача 4 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-task4\|Задача 4 Вінберга]] | теорема | [[al.07.06 Projective spaces#^def-cross\|Двійне відношення]] | — |
| [[al.07.06 Projective spaces#^def-4\|Означення 4]] | озн. | [[al.07.05 Quadrics#^def-3\|Означення 3]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | [[al.07.06 Projective spaces#^eq-43\|Рівняння –]] |
| [[al.07.06 Projective spaces#^eq-43\|Рівняння –]] | теорема | [[al.07.06 Projective spaces#^def-4\|Означення 4]], [[al.07.06 Projective spaces#^def-coords\|Стандартні карти]] | [[al.07.06 Projective spaces#^thm-task6\|Задача 6 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-task6\|Задача 6 Вінберга]] | теорема | [[al.07.05 Quadrics#^thm-classification\|Класифікація при]], [[al.07.06 Projective spaces#^eq-43\|Рівняння –]], [[al.07.05 Quadrics#^prop-1\|Пропозиція 1]] | [[al.07.06 Projective spaces#^thm-task7\|Задача 7 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] | теорема | [[al.05.04 Bilinear and quadratic functions#^thm-1\|Теорема 1]], [[al.05.04 Bilinear and quadratic functions#^thm-3\|Теорема 3 і закон інерції]], [[al.07.05 Quadrics#^thm-1\|Теорема 1]] | [[al.07.06 Projective spaces#^thm-4\|Теорема 4]], [[al.07.06 Projective spaces#^thm-task8\|Задача 8 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-4\|Теорема 4]] | теорема | [[al.07.06 Projective spaces#^thm-2\|Теорема 2]], [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] | — |
| [[al.07.06 Projective spaces#^thm-5\|Теорема 5]] | теорема | [[al.07.05 Quadrics#^thm-2\|Теорема 2]], [[al.07.06 Projective spaces#^def-3\|Означення 3]], [[al.07.05 Quadrics#^def-ker\|Ядро афінно-квадратичної функції]] | [[al.07.06 Projective spaces#^thm-task7\|Задача 7 Вінберга]] |
| [[al.07.06 Projective spaces#^thm-task7\|Задача 7 Вінберга]] | теорема | [[al.07.06 Projective spaces#^thm-5\|Теорема 5]], [[al.07.06 Projective spaces#^thm-task6\|Задача 6 Вінберга]], [[al.07.06 Projective spaces#^lem-2\|Лема 2]] | — |
| [[al.07.06 Projective spaces#^thm-task8\|Задача 8 Вінберга]] | теорема | [[al.07.05 Quadrics#^thm-problem-1\|Задача 1]], [[al.07.05 Quadrics#^thm-2\|Теорема 2]], [[al.07.06 Projective spaces#^thm-normal\|Нормальний вигляд]] | — |

## [[al.08.01 Tensor product of vector spaces\|al.08.01 Тензорний добуток векторних просторів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]] | озн. | [[al.05.02 Linear maps#^def-linear\|Означення 1]], [[al.05.04 Bilinear and quadratic functions#^def-bilinear\|Означення 1]] | [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]], [[al.08.03 The symmetric algebra#^def-symmetric-map\|Симетричне полілінійне відображення]], [[al.08.04 The Grassmann algebra#^def-skew\|Кососиметричне полілінійне відображення]] |
| [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]] | теорема | [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]], [[al.01.06 Vector spaces#^def-basis\|Означення 4: базис і координати]] | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]], [[al.08.01 Tensor product of vector spaces#^thm-problem-2\|Задача 2 Вінберга]] |
| [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]] | озн. | [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]] | [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]], [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]], [[al.08.01 Tensor product of vector spaces#^def-decomposable\|Розкладний елемент]], [[al.08.01 Tensor product of vector spaces#^def-extension\|Розширення поля]], [[al.08.01 Tensor product of vector spaces#^thm-problem-5\|Задача 5 Вінберга]], [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]], [[al.11.01 Invariant subspaces#^thm-4\|Теорема 4]] |
| [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]] | теорема | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]], [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]], [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]], [[al.05.04 Bilinear and quadratic functions#^prop-matrix\|Матриця і заміна базису]] | [[al.08.01 Tensor product of vector spaces#^thm-canonical\|Комутативність, асоціативність, спряження]], [[al.08.02 The tensor algebra of a vector space#^thm-contractions\|Приклади 2–5]], [[al.11.01 Invariant subspaces#^thm-burnside\|Теорема 5]] |
| [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] | теорема | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.05.02 Linear maps#^prop-basis\|Лінійне відображення задається образами базису]] | [[al.08.01 Tensor product of vector spaces#^thm-problem-1\|Задача 1 Вінберга]], [[al.08.01 Tensor product of vector spaces#^def-extension\|Розширення поля]], [[al.08.01 Tensor product of vector spaces#^thm-canonical\|Комутативність, асоціативність, спряження]], [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]], [[al.08.02 The tensor algebra of a vector space#^def-multiplication\|Множення тензорів]], [[al.08.02 The tensor algebra of a vector space#^def-contraction\|Згортка]], [[al.08.02 The tensor algebra of a vector space#^thm-universal\|Універсальність тензорної алгебри]] |
| [[al.08.01 Tensor product of vector spaces#^def-decomposable\|Розкладний елемент]] | озн. | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.02.03 Rank of a matrix#^def-rank\|Означення 1]] | — |
| [[al.08.01 Tensor product of vector spaces#^thm-problem-1\|Задача 1 Вінберга]] | теорема | [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]], [[al.05.03 The dual space#^def-dual\|Означення 2]] | — |
| [[al.08.01 Tensor product of vector spaces#^thm-problem-2\|Задача 2 Вінберга]] | теорема | [[al.08.01 Tensor product of vector spaces#^prop-1\|Пропозиція 1]], [[al.02.03 Rank of a matrix#^thm-row-column\|Теорема 4]] | — |
| [[al.08.01 Tensor product of vector spaces#^def-extension\|Розширення поля]] | озн. | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] | [[al.11.01 Invariant subspaces#^prop-1\|Пропозиція 1]] |
| [[al.08.01 Tensor product of vector spaces#^thm-canonical\|Комутативність, асоціативність, спряження]] | теорема | [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]] | [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]], [[al.08.02 The tensor algebra of a vector space#^thm-34\|Множення полілінійних функцій]] |
| [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]] | озн. | [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]], [[al.05.02 Linear maps#^def-matrix\|Матриця відображення]] | [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]], [[al.08.01 Tensor product of vector spaces#^thm-problem-5\|Задача 5 Вінберга]], [[al.08.03 The symmetric algebra#^def-power-operator\|def-power-operator]] |
| [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]] | теорема | [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]], [[al.02.04 Determinants#^thm-block\|Теорема 4]], [[al.02.04 Determinants#^thm-product\|Теорема 6]], [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] | [[al.09.05 Algebraic extensions#^prop-sum\|Як знайти многочлен для]] |
| [[al.08.01 Tensor product of vector spaces#^thm-problem-5\|Задача 5 Вінберга]] | теорема | [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]], [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]] | — |

## [[al.08.02 The tensor algebra of a vector space\|al.08.02 Тензорна алгебра векторного простору]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]] | озн. | [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]], [[al.08.01 Tensor product of vector spaces#^thm-canonical\|Комутативність, асоціативність, спряження]], [[al.05.03 The dual space#^def-dual\|Означення 2]] | [[al.08.02 The tensor algebra of a vector space#^def-multiplication\|Множення тензорів]], [[al.08.02 The tensor algebra of a vector space#^thm-transformation\|Закон перетворення]] |
| [[al.08.02 The tensor algebra of a vector space#^def-multiplication\|Множення тензорів]] | озн. | [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]], [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] | [[al.08.02 The tensor algebra of a vector space#^prop-coordinates\|Операції в координатах]], [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]] |
| [[al.08.02 The tensor algebra of a vector space#^def-contraction\|Згортка]] | озн. | [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] | [[al.08.02 The tensor algebra of a vector space#^thm-contractions\|Приклади 2–5]], [[al.08.02 The tensor algebra of a vector space#^prop-coordinates\|Операції в координатах]], [[al.08.02 The tensor algebra of a vector space#^def-metric\|Метричний тензор, спуск і підйом індексу]] |
| [[al.08.02 The tensor algebra of a vector space#^thm-contractions\|Приклади 2–5]] | теорема | [[al.08.02 The tensor algebra of a vector space#^def-contraction\|Згортка]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]] | — |
| [[al.08.02 The tensor algebra of a vector space#^prop-coordinates\|Операції в координатах]] | твердж. | [[al.08.02 The tensor algebra of a vector space#^def-multiplication\|Множення тензорів]], [[al.08.02 The tensor algebra of a vector space#^def-contraction\|Згортка]] | — |
| [[al.08.02 The tensor algebra of a vector space#^thm-transformation\|Закон перетворення]] | теорема | [[al.08.02 The tensor algebra of a vector space#^def-tensor\|Тензор типу]], [[al.05.03 The dual space#^def-dual-basis\|Спряжений базис]] | — |
| [[al.08.02 The tensor algebra of a vector space#^def-metric\|Метричний тензор, спуск і підйом індексу]] | озн. | [[al.08.02 The tensor algebra of a vector space#^def-contraction\|Згортка]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]] | — |
| [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]] | озн. | [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]] | [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]], [[al.08.03 The symmetric algebra#^def-symmetric-algebra\|Симетрична алгебра]], [[al.08.04 The Grassmann algebra#^def-exterior-algebra\|Алгебра Грассмана]], [[al.09.01 Finitely generated abelian groups#^def-sum\|Пряма сума]] |
| [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]] | озн. | [[al.05.01 Subspaces#^def-grading\|Градуювання]], [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]], [[al.08.02 The tensor algebra of a vector space#^def-multiplication\|Множення тензорів]], [[al.01.07 Algebras#^def-algebra\|Означення 1: алгебра]] | [[al.08.02 The tensor algebra of a vector space#^thm-34\|Множення полілінійних функцій]], [[al.08.02 The tensor algebra of a vector space#^thm-universal\|Універсальність тензорної алгебри]], [[al.08.03 The symmetric algebra#^def-sym\|Симетричний тензор, симетрування]] |
| [[al.08.02 The tensor algebra of a vector space#^thm-34\|Множення полілінійних функцій]] | теорема | [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]], [[al.08.01 Tensor product of vector spaces#^thm-canonical\|Комутативність, асоціативність, спряження]] | [[al.08.03 The symmetric algebra#^thm-50\|Формули –]], [[al.08.04 The Grassmann algebra#^thm-60\|Зовнішній добуток функцій]] |
| [[al.08.02 The tensor algebra of a vector space#^thm-universal\|Універсальність тензорної алгебри]] | теорема | [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]], [[al.08.01 Tensor product of vector spaces#^prop-2\|Пропозиція 2]] | — |

## [[al.08.03 The symmetric algebra\|al.08.03 Симетрична алгебра]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.08.03 The symmetric algebra#^def-symmetric-map\|Симетричне полілінійне відображення]] | озн. | [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]] | [[al.08.03 The symmetric algebra#^def-symmetric-power\|Симетричний степінь]] |
| [[al.08.03 The symmetric algebra#^def-symmetric-power\|Симетричний степінь]] | озн. | [[al.08.03 The symmetric algebra#^def-symmetric-map\|Симетричне полілінійне відображення]] | [[al.08.03 The symmetric algebra#^prop-correct\|Коректність і розмірність]], [[al.08.03 The symmetric algebra#^prop-1\|Пропозиція 1]] |
| [[al.08.03 The symmetric algebra#^prop-correct\|Коректність і розмірність]] | твердж. | [[al.08.03 The symmetric algebra#^def-symmetric-power\|Симетричний степінь]] | — |
| [[al.08.03 The symmetric algebra#^prop-1\|Пропозиція 1]] | теорема | [[al.08.03 The symmetric algebra#^def-symmetric-power\|Симетричний степінь]] | [[al.08.03 The symmetric algebra#^def-symmetric-algebra\|Симетрична алгебра]], [[al.08.03 The symmetric algebra#^prop-2\|Пропозиція 2]], [[al.08.03 The symmetric algebra#^def-power-operator\|def-power-operator]] |
| [[al.08.03 The symmetric algebra#^def-symmetric-algebra\|Симетрична алгебра]] | озн. | [[al.08.03 The symmetric algebra#^prop-1\|Пропозиція 1]], [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]] | [[al.08.03 The symmetric algebra#^thm-polynomials\|як алгебра многочленів]] |
| [[al.08.03 The symmetric algebra#^thm-polynomials\|як алгебра многочленів]] | теорема | [[al.08.03 The symmetric algebra#^def-symmetric-algebra\|Симетрична алгебра]] | [[al.08.03 The symmetric algebra#^prop-3\|Пропозиція 3. Поляризація]] |
| [[al.08.03 The symmetric algebra#^def-sym\|Симетричний тензор, симетрування]] | озн. | [[al.08.02 The tensor algebra of a vector space#^def-tensor-algebra\|Тензорна алгебра]] | [[al.08.03 The symmetric algebra#^thm-projector\|— проєктор на]], [[al.08.03 The symmetric algebra#^thm-50\|Формули –]], [[al.08.04 The Grassmann algebra#^def-alt\|Альтернування]] |
| [[al.08.03 The symmetric algebra#^thm-projector\|— проєктор на]] | теорема | [[al.08.03 The symmetric algebra#^def-sym\|Симетричний тензор, симетрування]] | [[al.08.03 The symmetric algebra#^prop-2\|Пропозиція 2]] |
| [[al.08.03 The symmetric algebra#^prop-2\|Пропозиція 2]] | теорема | [[al.08.03 The symmetric algebra#^prop-1\|Пропозиція 1]], [[al.08.03 The symmetric algebra#^thm-projector\|— проєктор на]] | [[al.08.03 The symmetric algebra#^prop-3\|Пропозиція 3. Поляризація]] |
| [[al.08.03 The symmetric algebra#^prop-3\|Пропозиція 3. Поляризація]] | теорема | [[al.08.03 The symmetric algebra#^prop-2\|Пропозиція 2]], [[al.08.03 The symmetric algebra#^thm-polynomials\|як алгебра многочленів]], [[al.05.04 Bilinear and quadratic functions#^def-quadratic\|Означення 3–4, поляризація]] | — |
| [[al.08.03 The symmetric algebra#^thm-50\|Формули –]] | теорема | [[al.08.03 The symmetric algebra#^def-sym\|Симетричний тензор, симетрування]], [[al.08.02 The tensor algebra of a vector space#^thm-34\|Множення полілінійних функцій]] | — |
| [[al.08.03 The symmetric algebra#^def-power-operator\|def-power-operator]] | озн. | [[al.08.03 The symmetric algebra#^prop-1\|Пропозиція 1]], [[al.08.01 Tensor product of vector spaces#^def-operators\|Добуток операторів]] | [[al.08.03 The symmetric algebra#^thm-53\|Приклад 2 і задача 1]] |
| [[al.08.03 The symmetric algebra#^thm-53\|Приклад 2 і задача 1]] | теорема | [[al.08.03 The symmetric algebra#^def-power-operator\|def-power-operator]] | — |

## [[al.08.04 The Grassmann algebra\|al.08.04 Алгебра Грассмана]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.08.04 The Grassmann algebra#^def-skew\|Кососиметричне полілінійне відображення]] | озн. | [[al.08.01 Tensor product of vector spaces#^def-multilinear\|Полілінійне відображення]], [[al.02.04 Determinants#^prop-transposition\|Пропозиція 1]] | [[an.06.01 Alternating multilinear maps#^def-form\|Альтернуюче відображення; зовнішня форма]], [[al.08.04 The Grassmann algebra#^def-exterior-power\|Зовнішній степінь]] |
| [[al.08.04 The Grassmann algebra#^def-exterior-power\|Зовнішній степінь]] | озн. | [[al.08.04 The Grassmann algebra#^def-skew\|Кососиметричне полілінійне відображення]] | [[al.08.04 The Grassmann algebra#^prop-1\|Коректність, розмірність і універсальність]], [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]] |
| [[al.08.04 The Grassmann algebra#^prop-1\|Коректність, розмірність і універсальність]] | теорема | [[al.08.04 The Grassmann algebra#^def-exterior-power\|Зовнішній степінь]] | [[al.08.04 The Grassmann algebra#^def-exterior-algebra\|Алгебра Грассмана]], [[al.08.04 The Grassmann algebra#^prop-2\|Пропозиція 2]], [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]] |
| [[al.08.04 The Grassmann algebra#^def-exterior-algebra\|Алгебра Грассмана]] | озн. | [[al.08.04 The Grassmann algebra#^prop-1\|Коректність, розмірність і універсальність]], [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]] | [[al.08.04 The Grassmann algebra#^thm-super\|Суперкомутативність]], [[al.08.04 The Grassmann algebra#^def-pfaffian\|Пфаффіан]] |
| [[al.08.04 The Grassmann algebra#^thm-super\|Суперкомутативність]] | теорема | [[al.08.04 The Grassmann algebra#^def-exterior-algebra\|Алгебра Грассмана]] | [[an.06.01 Alternating multilinear maps#^thm-7-8\|Теореми 7–8]] |
| [[al.08.04 The Grassmann algebra#^def-alt\|Альтернування]] | озн. | [[al.08.03 The symmetric algebra#^def-sym\|Симетричний тензор, симетрування]] | [[al.08.04 The Grassmann algebra#^prop-2\|Пропозиція 2]] |
| [[al.08.04 The Grassmann algebra#^prop-2\|Пропозиція 2]] | теорема | [[al.08.04 The Grassmann algebra#^def-alt\|Альтернування]], [[al.08.04 The Grassmann algebra#^prop-1\|Коректність, розмірність і універсальність]] | [[al.08.04 The Grassmann algebra#^thm-60\|Зовнішній добуток функцій]] |
| [[al.08.04 The Grassmann algebra#^thm-60\|Зовнішній добуток функцій]] | теорема | [[al.08.04 The Grassmann algebra#^prop-2\|Пропозиція 2]], [[al.08.02 The tensor algebra of a vector space#^thm-34\|Множення полілінійних функцій]], [[al.02.04 Determinants#^def-determinant\|Означення 3]] | — |
| [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]] | теорема | [[al.08.04 The Grassmann algebra#^def-exterior-power\|Зовнішній степінь]], [[al.05.01 Subspaces#^thm-1\|Теорема 1]] | [[an.06.01 Alternating multilinear maps#^thm-9\|Теорема 9]], [[al.08.04 The Grassmann algebra#^prop-annihilator\|Критерій розкладності]], [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]] |
| [[al.08.04 The Grassmann algebra#^prop-annihilator\|Критерій розкладності]] | твердж. | [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]] | — |
| [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]] | теорема | [[al.08.04 The Grassmann algebra#^thm-1\|Теорема 1]], [[al.02.04 Determinants#^def-determinant\|Означення 3]], [[al.07.06 Projective spaces#^def-1\|Означення 1]] | [[al.08.04 The Grassmann algebra#^thm-2\|Теорема 2. Співвідношення Плюккера]], [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]] |
| [[al.08.04 The Grassmann algebra#^thm-2\|Теорема 2. Співвідношення Плюккера]] | теорема | [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]], [[al.02.04 Determinants#^thm-laplace\|Теорема 5]] | — |
| [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]] | теорема | [[al.08.04 The Grassmann algebra#^prop-1\|Коректність, розмірність і універсальність]], [[al.08.04 The Grassmann algebra#^thm-63\|Мінори як координати]], [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]] | [[an.05.03 Linear differential equations#^thm-liouville\|Формула Ліувілля — Остроградського]], [[al.08.04 The Grassmann algebra#^thm-3\|Теорема 3]] |
| [[al.08.04 The Grassmann algebra#^def-pfaffian\|Пфаффіан]] | озн. | [[al.08.04 The Grassmann algebra#^def-exterior-algebra\|Алгебра Грассмана]] | [[al.08.04 The Grassmann algebra#^thm-3\|Теорема 3]] |
| [[al.08.04 The Grassmann algebra#^thm-3\|Теорема 3]] | теорема | [[al.08.04 The Grassmann algebra#^def-pfaffian\|Пфаффіан]], [[al.08.04 The Grassmann algebra#^thm-operator\|Функторіальність, визначник, слід]], [[al.05.04 Bilinear and quadratic functions#^thm-6\|Теорема 6 і наслідок]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] | — |

## [[al.09.01 Finitely generated abelian groups\|al.09.01 Скінченнопороджені абелеві групи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]] | озн. | [[al.02.02 Basis and dimension of a vector space#^def-dependence\|Означення 1]] | [[al.09.01 Finitely generated abelian groups#^thm-1\|Теорема 1]], [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]], [[al.09.01 Finitely generated abelian groups#^def-lattice\|Решітка; дискретна підмножина]], [[al.09.03 Modules over principal ideal domains#^def-free\|Базис, вільний модуль]] |
| [[al.09.01 Finitely generated abelian groups#^thm-1\|Теорема 1]] | теорема | [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]], [[al.02.02 Basis and dimension of a vector space#^prop-main-lemma\|Пропозиція 1]] | [[al.09.01 Finitely generated abelian groups#^thm-2\|Теорема 2]] |
| [[al.09.01 Finitely generated abelian groups#^thm-2\|Теорема 2]] | теорема | [[al.09.01 Finitely generated abelian groups#^thm-1\|Теорема 1]], [[al.02.04 Determinants#^thm-product\|Теорема 6]] | — |
| [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]] | теорема | [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]], [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]] | [[al.09.01 Finitely generated abelian groups#^thm-4\|Теорема 4]], [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]], [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]] |
| [[al.09.01 Finitely generated abelian groups#^def-lattice\|Решітка; дискретна підмножина]] | озн. | [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]] | — |
| [[al.09.01 Finitely generated abelian groups#^thm-4\|Теорема 4]] | теорема | [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]], [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]] | — |
| [[al.09.01 Finitely generated abelian groups#^def-elementary\|Цілі елементарні перетворення]] | озн. | — | [[al.09.01 Finitely generated abelian groups#^prop-1\|Пропозиція 1]] |
| [[al.09.01 Finitely generated abelian groups#^prop-1\|Пропозиція 1]] | твердж. | [[al.09.01 Finitely generated abelian groups#^def-elementary\|Цілі елементарні перетворення]] | [[al.09.01 Finitely generated abelian groups#^thm-minors\|Задача 3 і зауваження 2]], [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]], [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]] |
| [[al.09.01 Finitely generated abelian groups#^thm-minors\|Задача 3 і зауваження 2]] | теорема | [[al.09.01 Finitely generated abelian groups#^prop-1\|Пропозиція 1]], [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]] | [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]] |
| [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]] | теорема | [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]], [[al.09.01 Finitely generated abelian groups#^prop-1\|Пропозиція 1]], [[al.09.01 Finitely generated abelian groups#^thm-minors\|Задача 3 і зауваження 2]] | [[al.09.01 Finitely generated abelian groups#^prop-index\|Задачі 4–5: індекс підгрупи]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]] |
| [[al.09.01 Finitely generated abelian groups#^prop-index\|Задачі 4–5: індекс підгрупи]] | твердж. | [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]] | — |
| [[al.09.01 Finitely generated abelian groups#^def-sum\|Пряма сума]] | озн. | [[al.08.02 The tensor algebra of a vector space#^def-external-sum\|Зовнішня пряма сума]] | [[al.09.01 Finitely generated abelian groups#^prop-2\|Пропозиція 2]], [[al.09.02 Ideals and quotient rings#^def-sum\|Означення 1–2]], [[al.10.01 Direct and semidirect products#^def-direct\|Означення 1–2]] |
| [[al.09.01 Finitely generated abelian groups#^prop-2\|Пропозиція 2]] | твердж. | [[al.09.01 Finitely generated abelian groups#^def-sum\|Пряма сума]], [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] | [[al.09.01 Finitely generated abelian groups#^prop-crt-general\|Задача 8: загальні модулі]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]] |
| [[al.09.01 Finitely generated abelian groups#^prop-crt-general\|Задача 8: загальні модулі]] | твердж. | [[al.09.01 Finitely generated abelian groups#^prop-2\|Пропозиція 2]] | — |
| [[al.09.01 Finitely generated abelian groups#^def-torsion\|Примарна група; кручення]] | озн. | — | [[al.09.03 Modules over principal ideal domains#^def-primary\|Означення 2]], [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]] |
| [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]] | теорема | [[al.09.01 Finitely generated abelian groups#^thm-5\|Теорема 5]], [[al.09.01 Finitely generated abelian groups#^prop-2\|Пропозиція 2]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.09.01 Finitely generated abelian groups#^prop-3\|Означення 7, пропозиція 3 і наслідок]], [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]], [[al.09.05 Algebraic extensions#^thm-integers\|Кільце цілих; задачі 2–3]], [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]] |
| [[al.09.01 Finitely generated abelian groups#^prop-3\|Означення 7, пропозиція 3 і наслідок]] | твердж. | [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]], [[al.04.03 Cyclic groups#^def-order\|Порядок елемента]] | [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] |
| [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] | теорема | [[al.09.01 Finitely generated abelian groups#^prop-3\|Означення 7, пропозиція 3 і наслідок]], [[al.03.02 General properties of polynomial roots#^thm-root-count\|Теорема 2]] | [[al.09.01 Finitely generated abelian groups#^prop-units\|Задачі 11–12]], [[al.09.01 Finitely generated abelian groups#^prop-x4\|Задача 13]], [[al.09.02 Ideals and quotient rings#^thm-gauss\|Приклад 13]], [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]], [[al.10.06 Galois extensions#^thm-1\|Теорема 1]] |
| [[al.09.01 Finitely generated abelian groups#^prop-units\|Задачі 11–12]] | твердж. | [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]], [[al.04.03 Cyclic groups#^thm-order-power\|Пропозиція 2]] | [[al.09.02 Ideals and quotient rings#^prop-units-n\|Задачі 1–2 Вінберга]] |
| [[al.09.01 Finitely generated abelian groups#^prop-x4\|Задача 13]] | твердж. | [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] | — |

## [[al.09.02 Ideals and quotient rings\|al.09.02 Ідеали й факторкільця]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | озн. | [[al.01.03 Rings and fields#^def-ring\|Кільце]], [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]] | [[al.09.02 Ideals and quotient rings#^prop-1\|Пропозиція 1]], [[al.09.02 Ideals and quotient rings#^def-sum\|Означення 1–2]], [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]], [[al.09.03 Modules over principal ideal domains#^def-cyclic\|Циклічний модуль, анулятор]], [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]], [[al.09.04 Noetherian rings#^def-radical\|Нільпотенти, радикал]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-points\|Точки ↔ гомоморфізми]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-variety\|Означення 2; алгебра многочленів на]] |
| [[al.09.02 Ideals and quotient rings#^prop-1\|Пропозиція 1]] | теорема | [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]], [[al.01.05 Residue rings#^def-compatible\|Узгоджене відношення]] | [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] |
| [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] | озн. | [[al.04.05 Partition into cosets#^thm-normal\|Теорема 3]], [[al.09.02 Ideals and quotient rings#^prop-1\|Пропозиція 1]], [[al.01.05 Residue rings#^prop-identities-pass\|Успадкування властивостей]] | [[al.09.02 Ideals and quotient rings#^thm-1\|Теорема 1]], [[al.09.03 Modules over principal ideal domains#^def-quotient-module\|Фактормодуль, гомоморфізм]], [[al.09.04 Noetherian rings#^prop-1\|Пропозиція 1]] |
| [[al.09.02 Ideals and quotient rings#^thm-1\|Теорема 1]] | теорема | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]], [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] | [[al.09.02 Ideals and quotient rings#^thm-5\|Теорема 5]], [[al.09.05 Algebraic extensions#^thm-2\|Теорема 2]] |
| [[al.09.02 Ideals and quotient rings#^def-sum\|Означення 1–2]] | озн. | [[al.09.01 Finitely generated abelian groups#^def-sum\|Пряма сума]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | — |
| [[al.09.02 Ideals and quotient rings#^prop-units-n\|Задачі 1–2 Вінберга]] | твердж. | [[al.09.01 Finitely generated abelian groups#^prop-units\|Задачі 11–12]] | — |
| [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]] | озн. | [[al.03.05 Divisibility in Euclidean rings#^def-integral-domain\|Означення 1]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]], [[al.09.05 Algebraic extensions#^def-minimal\|Мінімальний многочлен, степінь елемента]], [[al.09.07 Factorization into primes#^def-factorial\|Означення 1]] |
| [[al.09.02 Ideals and quotient rings#^thm-2\|Теорема 2]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^def-euclidean\|Означення 2]] | — |
| [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]] | теорема | [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]], [[al.03.05 Divisibility in Euclidean rings#^def-gcd\|Означення 3]] | [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]], [[al.09.02 Ideals and quotient rings#^thm-5\|Теорема 5]], [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]], [[al.09.07 Factorization into primes#^def-factorial\|Означення 1]] |
| [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]], [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]], [[al.01.05 Residue rings#^thm-field-iff-prime\|Теорема 1]] | [[al.09.02 Ideals and quotient rings#^thm-gauss\|Приклад 13]], [[al.09.03 Modules over principal ideal domains#^thm-3\|Теорема 3]], [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]] |
| [[al.09.02 Ideals and quotient rings#^thm-gauss\|Приклад 13]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]], [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] | [[al.09.02 Ideals and quotient rings#^thm-two-squares\|Задачі 4–5 Вінберга]] |
| [[al.09.02 Ideals and quotient rings#^thm-two-squares\|Задачі 4–5 Вінберга]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-gauss\|Приклад 13]], [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]] | — |
| [[al.09.02 Ideals and quotient rings#^thm-5\|Теорема 5]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]], [[al.09.02 Ideals and quotient rings#^thm-1\|Теорема 1]] | [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]] |
| [[al.09.02 Ideals and quotient rings#^prop-fourier\|Теорема про згортку]] | твердж. | [[al.01.04 The field of complex numbers#^thm-roots\|Корені -го степеня]] | — |

## [[al.09.03 Modules over principal ideal domains\|al.09.03 Модулі над кільцями головних ідеалів]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]] | озн. | [[al.01.03 Rings and fields#^def-ring-properties\|Комутативне, асоціативне кільце; одиниця]], [[al.01.06 Vector spaces#^def-vector-space\|Означення 1: векторний простір]] | [[al.09.03 Modules over principal ideal domains#^def-quotient-module\|Фактормодуль, гомоморфізм]], [[al.09.03 Modules over principal ideal domains#^def-cyclic\|Циклічний модуль, анулятор]], [[al.09.05 Algebraic extensions#^def-integral\|Цілий елемент; означення 3]] |
| [[al.09.03 Modules over principal ideal domains#^def-quotient-module\|Фактормодуль, гомоморфізм]] | озн. | [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]], [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] | — |
| [[al.09.03 Modules over principal ideal domains#^thm-1\|Теорема 1]] | теорема | [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.09.03 Modules over principal ideal domains#^thm-2\|Теорема 2]], [[al.09.03 Modules over principal ideal domains#^prop-relation\|Як обчислити інваріантні множники]] |
| [[al.09.03 Modules over principal ideal domains#^def-cyclic\|Циклічний модуль, анулятор]] | озн. | [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.03 Modules over principal ideal domains#^def-free\|Базис, вільний модуль]], [[al.09.03 Modules over principal ideal domains#^def-primary\|Означення 2]] |
| [[al.09.03 Modules over principal ideal domains#^thm-2\|Теорема 2]] | теорема | [[al.09.03 Modules over principal ideal domains#^thm-1\|Теорема 1]] | [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]] |
| [[al.09.03 Modules over principal ideal domains#^def-free\|Базис, вільний модуль]] | озн. | [[al.09.03 Modules over principal ideal domains#^def-cyclic\|Циклічний модуль, анулятор]], [[al.09.01 Finitely generated abelian groups#^def-free\|Твірні, незалежність, базис; означення 1]] | — |
| [[al.09.03 Modules over principal ideal domains#^thm-3\|Теорема 3]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]] | — |
| [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]] | теорема | [[al.09.01 Finitely generated abelian groups#^thm-3\|Теорема 3]], [[al.09.01 Finitely generated abelian groups#^prop-1\|Пропозиція 1]], [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]] | [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]], [[al.09.03 Modules over principal ideal domains#^prop-relation\|Як обчислити інваріантні множники]] |
| [[al.09.03 Modules over principal ideal domains#^def-primary\|Означення 2]] | озн. | [[al.09.03 Modules over principal ideal domains#^def-cyclic\|Циклічний модуль, анулятор]], [[al.09.01 Finitely generated abelian groups#^def-torsion\|Примарна група; кручення]] | — |
| [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]] | теорема | [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]], [[al.09.02 Ideals and quotient rings#^thm-5\|Теорема 5]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]] | [[al.09.03 Modules over principal ideal domains#^thm-6\|Теорема 6]], [[al.09.03 Modules over principal ideal domains#^thm-problems-1-2\|Задачі 1–2 Вінберга]], [[al.09.03 Modules over principal ideal domains#^prop-real\|Задача 3 Вінберга]] |
| [[al.09.03 Modules over principal ideal domains#^thm-6\|Теорема 6]] | теорема | [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]], [[al.06.04 Jordan normal form#^thm-3\|Теорема 3 і наслідок]] | — |
| [[al.09.03 Modules over principal ideal domains#^thm-problems-1-2\|Задачі 1–2 Вінберга]] | теорема | [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]], [[al.06.05 Functions of a linear operator#^def-minpoly\|Анулюючий і мінімальний многочлени]], [[al.06.05 Functions of a linear operator#^thm-1\|Теорема 1 і наслідки 1–3]] | — |
| [[al.09.03 Modules over principal ideal domains#^prop-relation\|Як обчислити інваріантні множники]] | твердж. | [[al.09.03 Modules over principal ideal domains#^thm-1\|Теорема 1]], [[al.09.03 Modules over principal ideal domains#^thm-4\|Теорема 4]] | — |
| [[al.09.03 Modules over principal ideal domains#^prop-real\|Задача 3 Вінберга]] | твердж. | [[al.09.03 Modules over principal ideal domains#^thm-5\|Теорема 5]] | — |

## [[al.09.04 Noetherian rings\|al.09.04 Нетерові кільця]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]] | озн. | [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.04 Noetherian rings#^prop-1\|Пропозиція 1]], [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]], [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]], [[al.09.07 Factorization into primes#^thm-1\|Теорема 1]] |
| [[al.09.04 Noetherian rings#^prop-1\|Пропозиція 1]] | теорема | [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]], [[al.09.02 Ideals and quotient rings#^def-quotient\|Факторкільце]] | [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]], [[al.09.04 Noetherian rings#^cor-2\|Наслідки 1–2, зауваження 2]] |
| [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]] | теорема | [[al.09.04 Noetherian rings#^prop-1\|Пропозиція 1]], [[al.09.03 Modules over principal ideal domains#^thm-2\|Теорема 2]] | [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]], [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]], [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]] |
| [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]] | теорема | [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]], [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]] | [[al.09.04 Noetherian rings#^cor-2\|Наслідки 1–2, зауваження 2]], [[al.09.04 Noetherian rings#^prop-groebner\|Що дає такий базис]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-variety\|Означення 2; алгебра многочленів на]] |
| [[al.09.04 Noetherian rings#^cor-2\|Наслідки 1–2, зауваження 2]] | теорема | [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]], [[al.09.04 Noetherian rings#^prop-1\|Пропозиція 1]] | [[al.09.04 Noetherian rings#^def-groebner\|Старший моном, базис Ґребнера]], [[al.09.04 Noetherian rings#^thm-3\|Теорема 3]] |
| [[al.09.04 Noetherian rings#^def-groebner\|Старший моном, базис Ґребнера]] | озн. | [[al.03.07 Polynomials in several variables#^def-lex\|Лексикографічний порядок]], [[al.09.04 Noetherian rings#^cor-2\|Наслідки 1–2, зауваження 2]] | [[al.09.04 Noetherian rings#^prop-groebner\|Що дає такий базис]] |
| [[al.09.04 Noetherian rings#^prop-groebner\|Що дає такий базис]] | твердж. | [[al.09.04 Noetherian rings#^def-groebner\|Старший моном, базис Ґребнера]], [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]] | — |
| [[al.09.04 Noetherian rings#^def-radical\|Нільпотенти, радикал]] | озн. | [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.04 Noetherian rings#^thm-3\|Теорема 3]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]] |
| [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]] | озн. | [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]], [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] | [[al.09.04 Noetherian rings#^prop-2\|Пропозиція 2 і наслідок]], [[al.09.07 Factorization into primes#^thm-2\|Теорема 2]], [[al.09.07 Factorization into primes#^def-valuation\|Нормування, прості дивізори]], [[al.09.07 Factorization into primes#^thm-6\|Теорема 6, лема 3, наслідки]] |
| [[al.09.04 Noetherian rings#^prop-2\|Пропозиція 2 і наслідок]] | теорема | [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]] | [[al.09.04 Noetherian rings#^thm-3\|Теорема 3]] |
| [[al.09.04 Noetherian rings#^thm-3\|Теорема 3]] | теорема | [[al.09.04 Noetherian rings#^cor-2\|Наслідки 1–2, зауваження 2]], [[al.09.04 Noetherian rings#^prop-2\|Пропозиція 2 і наслідок]], [[al.09.04 Noetherian rings#^def-radical\|Нільпотенти, радикал]] | — |

## [[al.09.05 Algebraic extensions\|al.09.05 Алгебраїчні розширення]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] | озн. | [[al.01.03 Rings and fields#^def-subfield\|Підполе]], [[al.02.02 Basis and dimension of a vector space#^thm-dimension\|Теорема 2]] | [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]], [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]], [[al.09.05 Algebraic extensions#^def-trace\|Слід елемента]], [[al.10.07 The fundamental theorem of Galois theory#^def-radicals\|Розв'язність у радикалах]] |
| [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]] | теорема | [[al.09.02 Ideals and quotient rings#^thm-4\|Теорема 4]], [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] | [[al.09.05 Algebraic extensions#^thm-2\|Теорема 2]], [[al.09.05 Algebraic extensions#^prop-sum\|Як знайти многочлен для]], [[al.09.05 Algebraic extensions#^def-splitting\|Означення 2]] |
| [[al.09.05 Algebraic extensions#^def-minimal\|Мінімальний многочлен, степінь елемента]] | озн. | [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]] | [[al.09.05 Algebraic extensions#^thm-2\|Теорема 2]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-transcendence\|Означення 1]] |
| [[al.09.05 Algebraic extensions#^thm-2\|Теорема 2]] | теорема | [[al.09.05 Algebraic extensions#^def-minimal\|Мінімальний многочлен, степінь елемента]], [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]], [[al.09.02 Ideals and quotient rings#^thm-1\|Теорема 1]] | [[al.09.05 Algebraic extensions#^thm-5\|Теореми 4–5]] |
| [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]] | теорема | [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] | [[al.09.05 Algebraic extensions#^thm-5\|Теореми 4–5]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-3\|Теорема 3 і наслідок]], [[al.10.06 Galois extensions#^prop-1\|Речення 1]], [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]] |
| [[al.09.05 Algebraic extensions#^thm-5\|Теореми 4–5]] | теорема | [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]], [[al.09.05 Algebraic extensions#^thm-2\|Теорема 2]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-1-2\|Пропозиції 1–2, наслідок]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-3\|Пропозиція 3]] |
| [[al.09.05 Algebraic extensions#^prop-sum\|Як знайти многочлен для]] | твердж. | [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]], [[al.08.01 Tensor product of vector spaces#^thm-trace-det\|Слід, визначник, власні значення]] | — |
| [[al.09.05 Algebraic extensions#^def-splitting\|Означення 2]] | озн. | [[al.09.05 Algebraic extensions#^thm-1\|Теорема 1]] | [[al.09.05 Algebraic extensions#^thm-6\|Теорема 6]], [[al.10.06 Galois extensions#^def-separable\|Сепарабельний многочлен]] |
| [[al.09.05 Algebraic extensions#^thm-6\|Теорема 6]] | теорема | [[al.09.05 Algebraic extensions#^def-splitting\|Означення 2]] | [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]], [[al.10.06 Galois extensions#^thm-2\|Теорема 2]] |
| [[al.09.05 Algebraic extensions#^thm-7\|Теорема 7]] | теорема | [[al.09.05 Algebraic extensions#^thm-6\|Теорема 6]], [[al.01.05 Residue rings#^thm-frobenius\|«Мрія першокурсника»]], [[al.04.05 Partition into cosets#^cor-lagrange\|Наслідки 1–4]], [[al.03.02 General properties of polynomial roots#^thm-multiplicity-derivative\|Теорема 4 і наслідок]], [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] | — |
| [[al.09.05 Algebraic extensions#^def-trace\|Слід елемента]] | озн. | [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] | [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]] |
| [[al.09.05 Algebraic extensions#^def-integral\|Цілий елемент; означення 3]] | озн. | [[al.09.03 Modules over principal ideal domains#^def-module\|Означення 1]] | [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-2\|Теорема 2]] |
| [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]] | теорема | [[al.09.05 Algebraic extensions#^def-integral\|Цілий елемент; означення 3]], [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]] | [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]], [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-2\|Теорема 2]] |
| [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]] | озн. | [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]], [[al.03.10 The field of rational functions#^def-quot\|Поле відношень]] | [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]], [[al.09.07 Factorization into primes#^thm-3\|Теорема 3]], [[al.09.07 Factorization into primes#^def-valuation\|Нормування, прості дивізори]] |
| [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]] | теорема | [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]], [[al.09.05 Algebraic extensions#^def-trace\|Слід елемента]], [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]], [[al.09.04 Noetherian rings#^thm-1\|Теорема 1]] | [[al.09.05 Algebraic extensions#^thm-integers\|Кільце цілих; задачі 2–3]] |
| [[al.09.05 Algebraic extensions#^thm-integers\|Кільце цілих; задачі 2–3]] | теорема | [[al.09.05 Algebraic extensions#^thm-12\|Теорема 12]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]] | [[al.09.07 Factorization into primes#^thm-6\|Теорема 6, лема 3, наслідки]] |

## [[al.09.06 Finitely generated algebras and affine algebraic varieties\|al.09.06 Скінченнопороджені алгебри й афінні алгебраїчні многовиди]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-transcendence\|Означення 1]] | озн. | [[al.09.05 Algebraic extensions#^def-minimal\|Мінімальний многочлен, степінь елемента]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-1-2\|Пропозиції 1–2, наслідок]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-3\|Пропозиція 3]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-2\|Теорема 2]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-1-2\|Пропозиції 1–2, наслідок]] | твердж. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-transcendence\|Означення 1]], [[al.09.05 Algebraic extensions#^thm-5\|Теореми 4–5]] | — |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-3\|Пропозиція 3]] | твердж. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-transcendence\|Означення 1]], [[al.09.05 Algebraic extensions#^thm-5\|Теореми 4–5]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-1\|Теорема 1]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-1\|Теорема 1]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-3\|Пропозиція 3]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-dimension\|Означення 5]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-2\|Теорема 2]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-transcendence\|Означення 1]], [[al.09.05 Algebraic extensions#^def-integral\|Цілий елемент; означення 3]], [[al.09.05 Algebraic extensions#^thm-8-11\|Теореми 8–11]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-3\|Теорема 3 і наслідок]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-3\|Теорема 3 і наслідок]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-2\|Теорема 2]], [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-4\|Теорема 4]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-4\|Теорема 4]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-3\|Теорема 3 і наслідок]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-points\|Точки ↔ гомоморфізми]] | твердж. | [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-4\|Теорема 4]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-points\|Точки ↔ гомоморфізми]], [[al.09.04 Noetherian rings#^def-radical\|Нільпотенти, радикал]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^cor-certificate\|Наслідок]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-dictionary\|Словник]], [[al.09.07 Factorization into primes#^thm-5\|Теорема 5]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^cor-certificate\|Наслідок]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]] | — |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-variety\|Означення 2; алгебра многочленів на]] | озн. | [[al.09.04 Noetherian rings#^thm-2\|Теорема 2]], [[al.09.02 Ideals and quotient rings#^def-ideal\|Ідеал]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-dictionary\|Словник]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-zariski\|Топологія Зариського; означення 3–4]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-dictionary\|Словник]] | твердж. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-variety\|Означення 2; алгебра многочленів на]] | — |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-zariski\|Топологія Зариського; означення 3–4]] | озн. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-variety\|Означення 2; алгебра многочленів на]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-6\|Теорема 6]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-4\|Пропозиція 4]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-6\|Теорема 6]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-zariski\|Топологія Зариського; означення 3–4]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-dimension\|Означення 5]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^prop-4\|Пропозиція 4]] | твердж. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-zariski\|Топологія Зариського; означення 3–4]] | — |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-dimension\|Означення 5]] | озн. | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-1\|Теорема 1]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-6\|Теорема 6]] | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-7\|Теорема 7]] |
| [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-7\|Теорема 7]] | теорема | [[al.09.06 Finitely generated algebras and affine algebraic varieties#^def-dimension\|Означення 5]] | [[al.09.07 Factorization into primes#^thm-5\|Теорема 5]] |

## [[al.09.07 Factorization into primes\|al.09.07 Розклад на прості множники]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.09.07 Factorization into primes#^thm-1\|Теорема 1]] | теорема | [[al.09.04 Noetherian rings#^def-noetherian\|Означення 1]], [[al.03.05 Divisibility in Euclidean rings#^def-prime\|Означення 4]] | — |
| [[al.09.07 Factorization into primes#^thm-2\|Теорема 2]] | теорема | [[al.03.05 Divisibility in Euclidean rings#^thm-ufd\|Теорема 2]], [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]] | [[al.09.07 Factorization into primes#^def-factorial\|Означення 1]], [[al.09.07 Factorization into primes#^lemma-1\|Лема 1]] |
| [[al.09.07 Factorization into primes#^def-factorial\|Означення 1]] | озн. | [[al.09.02 Ideals and quotient rings#^def-pid\|Означення 3]], [[al.09.07 Factorization into primes#^thm-2\|Теорема 2]], [[al.09.02 Ideals and quotient rings#^thm-3\|Теорема 3]] | [[al.09.07 Factorization into primes#^thm-3\|Теорема 3]] |
| [[al.09.07 Factorization into primes#^thm-3\|Теорема 3]] | теорема | [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]], [[al.09.07 Factorization into primes#^def-factorial\|Означення 1]], [[al.03.06 Polynomials with rational coefficients#^thm-rational-roots\|Теорема 1]] | — |
| [[al.09.07 Factorization into primes#^lemma-1\|Лема 1]] | лема | [[al.03.06 Polynomials with rational coefficients#^thm-gauss\|Теорема 2]], [[al.09.07 Factorization into primes#^thm-2\|Теорема 2]] | [[al.09.07 Factorization into primes#^thm-4\|Теорема 4 і наслідок]] |
| [[al.09.07 Factorization into primes#^thm-4\|Теорема 4 і наслідок]] | теорема | [[al.09.07 Factorization into primes#^lemma-1\|Лема 1]] | [[al.09.07 Factorization into primes#^thm-5\|Теорема 5]] |
| [[al.09.07 Factorization into primes#^lemma-2\|Лема 2]] | лема | [[al.03.07 Polynomials in several variables#^thm-functions\|Теорема 1]] | — |
| [[al.09.07 Factorization into primes#^thm-5\|Теорема 5]] | теорема | [[al.09.07 Factorization into primes#^thm-4\|Теорема 4 і наслідок]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-5\|Теорема 5]], [[al.09.06 Finitely generated algebras and affine algebraic varieties#^thm-7\|Теорема 7]] | — |
| [[al.09.07 Factorization into primes#^def-valuation\|Нормування, прості дивізори]] | озн. | [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]], [[al.09.05 Algebraic extensions#^def-normal\|Нормальне кільце]] | — |
| [[al.09.07 Factorization into primes#^thm-6\|Теорема 6, лема 3, наслідки]] | теорема | [[al.09.05 Algebraic extensions#^thm-integers\|Кільце цілих; задачі 2–3]], [[al.09.04 Noetherian rings#^def-prime\|Означення 2; максимальний ідеал]] | [[al.09.07 Factorization into primes#^thm-dedekind\|Єдиність розкладу ідеалів]] |
| [[al.09.07 Factorization into primes#^thm-dedekind\|Єдиність розкладу ідеалів]] | теорема | [[al.09.07 Factorization into primes#^thm-6\|Теорема 6, лема 3, наслідки]] | — |

## [[al.10.01 Direct and semidirect products\|al.10.01 Прямі й напівпрямі добутки]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.01 Direct and semidirect products#^def-direct\|Означення 1–2]] | озн. | [[al.04.01 Definition and examples#^def-group\|Означення 2]], [[al.09.01 Finitely generated abelian groups#^def-sum\|Пряма сума]] | [[al.10.01 Direct and semidirect products#^prop-1\|Пропозиція 1]] |
| [[al.10.01 Direct and semidirect products#^lemma-1\|Лема 1]] | лема | [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] | [[al.10.01 Direct and semidirect products#^prop-1\|Пропозиція 1]] |
| [[al.10.01 Direct and semidirect products#^prop-1\|Пропозиція 1]] | теорема | [[al.10.01 Direct and semidirect products#^lemma-1\|Лема 1]], [[al.10.01 Direct and semidirect products#^def-direct\|Означення 1–2]] | — |
| [[al.10.01 Direct and semidirect products#^def-aut\|Автоморфізми, центр]] | озн. | [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] | [[al.10.01 Direct and semidirect products#^thm-inner\|Внутрішні автоморфізми]], [[al.10.01 Direct and semidirect products#^thm-external\|Зовнішній напівпрямий добуток]] |
| [[al.10.01 Direct and semidirect products#^thm-inner\|Внутрішні автоморфізми]] | теорема | [[al.10.01 Direct and semidirect products#^def-aut\|Автоморфізми, центр]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]] |
| [[al.10.01 Direct and semidirect products#^def-semidirect\|Означення 4]] | озн. | [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] | [[al.10.01 Direct and semidirect products#^thm-external\|Зовнішній напівпрямий добуток]] |
| [[al.10.01 Direct and semidirect products#^thm-external\|Зовнішній напівпрямий добуток]] | теорема | [[al.10.01 Direct and semidirect products#^def-semidirect\|Означення 4]], [[al.10.01 Direct and semidirect products#^def-aut\|Автоморфізми, центр]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | — |

## [[al.10.02 The commutator subgroup\|al.10.02 Комутант]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.02 The commutator subgroup#^def-commutator\|Комутатор, комутант]] | озн. | [[al.04.04 Generating sets#^def-generated\|Формула]] | [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]], [[al.10.02 The commutator subgroup#^def-solvable\|Розв'язна група]] |
| [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]] | твердж. | [[al.10.02 The commutator subgroup#^def-commutator\|Комутатор, комутант]], [[al.04.06 Homomorphisms#^prop-hom\|Властивості 1)–5)]], [[al.10.01 Direct and semidirect products#^thm-inner\|Внутрішні автоморфізми]] | [[al.10.02 The commutator subgroup#^thm-1\|Теорема 1]], [[al.10.02 The commutator subgroup#^prop-solvable\|Успадкування]] |
| [[al.10.02 The commutator subgroup#^thm-1\|Теорема 1]] | теорема | [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | — |
| [[al.10.02 The commutator subgroup#^prop-1\|Речення 1]] | твердж. | [[al.04.04 Generating sets#^thm-transpositions\|Теорема 1]], [[al.04.06 Homomorphisms#^def-sign\|Знак підстановки]] | — |
| [[al.10.02 The commutator subgroup#^prop-2\|Речення 2]] | твердж. | [[al.04.04 Generating sets#^thm-elementary\|Теорема 2]], [[al.02.04 Determinants#^prop-type1\|Пропозиція 2]] | — |
| [[al.10.02 The commutator subgroup#^def-solvable\|Розв'язна група]] | озн. | [[al.10.02 The commutator subgroup#^def-commutator\|Комутатор, комутант]] | [[al.10.02 The commutator subgroup#^prop-solvable\|Успадкування]], [[al.10.05 Simple groups#^prop-abelian\|Абелеві атоми]], [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] |
| [[al.10.02 The commutator subgroup#^prop-solvable\|Успадкування]] | твердж. | [[al.10.02 The commutator subgroup#^def-solvable\|Розв'язна група]], [[al.10.02 The commutator subgroup#^prop-basic\|Властивості]] | [[al.10.04 Sylow theorems#^cor-1\|Наслідки 1 і 2]], [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] |

## [[al.10.03 Group actions\|al.10.03 Дії]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.03 Group actions#^def-action\|Дія]] | озн. | [[al.04.06 Homomorphisms#^def-hom\|Гомоморфізм; образ; ядро]] | [[al.10.03 Group actions#^prop-functions\|Дія на функціях]], [[al.10.03 Group actions#^def-orbits\|Орбіта, транзитивність, спряжені елементи]], [[al.10.03 Group actions#^def-stabilizer\|Стабілізатор; ізоморфізм дій]] |
| [[al.10.03 Group actions#^prop-functions\|Дія на функціях]] | твердж. | [[al.10.03 Group actions#^def-action\|Дія]] | — |
| [[al.10.03 Group actions#^def-orbits\|Орбіта, транзитивність, спряжені елементи]] | озн. | [[al.10.03 Group actions#^def-action\|Дія]], [[al.04.05 Partition into cosets#^def-orbit\|Орбіта; стабілізатор]] | [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]] |
| [[al.10.03 Group actions#^def-stabilizer\|Стабілізатор; ізоморфізм дій]] | озн. | [[al.10.03 Group actions#^def-action\|Дія]], [[al.04.05 Partition into cosets#^def-coset\|Порівнянність за модулем підгрупи; суміжні класи]] | [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]] |
| [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]] | теорема | [[al.10.03 Group actions#^def-stabilizer\|Стабілізатор; ізоморфізм дій]], [[al.04.05 Partition into cosets#^thm-orbit-stabilizer\|Теорема 2 і наслідок]] | [[al.10.03 Group actions#^lem-burnside\|Задача 2 автора: формула Бернсайда]], [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]], [[al.10.04 Sylow theorems#^lem-count\|Лічба за модулем]] |
| [[al.10.03 Group actions#^lem-burnside\|Задача 2 автора: формула Бернсайда]] | лема | [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]] | — |
| [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]] | озн. | [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]], [[al.10.03 Group actions#^def-orbits\|Орбіта, транзитивність, спряжені елементи]] | [[al.10.04 Sylow theorems#^thm-1\|Теорема 1]], [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]], [[al.10.04 Sylow theorems#^thm-4\|Теорема 4]] |

## [[al.10.04 Sylow theorems\|al.10.04 Теореми Силова]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.04 Sylow theorems#^lem-count\|Лічба за модулем]] | лема | [[al.10.03 Group actions#^thm-1\|Теорема 1 і наслідки]] | [[al.10.04 Sylow theorems#^thm-1\|Теорема 1]], [[al.10.04 Sylow theorems#^thm-3\|Теорема 3]] |
| [[al.10.04 Sylow theorems#^thm-1\|Теорема 1]] | теорема | [[al.10.04 Sylow theorems#^lem-count\|Лічба за модулем]], [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]] | [[al.10.04 Sylow theorems#^cor-1\|Наслідки 1 і 2]] |
| [[al.10.04 Sylow theorems#^cor-1\|Наслідки 1 і 2]] | наслідок | [[al.10.04 Sylow theorems#^thm-1\|Теорема 1]], [[al.10.02 The commutator subgroup#^prop-solvable\|Успадкування]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]] |
| [[al.10.04 Sylow theorems#^def-sylow\|Силовська -підгрупа]] | озн. | — | [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]] |
| [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]] | теорема | [[al.10.04 Sylow theorems#^def-sylow\|Силовська -підгрупа]], [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]], [[al.09.01 Finitely generated abelian groups#^thm-6\|Теорема 6]], [[al.09.01 Finitely generated abelian groups#^def-torsion\|Примарна група; кручення]] | [[al.10.04 Sylow theorems#^thm-3\|Теорема 3]], [[al.10.07 The fundamental theorem of Galois theory#^thm-fta\|Основна теорема алгебри ще раз]] |
| [[al.10.04 Sylow theorems#^thm-3\|Теорема 3]] | теорема | [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]], [[al.10.04 Sylow theorems#^lem-count\|Лічба за модулем]] | [[al.10.04 Sylow theorems#^thm-4\|Теорема 4]] |
| [[al.10.04 Sylow theorems#^thm-4\|Теорема 4]] | теорема | [[al.10.04 Sylow theorems#^thm-3\|Теорема 3]], [[al.10.03 Group actions#^def-centralizer\|Централізатор, нормалізатор]] | — |

## [[al.10.05 Simple groups\|al.10.05 Прості групи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.05 Simple groups#^def-simple\|Означення 1]] | озн. | [[al.04.05 Partition into cosets#^def-normal\|Нормальна підгрупа]] | [[al.10.05 Simple groups#^prop-abelian\|Абелеві атоми]], [[al.10.05 Simple groups#^def-series\|Композиційний ряд]], [[al.10.05 Simple groups#^def-psl\|def-psl]], [[al.10.05 Simple groups#^thm-so3\|Простота]] |
| [[al.10.05 Simple groups#^prop-abelian\|Абелеві атоми]] | твердж. | [[al.10.05 Simple groups#^def-simple\|Означення 1]], [[al.10.02 The commutator subgroup#^def-solvable\|Розв'язна група]], [[al.04.03 Cyclic groups#^thm-subgroups\|Теорема 2]] | — |
| [[al.10.05 Simple groups#^def-series\|Композиційний ряд]] | озн. | [[al.10.05 Simple groups#^def-simple\|Означення 1]] | [[al.10.05 Simple groups#^thm-jordan-holder\|Теорема Жордана — Гьольдера]] |
| [[al.10.05 Simple groups#^thm-jordan-holder\|Теорема Жордана — Гьольдера]] | теорема | [[al.10.05 Simple groups#^def-series\|Композиційний ряд]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]] |
| [[al.10.05 Simple groups#^lem-1\|Лема 1]] | лема | [[al.04.06 Homomorphisms#^prop-sign-cycles\|Задача 1: знак через цикли]] | [[al.10.05 Simple groups#^prop-1\|Речення 1]] |
| [[al.10.05 Simple groups#^prop-1\|Речення 1]] | теорема | [[al.10.05 Simple groups#^lem-1\|Лема 1]] | — |
| [[al.10.05 Simple groups#^def-psl\|def-psl]] | озн. | [[al.10.05 Simple groups#^def-simple\|Означення 1]] | — |
| [[al.10.05 Simple groups#^thm-so3\|Простота]] | теорема | [[al.10.05 Simple groups#^def-simple\|Означення 1]] | — |

## [[al.10.06 Galois extensions\|al.10.06 Розширення Галуа]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.06 Galois extensions#^prop-1\|Речення 1]] | твердж. | [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]] | [[al.10.06 Galois extensions#^thm-1\|Теорема 1]], [[al.10.06 Galois extensions#^def-galois\|Означення 1]], [[al.10.06 Galois extensions#^thm-2\|Теорема 2]] |
| [[al.10.06 Galois extensions#^thm-1\|Теорема 1]] | теорема | [[al.10.06 Galois extensions#^prop-1\|Речення 1]], [[al.09.01 Finitely generated abelian groups#^thm-7\|Теорема 7]] | [[al.10.06 Galois extensions#^def-galois\|Означення 1]], [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]] |
| [[al.10.06 Galois extensions#^lem-1\|Лема 1]] | лема | — | — |
| [[al.10.06 Galois extensions#^def-galois\|Означення 1]] | озн. | [[al.10.06 Galois extensions#^prop-1\|Речення 1]], [[al.10.06 Galois extensions#^thm-1\|Теорема 1]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]] |
| [[al.10.06 Galois extensions#^def-separable\|Сепарабельний многочлен]] | озн. | [[al.09.05 Algebraic extensions#^def-splitting\|Означення 2]] | [[al.10.06 Galois extensions#^prop-2\|Речення 2 і 3]] |
| [[al.10.06 Galois extensions#^prop-2\|Речення 2 і 3]] | твердж. | [[al.10.06 Galois extensions#^def-separable\|Сепарабельний многочлен]] | — |
| [[al.10.06 Galois extensions#^thm-2\|Теорема 2]] | теорема | [[al.09.05 Algebraic extensions#^thm-6\|Теорема 6]], [[al.10.06 Galois extensions#^prop-1\|Речення 1]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] |

## [[al.10.07 The fundamental theorem of Galois theory\|al.10.07 Основна теорема теорії Галуа]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]] | теорема | [[al.10.06 Galois extensions#^thm-1\|Теорема 1]], [[al.10.06 Galois extensions#^def-galois\|Означення 1]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]], [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]], [[al.10.07 The fundamental theorem of Galois theory#^thm-fta\|Основна теорема алгебри ще раз]] |
| [[al.10.07 The fundamental theorem of Galois theory#^def-radicals\|Розв'язність у радикалах]] | озн. | [[al.09.05 Algebraic extensions#^def-finite\|Означення 1]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] |
| [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] | теорема | [[al.10.02 The commutator subgroup#^def-solvable\|Розв'язна група]], [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]], [[al.10.07 The fundamental theorem of Galois theory#^def-radicals\|Розв'язність у радикалах]], [[al.10.02 The commutator subgroup#^prop-solvable\|Успадкування]], [[al.10.06 Galois extensions#^thm-2\|Теорема 2]] | [[al.10.07 The fundamental theorem of Galois theory#^cor-general\|Загальне рівняння]] |
| [[al.10.07 The fundamental theorem of Galois theory#^cor-general\|Загальне рівняння]] | наслідок | [[al.10.07 The fundamental theorem of Galois theory#^thm-2\|Теорема 2]] | — |
| [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]] | теорема | [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]], [[al.09.05 Algebraic extensions#^thm-3\|Теорема 3]], [[al.10.05 Simple groups#^thm-jordan-holder\|Теорема Жордана — Гьольдера]], [[al.10.04 Sylow theorems#^cor-1\|Наслідки 1 і 2]] | [[al.10.07 The fundamental theorem of Galois theory#^thm-fta\|Основна теорема алгебри ще раз]] |
| [[al.10.07 The fundamental theorem of Galois theory#^thm-fta\|Основна теорема алгебри ще раз]] | теорема | [[al.10.07 The fundamental theorem of Galois theory#^thm-1\|Теорема 1]], [[al.10.07 The fundamental theorem of Galois theory#^thm-3\|Теорема 3]], [[al.10.04 Sylow theorems#^thm-2\|Теорема 2]] | — |

## [[al.11.01 Invariant subspaces\|al.11.01 Інваріантні підпростори]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.11.01 Invariant subspaces#^def-representation\|Означення 1]] | озн. | [[al.06.01 The matrix of a linear operator#^thm-algebra\|Алгебра, група, ранг і визначник оператора]], [[al.04.06 Homomorphisms#^thm-first-iso\|Теорема 1]] | [[al.11.01 Invariant subspaces#^def-morphism\|Означення 2]], [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]] |
| [[al.11.01 Invariant subspaces#^def-morphism\|Означення 2]] | озн. | [[al.11.01 Invariant subspaces#^def-representation\|Означення 1]], [[al.05.02 Linear maps#^def-linear\|Означення 1]] | [[al.11.01 Invariant subspaces#^prop-1\|Пропозиція 1]], [[al.11.01 Invariant subspaces#^def-isotypic\|Означення 6]] |
| [[al.11.01 Invariant subspaces#^prop-1\|Пропозиція 1]] | теорема | [[al.11.01 Invariant subspaces#^def-morphism\|Означення 2]], [[al.02.03 Rank of a matrix#^thm-nullity\|Теорема 3]], [[al.08.01 Tensor product of vector spaces#^def-extension\|Розширення поля]] | — |
| [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]] | озн. | [[al.06.01 The matrix of a linear operator#^def-invariant\|Означення 3]], [[al.11.01 Invariant subspaces#^def-representation\|Означення 1]] | [[al.11.01 Invariant subspaces#^prop-2\|Пропозиція 2]], [[al.11.01 Invariant subspaces#^ex-standard\|Приклади 3–5]], [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]], [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]] |
| [[al.11.01 Invariant subspaces#^prop-2\|Пропозиція 2]] | теорема | [[al.06.02 Eigenvectors#^def-complexification\|Комплексифікація]], [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]] | [[al.11.01 Invariant subspaces#^ex-standard\|Приклади 3–5]] |
| [[al.11.01 Invariant subspaces#^ex-standard\|Приклади 3–5]] | теорема | [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]], [[al.11.01 Invariant subspaces#^prop-2\|Пропозиція 2]] | — |
| [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]] | теорема | [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]], [[al.05.02 Linear maps#^def-ker-im\|Образ і ядро]] | [[al.11.01 Invariant subspaces#^thm-schur\|Теорема 2]], [[al.11.01 Invariant subspaces#^cor-schur\|Наслідки 1–2]], [[al.11.01 Invariant subspaces#^thm-isotypic\|Компоненти не залежать від розкладу]] |
| [[al.11.01 Invariant subspaces#^thm-schur\|Теорема 2]] | теорема | [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]], [[al.06.02 Eigenvectors#^thm-1\|Теорема 1 і наслідок]] | [[al.11.01 Invariant subspaces#^cor-schur\|Наслідки 1–2]], [[al.11.01 Invariant subspaces#^prop-4\|Пропозиція 4 і наслідок]] |
| [[al.11.01 Invariant subspaces#^cor-schur\|Наслідки 1–2]] | теорема | [[al.11.01 Invariant subspaces#^thm-schur\|Теорема 2]], [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]] | [[al.11.01 Invariant subspaces#^thm-4\|Теорема 4]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-abelian\|Приклад 2]] |
| [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]] | озн. | [[al.11.01 Invariant subspaces#^def-irreducible\|Підпредставлення, факторпредставлення, незвідність]], [[al.05.01 Subspaces#^def-direct-sum\|Означення 5]] | [[al.11.01 Invariant subspaces#^prop-3\|Пропозиція 3]], [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]] |
| [[al.11.01 Invariant subspaces#^prop-3\|Пропозиція 3]] | теорема | [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]] | [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]] |
| [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]] | теорема | [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]], [[al.11.01 Invariant subspaces#^prop-3\|Пропозиція 3]] | [[al.11.01 Invariant subspaces#^cor-sum\|Означення 5, наслідки 1–2]], [[al.11.01 Invariant subspaces#^def-isotypic\|Означення 6]], [[al.11.01 Invariant subspaces#^thm-4\|Теорема 4]] |
| [[al.11.01 Invariant subspaces#^cor-sum\|Означення 5, наслідки 1–2]] | теорема | [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]] | — |
| [[al.11.01 Invariant subspaces#^def-isotypic\|Означення 6]] | озн. | [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]], [[al.11.01 Invariant subspaces#^def-morphism\|Означення 2]] | [[al.11.01 Invariant subspaces#^thm-isotypic\|Компоненти не залежать від розкладу]] |
| [[al.11.01 Invariant subspaces#^thm-isotypic\|Компоненти не залежать від розкладу]] | теорема | [[al.11.01 Invariant subspaces#^thm-1\|Теорема 1]], [[al.11.01 Invariant subspaces#^def-isotypic\|Означення 6]] | [[al.11.01 Invariant subspaces#^prop-4\|Пропозиція 4 і наслідок]] |
| [[al.11.01 Invariant subspaces#^thm-4\|Теорема 4]] | теорема | [[al.11.01 Invariant subspaces#^cor-schur\|Наслідки 1–2]], [[al.11.01 Invariant subspaces#^thm-3\|Теорема 3]], [[al.08.01 Tensor product of vector spaces#^def-1\|Означення 1]] | [[al.11.01 Invariant subspaces#^thm-burnside\|Теорема 5]] |
| [[al.11.01 Invariant subspaces#^thm-burnside\|Теорема 5]] | теорема | [[al.11.01 Invariant subspaces#^thm-4\|Теорема 4]], [[al.08.01 Tensor product of vector spaces#^thm-hom\|Приклади 2–3]] | — |
| [[al.11.01 Invariant subspaces#^prop-4\|Пропозиція 4 і наслідок]] | теорема | [[al.11.01 Invariant subspaces#^thm-isotypic\|Компоненти не залежать від розкладу]], [[al.11.01 Invariant subspaces#^thm-schur\|Теорема 2]] | — |

## [[al.11.02 Complete reducibility of representations of finite and compact groups\|al.11.02 Повна звідність представлень скінченних і компактних груп]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-1\|Лема 1]] | теорема | [[al.07.02 Affine maps#^prop-3\|Пропозиція 3]], [[al.07.01 Affine spaces#^def-barycentric\|Барицентрична комбінація]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-trace\|Скільки інваріантів?]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-1\|Лема 1]], [[al.11.01 Invariant subspaces#^def-completely-reducible\|Означення 4]], [[al.07.01 Affine spaces#^thm-2\|Теорема 2]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-cube\|Приклад 1]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-2\|Теорема 2 і наслідок]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-cube\|Приклад 1]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]], [[al.06.02 Eigenvectors#^prop-1\|Пропозиція 1]] | — |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-topological\|Означення 1]] | озн. | [[an.02.06 Product topology#^def-tvs\|Топологічна група, топологічний векторний простір]], [[an.02.07 Compact spaces. Elementary properties#^def-compact\|Компактний простір]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-centre\|Центр ваги опуклої множини]] | озн. | [[al.07.03 Convex sets#^prop-3\|Пропозиція 3]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-centre\|Властивості центра ваги]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-centre\|Властивості центра ваги]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-centre\|Центр ваги опуклої множини]], [[al.07.03 Convex sets#^thm-2\|Теорема 2]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-centre\|Властивості центра ваги]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^def-topological\|Означення 1]], [[al.07.03 Convex sets#^prop-2\|Пропозиція 2]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-2\|Теорема 2 і наслідок]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-3\|Теорема 3]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-2\|Теорема 2 і наслідок]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]], [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-1\|Теорема 1 і наслідок]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-abelian\|Приклад 2]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^ex-abelian\|Приклад 2]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-2\|Теорема 2 і наслідок]], [[al.11.01 Invariant subspaces#^cor-schur\|Наслідки 1–2]] | — |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-3\|Теорема 3]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-2\|Лема 2]], [[al.05.05 Euclidean space#^def-euclidean\|Означення 1]] | [[al.11.02 Complete reducibility of representations of finite and compact groups#^cor-3\|Наслідок]] |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^cor-3\|Наслідок]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^thm-3\|Теорема 3]], [[al.05.05 Euclidean space#^def-orthonormal\|Означення 3–4]] | — |
| [[al.11.02 Complete reducibility of representations of finite and compact groups#^prop-trace\|Скільки інваріантів?]] | теорема | [[al.11.02 Complete reducibility of representations of finite and compact groups#^lem-1\|Лема 1]] | — |
