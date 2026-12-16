"""Векторні простори, алгебри й матриці (Вінберг, гл. 1 §6–8).

- §6: перевірка аксіом векторного простору зі свідками порушень (контрприклади на кожну аксіому),
  координати в базисі, функції на скінченній множині як вектори, обумовленість базисів.
- §7: алгебра як таблиця множення базисних векторів (структурні константи): комплексні числа,
  векторний добуток, кватерніони, поле з чотирьох елементів; перевірка комутативності,
  асоціативності, антикомутативності й тотожності Якобі на базисі.
- §8: множення матриць «рядок на стовпчик» без numpy (для точних обчислень на Fraction / ℤₙ),
  матричні одиниці, комутант, матричні моделі ℂ і ℍ.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from fractions import Fraction

import numpy as np

# ── §6. Аксіоми векторного простору ─────────────────────────────────────────────

AXIOMS = {
    2: "λ(a + b) = λa + λb",
    3: "(λ + μ)a = λa + μa",
    4: "(λμ)a = λ(μa)",
    5: "1a = a",
}


def axiom_violations(
    scalars: Sequence,
    vectors: Sequence,
    add: Callable,
    smul: Callable,
    eq: Callable = lambda x, y: x == y,
) -> dict[int, tuple]:
    """Номери аксіом 2–5 означення 1, що порушуються на вибірці, зі свідком порушення.

    Аксіому 1 (абелева група) перевіряє `structures.Magma`; тут — лише аксіоми множення на числа."""
    out: dict[int, tuple] = {}
    for lam, a, b in itertools.product(scalars, vectors, vectors):
        if 2 not in out and not eq(smul(lam, add(a, b)), add(smul(lam, a), smul(lam, b))):
            out[2] = (lam, a, b)
    for lam, mu, a in itertools.product(scalars, scalars, vectors):
        if 3 not in out and not eq(smul(lam + mu, a), add(smul(lam, a), smul(mu, a))):
            out[3] = (lam, mu, a)
        if 4 not in out and not eq(smul(lam * mu, a), smul(lam, smul(mu, a))):
            out[4] = (lam, mu, a)
    for a in vectors:
        if 5 not in out and not eq(smul(1, a), a):
            out[5] = (a,)
    return out


def coordinates(basis: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Координати v у базисі (стовпці `basis`): єдиний розв'язок B x = v."""
    return np.linalg.solve(np.asarray(basis, float), np.asarray(v, float))


def is_subspace_sample(contains: Callable, vectors: Sequence, scalars: Sequence) -> tuple | None:
    """Свідок того, що множина не підпростір: (a, b) з a + b ∉ U або (λ, a) з λa ∉ U. Вектори — np."""
    vs = [np.asarray(v, float) for v in vectors if contains(np.asarray(v, float))]
    for a, b in itertools.product(vs, repeat=2):
        if not contains(a + b):
            return ("sum", a, b)
    for lam, a in itertools.product(scalars, vs):
        if not contains(lam * a):
            return ("scale", lam, a)
    return None


def vandermonde(x: np.ndarray, degree: int, kind: str = "monomial") -> np.ndarray:
    """Матриця значень базисних многочленів у точках x: стовпці — 1, x, …, xᵈ або T₀, …, T_d."""
    x = np.asarray(x, float)
    if kind == "monomial":
        return np.vander(x, degree + 1, increasing=True)
    if kind == "chebyshev":
        return np.polynomial.chebyshev.chebvander(x, degree)
    if kind == "legendre":
        return np.polynomial.legendre.legvander(x, degree)
    raise ValueError(kind)


def basis_condition(degree: int, kind: str, points: int = 200) -> float:
    """Число обумовленості матриці базису на [−1, 1]: як сильно координати чутливі до збурень."""
    x = np.linspace(-1, 1, points)
    return float(np.linalg.cond(vandermonde(x, degree, kind)))


# ── §7. Алгебри: таблиця множення базисних векторів ─────────────────────────────


