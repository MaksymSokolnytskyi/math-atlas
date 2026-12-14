"""Збірка рисунків з кешем за хешем джерела і маніфестом для відтворюваності.

Хеш рисунка = його модуль + весь core/ і viz/ + kind/seed/fps + версії бібліотек.
Тобто зміна будь-чого, що могло вплинути на картинку, перезбирає її; інакше — пропуск.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import numpy as np
from matplotlib.animation import PillowWriter

from mathkit import paths
from mathkit.figures import FigureSpec, discover
from mathkit.viz import style

_PKG = Path(__file__).resolve().parents[1]
_SHARED = [_PKG / "core", _PKG / "viz"]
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


def shared_digest() -> str:
    h = hashlib.sha256()
    for root in _SHARED:
        for f in sorted(root.rglob("*.py")):
            h.update(f.relative_to(_PKG).as_posix().encode())
            h.update(f.read_bytes())
    return h.hexdigest()


def source_hash(spec: FigureSpec, shared: str | None = None) -> str:
    h = hashlib.sha256()
    h.update((shared or shared_digest()).encode())
    h.update(spec.module_file.read_bytes())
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


def _render(spec: FigureSpec, out: Path) -> None:
    style.use()
    rng = np.random.default_rng(spec.seed)
    if spec.kind == "svg":
        style.save(spec.obj(rng), out)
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


def build(
    ids: list[str] | None = None,
    *,
    force: bool = False,
    out_dir: Path = paths.ASSETS,
    manifest_path: Path | None = None,
) -> list[tuple[str, str]]:
    """Повертає [(id, 'built' | 'cached')]. Маніфест оновлюється для зібраних рисунків."""
    registry = discover()
    manifest_path = manifest_path or out_dir / paths.MANIFEST.name
    manifest = load_manifest(manifest_path)
    selected = [registry[i] for i in ids] if ids else list(registry.values())
    shared = shared_digest()
    report: list[tuple[str, str]] = []
    for spec in selected:
        digest = source_hash(spec, shared)
        out = out_dir / spec.filename
        if not force and out.exists() and manifest.get(spec.id, {}).get("hash") == digest:
            report.append((spec.id, "cached"))
            continue
        out_dir.mkdir(parents=True, exist_ok=True)
        _render(spec, out)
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
