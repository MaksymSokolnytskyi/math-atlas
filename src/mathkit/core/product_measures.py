"""Тензорний добуток мір Радона і кратні інтеграли (Шварц, гл. IV §8): розкладні функції u ⊗ v,
теорема густини 74 (розбиття одиниці ⇔ кусково-білінійна інтерполяція), побудова μ ⊗ ν
повторним інтегруванням (теорема 75), перестановка порядку (IV, 8; 16), атомарні добутки
(IV, 8; 17–18), оцінка норми (IV, 8; 13), носій A × B (теорема 76); контрприклад до перестановки
без компактного носія, найкраще розкладне наближення (SVD); теореми Фубіні — Лебега і Фубіні — Фату:
повторні інтеграли, неінтегровний контрприклад і подвійний ряд, Фрулані, Кавальєрі, нуль-міра графіка;
теорема 79, міра прямокутника, кратні інтеграли й об'єми, теорема Вейєрштрасса в ℝ² через ядро Ландау."""

from __future__ import annotations

import itertools
from collections.abc import Callable, Sequence

import numpy as np
from scipy import integrate

from mathkit.core import radon as R

# ── Розкладні функції ─────────────────────────────────────────────────────────────────


def tensor(u: Callable, v: Callable) -> Callable:
    """(u ⊗ v)(x, y) = u(x)·v(y) (IV, 8; 2)."""
    return lambda x, y: u(x) * v(y)


def support_box(phi: Callable, xs, ys, tol: float = 1e-12) -> tuple[float, float, float, float]:
    """Опукла оболонка носія φ на сітці: (x_min, x_max, y_min, y_max) множини {φ ≠ 0}."""
    gx, gy = np.meshgrid(np.asarray(xs, float), np.asarray(ys, float), indexing="ij")
    nz = np.abs(phi(gx, gy)) > tol
    if not nz.any():
        return (np.nan,) * 4
    return gx[nz].min(), gx[nz].max(), gy[nz].min(), gy[nz].max()


# ── Теорема 74: густина Γ_{H×K} — розбиття одиниці ───────────────────────────────────


def tent_partition(grid) -> list[Callable]:
    """Розбиття одиниці на [grid₀, grid_N] «шапочками» αᵢ з вершинами в вузлах (Σαᵢ = 1 на відрізку,
    supp αᵢ ⊂ [grid_{i−1}, grid_{i+1}])."""
    g = np.asarray(grid, float)
    out = []
    for i in range(len(g)):
        vals = np.zeros(len(g))
        vals[i] = 1.0
        out.append(lambda x, vals=vals: np.interp(x, g, vals, left=0.0, right=0.0))
    return out


