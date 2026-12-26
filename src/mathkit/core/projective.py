"""Проєктивні простори (Вінберг, гл. 7 §6, с. 323–337).

Точка PV — одновимірний підпростір ⟨x⟩, x ∈ K^{n+1} \\ {0}; однорідні координати (x₀ : … : xₙ).
Афінні карти Sᵢ = eᵢ + ⟨…⟩ (36)–(37) і неоднорідні координати, перехід між картами (задача 2),
площини й теореми 1–2 (розмірність прямої суми / перетину), проєктивні перетворення і PGL(V)
(лема 1), координатна формула (39) і дробово-лінійні перетворення (40), продовження афінного
перетворення карти (лема 2), репери з n + 2 точок (теорема 3), двійне відношення (41)–(42) і
його поведінка при перестановках (задача 4). Проєктивні квадрики: гомогенізація (43)–(45),
тип зображення на карті (таблиця 2), нормальний вигляд (47), максимальні площини на квадриці
(теорема 4), транзитивність G(PX) (теорема 5, задачі 7–8)."""

from __future__ import annotations

import itertools
import math

import numpy as np

from mathkit.core import quadrics as Qd

EPS = 1e-9
INF = math.inf


# ── Точки, карти, однорідні координати ──────────────────────────────────────────────────────


def normalize(x) -> np.ndarray:
    """Представник ⟨x⟩: одинична норма, перша ненульова координата > 0."""
    x = np.asarray(x, dtype=float)
    nrm = np.linalg.norm(x)
    if nrm < EPS:
        raise ValueError("нульовий вектор не задає точки PV")
    x = x / nrm
    k = int(np.flatnonzero(np.abs(x) > EPS)[0])
    return x if x[k] > 0 else -x


def same_point(x, y, tol: float = 1e-8) -> bool:
    """⟨x⟩ = ⟨y⟩ ⇔ x, y пропорційні (ранг [x y] = 1)."""
    return bool(np.allclose(normalize(x), normalize(y), atol=tol))


def to_chart(x, i: int = 0):
    """Неоднорідні координати точки (x₀ : … : xₙ) на карті Sᵢ (37): xⱼ/xᵢ, j ≠ i.
    None — якщо точка нескінченно віддалена відносно Sᵢ (xᵢ = 0)."""
    x = np.asarray(x, dtype=float)
    if abs(x[i]) < EPS:
        return None
    return np.delete(x / x[i], i)


def from_chart(y, i: int = 0) -> np.ndarray:
    """Обернене до `to_chart`: вставляє 1 на i-те місце."""
    return np.insert(np.asarray(y, dtype=float), i, 1.0)


def chart_transition(y, i: int, j: int):
    """Задача 2: неоднорідні координати на Sⱼ точки з координатами y на Sᵢ."""
    return to_chart(from_chart(y, i), j)


def covered_by_charts(x, charts) -> bool:
    """Чи лежить точка хоча б на одній із карт Sᵢ, i ∈ charts (задача 1)."""
    x = np.asarray(x, dtype=float)
    return any(abs(x[i]) > EPS for i in charts)


def uncovered_point(functionals) -> np.ndarray | None:
    """Задача 1: для карт {αₖ = 1} (k ≤ n функціоналів на K^{n+1}) — точка, нескінченно віддалена
    відносно всіх них: ненульовий x з αₖ(x) = 0 ∀k (існує, бо k < n + 1)."""
    a = np.atleast_2d(np.asarray(functionals, dtype=float))
    ns = Qd._null(a)
    return None if ns.shape[1] == 0 else ns[:, 0]


# ── Площини: теореми 1–2 ───────────────────────────────────────────────────────────────────


def span_dim(points) -> int:
    """Розмірність найменшої площини через точки (теорема 1): rank − 1."""
    return int(np.linalg.matrix_rank(np.atleast_2d(np.asarray(points, dtype=float)), tol=1e-8)) - 1


def plane_intersection_dim(U1, U2) -> int:
    """Проєктивна розмірність Π₁ ∩ Π₂ для Πᵢ = P(span стовпців Uᵢ); −1 — порожній перетин."""
    U1, U2 = np.asarray(U1, dtype=float), np.asarray(U2, dtype=float)
    r1 = np.linalg.matrix_rank(U1, tol=1e-8)
    r2 = np.linalg.matrix_rank(U2, tol=1e-8)
    r12 = np.linalg.matrix_rank(np.hstack([U1, U2]), tol=1e-8)
    return int(r1 + r2 - r12) - 1


