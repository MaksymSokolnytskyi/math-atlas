"""Вінберг, §7.5 — квадрики. Афінно-квадратична функція Q(x) = q(x) + l(x) + c у координатах
(x ↦ xᵀAx + b·x + c), перенос початку (лема 1), центри, ядро Ker Q, перетин прямої з квадрикою
(пропозиція 1), вершини, афінна класифікація дійсних квадрик (30)–(32) і таблиця 1, евклідова
класифікація (33)–(35) і вершина параболоїда (пропозиція 6), транзитивність групи G(X)
(теорема 2) і контрприклад над 𝔽₃ (зауваження 1)."""

from __future__ import annotations

import itertools
from dataclasses import dataclass

import numpy as np

EPS = 1e-9


@dataclass(frozen=True)
class AffQuad:
    """Q(x) = xᵀAx + b·x + c (A симетрична) — (19): aᵢⱼ = aⱼᵢ, bᵢ = ∂Q/∂xᵢ(o), c = Q(o)."""

    A: np.ndarray
    b: np.ndarray
    c: float

    @staticmethod
    def make(A, b=None, c=0.0) -> AffQuad:
        A = np.asarray(A, dtype=float)
        A = 0.5 * (A + A.T)
        n = A.shape[0]
        b = np.zeros(n) if b is None else np.asarray(b, dtype=float)
        return AffQuad(A, b, float(c))

    @property
    def n(self) -> int:
        return self.A.shape[0]

    def __call__(self, x) -> float:
        x = np.asarray(x, dtype=float)
        return float(x @ self.A @ x + self.b @ x + self.c)

    def q(self, x) -> float:
        x = np.asarray(x, dtype=float)
        return float(x @ self.A @ x)

    def polar(self, x, y) -> float:
        """q̇(x, y) — поляризація q."""
        return float(np.asarray(x, dtype=float) @ self.A @ np.asarray(y, dtype=float))

    def grad(self, x) -> np.ndarray:
        """d_xQ у координатах: 2Ax + b (при x = o — це b, (20))."""
        return 2 * self.A @ np.asarray(x, dtype=float) + self.b

    def scale(self, lam: float) -> AffQuad:
        return AffQuad(lam * self.A, lam * self.b, lam * self.c)

    def transform(self, M, t) -> AffQuad:
        """Q ∘ f для афінного f(x) = Mx + t: X(Q ∘ f) = f⁻¹(X(Q))."""
        M = np.asarray(M, dtype=float)
        t = np.asarray(t, dtype=float)
        return AffQuad.make(M.T @ self.A @ M, M.T @ (2 * self.A @ t + self.b), self(t))


def shift(Q: AffQuad, a) -> AffQuad:
    """Лема 1 (18): при переносі початку в o' = o + a: q′ = q, l′(x) = 2q̇(a, x) + l(x), c′ = Q(a)."""
    a = np.asarray(a, dtype=float)
    return AffQuad(Q.A, 2 * Q.A @ a + Q.b, Q(a))


def _null(M, tol=EPS) -> np.ndarray:
    """Ортонормований базис ядра (стовпці)."""
    M = np.atleast_2d(np.asarray(M, dtype=float))
    if M.size == 0:
        return np.eye(M.shape[1])
    _, s, vt = np.linalg.svd(M)
    rank = int((s > tol * max(1.0, s.max(initial=0.0))).sum())
    return vt[rank:].T


def centers(Q: AffQuad) -> tuple[np.ndarray, np.ndarray] | None:
    """Означення 2 і (22): центри — розв'язки 2Ax + b = 0. Повертає (точка, базис напрямного
    підпростору) або None, якщо центрів немає."""
    x0, *_ = np.linalg.lstsq(2 * Q.A, -Q.b, rcond=None)
    if np.linalg.norm(2 * Q.A @ x0 + Q.b) > 1e-7 * (1 + np.linalg.norm(Q.b)):
        return None
    return x0, _null(Q.A)


def is_center_of_function(Q: AffQuad, o, trials: int = 20, seed: int = 0) -> bool:
    """(21): Q(o + x) = Q(o − x) для всіх x (перевірка на випадкових x)."""
    rng = np.random.default_rng(seed)
    o = np.asarray(o, dtype=float)
    return all(abs(Q(o + x) - Q(o - x)) < 1e-8 for x in rng.normal(size=(trials, Q.n)))