def partition_approx(phi: Callable, xgrid, ygrid) -> Callable:
    """Φ(x, y) = Σᵢⱼ αᵢ(x) βⱼ(y) φ(xᵢ, yⱼ) (IV, 8; 7) — сума len(xgrid)·len(ygrid) розкладних
    функцій. Для шапочок це кусково-білінійна інтерполяція φ."""
    alphas, betas = tent_partition(xgrid), tent_partition(ygrid)
    vals = phi(*np.meshgrid(np.asarray(xgrid, float), np.asarray(ygrid, float), indexing="ij"))

    def big_phi(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        a = np.array([al(x) for al in alphas])  # (I, …)
        b = np.array([be(y) for be in betas])  # (J, …)
        return np.einsum("i...,ij,j...->...", a, vals, b)

    return big_phi


def sup_error(f: Callable, g: Callable, box, n: int = 161) -> float:
    xs = np.linspace(box[0], box[1], n)
    ys = np.linspace(box[2], box[3], n)
    gx, gy = np.meshgrid(xs, ys, indexing="ij")
    return float(np.max(np.abs(f(gx, gy) - g(gx, gy))))


def modulus_of_continuity(phi: Callable, box, eta: float, n: int = 121) -> float:
    """ω(η) = sup{|φ(x′, y′) − φ(x″, y″)| : |x′ − x″| ≤ η, |y′ − y″| ≤ η} (оцінка на сітці)."""
    xs = np.linspace(box[0], box[1], n)
    ys = np.linspace(box[2], box[3], n)
    gx, gy = np.meshgrid(xs, ys, indexing="ij")
    base = phi(gx, gy)
    worst = 0.0
    for dx in np.linspace(-eta, eta, 5):
        for dy in np.linspace(-eta, eta, 5):
            worst = max(worst, float(np.max(np.abs(phi(gx + dx, gy + dy) - base))))
    return worst


# ── Теорема 75: побудова λ = μ ⊗ ν повторним інтегруванням ───────────────────────────


def partial_integral(
    nu: R.Measure, phi: Callable, x: float, ylim, points: Sequence = ()
) -> complex:
    """ψ(x) = ∫ φ(x, y) dν(y) (IV, 8; 9)."""
    return R.apply_fn(nu, lambda y: phi(x, y), ylim[0], ylim[1], points)


def tensor_apply(
    mu: R.Measure,
    nu: R.Measure,
    phi: Callable,
    xlim,
    ylim,
    order: str = "y-first",
    points: Sequence = (),
) -> complex:
    """(μ ⊗ ν)(φ) = ∫[∫φ(x, y) dν(y)] dμ(x) (IV, 8; 10) або в іншому порядку (IV, 8; 15).
    φ — неперервна з носієм у xlim × ylim."""
    if order == "y-first":
        return R.apply_fn(mu, lambda x: partial_integral(nu, phi, x, ylim, points), *xlim, points)
    return R.apply_fn(
        nu, lambda y: R.apply_fn(mu, lambda x: phi(x, y), *xlim, points), *ylim, points
    )


def tensor_atoms(mu: R.Measure, nu: R.Measure) -> tuple:
    """Σcᵢδ_(aᵢ) ⊗ Σdⱼδ_(bⱼ) = Σ cᵢdⱼ δ_(aᵢ, bⱼ) (IV, 8; 18)."""
    return tuple(((a, b), c * d) for a, c in mu.atoms for b, d in nu.atoms)


def apply_atoms2(atoms, phi: Callable) -> complex:
    val = sum(c * phi(a, b) for (a, b), c in atoms)
    v = complex(val)
    return v if v.imag else v.real


def atomic_support(mu: R.Measure, tol: float = 0.0) -> set:
    """Носій атомарної міри — множина атомів з ненульовою масою (замкнена: атомів скінченно)."""
    return {a for a, c in mu.atoms if abs(c) > tol}


def total_mass_abs(mu: R.Measure, lo: float, hi: float) -> float:
    """‖μ‖_[lo,hi] для μ = Σcδ + p dx: Σ|c| + ∫|p| (норма на 𝒞_K, теорема §04.02)."""
    val = sum(abs(c) for a, c in mu.atoms if lo <= a <= hi)
    if mu.density is not None:
        val += integrate.quad(lambda x: abs(mu.density(x)), lo, hi, limit=200)[0]
    return float(val)


# ── Контрприклад: без компактного носія порядок інтегрування важливий ─────────────────


def fubini_counter_f(x, y):
    """f(x, y) = (x² − y²)/(x² + y²)² на ]0, 1]² — неперервна, але не інтегровна на квадраті."""
    return (x**2 - y**2) / (x**2 + y**2) ** 2


def fubini_counter_inner_y(x: float) -> float:
    """∫₀¹ f(x, y) dy = 1/(1 + x²) (первісна y/(x² + y²))."""
    return 1.0 / (1.0 + x**2)


def fubini_counter_iterated() -> tuple[float, float]:
    """(∫dx∫f dy, ∫dy∫f dx) = (π/4, −π/4)."""
    a = integrate.quad(fubini_counter_inner_y, 0, 1)[0]
    return a, -a


# ── Найкраще розкладне наближення (SVD) ─────────────────────────────────────────────


def separable_svd(phi: Callable, xs, ys) -> np.ndarray:
    """Сингулярні числа матриці φ(xᵢ, yⱼ): найкраща сума r розкладних функцій на сітці має
    похибку σ_{r+1} у спектральній нормі (Еккарт — Янг)."""
    gx, gy = np.meshgrid(np.asarray(xs, float), np.asarray(ys, float), indexing="ij")
    return np.linalg.svd(phi(gx, gy), compute_uv=False)


def separable_rank_r(phi: Callable, xs, ys, r: int) -> np.ndarray:
    """Матриця найкращого rank-r наближення φ на сітці: Σ_{k<r} σₖ uₖ ⊗ vₖ."""
    gx, gy = np.meshgrid(np.asarray(xs, float), np.asarray(ys, float), indexing="ij")
    u, s, vt = np.linalg.svd(phi(gx, gy))
    return (u[:, :r] * s[:r]) @ vt[:r]


# ── Приклади мір на ℝ² ──────────────────────────────────────────────────────────────


def gaussian(x, s: float = 1.0):
    return np.exp(-(np.asarray(x, float) ** 2) / (2 * s * s)) / (s * np.sqrt(2 * np.pi))


def laplace(x, b: float = 1.0):
    return np.exp(-np.abs(np.asarray(x, float)) / b) / (2 * b)


def isotropy_defect(density1d: Callable, r: float = 1.5, n: int = 64) -> float:
    """Розкид p(x)p(y) на колі радіуса r: 0 ⇔ добуток інваріантний щодо поворотів (лише Гаусс)."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    vals = density1d(r * np.cos(t)) * density1d(r * np.sin(t))
    return float(vals.max() - vals.min())


# ── Частина 2: Фубіні — Лебег і Фубіні — Фату (с. 664–673) ─────────────────────────────


def iterated(f: Callable, xlim, ylim, order: str = "y-first") -> float:
    """Повторний інтеграл за мірою Лебега: ∫dx∫f dy ("y-first") або ∫dy∫f dx; межі можуть бути
    нескінченними. f — скалярна (векторну інтегруємо покомпонентно)."""
    if order == "y-first":
        return integrate.quad(
            lambda x: integrate.quad(lambda y: f(x, y), *ylim, limit=200)[0], *xlim, limit=200
        )[0]
    return integrate.quad(
        lambda y: integrate.quad(lambda x: f(x, y), *xlim, limit=200)[0], *ylim, limit=200
    )[0]


def polar_abs_mass(eps: float) -> float:
    """∫∫|f| по чверті кільця ε < r < 1 для f = (x² − y²)/(x² + y²)²: |f| = |cos 2θ|/r²,
    ∫₀^{π/2}|cos 2θ|dθ = 1, тож маса = ln(1/ε) → ∞ (f не інтегровна, (IV, 8; 26))."""
    return float(np.log(1.0 / eps))


def double_series_counter(n: int) -> np.ndarray:
    """Дискретний аналог (IV, 8; 26) для лічильних мір на ℕ × ℕ: aᵢᵢ = 1, aᵢ,ᵢ₊₁ = −1. Суми рядків
    — 0, суми стовпців — (1, 0, 0, …): повторні суми 0 і 1. Тут Σ|aᵢⱼ| = ∞."""
    a = np.zeros((n, n + 1))
    for i in range(n):
        a[i, i] = 1.0
        a[i, i + 1] = -1.0
    return a


def frullani(a: float, b: float) -> tuple[float, float]:
    """∫₀^∞ (e^{−ax} − e^{−bx})/x dx двома способами: прямо і як ∫_a^b dy ∫₀^∞ e^{−xy} dx = ln(b/a)
    (Фубіні — Фату для e^{−xy} ≥ 0)."""
    direct = integrate.quad(lambda x: (np.exp(-a * x) - np.exp(-b * x)) / x, 0, np.inf, limit=200)[
        0
    ]
    return direct, float(np.log(b / a))


def cavalieri(section_measure: Callable, lo: float, hi: float) -> float:
    """(IV, 8; 35₂): (μ ⊗ ν)(A) = ∫ ν(A(x)) dμ(x) для μ = dx."""
    return integrate.quad(section_measure, lo, hi, limit=200)[0]


def graph_cover_area(f: Callable, lo: float, hi: float, n: int) -> float:
    """Покриття графіка неперервної f n прямокутниками [xₖ, xₖ₊₁] × [min, max]: сумарна площа
    ≤ (hi − lo)·ω((hi − lo)/n) → 0 — графік має нульову міру (наслідок 3: перерізи — точки)."""
    xs = np.linspace(lo, hi, n + 1)
    total = 0.0
    for a, b in itertools.pairwise(xs):
        t = np.linspace(a, b, 50)
        v = f(t)
        total += (b - a) * (v.max() - v.min())
    return float(total)


def laplace_gaussian_trick() -> tuple[float, float]:
    """I = ∫₀^∞ e^{−x²}dx: I² = ∫₀^∞∫₀^∞ x e^{−x²(1+s²)} ds dx (заміна y = xs) =
    ∫₀^∞ ds/(2(1 + s²)) = π/4. Повертає (I², π/4)."""
    i_val = integrate.quad(lambda x: np.exp(-(x**2)), 0, np.inf)[0]
    swapped = integrate.quad(lambda s: 1 / (2 * (1 + s * s)), 0, np.inf)[0]
    return i_val**2, swapped


# ── Частина 3: f(x)g(y), кратні інтеграли, широка збіжність, Вейєрштрасс у ℝⁿ (с. 673–682) ──


def product_integral(f: Callable, g: Callable, xlim, ylim) -> tuple[float, float]:
    """(IV, 8; 37): ∫∫f(x)g(y) dx dy двовимірною квадратурою і як (∫f)(∫g)."""
    double = integrate.dblquad(lambda y, x: f(x) * g(y), *xlim, *ylim, epsabs=1e-11)[0]
    single = integrate.quad(f, *xlim, limit=200)[0] * integrate.quad(g, *ylim, limit=200)[0]
    return double, single


def null_strip_cover(eps: float, k_max: int) -> float:
    """Лема с. 674 для A = {0}, μ = dx, Y = ℝ з ν = dy (ν(Y) = ∞): смуги
    [−δₖ, δₖ] × ([k − 1, k] ∪ [−k, −k + 1]), δₖ = ε·2^{−k−3}, покривають {0} × [−k_max, k_max]
    сумарною площею < ε/2."""
    return float(sum(2 * (2 * eps * 2.0 ** (-k - 3)) for k in range(1, k_max + 1)))


def rectangle_measure(mu_a: float, nu_b: float) -> float:
    """(IV, 8; 45): (μ ⊗ ν)(A × B) = μ(A)ν(B) з умовою 0·∞ = 0."""
    if mu_a == 0 or nu_b == 0:
        return 0.0
    return float(mu_a * nu_b)


def triple_orders(f: Callable, box) -> dict:
    """(IV, 8; 48)–(50): ∫∫∫f по паралелепіпеду трьома способами (повторні в різному порядку)."""
    (x0, x1), (y0, y1), (z0, z1) = box
    out = {}
    out["xyz"] = integrate.tplquad(lambda z, y, x: f(x, y, z), x0, x1, y0, y1, z0, z1)[0]
    out["zxy"] = integrate.tplquad(lambda y, x, z: f(x, y, z), z0, z1, x0, x1, y0, y1)[0]
    out["yzx"] = integrate.tplquad(lambda x, z, y: f(x, y, z), y0, y1, z0, z1, x0, x1)[0]
    return out


def volume_by_slices(area: Callable, lo: float, hi: float) -> float:
    """(IV, 8; 51): V = ∫S(z)dz."""
    return integrate.quad(area, lo, hi, limit=200)[0]


def volume_by_sticks(length: Callable, xlim, ylim) -> float:
    """(IV, 8; 53): V = ∫∫l(x, y)dx dy, l — довжина вертикального перерізу."""
    return integrate.dblquad(lambda y, x: length(x, y), *xlim, *ylim, epsabs=1e-10)[0]


def landau_coeffs(n: int, e: float) -> np.ndarray:
    """Коефіцієнти многочлена Ландау Pₙ(t) = e/√(2π)·(1 − e²t²/(2n))ⁿ за зростанням степенів."""
    base = np.polynomial.polynomial.Polynomial([1.0, 0.0, -(e**2) / (2 * n)]) ** n
    return e / np.sqrt(2 * np.pi) * base.coef


def weierstrass_2d(g_grid: np.ndarray, ts: np.ndarray, n: int, e: float) -> np.ndarray:
    """Теорема 80₂, (IV, 8; 55)–(56) у ℝ²: Q(x, y) = ∫∫g(t, s)Pₙ(x − t)Pₙ(y − s)dt ds — многочлен.
    g задана на сітці ts × ts (носій усередині); повертає матрицю коефіцієнтів d[q, r] при xᵠyʳ.
    Pₙ(x − t) = Σₖ aₖ(x − t)ᵏ = Σ_q x^q Σ_{k≥q} aₖ C(k, q)(−t)^{k−q}."""
    from math import comb

    a = landau_coeffs(n, e)
    deg = len(a) - 1
    h = ts[1] - ts[0]
    # B[q, i] = Σ_{k≥q} aₖ C(k, q)(−tᵢ)^{k−q}: Pₙ(x − tᵢ) = Σ_q B[q, i] x^q
    b = np.zeros((deg + 1, len(ts)))
    for q in range(deg + 1):
        for k in range(q, deg + 1):
            if a[k] != 0.0:
                b[q] += a[k] * comb(k, q) * (-ts) ** (k - q)
    return b @ g_grid @ b.T * h * h


def poly2_eval(d: np.ndarray, x, y) -> np.ndarray:
    """Σ d[q, r] xᵠ yʳ."""
    return np.polynomial.polynomial.polyval2d(x, y, d)


def convolve_2d_direct(
    g_grid: np.ndarray, ts: np.ndarray, n: int, e: float, x: float, y: float
) -> float:
    """Та сама згортка прямою квадратурою — для перевірки, що (56) справді її многочленний запис."""
    from mathkit.core.narrow_convergence import landau_poly

    h = ts[1] - ts[0]
    px = landau_poly(x - ts, n, e)
    py = landau_poly(y - ts, n, e)
    return float(px @ g_grid @ py * h * h)
