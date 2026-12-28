"""Every link, anchor, image and formula of the built site."""
import collections, re, sys, time
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
R = Path(__file__).resolve().parents[1] / ".cache" / "site-public"
t = time.time(); P = {}
for f in R.rglob("*.html"):
    s = f.read_text(encoding="utf-8"); m = re.search(r"<article.*?</article>", s, re.S)
    P["/" + f.relative_to(R).as_posix()[:-5]] = (set(re.findall(r'\sid="([^"]+)"', s)), m[0] if m else "")
bad, noanchor, img, err, n, a, k, i = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter(), 0, 0, 0, 0
for page, (ids, art) in P.items():
    k += art.count('class="katex"')
    for e in re.findall(r'class="katex-error" title="([^"]*)', art): err[(page, e[:110])] += 1
    for h in re.findall(r'<a [^>]*?href="([^"]+)"', art):
        if h.startswith(("http", "mailto")): continue
        u = urlsplit(urljoin("http://x" + page, h.replace("&amp;", "&"))); p = unquote(u.path); n += 1
        q = p.rstrip("/") + "/index" if p.endswith("/") else p
        q = q if q in P else p + "/index"
        if page == "/404" and p == "/math-atlas": continue  # the site root on GitHub Pages
        if q not in P: bad[(page, h)] += 1; continue
        if u.fragment:
            a += 1
            if unquote(u.fragment) not in P[q][0]: noanchor[(page, unquote(h))] += 1
    for h in re.findall(r'<(?:img|video)[^>]*?src="([^"]+)"', art):
        i += 1
        if not (R / unquote(urlsplit(urljoin("http://x" + page, h)).path).lstrip("/")).exists(): img[(page, h)] += 1
print(f"{len(P)} pages, {n} links ({a} to a statement), {i} figures, {k} formulas, {time.time()-t:.0f} s")
for name, c in (("no page", bad), ("no anchor", noanchor), ("no image", img), ("katex error", err)):
    print(f"\n{name}: {sum(c.values())}"); [print("  ", *x) for x, _ in c.most_common(9)]
sys.exit(1 if bad or noanchor or img or err or len(P) < 300 else 0)
