"""Tables, charts and shapes for exam papers.

Ellie can't draw, so she sends a short line saying what's in the picture and our code draws it:
    TABLE ; Pet | Votes ; Dog | 12 ; Cat | 8
    BAR ; Books sold ; Mon = 12 ; Tue = 8          (LINE and PIE work the same way)
    RECTANGLE ; 8 cm ; 5 cm                        RIGHT TRIANGLE ; base ; height ; sloping side
    TRIANGLE ; 40° ; 70° ; x  (the three angles)   CIRCLE ; 6 cm  (the radius)
The maths papers our own code writes (in subjects/) also use the shapes at the bottom: L-shapes,
parallel lines, coordinate grids, scatter graphs, probability trees and so on.
Every picture also has its details in words, for people using a screen reader.
"""
import math
import re

from markupsafe import Markup, escape

SHAPES = {"RECTANGLE": 2, "RIGHT TRIANGLE": 3, "TRIANGLE": 3, "CIRCLE": 1}


def read_picture(line):
    """Turn Ellie's line into data. None if it isn't something we can draw properly."""
    bits = [b.strip() for b in str(line).split(";")]
    kind, rest = bits[0].upper().strip(":. "), [b for b in bits[1:] if b]
    if kind == "TABLE":
        rows = [[cell.strip()[:40] for cell in row.strip("| ").split("|")] for row in rest]
        if not 2 <= len(rows) <= 9 or not 2 <= len(rows[0]) <= 7 or any(len(r) != len(rows[0]) for r in rows):
            return None
        return {"kind": "table", "rows": rows}
    if kind in ("BAR", "LINE", "PIE"):
        title = "" if rest and "=" in rest[0] else (rest.pop(0)[:80] if rest else "")
        points = []
        for bit in rest:
            name, _, amount = bit.rpartition("=")
            found = re.fullmatch(r"[£$]?\s*(\d+(?:\.\d+)?)\s*(?:%|°)?", amount.strip().replace(",", ""))
            if not name.strip() or not found:
                return None
            points.append([name.strip()[:18], float(found.group(1))])
        if not 2 <= len(points) <= 8 or not any(v for _, v in points) or len({n for n, _ in points}) != len(points):
            return None
        longest = max(len(n) for n, _ in points)
        if longest * 10 > (150 if kind == "PIE" else 2 * 356 / len(points)):      # the names wouldn't fit, so show a table
            return {"kind": "table", "rows": [[title or "Name", "Amount"]] + [[n, number(v)] for n, v in points]}
        return {"kind": kind.lower(), "title": title, "points": points}
    if kind in SHAPES and len(rest) == SHAPES[kind]:
        labels = [re.sub(r"^(base|height|radius|angle|width|length|sloping side|hypotenuse)\s*[:=]?\s*", "", b, flags=re.I)[:14] for b in rest]
        if kind == "TRIANGLE":
            angles = [int(n) for n in (re.sub(r"\D", "", a) if re.fullmatch(r"\d+\s*°?", a) else "" for a in labels) if n]
            if sum(angles) > 180 - (3 - len(angles)) or (len(angles) == 3 and sum(angles) != 180):
                return None
        return {"kind": kind.lower(), "labels": labels}
    return None


def number(value):
    return f"{value:g}"


def in_words(p):
    """What a picture shows, in words."""
    if p["kind"] in ("bar", "line", "pie"):
        name = {"bar": "Bar chart", "line": "Line graph", "pie": "Pie chart"}[p["kind"]]
        return f"{name}{': ' + p['title'] if p['title'] else ''}. " + ", ".join(f"{n}: {number(v)}" for n, v in p["points"]) + "."
    if p["kind"] in MORE:
        return p["words"]
    a = p["labels"]
    return {"rectangle": lambda: f"A rectangle, {a[0]} long and {a[1]} high.",
            "right triangle": lambda: f"A right-angled triangle. Base {a[0]}, height {a[1]}, sloping side {a[2]}.",
            "triangle": lambda: f"A triangle with angles {a[0]}, {a[1]} and {a[2]}.",
            "circle": lambda: f"A circle with radius {a[0]}."}[p["kind"]]()


