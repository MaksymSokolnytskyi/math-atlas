"""Комутант (Вінберг, гл. 10 §2): похідний ряд, породжувальні SLₙ; прикладне — картина на цвяхах,
кубик Рубіка, програми Баррінгтона, монодромія коренів, метелик Гофштадтера."""

from __future__ import annotations

import itertools
from collections.abc import Callable, Iterable, Sequence

import numpy as np

from mathkit.core.groups import Perm, generate, identity, inv, mul


def commutator(x: Perm, y: Perm) -> Perm:
    """(x, y) = xyx⁻¹y⁻¹."""
    return mul(mul(x, y), mul(inv(x), inv(y)))


def derived(group: Iterable[Perm]) -> frozenset[Perm]:
    """Комутант G′ — підгрупа, породжена всіма комутаторами."""
    g = list(group)
    return generate({commutator(x, y) for x in g for y in g}, mul, identity(len(g[0])))


def derived_series(group: Iterable[Perm]) -> list[frozenset[Perm]]:
    """G ⊃ G′ ⊃ G″ ⊃ … до першого повторення."""
    out = [frozenset(group)]
    while (nxt := derived(out[-1])) != out[-1]:
        out.append(nxt)
    return out


def shears(a: np.ndarray, p: int) -> list[tuple[int, int, int]]:
    """Речення 2: матриця з SLₙ(F_p) як добуток E + cE_ij; повертає список (i, j, c) зліва направо."""
    a = np.array(a, dtype=int) % p
    n, ops = len(a), []

    def add(i, j, c):  # рядок i += c · рядок j
        c %= p
        if c:
            a[i] = (a[i] + c * a[j]) % p
            ops.append((i, j, c))

    for k in range(n - 1):
        if not a[k + 1 :, k].any():
            add(k + 1, k, 1)
        i = k + 1 + int(np.nonzero(a[k + 1 :, k])[0][0])
        add(k, i, (1 - a[k, k]) * pow(int(a[i, k]), -1, p))
        for i in range(k + 1, n):
            add(i, k, -a[i, k])
    for k in range(n - 1, 0, -1):
        for i in range(k):
            add(i, k, -a[i, k])
    assert (a == np.eye(n, dtype=int)).all()
    return [(i, j, -c % p) for i, j, c in ops]


# ── Картина на цвяхах: слова у вільній групі ────────────────────────────────────────────────

Word = tuple[int, ...]  # k > 0 — петля навколо цвяха k, −k — у протилежний бік


def reduce_word(word: Iterable[int]) -> Word:
    out: list[int] = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def word_inverse(word: Word) -> Word:
    return tuple(-x for x in reversed(word))


def word_commutator(a: Word, b: Word) -> Word:
    return reduce_word(a + b + word_inverse(a) + word_inverse(b))


def without_nail(word: Word, nail: int) -> Word:
    """Витягли цвях: його петлі зникають, решта скорочується."""
    return reduce_word(x for x in word if abs(x) != nail)


def hanging(nails: Sequence[int]) -> Word:
    """Слово, яке стає порожнім, щойно зникає будь-який із цвяхів (комутатор двох половин)."""
    if len(nails) == 1:
        return (nails[0],)
    half = len(nails) // 2
    return word_commutator(hanging(nails[:half]), hanging(nails[half:]))


# ── Кубик Рубіка як група підстановок 54 наліпок ────────────────────────────────────────────

FACES = {
    "R": (0, 1), "L": (0, -1), "U": (2, 1), "D": (2, -1), "B": (1, 1), "F": (1, -1),
}  # fmt: skip


def quarter(axis: int, sign: int, quarters: int = 1) -> np.ndarray:
    """Поворот грані за годинниковою стрілкою, якщо дивитися на неї ззовні."""
    a = -sign * quarters * np.pi / 2
    c, s = np.cos(a), np.sin(a)
    m = np.eye(3)
    i, j = (axis + 1) % 3, (axis + 2) % 3
    m[i, i], m[i, j], m[j, i], m[j, j] = c, -s, s, c
    return np.rint(m).astype(int) if quarters == int(quarters) else m


def stickers() -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """(кубик, нормаль) для кожної з 54 наліпок."""
    out = []
    for cube in itertools.product((-1, 0, 1), repeat=3):
        for axis, sign in FACES.values():
            if cube[axis] == sign:
                out.append((cube, tuple(sign if k == axis else 0 for k in range(3))))
    return out


def cube_move(name: str) -> Perm:
    """Хід «R», «R'» чи «R2»: наліпка з місця i переходить на місце p[i]."""
    axis, sign = FACES[name[0]]
    turn = quarter(axis, sign, {"": 1, "'": -1, "2": 2}[name[1:]])
    places = stickers()
    index = {s: k for k, s in enumerate(places)}
    return tuple(
        index[tuple(turn @ c), tuple(turn @ n)] if c[axis] == sign else k
        for k, (c, n) in enumerate(places)
    )


def cube_word(word: str) -> Perm:
    """Послідовність ходів, виконуваних зліва направо."""
    p = identity(54)
    for name in word.split():
        p = mul(cube_move(name), p)
    return p


def moved_pieces(p: Perm) -> set[tuple[int, ...]]:
    places = stickers()
    return {places[k][0] for k in range(54) if p[k] != k}


# ── Програми Баррінгтона ────────────────────────────────────────────────────────────────────

Program = list[tuple[int, Perm, Perm]]  # (номер біта, підстановка при 1, підстановка при 0)
E5 = identity(5)


