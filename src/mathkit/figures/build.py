"""Збірка рисунків з кешем за хешем джерела і маніфестом для відтворюваності.

Хеш рисунка = його модуль + транзитивне замикання імпортованих модулів `mathkit` (core/, viz/,
сусідні модулі рисунків) + стиль рендеру viz/style.py + kind/seed/fps + версії бібліотек.
Тобто зміна будь-чого, що могло вплинути на картинку, перезбирає її; новий чи змінений модуль core/,
якого рисунок не імпортує, — ні. Збірка паралельна: рисунки рендеряться в окремих процесах.
"""

from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import numpy as np
from matplotlib.animation import PillowWriter

from mathkit import paths
from mathkit.figures import FigureSpec, discover
from mathkit.viz import style

_PKG = Path(__file__).resolve().parents[1]
_DEPS = ("numpy", "scipy", "matplotlib", "manim")
# Налаштування рендеру входять у хеш: змінив якість/формат — рисунки перезберуться.
MANIM_QUALITY = "-qm"  # 720p30
WEBP = {"quality": 80, "method": 6}  # анімований WebP: удвічі менший за GIF, крутиться сам
RENDER_SETTINGS = f"svg:bbox=tight|webp:pillow:opaque:{WEBP}|manim:{MANIM_QUALITY}:mp4"


def _versions() -> dict[str, str]:
    out = {"python": sys.version.split()[0]}
    for dep in _DEPS:
        try:
            out[dep] = version(dep)
        except PackageNotFoundError:
            pass
    return out


def _file_of(module: str) -> Path | None:
    """`mathkit.core.series` → src/mathkit/core/series.py (або …/__init__.py); чужі модулі — None."""
    if module != "mathkit" and not module.startswith("mathkit."):
        return None
    rel = Path(*module.split(".")[1:])
    for cand in (_PKG / rel.with_suffix(".py"), _PKG / rel / "__init__.py"):
        if cand.is_file():
            return cand
    return None


@cache
def _direct_deps(path: Path) -> frozenset[Path]:
    deps: set[Path] = set()
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            # `from mathkit.core import series` — це підмодуль; `from mathkit.core.x import f` — модуль x
            names = [node.module] + [f"{node.module}.{a.name}" for a in node.names]
        else:
            continue
        for name in names:
            f = _file_of(name)
            if f is not None and f != path:
                deps.add(f)
    return frozenset(deps)


def _closure(path: Path) -> list[Path]:
    seen: set[Path] = set()
    stack = [path]
    while stack:
        f = stack.pop()
        if f in seen:
            continue
        seen.add(f)
        stack.extend(_direct_deps(f))
    return sorted(seen)