# ── Проєктивні перетворення ────────────────────────────────────────────────────────────────


def apply(A, x) -> np.ndarray:
    """𝒜̂x̂ = (𝒜x)^ — проєктивне перетворення (означення 3)."""
    return np.asarray(A, dtype=float) @ np.asarray(x, dtype=float)


def is_scalar(A, tol: float = 1e-9) -> bool:
    """Лема 1: 𝒜̂ = id ⇔ 𝒜 = λℰ."""
    A = np.asarray(A, dtype=float)
    return bool(np.allclose(A, A[0, 0] * np.eye(len(A)), atol=tol))


def fixes_every_point(A, samples: int = 30, seed: int = 0) -> bool:
    """Чи переводить 𝒜 кожне одновимірне підпросторе в себе (на випадкових точках і базисі)."""
    A = np.asarray(A, dtype=float)
    rng = np.random.default_rng(seed)
    pts = [*np.eye(len(A)), *rng.normal(size=(samples, len(A)))]
    return all(same_point(A @ p, p) for p in pts)


def chart_formula(A, x) -> np.ndarray | None:
    """(39): неоднорідні координати образу на S₀ точки з координатами x ∈ Kⁿ."""
    A = np.asarray(A, dtype=float)
    x = np.asarray(x, dtype=float)
    den = A[0, 0] + A[0, 1:] @ x
    if abs(den) < EPS:
        return None
    return (A[1:, 0] + A[1:, 1:] @ x) / den


def mobius(a: float, b: float, c: float, d: float, x: float) -> float:
    """(40): y = (ax + b)/(cx + d), ad − bc ≠ 0, з точкою ∞: −d/c ↦ ∞, ∞ ↦ a/c."""
    if x == INF:
        return INF if c == 0 else a / c
    den = c * x + d
    if abs(den) < EPS:
        return INF
    return (a * x + b) / den


def extend_affine(M, t) -> np.ndarray:
    """Лема 2: афінне перетворення y ↦ My + t карти S₀ = e₀ + ⟨e₁, …, eₙ⟩ — продовження
    до лінійного: e₀ ↦ f(e₀) = e₀ + t, eᵢ ↦ df(eᵢ) = M eᵢ. Матриця [[1, 0], [t, M]]."""
    M = np.atleast_2d(np.asarray(M, dtype=float))
    t = np.asarray(t, dtype=float)
    n = len(t)
    A = np.zeros((n + 1, n + 1))
    A[0, 0] = 1.0
    A[1:, 0] = t
    A[1:, 1:] = M
    return A


def general_position(points) -> bool:
    """n + 2 точок у PⁿK загального положення: жодні n + 1 не лежать в одній гіперплощині."""
    P = np.asarray(points, dtype=float)
    n1 = P.shape[1]
    return all(
        abs(np.linalg.det(P[list(c)])) > 1e-9 for c in itertools.combinations(range(len(P)), n1)
    )


def _frame(points) -> np.ndarray:
    """Нормування з доведення теореми 3: стовпці e₀, …, eₙ з e_{n+1} = e₀ + … + eₙ."""
    P = np.asarray(points, dtype=float)
    E = P[:-1].T
    c = np.linalg.solve(E, P[-1])
    return E * c


def frame_map(ps, qs) -> np.ndarray:
    """Теорема 3: матриця 𝒜 (з точністю до множника) з 𝒜̂pᵢ = qᵢ, i = 0..n+1."""
    return _frame(qs) @ np.linalg.inv(_frame(ps))


# ── Двійне відношення ──────────────────────────────────────────────────────────────────────


def cross_ratio(u1, u2, u3, u4) -> float:
    """(41): (p₁, p₂; p₃, p₄) = det(u₁,u₃)/det(u₃,u₂) : det(u₁,u₄)/det(u₄,u₂) для uᵢ ∈ K²."""

    def det(u, v):
        return float(u[0] * v[1] - u[1] * v[0])

    num = det(u1, u3) * det(u4, u2)
    den = det(u3, u2) * det(u1, u4)
    if abs(den) < EPS:
        return INF
    return num / den