def draw(p):
    """The picture as HTML. Everything that came from the AI is escaped."""
    if not p:
        return ""
    if p["kind"] == "table":
        head = "".join(f'<th scope="col">{escape(c)}</th>' for c in p["rows"][0])
        body = "".join("<tr>" + "".join(f'<th scope="row">{escape(c)}</th>' if i == 0 else f"<td>{escape(c)}</td>" for i, c in enumerate(row)) + "</tr>"
                       for row in p["rows"][1:])
        return Markup(f'<div class="paper-table" tabindex="0" role="group" aria-label="Table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
    inside, w, h = {"bar": bars, "line": bars, "pie": pie, **MORE}.get(p["kind"], shape)(p)
    title = f'<figcaption>{escape(p["title"])}</figcaption>' if p.get("title") else ""
    note = '<p class="not-accurate">Not drawn accurately</p>' if "labels" in p or p.get("rough") else ""
    return Markup(f'<figure class="paper-figure">{title}<svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(in_words(p))}" '
                  f'style="max-width:{w}px">{inside}</svg>{note}</figure>')


def text(x, y, words, anchor="middle", cls=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{f" class={cls!r}" if cls else ""}>{escape(words)}</text>'


def step_for(top):
    """A tidy gap between the lines up the side of a chart: 1, 2, 5, 10, 20..."""
    size = 10 ** math.floor(math.log10(top / 5))
    return next(size * n for n in (1, 2, 5, 10) if size * n * 6 >= top)


def bars(p):
    """A bar chart or a line graph."""
    top = max(v for _, v in p["points"])
    step = step_for(top)
    lines = math.ceil(top / step - 1e-9)
    w, h, left, right, floor, roof = 420, 270, 52, 408, 222, 16
    y = lambda v: floor - (floor - roof) * v / (step * lines)
    out = []
    for n in range(lines + 1):
        out.append(f'<line class="grid" x1="{left}" x2="{right}" y1="{y(n * step):.1f}" y2="{y(n * step):.1f}"/>' + text(left - 8, y(n * step) + 5, number(n * step), "end"))
    gap, dots = (right - left) / len(p["points"]), []
    small = max(len(n) for n, _ in p["points"]) * 10.5 > gap      # long names go on two levels
    for i, (name, value) in enumerate(p["points"]):
        x = left + gap * (i + 0.5)
        if p["kind"] == "bar":
            out.append(f'<rect class="bar-block" x="{x - gap * 0.3:.1f}" y="{y(value):.1f}" width="{gap * 0.6:.1f}" height="{floor - y(value):.1f}"/>')
        dots.append((x, y(value)))
        out.append(text(x, floor + (42 if small and i % 2 else 21), name))
    if p["kind"] == "line":
        out.append('<polyline class="plot" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in dots) + '"/>')
        out += [f'<circle class="dot" cx="{a:.1f}" cy="{b:.1f}" r="4"/>' for a, b in dots]
    out.append(f'<path class="edge" d="M{left} {roof}V{floor}H{right}"/>')
    return "".join(out), w, h


def pie(p):
    total, turn, out = sum(v for _, v in p["points"]), 0.0, []
    cx, cy, r = 260, 135, 100
    for name, value in p["points"]:
        share = value / total
        middle = 2 * math.pi * (turn + share / 2)
        if share < 1:
            x, y = cx + r * math.sin(2 * math.pi * turn), cy - r * math.cos(2 * math.pi * turn)
            out.append(f'<line class="edge" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/>')
        lx, ly = cx + (r + 14) * math.sin(middle), cy - (r + 14) * math.cos(middle)
        if share:
            out.append(text(lx, ly + 5, f"{name} ({number(value)})", "start" if lx > cx + 5 else "end" if lx < cx - 5 else "middle"))
        turn += share
    return f'<circle class="edge" cx="{cx}" cy="{cy}" r="{r}"/>' + "".join(out), 520, 270


def size_of(label):
    found = re.search(r"\d+(?:\.\d+)?", label)
    return float(found.group()) if found else 0


def shape(p):
    a = p["labels"]
    if p["kind"] == "circle":
        return ('<circle class="edge" cx="110" cy="105" r="85"/><circle class="dot" cx="110" cy="105" r="3"/>'
                '<line class="edge" x1="110" y1="105" x2="195" y2="105"/>' + text(152, 96, a[0])), 220, 210
    if p["kind"] == "triangle":
        return ('<path class="edge" d="M40 180L240 180L120 30Z"/>' + text(76, 170, a[0]) + text(196, 170, a[1]) + text(125, 74, a[2])), 280, 200
    # Roughly the right proportions, but never so thin that the labels don't fit
    long, high = size_of(a[0]), size_of(a[1])
    ratio = min(1.0, max(0.35, high / long)) if long and high else 0.6
    w, h = 210, 210 * ratio
    if long and high > long:
        w = max(110, 210 * long / high)
        h = 210
    x, y = 24, 24
    if p["kind"] == "rectangle":
        return (f'<rect class="edge" x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}"/>' + text(x + w / 2, y + h + 22, a[0])
                + text(x + w + 10, y + h / 2 + 5, a[1], "start")), 340, round(h + 60)
    x = 80
    return (f'<path class="edge" d="M{x} {y}V{y + h:.0f}H{x + w:.0f}Z"/><path class="edge" d="M{x} {y + h - 14:.0f}h14v14"/>' + text(x + w / 2, y + h + 22, a[0])
            + text(x - 10, y + h / 2 + 5, a[1], "end") + text(x + w / 2 + 12, y + h / 2 - 8, a[2], "start")), 380, round(h + 60)


# ---------------------------------------------------------------- shapes only our own papers use
# Each of these comes with "words", a full description for screen readers, from the papers in subjects/.

def edge(path):
    return f'<path class="edge" d="{path}"/>'


def l_shape(p):
    bottom, left, top, right = p["sides"]
    return (edge("M70 32H170V122H270V202H70Z") + text(170, 225, bottom) + text(60, 121, left, "end")
            + text(120, 23, top) + text(280, 166, right, "start")), 340, 236


def trapezium(p):
    top, bottom, height = p["sides"]
    return (edge("M95 30H215L285 170H35Z") + '<path class="edge" stroke-dasharray="5 5" d="M95 30V170"/>' + edge("M95 156h14v14")
            + text(155, 22, top) + text(160, 192, bottom) + text(103, 105, height, "start")), 320, 204


def on_a_line(p):
    """Angles that share a point on a straight line. sizes are in degrees, from the left."""
    out, turn, cx, cy = edge("M20 170H340"), 180.0, 180, 170
    for i, (label, size) in enumerate(zip(p["names"], p["sizes"])):
        middle = math.radians(turn - size / 2)
        out += text(cx + 62 * math.cos(middle), cy - 50 * math.sin(middle) + 4, label)
        turn -= size
        if i < len(p["sizes"]) - 1:
            out += edge(f"M{cx} {cy}L{cx + 140 * math.cos(math.radians(turn)):.0f} {cy - 140 * math.sin(math.radians(turn)):.0f}")
    return out, 360, 190


def parallel(p):
    """Two parallel lines and one across them. where: which two of the four spots the labels go in."""
    spots = {"top right": (212, 62, "start"), "top left": (178, 62, "end"), "low left": (128, 142, "end"), "low right": (163, 142, "start"), "low right under": (146, 172, "start")}
    out = edge("M30 70H320") + edge("M30 150H320") + edge("M224 20L116 200") + edge("M284 64l10 6l-10 6") + edge("M284 144l10 6l-10 6")
    for spot, label in p["where"].items():
        x, y, side = spots[spot]
        out += text(x, y, label, side)
    return out, 350, 210


def isosceles(p):
    top, left, right = p["names"]
    return (edge("M150 24L250 194H50Z") + edge("M94 104l12 7") + edge("M206 104l-12 7") + text(150, 76, top) + text(84, 184, left) + text(216, 184, right)), 300, 206


def grid(p):
    """A coordinate grid, with points marked by a cross and up to one straight line."""
    low, high = p["from"], p["to"]
    size = 300 / (high - low)
    at = lambda x, y: (20 + (x - low) * size, 20 + (high - y) * size)
    out = ""
    for n in range(low, high + 1):
        (x, _), (_, y) = at(n, 0), at(0, n)
        out += f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="20" y2="320"/><line class="grid" y1="{y:.1f}" y2="{y:.1f}" x1="20" x2="320"/>'
        if n:
            out += text(x, at(0, 0)[1] + 16, number(n), cls="tick") + text(at(0, 0)[0] - 6, y + 5, number(n), "end", "tick")
    zero = at(0, 0)
    out += edge(f"M20 {zero[1]:.1f}H326") + edge(f"M{zero[0]:.1f} 320V14") + text(332, zero[1] + 5, "x", "start") + text(zero[0], 10, "y") + text(zero[0] - 6, zero[1] + 16, "O", "end")
    if p.get("line"):
        (ax, ay), (bx, by) = (at(*end) for end in p["line"])
        out += f'<line class="plot" x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}"/>'
    for name, x, y in p.get("points", ()):
        px, py = at(x, y)
        out += edge(f"M{px - 5:.1f} {py - 5:.1f}l10 10m0 -10l-10 10") + text(px + 9, py - 7, name, "start")
    return f'<g transform="translate(6 12)">{out}</g>', 364, 352


def scatter(p):
    """dots: [(x, y)]. across and up: (name, biggest number, gap between lines)."""
    (across, wide, dx), (up, tall, dy) = p["across"], p["up"]
    left, floor, w, h = 66, 250, 340, 225
    out = ""
    for n in range(0, wide + 1, dx):
        x = left + w * n / wide
        out += f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{floor - h}" y2="{floor}"/>' + text(x, floor + 19, number(n))
    for n in range(0, tall + 1, dy):
        y = floor - h * n / tall
        out += f'<line class="grid" y1="{y:.1f}" y2="{y:.1f}" x1="{left}" x2="{left + w}"/>' + text(left - 8, y + 5, number(n), "end")
    out += edge(f"M{left} {floor - h}V{floor}H{left + w}") + text(left + w / 2, floor + 42, across)
    out += f'<text transform="translate(20 {floor - h / 2:.0f}) rotate(-90)" text-anchor="middle">{escape(up)}</text>'
    for x, y in p["dots"]:
        px, py = left + w * x / wide, floor - h * y / tall
        out += edge(f"M{px - 4:.1f} {py - 4:.1f}l8 8m0 -8l-8 8")
    return out, 420, 300


def tree(p):
    """A probability tree with two goes. chance: (first yes, first no, then yes, then no, then yes, then no)."""
    yes, no = p["names"]
    a, b, c, d, e, f = p["chance"]
    out = "".join(f'<line class="edge" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>' for x1, y1, x2, y2 in
                  ((20, 135, 130, 70), (20, 135, 130, 200), (215, 66, 320, 36), (215, 74, 320, 104), (215, 196, 320, 166), (215, 204, 320, 234)))
    for x, y, words in ((172, 75, yes), (172, 205, no), (366, 41, yes), (366, 109, no), (366, 171, yes), (366, 239, no)):
        out += text(x, y, words)
    for x, y, words in ((66, 92, a), (66, 192, b), (266, 40, c), (266, 107, d), (266, 170, e), (266, 238, f)):
        out += text(x, y, words)
    out += text(172, 20, p["goes"][0], cls="strong") + text(366, 14, p["goes"][1], cls="strong")
    return f'<g transform="translate(0 8)">{out}</g>', 440, 262


def venn(p):
    left, both, right, neither = p["amounts"]
    return (edge("M10 12H350V218H10Z") + '<circle class="edge" cx="140" cy="122" r="76"/><circle class="edge" cx="222" cy="122" r="76"/>'
            + text(100, 36, p["names"][0]) + text(262, 36, p["names"][1]) + text(104, 127, left) + text(181, 127, both) + text(258, 127, right) + text(334, 208, neither, "end")), 360, 230


def tiles(p):
    """Patterns made of squares: each pattern is a list of (column, row)."""
    out, x, size = "", 12, 22
    tall = max(row for pattern in p["patterns"] for _, row in pattern) + 1
    for n, pattern in enumerate(p["patterns"], 1):
        wide = max(col for col, _ in pattern) + 1
        for col, row in pattern:
            out += f'<rect class="tile" x="{x + col * size}" y="{12 + (tall - 1 - row) * size}" width="{size}" height="{size}"/>'
        out += text(x + max(wide * size, 74) / 2 - (0 if wide * size >= 74 else (74 - wide * size) / 2), 36 + tall * size, f"Pattern {n}")
        x += max(wide * size, 74) + 28
    return out, x, 48 + tall * size


def cuboid(p):
    long, deep, high = p["sides"]
    return (edge("M70 80H250V190H70Z") + edge("M70 80L120 36H300L250 80") + edge("M300 36V146L250 190") + text(160, 214, long) + text(284, 180, deep, "start") + text(62, 140, high, "end")), 370, 226


def square_circle(p):
    return ('<rect class="shade" x="40" y="14" width="180" height="180"/><circle class="hole" cx="130" cy="104" r="90"/><rect class="edge" x="40" y="14" width="180" height="180"/>'
            + '<circle class="edge" cx="130" cy="104" r="90"/>' + text(130, 216, p["sides"][0])), 260, 226


MORE = {"l-shape": l_shape, "trapezium": trapezium, "on a line": on_a_line, "parallel": parallel, "isosceles": isosceles, "grid": grid,
        "scatter": scatter, "tree": tree, "venn": venn, "tiles": tiles, "cuboid": cuboid, "square and circle": square_circle}
