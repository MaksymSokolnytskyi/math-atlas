"""Спільні генератори hypothesis для теорем про множини й відображення."""

from hypothesis import strategies as st

from mathkit.core.finite_maps import Map

UNIVERSE = range(8)

finite_sets = st.frozensets(st.sampled_from(UNIVERSE), max_size=8)


@st.composite
def subsets_of(draw, e):
    return frozenset(x for x in sorted(e) if draw(st.booleans()))


@st.composite
def maps(draw, domain=None, codomain=None, min_codomain=1, max_size=8):
    """Випадкове відображення E → F між малими множинами (за потреби — із заданими E чи F).

    max_size=4 — для тестів, що перебирають усі відображення F → E: їх |E|^|F| ≤ 4⁴ = 256.
    """
    e = (
        draw(st.frozensets(st.sampled_from(UNIVERSE), max_size=max_size))
        if domain is None
        else frozenset(domain)
    )
    f = draw(st.frozensets(st.sampled_from(UNIVERSE), min_size=min_codomain, max_size=max_size))
    f = f if codomain is None else frozenset(codomain)
    if not f:  # у порожню множину відображається лише порожня
        e = frozenset()
    rule = {x: draw(st.sampled_from(sorted(f))) for x in sorted(e)}
    return Map.of(rule, e, f)


@st.composite
def composable(draw):
    """Пара f: E → F, g: F → G."""
    f = draw(maps())
    g = draw(maps(domain=f.codomain))
    return f, g


@st.composite
def bijections(draw, domain=None):
    """Бієкція E → F: F — та сама кількість міток, порядок задає перестановка."""
    e = sorted(draw(finite_sets) if domain is None else frozenset(domain))
    labels = draw(st.permutations(list(UNIVERSE)))[: len(e)]
    return Map.of(dict(zip(e, labels, strict=True)), e, labels)
