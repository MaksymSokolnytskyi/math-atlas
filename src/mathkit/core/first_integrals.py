"""Похідна вздовж поля, комутатор, перші інтеграли: рух у полі тяжіння й у магнітному полі,
дискретні схеми, що зберігають і не зберігають енергію, вільне тверде тіло."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

from mathkit.core.pushforward import jacobian

# ── Похідна Лі й комутатор ────────────────────────────────────────────────────────────────


def lie_derivative(f: Callable, v: Callable, x, h: float = 1e-5) -> float:
    """(L_v f)(x): похідна f уздовж вектора v(x)."""
    x = np.asarray(x, dtype=float)
    step = h * np.asarray(v(x), dtype=float)
    return float((f(x + step) - f(x - step)) / (2 * h))


def bracket(a: Callable, b: Callable, x) -> np.ndarray:
    """[a, b] = L_a b − L_b a (покомпонентно), знак — як у Арнольда: L_a L_b − L_b L_a = L_[a,b]."""
    x = np.asarray(x, dtype=float)
    return jacobian(b, x) @ np.asarray(a(x)) - jacobian(a, x) @ np.asarray(b(x))


def loop_defect(flow_a: Callable, flow_b: Callable, x, eps: float) -> np.ndarray:
    """Куди потрапимо, пройшовши a, b, −a, −b по eps, мінус початкова точка; ≈ eps²[a, b]."""
    y = flow_b(eps, flow_a(eps, np.asarray(x, dtype=float)))
    return flow_b(-eps, flow_a(-eps, y)) - x


# ── Пролітна відстань ───────────────────────────────────────────────────────────────


def closest_approach(b, speed: float, mu: float = 398600.0) -> np.ndarray:
    """Найменша відстань до центра для тіла зі швидкістю speed на нескінченності й прицільною відстанню b."""
    a = mu / speed**2
    return np.hypot(a, b) - a


def capture_distance(radius: float, speed: float, mu: float = 398600.0) -> float:
    """Найбільша прицільна відстань, за якої тіло ще влучає в кулю радіуса radius."""
    return radius * math.sqrt(1 + 2 * mu / (radius * speed**2))


# ── Магнітний шар ─────────────────────────────────────────────────────────────────────────


def rigidity(kinetic: float, rest: float = 0.938272) -> float:
    """p/q протона, Тл·м; енергії в ГеВ."""
    return math.sqrt(kinetic * (kinetic + 2 * rest)) / 0.299792458


def layer_path(
    angle: float, strength: float, width: float, steps: int = 4000, ds: float = 0.002
) -> np.ndarray:
    """Траєкторія частинки, що входить під кутом angle у шар 0 < x < width з полем; strength = B·q/p, 1/м."""
    x, y, a = -0.4, -0.4 * math.tan(angle), angle
    out = [(x, y)]
    for _ in range(steps):
        turn = strength * ds if 0 <= x <= width else 0.0
        a += turn / 2
        x, y = x + ds * math.cos(a), y + ds * math.sin(a)
        a += turn / 2
        out.append((x, y))
        if x < -0.4 or x > width + 0.4:
            break
    return np.array(out).T


# ── Дискретний осцилятор ──────────────────────────────────────────────────────────────────


def discrete_oscillator(h: float, steps: int, symplectic: bool) -> np.ndarray:
    """ẋ = p, ṗ = −x: схема Ейлера або «спершу p, потім x»."""
    x, p = 1.0, 0.0
    out = [(x, p)]
    for _ in range(steps):
        if symplectic:
            p -= h * x
            x += h * p
        else:
            x, p = x + h * p, p - h * x
        out.append((x, p))
    return np.array(out).T


# ── Тверде тіло ───────────────────────────────────────────────────────────────────────────


def box_inertia(a: float, b: float, c: float) -> np.ndarray:
    """Моменти інерції бруска a × b × c (на одиницю маси) навколо осей, паралельних a, b, c."""
    return np.array([b * b + c * c, a * a + c * c, a * a + b * b]) / 12


def euler_top(inertia) -> Callable:
    """Рівняння Ейлера I₁ω̇₁ = (I₂ − I₃)ω₂ω₃, …"""
    i, j, k = inertia

    def field(_t, w):
        return np.stack(
            [(j - k) / i * w[1] * w[2], (k - i) / j * w[2] * w[0], (i - j) / k * w[0] * w[1]]
        )

    return field


def flip_rate(inertia) -> float:
    """λ/ω: швидкість росту малого збурення обертання навколо середньої осі."""
    i, j, k = sorted(inertia)
    return math.sqrt((j - i) * (k - j) / (i * k))