def run(program: Program, bits: Sequence[int]) -> Perm:
    p = E5
    for k, one, zero in program:
        p = mul(p, one if bits[k] else zero)
    return p


def conjugator(a: Perm, b: Perm) -> Perm:
    """s з sas⁻¹ = b для двох 5-циклів."""
    s, x, y = [0] * 5, 0, 0
    for _ in range(5):
        s[x], x, y = y, a[x], b[y]
    return tuple(s)


def bit(k: int, a: Perm) -> Program:
    """Програма, що дає a, коли біт k дорівнює 1, і e інакше."""
    return [(k, a, E5)]


def negate(program: Program, a: Perm) -> Program:
    """Для програми, що дає a⁻¹ чи e: заперечення, яке дає e чи a."""
    k, one, zero = program[-1]
    return [*program[:-1], (k, mul(one, a), mul(zero, a))]


def is_long_cycle(p: Perm) -> bool:
    """Чи є p одним циклом на всіх точках."""
    x, steps = p[0], 1
    while x != 0:
        x, steps = p[x], steps + 1
    return steps == len(p)


CYCLE_A: Perm = (1, 2, 3, 4, 0)
CYCLE_B: Perm = next(  # 5-цикл, для якого (a, b) — теж 5-цикл
    b
    for b in itertools.permutations(range(5))
    if is_long_cycle(b) and is_long_cycle(commutator(CYCLE_A, b))
)


def conjunction(f: Callable[[Perm], Program], g: Callable[[Perm], Program]) -> Callable:
    """f, g: 5-цикл a ↦ програма зі значеннями a / e. Результат — така сама сім'я для f ∧ g."""

    def family(target: Perm) -> Program:
        s = conjugator(commutator(CYCLE_A, CYCLE_B), target)
        a, b = (mul(mul(s, x), inv(s)) for x in (CYCLE_A, CYCLE_B))
        return f(a) + g(b) + f(inv(a)) + g(inv(b))

    return family


def negation(f: Callable[[Perm], Program]) -> Callable:
    return lambda target: negate(f(inv(target)), target)


# ── Корені z⁵ − z + t як функції t ──────────────────────────────────────────────────────────

BRANCH = 4 / 5 * 5 ** (-1 / 4) * 1j ** np.arange(4)  # тут два корені зливаються


def loop(k: int, n: int = 160, radius: float = 0.12) -> np.ndarray:
    """Шлях у площині t: від 0 до точки розгалуження k, навколо неї (проти стрілки) і назад."""
    u = BRANCH[k] / abs(BRANCH[k])
    stop = BRANCH[k] - radius * u
    line = np.linspace(0, 1, n // 3) * stop
    a = np.linspace(0, 2 * np.pi, n - 2 * len(line))
    return np.concatenate([line, BRANCH[k] - radius * u * np.exp(1j * a), line[::-1]])


def path_commutator(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Спершу a, потім b, потім обидва у зворотний бік."""
    return np.concatenate([a, b, a[::-1], b[::-1]])


def follow_roots(path: np.ndarray) -> np.ndarray:
    """Корені z⁵ − z + t уздовж шляху, неперервно: кроки Ньютона від попередніх положень."""
    z = np.array([0, 1, 1j, -1, -1j], complex)
    out = []
    for t in path:
        for _ in range(4):
            z = z - (z**5 - z + t) / (5 * z**4 - 1)
        out.append(z)
    return np.array(out)


def monodromy(path: np.ndarray) -> Perm:
    z = follow_roots(path)
    return tuple(int(np.argmin(np.abs(z[0] - w))) for w in z[-1])


def follow_radical(values: np.ndarray, n: int) -> np.ndarray:
    """Неперервна гілка кореня степеня n з ненульових значень уздовж шляху."""
    angle = np.unwrap(np.angle(values))
    return np.abs(values) ** (1 / n) * np.exp(1j * angle / n)


# ── Електрон у ґратці й магнітному полі ─────────────────────────────────────────────────────


def harper(p: int, q: int, kx: float = 0.0, ky: float = 0.0) -> np.ndarray:
    """Матриця q × q: потік 2πp/q крізь клітинку."""
    h = np.diag(2 * np.cos(2 * np.pi * p * np.arange(q) / q + ky)).astype(complex)
    for k in range(q):
        h[k, (k + 1) % q] += np.exp(1j * kx)
        h[(k + 1) % q, k] += np.exp(-1j * kx)
    return h


def bands(p: int, q: int) -> np.ndarray:
    """Краї q смуг спектра: масив (q, 2)."""
    a = np.linalg.eigvalsh(harper(p, q))
    b = np.linalg.eigvalsh(harper(p, q, np.pi / q, np.pi / q))
    return np.sort(np.stack([a, b], axis=1), axis=1)


def lattice_operators(n: int, p: int, q: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Тор n × n (q | n): гамільтоніан і дві магнітні трансляції, що з ним комутують."""
    phase = np.exp(2j * np.pi * p / q)
    x, y = np.divmod(np.arange(n * n), n)
    size = range(n * n)
    hop_x, hop_y, t_x, t_y = (np.zeros((n * n, n * n), complex) for _ in range(4))
    right, up = (x + 1) % n * n + y, x * n + (y + 1) % n
    hop_x[right, size] = 1
    hop_y[up, size] = phase**x
    t_x[right, size] = phase**y
    t_y[up, size] = 1
    return hop_x + hop_y + (hop_x + hop_y).conj().T, t_x, t_y
