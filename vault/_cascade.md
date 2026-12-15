---
tags: [moc, generated]
---

# Каскад

*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*


Як одне будується на іншому. Стрілка $A \to B$: «$B$ спирається на $A$» — посилання на $A$ стоїть у формулюванні або доведенні $B$. Мітки й посилання — див. `src/mathkit/refs.py`.

```mermaid
flowchart TB
  subgraph an_01_01["§01.01 Множини. Елементарні операції"]
    def_set["озн.: Множина, частина, множина всіх частин"]:::def
    ax_extensionality["аксіома: Об'ємність"]:::axiom
    ax_separation["аксіома: Виділення"]:::axiom
    ax_power_set["аксіома: Множина частин"]:::axiom
    thm_powerset_card["теорема: Кількість частин"]:::thm
    def_complement["озн.: Включення і доповнення"]:::def
    thm_complement_props["теорема: Дві властивості доповнення"]:::thm
    def_union_intersection["озн.: Об'єднання, перетин, сім'я"]:::def
    thm_de_morgan["теорема: Закони де Моргана"]:::thm
    def_cartesian_product["озн.: Декартів добуток"]:::def
  end
  subgraph an_01_02["§01.02 Відображення. Функції"]
    def_map["озн.: Відображення, функція, оператор"]:::def
    def_injective["озн.: Ін'єкція, сюр'єкція, бієкція"]:::def
    def_image_preimage["озн.: Образ і прообраз"]:::def
    thm_image_ops["теорема: Властивості образу"]:::thm
    thm_image_cap_injective["теорема: Образ перетину: точна умова"]:::thm
    thm_preimage_ops["теорема: Прообраз зберігає все"]:::thm
    thm_image_preimage_exact["теорема: Образ прообразу: точні формули"]:::thm
    def_function_set["озн.: Множина відображень, сім'ї"]:::def
    def_composition["озн.: Композиція"]:::def
    thm_composition_props["теорема: Властивості композиції"]:::thm
    ax_choice["аксіома: Аксіома вибору"]:::axiom
    thm_one_sided_inverses["теорема: Односторонні обернені"]:::thm
    def_restriction["озн.: Звуження й продовження"]:::def
    def_change_of_variables["озн.: Заміна змінних і заміна функції"]:::def
  end
  subgraph an_01_03["§01.03 Відношення еквівалентності. Фактормножина"]
    def_relation["озн.: Бінарне відношення"]:::def
    def_equivalence["озн.: Відношення еквівалентності"]:::def
    def_equivalence_class["озн.: Клас еквівалентності"]:::def
    thm_classes_disjoint["теорема: Класи або збігаються, або не перетинаються"]:::thm
    def_partition["озн.: Розбиття"]:::def
    thm_partition_equivalence["теорема: Еквівалентності ⟷ розбиття"]:::thm
    prop_kernel["твердж.: Ядро відображення"]:::prop
    def_quotient_set["озн.: Фактормножина і канонічна сюр'єкція"]:::def
    thm_quotient_universal["теорема: Універсальна властивість фактормножини"]:::thm
    thm_canonical_factorization["теорема: Канонічний розклад відображення"]:::thm
    prop_coset_equivalence["твердж.: Суміжні класи — класи еквівалентності"]:::prop
    def_normal_subgroup["озн.: Інваріантна підгрупа"]:::def
    thm_quotient_group["теорема: Фактогрупа"]:::thm
    def_quotient_space["озн.: Фактопростір"]:::def
    thm_complement_model["теорема: Доповнення — модель фактопростору"]:::thm
    thm_complement_exists["теорема: Існування доповнення"]:::thm
  end
  subgraph an_01_04["§01.04 Відношення порядку"]
    def_order["озн.: Відношення порядку"]:::def
    def_total_order["озн.: Повний порядок"]:::def
    def_bounds["озн.: Мажоранта, мажорована частина"]:::def
    def_maximum["озн.: Максимум, мінімум"]:::def
    prop_max_unique["твердж.: Максимум єдиний"]:::prop
    def_supremum["озн.: Точна верхня грань"]:::def
    prop_sup_max["твердж.: sup єдиний; sup ∈ A ⟺ це максимум"]:::prop
    def_maximal["озн.: Максимальний елемент"]:::def
    thm_lub_real["теорема: Теорема 2"]:::thm
    prop_inf_from_sup["твердж.: inf як sup мінорант"]:::prop
    prop_powerset_lattice["твердж.: sup і inf у 𝔓"]:::prop
    prop_envelope["твердж.: Верхня обвідна"]:::prop
    prop_divisibility_lattice["твердж.: sup і inf у — НСК і НСД"]:::prop
    def_monotone["озн.: Зростаюче відображення"]:::def
    prop_mono_anti_const["твердж.: Зростає і спадає ⇒ стала"]:::prop
    def_interval["озн.: Інтервали й перерізи"]:::def
    def_extended_line["озн.: Пополнена пряма"]:::def
    prop_extended_complete["твердж.: У ℝ̄ кожна частина має sup і inf"]:::prop
    thm_preorder_quotient["теорема: Передпорядок — порядок на фактормножині"]:::thm
  end
  subgraph al_01_01["§01.01 Вступ"]
    def_operation["озн.: Операція"]:::def
    def_operation_properties["озн.: Властивості операції"]:::def
    prop_composition_monoid["твердж.: Композиція відображень множини в себе"]:::prop
    prop_cross_product["твердж.: Векторний добуток не асоціативний"]:::prop
    def_isomorphism["озн.: Ізоморфізм"]:::def
    prop_exp_isomorphism["твердж.: Показникова функція — ізоморфізм"]:::prop
    prop_translations_isomorphism["твердж.: Вектори — це паралельні перенесення"]:::prop
    thm_isomorphism_equivalence["теорема: Ізоморфність — відношення еквівалентності"]:::thm
    thm_transfer["теорема: Принцип перенесення"]:::thm
  end
  ax_power_set --> thm_powerset_card
  def_set --> thm_powerset_card
  ax_separation --> def_complement
  def_complement --> thm_complement_props
  ax_extensionality --> thm_complement_props
  ax_separation --> def_union_intersection
  def_union_intersection --> thm_de_morgan
  def_complement --> thm_de_morgan
  thm_complement_props --> thm_de_morgan
  ax_extensionality --> thm_de_morgan
  def_cartesian_product --> def_map
  def_map --> def_injective
  def_map --> def_image_preimage
  ax_separation --> def_image_preimage
  def_set --> def_image_preimage
  def_image_preimage --> thm_image_ops
  def_union_intersection --> thm_image_ops
  ax_extensionality --> thm_image_ops
  thm_image_ops --> thm_image_cap_injective
  def_injective --> thm_image_cap_injective
  def_image_preimage --> thm_preimage_ops
  def_union_intersection --> thm_preimage_ops
  def_complement --> thm_preimage_ops
  ax_extensionality --> thm_preimage_ops
  def_image_preimage --> thm_image_preimage_exact
  def_injective --> thm_image_preimage_exact
  def_map --> def_function_set
  def_composition --> thm_composition_props
  def_image_preimage --> thm_composition_props
  def_injective --> thm_composition_props
  def_map --> ax_choice
  def_cartesian_product --> ax_choice
  thm_composition_props --> thm_one_sided_inverses
  def_injective --> thm_one_sided_inverses
  ax_choice --> thm_one_sided_inverses
  def_composition --> def_change_of_variables
  def_cartesian_product --> def_relation
  def_set --> def_relation
  def_relation --> def_equivalence
  def_equivalence --> def_equivalence_class
  ax_separation --> def_equivalence_class
  def_equivalence_class --> thm_classes_disjoint
  def_equivalence --> thm_classes_disjoint
  ax_extensionality --> thm_classes_disjoint
  def_union_intersection --> def_partition
  thm_classes_disjoint --> thm_partition_equivalence
  def_partition --> thm_partition_equivalence
  thm_composition_props --> thm_partition_equivalence
  def_equivalence --> prop_kernel
  def_image_preimage --> prop_kernel
  def_injective --> prop_kernel
  def_equivalence_class --> def_quotient_set
  ax_power_set --> def_quotient_set
  def_map --> def_quotient_set
  def_quotient_set --> thm_quotient_universal
  thm_classes_disjoint --> thm_quotient_universal
  def_composition --> thm_quotient_universal
  thm_one_sided_inverses --> thm_quotient_universal
  prop_kernel --> thm_canonical_factorization
  thm_quotient_universal --> thm_canonical_factorization
  def_restriction --> thm_canonical_factorization
  def_injective --> thm_canonical_factorization
  def_equivalence --> prop_coset_equivalence
  prop_coset_equivalence --> def_normal_subgroup
  prop_coset_equivalence --> thm_quotient_group
  def_normal_subgroup --> thm_quotient_group
  thm_quotient_universal --> thm_quotient_group
  thm_quotient_group --> def_quotient_space
  thm_quotient_universal --> def_quotient_space
  def_quotient_space --> thm_complement_model
  def_restriction --> thm_complement_model
  def_injective --> thm_complement_model
  ax_choice --> thm_complement_exists
  thm_complement_model --> thm_complement_exists
  def_relation --> def_order
  def_order --> def_total_order
  def_order --> def_bounds
  def_bounds --> def_maximum
  def_maximum --> prop_max_unique
  def_order --> prop_max_unique
  def_bounds --> def_supremum
  def_maximum --> def_supremum
  prop_max_unique --> prop_sup_max
  def_supremum --> prop_sup_max
  def_maximum --> prop_sup_max
  def_order --> def_maximal
  def_supremum --> thm_lub_real
  def_total_order --> thm_lub_real
  thm_lub_real --> prop_inf_from_sup
  def_supremum --> prop_inf_from_sup
  def_union_intersection --> prop_powerset_lattice
  def_supremum --> prop_powerset_lattice
  thm_de_morgan --> prop_powerset_lattice
  thm_lub_real --> prop_envelope
  def_supremum --> prop_envelope
  def_supremum --> prop_divisibility_lattice
  def_order --> def_monotone
  def_map --> def_monotone
  def_monotone --> prop_mono_anti_const
  def_total_order --> prop_mono_anti_const
  def_order --> prop_mono_anti_const
  def_order --> def_interval
  def_total_order --> def_extended_line
  def_extended_line --> prop_extended_complete
  thm_lub_real --> prop_extended_complete
  def_equivalence --> thm_preorder_quotient
  def_quotient_set --> thm_preorder_quotient
  def_order --> thm_preorder_quotient
  thm_quotient_universal --> thm_preorder_quotient
  thm_classes_disjoint --> thm_preorder_quotient
  def_map --> def_operation
  def_cartesian_product --> def_operation
  def_operation --> def_operation_properties
  def_composition --> prop_composition_monoid
  thm_composition_props --> prop_composition_monoid
  def_operation_properties --> prop_composition_monoid
  def_operation_properties --> prop_cross_product
  def_operation --> def_isomorphism
  def_injective --> def_isomorphism
  def_isomorphism --> prop_exp_isomorphism
  def_isomorphism --> prop_translations_isomorphism
  prop_composition_monoid --> prop_translations_isomorphism
  def_isomorphism --> thm_isomorphism_equivalence
  thm_composition_props --> thm_isomorphism_equivalence
  def_equivalence --> thm_isomorphism_equivalence
  def_isomorphism --> thm_transfer
  def_operation_properties --> thm_transfer
  thm_isomorphism_equivalence --> thm_transfer
  classDef axiom fill:#f3ead7,stroke:#b08a2e
  classDef def fill:#e6eef6,stroke:#2f5d8a
  classDef thm fill:#ececec,stroke:#2b2b2b,stroke-width:2px
  classDef lemma fill:#ececec,stroke:#2b2b2b
  classDef prop fill:#ececec,stroke:#2b2b2b
  classDef cor fill:#f4f4f4,stroke:#2b2b2b
```

