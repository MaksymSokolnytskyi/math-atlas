"""Теорема Рімана (Шабат, ч. 1, §11): відображення області на круг — ітерацією Кебе (крок доведення), через функцію
Гріна і пакуванням кіл; прикладне — хвильовий опір лінії, задньокермовий велосипед, суміщення карт."""

from __future__ import annotations

import math

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import spsolve

# ── автоморфізми круга ──────────────────────────────────────────────────────────────────────


def slide(z, a: complex):
    """(z − a)/(1 − āz): автоморфізм круга, a ↦ 0."""
    return (z - a) / (1 - np.conj(a) * z)


def disc_distance(z, w):
    """Псевдогіперболічна відстань |z − w|/|1 − w̄z|."""
    return np.abs(slide(z, w))


# ── ітерація Кебе ───────────────────────────────────────────────────────────────────────────


def polygon_rays(corners, centre: complex, rays: int = 360, steps: int = 200) -> np.ndarray:
    """Точки зіркової відносно centre області: rays × steps, останній стовпець — межа."""
    c = np.asarray(corners, dtype=complex) - centre
    turn = np.exp(2j * np.pi * (np.arange(rays) + 0.5) / rays)
    reach = np.full(rays, np.inf)
    for p, q in zip(c, np.roll(c, -1), strict=True):
        u, v = p / turn, q / turn
        hit = (u.imag > 0) != (v.imag > 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            x = u.real - u.imag * (v.real - u.real) / (v.imag - u.imag)
        reach = np.where(hit & (x > 0), np.minimum(reach, x), reach)
    return (turn * reach)[:, None] * np.linspace(0, 1, steps)


def koebe_step(w: np.ndarray) -> tuple[np.ndarray, float]:
    """Крок доведення: b — найближча до нуля точка межі; корінь із slide(w, b), знову центрований.
    Перший стовпець w — центр (нуль). Повертає нові точки й множник (1 + |b|)/(2√|b|) похідної в центрі."""
    edge = w[:, -1]
    b = edge[np.abs(edge).argmin()]
    m = slide(w, b)
    root = np.sqrt(np.abs(m)) * np.exp(0.5j * np.unwrap(np.angle(m), axis=1))
    r0 = root[0, 0]
    beta = abs(b)
    # похідна кроку в нулі — додатне число, помножене на 1/r0; повертаємо, щоб вона стала додатною
    return slide(root, r0) * r0 / abs(r0), (1 + beta) / (2 * math.sqrt(beta))


# ── через функцію Гріна ─────────────────────────────────────────────────────────────────────


class DiscMap:
    """Конформне відображення області на круг, f(centre) = 0, f'(centre) > 0: f = (z − c)·exp(−h), де
    Re h = ln|z − c| на межі. h шукаємо найменшими квадратами: многочлен і, біля вхідних кутів, полюси."""

    def __init__(self, edge, centre: complex, degree: int = 40, poles=()):
        self.centre = complex(centre)
        self.poles = np.asarray(poles, dtype=complex)
        self.size = np.abs(np.asarray(edge) - centre).max()
        self.degree = degree
        a = self._basis(np.asarray(edge))
        real = np.hstack([a.real, -a.imag])
        rhs = np.log(np.abs(np.asarray(edge) - centre))
        c, *_ = np.linalg.lstsq(real, rhs, rcond=1e-13)
        n = a.shape[1]
        self.c = c[:n] + 1j * c[n:]
        self.shift = 1j * self._value(np.array([self.centre]))[0].imag
        self.error = float(np.abs(real @ c - rhs).max())

    def _basis(self, z):
        t = (z - self.centre) / self.size
        cols = [t**k for k in range(self.degree + 1)]
        cols += [
            np.abs(p - self.poles).min(initial=1, where=self.poles != p) / (z - p)
            for p in self.poles
        ]
        return np.stack(cols, -1)

    def _value(self, z):
        return self._basis(z) @ self.c

    def __call__(self, z):
        z = np.asarray(z, dtype=complex)
        return (z - self.centre) * np.exp(-(self._value(z) - self.shift))

    @property
    def radius(self) -> float:
        """Конформний радіус 1/f'(centre)."""
        return float(np.exp(self._value(np.array([self.centre]))[0].real))


def polygon_edge(corners, per_side: int = 200) -> np.ndarray:
    """Точки межі, згущені до кутів."""
    c = np.asarray(corners, dtype=complex)
    t = 0.5 - 0.5 * np.cos(np.pi * (np.arange(per_side) + 0.5) / per_side)
    return np.concatenate([p + (q - p) * t for p, q in zip(c, np.roll(c, -1), strict=True)])


def corner_poles(corner: complex, outward: complex, size: float, count: int = 24) -> np.ndarray:
    """Полюси зовні області, що згущуються до вхідного кута."""
    return corner + outward / abs(outward) * size * np.exp(
        -3.5 * (math.sqrt(count) - np.sqrt(np.arange(1, count + 1)))
    )


# ── пакування кіл ───────────────────────────────────────────────────────────────────────────


class Coins:
    """Комплекс із монет шестикутної ґратки всередині області й відповідне пакування круга (Кебе — Андрєєв — Терстон)."""

    def __init__(self, inside, step: float, centre: complex, reach: float):
        n = int(reach / step) + 2
        axes = step * np.exp(1j * np.pi / 3 * np.arange(6))
        cells = [(i, j) for i in range(-2 * n, 2 * n + 1) for j in range(-2 * n, 2 * n + 1)]
        spot = {c: centre + c[0] * axes[0] + c[1] * axes[1] for c in cells}
        keep = {c for c in cells if inside(spot[c])}
        around = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
        near = lambda c: [(c[0] + i, c[1] + j) for i, j in around]  # noqa: E731
        core = {(0, 0)}
        front = [(0, 0)]
        while front:  # монети, всі шість сусідів яких теж у області, зв'язно від центра
            for d in near(front.pop()):
                if d in keep and d not in core and all(e in keep for e in near(d)):
                    core.add(d)
                    front.append(d)
        names = sorted(core) + sorted({d for c in core for d in near(c)} - core)
        self.index = {c: k for k, c in enumerate(names)}
        self.inner = len(core)
        self.spots = np.array([spot[c] for c in names])
        self.ring = np.array([[self.index[d] for d in near(c)] for c in names[: self.inner]])
        self.home = self.index[(0, 0)]
        self._solve()
        self._place()

    def _solve(self) -> None:
        r = np.full(self.inner, 0.3)
        for _ in range(60):
            angle, jac = self._angles(r)
            step = spsolve(jac, 2 * np.pi - angle)
            r = r + np.clip(step, -0.5 * r, 1.0)
            if np.abs(angle - 2 * np.pi).max() < 1e-11:
                break
        self.labels = np.append(r, np.full(len(self.spots) - self.inner, np.inf))

    def _angles(self, r):
        full = np.append(r, np.full(len(self.spots) - self.inner, 40.0))
        a, b = r[:, None], full[self.ring]
        g = -np.expm1(-2 * b) / (np.exp(a) - np.exp(-a - 2 * b))
        half = np.arcsin(np.sqrt(np.clip(g * np.roll(g, -1, 1), 0, 1)))
        slope = np.tan(half)
        both = slope + np.roll(slope, 1, 1)  # сусід бере участь у двох трикутниках
        coth = 1 / np.tanh(a + b)
        rows = np.repeat(np.arange(self.inner), 6)
        cols, vals = self.ring.ravel(), (both * (1 / np.tanh(b) - coth)).ravel()
        ok = cols < self.inner
        jac = csr_matrix((vals[ok], (rows[ok], cols[ok])), shape=(self.inner, self.inner))
        return 2 * half.sum(1), jac + diags(-(both * coth).sum(1))

    def _place(self) -> None:
        z = np.full(len(self.spots), np.nan + 0j)
        full = self.labels
        z[self.home] = 0
        aim = {
            self.home: (0, 1.0 + 0j)
        }  # для монети: номер сусіда і напрям на нього після зсуву монети в нуль
        front = [self.home]
        while front:
            v = front.pop(0)
            k0, direction = aim[v]
            b = np.minimum(full[self.ring[v]], 40.0)
            a = full[v]
            g = -np.expm1(-2 * b) / (np.exp(a) - np.exp(-a - 2 * b))
            half = np.arcsin(np.sqrt(np.clip(g * np.roll(g, -1), 0, 1)))
            for i in range(6):
                k = (k0 + i) % 6
                u = self.ring[v, k]
                if np.isnan(z[u]):
                    far = math.tanh((a + b[k]) / 2) if np.isfinite(full[u]) else 1.0
                    z[u] = slide(far * direction, -z[v])
                    if u < self.inner:
                        back = slide(z[v], z[u])
                        aim[u] = (int(np.flatnonzero(self.ring[u] == v)[0]), back / abs(back))
                        front.append(u)
                direction = direction * np.exp(2j * half[k])
        self.points = z

    def circles(self) -> tuple[np.ndarray, np.ndarray]:
        """Евклідові центри й радіуси кіл у крузі."""
        z, t = self.points, np.tanh(self.labels / 2)
        t = np.where(np.isfinite(self.labels), t, 0)
        down = 1 - np.abs(z) ** 2 * t**2
        centre, size = z * (1 - t**2) / down, t * (1 - np.abs(z) ** 2) / down
        for v in range(self.inner):
            for u in self.ring[v]:
                if u >= self.inner and size[u] == 0:  # орицикл: дотик до межі в z[u] і до кола v
                    p, c, q = z[u], centre[v], size[v]
                    along = (np.conj(p) * c).real
                    size[u] = (1 - 2 * along + abs(c) ** 2 - q * q) / (2 * (q + 1 - along))
                    centre[u] = (1 - size[u]) * p
        return centre, size


# ── велосипед ───────────────────────────────────────────────────────────────────────────────


def sensitivity_floor(pole: float, zero: float) -> float:
    """Найменше можливе sup |S| для системи з нестійким полюсом і нулем у правій півплощині."""
    return (zero + pole) / abs(zero - pole)


# ── суміщення карт ──────────────────────────────────────────────────────────────────────────


def fit_automorphism(z, w) -> tuple[complex, float]:
    """Автоморфізм круга e^{iα}(z − a)/(1 − āz), що найкраще переводить мітки z у мітки w."""
    z, w = np.asarray(z), np.asarray(w)

    def miss(p):
        a = np.tanh(abs(complex(p[0], p[1]))) * np.exp(1j * np.angle(complex(p[0], p[1])))
        d = np.exp(1j * p[2]) * slide(z, a) - w
        return np.concatenate([d.real, d.imag])

    best = min(
        (least_squares(miss, [0, 0, t]) for t in np.linspace(0, 2 * np.pi, 7)[:-1]),
        key=lambda s: s.cost,
    )
    q = complex(best.x[0], best.x[1])
    return np.tanh(abs(q)) * np.exp(1j * np.angle(q)), float(best.x[2] % (2 * np.pi))
