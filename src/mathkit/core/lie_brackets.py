"""Комутатор матриць, приєднане представлення і їхні наслідки (Вінберг, гл. 12 §3).

* `bracket`, `group_commutator`, `adjoint`, `ad` — чотири означення параграфа;
* `rotation_vector`, `wobble`, `gyro_track` — дрон, що тремтить: справжній поворот за вимірами;
* `roll` — куля котиться столом уздовж ламаної;
* `belt` — орієнтація кабелю на частці s шляху від стіни до осі, що обертається;
* `boost`, `wigner_angle` — розгін у (t, x, y) і поворот від двох розгонів.
"""

from __future__ import annotations

import itertools
import math

import numpy as np

from mathkit.core.constant_ode import expm
from mathkit.core.exponential_map import turn


def bracket(a, b):
    return a @ b - b @ a


def group_commutator(g, h):
    return g @ h @ np.linalg.inv(g) @ np.linalg.inv(h)


def adjoint(g, basis):
    """Матриця Ad(g) в заданому базисі T(G)."""
    flat = np.array([np.ravel(b) for b in basis]).T
    images = np.array([np.ravel(g @ b @ np.linalg.inv(g)) for b in basis]).T
    return np.linalg.lstsq(flat, images, rcond=None)[0]


def ad(a, basis):
    flat = np.array([np.ravel(b) for b in basis]).T
    images = np.array([np.ravel(bracket(a, b)) for b in basis]).T
    return np.linalg.lstsq(flat, images, rcond=None)[0]


def rotation_vector(g):
    """w з ‖w‖ < π, для якого g = turn(w)."""
    axis = np.array([g[2, 1] - g[1, 2], g[0, 2] - g[2, 0], g[1, 0] - g[0, 1]]) / 2
    sine = float(np.linalg.norm(axis))
    angle = math.atan2(sine, (np.trace(g) - 1) / 2)
    return axis if sine < 1e-12 else axis * angle / sine


# ── Дрон, що тремтить ───────────────────────────────────────────────────────────


def wobble(t, tilt: float, frequency: float):
    """Кутова швидкість у корпусі: вектор сталої довжини, що обертається в площині xy."""
    w = 2 * math.pi * frequency
    return tilt * w * np.array([math.cos(w * t), math.sin(w * t), 0.0])


def gyro_track(tilt: float, frequency: float, seconds: float, rate: float, inner: int = 1):
    """Орієнтація за середніми швидкостями на кроках 1/rate (inner — точність середнього)."""
    g = np.eye(3)
    h = 1 / rate
    w = 2 * math.pi * frequency
    for k in range(round(seconds * rate)):
        a, b = k * h, (k + 1) * h
        angles = tilt * np.array(
            [math.sin(w * b) - math.sin(w * a), math.cos(w * a) - math.cos(w * b), 0]
        )
        for _ in range(inner):
            g = g @ turn(angles / inner)
    return g


# ── Куля на столі ───────────────────────────────────────────────────────────────


def roll(points, radius: float = 1.0):
    """Поворот кулі, що прокотилася без ковзання вздовж ламаної."""
    g = np.eye(3)
    for a, b in itertools.pairwise(np.asarray(points, float)):
        dx, dy = (b - a) / radius
        g = turn([-dy, dx, 0]) @ g
    return g


# ── Кабель до осі, що обертається ───────────────────────────────────────────────


def belt(phase: float, s: float):
    """s = 0 — вісь (обертається вдвічі швидше за phase), s = 1 — стіна (нерухома)."""
    flip = turn([math.pi * s, 0, 0])
    return turn([0, 0, phase]) @ flip @ turn([0, 0, phase]) @ flip.T


# ── Розгони ─────────────────────────────────────────────────────────────────────


def boost(vx: float, vy: float):
    """Перетворення Лоренца у (t, x, y); швидкості в частках c."""
    v = math.hypot(vx, vy)
    if v == 0:
        return np.eye(3)
    r = math.atanh(v) / v
    return expm(np.array([[0, r * vx, r * vy], [r * vx, 0, 0], [r * vy, 0, 0]]))


def wigner_angle(first, second) -> float:
    """Кут повороту, що лишається від двох розгонів, коли прибрати один прямий."""
    g = boost(*first) @ boost(*second)
    total = g[1:, 0] / g[0, 0]
    rest = boost(*(-total)) @ g
    return math.atan2(rest[2, 1], rest[1, 1])


# ── Маятник Фуко ────────────────────────────────────────────────────────────────


def carry(points):
    """Перенесення вздовж ланцюжка точок сфери найкоротшими поворотами: списки поворотів."""
    out = [np.eye(3)]
    for a, b in itertools.pairwise(np.asarray(points, float)):
        axis = np.cross(a, b)
        sine = float(np.linalg.norm(axis))
        step = np.eye(3) if sine < 1e-15 else turn(axis * math.atan2(sine, float(a @ b)) / sine)
        out.append(step @ out[-1])
    return out


def pendulum(latitude: float, count: int = 720):
    """Точки паралелі за добу і напрям площини хитання в них (спочатку — на північ)."""
    t = np.linspace(0, 2 * math.pi, count + 1)
    c, s = math.cos(latitude), math.sin(latitude)
    points = np.stack([c * np.cos(t), c * np.sin(t), s + 0 * t], 1)
    north = np.array([-s, 0, c])
    return points, np.array([g @ north for g in carry(points)])
