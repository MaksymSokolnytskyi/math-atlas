"""Розбиття одиниці за Шварцем (гл. IV §2, теорема 11 і наслідки 1–8, теорема 12).

Лема 1 — «шапочки»: кусково-афінна F(d(a, x)) (IV, 2; 22) і гладка G(|x − a|²) (IV, 2; 23) з
похідними G⁽ᵏ⁾ = Pₖ(1/(η² − s))·e^{−1/(η² − s)} (IV, 2; 24). Лема 2 — сума шапочок, додатна на
компакті. Лема 3 — вичерпання ℝⁿ компактами Kₙ ⊂ Uₙ (кульові шари). Теорема 11 — αᵢ = βᵢ/Σβⱼ.
Наслідки: функція Урисона (1 біля F, 0 біля B), склеювання локальних продовжень (наслідок 4),
наближення розкладними функціями (наслідок 8), продовження Тітце з тим самим sup (теорема 12).

Усе — на ℝ і ℝ² (numpy), щоб тести перевіряли висновки чисельно.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np
from numpy.polynomial import Polynomial

# ── Лема 1: шапочки ───────────────────────────────────────────────────────────


def tent_F(t, eta: float):
    """(IV, 2; 22): F(t) = η − t при 0 ≤ t ≤ η, 0 при t > η. Неперервна, F(0) = η > 0."""
    t = np.asarray(t, dtype=float)
    return np.where(t <= eta, eta - t, 0.0)


def smooth_G(s, eta: float):
    """(IV, 2; 23): G(s) = e^{−1/(η² − s)} при s < η², 0 при s ≥ η². Клас C^∞, 0 ≤ G ≤ 1."""
    s = np.asarray(s, dtype=float)
    gap = eta * eta - s
    out = np.zeros_like(gap)
    m = gap > 0
    out[m] = np.exp(-1.0 / gap[m])
    return out


def g_derivative_polys(k: int) -> list[Polynomial]:
    """Многочлени P₀, …, Pₖ з (IV, 2; 24): G⁽ʲ⁾(s) = Pⱼ(u)e^{−u}, u = 1/(η² − s).

    du/ds = u², тож d/ds[P(u)e^{−u}] = u²(P′(u) − P(u))e^{−u}: P_{j+1} = u²(Pⱼ′ − Pⱼ).
    """
    ps = [Polynomial([1.0])]
    u2 = Polynomial([0.0, 0.0, 1.0])
    for _ in range(k):
        ps.append(u2 * (ps[-1].deriv() - ps[-1]))
    return ps


def smooth_G_derivative(s, eta: float, k: int):
    """G⁽ᵏ⁾(s) за формулою (24); 0 при s ≥ η²."""
    s = np.asarray(s, dtype=float)
    gap = eta * eta - s
    out = np.zeros_like(gap)
    m = gap > 0
    u = 1.0 / gap[m]
    out[m] = g_derivative_polys(k)[k](u) * np.exp(-u)
    return out


def bump_rn(x, a, eta: float, smooth: bool = True):
    """Лема 1 у ℝⁿ: γ(x) = G(|x − a|²) (гладка) або F(|x − a|) (неперервна). x — масив (..., n)."""
    x = np.asarray(x, dtype=float)
    d2 = np.sum((x - np.asarray(a, dtype=float)) ** 2, axis=-1)
    return smooth_G(d2, eta) if smooth else tent_F(np.sqrt(d2), eta)


# ── Розбиття одиниці на прямій, підпорядковане покриттю інтервалами ─────────────


@dataclass(frozen=True)
class Partition:
    """αᵢ = βᵢ / Σβⱼ для покриття ℝ (або відрізка) відкритими інтервалами ]aᵢ, bᵢ[.

    βᵢ — гладка шапочка на ]aᵢ, bᵢ[ (додатна рівно всередині). Сума додатна в кожній точці,
    покритій хоча б одним інтервалом — як у лемі 2.
    """

    intervals: tuple

    def betas(self, x) -> np.ndarray:
        x = np.asarray(x, dtype=float)
        rows = []
        for a, b in self.intervals:
            c, r = (a + b) / 2, (b - a) / 2
            # G(|x − c|²/r²) з η = 1: та сама шапочка леми 1 у масштабі r (без переповнення exp)
            rows.append(smooth_G(((x - c) / r) ** 2, 1.0))
        return np.array(rows)

    def alphas(self, x) -> np.ndarray:
        be = self.betas(x)
        tot = be.sum(axis=0)
        if np.any(tot <= 0):
            raise ValueError("точка не покрита жодним інтервалом")
        return be / tot


def uniform_cover(lo: float, hi: float, n: int, overlap: float = 0.5) -> tuple:
    """n інтервалів однакової довжини, що покривають [lo, hi] з перекриттям."""
    h = (hi - lo) / n
    return tuple((lo + k * h - overlap * h, lo + (k + 1) * h + overlap * h) for k in range(n))


# ── Лема 3: вичерпання ℝⁿ ─────────────────────────────────────────────────────


def exhaustion_shells(n: int) -> tuple[tuple[float, float], tuple[float, float]]:
    """Виноска с. 458 для нормованого простору: Aₙ = {‖x‖ ≤ n}, Bₙ = Cₙ = {‖x‖ ≤ n + 1}.

    Kₙ = Dₙ = Cₙ − C̊ₙ₋₁ = {n ≤ ‖x‖ ≤ n + 1}; p(n) = n + 1, q(n) = n − 2;
    Eₙ = C_{p(n)} − C̊_{q(n)} = {n − 1 ≤ ‖x‖ ≤ n + 2}, Uₙ = Ėₙ = {n − 1 < ‖x‖ < n + 2}.
    Повертає (Kₙ як [r₀, r₁], Uₙ як ]r₀, r₁[) за радіусами; для n = 0 — K₀ = кулю ‖x‖ ≤ 1.
    """
    k = (float(n), float(n + 1)) if n > 0 else (0.0, 1.0)
    u = (max(float(n - 1), -1.0), float(n + 2))
    return k, u


def shells_meeting(radius: float, n_max: int = 1000) -> list[int]:
    """Номери n, для яких Ūₙ перетинає компакт ‖x‖ ≤ radius (лема 3: їх скінченно)."""
    return [n for n in range(n_max) if exhaustion_shells(n)[1][0] <= radius]


# ── Наслідки 1–2: функція Урисона ─────────────────────────────────────────────


def urysohn_1d(
    a_set: Sequence[tuple[float, float]], b_set: Sequence[tuple[float, float]], margin: float
):
    """Наслідок 2 на ℝ: α = 1 біля A = ∪[aᵢ, bᵢ], α = 0 біля B (закриті, неперетинні), α ∈ C^∞.

    Будуємо через розбиття одиниці для покриття {Ω = ∁B, ∁A}: α = β_Ω/(β_Ω + β_{∁A}), де
    β_Ω = гладка «відстань» до B, β_{∁A} — до A (обидві зрізані на margin).
    """

    def dist(x, sets):
        x = np.asarray(x, dtype=float)
        d = np.full_like(x, np.inf)
        for lo, hi in sets:
            d = np.minimum(d, np.where(x < lo, lo - x, np.where(x > hi, x - hi, 0.0)))
        return d

    def step(d):
        # 0 при d ≤ margin/4, 1 при d ≥ margin/2, гладко між ними
        t = np.clip((d - margin / 4) / (margin / 4), 0, 1)
        f = lambda z: np.where(z > 0, np.exp(-1 / np.maximum(z, 1e-300)), 0.0)  # noqa: E731
        return f(t) / (f(t) + f(1 - t))

    def alpha(x):
        bo = step(dist(x, b_set))  # 0 біля B
        ba = step(dist(x, a_set))  # 0 біля A
        return bo / (bo + ba)

    return alpha


# ── Наслідок 4: склеювання локальних продовжень ─────────────────────────────


def glue_extension(
    local: Sequence[tuple[tuple[float, float], Callable]],
    f_set: Sequence[tuple[float, float]],
    x,
) -> np.ndarray:
    """Доведення наслідку 4 на прямій: G = Σ α_a G_a.

    local — пари (V_a = ]l, r[, G_a): локальні продовження g з F ∩ V_a на V_a; f_set — F як
    об'єднання відрізків [lo, hi] (точка — [t, t]). Розбиття одиниці для покриття {V_a} ∪ {∁F}:
    β_a — шапочки на V_a, β₀ = e^{−1/d(x, F)} — додатна рівно на ∁F. Тоді α₀ = 0 на F, і
    G = Σ β_a G_a / (Σ β_a + β₀) збігається з g на F і неперервне всюди.
    """
    x = np.asarray(x, dtype=float)
    be = Partition(tuple(iv for iv, _ in local)).betas(x)
    d = np.full_like(x, np.inf)
    for lo, hi in f_set:
        d = np.minimum(d, np.where(x < lo, lo - x, np.where(x > hi, x - hi, 0.0)))
    b0 = np.where(d > 0, np.exp(-1.0 / np.maximum(d, 1e-300)), 0.0)
    tot = be.sum(axis=0) + b0
    if np.any(tot <= 0):
        raise ValueError("{V_a} не покривають F")
    res = sum(b * g(x) for b, (_, g) in zip(be, local, strict=True))
    return res / tot


# ── Наслідок 8: наближення розкладними функціями ───────────────────────────


def decomposable_approx(
    f: Callable, k: tuple[float, float], centres: Sequence[float], radius: float, x
) -> np.ndarray:
    """Доведення наслідку 8: f з носієм у K = [k₀, k₁]; aᵢ ∈ K, Vᵢ = ]aᵢ − r, aᵢ + r[ покривають K.

    Розбиття одиниці α₁, …, α_N, α₀ для покриття {Vᵢ} ∪ {∁K}: βᵢ — шапочки, β₀ — гладка функція,
    додатна рівно на ∁K. f_ε = Σ f(aᵢ)αᵢ — розкладна (значення в span{f(aᵢ)}); f — векторна (…, d).
    """
    x = np.asarray(x, dtype=float)
    be = Partition(tuple((c - radius, c + radius) for c in centres)).betas(x)
    d_out = np.where(x < k[0], k[0] - x, np.where(x > k[1], x - k[1], 0.0))
    b0 = np.where(d_out > 0, np.exp(-1.0 / np.maximum(d_out, 1e-300)), 0.0)
    tot = be.sum(axis=0) + b0
    if np.any(tot <= 0):
        raise ValueError("{Vᵢ} ∪ ∁K не покривають точку")
    al = be / tot
    vals = np.array([np.atleast_1d(f(c)) for c in centres])  # (N, d)
    return np.einsum("nx,nd->xd", al, vals)


# ── Теорема 12: продовження з тим самим sup (Тітце) ───────────────────────────


def tietze_extend_1d(ys: Sequence[float], gs: Sequence[float]) -> Callable:
    """Y — скінченна (замкнена) множина точок прямої, g: Y → ℝ. Кусково-афінне продовження G:
    між сусідніми точками — лінійно, поза [min Y, max Y] — сталими. Тоді sup G = sup g, inf G = inf g
    (IV, 2; 27): афінна інтерполяція не виходить за межі значень."""
    order = np.argsort(ys)
    xs = np.asarray(ys, dtype=float)[order]
    vs = np.asarray(gs, dtype=float)[order]
    return lambda x: np.interp(np.asarray(x, dtype=float), xs, vs)


def dugundji_extend_metric(
    ys: np.ndarray, gs: np.ndarray, x: np.ndarray, p: float = 6.0
) -> np.ndarray:
    """Продовження з скінченного Y ⊂ ℝᵈ на точки x ∉ Y: G(x) = Σ wᵢ(x)g(yᵢ), wᵢ ∝ d(x, yᵢ)^{−p}.

    Опуклі комбінації значень g — тому ‖G‖ ≤ sup‖g‖ (26) і для дійсних g inf g ≤ G ≤ sup g (27).
    (Конструкція Дюгунджі — те саме розбиття одиниці, підпорядковане покриттю ∁Y кулями.)
    """
    ys = np.atleast_2d(ys)
    x = np.atleast_2d(x)
    d = np.linalg.norm(x[:, None, :] - ys[None, :, :], axis=-1)
    hit = d < 1e-12
    w = 1.0 / np.maximum(d, 1e-12) ** p
    w = np.where(hit.any(axis=1, keepdims=True), hit.astype(float), w)
    w = w / w.sum(axis=1, keepdims=True)
    return w @ np.asarray(gs, dtype=float)


def sup_norm_on(f: Callable, xs: np.ndarray) -> float:
    v = np.asarray(f(xs))
    return float(np.max(np.linalg.norm(v.reshape(len(xs), -1), axis=1)))


_ = math


# ── Задачі: вікна з overlap-add і склеювання локальних наближень ─────────────


def hann_shift_sum(t, n: int, hop: float, k_range: range) -> np.ndarray:
    """Σₖ w(t − k·hop), w(t) = sin²(πt/n) на [0, n] (вікно Ганна). При hop = n/2 сума ≡ 1
    там, де покрито двома вікнами: sin² + cos² = 1 — розбиття одиниці (умова COLA в STFT)."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    for k in k_range:
        s = t - k * hop
        out += np.where((s >= 0) & (s <= n), np.sin(np.pi * s / n) ** 2, 0.0)
    return out


def pu_blend(local: Sequence[tuple[tuple[float, float], Callable]], x) -> np.ndarray:
    """Σ αᵢ fᵢ: αᵢ — розбиття одиниці для інтервалів ]aᵢ, bᵢ[, fᵢ — локальні наближення
    (схема FBPINN / PUFEM). Якщо |fᵢ − f| ≤ εᵢ на ]aᵢ, bᵢ[, то |Σαᵢfᵢ − f| ≤ max εᵢ."""
    x = np.asarray(x, dtype=float)
    al = Partition(tuple(iv for iv, _ in local)).alphas(x)
    return sum(a * g(x) for a, (_, g) in zip(al, local, strict=True))
