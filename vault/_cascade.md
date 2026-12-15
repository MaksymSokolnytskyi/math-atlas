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
| [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]] | озн. | [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] |
| [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]] | теорема | [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] |
| [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | озн. | [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]] |
| [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | теорема | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] |
| [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | озн. | — | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]], [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[al.01.01 Introduction#^def-operation\|Операція]] |

## [[an.01.02 Maps. Functions\|an.01.02 Відображення. Функції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[al.01.01 Introduction#^def-operation\|Операція]] |
| [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]], [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[an.01.05 Cardinality. Countable sets#^thm-cantor\|Теорема 6]], [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] |
| [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] |
| [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] |
| [[an.01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] | теорема | [[an.01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | — |
| [[an.01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]] | теорема | [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.05 Cardinality. Countable sets#^def-cardinal-ops\|Арифметика потужностей]] |
| [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | озн. | — | [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.05 Cardinality. Countable sets#^def-equipotent\|Рівнопотужність]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] |
| [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | теорема | [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] |
| [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | аксіома | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]], [[an.01.05 Cardinality. Countable sets#^thm-bernstein\|Теорема 3]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]], [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]], [[an.01.05 Cardinality. Countable sets#^thm-aleph0-least\|Теорема 7]], [[an.01.05 Cardinality. Countable sets#^cor-countable-union\|Наслідок 1°]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]] |
| [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | теорема | [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]] |
| [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | озн. | — | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]] |
| [[an.01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]] | озн. | [[an.01.02 Maps. Functions#^def-composition\|Композиція]] | — |

## [[an.01.03 Equivalence relations. Quotient set\|an.01.03 Відношення еквівалентності. Фактормножина]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.04 Order relations#^def-order\|Відношення порядку]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.05 Cardinality. Countable sets#^def-cardinal\|Кардинальне число]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]] | озн. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | — |
| [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] | твердж. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[an.01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[an.01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]], [[an.01.05 Cardinality. Countable sets#^prop-surjection-card\|Сюр'єкція не збільшує потужність]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[an.01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[an.01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | твердж. | [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] | теорема | [[an.01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[an.01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] |
| [[an.01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] | озн. | [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[an.01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[an.01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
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
| [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | озн. | [[an.01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]], [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]] | [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[an.01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]], [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
| [[an.01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] | твердж. | [[an.01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^def-maximum\|Максимум, мінімум]] | — |
| [[an.01.04 Order relations#^def-maximal\|Максимальний елемент]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | теорема | [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]], [[an.01.05 Cardinality. Countable sets#^thm-reals-uncountable\|Теорема 9]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]], [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]] |
| [[an.01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]] | твердж. | [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]] | твердж. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | — |
| [[an.01.04 Order relations#^prop-envelope\|Верхня обвідна]] | твердж. | [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]] | твердж. | [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]] |
| [[an.01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]] | твердж. | [[an.01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]], [[an.01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[an.01.04 Order relations#^def-interval\|Інтервали й перерізи]] | озн. | [[an.01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[an.01.04 Order relations#^def-extended-line\|Пополнена пряма]] | озн. | [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] |
| [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] | твердж. | [[an.01.04 Order relations#^def-extended-line\|Пополнена пряма]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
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
| [[an.01.05 Cardinality. Countable sets#^thm-absorption\|Теорема 5]] | теорема | [[an.01.05 Cardinality. Countable sets#^thm-cardinal-arith\|Теорема 4]], [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | — |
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
| [[an.01.06 Some basic notions of logic#^thm-contrapositive\|Теорема 11]] | теорема | [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]] | — |
| [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | озн. | — | [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.06 Some basic notions of logic#^prop-explosion\|З суперечності випливає все]] |
| [[an.01.06 Some basic notions of logic#^prop-logic-sets\|Словник «логіка ↔ множини»]] | твердж. | [[an.01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | — |
| [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | озн. | [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]], [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]] | [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]], [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]], [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]], [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]], [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]] |
| [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]] | озн. | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]] |
| [[an.01.06 Some basic notions of logic#^thm-negation\|Теорема 12]] | теорема | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | — |
| [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]] | озн. | [[an.01.06 Some basic notions of logic#^def-continuity-real\|Неперервність дійсної функції]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]] |
| [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]] | твердж. | [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.06 Some basic notions of logic#^def-uniform-continuity\|Рівномірна неперервність]] | [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]] |
| [[an.01.06 Some basic notions of logic#^prop-skolem\|Сколемізація]] | твердж. | [[an.01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | — |
| [[an.01.06 Some basic notions of logic#^prop-strong-constant\|означає, що стала]] | твердж. | [[an.01.06 Some basic notions of logic#^prop-quantifier-order\|prop-quantifier-order]], [[an.01.04 Order relations#^thm-lub-real\|Теорема 2]] | — |
| [[an.01.06 Some basic notions of logic#^prop-explosion\|З суперечності випливає все]] | твердж. | [[an.01.06 Some basic notions of logic#^def-or-and\|Зв'язки «або» і «і»]], [[an.01.06 Some basic notions of logic#^def-implication\|Імплікація, обернена теорема, еквівалентність]] | — |

## [[an.02.01 Metric spaces. Elementary examples\|an.02.01 Метричні простори. Елементарні приклади]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | озн. | [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]], [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] |
| [[an.02.01 Metric spaces. Elementary examples#^def-bounded\|Обмежена множина]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | — |
| [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]] | озн. | — | [[an.02.01 Metric spaces. Elementary examples#^prop-norm-consequences\|Наслідки аксіом норми]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]], [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-norm-consequences\|Наслідки аксіом норми]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]] | — |
| [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | теорема | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]] | [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] |
| [[an.02.01 Metric spaces. Elementary examples#^def-convex\|Відрізок і опукла множина]] | озн. | — | [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-balls-convex\|Кулі норми опуклі]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^def-convex\|Відрізок і опукла множина]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | — |
| [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]] | теорема | [[an.01.04 Order relations#^def-total-order\|Повний порядок]] | [[an.02.01 Metric spaces. Elementary examples#^prop-metric-examples\|Приклади метрик]], [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] |
| [[an.02.01 Metric spaces. Elementary examples#^prop-standard-norms\|Три норми на і]] | твердж. | [[an.02.01 Metric spaces. Elementary examples#^def-norm\|Норма]], [[an.02.01 Metric spaces. Elementary examples#^thm-cauchy-schwarz\|Нерівність Коші — Буняковського — Шварца]], [[an.02.01 Metric spaces. Elementary examples#^thm-norm-metric\|Норма задає метрику, і лише такі метрики походять з норм]] | — |

## [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density\|an.02.02 Відкриті й замкнені множини. Околи, внутрішність, межа, замикання, щільність]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]], [[an.01.06 Some basic notions of logic#^def-quantifiers\|Квантори]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | твердж. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]], [[an.02.01 Metric spaces. Elementary examples#^prop-triangle-consequences\|Наслідки нерівності трикутника]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.01 Metric spaces. Elementary examples#^def-balls\|Сфера, відкрита й замкнена куля]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-nbhd-axioms\|Властивості околів]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | — |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-iff-nbhd\|Теорема 1]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]] | — |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-balls-open\|Відкриті кулі відкриті, замкнені — замкнені]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closed\|Замкнена частина]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-exterior-boundary\|Зовнішність і межа]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-interior\|Теорема 2]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closure\|Теорема 4]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-boundary\|Теорема 3]], [[an.01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[an.01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]] | — |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^prop-open-closed-criteria\|Критерії відкритості й замкненості]] | твердж. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-interior\|Внутрішність]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]] | — |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-dense-separable\|Щільна множина, сепарабельний простір]] | озн. | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-closure\|Замикання, точка дотику]], [[an.01.05 Cardinality. Countable sets#^def-countable\|Зліченна множина]] | — |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]] | озн. | [[an.02.01 Metric spaces. Elementary examples#^def-metric\|Метричний простір]], [[an.01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-subspace\|Метричний підпростір]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-open\|Відкрита частина]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^def-neighbourhood\|Окіл]] | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] |
| [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-in-open\|Теорема 6]] | теорема | [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-subspace\|Теорема 5]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-open-axioms\|Властивості відкритих частин]], [[an.02.02 Open and closed sets. Neighbourhoods, interior, boundary, closure, density#^thm-closed-axioms\|Властивості замкнених частин]] | — |

## [[al.01.01 Introduction\|al.01.01 Вступ]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.01 Introduction#^def-operation\|Операція]] | озн. | [[an.01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[an.01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]] |
| [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]] | [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[al.01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]], [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]] |
| [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | твердж. | [[an.01.02 Maps. Functions#^def-composition\|Композиція]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]] |
| [[al.01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]] | твердж. | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | — |
| [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]], [[an.01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[al.01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]], [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]], [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[al.01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | — |
| [[al.01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]] | твердж. | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | — |
| [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | теорема | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[an.01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[an.01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[al.01.01 Introduction#^thm-transfer\|Принцип перенесення]] | теорема | [[al.01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | — |

## [[al.01.02 Abelian groups\|al.01.02 Абелеві групи]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | озн. | [[al.01.01 Introduction#^def-operation\|Операція]], [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]], [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]], [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] |
| [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]] | [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] |
| [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] |
| [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]] | теорема | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.01 Introduction#^def-operation\|Операція]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] |
| [[al.01.02 Abelian groups#^prop-one-sided\|Однобічні аксіоми]] | твердж. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^prop-zero-unique\|Нуль єдиний]] |
| [[al.01.02 Abelian groups#^thm-general-associativity\|Узагальнена асоціативність]] | теорема | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]] | — |
| [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] |
| [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]] | твердж. | [[al.01.01 Introduction#^def-operation-properties\|Властивості операції]], [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] |
| [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]] | озн. | [[al.01.02 Abelian groups#^def-abelian-group\|Абелева група]], [[al.01.02 Abelian groups#^def-abelian-group-mult\|Мультиплікативна абелева група]] | [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]], [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]], [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
| [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] | твердж. | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^prop-identities-inherited\|Тотожності успадковуються]], [[al.01.02 Abelian groups#^thm-subtraction\|Віднімання]], [[al.01.02 Abelian groups#^prop-neg-unique\|Протилежний єдиний]] | [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]] |
| [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]] | теорема | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^prop-subgroup-criterion\|Критерій підгрупи]] | [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] |
| [[al.01.02 Abelian groups#^thm-subgroups-of-r\|Підгрупи ℝ: циклічні або щільні]] | теорема | [[al.01.02 Abelian groups#^def-subgroup\|Підгрупа]], [[al.01.02 Abelian groups#^thm-subgroups-of-z\|Підгрупи ℤ]], [[an.01.04 Order relations#^def-supremum\|Точна верхня грань]], [[an.01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] | — |
