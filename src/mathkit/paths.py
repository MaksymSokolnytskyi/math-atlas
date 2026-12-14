"""Усі шляхи проєкту в одному місці. Ніде більше шляхи не склеюються вручну."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LIBRARY = ROOT / "library"
CATALOG = LIBRARY / "catalog.yaml"
COURSE = ROOT / "course"
VAULT = ROOT / "vault"
ASSETS = VAULT / "assets"
MANIFEST = ASSETS / "manifest.json"
TEMPLATES = VAULT / "_templates"
LEAN = ROOT / "lean"
CACHE = ROOT / ".cache"
PAGES_CACHE = CACHE / "pages"
