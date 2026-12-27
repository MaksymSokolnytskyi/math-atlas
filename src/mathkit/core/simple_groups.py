"""Прості групи (Вінберг, гл. 10 §5): перевірка простоти за розмірами класів, композиційний ряд;
прикладне — тасування і M₁₂, код Геммінга, квантові вентилі, спінова луна."""

from __future__ import annotations

import itertools
import math
from collections import Counter
from collections.abc import Iterable, Sequence

import numpy as np

from mathkit.core.group_actions import axis_rotation, conjugacy_classes
from mathkit.core.groups import Perm, generate, identity, inv, mul, sign


def conjugate(g: Perm, s: Perm) -> Perm:
    """gsg⁻¹."""
    return mul(mul(g, s), inv(g))


def alternating(n: int) -> list[Perm]:
    """A_n — парні підстановки."""
    return [p for p in itertools.permutations(range(n)) if sign(p) == 1]


def union_orders(sizes: Sequence[int]) -> set[int]:
    """Порядки об'єднань класів спряженості, що містять одиницю і ділять порядок групи."""
    order, rest = sum(sizes), list(sizes)
    rest.remove(1)
    reach = 1 << 1  # біт k — «сума k досяжна»
    for s in rest:
        reach |= reach << s
    return {d for d in range(1, order + 1) if order % d == 0 and reach >> d & 1}


def normal_closure(s: Perm, group: Iterable[Perm]) -> frozenset[Perm]:
    """Найменша нормальна підгрупа, що містить s."""
    return generate({conjugate(g, s) for g in group}, mul, identity(len(s)))


def normal_subgroups(group: Sequence[Perm]) -> set[frozenset[Perm]]:
    """Усі нормальні підгрупи: замикання класів і їхні добутки."""
    e = identity(len(group[0]))
    base = {normal_closure(next(iter(c)), group) for c in conjugacy_classes(group)}
    out = {frozenset([e])} | base
    while True:
        new = {generate(a | b, mul, e) for a in out for b in base if not (a <= b or b <= a)} - out
        if not new:
            return out
        out |= new


def composition_series(group: Sequence[Perm], pick=max) -> list[frozenset[Perm]]:
    """G ⊃ G₁ ⊃ … ⊃ {e}: щоразу максимальна нормальна підгрупа; pick обирає серед них."""
    out = [frozenset(group)]
    while len(out[-1]) > 1:
        proper = [n for n in normal_subgroups(sorted(out[-1])) if n != out[-1]]
        top = [n for n in proper if not any(n < m for m in proper)]
        out.append(pick(top, key=lambda n: (len(n), sorted(n))))
    return out


def factor_orders(series: Sequence[Iterable[Perm]]) -> list[int]:
    return [len(a) // len(b) for a, b in itertools.pairwise(series)]


# ── Повороти простору ────────────────────────────────────────────────────────────────────────


def angle(r: np.ndarray) -> float:
    """Кут повороту в [0, π]; стійко біля нуля."""
    s = np.linalg.norm([r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]]) / 2
    return math.atan2(s, (np.trace(r) - 1) / 2)