def kernel(Q: AffQuad) -> np.ndarray:
    """(25): Ker Q = Ker q ∩ Ker l — базис (стовпці)."""
    return _null(np.vstack([Q.A, Q.b[None, :]]))


def line_intersection(Q: AffQuad, p, v):
    """Пропозиція 1, (23): точки прямої p + tv на X(Q). Повертає "line" (пряма лежить на
    квадриці) або список значень t (0, 1 чи 2)."""
    p = np.asarray(p, dtype=float)
    v = np.asarray(v, dtype=float)
    a2, a1, a0 = Q.q(v), float(Q.grad(p) @ v), Q(p)
    scale = 1 + abs(a2) + abs(a1) + abs(a0)
    if max(abs(a2), abs(a1), abs(a0)) < EPS * scale:
        return "line"
    if abs(a2) < EPS * scale:
        return [] if abs(a1) < EPS * scale else [-a0 / a1]
    disc = a1 * a1 - 4 * a2 * a0
    if disc < -EPS * scale:
        return []
    if abs(disc) <= EPS * scale:
        return [-a1 / (2 * a2)]
    r = np.sqrt(disc)
    return sorted([(-a1 - r) / (2 * a2), (-a1 + r) / (2 * a2)])


def is_vertex(Q: AffQuad, p, tol: float = 1e-8) -> bool:
    """Вершина — центр квадрики, що лежить на ній: Q(p) = 0 і d_pQ = 0 (наслідок 1 теореми 1)."""
    return abs(Q(p)) < tol and np.linalg.norm(Q.grad(p)) < tol


def tangent_hyperplane(Q: AffQuad, p) -> tuple[np.ndarray, float]:
    """d_pQ(x − p) = 0 — дотична гіперплощина в негладкій точці не визначена. Повертає (n, d):
    гіперплощина {x : n·x = d}."""
    g = Q.grad(p)
    return g, float(g @ np.asarray(p, dtype=float))


def _signs(eigs) -> tuple[int, int]:
    pos = int((eigs > EPS * max(1.0, np.abs(eigs).max(initial=0.0))).sum())
    neg = int((eigs < -EPS * max(1.0, np.abs(eigs).max(initial=0.0))).sum())
    return pos, neg


NAMES = {
    (2, "I", 2): "ellipse",
    (2, "I", 1): "hyperbola",
    (2, "II", 1): "pair of intersecting lines",
    (2, "III", 1): "parabola",
    (3, "I", 3): "ellipsoid",
    (3, "I", 2): "one-sheet hyperboloid",
    (3, "I", 1): "two-sheet hyperboloid",
    (3, "II", 2): "quadratic cone",
    (3, "III", 2): "elliptic paraboloid",
    (3, "III", 1): "hyperbolic paraboloid",
}


@dataclass(frozen=True)
class AffineType:
    """Тип I/II/III, k і розмірність m невиродженої частини (30)–(32); d = dim Ker Q (циліндр)."""

    kind: str
    k: int
    m: int
    d: int

    @property
    def name(self) -> str:
        base = NAMES.get((self.m, self.kind, self.k))
        if base is None:
            base = {
                "I": "ellipsoid" if self.k == self.m else "hyperboloid",
                "II": "quadratic cone",
                "III": "elliptic paraboloid" if self.k == self.m - 1 else "hyperbolic paraboloid",
            }[self.kind]
        return base if self.d == 0 else f"{base} cylinder"

    def normal_form(self) -> str:
        """Рядок рівняння (30)–(32) у змінних невиродженої частини."""
        m, k = self.m, self.k
        last = m - 1 if self.kind == "III" else m
        terms = [f"+x{i}^2" for i in range(1, k + 1)] + [f"-x{i}^2" for i in range(k + 1, last + 1)]
        lhs = "".join(terms).lstrip("+")
        rhs = {"I": "1", "II": "0", "III": f"x{m}"}[self.kind]
        return f"{lhs} = {rhs}"


