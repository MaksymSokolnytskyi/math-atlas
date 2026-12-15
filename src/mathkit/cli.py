"""Команди `mathkit …` (запуск: `uv run mathkit --help`)."""

from __future__ import annotations

import sys
from datetime import date

import typer

from mathkit import catalog, course, paths

app = typer.Typer(
    no_args_is_help=True,
    add_completion=False,
    help="Інструменти курсу: книги, вузли, рисунки, перевірки.",
)
SPLIT_HINT = 25  # § довший за стільки сторінок варто ділити на кілька сесій

if hasattr(sys.stdout, "reconfigure"):  # консоль Windows: кирилиця й математичні символи
    sys.stdout.reconfigure(encoding="utf-8")


@app.command()
def books() -> None:
    """Бібліотека: книги, томи, чи є PDF і зсув сторінок."""
    for b in catalog.load().values():
        typer.echo(
            f"{b.track:9} {b.role:10} {b.id:13} {', '.join(b.authors)} — {b.title} ({b.year})"
        )
        for v in b.volumes:
            pdf = "PDF ✓" if v.available else "PDF ✗"
            offset = "?" if v.page_offset is None else f"{v.page_offset:+d}"
            text = "текст" if v.text_layer else "скан"
            typer.echo(f"{'':34}{v.id:14} {v.pages:4} с. {text:5} зсув {offset:3} {pdf}")


@app.command()
def section(
    node_id: str,
    render: bool = typer.Option(False, "--render", help="Відрендерити всі сторінки §."),
) -> None:
    """Що читати у вузлі: джерела, сторінки, пункти змісту."""
    from mathkit import pages

    n = course.node(node_id)
    typer.echo(f"{n.id}  §{n.number} {n.uk}  ·  {n.en}   [{n.status}]")
    typer.echo(f"нотатка: {n.note.relative_to(paths.ROOT).as_posix()}")
    for s in n.sources():
        pdf = (
            f"PDF {s.volume.pdf_page(s.first)}–{s.volume.pdf_page(s.last)}"
            if s.volume.page_offset is not None else "PDF ?"
        )  # fmt: skip
        typer.echo(
            f"\n{s.volume.id}: с. {s.first}–{s.last} ({s.length} с., {pdf})  {s.title or ''}"
        )
        for it in s.items:
            typer.echo(f"    с. {it.page if it.page is not None else '?':>4}  {it.title}")
        if s.length > SPLIT_HINT:
            typer.echo(f"  ⚠ {s.length} с. — ділимо на кілька сесій за пунктами вище")
        if render:
            for p in pages.render(s.volume.id, s.first, s.last):
                typer.echo(f"  {p}")


@app.command("pages")
def pages_cmd(
    volume_id: str,
    first: int = typer.Argument(..., help="Перша друкована сторінка"),
    last: int = typer.Argument(None, help="Остання друкована сторінка (включно)"),
    zoom: float = typer.Option(1.6, help="Масштаб рендеру"),
) -> None:
    """Відрендерити друковані сторінки тому в PNG (.cache/pages/), надрукувати шляхи."""
    from mathkit import pages

    for p in pages.render(volume_id, first, last, zoom):
        typer.echo(p)


@app.command()
def new(node_id: str) -> None:
    """Створити папку й нотатку вузла з шаблону vault/_templates/section.md."""
    n = course.node(node_id)
    if n.note.exists():
        typer.echo(f"вже є: {n.note}")
        raise typer.Exit(1)
    src = "; ".join(f"{s.volume.id} с. {s.first}–{s.last}" for s in n.sources())
    text = (paths.TEMPLATES / "section.md").read_text(encoding="utf-8")
    for key, value in {
        "id": n.id, "number": n.number, "uk": n.uk, "en": n.en, "src": src,
        "chapter": f"{n.chapter.n}. {n.chapter.uk}", "created": date.today().isoformat(),
    }.items():  # fmt: skip
        text = text.replace("{{" + key + "}}", value)
    n.folder.mkdir(parents=True, exist_ok=True)
    n.note.write_text(text, encoding="utf-8")
    typer.echo(n.note)


@app.command()
def review(
    node_id: str = typer.Argument(None, help="Вузол; без нього — усі нотатки"),
    render: bool = typer.Option(False, "--render", help="Відрендерити сторінки скану з [!verify]."),
) -> None:
    """Що перевірити: відкриті пункти чек-листа і сторінки скану для звірки."""
    from mathkit import pages
    from mathkit import review as rv

    for r in rv.reviews():
        if node_id and (r.node is None or r.node.id != node_id):
            continue
        head = f"§{r.node.number} {r.node.uk}" if r.node else r.note.name
        typer.echo(f"\n{head}  —  відкрито {len(r.open_items)} з {len(r.items)}")
        for it in r.open_items:
            typer.echo(f"  [ ] {it.text}")
        for v in r.verifies:
            typer.echo(f"  скан: {v.title}  (с. {', '.join(map(str, v.pages)) or '?'})")
        if render and r.pages and r.node:
            vol = r.node.sources()[0].volume.id
            for pg in r.pages:
                for p in pages.render(vol, pg, pg):
                    typer.echo(f"  {p}")


@app.command()
def find(
    query: list[str] = typer.Argument(
        ..., help="Слова пошуку (усі мають трапитись), будь-якою мовою"
    ),
    kind: str = typer.Option(None, "--kind", help="thm / def / prop / axiom / … / concept / node"),
    track: str = typer.Option(None, "--track", help="Префікс треку: an, al, …"),
) -> None:
    """Знайти твердження, поняття й вузли в усіх треках — з готовим посиланням для вставки."""
    from mathkit import find as fd

    hits = fd.search(" ".join(query), kind=kind, track=track)
    if not hits:
        typer.echo("нічого не знайдено")
    for h in hits:
        typer.echo(f"{h.what:>8}  {h.where:<9} {h.link}")


@app.command()
def build(
    ids: list[str] = typer.Argument(None, help="Які рисунки (за замовчуванням — усі)"),
    force: bool = typer.Option(False, "--force", help="Перезібрати навіть незмінені"),
    jobs: int = typer.Option(0, "--jobs", "-j", help="Процесів (0 — ядра − 1; 1 — послідовно)"),
) -> None:
    """Зібрати рисунки у vault/assets/ (лише ті, чиє джерело змінилось)."""
    from mathkit.figures import SKIPPED
    from mathkit.figures import build as fbuild

    for fid, status in fbuild.build(ids or None, force=force, jobs=jobs or None):
        typer.echo(f"{status:6} {fid}")
    for module, why in SKIPPED.items():
        typer.echo(f"skip   {module}: {why}")


@app.command()
def gen() -> None:
    """Перегенерувати _progress.md, _figures.md, _glossary.md."""
    from mathkit import gen as g

    for p in g.all_pages():
        typer.echo(p.relative_to(paths.ROOT).as_posix())


@app.command()
def check(
    strict: bool = typer.Option(False, "--strict", help="Попередження теж ламають перевірку"),
) -> None:
    """Перевірити цілісність: книги, хребти, рисунки, нотатки, git."""
    from mathkit import check as c

    problems = c.run()
    for p in problems:
        typer.echo(f"{'✗' if p.level == 'error' else '·'} {p.level:5} {p.where}: {p.what}")
    errors = sum(p.level == "error" for p in problems)
    warns = len(problems) - errors
    typer.echo(f"\n{errors} помилок, {warns} попереджень")
    if errors or (strict and warns):
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
