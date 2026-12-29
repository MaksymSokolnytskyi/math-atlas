"""Рівняння $\\bar\\partial g=f$ у просторах із вагою $e^{-\\varphi}$ і дивізори: рівні Ландау, ґратка вихорів,
сигнал за нулями спектрограми, течія навколо островів."""

from __future__ import annotations

import numpy as np

TURN = 2 * np.pi


def winding(values: np.ndarray) -> int:
    """Скільки разів замкнений ряд ненульових комплексних чисел обходить нуль."""
    return int(np.rint(np.angle(np.roll(values, -1) / values).sum() / TURN))


# Рівні Ландау: спектр T T* для φ, що залежить лише від r


def levels(
    field, m: int, radius: float = 9.0, nodes: int = 900, count: int = 3
) -> tuple[np.ndarray, np.ndarray]:
    """Найменші власні значення $TT^*$ на $h=u(r)e^{im\\theta}$, $m\\ge0$, і середні радіуси станів.

    `field` — це $\\varphi_{z\\bar z}$, у фізиці магнітне поле. Форма (12):
    $\\|T^*h\\|^2=\\int\\varphi_{z\\bar z}|h|^2e^{-\\varphi}+\\int|\\partial_{\\bar z}h|^2e^{-\\varphi}$.
    """
    from scipy.linalg import eigh_tridiagonal

    h = radius / nodes
    r = h * (np.arange(nodes) + 0.5)
    edge = h * np.arange(1, nodes + 1)  # на останньому краї стан обривається нулем
    tilt = h * np.cumsum(field(r) * r * h) / edge  # φ'h/4
    low = 0.5 * (-m / edge / 2 - 1 / h) * np.sqrt(edge / r) * np.exp(-tilt)
    high = 0.5 * (-m / edge[:-1] / 2 + 1 / h) * np.sqrt(edge[:-1] / r[1:]) * np.exp(tilt[:-1])
    diagonal = field(r) + low**2
    diagonal[1:] += high**2
    values, vectors = eigh_tridiagonal(
        diagonal, low[:-1] * high, select="i", select_range=(0, count - 1)
    )
    return values, (vectors**2 * r[:, None]).sum(axis=0)


# Ґратка вихорів: функція з одним нулем на комірку


def density(s: np.ndarray, t: np.ndarray, tau: complex, terms: int = 10) -> np.ndarray:
    """$|\\theta(z,\\tau)|^2e^{-2\\pi y^2/\\operatorname{Im}\\tau}$, $z=s+t\\tau$: двоперіодична, один нуль у центрі комірки."""
    n = np.arange(-terms, terms + 1)
    z = np.asarray(s) + np.asarray(t) * tau
    series = np.exp(1j * np.pi * tau * n**2 + 2j * np.pi * n * z[..., None]).sum(axis=-1)
    return np.abs(series) ** 2 * np.exp(-TURN * z.imag**2 / tau.imag)


def crowding(tau, terms: int = 8) -> np.ndarray:
    """Стала Абрикосова $\\langle|\\psi|^4\\rangle/\\langle|\\psi|^2\\rangle^2$ — сума гауссіан за ґраткою."""
    tau = np.asarray(tau, complex)[..., None, None]
    n = np.arange(-terms, terms + 1)
    return np.exp(-np.pi * np.abs(n[:, None] + n * tau) ** 2 / tau.imag).sum(axis=(-1, -2))


# Сигнал і нулі його спектрограми


def hermite(count: int, t: np.ndarray) -> np.ndarray:
    """Ортонормовані функції Ерміта для ваги $e^{-\\pi t^2}$: перші `count` рядків."""
    h = np.zeros((count + 1, len(t)))
    h[0] = 2**0.25 * np.exp(-np.pi * t**2)
    h[1] = 2 * np.sqrt(np.pi) * t * h[0]
    for n in range(1, count):
        h[n + 1] = (2 * np.sqrt(np.pi) * t * h[n] - np.sqrt(n) * h[n - 1]) / np.sqrt(n + 1)
    return h[:count]


def bargmann(c: np.ndarray, z: np.ndarray) -> np.ndarray:
    """$e^{-\\pi|z|^2/2}\\sum c_n\\sqrt{\\pi^n/n!}\\,z^n$ — перетворення Габора сигналу $\\sum c_nh_n$."""
    z = np.asarray(z, complex)
    term, total = np.exp(-np.pi * np.abs(z) ** 2 / 2).astype(complex), np.zeros_like(z)
    for n, value in enumerate(c):
        total = total + value * term
        term = term * z * np.sqrt(np.pi / (n + 1))
    return total


def zeros(c: np.ndarray) -> np.ndarray:
    """Нулі функції `bargmann(c, ·)`: власні числа множення на $z$ за модулем многочлена."""
    n = len(c) - 1
    shift = np.sqrt(np.arange(1, n + 1) / np.pi)
    m = np.diag(shift[:-1], -1).astype(complex)
    m[:, -1] -= shift[-1] * np.asarray(c[:-1]) / c[-1]
    return np.linalg.eigvals(m)


