"""vault/ -> .cache/site-content: a copy of the notes that Quartz reads the same way Obsidian does. The vault is only read."""
import functools, os, re, shutil, time
from pathlib import Path
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
VAULT, OUT = ROOT / "vault", ROOT / ".cache" / "site-content"
CODE = re.compile(r"(```.*?```|`[^`\n]+`)", re.S)
LINK = re.compile(r"(!?)\[\[([^\]|#\\]*)(#[^\]|\\]*)?(?:\\?\|((?:[^\[\]]|\[[^\[\]]*\])*))?\]\]")
MATH = re.compile(r"\$\$(.+?)\$\$([.,;:]?)", re.S)
GEN = {"_home": "index", "_progress": "progress", "_glossary": "glossary"}
missing, stats = {}, dict(links=0, math=0, notes=0)


def front(s):
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    return (yaml.safe_load(m[1]) or {}, s[m.end():]) if m else ({}, s)


def plan():
    where = {}
    tracks = sorted((yaml.safe_load(p.read_text(encoding="utf-8")) for p in (ROOT / "course").glob("*.yaml")), key=lambda t: t["order"])
    for md in VAULT.rglob("*.md"):
        rel = md.relative_to(VAULT)
        if rel.parts[0].startswith((".", "_templates")) or (len(rel.parts) == 1 and md.stem not in GEN) or md.stem == "Без назви":
            continue
        if len(rel.parts) == 1:
            where[md.stem] = (md, GEN[md.stem])
        elif rel.parts[0] == "concepts":
            where[md.stem] = (md, f"concepts/{md.stem}")
        else:  # track / chapter / section folder / note
            where[md.stem] = (md, f"{rel.parts[0]}/{rel.parts[1]}/{md.stem}")
    return tracks, where


def display_math(s):
    def sub(m):
        stats["math"] += 1
        start = s.rfind("\n", 0, m.start()) + 1
        head = s[start:m.start()]
        pre = re.match(r"\s*(?:>\s?)*\s*(?:(?:[-*]|\d+\.)\s+)?", head)[0]
        keep = re.sub(r"[-*]|\d+\.", lambda k: " " * len(k[0]), pre)
        inner = [re.sub(r"^\s*(?:>\s?)*", "", ln).strip() for ln in m[1].split("\n")]
        inner = [ln for ln in inner if ln]
        if m[2] in ".,;" and m[2]:
            inner[-1] += m[2]
        tail = s[m.end():s.find("\n", m.end()) if s.find("\n", m.end()) >= 0 else len(s)]
        return ("" if head == pre else "\n" + keep) + "$$\n" + "".join(keep + ln + "\n" for ln in inner) + keep + "$$" + ("\n" + keep if tail.strip() else "")
    return MATH.sub(sub, s)


@functools.cache
def size(name):
    """|WxH in CSS pixels, so the page keeps its layout while figures load."""
    p = VAULT / "assets" / name
    if p.suffix == ".svg":
        m = re.search(r'<svg[^>]*?width="([\d.]+)(pt|px|)"[^>]*?height="([\d.]+)', p.read_text(encoding="utf-8")[:4000], re.S)
        k = 4 / 3 if m and m[2] == "pt" else 1
        return f"|{round(float(m[1]) * k)}x{round(float(m[3]) * k)}" if m else ""
    if p.suffix in (".webp", ".png"):
        with Image.open(p) as im:
            return f"|{im.width}x{im.height}"
    return ""


def tags(m):
    """KaTeX: one \\tag per formula, an index inside a tag only in $...$."""
    body = re.sub(r"\\tag\{([^{}]*?)\}", lambda k: "\\tag{" + re.sub(r"(\d+)_(\w+)", r"$\1_\2$", k[1]) + "}", m[0])
    return re.sub(r"\\tag\{([^{}]*)\}", r"\\qquad\\text{(\1)}", body) if body.count("\\tag{") > 1 else body


def katex(s):
    s = s.replace("\\begin{psmallmatrix}", "\\left(\\begin{smallmatrix}").replace("\\end{psmallmatrix}", "\\end{smallmatrix}\\right)")
    s = re.sub(r"\\,(?=['^])", r"\\,{}", s)
    return re.sub(r"\$\$.+?\$\$", tags, s, flags=re.S)


def labels(s):
    """A label after a paragraph that ends in a displayed formula: Quartz would lose it, so the anchor goes to the paragraph's start."""
    def sub(m):
        return f'<a id="{m[2]}"></a>{m[1]}\n'
    return re.sub(r"^((?:(?!>|<|#|\||[-*] |\d+\. |\$\$)[^\n]+\n)(?:[^\n]+\n)*?\$\$)\n\n\^([\w-]+)$", sub, s, flags=re.M)