def classify(Q: AffQuad) -> AffineType | None:
    """Афінна класифікація дійсної квадрики (30)–(32), з циліндричною частиною d = dim Ker Q.
    None — якщо X(Q) порожня або площина (тоді це не квадрика, означення 3)."""
    n = Q.n
    eig = np.linalg.eigvalsh(Q.A)
    pos, neg = _signs(eig)
    r = pos + neg
    if r == 0:
        return None  # Q афінна: X — площина або ∅
    cen = centers(Q)
    if cen is not None:
        c0 = Q(cen[0])
        d = n - r
        if abs(c0) > EPS * (1 + abs(Q.c)):
            k = neg if c0 > 0 else pos  # q = −c0 ⇒ k = кількість додатних у q/(−c0)
            if k == 0:
                return None  # порожня
            return AffineType("I", k, r, d)
        if pos == 0 or neg == 0:
            return None  # q ≥ 0 (або ≤ 0) і q = 0 — площина (центрів)
        return AffineType("II", max(pos, neg), r, d)
    return AffineType("III", max(pos, neg), r + 1, n - r - 1)


def points_mod_p(coeffs: dict, p: int, n: int = 2) -> set[tuple[int, ...]]:
    """Розв'язки многочлена Σ c·x^α = 0 над 𝔽_p (coeffs: мультиіндекс → коефіцієнт)."""
    out = set()
    for pt in itertools.product(range(p), repeat=n):
        val = sum(
            c * np.prod([pt[i] ** a for i, a in enumerate(alpha)]) for alpha, c in coeffs.items()
        )
        if int(val) % p == 0:
            out.add(pt)
    return out


def veronese(points) -> np.ndarray:
    """Рядки (xᵢxⱼ (i ≤ j), xᵢ, 1) — значення мономів степеня ≤ 2 у точках."""
    pts = np.atleast_2d(np.asarray(points, dtype=float))
    n = pts.shape[1]
    cols = [pts[:, i] * pts[:, j] for i in range(n) for j in range(i, n)]
    cols += [pts[:, i] for i in range(n)] + [np.ones(len(pts))]
    return np.column_stack(cols)


def vanishing_quadratics(points) -> int:
    """Розмірність простору афінно-квадратичних функцій, що обертаються в нуль у всіх точках
    (теорема 1: для квадрики над ℝ це 1)."""
    M = veronese(points)
    return _null(M, tol=1e-8).shape[1]


def sample_points(Q: AffQuad, num: int, seed: int = 0, box: float = 3.0) -> np.ndarray:
    """Випадкові точки на X(Q): перетин випадкових прямих з квадрикою (пропозиція 1)."""
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < num:
        p = rng.uniform(-box, box, size=Q.n)
        v = rng.normal(size=Q.n)
        res = line_intersection(Q, p, v)
        if res == "line":
            out.append(p)
        else:
            out += [p + t * v for t in res]
    return np.array(out[:num])


# ── Евклідова класифікація (33)–(35) і вершина параболоїда ──


def euclidean_form(Q: AffQuad) -> tuple[str, np.ndarray]:
    """(33)–(35): тип і коефіцієнти λ у прямокутних координатах (для невироджених квадрик).
    I: Σλᵢxᵢ² = 1; II: Σλᵢxᵢ² = 0 (λ нормовано так, що max|λ| = 1, знаки — за більшістю);
    III: Σλᵢxᵢ² = xₙ (λ з точністю до спільного знака — повертаємо з додатною сумою)."""
    eig, vec = np.linalg.eigh(Q.A)
    cen = centers(Q)
    if cen is not None:
        c0 = Q(cen[0])
        if abs(c0) > EPS:
            return "I", np.sort(eig / (-c0))
        lam = eig / np.abs(eig).max()
        if (lam > 0).sum() < (lam < 0).sum():
            lam = -lam
        return "II", np.sort(lam)
    nz = np.abs(eig) > EPS * np.abs(eig).max()
    e = vec[:, ~nz][:, 0]
    bn = float(Q.b @ e)
    lam = -eig[nz] / bn
    if lam.sum() < 0:
        lam = -lam
    return "III", np.sort(lam)


