"""Реєстр рисунків.

Кожен рисунок — функція (або клас сцени Manim) з декоратором @figure і стабільним id.
У нотатці він вставляється як ![[<id>.<ext>]]; файл кладе в vault/assets/ лише `mathkit build`.

    @figure("an.02.12-cobweb", node="an.02.12", caption="…")
    def cobweb(rng): ...            # повертає matplotlib Figure → .svg

    @figure("an.02.12-cobweb-anim", node="an.02.12", kind="webp", fps=2)
    def cobweb_anim(rng): ...       # повертає matplotlib Animation → анімований .webp

    @figure("an.02.12-orbit", node="an.02.12", kind="manim")
    class Orbit(Scene): ...         # сцена Manim → .mp4 (потрібна група `anim`)

Модулі з рисунками лежать у mathkit/figures/<track>/ і називаються за главою: an_02_topology.py.
"""

from __future__ import annotations

import importlib
import pkgutil
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

Kind = Literal["svg", "webp", "manim"]
EXT: dict[str, str] = {"svg": "svg", "webp": "webp", "manim": "mp4"}


@dataclass(frozen=True)
class FigureSpec:
    id: str
    node: str
    kind: Kind
    seed: int
    fps: int
    caption: str
    obj: Callable[..., Any] | type
    module_file: Path

    @property
    def filename(self) -> str:
        return f"{self.id}.{EXT[self.kind]}"


REGISTRY: dict[str, FigureSpec] = {}


def figure(
    id: str,
    *,
    node: str,
    kind: Kind = "svg",
    seed: int = 0,
    fps: int = 12,
    caption: str = "",
) -> Callable[[Any], Any]:
    def register(obj: Any) -> Any:
        if id in REGISTRY:
            raise ValueError(f"рисунок '{id}' зареєстровано двічі")
        if not id.startswith(node + "-"):
            raise ValueError(f"id рисунка '{id}' має починатися з вузла '{node}-'")
        module = importlib.import_module(obj.__module__)
        REGISTRY[id] = FigureSpec(id, node, kind, seed, fps, caption, obj, Path(module.__file__))
        return obj

    return register


SKIPPED: dict[str, str] = {}  # модуль → причина (напр. не встановлено Manim)


def discover() -> dict[str, FigureSpec]:
    """Імпортує всі модулі з рисунками, щоб декоратори зареєструвалися.

    Сцени Manim тримаємо в окремих модулях *_manim.py: без групи `anim` вони
    пропускаються (див. SKIPPED), а решта рисунків збирається як завжди.
    """
    pkg = importlib.import_module(__name__)
    for info in pkgutil.walk_packages(pkg.__path__, prefix=f"{__name__}."):
        if info.name.endswith(".build"):
            continue
        try:
            importlib.import_module(info.name)
        except ModuleNotFoundError as e:
            if e.name != "manim":
                raise
            SKIPPED[info.name] = "Manim не встановлено: uv sync --group anim"
    return REGISTRY
