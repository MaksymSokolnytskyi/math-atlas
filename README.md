# Math

**Читати онлайн: [maksymsokolnytskyi.github.io/math-atlas](https://maksymsokolnytskyi.github.io/math-atlas/)**

Книги з різних галузей математики, прочитані розділ за розділом разом із Claude.
Нотатки в Obsidian, рисунки й анімації з коду, теореми як тести.

**Трек «Аналіз»** іде за хребтом Л. Шварца «Анализ» (т. 1–2, 1972): 7 глав, 63 вузли.
Паралельне читання: Зорич, Рудін, Брезіс.
**Трек «Алгебра»** — за Вінбергом: 74 вузли.
**Трек «Диференціальні рівняння»** — за Арнольдом: 36 вузлів.
**Трек «Комплексний аналіз»** — за Шабатом, частина 1: 14 вузлів.

> Тексту книг у репозиторії немає й не буде. Тут лише власні нотатки, код, рисунки,
> переписані змісти (`library/**/toc-*.yaml`) і каталог.

## Структура

```
library/catalog.yaml     книги: трек, роль, файл, зсув сторінок   (PDF — лише локально)
library/<track>/<book>/  PDF + переписаний зміст toc-*.yaml
course/<track>.yaml      хребет курсу: вузол = один §, посилання на сторінки
vault/                   Obsidian: відкривати цю папку як vault
  <track>/<NN-глава>/<NN.MM-§>/   нотатка розділу
  concepts/              одна нотатка на поняття/теорему — спільна для всіх книг
  assets/                рисунки (збирає `mathkit build`, руками не правити)
  _progress.md …         похідні сторінки (генерує `mathkit gen`)
site/                    сайт атласу: `sh site/build.sh`, публікується сам після пушу в main
src/mathkit/             core (математика) · viz (стиль) · figures (реєстр рисунків) · cli
tests/                   перевірки коду + tests/theorems — теореми як тести
```

## Команди

```powershell
uv sync                          # середовище (Python 3.12, lock-файл)
uv run mathkit books             # бібліотека
uv run mathkit section an.02.12  # що читати у вузлі: сторінки, пункти змісту
uv run mathkit new an.02.12      # створити нотатку вузла з шаблону
uv run mathkit build             # зібрати змінені рисунки → vault/assets
uv run mathkit gen               # оновити _progress / _figures / _glossary
uv run mathkit check             # цілісність: книги, хребти, рисунки, нотатки, git
uv run pytest                    # тести
uv sync --group anim             # + Manim для анімацій (потрібен LaTeX)
```

## Obsidian

Відкрити `vault/` як окремий vault. Тема — *Olivier's Theme* (Settings → Appearance → Themes,
у git не комітиться), сніпети `journal` і `mathkit` вмикаються там само.