def convert(s, where, me):
    def link(m):
        bang, name, anchor, alias = m[1], m[2].strip(), m[3] or "", m[4]
        if bang:
            return f"![[assets/{name}{size(name)}]]"
        text = (alias or name or anchor.lstrip("#^")).strip()
        if name and name not in where:
            missing.setdefault(name, []).append(me)
            return text
        stats["links"] += 1
        if not name:  # inside the page Quartz leaves the anchor as written
            anchor = "#" + re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", anchor[1:].lower()))
        return f"[{text}](<{'/' + where[name][1] if name else ''}{anchor}>)"
    keep = []
    def stash(m):
        keep.append(m[0]); return f"\x00{len(keep) - 1}\x00"
    s = labels(display_math(katex(CODE.sub(stash, s))))
    s = re.sub(r"\$\$.+?\$\$|(?<![\\$])\$(?!\s)[^$\n]+?(?<!\\)\$", stash, s, flags=re.S)  # [[x]] inside a formula is not a link
    s = LINK.sub(link, s)
    s = re.sub(r"(?<!\S)#q\b\s*", "", s)
    s = re.sub(r"^\^[\w-]+$", lambda m: m[0].lower(), s, flags=re.M)  # Quartz lowercases links but not labels
    while "\x00" in s:
        s = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m[1])], s)
    return s


def main():
    t0 = time.time()
    if OUT.exists():
        shutil.rmtree(OUT)
    tracks, where = plan()
    def put(path, meta, body):
        p = OUT / f"{path}.md"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True) + "---\n\n" + body, encoding="utf-8", newline="\n")
        stats["notes"] += 1
    for name, (md, dst) in where.items():
        if dst == "index":
            continue
        meta, body = front(md.read_text(encoding="utf-8"))
        h1 = re.search(r"^# (.+)$", body, re.M)
        title = h1[1].strip() if h1 else name
        if h1:
            body = body[:h1.start()] + body[h1.end():]
        if dst.startswith("concepts/") and meta.get("uk"):
            title = f"{meta['uk']} · {name}"
        body = re.sub(r" · \[\[_(?:progress|cascade)[^\]]*\]\]", "", body)
        body = re.sub(r" Сторінки: `uv run mathkit pages[^`]*`\.?", "", body)
        body = body.replace("*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*", "")
        put(dst, {"title": title.replace("$", "")}, convert(body, where, name))
    rows = []
    for t in tracks:
        done = 0
        for c in t["chapters"]:
            notes = [(w[1], n) for n, w in where.items() if w[1].startswith(f"{t['track']}/{c['n']:02d}-")]
            if not notes:
                continue
            done += len(notes)
            folder = sorted(notes)[0][0].rsplit("/", 1)[0]
            put(f"{folder}/index", {"title": f"{c['n']}. {c['uk']}"}, f"*{c['en']}*\n")
        first = next(w[1] for n, w in sorted(where.items()) if w[1].startswith(t["track"] + "/"))
        rows.append((t, done, sum(len(c["sections"]) for c in t["chapters"]), first))
        put(f"{t['track']}/index", {"title": t["title"]}, "")
    put("concepts/index", {"title": "Поняття"}, "Одна сторінка на поняття, хоч би в скількох книгах воно траплялось.\n")
    src = {"analysis": "Шварц, «Анализ»", "algebra": "Вінберг, «Курс алгебры»", "ode": "Арнольд, «Обыкновенные дифференциальные уравнения»",
           "complex": "Шабат, «Введение в комплексный анализ», ч. 1"}
    table = "\n".join(f"| [{t['title']}](</{t['track']}/>) | {src[t['track']]} | {d} з {n} | [почати](</{f}>) |" for t, d, n, f in rows)
    put("index", {"title": "Атлас математики"}, f"""Книги з різних галузей математики, прочитані параграф за параграфом: зв'язний текст, рисунки й анімації, доведення з обґрунтуванням кожного кроку, задачі з розв'язками.

*Books from across mathematics, read section by section, in Ukrainian, with figures, step-by-step proofs and solved problems.*

![[assets/ca.01.01-sphere.webp|640x440]]

| Розділ | За книгою | Параграфів | |
|---|---|--:|---|
{table}

Наведіть курсор на посилання в тексті, і відкриється саме та теорема чи означення, на яке воно веде. Терміни чотирма мовами зібрано в [глосарії](</glossary>), усі параграфи — на сторінці [зміст](</progress>).

> [!gap] Це чернетки
> Нотатки — власний переказ, а не текст книг. Їх писав Claude, а читач-людина звіряє логіку й формули поступово. Твердження перевіряють тести, частину доведень — Lean, але помилки можливі. Код і рисунки: [math-atlas на GitHub](https://github.com/MaksymSokolnytskyi/math-atlas).
""")
    (OUT / "assets").mkdir()
    n = 0
    for a in (VAULT / "assets").iterdir():
        if a.suffix in {".svg", ".webp", ".mp4", ".png"}:
            os.link(a, OUT / "assets" / a.name); n += 1
    print(stats, "assets", n, "missing targets", {k: len(v) for k, v in missing.items()}, round(time.time() - t0, 1), "s")


main()
