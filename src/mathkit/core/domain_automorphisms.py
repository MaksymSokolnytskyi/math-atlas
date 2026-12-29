"""Автоморфізми: куля й полікруг, приклад Фату, зсуви й мережа Фейстеля, спуск у різних нормах."""

from __future__ import annotations

import numpy as np

# Куля


def ball_map(z: np.ndarray, a: np.ndarray) -> np.ndarray:
    """Дробово-лінійний автоморфізм кулі, що переводить $a$ в центр; точки — рядки. Для дійсних $a$ — додавання швидкостей."""
    z, a = np.asarray(z), np.asarray(a)
    size = np.vdot(a, a).real
    if size == 0:
        return z.copy()
    inner = z @ np.conj(a)
    along = np.multiply.outer(inner / size, a)
    return (along - a + np.sqrt(1 - size) * (z - along)) / (1 - inner)[..., None]


def ball_formula(z, a, lam: complex, first: float, second: float):
    """Формула (5) для $\\mathbb C^2$, із сполученим $\\lambda$ у другій координаті."""
    size, inner = np.vdot(a, a).real, z[0] * np.conj(a[0]) + z[1] * np.conj(a[1])
    p, q = inner - size, np.sqrt(1 - size) * (a[1] * z[0] - a[0] * z[1])
    scale = np.sqrt(size * (1 + abs(lam) ** 2)) * (1 - inner)
    return np.exp(1j * first) * (p + lam * q) / scale, np.exp(1j * second) * (
        np.conj(lam) * p - q
    ) / scale


def turn(a, b) -> float:
    """Кут, на який повертається корабель після трьох розгонів $0\\to a\\to b\\to0$ без обертання (плоский випадок)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    frame = np.vstack(
        [1e-6 * np.eye(2), np.zeros(2), b]
    )  # малі швидкості по осях, спокій, швидкість b
    frame = ball_map(frame, a)
    frame = ball_map(frame, frame[3])
    frame = ball_map(frame, frame[2])
    return float(np.arctan2(frame[0, 1], frame[0, 0]))


# Приклад Фату


def fatou(z1, z2, depth: int = 40):
    """Ціла функція з рівняння (2): $\\varphi(z)=4\\varphi(A^2z)-3\\varphi^2(Az)$, рахунок від малих аргументів."""
    z1, z2 = np.asarray(z1), np.asarray(z2)

    def near(k):
        x, y = z1 * (-0.5) ** k, z2 * 0.5**k
        return x + y - (y - x) ** 2

    late, early = near(depth + 1), near(depth)
    for _ in range(depth):
        late, early = early, 4 * late - 3 * early**2
    return early


def fatou_map(z1, z2):
    return fatou(z1, z2), fatou(-z1 / 2, z2 / 2)


def step(u, v):
    """Відображення (7), спряжене з лінійним: $(u,v)\\mapsto(v,\\frac{u+3v^2}4)$."""
    return v, (u + 3 * v**2) / 4


def fate(u, v, steps: int = 60) -> np.ndarray:
    """Крок, на якому точка потрапила в множину $E$, звідки вороття нема; нуль — якщо ітерації згасають."""
    u, v = np.array(u, float), np.array(v, float)
    out = np.zeros(u.shape, int)
    for k in range(1, steps + 1):
        u, v = step(u, v)
        fresh = (abs(u) >= 5 / 3) & (abs(v) >= abs(u)) & (out == 0)
        out[fresh] = k
        u, v = np.where(out > 0, 0, u), np.where(out > 0, 0, v)
    return out


# Зсуви


def scramble(x: np.ndarray, key: int) -> np.ndarray:
    """Функція раунду: перемішування множенням і зсувом (для прикладу, не для справжнього захисту)."""
    x = (np.asarray(x, np.uint64) + np.uint64(key)) * np.uint64(0x9E3779B97F4A7C15)
    x = (x ^ (x >> np.uint64(29))) * np.uint64(0xBF58476D1CE4E5B9)
    return x ^ (x >> np.uint64(32))


def feistel(x, keys, half: int, back: bool = False) -> np.ndarray:
    """Композиція зсувів $(L,R)\\mapsto(R,\\,L\\oplus F(R))$ на числах з $2\\cdot$ `half` бітів."""
    x, mask, bits = np.asarray(x, np.uint64), np.uint64(2**half - 1), np.uint64(half)
    left, right = x >> bits, x & mask
    for key in reversed(keys) if back else keys:
        if back:
            left, right = right ^ (scramble(left, key) & mask), left
        else:
            left, right = right, left ^ (scramble(right, key) & mask)
    return (left << bits) | right


def disguise(x, size: int, keys, back: bool = False) -> np.ndarray:
    """Перестановка чисел $0,\\dots,$ `size` $-1$: повторюємо шифрування, доки результат не потрапить у межі."""
    half = (int(size - 1).bit_length() + 1) // 2
    x = feistel(np.atleast_1d(x), keys, half, back)
    while (outside := x >= size).any():
        x[outside] = feistel(x[outside], keys, half, back)
    return x


# Спуск


def descend(gradient, start, steps: int, rate: float, method: str) -> np.ndarray:
    """Траєкторія звичайного спуску (`plain`) або Adam (`adam`)."""
    x = np.array(start, float)
    m, v, path = np.zeros_like(x), np.zeros_like(x), [x.copy()]
    for k in range(1, steps + 1):
        g = gradient(x)
        if method == "plain":
            x = x - rate * g
        else:
            m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g**2
            x = x - rate * (m / (1 - 0.9**k)) / (np.sqrt(v / (1 - 0.999**k)) + 1e-12)
        path.append(x.copy())
    return np.array(path)


def rotated_descent(
    matrix, start, angle: float, steps: int, rate: float, method: str
) -> np.ndarray:
    """Спуск для $\\frac12x^TMx$ у повернутих координатах; траєкторію повернуто назад."""
    c, s = np.cos(angle), np.sin(angle)
    q = np.array([[c, -s], [s, c]])
    path = descend(lambda y: q @ matrix @ q.T @ y, q @ start, steps, rate, method)
    return path @ q