def cross_ratio_affine(x1: float, x2: float, x3: float, x4: float) -> float:
    """(42) через неоднорідні координати на карті L = e₂ + ⟨e₁⟩ (uᵢ = xᵢe₁ + e₂; ∞ ↦ e₁)."""

    def lift(x):
        return np.array([1.0, 0.0]) if x == INF else np.array([x, 1.0])

    return cross_ratio(*(lift(x) for x in (x1, x2, x3, x4)))


def j_invariant(delta: float) -> float:
    """Задача 4: (δ² − δ + 1)³ / (δ²(δ − 1)²) — не змінюється при перестановках точок."""
    return (delta**2 - delta + 1) ** 3 / (delta**2 * (delta - 1) ** 2)


# ── Проєктивні квадрики ────────────────────────────────────────────────────────────────────


def homogenize(Q: Qd.AffQuad) -> np.ndarray:
    """Квадрика X на S₀ → X̄ (с. 334): x₀ у лінійні члени, x₀² у вільний. Матриця (43)."""
    n = Q.n
    G = np.zeros((n + 1, n + 1))
    G[0, 0] = Q.c
    G[0, 1:] = G[1:, 0] = np.asarray(Q.b, dtype=float) / 2
    G[1:, 1:] = Q.A
    return G


def dehomogenize(G, alpha=None) -> tuple[Qd.AffQuad, np.ndarray, np.ndarray]:
    """Зображення PX(Q) на карті S = {α = 1} (за замовчуванням α = x₀, тобто (44)).
    Повертає (Q|_S як AffQuad у координатах y, e₀ ∈ S, базис B ядра α); x = e₀ + B y."""
    G = np.asarray(G, dtype=float)
    n1 = len(G)
    alpha = np.eye(n1)[0] if alpha is None else np.asarray(alpha, dtype=float)
    e0 = alpha / float(alpha @ alpha)
    B = Qd._null(alpha[None, :])
    A = B.T @ G @ B
    b = 2 * B.T @ G @ e0
    c = float(e0 @ G @ e0)
    return Qd.AffQuad.make(A, b, c), e0, B


def at_infinity(G, alpha=None) -> np.ndarray:
    """(45): квадратична функція Q на нескінченно віддаленій гіперплощині α = 0 (матриця BᵀGB)."""
    _, _, B = dehomogenize(G, alpha)
    return B.T @ np.asarray(G, dtype=float) @ B


def infinity_part(G, alpha=None) -> str:
    """Нескінченно віддалена частина квадрики відносно карти (таблиця 2): за сигнатурою (45)."""
    H = at_infinity(G, alpha)
    eig = np.linalg.eigvalsh(H)
    pos, neg = int(np.sum(eig > 1e-9)), int(np.sum(eig < -1e-9))
    zero = len(eig) - pos - neg
    m = len(eig)  # проєктивна розмірність гіперплощини: m − 1
    if pos == 0 and neg == 0:
        return "hyperplane"
    if min(pos, neg) == 0:
        return "empty" if zero == 0 else ("point" if zero == 1 else f"{zero - 1}-plane")
    if m == 2:
        return "pair of points"
    if m == 3:
        return "conic" if zero == 0 else "pair of lines"
    return "quadric"


def chart_type(G, alpha=None) -> str:
    """Назва афінного зображення проєктивної квадрики на карті {α = 1} (таблиця 2)."""
    Q, _, _ = dehomogenize(G, alpha)
    t = Qd.classify(Q)
    return "empty" if t is None else t.name


def signature_k(G) -> int:
    """(47): невироджена дійсна квадрика ~ x₀² + … + x_k² − … − xₙ², (n − 1)/2 ≤ k < n."""
    eig = np.linalg.eigvalsh(np.asarray(G, dtype=float))
    pos, neg = int(np.sum(eig > 1e-9)), int(np.sum(eig < -1e-9))
    if pos + neg != len(eig):
        raise ValueError("вироджена квадрика")
    return max(pos, neg) - 1


def n_projective_classes(n: int) -> int:
    """Кількість класів невироджених квадрик у ℝPⁿ: [(n − 1)/2] + 1 (с. 335)."""
    return (n - 1) // 2 + 1


def max_plane_dim(n: int, k: int) -> int:
    """Теорема 4: максимальна розмірність площини на квадриці (47) — n − k − 1."""
    return n - k - 1