def shared_digest() -> str:
    """Хеш стилю рендеру (viz/__init__.py, viz/style.py) — він діє на всі рисунки.

    Решта viz/ (spin, diagrams, manim_base) входить у хеш лише тих рисунків, що її імпортують."""
    h = hashlib.sha256()
    for f in (_PKG / "viz" / "__init__.py", _PKG / "viz" / "style.py"):
        h.update(f.relative_to(_PKG).as_posix().encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def source_hash(spec: FigureSpec, shared: str | None = None) -> str:
    h = hashlib.sha256()
    h.update((shared or shared_digest()).encode())
    for f in _closure(spec.module_file.resolve()):
        h.update(f.relative_to(_PKG).as_posix().encode())
        h.update(f.read_bytes())
    h.update(f"{spec.id}|{spec.kind}|{spec.seed}|{spec.fps}|{RENDER_SETTINGS}".encode())
    deps = _versions()
    if spec.kind != "manim":
        deps.pop("manim", None)  # версія Manim не впливає на matplotlib-рисунки
    h.update(json.dumps(deps, sort_keys=True).encode())
    return h.hexdigest()[:16]


def load_manifest(path: Path = paths.MANIFEST) -> dict[str, dict]:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


class _WebPWriter(PillowWriter):
    """PillowWriter обирає формат за розширенням файлу; додаємо якість WebP і нескінченний цикл."""

    def finish(self) -> None:
        self._frames[0].save(
            self.outfile, save_all=True, append_images=self._frames[1:],
            duration=int(1000 / self.fps), loop=0, **WEBP,
        )  # fmt: skip


def _stable_ids(svg: Path) -> None:
    """Рамки обрізання й маркери нумеруємо за порядком появи.

    matplotlib називає їх хешем координат, а розкладка (constrained layout) обчислює ті координати
    з точністю до останнього біта — тож однаковий малюнок інколи діставав різні назви."""
    names: dict[bytes, bytes] = {}
    text = re.sub(
        rb'(id="|#)([pm][0-9a-f]{10})(?=[")])',
        lambda m: m[1] + names.setdefault(m[2], b"%c%d" % (m[2][0], len(names) + 1)),
        svg.read_bytes(),
    )
    svg.write_bytes(text)


def _render(spec: FigureSpec, out: Path) -> None:
    style.use()
    rng = np.random.default_rng(spec.seed)
    if spec.kind == "svg":
        style.save(spec.obj(rng), out)
        _stable_ids(out)
    elif spec.kind == "webp":
        import matplotlib.pyplot as plt

        # Суцільне тло: прозорі кадри анімації не стирають попередні — текст і точки «наповзають».
        spec.obj(rng).save(
            out,
            writer=_WebPWriter(fps=spec.fps),
            savefig_kwargs={"transparent": False, "facecolor": style.PAPER},
        )
        plt.close("all")
    elif spec.kind == "manim":
        _render_manim(spec, out)
    else:  # pragma: no cover
        raise ValueError(spec.kind)


def _render_manim(spec: FigureSpec, out: Path) -> None:
    media = paths.CACHE / "manim"
    env = {**os.environ, "MATHKIT_SEED": str(spec.seed), "PYTHONWARNINGS": "ignore::SyntaxWarning"}
    cmd = [
        sys.executable, "-m", "manim", "render", MANIM_QUALITY, "-v", "WARNING", "--format", "mp4",
        "--media_dir", str(media), "-o", spec.id, str(spec.module_file), spec.obj.__name__,
    ]  # fmt: skip
    subprocess.run(cmd, check=True, env=env, cwd=paths.ROOT)
    produced = next(media.rglob(f"{spec.id}.mp4"))
    shutil.copyfile(produced, out)


def _render_by_id(fid: str, out: str) -> str:
    """Точка входу робочого процесу: реєстр відкриваємо заново (FigureSpec не серіалізується)."""
    _render(discover()[fid], Path(out))
    return fid


def build(
    ids: list[str] | None = None,
    *,
    force: bool = False,
    out_dir: Path = paths.ASSETS,
    manifest_path: Path | None = None,
    jobs: int | None = None,
) -> list[tuple[str, str]]:
    """Повертає [(id, 'built' | 'cached')]. Маніфест оновлюється для зібраних рисунків.

    `jobs` — кількість процесів (за замовчуванням ядра − 1; 1 — послідовно, у цьому процесі)."""
    registry = discover()
    manifest_path = manifest_path or out_dir / paths.MANIFEST.name
    manifest = load_manifest(manifest_path)
    selected = [registry[i] for i in ids] if ids else list(registry.values())
    shared = shared_digest()
    report: list[tuple[str, str]] = []
    todo: list[tuple[FigureSpec, str]] = []
    for spec in selected:
        digest = source_hash(spec, shared)
        out = out_dir / spec.filename
        if not force and out.exists() and manifest.get(spec.id, {}).get("hash") == digest:
            report.append((spec.id, "cached"))
        else:
            todo.append((spec, digest))
    out_dir.mkdir(parents=True, exist_ok=True)
    jobs = jobs or max(1, (os.cpu_count() or 2) - 1)
    if jobs == 1 or len(todo) <= 1:
        for spec, _ in todo:
            _render(spec, out_dir / spec.filename)
    else:
        # Порядок обходу множин залежить від сіду хешування рядків; фіксуємо його для робочих
        # процесів (вони успадковують середовище), щоб байти рисунка не залежали від процесу.
        os.environ.setdefault("PYTHONHASHSEED", "0")
        with ProcessPoolExecutor(max_workers=min(jobs, len(todo))) as pool:
            futures = [
                pool.submit(_render_by_id, spec.id, str(out_dir / spec.filename))
                for spec, _ in todo
            ]
            for fut in futures:
                fut.result()  # перший виняток — назовні, як і в послідовній збірці
    for spec, digest in todo:
        deps = _versions()
        if spec.kind != "manim":
            deps.pop("manim", None)
        manifest[spec.id] = {
            "file": spec.filename,
            "node": spec.node,
            "kind": spec.kind,
            "seed": spec.seed,
            "hash": digest,
            "source": spec.module_file.relative_to(paths.ROOT).as_posix(),
            "versions": deps,
        }
        report.append((spec.id, "built"))
    # рисунки, яких більше немає в реєстрі, прибираємо з маніфесту (файли — вручну, свідомо)
    manifest = {k: v for k, v in sorted(manifest.items()) if k in registry}
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report