@dataclass(frozen=True)
class Algebra:
    """Скінченновимірна алгебра: `table[i][j]` — координати eᵢeⱼ у базисі; `mod` — для поля ℤₘ."""

    names: tuple[str, ...]
    table: tuple[tuple[tuple, ...], ...]
    mod: int | None = None

    @property
    def dim(self) -> int:
        return len(self.names)

    def _norm(self, v):
        return tuple(x % self.mod for x in v) if self.mod else tuple(v)

    def add(self, a, b):
        return self._norm(x + y for x, y in zip(a, b, strict=True))

    def scale(self, lam, a):
        return self._norm(lam * x for x in a)

    def mul(self, a, b):
        """ab = Σ aᵢ bⱼ (eᵢeⱼ) — множення повністю визначене таблицею (с. 39)."""
        out = [0] * self.dim
        for i, j in itertools.product(range(self.dim), repeat=2):
            if a[i] and b[j]:
                for k, c in enumerate(self.table[i][j]):
                    out[k] += a[i] * b[j] * c
        return self._norm(out)

    def basis(self, i: int) -> tuple:
        return tuple(1 if k == i else 0 for k in range(self.dim))

    def zero(self) -> tuple:
        return (0,) * self.dim

    def basis_commutative(self) -> bool:
        e = [self.basis(i) for i in range(self.dim)]
        return all(self.mul(x, y) == self.mul(y, x) for x, y in itertools.product(e, repeat=2))

    def basis_associative(self) -> bool:
        e = [self.basis(i) for i in range(self.dim)]
        return all(
            self.mul(self.mul(x, y), z) == self.mul(x, self.mul(y, z))
            for x, y, z in itertools.product(e, repeat=3)
        )

    def basis_anticommutative(self) -> bool:
        e = [self.basis(i) for i in range(self.dim)]
        return all(
            self.mul(x, y) == self.scale(-1, self.mul(y, x)) and self.mul(x, x) == self.zero()
            for x, y in itertools.product(e, repeat=2)
        )

    def basis_jacobi(self) -> bool:
        e = [self.basis(i) for i in range(self.dim)]
        for x, y, z in itertools.product(e, repeat=3):
            s = self.add(
                self.add(self.mul(x, self.mul(y, z)), self.mul(y, self.mul(z, x))),
                self.mul(z, self.mul(x, y)),
            )
            if s != self.zero():
                return False
        return True

    def elements(self):
        """Усі елементи (лише для скінченного поля ℤₘ)."""
        if not self.mod:
            raise ValueError("нескінченна алгебра")
        return list(itertools.product(range(self.mod), repeat=self.dim))

    def inverse(self, a):
        """Обернений перебором (для скінченних); None, якщо немає."""
        one = self.basis(0)
        return next((b for b in self.elements() if self.mul(a, b) == one), None)


def _table(names: str, rules: dict[str, str]) -> tuple:
    """rules: 'ij' → '-k' тощо; невказані добутки — нуль."""
    idx = {c: i for i, c in enumerate(names)}
    rows = []
    for x in names:
        row = []
        for y in names:
            r = rules.get(x + y, "0")
            v = [0] * len(names)
            if r != "0":
                sign = -1 if r.startswith("-") else 1
                v[idx[r.lstrip("-")]] = sign
            row.append(tuple(v))
        rows.append(tuple(row))
    return tuple(rows)


def complex_algebra() -> Algebra:
    """Приклад 7.4: базис {1, i}, i² = −1."""
    return Algebra(("1", "i"), _table("1i", {"11": "1", "1i": "i", "i1": "i", "ii": "-1"}))


def cross_algebra() -> Algebra:
    """Приклад 7.5: E³ з векторним добутком в ортонормованому базисі {i, j, k}."""
    rules = {"ij": "k", "ji": "-k", "jk": "i", "kj": "-i", "ki": "j", "ik": "-j"}
    return Algebra(("i", "j", "k"), _table("ijk", rules))


def quaternions() -> Algebra:
    """Приклад 7.6: ℍ з базисом {1, i, j, k}; i² = j² = k² = −1, ij = k = −ji, …"""
    rules = {"11": "1", "ii": "-1", "jj": "-1", "kk": "-1"}
    for c in "ijk":
        rules["1" + c] = rules[c + "1"] = c
    rules |= {"ij": "k", "ji": "-k", "jk": "i", "kj": "-i", "ki": "j", "ik": "-j"}
    return Algebra(tuple("1ijk"), _table("1ijk", rules))


def dual_numbers() -> Algebra:
    """Базис {1, ε}, ε² = 0 — комутативна асоціативна, але з дільником нуля."""
    return Algebra(("1", "ε"), _table("1e", {"11": "1", "1e": "e", "e1": "e"}))


def split_complex() -> Algebra:
    """Базис {1, j}, j² = +1 — подвійні числа; (1 + j)(1 − j) = 0."""
    return Algebra(("1", "j"), _table("1j", {"11": "1", "1j": "j", "j1": "j", "jj": "1"}))


def gf4_algebra() -> Algebra:
    """Задача 7.2: над ℤ₂ з базисом {1, α}, α² = 1 + α — поле з 4 елементів."""
    table = (((1, 0), (0, 1)), ((0, 1), (1, 1)))
    return Algebra(("1", "α"), table, mod=2)


