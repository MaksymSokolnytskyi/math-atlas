"""Шварц, гл. IV §7 — широка збіжність мір Радона: μₙ(φ) → μ(φ) для кожної φ ∈ 𝒞(X) з компактним
носієм. Атомарні міри — словники {точка: маса} (як у `image_measure`); суми Рімана (IV, 7; 3);
верхній і нижній інтеграли Рімана відносно міри через напівнеперервні обвідні (доведення теорем
62–63); коливання функції; критерій Лебега (теорема 63) і його наслідок для множин (наслідок 2);
теорема Банаха — Штейнгауза: контрприклади без повноти й без обмеженості норм; рівномірна
збіжність на компактах (наслідки 1–2 теореми 65); задачі — емпірична міра і W₁, теорема Пойа
про квадратурні формули, теорема Муавра — Лапласа, згладжувальні ядра."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from fractions import Fraction

import numpy as np
from scipy import integrate
from scipy.special import ndtr
from scipy.stats import binom

# ── Атомарні міри ──────────────────────────────────────────────────────────────


def dirac(a: float, c: float = 1.0) -> dict:
    """c·δ_(a)."""
    return {a: c}


def apply_atomic(atoms: dict, phi: Callable) -> float:
    """μ(φ) = Σ cᵥ φ(aᵥ)."""
    return sum(c * phi(a) for a, c in atoms.items())


def norm_atomic(atoms: dict) -> float:
    """‖μ‖ = Σ |cᵥ| (різні точки)."""
    return sum(abs(c) for c in atoms.values())


def sub_atomic(mu: dict, nu: dict) -> dict:
    """μ − ν, маси в спільних точках віднімаються."""
    out = dict(mu)
    for a, c in nu.items():
        out[a] = out.get(a, 0.0) - c
    return {a: c for a, c in out.items() if c != 0}


def translate_atomic(atoms: dict, h: float) -> dict:
    """τ_h μ: маса з a переходить у a + h (IV, 6; 23)."""
    return {a + h: c for a, c in atoms.items()}


def image_atomic(atoms: dict, h: Callable) -> dict:
    """Hμ = Σ cᵥ δ_(H(aᵥ)), маси у спільних образах додаються."""
    out: dict = {}
    for a, c in atoms.items():
        y = h(a)
        out[y] = out.get(y, 0.0) + c
    return out


def mass_on(atoms: dict, contains: Callable[[float], bool]) -> float:
    """μ(A) = Σ_{aᵥ ∈ A} cᵥ."""
    return sum(c for a, c in atoms.items() if contains(a))


def riemann_atoms(a: float, b: float, n: int) -> dict:
    """(IV, 7; 3): μₙ = (1/(n+1)) Σ_{k=0}^{n} δ_(a + k(b−a)/n)."""
    return {a + k * (b - a) / n: 1.0 / (n + 1) for k in range(n + 1)}


def mean_value(phi: Callable, a: float, b: float, points=()) -> float:
    """∫ φ dx/(b − a) — граничне значення для (IV, 7; 3). Вузьку φ квадратура може «не помітити»:
    передавайте точки зламу в points (для шапочок — їхні кінці й центр)."""
    pts = [t for t in points if a < t < b] or None
    return integrate.quad(phi, a, b, points=pts, limit=400)[0] / (b - a)


def bump(c: float, r: float) -> Callable:
    """Неперервна «шапочка» з носієм [c − r, c + r]: 1 − |x − c|/r."""

    def phi(x):
        return np.maximum(0.0, 1.0 - np.abs(np.asarray(x, dtype=float) - c) / r)

    return phi


def sqrt_bump(x):
    """φ(x) = √|x| на [−1, 1], гладко обрізана нулем поза [−2, 2]: неперервна, не ліпшицева в 0."""
    x = np.asarray(x, dtype=float)
    core = np.sqrt(np.abs(x))
    cut = np.clip(2.0 - np.abs(x), 0.0, 1.0)
    return core * cut


# ── Інтеграл Рімана відносно міри (с. 635–637, теореми 62–63) ───────────────────


def usc_envelope(f: Callable, x: float, eps: float = 1e-9) -> float:
    """f*(x) = lim sup_{y→x} f(y) ∨ f(x) — верхня обвідна («верхня функція» h* з доведення
    теореми 63). Для кусково-неперервних f досить точок x ± eps."""
    return max(f(x), f(x - eps), f(x + eps))


def lsc_envelope(f: Callable, x: float, eps: float = 1e-9) -> float:
    """f₍*₎(x) = lim inf_{y→x} f(y) ∧ f(x)."""
    return min(f(x), f(x - eps), f(x + eps))


def riemann_upper(
    f: Callable, density: Callable | None, atoms: dict, lo: float, hi: float, points=()
) -> float:
    """Верхній інтеграл Рімана відносно μ = p dx + Σ cᵥ δ_(aᵥ) (cᵥ ≥ 0) як ∫ f* dμ: точна нижня
    грань μ(φ) по неперервних мажорантах φ ≥ f збігається з інтегралом від верхньої обвідної
    (теорема 39₂, кінець доведення теореми 63)."""
    s = sum(c * usc_envelope(f, a) for a, c in atoms.items())
    if density is not None:
        s += integrate.quad(lambda x: f(x) * density(x), lo, hi, points=list(points), limit=200)[0]
    return s


def riemann_lower(
    f: Callable, density: Callable | None, atoms: dict, lo: float, hi: float, points=()
) -> float:
    """Нижній інтеграл Рімана: ∫ f₍*₎ dμ."""
    s = sum(c * lsc_envelope(f, a) for a, c in atoms.items())
    if density is not None:
        s += integrate.quad(lambda x: f(x) * density(x), lo, hi, points=list(points), limit=200)[0]
    return s


def step_upper_dx_plus_delta(c: float = 1.0) -> tuple[float, float]:
    """Приклад с. 636: μ = dx + c·δ₀, f = χ_(]0,1]). «Ступінчастий» верхній інтеграл (через
    ступінчасті мажоранти, як у §1) дорівнює ∫ f dμ = 1, бо ступінчаста χ_(]0,1]) сама себе
    мажорує і δ₀ її не бачить; «неперервний» — 1 + c, бо будь-яка неперервна φ ≥ f має φ(0) ≥ 1."""
    step = 1.0
    cont = riemann_upper(
        lambda x: 1.0 if 0 < x <= 1 else 0.0, lambda x: 1.0, {0.0: c}, -1, 2, (0, 1)
    )
    return step, cont


def majorant_family(eps: float) -> Callable:
    """Неперервна мажоранта χ_(]0,1]): 1 на [0, 1], лінійно до 0 на [−eps, 0] і [1, 1 + eps].
    Під μ = dx + δ₀ дає 2 + eps → 2 = верхній інтеграл Рімана."""

    def phi(x):
        x = np.asarray(x, dtype=float)
        return np.clip(np.minimum((x + eps) / eps, (1 + eps - x) / eps), 0.0, 1.0)

    return phi


def oscillation(f: Callable, x: float, r: float, k: int = 401) -> float:
    """ω(f; 𝒱) = sup_{y,z ∈ 𝒱} |f(y) − f(z)| на 𝒱 = [x − r, x + r] (за сіткою) — коливання на
    околі; коливання в точці ω(f; x) = lim_{r→0}."""
    ys = np.asarray([f(t) for t in np.linspace(x - r, x + r, k)], dtype=float)
    return float(ys.max() - ys.min())


def oscillation_at(f: Callable, x: float, eps: float = 1e-9) -> float:
    """ω(f; a) = f*(a) − f₍*₎(a) для кусково-неперервної f."""
    return usc_envelope(f, x, eps) - lsc_envelope(f, x, eps)


def discontinuity_mass(f: Callable, atoms: dict, eps: float = 1e-9) -> float:
    """Атомарна частина μ-міри множини точок розриву f (для μ = p dx + атоми при скінченній
    кількості розривів міра dx цієї множини нульова, тож важать лише атоми) — теорема 63."""
    return sum(c for a, c in atoms.items() if oscillation_at(f, a, eps) > 1e-12)


# ── Банах — Штейнгауз (теорема 65) і рівномірна збіжність ─────────────────────────


def difference_quotient(n: int) -> dict:
    """μₙ = n(δ_(1/n) − δ₀): на C¹ μₙ(φ) → φ′(0), але ‖μₙ‖ = 2n → ∞, тож широкої границі немає
    (наслідок 1 теореми 65)."""
    return {1.0 / n: float(n), 0.0: -float(n)}


def c00_functional(n: int, x: Sequence[float]) -> float:
    """uₙ(x) = n·xₙ на c₀₀ (фінітні послідовності, норма sup): uₙ(x) → 0 для кожного x, але
    ‖uₙ‖ = n — простір неповний, і висновок теореми Банаха — Штейнгауза не виконується."""
    return n * x[n] if n < len(x) else 0.0


def unit_ball_gap(n: int, a: float = 0.0) -> float:
    """sup_{‖φ‖≤1} |δ_(a+1/n)(φ) − δ_a(φ)| = 2: φ = +1 біля a+1/n і −1 біля a (шапочки з
    малими носіями). Широка збіжність не рівномірна на одиничній кулі 𝒞_K(X)."""
    r = 0.5 / n
    up, down = bump(a + 1.0 / n, r), bump(a, r)

    def phi(x):
        return up(x) - down(x)

    return float(abs(phi(a + 1.0 / n) - phi(a)))


def lipschitz_gap(n: int) -> float:
    """sup |φ(1/n) − φ(0)| по 1-ліпшицевих φ з |φ| ≤ 1 і носієм у [−1, 1] = 1/n — множина таких φ
    компактна в 𝒞_K (Арцела — Асколі), і збіжність на ній рівномірна (наслідок 1 теореми 65)."""
    return 1.0 / n


def sequence_apply(mus: Sequence[dict], phis: Sequence[Callable]) -> list[float]:
    """μₙ(φₙ) — наслідок 2 теореми 65."""
    return [apply_atomic(m, p) for m, p in zip(mus, phis, strict=True)]


def spreading_bumps(n: int) -> Callable:
    """φₙ = (1/n)·шапочка радіуса n² з центром у 0: φₙ → 0 рівномірно, але ∫ φₙ dx = n → ∞ —
    носії не лежать в одному компакті (умова наслідку 2)."""
    b = bump(0.0, float(n * n))

    def phi(x):
        return b(x) / n

    return phi


# ── Задачі ─────────────────────────────────────────────────────────────────────


def w1_to_uniform(samples: np.ndarray) -> float:
    """W₁(μₙ, dx|_[0,1]) = ∫₀¹ |Fₙ(x) − x| dx для емпіричної міри μₙ = (1/n) Σ δ_(Xᵢ) — точно,
    інтегруючи по відрізках між упорядкованими вибірковими точками. За Канторовичем —
    Рубінштейном це sup |μₙ(φ) − ∫φ| по 1-ліпшицевих φ."""
    x = np.sort(np.clip(np.asarray(samples, dtype=float), 0.0, 1.0))
    n = len(x)
    knots = np.concatenate([[0.0], x, [1.0]])
    total = 0.0
    for k in range(n + 1):
        lo, hi, level = knots[k], knots[k + 1], k / n
        total += _abs_linear_integral(level, lo, hi)
    return total


def _abs_linear_integral(c: float, lo: float, hi: float) -> float:
    """∫_lo^hi |c − x| dx."""
    if hi <= lo:
        return 0.0

    def g(t):
        return 0.5 * (t - c) * abs(t - c)

    return g(hi) - g(lo)


def newton_cotes_weights(n: int) -> list[Fraction]:
    """Ваги замкненої формули Ньютона — Котеса з n + 1 рівновіддаленими вузлами на [−1, 1],
    точно (раціональні числа): Σ wₖ xₖʲ = ∫ xʲ dx, j = 0..n."""
    nodes = [Fraction(-1) + Fraction(2 * k, n) for k in range(n + 1)]
    mom = [Fraction(1 - (-1) ** (j + 1), j + 1) for j in range(n + 1)]
    m = [[x**j for x in nodes] + [mom[j]] for j in range(n + 1)]
    size = n + 1
    for col in range(size):
        piv = next(r for r in range(col, size) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        inv = 1 / m[col][col]
        m[col] = [v * inv for v in m[col]]
        for r in range(size):
            if r != col and m[r][col] != 0:
                fac = m[r][col]
                m[r] = [a - fac * b for a, b in zip(m[r], m[col], strict=True)]
    return [m[k][size] for k in range(size)]


def newton_cotes_atoms(n: int) -> dict:
    """Квадратура Ньютона — Котеса як атомарна міра на [−1, 1]."""
    w = newton_cotes_weights(n)
    return {-1.0 + 2.0 * k / n: float(w[k]) for k in range(n + 1)}


def gauss_atoms(n: int) -> dict:
    """Квадратура Гаусса — Лежандра з n вузлами: усі ваги додатні, Σ|w| = 2."""
    x, w = np.polynomial.legendre.leggauss(n)
    return dict(zip(x.tolist(), w.tolist(), strict=True))


def runge(x):
    """1/(1 + 25x²) — класична функція, на якій Ньютон — Котес розбігається."""
    return 1.0 / (1.0 + 25.0 * np.asarray(x, dtype=float) ** 2)


RUNGE_INTEGRAL = 0.4 * math.atan(5.0)


def binomial_interval(n: int, p: float, a: float, b: float) -> float:
    """P(a < (Sₙ − np)/√(np(1−p)) ≤ b) для Sₙ ~ Bin(n, p) — μₙ(]a, b]) для образу біноміального
    розподілу при стандартизації."""
    m, s = n * p, math.sqrt(n * p * (1 - p))
    hi = math.floor(m + b * s + 1e-12)
    lo = math.floor(m + a * s + 1e-12)
    return float(binom.cdf(hi, n, p) - binom.cdf(lo, n, p))


def normal_interval(a: float, b: float) -> float:
    """Φ(b) − Φ(a)."""
    return float(ndtr(b) - ndtr(a))


def mollifier_apply(phi: Callable, eps: float) -> float:
    """∫ φ(x) ρ_ε(x) dx для ρ_ε = трикутне ядро ширини ε (∫ρ = 1) — ρ_ε dx → δ₀ широко."""

    def g(x):
        return phi(x) * max(0.0, 1.0 - abs(x) / eps) / eps

    return integrate.quad(g, -eps, eps, points=[0.0], limit=200)[0]


# ── Частина 2: теорема 66, збіжність до δ, вузька збіжність (с. 645–657) ─────────────────────


def partial_sup_distance(f: Callable, y: float, b: float, xs: np.ndarray) -> float:
    """sup_{x ∈ A} |f(x, y) − f(x, b)| на сітці xs множини A — відстань частинних функцій f_y, f_b
    у (C^A)_cb (теорема 66)."""
    xs = np.asarray(xs, dtype=float)
    return float(np.max(np.abs(f(xs, y) - f(xs, b))))


def gauss_density(x):
    """f(x) = e^{−x²/2}/√(2π) (IV, 7; 26)."""
    return np.exp(-(np.asarray(x, dtype=float) ** 2) / 2) / math.sqrt(2 * math.pi)


def cauchy_density(x):
    """f(x) = 1/(π(1 + x²)) (IV, 7; 29) — ядро Пуассона півплощини."""
    return 1.0 / (math.pi * (1.0 + np.asarray(x, dtype=float) ** 2))


def box_density(x):
    """f = χ_(0,1] — для неї |k| f(kx) = p_k з (IV, 7; 22)."""
    x = np.asarray(x, dtype=float)
    return ((x > 0) & (x <= 1)).astype(float)


def dilation_apply(f: Callable, k: float, phi: Callable, support=None) -> float:
    """μ_k(φ) = ∫ φ(x) f(kx) |k| dx = ∫ φ(ξ/k) f(ξ) dξ (IV, 7; 24)–(25). support — відрізок,
    поза яким f = 0 (інакше інтегруємо по ℝ)."""

    def g(xi):
        return float(phi(xi / k) * f(xi))

    if support is not None:
        return integrate.quad(g, *support, limit=400)[0]
    return integrate.quad(g, -np.inf, np.inf, limit=400)[0]


def box_power_mass(alpha: float, n: int) -> float:
    """∫ n^α χ_(0,1/n] dx = n^{α−1} — виноска до прикладу 1₂: при α > 1 маси вибухають."""
    return float(n) ** (alpha - 1)


def local_norm_dilation(f: Callable, k: float, a: float) -> float:
    """‖μ_k − δ‖_K для K = [−A, A] (зауваження с. 651): ∫_K f(kx)|k| dx + 1 (атом δ окремо від
    абсолютно неперервної частини)."""
    return integrate.quad(f, -k * a, k * a, limit=400)[0] + 1.0


def signed_dipole_apply(phi: Callable, n: int, h: float = 1e-7) -> float:
    """μₙ = n(δ_{1/n} − δ₀) + δ₀: ∫_V dμₙ = 1 для кожного околу V нуля, але μₙ(φ) → φ′(0) + φ(0)
    — без умови μₙ ≥ 0 теорема 67 хибна."""
    return n * (phi(1.0 / n) - phi(0.0)) + phi(0.0)


def landau_poly(x, n: int, e: float):
    """Pₙ(x) = eₙ/√(2π) · (1 − eₙ²x²/(2n))ⁿ (IV, 7; 31)."""
    x = np.asarray(x, dtype=float)
    return e / math.sqrt(2 * math.pi) * (1.0 - e**2 * x**2 / (2 * n)) ** n


def landau_apply(phi: Callable, n: int, e: float, a: float) -> float:
    """(Pₙ dx)(φ) для φ з носієм у [−A, A] (IV, 7; 32)."""

    def g(x):
        return float(landau_poly(x, n, e) * phi(x))

    return integrate.quad(g, -a, a, limit=400, points=[0.0])[0]


def landau_convolve(phi: Callable, n: int, e: float, xs: np.ndarray, a: float) -> np.ndarray:
    """(Pₙ ∗ φ)(x) = ∫ Pₙ(x − y) φ(y) dy, φ з носієм у [−A, A] — многочлен від x (задача
    «Вейєрштрасс через Ландау»)."""
    out = []
    for x in np.asarray(xs, dtype=float):

        def g(y, x=x):
            return float(landau_poly(x - y, n, e) * phi(y))

        out.append(integrate.quad(g, -a, a, limit=400, points=[x])[0])
    return np.array(out)


def one_minus_pow_bound(u: float, n: int) -> tuple[float, float]:
    """((1 − u)ⁿ, e^{−nu}) — оцінка с. 652: для 0 ≤ u < 1 перше ≤ другого."""
    return (1.0 - u) ** n, math.exp(-n * u)


def apply_bounded_atomic(atoms: dict, phi: Callable) -> float:
    """μ(φ) для обмеженої неперервної φ (не обов'язково з компактним носієм)."""
    return float(sum(c * phi(x) for x, c in atoms.items()))


def escaping_mass(n: int, frac: float = 0.5) -> dict:
    """μₙ = (1 − frac)δ₀ + frac·δₙ: широко → (1 − frac)δ₀, але ‖μₙ‖ = 1 не → 1 − frac — частина маси
    «губиться на нескінченності», вузької збіжності немає (теорема 71)."""
    return {0.0: 1.0 - frac, float(n): frac}


def thm71_cutoff(r: float, s: float) -> Callable:
    """α: 1 на [−r, r], 0 поза [−s, s], лінійна між — функція з (IV, 7; 36)."""

    def alpha(x):
        x = np.abs(np.asarray(x, dtype=float))
        return np.clip((s - x) / (s - r), 0.0, 1.0)

    return alpha


def binomial_char(t, n: int, p: float = 0.5):
    """Характеристична функція стандартизованого біноміального: E e^{it(Sₙ−np)/σ}."""
    t = np.asarray(t, dtype=float)
    s = math.sqrt(n * p * (1 - p))
    return (np.exp(-1j * t * p / s) * (1 - p + p * np.exp(1j * t / s))) ** n


def char_sup_error(n: int, t_max: float, p: float = 0.5, k: int = 2001) -> float:
    """sup_{|t| ≤ T} |φₙ(t) − e^{−t²/2}| — теорема 72 з φ(x, t) = e^{itx}."""
    t = np.linspace(-t_max, t_max, k)
    return float(np.max(np.abs(binomial_char(t, n, p) - np.exp(-(t**2) / 2))))


def poisson_extension(phi: Callable, x: float, y: float) -> float:
    """u(x, y) = ∫ φ(x − yξ) f(ξ) dξ з ядром Коші f — гармонічне продовження обмеженої φ у
    півплощину; u(x, y) → φ(x) при y → 0 (приклад 2 b)."""

    def g(theta):  # ξ = tg θ: f(ξ)dξ = dθ/π
        return float(phi(x - y * math.tan(theta))) / math.pi

    h = math.pi / 2
    return integrate.quad(g, -h, h, limit=400)[0]