## [[01.01 Sets. Elementary operations\|§01.01 Множини. Елементарні операції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | озн. | — | [[01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] |
| [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | аксіома | — | [[01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] |
| [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | аксіома | — | [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] |
| [[01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]] | аксіома | — | [[01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] |
| [[01.01 Sets. Elementary operations#^thm-powerset-card\|Кількість частин]] | теорема | [[01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | — |
| [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]] | озн. | [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] |
| [[01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]] | теорема | [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] |
| [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | озн. | [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]] |
| [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | теорема | [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]] |
| [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | озн. | — | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]], [[01.01 Introduction#^def-operation\|Операція]] |

## [[01.02 Maps. Functions\|§01.02 Відображення. Функції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | озн. | [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[01.01 Introduction#^def-operation\|Операція]] |
| [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]], [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]], [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]] |
| [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] |
| [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] |
| [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] | теорема | [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | — |
| [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | — |
| [[01.02 Maps. Functions#^def-composition\|Композиція]] | озн. | — | [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] |
| [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | теорема | [[01.02 Maps. Functions#^def-composition\|Композиція]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] |
| [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | аксіома | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] |
| [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | теорема | [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] |
| [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | озн. | — | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
| [[01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]] | озн. | [[01.02 Maps. Functions#^def-composition\|Композиція]] | — |

## [[01.03 Equivalence relations. Quotient set\|§01.03 Відношення еквівалентності. Фактормножина]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | озн. | [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.04 Order relations#^def-order\|Відношення порядку]] |
| [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]], [[01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] |
| [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] |
| [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]] | озн. | [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] |
| [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] | теорема | [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | — |
| [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] | твердж. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] |
| [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.02 Maps. Functions#^def-composition\|Композиція]], [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] | теорема | [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | твердж. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]] | озн. | [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] | теорема | [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] |
| [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] | озн. | [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
| [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] |
| [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] | теорема | [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | — |

## [[01.04 Order relations\|§01.04 Відношення порядку]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.04 Order relations#^def-order\|Відношення порядку]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[01.04 Order relations#^def-total-order\|Повний порядок]], [[01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]], [[01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[01.04 Order relations#^def-maximal\|Максимальний елемент]], [[01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]], [[01.04 Order relations#^def-interval\|Інтервали й перерізи]], [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] |
| [[01.04 Order relations#^def-total-order\|Повний порядок]] | озн. | [[01.04 Order relations#^def-order\|Відношення порядку]] | [[01.04 Order relations#^thm-lub-real\|Теорема 2]], [[01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]], [[01.04 Order relations#^def-extended-line\|Пополнена пряма]] |
| [[01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]] | озн. | [[01.04 Order relations#^def-order\|Відношення порядку]] | [[01.04 Order relations#^def-maximum\|Максимум, мінімум]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]] |
| [[01.04 Order relations#^def-maximum\|Максимум, мінімум]] | озн. | [[01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]] | [[01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]], [[01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] |
| [[01.04 Order relations#^prop-max-unique\|Максимум єдиний]] | твердж. | [[01.04 Order relations#^def-maximum\|Максимум, мінімум]], [[01.04 Order relations#^def-order\|Відношення порядку]] | [[01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] |
| [[01.04 Order relations#^def-supremum\|Точна верхня грань]] | озн. | [[01.04 Order relations#^def-bounds\|Мажоранта, мажорована частина]], [[01.04 Order relations#^def-maximum\|Максимум, мінімум]] | [[01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]], [[01.04 Order relations#^thm-lub-real\|Теорема 2]], [[01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]], [[01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]] |
| [[01.04 Order relations#^prop-sup-max\|sup єдиний; sup ∈ A ⟺ це максимум]] | твердж. | [[01.04 Order relations#^prop-max-unique\|Максимум єдиний]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]], [[01.04 Order relations#^def-maximum\|Максимум, мінімум]] | — |
| [[01.04 Order relations#^def-maximal\|Максимальний елемент]] | озн. | [[01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[01.04 Order relations#^thm-lub-real\|Теорема 2]] | теорема | [[01.04 Order relations#^def-supremum\|Точна верхня грань]], [[01.04 Order relations#^def-total-order\|Повний порядок]] | [[01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]], [[01.04 Order relations#^prop-envelope\|Верхня обвідна]], [[01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] |
| [[01.04 Order relations#^prop-inf-from-sup\|inf як sup мінорант]] | твердж. | [[01.04 Order relations#^thm-lub-real\|Теорема 2]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[01.04 Order relations#^prop-powerset-lattice\|sup і inf у 𝔓]] | твердж. | [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]], [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | — |
| [[01.04 Order relations#^prop-envelope\|Верхня обвідна]] | твердж. | [[01.04 Order relations#^thm-lub-real\|Теорема 2]], [[01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[01.04 Order relations#^prop-divisibility-lattice\|sup і inf у — НСК і НСД]] | твердж. | [[01.04 Order relations#^def-supremum\|Точна верхня грань]] | — |
| [[01.04 Order relations#^def-monotone\|Зростаюче відображення]] | озн. | [[01.04 Order relations#^def-order\|Відношення порядку]], [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]] |
| [[01.04 Order relations#^prop-mono-anti-const\|Зростає і спадає ⇒ стала]] | твердж. | [[01.04 Order relations#^def-monotone\|Зростаюче відображення]], [[01.04 Order relations#^def-total-order\|Повний порядок]], [[01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[01.04 Order relations#^def-interval\|Інтервали й перерізи]] | озн. | [[01.04 Order relations#^def-order\|Відношення порядку]] | — |
| [[01.04 Order relations#^def-extended-line\|Пополнена пряма]] | озн. | [[01.04 Order relations#^def-total-order\|Повний порядок]] | [[01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] |
| [[01.04 Order relations#^prop-extended-complete\|У ℝ̄ кожна частина має sup і inf]] | твердж. | [[01.04 Order relations#^def-extended-line\|Пополнена пряма]], [[01.04 Order relations#^thm-lub-real\|Теорема 2]] | — |
| [[01.04 Order relations#^thm-preorder-quotient\|Передпорядок — порядок на фактормножині]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[01.04 Order relations#^def-order\|Відношення порядку]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | — |

## [[01.01 Introduction\|§01.01 Вступ]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.01 Introduction#^def-operation\|Операція]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[01.01 Introduction#^def-operation-properties\|Властивості операції]], [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]] |
| [[01.01 Introduction#^def-operation-properties\|Властивості операції]] | озн. | [[01.01 Introduction#^def-operation\|Операція]] | [[01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]], [[01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]], [[01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | твердж. | [[01.02 Maps. Functions#^def-composition\|Композиція]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.01 Introduction#^def-operation-properties\|Властивості операції]] | [[01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]] |
| [[01.01 Introduction#^prop-cross-product\|Векторний добуток не асоціативний]] | твердж. | [[01.01 Introduction#^def-operation-properties\|Властивості операції]] | — |
| [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | озн. | [[01.01 Introduction#^def-operation\|Операція]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]], [[01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]], [[01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]], [[01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[01.01 Introduction#^prop-exp-isomorphism\|Показникова функція — ізоморфізм]] | твердж. | [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]] | — |
| [[01.01 Introduction#^prop-translations-isomorphism\|Вектори — це паралельні перенесення]] | твердж. | [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[01.01 Introduction#^prop-composition-monoid\|Композиція відображень множини в себе]] | — |
| [[01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | теорема | [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[01.01 Introduction#^thm-transfer\|Принцип перенесення]] |
| [[01.01 Introduction#^thm-transfer\|Принцип перенесення]] | теорема | [[01.01 Introduction#^def-isomorphism\|Ізоморфізм]], [[01.01 Introduction#^def-operation-properties\|Властивості операції]], [[01.01 Introduction#^thm-isomorphism-equivalence\|Ізоморфність — відношення еквівалентності]] | — |
