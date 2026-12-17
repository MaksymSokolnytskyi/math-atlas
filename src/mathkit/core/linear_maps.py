"""Лінійні відображення (Вінберг, гл. 5 §2): матриця відображення в базисах, образ і ядро,
dim Im + dim Ker = dim V, добуток відображень ↔ добуток матриць; приклади — повороти, проєкція,
диференціювання, «тетраедр» (ребра → грані), матриця інцидентності графа.

Вектори — списки над ℚ (``p=None``) або 𝔽ₚ; матриця відображення — m×n, стовпці — координати
образів базисних векторів (Y = AX)."""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np

from mathkit.core import bases as B
from mathkit.core import gauss as G

Vec = Sequence
Matrix = list[list]

# ── матриця відображення ─────────────────────────────────────────────────────


def matrix_of(
    phi: Callable[[list], list],
    basis_v: Sequence[Vec],
    basis_u: Sequence[Vec],
    p: int | None = None,
) -> Matrix:
    """A = (a_ij): φ(e_j) = Σ_i a_ij f_i — j-й стовпець = координати φ(e_j) у базисі {f_i}."""
    cols = [B.coordinates(phi(list(e)), basis_u, p) for e in basis_v]
    return G.transpose(cols)


def apply(a: Sequence[Sequence], x: Sequence, p: int | None = None) -> list:
    """Y = AX (формула (3))."""
    out = [sum(Fraction(aij) * xj for aij, xj in zip(row, x, strict=True)) for row in a]
    return [v % p if p else v for v in out]


def from_images(images: Sequence[Vec]) -> Callable[[list], list]:
    """Відображення, задане образами базисних векторів стандартного базису: φ(x) = Σ xᵢ uᵢ."""

    def phi(x):
        m = len(images[0])
        return [sum(Fraction(xi) * u[k] for xi, u in zip(x, images, strict=True)) for k in range(m)]

    return phi


def is_linear_on(phi: Callable[[list], list], vs: Sequence[Vec], scalars: Sequence) -> bool:
    """Перевірка умов 1), 2) означення 1 на скінченному наборі векторів і скалярів."""
    for a, b in itertools.product(vs, repeat=2):
        if phi([x + y for x, y in zip(a, b, strict=True)]) != [
            x + y for x, y in zip(phi(list(a)), phi(list(b)), strict=True)
        ]:
            return False
    for lam, a in itertools.product(scalars, vs):
        if phi([lam * x for x in a]) != [lam * y for y in phi(list(a))]:
            return False
    return True


# ── образ, ядро, теореми 1–2 ─────────────────────────────────────────────────