def isotropic_plane(n: int, k: int) -> np.ndarray:
    """Доведення теореми 4: базис (стовпці) площини розмірності n − k − 1 на квадриці (47) —
    з заміни xᵢ = yᵢ + y_{k+1+i}, x_{k+1+i} = yᵢ − y_{k+1+i}: площина y₀ = … = y_k = 0."""
    m = n - k  # кількість пар
    cols = []
    for i in range(m):
        v = np.zeros(n + 1)
        v[i] = 1.0
        v[k + 1 + i] = -1.0
        cols.append(v)
    return np.array(cols).T


def normal_form_matrix(n: int, k: int) -> np.ndarray:
    """Матриця (47): diag(1, …, 1 (k + 1 разів), −1, …, −1)."""
    return np.diag([1.0] * (k + 1) + [-1.0] * (n - k))


def on_quadric(G, x, tol: float = 1e-8) -> bool:
    x = np.asarray(x, dtype=float)
    return abs(float(x @ np.asarray(G, dtype=float) @ x)) < tol * max(1.0, float(x @ x))


def preserves_quadric(A, G, tol: float = 1e-8) -> bool:
    """𝒜 ∈ G(PX) з точністю до множника: Aᵀ G A = λ G."""
    A, G = np.asarray(A, dtype=float), np.asarray(G, dtype=float)
    H = A.T @ G @ A
    k = np.unravel_index(np.argmax(np.abs(G)), G.shape)
    lam = H[k] / G[k]
    return bool(np.allclose(H, lam * G, atol=tol * max(1.0, np.abs(H).max())))


def transitive_map(G, x, xp) -> np.ndarray:
    """Теорема 5: 𝒜 з Aᵀ G A = G і 𝒜̂x̂ = x̂′ для точок x, x′ квадрики PX(G)
    (проєктивізація cone_map з доведення теореми 5.2)."""
    return Qd.cone_map(G, x, xp)


def interior_map(G, x, xp) -> np.ndarray:
    """Задача 8: для q(x), q(x′) одного знака — 𝒜 ∈ O(V, q) з 𝒜̂x̂ = x̂′ (нормуємо q(x′) = q(x))."""
    G = np.asarray(G, dtype=float)
    x, xp = np.asarray(x, dtype=float), np.asarray(xp, dtype=float)
    qx, qxp = float(x @ G @ x), float(xp @ G @ xp)
    if qx * qxp <= 0:
        raise ValueError("точки по різні боки квадрики")
    return Qd.orthogonal_map(G, x, xp * math.sqrt(qx / qxp))


def conic_param(s: float, t: float) -> np.ndarray:
    """Раціональна параметризація овальної коніки x₀² = x₁² + x₂² прямою ℝP¹:
    (s : t) ↦ (s² + t² : s² − t² : 2st)."""
    return np.array([s * s + t * t, s * s - t * t, 2 * s * t])


def conic_param_inverse(x) -> np.ndarray:
    """(s : t) для точки коніки x₀² = x₁² + x₂²: s² ∝ x₀ + x₁, st ∝ x₂."""
    x = np.asarray(x, dtype=float)
    if x[0] + x[1] > EPS:
        return np.array([x[0] + x[1], x[2]])
    return np.array([x[2], x[0] - x[1]])


def sym2(M) -> np.ndarray:
    """Дія g ∈ GL₂ через параметризацію коніки: 3 × 3 матриця L з φ(g v) = L φ(v), φ = conic_param.
    φ — квадратичне відображення, компоненти якого — базис квадратичних форм від (s, t), тож L
    існує й єдина; знаходимо її за трьома векторами з лінійно незалежними φ(v)."""
    M = np.asarray(M, dtype=float)
    basis = [np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([1.0, 1.0])]
    P = np.array([conic_param(*v) for v in basis]).T
    R = np.array([conic_param(*(M @ v)) for v in basis]).T
    return R @ np.linalg.inv(P)


def conic_triple_map(ps, qs) -> np.ndarray:
    """Задача 7 для коніки x₀² = x₁² + x₂²: перетворення з G(PX), що переводить впорядковану
    трійку різних точок ps у трійку qs (через теорему 3 на ℝP¹ і sym2)."""
    a = [conic_param_inverse(p) for p in ps]
    b = [conic_param_inverse(q) for q in qs]
    # теорема 3 на прямій: n + 2 = 3 точки
    g = frame_map(np.array(a), np.array(b))
    # g визначене з точністю до множника; нормуємо |det g| = 1, щоб масштаб не був випадковим
    return sym2(g / math.sqrt(abs(np.linalg.det(g))))
