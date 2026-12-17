"""Множення міри на функцію за Шварцем (гл. IV §5): pμ, щільності, теореми Лебега — Нікодима
(52–54), розклад Лебега ν = ν₁ + ν₂, абсолютна неперервність (наслідки 3–4); частина 2 —
∫ B(dμ⃗, f⃗) за мірою з базою (54₂), сума мір (54₃), двоїстість Lᵖ–L^{p′} (54₄).

Три моделі мір:
- ``radon.Measure`` на прямій (атоми + густина): добуток pμ для неперервної p (IV, 5; 1)–(5);
- атомарні міри на скінченній множині — словники ``{точка: вага}``; тут теорему Лебега — Нікодима
  видно повністю: щільність — відношення ваг, сингулярна частина — атоми, де μ = 0, а побудова
  Шварца через множини Гана (с. 596–598) обчислюється дослівно;
- міри ``g dx`` на відрізку з явною густиною g: сходинки pₙ = ⌊2ⁿg⌋/2ⁿ, inf(ν, n dx) = min(g, n) dx,
  ε–δ (наслідок 3).
Векторні щільності на ℝ² — для найменшої абсолютної мажоранти ‖p⃗‖μ і нерівності (IV, 5; 7₂).
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Sequence

import numpy as np
from scipy import integrate

from mathkit.core import measure_sets as ms
from mathkit.core.radon import Measure, vector_semivariation_2d

# ── pμ для неперервної p (с. 590–591) ─────────────────────────────────────────


def multiply(p: Callable, mu: Measure) -> Measure:
    """pμ: (pμ)(φ) = μ(pφ) (IV, 5; 1). Атом c·δ_a стає c·p(a)·δ_a (IV, 5; 4), густина q — pq."""
    atoms = tuple((a, p(a) * c) for a, c in mu.atoms)
    dens = None if mu.density is None else (lambda x, q=mu.density: p(x) * q(x))
    return Measure(atoms, dens, mu.kinks)


def atom_support(mu: Measure, tol: float = 0.0) -> set:
    """Точки атомів з ненульовою масою — носій атомарної частини."""
    return {a for a, c in mu.atoms if abs(c) > tol}


# ── атомарні міри: Лебег — Нікодим і розклад Лебега ───────────────────────────


def has_base(nu: dict, mu: dict, tol: float = 0.0) -> bool:
    """ν має базу μ ⇔ кожна μ-нульова множина ν-нульова (1°); для атомів — поточково."""
    return all(abs(c) <= tol for x, c in nu.items() if mu.get(x, 0.0) <= tol)


def lebesgue_decomposition(nu: dict, mu: dict) -> tuple[dict, dict, dict]:
    """Наслідки 1–2: ν = pμ + ν₂. Повертає (p, ν₁ = pμ, ν₂): p = ν/μ на {μ > 0}, ν₂ — решта."""
    p = {x: nu.get(x, 0.0) / m for x, m in mu.items() if m > 0}
    nu1 = {x: p[x] * mu[x] for x in p}
    nu2 = {x: c for x, c in nu.items() if mu.get(x, 0.0) <= 0 and c != 0}
    return p, nu1, nu2


def product_atomic(p: dict, mu: dict) -> dict:
    """pμ для атомарної μ: вага p(x)·μ({x})."""
    return {x: p.get(x, 0.0) * m for x, m in mu.items()}


def inf_n(nu: dict, mu: dict, n: float) -> dict:
    """inf(ν, nμ) для мір ≥ 0 — поточковий мінімум ваг (IV, 2; 41) на атомах."""
    return ms.inf_atomic(nu, {x: n * m for x, m in mu.items()})


def nu1_formula(nu: dict, mu: dict, n_max: int) -> dict:
    """(IV, 5; 9₄): ν₁ = sup_n inf(ν, nμ) — тут при n = n_max (досягається, щойно n ≥ max p)."""
    return {x: c for x, c in inf_n(nu, mu, n_max).items() if c}


def schwartz_density(nu: dict, mu: dict, n: int) -> dict:
    """Побудова Шварца (с. 596–597) для атомарних ν, μ ≥ 0: X⁺_{k,n} — додатна множина Гана міри
    ν − (k/2ⁿ)μ; pₙ = k/2ⁿ на A_{k,n} = X⁺_{k,n} ∩ X⁻_{k+1,n}; pₙ = 0 на Mₙ = ∩ₖ X⁺_{k,n}."""
    pts = sorted(set(nu) | set(mu), key=repr)
    top = max((nu.get(x, 0.0) / mu[x] for x in pts if mu.get(x, 0.0) > 0), default=0.0)
    kmax = math.ceil(top * 2**n) + 2
    plus = [
        ms.hahn_decomposition({x: nu.get(x, 0.0) - k / 2**n * mu.get(x, 0.0) for x in pts})[0]
        for k in range(kmax + 1)
    ]
    out = {}
    for x in pts:
        if all(x in s for s in plus):  # Mₙ: точки, де μ = 0 — сингулярні для μ
            out[x] = 0.0
            continue
        ks = [k for k in range(kmax) if x in plus[k] and x not in plus[k + 1]]
        out[x] = ks[0] / 2**n if ks else 0.0
    return out


def schwartz_null_sets(nu: dict, mu: dict, n: int) -> tuple[set, set]:
    """(Nₙ, Mₙ): точки X⁻_{h,n} ∩ X⁺_{k,n} при h < k і точки всіх X⁺_{k,n}. Обидві μ-нульові."""
    pts = sorted(set(nu) | set(mu), key=repr)
    top = max((nu.get(x, 0.0) / mu[x] for x in pts if mu.get(x, 0.0) > 0), default=0.0)
    kmax = math.ceil(top * 2**n) + 2
    plus = [
        ms.hahn_decomposition({x: nu.get(x, 0.0) - k / 2**n * mu.get(x, 0.0) for x in pts})[0]
        for k in range(kmax + 1)
    ]
    big_n = {
        x
        for x in pts
        for h in range(kmax + 1)
        for k in range(h + 1, kmax + 1)
        if x not in plus[h] and x in plus[k]
    }
    big_m = {x for x in pts if all(x in s for s in plus)}
    return big_n, big_m


# ── міри g dx на відрізку ─────────────────────────────────────────────────────


def dyadic_staircase(g: Callable, n: int) -> Callable:
    """pₙ = ⌊2ⁿg⌋/2ⁿ: для ν = g dx множина A_{k,n} = {k/2ⁿ ≤ g < (k+1)/2ⁿ}; pₙ ≤ g ≤ pₙ + 2⁻ⁿ."""
    return lambda x: np.floor(np.asarray(g(x)) * 2**n) / 2**n


def truncation(g: Callable, n: float) -> Callable:
    """Густина inf(g dx, n dx) = min(g, n) dx — член послідовності (IV, 5; 9₄)."""
    return lambda x: np.minimum(np.asarray(g(x), dtype=float), n)


def integral(g: Callable, a: float, b: float, points: Sequence[float] = ()) -> float:
    """∫_a^b g dx (квадратура, з точками особливостей)."""
    return float(integrate.quad(g, a, b, points=list(points) or None, limit=400)[0])


def tail_above(g: Callable, m: float, a: float, b: float, points: Sequence[float] = ()) -> float:
    """∫ (g − min(g, M)) = ∫ (g − M)⁺ — «хвіст» над рівнем M (доведення наслідку 3)."""
    return integral(lambda x: max(float(g(x)) - m, 0.0), a, b, points)


def eps_delta(
    g: Callable, eps: float, a: float, b: float, points: Sequence[float] = ()
) -> tuple[float, float]:
    """Наслідок 3: найменше (бісекцією) M з ∫(g − M)⁺ ≤ ε/2 і δ = ε/(2M)."""
    lo, hi = 0.0, 1.0
    while tail_above(g, hi, a, b, points) > eps / 2:
        hi *= 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if tail_above(g, mid, a, b, points) > eps / 2:
            lo = mid
        else:
            hi = mid
    return hi, eps / (2 * hi)


def worst_mass(g: Callable, delta: float, a: float, b: float, n: int = 200_000) -> float:
    """sup{∫_A g : A ⊂ [a, b], |A| ≤ δ} ≈ інтеграл від спадної перестановки g по [0, δ]."""
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    vals = np.sort(np.asarray(g(x), dtype=float))[::-1]
    k = int(delta / ((b - a) / n))
    return float(vals[:k].sum() * (b - a) / n)


def tall_test_function(g_mass_near0: Callable, eta: float, height: float) -> tuple[float, float]:
    """Виноска до наслідку 4: φ = H на [0, η/H] (без умови φ ≤ 1). μ(φ) = η для μ = dx, а
    ν(φ) = H·G(η/H), де G(t) = ∫₀ᵗ g. Повертає (μ(φ), ν(φ))."""
    t = eta / height
    return eta, height * g_mass_near0(t)


# ── векторні щільності (с. 592, 599–602) ──────────────────────────────────────


def partition_variation(p: Callable, a: float, b: float, n: int) -> float:
    """Σᵢ ‖∫_{Iᵢ} p⃗ dx‖ по n рівних частинах — зростає до |ν|([a, b]) = ∫ ‖p⃗‖ dx (пункт E)."""
    cuts = np.linspace(a, b, n + 1)
    total = 0.0
    for lo, hi in itertools.pairwise(cuts):
        v = [integrate.quad(lambda x, i=i: float(p(x)[i]), lo, hi, limit=200)[0] for i in (0, 1)]
        total += math.hypot(*v)
    return total


def measure_norm_2d(p: Callable, a: float, b: float, n_dirs: int = 720) -> float:
    """‖p⃗ dx‖ як норма функціонала (IV, 5; 7₂) — див. ``radon.vector_semivariation_2d``."""
    return vector_semivariation_2d(p, a, b, n_dirs)


def rotating_partition_exact(k: int, n: int) -> float:
    """Для p⃗ = (cos 2πkx, sin 2πkx) на [0, 1]: Σ‖∫_{Iᵢ}p⃗‖ = n|sin(πk/n)|/(πk) (задача 4)."""
    return n * abs(math.sin(math.pi * k / n)) / (math.pi * k)


def cone_distance(y: np.ndarray, a: np.ndarray) -> float:
    """dist(y/k, a) мінімізована по k ≥ 1: y ∈ K(a, ε) ⇔ результат ≤ ε (с. 599–600)."""
    y, a = np.asarray(y, float), np.asarray(a, float)
    yy = float(y @ y)
    if yy == 0:
        return float(np.linalg.norm(a))
    t = min(max(float(y @ a) / yy, 0.0), 1.0)  # t = 1/k ∈ ]0, 1]
    t = max(t, 1e-300)
    return float(np.linalg.norm(t * y - a))


def in_cone(y: np.ndarray, a: np.ndarray, eps: float) -> bool:
    """y ∈ K(a, ε) = ⋃_{k≥1} k·B(a, ε) — опукла замкнена множина, ‖y‖ ≥ 1 − ε."""
    return cone_distance(y, a) <= eps + 1e-12


# ── щільність Радона — Нікодима для двох гауссіан (задача 3) ─────────────────


def gauss_pdf(x, m: float = 0.0, s: float = 1.0):
    x = np.asarray(x, dtype=float)
    return np.exp(-((x - m) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def likelihood_ratio(m: float) -> Callable:
    """dN(m, 1)/dN(0, 1) = exp(mx − m²/2)."""
    return lambda x: np.exp(m * np.asarray(x, dtype=float) - m * m / 2)


def kl_gauss(m: float) -> float:
    """KL(N(m,1) ‖ N(0,1)) = ∫ p log p dμ = m²/2."""
    return m * m / 2


def max_law_parts(c: float) -> tuple[float, float]:
    """Закон X = max(U, c), U ~ U[0, 1]: атом c у точці c і густина 1 на ]c, 1]. (маса атома,
    маса абсолютно неперервної частини)."""
    return c, 1 - c


# ── частина 2: інтеграли ∫ B(dμ⃗, f⃗), кілька мір, двоїстість Lᵖ (с. 610–617) ─────


def bilinear_integral_atomic(p: dict, mu0: dict, f: dict, b: Callable) -> np.ndarray:
    """(IV, 5; 13) для μ⃗ = p⃗μ₀ на скінченній множині: ∫ B(dμ⃗, f⃗) = Σ B(p⃗(x), f⃗(x)) μ₀({x})."""
    return sum(np.asarray(b(np.asarray(p[x]), np.asarray(f[x]))) * m for x, m in mu0.items())


def rebase(p: dict, mu1: dict, theta: dict) -> dict:
    """Доведення теореми 54₂: μ₁ = g₁θ (g₁ = μ₁/θ), p⃗₁μ₁ = (p⃗₁g₁)θ — щільність відносно θ."""
    return {x: np.asarray(p[x]) * (mu1.get(x, 0.0) / t) for x, t in theta.items() if t > 0}


def split_densities(mu: dict, nu: dict) -> tuple[dict, dict]:
    """Теорема 54₃: μ = p(μ + ν), ν = q(μ + ν), 0 ≤ p, q ≤ 1, p + q = 1 (μ + ν)-м. с."""
    s = {x: mu.get(x, 0.0) + nu.get(x, 0.0) for x in set(mu) | set(nu)}
    p = {x: mu.get(x, 0.0) / v for x, v in s.items() if v > 0}
    q = {x: nu.get(x, 0.0) / v for x, v in s.items() if v > 0}
    return p, q


def curve_wedge_integral(r: float, n: int = 2000) -> np.ndarray:
    """Приклад с. 614: ∫ x⃗ ∧ dℓ⃗ по колу радіуса r (dℓ⃗ = t⃗ ds — векторна міра з базою ds)
    = 2·площа·e_z = (0, 0, 2πr²); ∫ dℓ⃗ ∧ x⃗ — протилежний вектор."""
    t = (np.arange(n) + 0.5) * 2 * np.pi / n
    x = np.stack([r * np.cos(t), r * np.sin(t), 0 * t], axis=1)
    tang = np.stack([-np.sin(t), np.cos(t), 0 * t], axis=1)
    ds = 2 * np.pi * r / n
    return np.cross(x, tang).sum(axis=0) * ds


def lp_norm_discrete(h: np.ndarray, w: np.ndarray, p: float) -> float:
    """N_p(h) для міри Σ wᵢ δᵢ (p = ∞ — істотний супремум на {w > 0})."""
    h, w = np.abs(np.asarray(h, dtype=complex)), np.asarray(w, dtype=float)
    if math.isinf(p):
        return float(h[w > 0].max(initial=0.0))
    return float((h**p @ w) ** (1 / p))


def conjugate_exponent(p: float) -> float:
    """p′ = p/(p − 1): 1/p + 1/p′ = 1; 1′ = ∞, ∞′ = 1."""
    if p == 1:
        return math.inf
    if math.isinf(p):
        return 1.0
    return p / (p - 1)


def norming_function(h: np.ndarray, p: float) -> np.ndarray:
    """f = |h|^{p′−2} h̄ (с. 616; при p = ∞ — f = h̄/|h|, с. 615; при p = 1 для атомарної міри —
    одиничний атом у точці максимуму |h|): ⟨u_h, f⟩ = N_{p′}(h)·N_p(f)."""
    h = np.asarray(h, dtype=complex)
    pp = conjugate_exponent(p)
    a = np.abs(h)
    out = np.zeros_like(h)
    nz = a > 0
    if math.isinf(p):
        out[nz] = np.conj(h[nz]) / a[nz]
        out[~nz] = 1.0
        return out
    if p == 1:  # p′ = ∞: «дельта» в точці, де |h| максимальна
        i = int(np.argmax(a))
        out[i] = np.conj(h[i]) / a[i] if a[i] > 0 else 1.0
        return out
    out[nz] = a[nz] ** (pp - 2) * np.conj(h[nz])
    return out


def dual_norm_ratio(h: np.ndarray, f: np.ndarray, w: np.ndarray, p: float) -> float:
    """|⟨u_h, f⟩|/N_p(f) = |Σ hᵢ fᵢ wᵢ|/N_p(f) ≤ N_{p′}(h) (IV, 5; 20)."""
    num = abs(complex(np.sum(np.asarray(h) * np.asarray(f) * np.asarray(w))))
    return num / lp_norm_discrete(f, w, p)


def truncated_dual_norms(
    h: Callable, p: float, ms: Sequence[float], a: float, b: float, cut: Callable | None = None
) -> list[float]:
    """N_{p′}(h_M) для зрізок h_M = h·χ{|h| ≤ M} на [a, b] (IV, 5; 23) — зростають до N_{p′}(h).
    cut(M) — точки розриву h_M (для квадратури)."""
    pp = conjugate_exponent(p)
    out = []
    for m in ms:
        pts = list(cut(m)) if cut else []
        val = integral(lambda x, m=m: abs(h(x)) ** pp if abs(h(x)) <= m else 0.0, a, b, pts)
        out.append(val ** (1 / pp))
    return out


def power_functional_norm(alpha: float, p: float) -> float:
    """Задача: норма форми u(f) = ∫₀¹ x^{−α} f(x) dx на Lᵖ(]0, 1[) — це N_{p′}(x^{−α}) (теорема 54₄):
    (1 − αp′)^{−1/p′} при αp′ < 1, інакше ∞ (форма не неперервна)."""
    pp = conjugate_exponent(p)
    if math.isinf(pp):
        return 1.0 if alpha <= 0 else math.inf
    return (1 - alpha * pp) ** (-1 / pp) if alpha * pp < 1 else math.inf


def posterior_split(x: np.ndarray, m: float) -> np.ndarray:
    """Задача: μ = N(0, 1), ν = N(m, 1); p = dμ/d(μ + ν) = 1/(1 + e^{mx − m²/2}) — логістична
    сигмоїда, апостеріорна ймовірність класу μ при рівних апріорних (теорема 54₃)."""
    return 1 / (1 + np.exp(m * np.asarray(x, dtype=float) - m * m / 2))


def circulation_circle(r: float, n: int = 2000) -> float:
    """Задача: ∫ (dℓ⃗ | F⃗) для F⃗ = (−y, x) по колу радіуса r — робота поля = 2πr² (приклад с. 613)."""
    t = (np.arange(n) + 0.5) * 2 * np.pi / n
    field = np.stack([-r * np.sin(t), r * np.cos(t)], axis=1)
    tang = np.stack([-np.sin(t), np.cos(t)], axis=1)
    return float(np.sum(field * tang) * 2 * np.pi * r / n)