def kernel_basis(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    return G.null_space([list(r) for r in a], p)


def image_basis(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """Базис Im φ — стовпці A, що проходять через ведучі елементи (теорема 1: dim Im φ = rk A)."""
    cols = G.transpose([list(r) for r in a])
    return [cols[j] for j in G.column_basis([list(r) for r in a], p)]


def rank_nullity(a: Sequence[Sequence], p: int | None = None) -> tuple[int, int]:
    """(dim Im φ, dim Ker φ); теорема 2: їх сума = n — кількість стовпців."""
    return G.rank([list(r) for r in a], p), len(kernel_basis(a, p))


def adapted_kernel_basis(
    a: Sequence[Sequence], p: int | None = None
) -> tuple[list[list], list[list]]:
    """Доведення теореми 2: базис Ker φ, доповнений e_(k+1), …, e_n до базису V; повертає
    (базис ядра, доповнення). Образи доповнення — базис Im φ."""
    ker = kernel_basis(a, p)
    n = len(a[0])
    full = B.extend_to_basis(ker, n, p)
    return ker, full[len(ker) :]


def preimage(
    a: Sequence[Sequence], b: Sequence, p: int | None = None
) -> tuple[list, list[list]] | None:
    """Повний прообраз b: частковий розв'язок + Ker φ (суміжний клас a + Ker φ); None, якщо b ∉ Im φ."""
    sol = G.solve([list(r) for r in a], list(b), p)
    if sol.case == "inconsistent":
        return None
    return sol.particular, sol.kernel


# ── приклади ─────────────────────────────────────────────────────────────────


def rotation(alpha: float) -> np.ndarray:
    """Матриця повороту (4)."""
    c, s = math.cos(alpha), math.sin(alpha)
    return np.array([[c, -s], [s, c]])


def projection_e3_matrix() -> list[list[int]]:
    """Приклад 5: ортогональна проєкція E³ → площина в базисах {e₁, e₂, e₃} і {e₁, e₂}."""
    return [[1, 0, 0], [0, 1, 0]]


def derivative_matrix(n: int) -> list[list[int]]:
    """d/dx на многочленах степеня ≤ n у базисі 1, x, …, xⁿ (у той самий простір): (n+1)×(n+1)."""
    a = [[0] * (n + 1) for _ in range(n + 1)]
    for j in range(1, n + 1):
        a[j - 1][j] = j
    return a


def exp_trig_derivative(a: float, b: float) -> np.ndarray:
    """d/dx на ⟨e^(ax)cos bx, e^(ax)sin bx⟩: (e^(ax)cos bx)' = a·c − b·s, (e^(ax)sin bx)' = b·c + a·s."""
    return np.array([[a, b], [-b, a]], dtype=float)


# ── приклад 8: тетраедр ──────────────────────────────────────────────────────

TETRA_VERTICES = ("A", "B", "C", "D")
TETRA_EDGES = tuple(itertools.combinations(range(4), 2))  # 6 ребер
TETRA_FACES = tuple(itertools.combinations(range(4), 3))  # 4 грані


def tetra_matrix() -> list[list[int]]:
    """φ: F(ребра) → F(грані), g(y) = Σ_(x ⊂ y) f(x): 4×6 матриця інцидентності грань–ребро."""
    return [[int(set(e) <= set(f)) for e in TETRA_EDGES] for f in TETRA_FACES]


def tetra_delta_preimage(face: int, p: int | None = None) -> list:
    """f з φ(f) = δ_грані (char K ≠ 2): −½ на ребрі від протилежної вершини до вершини v грані,
    ½ на двох ребрах грані через v, 0 на решті (рис. 5, а)."""
    sol = preimage(tetra_matrix(), [int(i == face) for i in range(4)], p)
    if sol is None:
        raise ValueError("δ ∉ Im φ")
    return sol[0]


def tetra_delta_explicit(face: int) -> list[Fraction]:
    fv = TETRA_FACES[face]
    apex = next(v for v in range(4) if v not in fv)
    v = fv[0]
    f = []
    for e in TETRA_EDGES:
        if set(e) == {apex, v}:
            f.append(Fraction(-1, 2))
        elif v in e and set(e) <= set(fv):
            f.append(Fraction(1, 2))
        else:
            f.append(Fraction(0))
    return f


def tetra_cycle_functions() -> list[list[int]]:
    """Знакозмінні ±1 на трьох гамільтонових 4-циклах K₄ — лежать у Ker φ (рис. 5, б)."""
    out = []
    for perm in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)):
        f = [0] * 6
        for k in range(4):
            e = tuple(sorted((perm[k], perm[(k + 1) % 4])))
            f[TETRA_EDGES.index(e)] = (-1) ** k
        out.append(f)
    return out


# ── задача: матриця інцидентності графа ──────────────────────────────────────


def incidence_matrix(n: int, edges: Sequence[tuple[int, int]]) -> list[list[int]]:
    """δ: F(V) → F(E), (δf)(u→v) = f(v) − f(u): |E|×|V|."""
    return [[(j == v) - (j == u) for j in range(n)] for u, v in edges]


def components(n: int, edges: Sequence[tuple[int, int]]) -> int:
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        parent[find(u)] = find(v)
    return len({find(x) for x in range(n)})


# ── задача 2 Вінберга і «вузьке горло» ───────────────────────────────────────


def product_rank_bounds(
    a: Sequence[Sequence], b: Sequence[Sequence], p: int | None = None
) -> tuple[int, int, int]:
    """(rk AB, rk A, rk B): rk AB ≤ min(rk A, rk B) — бо Im φψ ⊂ Im φ і dim φ(Im ψ) ≤ dim Im ψ."""
    ab = G.matmul(G.as_field(a, p), G.as_field(b, p), p)
    return G.rank(ab, p), G.rank([list(r) for r in a], p), G.rank([list(r) for r in b], p)


def bottleneck_rank(widths: Sequence[int], rng: np.random.Generator) -> tuple[int, int]:
    """Лінійна мережа без нелінійностей W_L…W₁ — одне лінійне відображення; його ранг ≤ min ширина."""
    mats = [rng.standard_normal((widths[i + 1], widths[i])) for i in range(len(widths) - 1)]
    prod = mats[0]
    for m in mats[1:]:
        prod = m @ prod
    return int(np.linalg.matrix_rank(prod)), min(widths)