def paraboloid_vertex(Q: AffQuad) -> tuple[np.ndarray, np.ndarray]:
    """Пропозиція 6: вершина параболоїда (точка, де нормаль ∥ особливому напряму) і одиничний
    вектор особливого напряму Ker q."""
    eig, vec = np.linalg.eigh(Q.A)
    nz = np.abs(eig) > EPS * np.abs(eig).max()
    e = vec[:, ~nz][:, 0]
    pb = Q.b - (Q.b @ e) * e
    x0 = -0.5 * np.linalg.pinv(Q.A) @ pb
    t = -Q(x0) / float(Q.b @ e)
    return x0 + t * e, e


def special_direction_hits(Q: AffQuad, p, e) -> int:
    """Скільки точок перетину прямої p + te з параболоїдом (для особливого напряму — 1)."""
    res = line_intersection(Q, p, e)
    return -1 if res == "line" else len(res)


# ── Теорема 2: транзитивність G(X) ──


def _q_orth_basis(G: np.ndarray, first: np.ndarray) -> np.ndarray:
    """q-ортогональний базис зі стовпцем first першим; решта нормовані до q = ±1 і впорядковані
    (спершу +1, потім −1)."""
    n = G.shape[0]
    f = np.asarray(first, dtype=float)
    # доповнення ⟨first⟩^⊥ відносно G
    perp = _null((G @ f)[None, :])
    H = perp.T @ G @ perp
    w, u = np.linalg.eigh(H)
    order = np.argsort(-w)
    w, u = w[order], u[:, order]
    rest = perp @ u / np.sqrt(np.abs(w))
    return np.column_stack([f, rest]).reshape(n, n)


def orthogonal_map(G, x, xp) -> np.ndarray:
    """φ ∈ O(V, q), q(v) = vᵀGv невироджена, з φ(x) = x′ при q(x) = q(x′) ≠ 0 (доведення теореми 2)."""
    G = np.asarray(G, dtype=float)
    B = _q_orth_basis(G, x)
    Bp = _q_orth_basis(G, xp)
    return Bp @ np.linalg.inv(B)


def hyperbolic_pair(G, x) -> np.ndarray:
    """Для ізотропного x ≠ 0 — y з (x, y) = 1, (y, y) = 0 (доведення теореми 2 для конуса)."""
    G = np.asarray(G, dtype=float)
    x = np.asarray(x, dtype=float)
    y = G @ x
    y = y / float(x @ G @ y)
    return y - 0.5 * float(y @ G @ y) * x


def cone_map(G, x, xp) -> np.ndarray:
    """φ ∈ O(V, q) з φ(x) = x′ для ізотропних x, x′ ≠ 0 (конус q = 0)."""
    G = np.asarray(G, dtype=float)
    cols = []
    for v in (x, xp):
        v = np.asarray(v, dtype=float)
        y = hyperbolic_pair(G, v)
        perp = _null(np.vstack([G @ v, G @ y]))
        H = perp.T @ G @ perp
        w, u = np.linalg.eigh(H)
        order = np.argsort(-w)
        rest = perp @ u[:, order] / np.sqrt(np.abs(w[order]))
        cols.append(np.column_stack([v, y, rest]))
    return cols[1] @ np.linalg.inv(cols[0])


def paraboloid_shift(lams, a, y, t) -> tuple[np.ndarray, float]:
    """f_a у доведенні теореми 2 для параболоїда u(y) = t, u = Σλᵢyᵢ²:
    (y, t) ↦ (y + a, t + 2u̇(a, y) + u(a))."""
    lams = np.asarray(lams, dtype=float)
    a = np.asarray(a, dtype=float)
    y = np.asarray(y, dtype=float)
    return y + a, float(t + 2 * np.sum(lams * a * y) + np.sum(lams * a * a))


def ruling_lines_hyperboloid(theta: float, sign: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """Прямолінійні твірні однопорожнинного гіперболоїда x² + y² − z² = 1:
    p = (cos θ, sin θ, 0), v = (−sin θ, cos θ, ±1) — пряма p + tv лежить на ньому (пропозиція 1)."""
    p = np.array([np.cos(theta), np.sin(theta), 0.0])
    v = np.array([-np.sin(theta), np.cos(theta), float(sign)])
    return p, v
