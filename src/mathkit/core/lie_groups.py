"""Лінійні групи Лі: дотичний простір, розмірність, компоненти, параметри.

* `tangent` — розв'язки продиференційованих рівнянь групи; звідси розмірність;
* `gap`, `lens`, `three_piece` — оптика променів як група матриць з визначником 1;
* `leg_jacobian` — платформа на шести ногах: як швидкості ніг залежать від руху;
* `train_layers` — глибока лінійна мережа з шарів, близьких до одиничної матриці;
* `split_unitary`, `apply_mesh` — унітарна матриця як сітка дільників променя.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def tangent(equations: Callable, n: int, complex_entries: bool = False, step: float = 1e-6):
    """Базис T(G): матриці X, на яких похідна рівнянь в одиниці нульова (рядки — X)."""
    units = list(np.eye(n * n).reshape(-1, n, n).astype(complex))
    if complex_entries:
        units += [1j * u for u in units]

    def value(g):
        out = np.ravel(np.asarray(equations(g), complex))
        return np.concatenate([out.real, out.imag])

    one = np.eye(n)
    columns = [(value(one + step * u) - value(one - step * u)) / (2 * step) for u in units]
    _, s, vt = np.linalg.svd(np.array(columns).T)
    rank = int((s > 1e-6).sum())
    return np.tensordot(vt[rank:], np.array(units), 1)


# ── Оптика променів: стан (висота, кут) ─────────────────────────────────────────


def gap(d: float):
    """Вільний проміжок довжини d."""
    return np.array([[1.0, d], [0, 1]])


def lens(f: float):
    """Тонка лінза з фокусною відстанню f."""
    return np.array([[1.0, 0], [-1 / f, 1]])


def three_piece(m):
    """(a, f, b): матриця з m[1,0] ≠ 0 як проміжок a, лінза f, проміжок b (a — на виході)."""
    (p, _), (c, q) = m
    return (p - 1) / c, -1 / c, (q - 1) / c


# ── Платформа на шести ногах ────────────────────────────────────────────────────


def hexagon(radius: float, spread: float, turn: float = 0.0):
    """Шість точок трьома парами: spread — півкут між точками пари."""
    centres = np.arange(3) * 2 * np.pi / 3 + turn
    angles = np.ravel(np.stack([centres - spread, centres + spread], 1))
    return np.stack([radius * np.cos(angles), radius * np.sin(angles), 0 * angles], 1)


def stewart(big: float = 2.0, small: float = 1.0, spread: float = 0.15):
    """Основа й платформа; ноги однієї нижньої пари розходяться до різних верхніх пар."""
    return hexagon(big, spread), np.roll(hexagon(small, spread, np.pi / 3), 1, axis=0)


def leg_jacobian(base, plate, shift, turn=None):
    """Рядок ноги: (u, r × u), де u — напрям ноги, r — точка кріплення від центра платформи."""
    turn = np.eye(3) if turn is None else turn
    arms = plate @ np.asarray(turn).T
    legs = arms + shift - base
    unit = legs / np.linalg.norm(legs, axis=1, keepdims=True)
    return np.hstack([unit, np.cross(arms, unit)])


# ── Компоненти зв'язності й навчання ────────────────────────────────────────────


def train_layers(target, layers: int = 8, steps: int = 4000, rate: float = 0.02, seed: int = 0):
    """Градієнтний спуск для добутку шарів E + A_k; повертає історію (похибка, добуток)."""
    n = len(target)
    rng = np.random.default_rng(seed)
    w = np.eye(n) + 0.05 * rng.normal(size=(layers, n, n))
    history = []
    for _ in range(steps):
        left = [np.eye(n)]
        for a in w[:-1]:
            left.append(a @ left[-1])
        right = [np.eye(n)]
        for a in w[:0:-1]:
            right.append(right[-1] @ a)
        right = right[::-1]
        product = right[0] @ w[0]
        gap_ = product - target
        history.append((float((gap_**2).sum()), product))
        grads = np.array([r.T @ gap_ @ p.T for r, p in zip(right, left, strict=True)])
        w = w - rate * grads
    return history


# ── Унітарна матриця як сітка дільників променя ─────────────────────────────────


def splitter(n: int, i: int, theta: float, phi: float):
    """Фазовий зсув φ на каналі i, потім дільник променя для каналів i, i + 1."""
    out = np.eye(n, dtype=complex)
    c, s, w = np.cos(theta), np.sin(theta), np.exp(1j * phi)
    out[i : i + 2, i : i + 2] = [[w * c, -s], [w * s, c]]
    return out


def split_unitary(u):
    """U = D·T_k⋯T_1: список (i, θ, φ) у порядку проходження світла і фази D."""
    u = np.array(u, complex)
    n = len(u)
    gates = []
    for row in range(n - 1, 0, -1):
        for col in range(row):
            a, b = u[row, col], u[row, col + 1]
            theta, phi = np.arctan2(abs(a), abs(b)), np.angle(a) - np.angle(b)
            u = u @ splitter(n, col, theta, phi).conj().T
            gates.append((col, float(theta), float(phi)))
    return gates, np.angle(np.diag(u))


def apply_mesh(gates, phases, state):
    """Стани світла після кожного дільника (перший — вхід, останній — з кінцевими фазами)."""
    state = np.asarray(state, complex)
    out = [state]
    for i, theta, phi in gates:
        out.append(splitter(len(state), i, theta, phi) @ out[-1])
    out.append(np.exp(1j * np.asarray(phases)) * out[-1])
    return out


# ── Одна симетрія — одна збережна величина ──────────────────────────────────────


def coil_motion(start, velocity, pitch: float, steps: int, h: float = 0.004, depth: float = 4.0):
    """Частинка маси 1 у полі гвинтової лінії радіуса 1; повертає положення й швидкості."""
    k = 2 * np.pi / pitch

    def force(r):
        x, y, z = r
        dx, dy = x - np.cos(k * z), y - np.sin(k * z)
        well = depth * np.exp(-(dx**2 + dy**2))
        along = dx * k * np.sin(k * z) - dy * k * np.cos(k * z)
        return -2 * well * np.array([dx, dy, along]) - 0.2 * np.array([x, y, 0])

    r, v = np.array(start, float), np.array(velocity, float)
    path = [(r, v)]
    push = force(r)
    for _ in range(steps):
        half = v + h / 2 * push
        r = r + h * half
        push = force(r)
        v = half + h / 2 * push
        path.append((r, v))
    return np.array([p for p, _ in path]), np.array([q for _, q in path])