def quat_mul(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Добуток кватерніонів (w, x, y, z) — векторизовано."""
    w1, x1, y1, z1 = np.moveaxis(np.asarray(p, float), -1, 0)
    w2, x2, y2, z2 = np.moveaxis(np.asarray(q, float), -1, 0)
    return np.stack(
        [
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
        ],
        axis=-1,
    )


def quat_conj(q: np.ndarray) -> np.ndarray:
    q = np.asarray(q, float)
    return q * np.array([1, -1, -1, -1])


def quat_rotate(q: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Поворот вектора v ∈ ℝ³ одиничним кватерніоном: v ↦ q v q̄."""
    v = np.asarray(v, float)
    vq = np.concatenate([np.zeros((*v.shape[:-1], 1)), v], axis=-1)
    return quat_mul(quat_mul(q, vq), quat_conj(q))[..., 1:]


def axis_angle_quat(axis, angle: float) -> np.ndarray:
    axis = np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    return np.r_[np.cos(angle / 2), np.sin(angle / 2) * axis]


def slerp(q0: np.ndarray, q1: np.ndarray, t: float) -> np.ndarray:
    """Сферична інтерполяція одиничних кватерніонів."""
    q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
    d = float(np.dot(q0, q1))
    if d < 0:
        q1, d = -q1, -d
    if d > 0.9995:
        q = q0 + t * (q1 - q0)
        return q / np.linalg.norm(q)
    th = np.arccos(d)
    return (np.sin((1 - t) * th) * q0 + np.sin(t * th) * q1) / np.sin(th)


# ── §8. Матриці ─────────────────────────────────────────────────────────────────

Matrix = list[list]


def matmul(a: Matrix, b: Matrix, mod: int | None = None) -> Matrix:
    """c_ik = Σⱼ a_ij b_jk — «рядок на стовпчик»; точно для int/Fraction; за модулем, якщо задано."""
    n, p = len(b), len(b[0])
    if any(len(row) != n for row in a):
        raise ValueError("розміри не узгоджені: стовпців першої ≠ рядків другої")
    out = [[sum(row[j] * b[j][k] for j in range(n)) for k in range(p)] for row in a]
    return [[x % mod for x in r] for r in out] if mod else out


def transpose(a: Matrix) -> Matrix:
    return [list(col) for col in zip(*a, strict=True)]


def identity(n: int) -> Matrix:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def unit(n: int, i: int, j: int) -> Matrix:
    """Матрична одиниця E_ij."""
    return [[1 if (r, c) == (i, j) else 0 for c in range(n)] for r in range(n)]


def diag(*xs) -> Matrix:
    n = len(xs)
    return [[xs[i] if i == j else 0 for j in range(n)] for i in range(n)]


def substitution(a: Matrix, b: Matrix) -> Matrix:
    """y = A x, x = B z ⇒ y = C z: коефіцієнти C отримуємо підстановкою, не знаючи формули добутку."""
    m, n, p = len(a), len(b), len(b[0])
    c = [[Fraction(0)] * p for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for k in range(p):
                c[i][k] += a[i][j] * b[j][k]
    return c


def commutant_dim(mats: list[np.ndarray]) -> int:
    """Розмірність простору X з XA = AX для всіх A зі списку (через ядро лінійної системи)."""
    n = mats[0].shape[0]
    eye = np.eye(n)
    rows = [np.kron(eye, a) - np.kron(a.T, eye) for a in mats]  # vec(AX − XA)
    m = np.vstack(rows)
    return int(n * n - np.linalg.matrix_rank(m))


def complex_as_matrix(z: complex) -> np.ndarray:
    """Задача 8.3: a + bi ↦ [[a, −b], [b, a]]."""
    return np.array([[z.real, -z.imag], [z.imag, z.real]])


def quat_as_matrix(q) -> np.ndarray:
    """Задача 8.4: w + xi + yj + zk ↦ [[a, −b̄], [b, ā]] з a = w + xi, b = y − zi.

    Знак при z підібрано так, щоб ij = k відповідало добутку матриць (з b = y + zi вийшло б ij = −k,
    тобто антиізоморфізм); перевіряє тест."""
    w, x, y, z = q
    a, b = complex(w, x), complex(y, -z)
    return np.array([[a, -b.conjugate()], [b, a.conjugate()]])


def rotation(alpha: float) -> np.ndarray:
    return np.array([[np.cos(alpha), -np.sin(alpha)], [np.sin(alpha), np.cos(alpha)]])


def matmul_flops(m: int, n: int, p: int) -> int:
    """Кількість множень у «шкільному» добутку m×n на n×p."""
    return m * n * p


def chain_cost(dims: Sequence[int], order: str) -> int:
    """Вартість (множень) добутку A₁A₂A₃ з розмірами dims = (d₀, d₁, d₂, d₃): '(AB)C' чи 'A(BC)'."""
    d0, d1, d2, d3 = dims
    if order == "(AB)C":
        return d0 * d1 * d2 + d0 * d2 * d3
    if order == "A(BC)":
        return d1 * d2 * d3 + d0 * d1 * d3
    raise ValueError(order)
