"""Self-contained SVG figures for the synthetic source-readiness notebook."""

from dataclasses import dataclass
from html import escape

from na02.synthetic_readiness import ISSUES, SERIES, View, moment, summarise

INK = "#132f43"
TEAL = "#046d69"
MUTED = "#456074"
PALETTE = {
    "observed": ("#c7ede3", "·", "Positive"),
    "known-zero": ("#116864", "0", "Known zero"),
    "closed": ("#40516a", "C", "Closed"),
    "unranged": ("#e3def6", "R", "Out of range"),
    "missing": ("#ffcc9b", "M", "Missing"),
    "no-receipt": ("#ffe8a3", "?", "No receipt"),
    "not-due": ("#e9eef1", "–", "Not due"),
}


@dataclass(frozen=True)
class Figure:
    svg: str

    def _repr_svg_(self) -> str:
        return self.svg


def _text(x: float, y: int, value: object, size: int = 14, colour: str = INK,
          bold: bool = False, centre: bool = False) -> str:
    weight = 700 if bold else 400
    anchor = "middle" if centre else "start"
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def _box(x: int, y: int, w: int, h: int, colour: str, radius: int = 4) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{colour}"/>'


def _figure(h: int, number: str, title: str, parts: list[str]) -> Figure:
    return Figure("".join([
        (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {h}" '
         'width="960" style="max-width:100%;height:auto" role="img" '
         'font-family="DejaVu Sans,Arial,sans-serif">'),
        f'<title>Synthetic DS-07 · {escape(title)}</title>',
        _box(0, 0, 960, h, "#f7fafb", 12),
        _text(24, 32, f"NOWA ANALYTICS     /     DS-07   ·   SYNTHETIC      /     {number}",
              12, TEAL, True),
        _text(24, 70, title, 24, INK, True), *parts, "</svg>",
    ]))


def _series(i: int) -> str:
    store, sku = SERIES[i]
    return f"{store[-1].upper()} / {sku[-1]}"


def calendar_map(view: View) -> Figure:
    """Show the event window with redundant text marks for colour accessibility."""
    if view.cutoff != ISSUES[0]:
        raise ValueError("First issue required")
    parts = [_text(24, 101, "Store / item", 13, MUTED)]
    for i in range(len(SERIES)):
        parts.append(_text(36, 133 + i * 34, _series(i), 15, INK, True))
    for j, n in enumerate(range(121, 142)):
        x = 120 + j * 39
        parts.append(_text(x + 18, 101, n, 13, TEAL if n == 133 else MUTED, True, True))
        for i, cell in enumerate(view.day(n)):
            y = 111 + i * 34
            fill, symbol, label = PALETTE[cell.reason]
            colour = "#ffffff" if cell.reason in ("known-zero", "closed") else INK
            parts.extend([f"<g><title>{_series(i)} · day {n} · {label}</title>",
                          _box(x, y, 36, 31, fill),
                          _text(x + 18, y + 21, symbol, 16, colour, True, True), "</g>"])
    for j, (fill, mark, label) in enumerate(PALETTE.values()):
        x = (24, 146, 298, 413, 570, 692, 837)[j]
        parts.extend([_box(x, 332, 15, 15, fill),
                      _text(x + 21, 345, f"{mark} {label}", 12, INK)])
    parts.append(_text(24, 380, "Day 140 at 06:00 UTC   /   21-day detail   /   "
                        "The final two columns fall outside the history.", 14, MUTED))
    return _figure(403, "01", "Which sales reports were available on day 140?", parts)


def comparison(first: View, second: View) -> Figure:
    if (first.cutoff, second.cutoff) != ISSUES:
        raise ValueError("Both issues required in chronological order")
    changes = [i for i, (a, b) in enumerate(zip(first.day(), second.day(), strict=True))
               if a != b]
    if (changes != [3] or first.day()[3].reason != "no-receipt"
            or second.day()[3].received != moment(143, 9)):
        raise ValueError("Unexpected diagnostic receipt pattern")
    parts = []
    for x, issue, view in ((24, 140, first), (490, 147, second)):
        s = summarise(view.day())
        parts.extend([_box(x, 92, 445, 111, INK if issue == 140 else TEAL, 9),
                      _text(x + 20, 118, f"AS OF DAY {issue}   /   06:00 UTC", 12, "#d7f2ee", True),
                      _text(x + 20, 156, f"{s.total} packs", 28, "white", True),
                      _text(x + 20, 184, f"{s.observed} of {s.expected} observed     ·     "
                            f"{float(s.mean):.1f} per observed key", 15, "white")])
    for x, title in zip((27, 148, 260, 370, 507, 642, 770),
                        ("Store / item", "Day 140", "Day 147", "Stock", "Hours in stock",
                         "Constraint", "Return"), strict=True):
        parts.append(_text(x, 239, title, 13, MUTED, True))
    for i, (a, b) in enumerate(zip(first.day(), second.day(), strict=True)):
        y = 268 + i * 36
        if a.gross != b.gross:
            parts.append(_box(18, y - 22, 924, 32, "#ffe8a3"))
        elif i % 2 == 0:
            parts.append(_box(18, y - 22, 924, 32, "#e9f1f3"))
        hours = "Unknown" if a.intervals is None else f"{a.intervals} / 12"
        flag = {None: "Unknown", True: "Yes", False: "No"}[a.constrained]
        values = (_series(i), a.gross, b.gross, a.stock, hours, flag, a.returned)
        for j, (x, value) in enumerate(zip((27, 148, 260, 370, 507, 642, 770), values, strict=True)):
            parts.append(_text(x, y, "—" if value is None else value, 15, INK, j < 3))
    parts.extend([_text(24, 497, "Sales are gross packs. Stock evidence is unchanged. "
                        "A dash marks an absent value or event.", 14, MUTED),
                  _text(24, 525, "B / 1   ·   The sales receipt arrived on day 143 at 09:00 UTC.",
                        15, TEAL, True)])
    return _figure(550, "02", "Day 133   /   One late receipt changes the total", parts)
