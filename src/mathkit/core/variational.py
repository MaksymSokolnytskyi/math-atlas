"""Рівняння у варіаціях: похідна розв'язку за початковою точкою; показники Ляпунова, вісімка трьох тіл,
чутливість черги до потужності, межі перемішування в течії."""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import solve_ivp


def with_variations(v, dv, x0, t: np.ndarray, tol: float = 1e-10) -> tuple[np.ndarray, np.ndarray]:
    """Система (3): ẋ = v(t, x), ż = v_*(t, x)z, z(t₀) = E. Повертає x(t) і g_*(t) у вузлах."""
    x0 = np.asarray(x0, float)
    n = len(x0)

    def rate(s, y):
        x, z = y[:n], y[n:].reshape(n, n)
        return np.concatenate(
            [np.asarray(v(s, x), float), (np.asarray(dv(s, x), float) @ z).ravel()]
        )

    s = solve_ivp(
        rate,
        (t[0], t[-1]),
        np.concatenate([x0, np.eye(n).ravel()]),
        t_eval=t,
        rtol=tol,
        atol=tol,
        method="DOP853",
    )
    return s.y[:n].T, s.y[n:].T.reshape(-1, n, n)


# ── Лоренц ───────────────────────────────────────────────────────────────────────────────


def lorenz(t, x, s=10.0, r=28.0, b=8 / 3):
    return np.array([s * (x[1] - x[0]), x[0] * (r - x[2]) - x[1], x[0] * x[1] - b * x[2]])


def lorenz_slope(t, x, s=10.0, r=28.0, b=8 / 3):
    return np.array([[-s, s, 0], [r - x[2], -1, -x[0]], [x[1], x[0], -b]])


def exponents(v, dv, x, step: float, count: int, warm: int = 500) -> np.ndarray:
    """Показники Ляпунова: рівняння у варіаціях і QR-розклад після кожного кроку Рунге — Кутти."""
    x = np.asarray(x, float)
    q, total = np.eye(len(x)), np.zeros(len(x))

    def rate(x, z):
        return v(0, x), dv(0, x) @ z

    for k in range(warm + count):
        a1, b1 = rate(x, q)
        a2, b2 = rate(x + step / 2 * a1, q + step / 2 * b1)
        a3, b3 = rate(x + step / 2 * a2, q + step / 2 * b2)
        a4, b4 = rate(x + step * a3, q + step * b3)
        x = x + step / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        q, up = np.linalg.qr(q + step / 6 * (b1 + 2 * b2 + 2 * b3 + b4))
        if k >= warm:
            total += np.log(np.abs(np.diag(up)))
    return total / (count * step)


# ── три тіла ─────────────────────────────────────────────────────────────────────────────


def bodies(t, s):
    """Три однакові маси на площині: s = (6 координат, 6 швидкостей)."""
    p = s[:6].reshape(3, 2)
    d = p[None] - p[:, None]
    r3 = np.sum(d**2, axis=2) ** 1.5 + np.eye(3)
    return np.concatenate([s[6:], np.sum(d / r3[..., None], axis=1).ravel()])


def bodies_slope(t, s):
    p = s[:6].reshape(3, 2)
    out = np.zeros((12, 12))
    out[:6, 6:] = np.eye(6)
    for i in range(3):
        for j in range(3):
            if i != j:
                d = p[j] - p[i]
                r = math.hypot(*d)
                block = np.eye(2) / r**3 - 3 * np.outer(d, d) / r**5
                out[6 + 2 * i : 8 + 2 * i, 2 * j : 2 * j + 2] += block
                out[6 + 2 * i : 8 + 2 * i, 2 * i : 2 * i + 2] -= block
    return out


def eight_start(shape) -> np.ndarray:
    """Симетричний початок вісімки: тіла в (−x, −y), (x, y), 0; швидкості (u, w), (u, w), (−2u, −2w)."""
    x, y, u, w = shape
    return np.array([-x, -y, x, y, 0, 0, u, w, u, w, -2 * u, -2 * w])


EIGHT = np.array([0.97000436, -0.24308753, 0.466203685, 0.43236573])


def close_orbit(shape, period: float, rounds: int):
    """Метод Ньютона — Гаусса для умови x(T) = x(0) за (x, y, u, w, T); похідні — з рівняння у варіаціях."""
    frame = np.array([eight_start(row) for row in np.eye(4)]).T
    p, errors = np.append(np.asarray(shape, float), period), []
    for _ in range(rounds + 1):
        start = eight_start(p[:4])
        x, z = with_variations(bodies, bodies_slope, start, np.array([0, p[4]]), 1e-12)
        gap = x[-1] - start
        errors.append(float(np.linalg.norm(gap)))
        if len(errors) > rounds:
            break
        jac = np.column_stack([(z[-1] - np.eye(12)) @ frame, bodies(0, x[-1])])
        p = p - np.linalg.lstsq(jac, gap, rcond=1e-6)[0]
    return p, errors


