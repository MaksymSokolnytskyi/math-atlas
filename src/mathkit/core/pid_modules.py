"""Модулі над K[t] (Вінберг, гл. 9 §3): форма Сміта поліноміальної матриці, інваріантні множники оператора,
супровідні матриці, перелік канонічних форм над ℤ_p, розчеплення систем лінійних ОДР.

Многочлен — список коефіцієнтів від молодшого; p = None — точна арифметика над ℚ."""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from fractions import Fraction

import numpy as np

from mathkit.core import polynomials as P

PolyMat = list[list[list]]


def _inv(c, p):
    return pow(c, -1, p) if p else Fraction(1) / c


def _monic(f, p):
    return P.scale(_inv(f[-1], p), f, p) if f else []


def pm_eye(n: int) -> PolyMat:
    return [[[1] if i == j else [] for j in range(n)] for i in range(n)]


def pm_mul(a: PolyMat, b: PolyMat, p: int | None = None) -> PolyMat:
    out = []
    for row in a:
        new = []
        for j in range(len(b[0])):
            s: list = []
            for x, r in zip(row, b, strict=True):
                s = P.add(s, P.mul(x, r[j], p), p)
            new.append(s)
        out.append(new)
    return out


def smith_poly(
    c: PolyMat, p: int | None = None, steps: list | None = None
) -> tuple[PolyMat, PolyMat, PolyMat]:
    """(U, D, V): U·C·V = D = diag(u₁, …), uᵢ | uᵢ₊₁, зведені; U, V оборотні над K[t] (теорема 4)."""
    a = [[P.norm(x, p) for x in r] for r in c]
    n, m = len(a), len(a[0])
    u, v = pm_eye(n), pm_eye(m)

    def row_add(i, j, q):
        for mat in (a, u):
            mat[i] = [P.add(x, P.mul(q, y, p), p) for x, y in zip(mat[i], mat[j], strict=True)]

    def col_add(i, j, q):
        for mat in (a, v):
            for r in mat:
                r[i] = P.add(r[i], P.mul(q, r[j], p), p)

    def note():
        if steps is not None and (not steps or steps[-1] != a):
            steps.append([[list(x) for x in r] for r in a])

    note()
    for t in range(min(n, m)):
        while True:
            live = [(len(a[i][j]), i, j) for i in range(t, n) for j in range(t, m) if a[i][j]]
            if not live:
                break
            _, i, j = min(live)  # найменший степінь — у кут
            if i != t:
                for mat in (a, u):
                    mat[t], mat[i] = mat[i], mat[t]
            if j != t:
                for mat in (a, v):
                    for r in mat:
                        r[t], r[j] = r[j], r[t]
            k = _inv(a[t][t][-1], p)
            for mat in (a, u):
                mat[t] = [P.scale(k, x, p) for x in mat[t]]
            note()
            for i in range(t + 1, n):
                row_add(i, t, P.neg(P.divmod_poly(a[i][t], a[t][t], p)[0], p))
            for j in range(t + 1, m):
                col_add(j, t, P.neg(P.divmod_poly(a[t][j], a[t][t], p)[0], p))
            note()
            if any(a[i][t] for i in range(t + 1, n)) or any(a[t][j] for j in range(t + 1, m)):
                continue
            bad = next(
                (
                    i
                    for i in range(t + 1, n)
                    for j in range(t + 1, m)
                    if P.divmod_poly(a[i][j], a[t][t], p)[1]
                ),
                None,
            )
            if bad is None:
                break
            row_add(t, bad, [1])
    return u, a, v


def characteristic_matrix(a: Sequence[Sequence]) -> PolyMat:
    """tI − A: матриця співвідношень K[t]-модуля оператора."""
    return [
        [P.norm([-x, 1]) if i == j else P.norm([-x]) for j, x in enumerate(r)]
        for i, r in enumerate(a)
    ]