def tilt(alpha: float, theta: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Доведення для SO₃: s — поворот на α навколо z, вісь m під кутом θ. Повертає (m, sm, h = (gsg⁻¹)s⁻¹)."""
    s = axis_rotation(np.array([0, 0, 1.0]), alpha)
    m = np.array([math.sin(theta), 0, math.cos(theta)])
    g = axis_rotation(m, math.pi)
    return m, s @ m, g @ s @ g.T @ s.T


def echo_residue(alpha: float, delta: float) -> float:
    """Залишковий кут після луни, якщо вісь π-імпульсу відхилено на δ: sin(ρ/4) = |sin(α/2) sin δ|."""
    return 4 * math.asin(abs(math.sin(alpha / 2) * math.sin(delta)))


# ── Дванадцять карт: група M₁₂ ──────────────────────────────────────────────────────────────


def flip(n: int = 12) -> Perm:
    """Перевернути стос."""
    return tuple(n - 1 - t for t in range(n))


def monge(n: int = 12) -> Perm:
    """Тасування Монжа: карта з місця t іде на місце min(2t, 2n − 1 − 2t)."""
    return tuple(min(2 * t, 2 * n - 1 - 2 * t) for t in range(n))


def close(gens: Sequence[Perm]) -> np.ndarray:
    """Уся група, породжена підстановками (до 16 точок): пошук у ширину масивами numpy."""
    n = len(gens[0])
    w = 16 ** np.arange(n, dtype=np.uint64)
    gens = np.array(gens, dtype=np.uint8)
    seen = front = np.arange(n, dtype=np.uint8)[None]
    codes = (seen * w).sum(1, dtype=np.uint64)
    while len(front):
        new = np.concatenate([g[front] for g in gens])
        c = (new * w).sum(1, dtype=np.uint64)
        c, first = np.unique(c, return_index=True)
        fresh = ~np.isin(c, codes)
        front = new[first][fresh]
        codes = np.concatenate([codes, c[fresh]])
        seen = np.concatenate([seen, front])
    return seen


def class_sizes(group: np.ndarray, gens: Sequence[Perm]) -> list[int]:
    """Розміри класів спряженості великої групи: орбіти спряження твірними."""
    n = group.shape[1]
    w = 16 ** np.arange(n, dtype=np.uint64)
    code = (group * w).sum(1, dtype=np.uint64)
    order = np.argsort(code)
    label = np.arange(len(group))
    maps = []
    for g in np.array(gens, dtype=np.uint8):
        inverse = np.argsort(g)
        image = g[group][:, inverse]
        maps.append(order[np.searchsorted(code, (image * w).sum(1, dtype=np.uint64), sorter=order)])
    while True:
        old = label.copy()
        for m in maps:
            np.minimum.at(label, m, label.copy())
            label = np.minimum(label, label[m])
        if (label == old).all():
            return sorted(Counter(label.tolist()).values())


def fixed_points(group: np.ndarray) -> np.ndarray:
    """Скільки карт кожна підстановка лишає на місці."""
    return (group == np.arange(group.shape[1])).sum(1)


# ── Код Геммінга і площина Фано ─────────────────────────────────────────────────────────────


def fano_lines() -> list[tuple[int, int, int]]:
    """Прямі площини Фано на точках 1…7: трійки з нульовим побітовим xor."""
    return [t for t in itertools.combinations(range(1, 8), 3) if t[0] ^ t[1] ^ t[2] == 0]


def hamming_code() -> set[tuple[int, ...]]:
    """16 слів довжини 7, у яких xor номерів одиничних позицій дорівнює нулю."""
    out = set()
    for w in itertools.product((0, 1), repeat=7):
        s = 0
        for k, b in enumerate(w, 1):
            s ^= k * b
        if s == 0:
            out.add(w)
    return out


def fano_group() -> list[Perm]:
    """Перестановки семи точок, що переводять прямі в прямі."""
    lines = {frozenset(k - 1 for k in t) for t in fano_lines()}
    return [
        p
        for p in itertools.permutations(range(7))
        if all(frozenset(p[i] for i in t) in lines for t in lines)
    ]


# ── Вентилі H і T ───────────────────────────────────────────────────────────────────────────

GATE_T = axis_rotation(np.array([0, 0, 1.0]), math.pi / 4)
GATE_H = axis_rotation(np.array([1.0, 0, 1]) / math.sqrt(2), math.pi)


def gate_words(t_count: int) -> list[np.ndarray]:
    """Різні повороти, складені з H і T, за кількістю T: рівень k — нові при k вентилях T."""
    clifford = _saturate([np.eye(3)], [GATE_H, GATE_T @ GATE_T])
    levels, seen = [clifford], {_key(r) for r in clifford}
    for _ in range(t_count):
        new = []
        for r in levels[-1]:
            for c in clifford:
                x = c @ GATE_T @ r
                if (k := _key(x)) not in seen:
                    seen.add(k)
                    new.append(x)
        levels.append(np.array(new))
    return levels


def _key(r: np.ndarray) -> bytes:
    return (np.round(r, 5) + 0.0).tobytes()


def _saturate(start: list[np.ndarray], gens: list[np.ndarray]) -> np.ndarray:
    out, seen, i = list(start), {_key(r) for r in start}, 0
    while i < len(out):
        for g in gens:
            x = g @ out[i]
            if (k := _key(x)) not in seen:
                seen.add(k)
                out.append(x)
        i += 1
    return np.array(out)