# ── черга ────────────────────────────────────────────────────────────────────────────────


def arrivals(t: float) -> float:
    """Запитів за секунду впродовж доби (t — години): база й вечірній пік."""
    return 400 + 500 * math.exp(-(((t - 20) / 2.0) ** 2))


def queue(capacity: float, half: float = 20.0, n: int = 1441):
    """ẋ = a(t) − c·x/(x + half) (секунди): черга x і її похідна за c. Час — години."""
    t = np.linspace(0, 24, n)

    def rate(s, y):
        x = max(y[0], 0.0)
        return [
            3600 * (arrivals(s) - capacity * x / (x + half)),
            3600 * (-capacity * half / (x + half) ** 2 * y[1] - x / (x + half)),
        ]

    first = half * arrivals(0) / (capacity - arrivals(0))
    s = solve_ivp(
        rate,
        (0, 24),
        [first, -first * (first + half) / (capacity * half)],
        t_eval=t,
        method="LSODA",
        rtol=1e-8,
        atol=1e-8,
    )
    return t, s.y[0], s.y[1]


def peak(capacity: float) -> tuple[float, float]:
    """Найбільша черга та її похідна за потужністю (за теоремою про огинальну — значення y в момент піка)."""
    _, x, y = queue(capacity)
    k = int(np.argmax(x))
    return float(x[k]), float(y[k])


def enough(limit: float, start: float, rounds: int = 6) -> list[float]:
    """Метод Ньютона для ln(пік) = ln(limit)."""
    c = [start]
    for _ in range(rounds):
        x, y = peak(c[-1])
        c.append(c[-1] - math.log(x / limit) * x / y)
    return c


# ── течія ────────────────────────────────────────────────────────────────────────────────


def gyre(t, x, y, amp=0.1, eps=0.25, w=2 * math.pi / 10):
    """Подвійний вир: швидкість і матриця похідних у точках (x, y) ∈ [0, 2] × [0, 1]."""
    a, b = eps * math.sin(w * t), 1 - 2 * eps * math.sin(w * t)
    f, fx, fxx = a * x**2 + b * x, 2 * a * x + b, 2 * a
    sf, cf, sy, cy = np.sin(np.pi * f), np.cos(np.pi * f), np.sin(np.pi * y), np.cos(np.pi * y)
    k = np.pi * amp
    u, v = -k * sf * cy, k * cf * sy * fx
    ux, uy = -k * np.pi * cf * fx * cy, k * np.pi * sf * sy
    vx, vy = k * sy * (cf * fxx - np.pi * sf * fx**2), k * np.pi * cf * cy * fx
    return u, v, ux, uy, vx, vy


def carry(x, y, start: float, span: float, steps: int = 150):
    """Потік течії на сітці точок разом з g_*; span < 0 — назад у часі. Повертає (x, y, матриця 2×2 як 4 масиви)."""
    s = [
        np.array(x, float),
        np.array(y, float),
        np.ones_like(x, float),
        np.zeros_like(x, float),
        np.zeros_like(x, float),
        np.ones_like(x, float),
    ]

    def rate(t, s):
        u, v, ux, uy, vx, vy = gyre(t, s[0], s[1])
        return [
            u,
            v,
            ux * s[2] + uy * s[4],
            ux * s[3] + uy * s[5],
            vx * s[2] + vy * s[4],
            vx * s[3] + vy * s[5],
        ]

    h = span / steps
    for k in range(steps):
        t = start + k * h
        a = rate(t, s)
        b = rate(t + h / 2, [p + h / 2 * q for p, q in zip(s, a, strict=True)])
        c = rate(t + h / 2, [p + h / 2 * q for p, q in zip(s, b, strict=True)])
        d = rate(t + h, [p + h * q for p, q in zip(s, c, strict=True)])
        s = [
            p + h / 6 * (i + 2 * j + 2 * m + n) for p, i, j, m, n in zip(s, a, b, c, d, strict=True)
        ]
    return s


def stretching(x, y, start: float, span: float, steps: int = 150) -> np.ndarray:
    """Показник розтягу за скінченний час: ln‖g_*‖/|span|."""
    _, _, a, b, c, d = carry(x, y, start, span, steps)
    size = a * a + b * b + c * c + d * d
    det = a * d - b * c
    top = (size + np.sqrt(np.maximum(size**2 - 4 * det**2, 0))) / 2
    return np.log(top) / (2 * abs(span))