def operator_invariants(a: Sequence[Sequence], p: int | None = None) -> list[list]:
    """(18): інваріантні множники u₁ | … | u_m (без одиниць) модуля, пов'язаного з A."""
    d = smith_poly(characteristic_matrix(a), p)[1]
    return [d[i][i] for i in range(len(d)) if len(d[i][i]) != 1]


def similar(a, b, p: int | None = None) -> bool:
    """A ~ B над K ⇔ однакові інваріантні множники."""
    return operator_invariants(a, p) == operator_invariants(b, p)


def companion(h: Sequence, p: int | None = None) -> list[list]:
    """Задача 1: множення на t у K[t]/(h) в базисі [t^{n−1}], …, [t], [1]."""
    n = len(h) - 1
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        out[i][0] = -h[n - 1 - i] % p if p else -h[n - 1 - i]
        if i + 1 < n:
            out[i][i + 1] = 1
    return out


def block_diag(blocks: Sequence[Sequence[Sequence]]) -> list[list]:
    n = sum(len(b) for b in blocks)
    out = [[0] * n for _ in range(n)]
    s = 0
    for b in blocks:
        for i, r in enumerate(b):
            out[s + i][s : s + len(b)] = r
        s += len(b)
    return out


def monic_polys(deg: int, p: int) -> list[list[int]]:
    return [[*c, 1] for c in itertools.product(range(p), repeat=deg)]


def invariant_chains(n: int, p: int) -> list[list[list[int]]]:
    """Усі набори u₁ | u₂ | … | u_m зведених многочленів над ℤ_p із сумою степенів n (задача 4)."""

    def rec(left: int, last: list[int]):
        """Набори частками: u_{i} = u_{i−1}·q."""
        if left == 0:
            yield []
            return
        for d in range(max(1, len(last) - 1), left + 1):
            for q in monic_polys(d - (len(last) - 1), p):
                u = P.mul(last, q, p)
                for rest in rec(left - d, u):
                    yield [u, *rest]

    return list(rec(n, [1]))


def count_similarity_classes(n: int, q: int) -> int:
    """Коефіцієнт при xⁿ у ∏_{k≥1} 1/(1 − q xᵏ)."""
    c = [1] + [0] * n
    for k in range(1, n + 1):
        for i in range(k, n + 1):
            c[i] += q * c[i - k]
    return c[n]


# ── Динаміка: оператор над ℤ₂ як граф, керованість, системи ОДР ─────────────────────────────


def state_map(a: Sequence[Sequence[int]], p: int = 2) -> list[int]:
    """x ↦ Ax на ℤ_pⁿ; стан — число Σ xᵢ pⁱ."""
    a = np.asarray(a)
    n = len(a)
    xs = np.array([[k // p**i % p for i in range(n)] for k in range(p**n)])
    return [int(v) for v in (xs @ a.T % p) @ p ** np.arange(n)]


def cycle_lengths(f: Sequence[int]) -> list[int]:
    """Довжини циклів відображення скінченної множини в себе."""
    alive = set(range(len(f)))
    while True:
        image = {f[x] for x in alive}
        if image == alive:
            break
        alive = image
    out = []
    while alive:
        x = start = alive.pop()
        k = 1
        while f[x] != start:
            x = f[x]
            alive.discard(x)
            k += 1
        out.append(k)
    return sorted(out)


def krylov(a, b) -> np.ndarray:
    """Стовпці b, Ab, …, A^{n−1}b — підмодуль K[t]·b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    cols = [b]
    for _ in range(len(a) - 1):
        cols.append(a @ cols[-1])
    return np.array(cols).T


def det_poly(c: PolyMat, p: int | None = None) -> list:
    """Визначник поліноміальної матриці розкладом за першим рядком."""
    if len(c) == 1:
        return P.norm(c[0][0], p)
    s: list = []
    for j, x in enumerate(c[0]):
        if P.norm(x, p):
            m = P.mul(x, det_poly([[*r[:j], *r[j + 1 :]] for r in c[1:]], p), p)
            s = P.add(s, m if j % 2 == 0 else P.neg(m, p), p)
    return s
