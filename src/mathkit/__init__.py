"""mathkit — інструменти для читання книг з математики разом із Claude.

Шари (залежності лише згори вниз):
    cli        — команди `mathkit …`
    gen, check — похідні сторінки vault і перевірки цілісності
    figures    — реєстр рисунків; кожен рисунок = core + viz
    viz        — єдиний візуальний стиль (matplotlib, Manim)
    core       — багаторазова математика, без жодного знання про книги
    course, catalog, toc, pages — модель бібліотеки й курсу
"""

import warnings

__version__ = "0.1.0"

# pydub (залежність Manim) має невалідні escape-послідовності — це шум, а не наша проблема.
warnings.filterwarnings("ignore", r"invalid escape sequence", SyntaxWarning)
