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
| [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | озн. | [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]], [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]] |
| [[01.01 Sets. Elementary operations#^thm-de-morgan\|Закони де Моргана]] | теорема | [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^thm-complement-props\|Дві властивості доповнення]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | — |
| [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | озн. | — | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] |

## [[01.02 Maps. Functions\|§01.02 Відображення. Функції]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | озн. | [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] |
| [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]], [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
| [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]], [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]], [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] |
| [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] |
| [[01.02 Maps. Functions#^thm-image-cap-injective\|Образ перетину: точна умова]] | теорема | [[01.02 Maps. Functions#^thm-image-ops\|Властивості образу]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.02 Maps. Functions#^thm-preimage-ops\|Прообраз зберігає все]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]], [[01.01 Sets. Elementary operations#^def-complement\|Включення і доповнення]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | — |
| [[01.02 Maps. Functions#^thm-image-preimage-exact\|Образ прообразу: точні формули]] | теорема | [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.02 Maps. Functions#^def-function-set\|Множина відображень, сім'ї]] | озн. | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | — |
| [[01.02 Maps. Functions#^def-composition\|Композиція]] | озн. | — | [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] |
| [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | теорема | [[01.02 Maps. Functions#^def-composition\|Композиція]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] |
| [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | аксіома | [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]], [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]] | [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]], [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] |
| [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | теорема | [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]], [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] |
| [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]] | озн. | — | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
| [[01.02 Maps. Functions#^def-change-of-variables\|Заміна змінних і заміна функції]] | озн. | [[01.02 Maps. Functions#^def-composition\|Композиція]] | — |

## [[01.03 Equivalence relations. Quotient set\|§01.03 Відношення еквівалентності. Фактормножина]]

| Твердження | Тип | Спирається на | Використовується в |
|---|---|---|---|
| [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | озн. | [[01.01 Sets. Elementary operations#^def-cartesian-product\|Декартів добуток]], [[01.01 Sets. Elementary operations#^def-set\|Множина, частина, множина всіх частин]] | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] |
| [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-relation\|Бінарне відношення]] | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] |
| [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.01 Sets. Elementary operations#^ax-separation\|Виділення]] | [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] |
| [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.01 Sets. Elementary operations#^ax-extensionality\|Об'ємність]] | [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] |
| [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]] | озн. | [[01.01 Sets. Elementary operations#^def-union-intersection\|Об'єднання, перетин, сім'я]] | [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] |
| [[01.03 Equivalence relations. Quotient set#^thm-partition-equivalence\|Еквівалентності ⟷ розбиття]] | теорема | [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.03 Equivalence relations. Quotient set#^def-partition\|Розбиття]], [[01.02 Maps. Functions#^thm-composition-props\|Властивості композиції]] | — |
| [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]] | твердж. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]], [[01.02 Maps. Functions#^def-image-preimage\|Образ і прообраз]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] |
| [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]] | озн. | [[01.03 Equivalence relations. Quotient set#^def-equivalence-class\|Клас еквівалентності]], [[01.01 Sets. Elementary operations#^ax-power-set\|Множина частин]], [[01.02 Maps. Functions#^def-map\|Відображення, функція, оператор]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] |
| [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-quotient-set\|Фактормножина і канонічна сюр'єкція]], [[01.03 Equivalence relations. Quotient set#^thm-classes-disjoint\|Класи або збігаються, або не перетинаються]], [[01.02 Maps. Functions#^def-composition\|Композиція]], [[01.02 Maps. Functions#^thm-one-sided-inverses\|Односторонні обернені]] | [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] |
| [[01.03 Equivalence relations. Quotient set#^thm-canonical-factorization\|Канонічний розклад відображення]] | теорема | [[01.03 Equivalence relations. Quotient set#^prop-kernel\|Ядро відображення]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]], [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | — |
| [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | твердж. | [[01.03 Equivalence relations. Quotient set#^def-equivalence\|Відношення еквівалентності]] | [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]] | озн. | [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]] | [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] |
| [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]] | теорема | [[01.03 Equivalence relations. Quotient set#^prop-coset-equivalence\|Суміжні класи — класи еквівалентності]], [[01.03 Equivalence relations. Quotient set#^def-normal-subgroup\|Інваріантна підгрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] |
| [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]] | озн. | [[01.03 Equivalence relations. Quotient set#^thm-quotient-group\|Фактогрупа]], [[01.03 Equivalence relations. Quotient set#^thm-quotient-universal\|Універсальна властивість фактормножини]] | [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] |
| [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | теорема | [[01.03 Equivalence relations. Quotient set#^def-quotient-space\|Фактопростір]], [[01.02 Maps. Functions#^def-restriction\|Звуження й продовження]], [[01.02 Maps. Functions#^def-injective\|Ін'єкція, сюр'єкція, бієкція]] | [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] |
| [[01.03 Equivalence relations. Quotient set#^thm-complement-exists\|Існування доповнення]] | теорема | [[01.02 Maps. Functions#^ax-choice\|Аксіома вибору]], [[01.03 Equivalence relations. Quotient set#^thm-complement-model\|Доповнення — модель фактопростору]] | — |
