"""Де міститься особливість: вибух розв'язку, критична точка зі степеневого ряду, частоти шаблонів, заряд спінового поля."""

from __future__ import annotations

import numpy as np

# Рівняння y′ = y² + t: рухомий полюс


def riccati(start: complex, count: int = 90) -> np.ndarray:
    """Коефіцієнти Тейлора розв'язку $y'=y^2+t$, $y(0)=$ `start`."""
    c = [complex(start)]
    for k in range(count - 1):
        c.append((sum(c[j] * c[k - j] for j in range(k + 1)) + (k == 1)) / (k + 1))
    return np.array(c)


def explosion(start: complex, count: int = 90) -> complex:
    """Час вибуху — найближчий полюс: границя відношення сусідніх коефіцієнтів."""
    c = riccati(start, count)
    return complex(c[-2] / c[-1])


def radius(c: np.ndarray) -> float:
    """Радіус збіжності за коренем зі старших коефіцієнтів (простий полюс)."""
    return float(abs(c[-2] / c[-1]))


def shifted(poles, center: complex, count: int = 60) -> np.ndarray:
    """Коефіцієнти $\\sum\\frac1{a-z}$ за степенями $z-$ `center`."""
    k = np.arange(count)
    return sum((a - center) ** -(k + 1.0) for a in poles)


# Намагніченість двовимірної ґратки


def power(c: np.ndarray, exponent: float) -> np.ndarray:
    """Коефіцієнти степеня ряду з одиничним вільним членом."""
    out = [1.0]
    for k in range(1, len(c)):
        out.append(sum((exponent * j - (k - j)) * c[j] * out[k - j] for j in range(1, k + 1)) / k)
    return np.array(out)


def magnetization(x: float | None, count: int) -> np.ndarray:
    """Ряд намагніченості Онсаґера — Янґа за $t=e^{-4K_2}$ при сталому $x=e^{-2K_1}$; без $x$ — ґратка з однаковими зв'язками."""
    k = np.arange(count, dtype=float)
    if x is None:
        inner = np.concatenate([[0, 0], (k + 1) * (k + 2) * (k + 3) / 6])[:count] * -16  # t²/(1−t)⁴
    else:
        inner = np.concatenate([[0], k + 1])[:count] * -16 * x**2 / (1 - x**2) ** 2  # t/(1−t)²
    inner[0] = 1
    return power(inner, 1 / 8)


def ratios(c: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Відношення сусідніх коефіцієнтів і оцінки $1/t_c$ з прямої через дві сусідні точки на графіку проти $1/k$."""
    k = np.arange(1, len(c))
    with np.errstate(divide="ignore", invalid="ignore"):
        r = c[1:] / c[:-1]
    return r, k[1:] * r[1:] - k[:-1] * r[:-1]


# Частоти шаблону у випадковому рядку


def automaton(pattern: str, letters: dict[str, float]) -> tuple[np.ndarray, np.ndarray]:
    """Матриці переходів: звичайні й ті, що завершують входження (з перекриттями)."""
    m = len(pattern)
    plain, hits = np.zeros((m, m)), np.zeros((m, m))
    for s in range(m):
        for letter, p in letters.items():
            text = pattern[:s] + letter
            full = text == pattern
            k = next(j for j in range(min(m - 1, len(text)), -1, -1) if text.endswith(pattern[:j]))
            (hits if full else plain)[s, k] += p
    return plain, hits


def growth(pattern: str, letters, u: complex) -> complex:
    """Найбільше власне число $\\lambda(u)$; полюс твірної функції — $1/\\lambda(u)$."""
    plain, hits = automaton(pattern, letters)
    values = np.linalg.eigvals(plain + u * hits)
    return complex(values[np.abs(values).argmax()])


def moments(pattern: str, letters, h: float = 1e-3) -> tuple[float, float]:
    """Середнє й дисперсія кількості входжень на один символ — перша й друга похідні $\\ln\\lambda(e^s)$ у нулі."""
    up, mid, down = (np.log(growth(pattern, letters, np.exp(s)).real) for s in (h, 0, -h))
    return float((up - down) / (2 * h)), float((up - 2 * mid + down) / h**2)


def distribution(pattern: str, letters, length: int) -> np.ndarray:
    """Точний розподіл кількості входжень у рядку заданої довжини."""
    plain, hits = automaton(pattern, letters)
    state = np.zeros((length + 1, len(pattern)))
    state[0, 0] = 1
    for _ in range(length):
        step = state @ plain
        step[1:] += state[:-1] @ hits
        state = step
    return state.sum(axis=1)


# Спінове поле з пари многочленів


def spins(first, second) -> np.ndarray:
    """Одиничний вектор за парою $(f_1,f_2)$: $f_2=0$ — південь, $f_1=0$ — північ."""
    size = np.abs(first) ** 2 + np.abs(second) ** 2
    cross = 2 * first * np.conj(second) / size
    return np.stack(
        [cross.real, cross.imag, (np.abs(second) ** 2 - np.abs(first) ** 2) / size], axis=-1
    )


def charge(field: np.ndarray) -> float:
    """Площа, яку поле накриває на сфері, поділена на $4\\pi$: сума орієнтованих сферичних трикутників сітки."""
    a, b, c, d = field[:-1, :-1], field[:-1, 1:], field[1:, 1:], field[1:, :-1]
    total = 0.0
    for x, y, z in ((a, b, c), (a, c, d)):
        dot = lambda p, q: (p * q).sum(axis=-1)  # noqa: E731
        volume = dot(x, np.cross(y, z))
        total += np.sum(2 * np.arctan2(volume, 1 + dot(x, y) + dot(y, z) + dot(z, x)))
    return float(total / (4 * np.pi))
