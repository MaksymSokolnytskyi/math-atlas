"""Міри Радона за Шварцем (гл. IV §2): міра — лінійна форма на неперервних функціях з компактним
носієм, неперервна на кожному 𝒞_K(X).

Тут — конкретні міри на прямій: атомарні Σ cᵥ δ_(aᵥ), з густиною p dx та їхні суми (IV, 2; 15).
Пробні функції φ ∈ 𝒞(ℝ) — кусково-афінні (`TestFn`): вузли й значення, поза [x₀, xₙ] нуль.
Головне — побудова Шварца функції-свідка (с. 441–449): |φ| ≤ 1, φ = 0 на кінцях K, і μ(φ) майже
дорівнює ‖μ‖_K; так перевіряємо формули (IV, 2; 7), (16) і ‖p dx‖_[a,b] = ∫|p|.
Окремо — дійсні й комплексні норми (виноска с. 451–452), векторні міри та міри на кривих у ℝ²
(механіка й фізика, с. 450).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

import numpy as np
from scipy import integrate

# ── Пробні функції ─────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class TestFn:
    """Кусково-афінна неперервна функція з компактним носієм ⊂ [xs[0], xs[-1]]."""

    xs: tuple
    vals: tuple

    def __post_init__(self):
        assert len(self.xs) == len(self.vals) >= 2
        assert all(a <= b for a, b in itertools.pairwise(self.xs)), "вузли не спадають"

    def __call__(self, x):
        x = np.asarray(x, dtype=float)
        v = np.asarray(self.vals)
        re = np.interp(x, self.xs, v.real, left=0.0, right=0.0)
        if np.iscomplexobj(v):
            return re + 1j * np.interp(x, self.xs, v.imag, left=0.0, right=0.0)
        return re

    @property
    def support(self) -> tuple[float, float]:
        return float(self.xs[0]), float(self.xs[-1])

    def sup_norm(self) -> float:
        return float(np.max(np.abs(self.vals)))

    def in_ck(self, a: float, b: float) -> bool:
        """φ ∈ 𝒞_[a,b](ℝ): носій у [a, b], тобто φ = 0 поза [a, b] — і тому φ(a) = φ(b) = 0."""
        return self.xs[0] >= a and self.xs[-1] <= b and self.vals[0] == 0 and self.vals[-1] == 0


def bump(a: float, b: float, height: complex = 1.0) -> TestFn:
    """«Шапочка»: 0 поза ]a, b[, лінійно до height у середині."""
    return TestFn((a, (a + b) / 2, b), (0.0, height, 0.0))


def plateau(a: float, b: float, delta: float, height: complex = 1.0) -> TestFn:
    """Трапеція: height на [a + δ, b − δ], лінійно до 0 на кінцях. При δ → 0 прямує до 1_[a,b]."""
    return TestFn((a, a + delta, b - delta, b), (0.0, height, height, 0.0))


# ── Міри на прямій ─────────────────────────────────────────────────────────────


def _quad(f: Callable, a: float, b: float, points: Sequence = ()) -> complex:
    """∫_a^b f — по шматках між точками зламу (на кожному f гладка, Гаусс — Кронрод точний)."""
    cuts = [a, *sorted({p for p in points if a < p < b}), b]
    re = im = 0.0
    for lo, hi in itertools.pairwise(cuts):
        if hi > lo:
            re += integrate.quad(lambda x: float(np.real(f(x))), lo, hi, limit=200)[0]
            im += integrate.quad(lambda x: float(np.imag(f(x))), lo, hi, limit=200)[0]
    return complex(re, im) if im else re


@dataclass(frozen=True)
class Measure:
    """μ = Σ cᵥ δ_(aᵥ) + p dx на ℝ (IV, 2; 15). Атомів скінченно або локально скінченно (тоді
    передаємо їх списком для потрібного компакта); густина p — локально інтегровна за Ріманом."""

    atoms: tuple = ()  # ((aᵥ, cᵥ), …)
    density: Callable | None = None
    kinks: tuple = ()  # точки розриву / зламу p — підказка для квадратури
    label: str = ""

    def __call__(self, phi: TestFn) -> complex:
        lo, hi = phi.support
        val = sum(c * phi(a) for a, c in self.atoms)
        if self.density is not None and hi > lo:
            val = val + _quad(lambda x: self.density(x) * phi(x), lo, hi, (*phi.xs, *self.kinks))
        return complex(val) if np.iscomplexobj(val) and np.imag(val) else float(np.real(val))

    def __add__(self, other: Measure) -> Measure:
        dens = (
            self.density
            if other.density is None
            else other.density
            if self.density is None
            else (lambda x, f=self.density, g=other.density: f(x) + g(x))
        )
        return Measure(self.atoms + other.atoms, dens, self.kinks + other.kinks)

    def __rmul__(self, k) -> Measure:
        dens = None if self.density is None else (lambda x, f=self.density: k * f(x))
        return Measure(tuple((a, k * c) for a, c in self.atoms), dens, self.kinks)

    def __sub__(self, other: Measure) -> Measure:
        return self + (-1) * other


def dirac(a: float, c: complex = 1.0) -> Measure:
    """δ_(a) (IV, 2; 5): одинична маса в точці a; c·δ_(a) — маса c."""
    return Measure(((a, c),))


def lebesgue(density: Callable | None = None, kinks: Sequence = ()) -> Measure:
    """dx або p dx (IV, 2; 12)."""
    return Measure((), density or (lambda x: 1.0), tuple(kinks))


def atomic(points: Sequence, coeffs: Sequence) -> Measure:
    """Σ cᵥ δ_(aᵥ) (IV, 2; 6)."""
    return Measure(tuple(zip(points, coeffs, strict=True)))


def riemann_measure(a: float, b: float, n: int) -> Measure:
    """Сума Коші — Рімана як атомарна міра: Σ (b − a)/n · δ_(a + k(b − a)/n), k = 0..n−1."""
    h = (b - a) / n
    return atomic([a + k * h for k in range(n)], [h] * n)


def norm_formula(mu: Measure, a: float, b: float, interior: bool = True) -> float:
    """Права частина (IV, 2; 16) для компакта K = [a, b]: Σ|cᵥ| + ∫_K |p|.

    interior=True — атоми лише у внутрішності K (приклад 1 с. 448: φ ∈ 𝒞_K обнуляється на межі).
    """
    s = sum(abs(c) for x, c in mu.atoms if (a < x < b if interior else a <= x <= b))
    if mu.density is not None:
        s += _quad(lambda x: abs(mu.density(x)), a, b, mu.kinks).real
    return float(s)


def _unit(z) -> complex:
    """z̄/|z| (з нулем для z = 0): тоді z · (z̄/|z|) = |z|."""
    return 0.0 if z == 0 else np.conj(z) / abs(z)


def norm_witness(mu: Measure, a: float, b: float, n: int = 400, shrink: float = 0.02) -> TestFn:
    """Функція-свідок з доведення (IV, 2; 16) — у варіанті с. 449 для 𝒞_[a,b](ℝ).

    1. Ступінчаста q ≈ p: значення p у серединах n рівних частин [a, b] (16₂).
    2. На внутрішній частині кожного інтервалу [dᵢ, d_{i+1}] (відступ shrink · довжина від кінців)
       φ = q̄ᵢ/|qᵢ| (16₃).
    3. У точках атомів φ(aᵥ) = c̄ᵥ/|cᵥ| — атоми додаються до точок розбиття.
    4. Між цими шматками φ афінна; φ(a) = φ(b) = 0. Тоді |φ| ≤ 1 (опуклі комбінації точок круга).
    """
    atoms = [(x, c) for x, c in mu.atoms if a < x < b]
    tol = 1e-9 * (b - a)
    grid = [c for c in np.linspace(a, b, n + 1).tolist() if all(abs(c - x) > tol for x, _ in atoms)]
    cuts = sorted({a, b, *grid, *(x for x, _ in atoms)})  # атом не зливається з точкою сітки
    amap = dict(atoms)
    nodes: list[tuple[float, complex]] = [(a, 0.0)]
    for lo, hi in itertools.pairwise(cuts):
        if lo in amap:
            nodes.append((lo, _unit(amap[lo])))
        if mu.density is not None:
            m = mu.density((lo + hi) / 2)
            d = shrink * (hi - lo)
            nodes += [(lo + d, _unit(m)), (hi - d, _unit(m))]
    nodes.append((b, 0.0))
    xs, vs = zip(*nodes, strict=True)
    vs = np.array(vs)
    return TestFn(tuple(xs), tuple(vs if np.iscomplexobj(vs) and np.any(vs.imag) else vs.real))


# ── Дійсна й комплексна норми (виноска с. 451–452) ────────────────────────────


def atomic_norm_complex(coeffs: Sequence) -> float:
    """Норма Σ cᵥ δ_(aᵥ) (різні aᵥ) на комплексних φ з |φ| ≤ 1: Σ|cᵥ| (IV, 2; 7)."""
    return float(sum(abs(c) for c in coeffs))


def atomic_norm_real(coeffs: Sequence) -> float:
    """Та сама міра, але лише на дійсних φ, |φ| ≤ 1: sup |Σ cᵥ tᵥ| по tᵥ ∈ [−1, 1].

    |Σ cᵥ tᵥ| опукла по t, тож максимум — у вершині куба {±1}ⁿ.
    """
    cs = np.asarray(coeffs, dtype=complex)
    return float(max(abs(np.dot(cs, s)) for s in itertools.product((-1, 1), repeat=len(cs))))


# ── Векторні міри ─────────────────────────────────────────────────────────────


def vector_density_apply(p: Callable, phi: TestFn, kinks: Sequence = ()) -> np.ndarray:
    """μ⃗(φ) = ∫ p⃗(x) φ(x) dx ∈ ℝᵈ — векторна міра з густиною (с. 451)."""
    lo, hi = phi.support
    d = len(np.atleast_1d(p((lo + hi) / 2)))
    return np.array(
        [
            _quad(lambda x, i=i: float(np.atleast_1d(p(x))[i] * phi(x)), lo, hi, (*phi.xs, *kinks))
            for i in range(d)
        ]
    )


def vector_total_variation(p: Callable, a: float, b: float) -> float:
    """Верхня оцінка Шварца ‖p⃗ dx‖_[a,b] ≤ ∫ ‖p⃗(x)‖ dx."""
    return integrate.quad(lambda x: float(np.linalg.norm(p(x))), a, b, limit=800)[0]


def vector_semivariation_2d(p: Callable, a: float, b: float, n_dirs: int = 720) -> float:
    """Справжня норма ℝ²-значної міри p⃗ dx на дійсних φ, |φ| ≤ 1:
    sup_φ ‖∫ φ p⃗‖ = sup_{|u|=1} sup_φ ⟨∫ φ p⃗, u⟩ = sup_u ∫ |⟨p⃗, u⟩| dx (φ = sgn⟨p⃗, u⟩)."""
    best = 0.0
    for th in np.linspace(0, np.pi, n_dirs, endpoint=False):
        u = np.array([math.cos(th), math.sin(th)])
        best = max(
            best, integrate.quad(lambda x, u=u: abs(float(np.dot(p(x), u))), a, b, limit=800)[0]
        )
    return best


# ── Механіка й фізика: міри на кривих у ℝ² (с. 450) ──────────────────────────


@dataclass(frozen=True)
class CurveMeasure:
    """p ds на кривій γ: [t₀, t₁] → ℝ² (IV, 2; 21): φ ↦ ∫ φ(γ(t)) p(γ(t)) |γ′(t)| dt."""

    gamma: Callable
    dgamma: Callable
    p: Callable
    t0: float
    t1: float
    atoms: tuple = field(default=())  # точкові маси ((x, y), m)

    def __call__(self, phi: Callable) -> float:
        line = integrate.quad(
            lambda t: (
                phi(self.gamma(t)) * self.p(self.gamma(t)) * float(np.linalg.norm(self.dgamma(t)))
            ),
            self.t0,
            self.t1,
            limit=800,
        )[0]
        return line + sum(m * phi(np.asarray(x)) for x, m in self.atoms)

    def mass(self) -> float:
        return self(lambda x: 1.0)

    def centre(self) -> np.ndarray:
        m = self.mass()
        return np.array([self(lambda x: x[0]), self(lambda x: x[1])]) / m


def circle(r: float = 1.0, centre=(0.0, 0.0)):
    cx, cy = centre
    return (
        lambda t: np.array([cx + r * math.cos(t), cy + r * math.sin(t)]),
        lambda t: np.array([-r * math.sin(t), r * math.cos(t)]),
    )


def log_potential(mu: CurveMeasure, y) -> float:
    """Логарифмічний потенціал на площині U(y) = ∫ ln(1/|x − y|) dμ(x) (y поза носієм)."""
    y = np.asarray(y, dtype=float)
    return mu(lambda x: -math.log(float(np.linalg.norm(np.asarray(x) - y))))


# ── Частина 3: носій міри, продовження на некомпактні носії, склеювання (с. 465–476) ──


def apply_fn(mu: Measure, f: Callable, lo: float, hi: float, points: Sequence = ()) -> complex:
    """μ(f) для неперервної f з носієм у [lo, hi] (f — довільна функція numpy, не лише TestFn)."""
    val = sum(c * f(a) for a, c in mu.atoms if lo <= a <= hi)
    if mu.density is not None and hi > lo:
        pts = [p for p in (*points, *mu.kinks) if lo < p < hi]
        val = val + _quad(lambda x: mu.density(x) * f(x), lo, hi, pts)
    v = complex(val)
    return v if v.imag else v.real


def smooth_step(t):
    """Гладкий перехід: 0 при t ≤ 0, 1 при t ≥ 1 (як smoothTransition у mathlib)."""
    t = np.asarray(t, dtype=float)

    def e(z):
        return np.where(z > 0, np.exp(-1.0 / np.maximum(z, 1e-300)), 0.0)

    return e(t) / (e(t) + e(1 - t))


def cutoff(lo: float, hi: float, delta: float) -> Callable:
    """α ∈ 𝒞(ℝ), 0 ≤ α ≤ 1, α = 1 на [lo, hi], носій у [lo − δ, hi + δ] (наслідок 1 теореми 11)."""

    def alpha(x):
        x = np.asarray(x, dtype=float)
        return smooth_step((x - (lo - delta)) / delta) * smooth_step(((hi + delta) - x) / delta)

    return alpha


def extend_apply(
    mu: Measure, phi: Callable, k: tuple[float, float], delta: float, points: Sequence = ()
) -> complex:
    """(IV, 2; 33): μ(φ) = μ(αφ), де α = 1 в околі компакта K = supp μ ∩ supp φ.

    Від вибору α (тут — від δ) результат не залежить (теорема 16)."""
    alpha = cutoff(k[0], k[1], delta)
    return apply_fn(mu, lambda x: alpha(x) * phi(x), k[0] - delta, k[1] + delta, points)


def tent(a: float, r: float, height: float = 1.0) -> TestFn:
    """Шапочка леми 1 на прямій: F(|x − a|)/η, носій [a − r, a + r], значення height в a."""
    return TestFn((a - r, a, a + r), (0.0, height, 0.0))


def recover_atoms(mu: Measure, points: Sequence[float], r: float) -> list[complex]:
    """Наслідок теореми 13₂: якщо supp μ ⊂ {a₁, …, aₙ}, то cᵢ = μ(θᵢ), θᵢ(aⱼ) = δᵢⱼ (IV, 2; 27₃).

    θᵢ — шапочки радіуса r, менше за половину відстані між точками."""
    return [mu(tent(a, r)) for a in points]


def atom_witness(
    atoms: Sequence[tuple[float, complex]], j: int, outer_r: float
) -> tuple[TestFn, float]:
    """Доведення прикладу 1 (с. 469): точка aⱼ з cⱼ ≠ 0 лежить у носії Σ cᵥδ_(aᵥ).

    Беремо скінченне J з Σ_{ν∉J} |cᵥ| ≤ ½|cⱼ| (28), радіус ω, що відокремлює aⱼ від інших
    точок з J, і шапочку φ, φ(aⱼ) = 1, з носієм в ω ∩ ]aⱼ − outer_r, aⱼ + outer_r[.
    Повертає (φ, нижня оцінка ½|cⱼ|) — тоді |μ(φ)| ≥ ½|cⱼ| (29).
    """
    aj, cj = atoms[j]
    order = sorted(range(len(atoms)), key=lambda i: -abs(atoms[i][1]))
    tail = sum(abs(c) for _, c in atoms)
    big: list[int] = []
    for i in order:
        if tail - sum(abs(atoms[k][1]) for k in big) <= abs(cj) / 2:
            break
        big.append(i)
    if j not in big:
        big.append(j)
    others = [abs(atoms[i][0] - aj) for i in big if i != j]
    r = min([outer_r, *others]) / 2 if others else outer_r
    return tent(aj, r), abs(cj) / 2


def glue_measures(
    local: Sequence[tuple[tuple[float, float], Measure]], phi: Callable, lo: float, hi: float
) -> complex:
    """Теорема 17, (IV, 2; 33₃): μ(φ) = Σ μᵢ(αᵢφ), (αᵢ) — розбиття одиниці для ]aᵢ, bᵢ[.

    μᵢ задана на Ωᵢ = ]aᵢ, bᵢ[; φ має носій у [lo, hi]."""
    from mathkit.core.partition_unity import Partition

    part = Partition(tuple(iv for iv, _ in local))
    total = 0.0
    for i, ((a, b), mu_i) in enumerate(local):

        def piece(x, i=i):
            x = np.asarray(x, dtype=float)
            return part.alphas(np.atleast_1d(x))[i].reshape(np.shape(x)) * phi(x)

        total = total + apply_fn(mu_i, piece, max(lo, a), min(hi, b))
    return total


# ── Частина 4: комплексні, дійсні, додатні міри; решітка мір (с. 476–489) ──────


def conj_measure(mu: Measure) -> Measure:
    """(IV, 2; 35), (40): μ̄(φ) = conj μ(φ̄); для μ = Σcδ + p dx — це Σc̄δ + p̄ dx."""
    dens = None if mu.density is None else (lambda x, f=mu.density: np.conj(f(x)))
    return Measure(tuple((a, np.conj(c)) for a, c in mu.atoms), dens, mu.kinks)


def re_im_parts(mu: Measure) -> tuple[Measure, Measure]:
    """(IV, 2; 38): μ₁ = (μ + μ̄)/2, μ₂ = (μ − μ̄)/2i — дійсні міри, μ = μ₁ + iμ₂."""
    mb = conj_measure(mu)
    return 0.5 * (mu + mb), (-0.5j) * (mu - mb)


def _real_density(f):
    return lambda x: np.real(f(x))


def jordan(mu: Measure) -> tuple[Measure, Measure]:
    """μ⁺ = sup(μ, 0), μ⁻ = sup(−μ, 0) для дійсної μ = Σcδ + p dx з неперервною p:
    μ⁺ = Σc⁺δ + p⁺dx, μ⁻ = Σc⁻δ + p⁻dx (теорема 18)."""
    pos_atoms = tuple((a, max(float(np.real(c)), 0.0)) for a, c in mu.atoms if np.real(c) > 0)
    neg_atoms = tuple((a, max(-float(np.real(c)), 0.0)) for a, c in mu.atoms if np.real(c) < 0)
    if mu.density is None:
        return Measure(pos_atoms), Measure(neg_atoms)
    p = _real_density(mu.density)
    return (
        Measure(pos_atoms, lambda x: np.maximum(p(x), 0.0), mu.kinks),
        Measure(neg_atoms, lambda x: np.maximum(-p(x), 0.0), mu.kinks),
    )


def abs_measure(mu: Measure) -> Measure:
    """|μ| = μ⁺ + μ⁻ (теорема 18)."""
    mp, mm = jordan(mu)
    return mp + mm


def plus_witness(mu: Measure, phi: Callable, n: float, r: float) -> Callable:
    """Неперервна ψ, 0 ≤ ψ ≤ φ, з μ(ψ) → μ⁺(φ) при n → ∞, r → 0 (формула (41)):
    ψ = φ·min(1, clip(n·p, 0, 1) + Σ_{c>0} намет(a, r))·Π_{c<0}(1 − намет(a, r))."""
    pos = [a for a, c in mu.atoms if np.real(c) > 0]
    neg = [a for a, c in mu.atoms if np.real(c) < 0]

    def psi(x):
        x = np.asarray(x, dtype=float)
        dens = 0.0 if mu.density is None else np.clip(n * np.real(mu.density(x)), 0.0, 1.0)
        bump_pos = sum((np.maximum(0.0, 1 - np.abs(x - a) / r) for a in pos), np.zeros_like(x))
        g = np.minimum(1.0, dens + bump_pos)
        for a in neg:
            g = g * (1 - np.maximum(0.0, 1 - np.abs(x - a) / r))
        return phi(x) * g

    return psi


def sup_family_density(densities: Sequence[Callable]) -> Callable:
    """Супремум скінченного сімейства мір pᵢ dx з неперервними pᵢ — це (max pᵢ) dx."""
    return lambda x: np.max(np.stack([np.asarray(p(x), dtype=float) for p in densities]), axis=0)