def from_zeros(points: np.ndarray) -> np.ndarray:
    """Коефіцієнти сигналу за нулями: множимо на $z-z_k$ по одному, тримаючи норму одиничною."""
    c = np.ones(1, complex)
    for z in sorted(points, key=abs):
        longer = np.append(-z * c, 0)
        longer[1:] += np.sqrt(np.arange(1, len(c) + 1) / np.pi) * c
        c = longer / np.linalg.norm(longer)
    return c


# Течія навколо островів


def flow(centres, radii, circulations, stream: float = 1.0, order: int = 8) -> np.ndarray:
    """Коефіцієнти течії, що обтікає круглі острови; рядок — острів, стовпець — степінь $(z-a)^{-k-1}$."""
    centres, radii = np.asarray(centres, complex), np.asarray(radii, float)
    angle = TURN * np.arange(6 * order) / (6 * order)
    normal = np.exp(1j * angle)
    shore = (centres[:, None] + radii[:, None] * normal).ravel()
    normal = np.tile(normal, len(centres))
    fixed = stream + sum(
        g / (TURN * 1j * (shore - a)) for g, a in zip(circulations, centres, strict=True)
    )
    columns = [
        f * (r / (shore - a)) ** (k + 1) * normal
        for a, r in zip(centres, radii, strict=True)
        for k in range(1, order)
        for f in (1, 1j)
    ]
    x = np.linalg.lstsq(np.real(columns).T, -np.real(fixed * normal), rcond=None)[0].reshape(
        len(centres), order - 1, 2
    )
    first = np.array(circulations) / (TURN * 1j)
    return np.column_stack(
        [first, (x[..., 0] + 1j * x[..., 1]) * radii[:, None] ** np.arange(2, order + 1)]
    )


def velocity(z, centres, coefficients, stream: float = 1.0) -> np.ndarray:
    """$u-iv$ у точках $z$."""
    total = np.full(np.shape(z), stream, complex)
    for a, row in zip(centres, coefficients, strict=True):
        for k, c in enumerate(row):
            total = total + c / (np.asarray(z) - a) ** (k + 1)
    return total


def circulation(w, centre: complex, radius: float, points: int = 256) -> float:
    """$\\oint u\\,dx+v\\,dy$ навколо острова."""
    e = np.exp(1j * TURN * np.arange(points) / points)
    return float(np.real(np.sum(w(centre + radius * e) * 1j * radius * e) * TURN / points))


def along_edges(w, z: np.ndarray, h: float) -> tuple[np.ndarray, np.ndarray]:
    """Інтеграли течії вздовж ребер сітки `z` з кроком `h` (квадратура Ґаусса на трьох точках)."""
    nodes, weights = np.polynomial.legendre.leggauss(3)
    right = (
        sum(
            q * np.real(w(z[:, :-1] + h * (p + 1) / 2)) for p, q in zip(nodes, weights, strict=True)
        )
        * h
        / 2
    )
    up = (
        sum(
            -q * np.imag(w(z[:-1] + 1j * h * (p + 1) / 2))
            for p, q in zip(nodes, weights, strict=True)
        )
        * h
        / 2
    )
    return right, up


def potential(
    sea: np.ndarray, right: np.ndarray, up: np.ndarray, extra=()
) -> tuple[np.ndarray, np.ndarray, tuple]:
    """Найкращий потенціал на вузлах моря за інтегралами течії вздовж ребер, плюс коефіцієнти при полях `extra`.

    Повертає потенціал, коефіцієнти й те, що пояснити не вдалося (на ребрах обох напрямів).
    """
    from scipy.sparse import coo_matrix, hstack
    from scipy.sparse.linalg import lsqr

    number = np.full(sea.shape, -1)
    number[sea] = np.arange(sea.sum())
    ea, eb = sea[:, 1:] & sea[:, :-1], sea[1:] & sea[:-1]
    tail = np.concatenate([number[:, :-1][ea], number[:-1][eb]])
    head = np.concatenate([number[:, 1:][ea], number[1:][eb]])
    e = np.arange(len(tail))
    d = coo_matrix(
        (np.repeat([1.0, -1.0], len(e)), (np.tile(e, 2), np.concatenate([head, tail]))),
        shape=(len(e), int(sea.sum())),
    )
    value = np.concatenate([right[ea], up[eb]])
    more = (
        np.array([np.concatenate([a[ea], b[eb]]) for a, b in extra]).reshape(len(extra), len(e)).T
    )
    system = hstack([d, more]).tocsr() if len(extra) else d.tocsr()
    x = lsqr(system, value, atol=1e-13, btol=1e-13, iter_lim=20000)[0]
    rest = value - system @ x
    field, left_right, left_up = (
        np.full(sea.shape, np.nan),
        np.full(right.shape, np.nan),
        np.full(up.shape, np.nan),
    )
    field[sea] = x[: int(sea.sum())]
    left_right[ea], left_up[eb] = rest[: ea.sum()], rest[ea.sum() :]
    return field, x[int(sea.sum()) :], (left_right, left_up)
