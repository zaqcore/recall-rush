"""GCSE Maths Higher papers. Written by our code, not by AI: see maths_foundation.py for how it works."""
import math
import random
from fractions import Fraction as F

from subjects.bank import Bank, chart, claim, number, size, table, whole, words
from subjects.maths_foundation import CALCULATOR, FOUNDATION, PEOPLE, RULES, SIZES, big, clock, frac, minus, money, plain, show, term

SHARES = {"Number": 15, "Algebra": 30, "Ratio": 20, "Geometry": 20, "Statistics": 15}     # % of the marks
HIGHER = Bank("GCSE Maths Higher", "Maths", "calculator", SHARES, SIZES, "Paper", CALCULATOR, RULES, "higher")


def ask(strand, topic, level, calculator="any"):
    return HIGHER.ask(strand, topic, level, None if calculator == "any" else calculator)


# ---------------------------------------------------------------- questions both papers share
# The harder Foundation questions are the easier Higher ones. {question: its level here}
SHARED = {
    "bounds": 1, "add_fractions": 1, "expand_factorise": 1, "nth_term": 1, "best_value": 1, "speed": 1, "percent_change": 1, "parallel_lines": 1, "mean_of": 1, "venn_diagram": 1,
    "prime_factors": 2, "class_travel": 2, "divide_fractions": 2, "standard_form": 2, "letters_both_sides": 2, "double_brackets": 2, "solve_quadratic": 2, "before_the_sale": 2,
    "join_ratios": 2, "compound_interest": 2, "workers": 2, "polygon_angle": 2, "pythagoras": 2, "pythagoras_exact": 2, "trigonometry": 2, "probability_tree": 2, "missing_score": 2,
    "water_tank": 3, "light_travel": 3, "simultaneous": 3, "car_value": 3, "isosceles_area": 3, "two_groups": 3,
}
for _name, _level in SHARED.items():
    _q = FOUNDATION.questions[_name]
    HIGHER._keep(_name, _q["write"], _q["strand"], _q["topic"], _level, _q["only"])

BRACKETS = "Put brackets round the top and the bottom of a fraction, like (x + 1)/(x - 2)."
IN_PI = "Type π as pi."


def sup(n):
    """A power: 12 -> ¹², -3 -> ⁻³."""
    return "".join("⁻" if c == "-" else "⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)] for c in str(n))


def quad(a, b, c, x="x"):
    """2x² − 5x + 3, leaving out anything that's 0."""
    return term(a, x + "²", True) + (term(b, x) if b else "") + (term(c, "") if c else "")


def linear(m, c, x="x"):
    return term(m, x, True) + (term(c, "") if c else "")


# ================================================================ NUMBER

@ask("Number", "Powers and indices", 1)
def index_laws(r):
    b, c = r.sample([2, 3, 5, 7], 2)
    m, n, k, p, q = r.randint(4, 8), r.randint(3, 7), r.randint(2, 3), r.randint(3, 6), r.randint(2, 5)
    return [number(f"{b}{sup(m)} × {b}{sup(n)} ÷ {b}{sup(k)} can be written as {b}ⁿ. Work out the value of n.", m + n - k, check=f"{m}+{n}-{k}"),
            number(f"({c}{sup(p)}){sup(q)} can be written as {c}ᵏ. Work out the value of k.", p * q, check=f"{p}*{q}")]


@ask("Number", "Rounding and bounds", 1)
def error_interval(r):
    gap, n = r.choice([(10, r.randint(31, 89)), (100, r.randint(12, 48)), (5, r.randint(21, 59))])
    n *= gap
    what, unit = r.choice([("mass, m kg, of a horse", "kg"), ("mass, m kg, of a pile of sand", "kg"), ("mass, m grams, of a parcel", "grams")])
    return whole([number("Write down the value of a.", show(n - F(gap, 2)), check=f"{n}-{gap}/2"), number("Write down the value of b.", show(n + F(gap, 2)), check=f"{n}+{gap}/2")],
                 f"The {what} is {n} {unit}, correct to the nearest {gap} {unit}.\n\nThe error interval for m is a ≤ m < b.")


@ask("Number", "Counting", 1)
def set_meals(r):
    a, b, c = r.sample(range(3, 9), 3)
    place, x, y, z = r.choice([("A café menu", "starters", "main courses", "desserts"), ("A lunch deal", "sandwiches", "snacks", "drinks"), ("A sports kit shop", "shirts", "shorts", "pairs of socks")])
    return [number(f"{place} has {a} {x}, {b} {y} and {c} {z}. {r.choice(PEOPLE)} picks one of each. How many different choices are possible?", a * b * c,
                   f"multiplies two of the numbers: {a} × {b} = {a * b}, {b} × {c} = {b * c} or {a} × {c} = {a * c}", check=f"{a}*{b}*{c}")]


@ask("Number", "Surds", 2, "no")
def simplify_surd(r):
    p, k = r.choice([2, 3, 5, 6, 7]), r.randint(3, 9)
    n = k * k * p
    return [number(f"√{n} can be written as k√{p}, where k is a whole number. Work out the value of k.", k, f"splits {n} into a square number × {p}, or does {n} ÷ {p} = {k * k}", check=f"sqrt({n}/{p})")]


@ask("Number", "Recurring decimals", 3, "no")
def recurring(r):
    n = r.choice([k for k in range(12, 97) if k % 3 == 0 and k % 11 and k % 10])
    digits = str(n)
    return [number(f"In the decimal 0.{digits * 3}... the digits {digits} repeat forever. Write it as a fraction in its simplest form.", plain(F(n, 99)),
                   f"calls the decimal x and multiplies by 100, so 100x = {n}.{digits * 2}...", f"takes away x to get 99x = {n}, or gets {n}/99", form="lowest", check=f"{n}/99", hint="Type a fraction like 3/4.")]


@ask("Number", "Powers and indices", 3, "no")
def harder_powers(r):
    base, root, power = r.choice([(8, 3, 2), (27, 3, 2), (16, 4, 3), (81, 4, 3), (64, 3, 2), (125, 3, 2), (25, 2, 3), (9, 2, 3), (4, 2, 5), (32, 5, 3)])
    one = round(base ** (1 / root))
    name = {2: "square", 3: "cube", 4: "fourth", 5: "fifth"}[root]
    b, n = r.choice([(5, 2), (4, 2), (2, 3), (3, 2), (2, 4), (7, 2), (3, 3)])
    return [number(f"Work out the value of {base} to the power of {frac(power, root)}.", one ** power, f"the {name} root of {base} is {one}", check=f"{base}**({power}/{root})"),
            number(f"Write {b}{sup(-n)} as a fraction.", f"1/{b ** n}", check=f"{b}**(-{n})", hint="Type a fraction like 3/4.")]


@ask("Number", "Standard form", 3)
def standard_form_sum(r):
    p, add = r.randint(5, 8), r.random() < 0.5
    a, b = F(r.randint(31, 68), 10), r.randint(3, 9)
    total = a + F(b, 10) if add else a - F(b, 10)
    sign = "+" if add else "−"
    return [number(f"Work out ({show(a)} × 10{sup(p)}) {sign} ({b} × 10{sup(p - 1)})\nGive your answer in standard form.", f"{show(total)} × 10^{p}",
                   f"writes both with the same power of 10, like {show(a * 10)} × 10{sup(p - 1)}, or writes one as an ordinary number", f"the right total but not in standard form, like {show(total * 10)} × 10{sup(p - 1)}",
                   check=f"{show(a)}*10**{p}{'+' if add else '-'}{b}*10**{p - 1}", hint="Type 10⁶ as 10^6.")]


@ask("Number", "Surds", 3, "no")
def rationalise(r):
    p, k = r.choice([2, 3, 5, 6, 7]), r.randint(2, 9)
    q, m = r.choice([(2, 18), (3, 12), (2, 32), (5, 20), (3, 27), (2, 50), (8, 2), (6, 24)])
    return [number(f"{k * p}/√{p} can be written as k√{p}, where k is a whole number. Work out the value of k.", k, f"multiplies the top and the bottom by √{p}", check=f"{k * p}/sqrt({p})/sqrt({p})"),
            number(f"Work out √{q} × √{m}", math.isqrt(q * m), check=f"sqrt({q}*{m})")]


@ask("Number", "Rounding and bounds", 4, "yes")
def speed_bounds(r):
    d, t = r.choice([100, 200, 300, 400]) + r.choice([10, 20, 40, 60]), F(r.choice([n for n in range(181, 399) if n % 10]), 10)
    low, high = t - F(1, 20), d + 5
    return [number(f"A car travels {d} metres, correct to the nearest 10 metres. It takes {show(t)} seconds, correct to the nearest 0.1 seconds. Work out the upper bound of the car's average speed in metres per second. Round your answer to 2 decimal places.",
                   show(F(high) / low, 2), f"the upper bound of the distance is {high} metres", f"the lower bound of the time is {show(low)} seconds", "divides the biggest distance by the smallest time", unit="m/s",
                   check=f"({d}+5)/({show(t)}-0.05)", near=(float(high / low) - 0.0051, float(high / low) + 0.0051))]


@ask("Number", "Counting", 4)
def codes_and_matches(r):
    letters, n = r.randint(5, 9), r.choice([8, 10, 12, 14, 15, 16, 20])
    last = "ABCDEFGHI"[letters - 1]
    return [number(f"A code is two different letters followed by one digit. The letters are chosen from A to {last}, which is {letters} letters. The digit is from 0 to 9. The order matters, so AB3 and BA3 are different codes. How many codes are possible?", letters * (letters - 1) * 10,
                   f"{letters} × {letters - 1} for the letters, because they can't be the same", check=f"({letters}**2-{letters})*10"),
            number(f"There are {n} teams in a league. Every team plays each of the other teams once. How many matches are played?", n * (n - 1) // 2, f"{n} × {n - 1} = {n * (n - 1)}, or starts adding {n - 1} + {n - 2} + {n - 3} and so on", check=f"{n}*{n - 1}/2")]


@ask("Number", "Surds", 4, "no")
def surd_brackets(r):
    b = r.choice([2, 3, 5, 6, 7])
    a = r.randint(1, 4)
    c = a + r.randint(2, 5)
    if a * c == b:
        c += 1
    return whole([number("Work out the value of p.", a * c - b, f"expands to get {a * c} and √{b} × √{b} = {b}", check=f"{a}*{c}-{b}"),
                  number("Work out the value of q.", c - a, check=f"(({a}+sqrt({b}))*({c}-sqrt({b}))-({a * c - b}))/sqrt({b})")],
                 f"({a} + √{b})({c} − √{b}) can be written as p + q√{b}, where p and q are integers.")


@ask("Number", "Rounding and bounds", 5)
def safe_load(r):
    load, box = r.choice([600, 700, 800, 900, 1100]) + r.choice([0, 50, 100]), r.choice([12, 18, 24, 32, 36, 45])
    low, high = load - 5, F(2 * box + 1, 2)
    n = math.floor(low / high)
    thing = r.choice(["lift", "trailer", "small crane"])
    return whole([number("What is the greatest number of boxes that is certain to be safe?", n,
                   f"the lower bound of the greatest mass: {low} kg", f"the upper bound of a box: {show(high)} kg", f"divides the smallest load by the heaviest box: {low} ÷ {show(high)}", unit="boxes", check=f"floor(({load}-5)/({box}+0.5))")],
                 f"The greatest mass a {thing} can carry safely is {load} kg, correct to the nearest 10 kg. It is loaded with boxes. Each box has a mass of {box} kg, correct to the nearest kilogram.")


@ask("Number", "Surds", 5, "no")
def rationalise_brackets(r):
    a, b = r.choice([(3, 7), (3, 5), (3, 6), (4, 11), (4, 13), (5, 22), (4, 14), (2, 3), (5, 19), (2, 2)])
    q = r.randint(2, 6)
    gap = a * a - b
    m = q * gap
    return whole([number("Work out the value of p.", q * a, f"multiplies the top and the bottom by ({a} + √{b})", f"the bottom becomes {a}² − {b} = {gap}", check=f"{m}*{a}/({a}**2-{b})"),
                  number("Work out the value of q.", q, f"the top becomes {m * a} + {m}√{b}", check=f"({m}/({a}-sqrt({b}))-{q * a})/sqrt({b})")],
                 f"{m}/({a} − √{b}) can be written as p + q√{b}, where p and q are integers.")


@ask("Number", "Powers and indices", 5)
def index_equation(r):
    p, i, j, t = r.choice([(2, 2, 3, 4), (2, 2, 3, 6), (2, 3, 2, 6), (3, 2, 3, 4), (3, 3, 2, 6), (2, 2, 5, 4), (5, 2, 3, 4), (3, 2, 3, 6), (2, 3, 4, 6), (2, 4, 3, 8)])
    total = j * t
    s = r.randint(1, total // i - 1)
    x = total // i - s
    one, two = p ** i, p ** j
    return [number(f"Solve {one}ˣ⁺{sup(s)} = {two}{sup(t)}", x, f"writes {one} as {p}{sup(i)}, or {two} as {p}{sup(j)}", f"makes the powers equal: {i}(x + {s}) = {total}", check=f"{j}*{t}/{i}-{s}")]


# ================================================================ ALGEBRA

@ask("Algebra", "Functions", 2)
def function_value(r):
    a, b, x = r.randint(2, 5), r.randint(2, 9), -r.randint(2, 5)
    up = r.random() < 0.5
    return [number(f"f(x) = {a}x² {'+' if up else '−'} {b}. Work out f({minus(x)}).", a * x * x + (b if up else -b), f"{a} × ({minus(x)})², or {a} × {x * x}", check=f"{a}*({x})*({x}){'+' if up else '-'}{b}")]


@ask("Algebra", "Straight-line graphs", 1)
def line_facts(r):
    m, c = r.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6]), r.choice([-7, -5, -4, -3, 2, 3, 4, 6, 8])
    return whole([number("Write down the gradient of a line that is parallel to it.", m, check=f"({m + c})-({c})"),
                  number("Write down the coordinates of the point where it crosses the y-axis.", f"(0, {c})", form="point", hint="Type them like (2, 5).")], f"A straight line has the equation y = {linear(m, c)}")


@ask("Algebra", "Sequences", 1)
def geometric(r):
    a, k = r.randint(2, 7), r.choice([2, 3, 4, 5])
    if r.random() < 0.4:
        k = F(1, 2)
        a *= 16
    seq = [a * k ** n for n in range(5)]
    return whole([number("Write down the number that each term is multiplied by to get the next one.", show(k), check=f"{show(seq[2])}/{show(seq[1])}"),
                  number("Work out the next term.", show(seq[4]), check=f"{show(seq[3])}*{show(seq[3])}/{show(seq[2])}")], "Here are the first four terms of a geometric sequence.\n\n" + "      ".join(show(s) for s in seq[:4]))


@ask("Algebra", "Rearranging formulas", 2)
def rearrange(r):
    y, x = r.choice([("y", "x"), ("p", "t"), ("w", "h"), ("c", "n")])
    a, up = r.randint(2, 9), r.random() < 0.5
    b = r.choice([n for n in range(2, 13) if math.gcd(a, n) == 1])
    g = "−" if up else "+"
    return [number(f"Make {x} the subject of the formula {y} = {a}{x} {'+' if up else '−'} {b}", f"{x} = ({y} {g} {b})/{a}", f"{a}{x} = {y} {g} {b}, or divides everything by {a}", form="factorised",
                   accept=[f"{x} = {y}/{a} {g} {b}/{a}", f"{y}/{a} {g} {b}/{a}"], hint="Put brackets round the top of a fraction, like (y + 1)/4.")]


@ask("Algebra", "Powers and indices", 2)
def algebra_powers(r):
    a, m, n, k = r.choice([(2, 2, 1, 3), (3, 3, 1, 2), (5, 1, 3, 2), (2, 1, 2, 3), (4, 3, 2, 2), (3, 2, 1, 3), (6, 2, 3, 2), (2, 1, 1, 5)])
    up = lambda x, p: x + (sup(p) if p > 1 else "")
    p, q = r.randint(4, 7), r.randint(3, 6)
    s = p + q - r.choice([n for n in range(2, 7) if n not in (p, q) and p + q - n > 1])
    return [number(f"Simplify ({a}{up('x', m)}{up('y', n)}){sup(k)}", f"{a ** k}{up('x', m * k)}{up('y', n * k)}", f"two of the three parts right: {a ** k}, {up('x', m * k)}, {up('y', n * k)}", form="simple", hint="Type x² as x^2."),
            number(f"Simplify t{sup(p)} × t{sup(q)} ÷ t{sup(s)}", up("t", p + q - s), form="simple")]


@ask("Algebra", "Straight-line graphs", 3)
def parallel_line(r):
    m, c, x = r.choice([-3, -2, 2, 3, 4, 5]), r.choice([-6, -4, 1, 3, 5, 7]), r.choice([-2, 2, 3, 4])
    d = r.choice([n for n in (-7, -5, -3, -1, 2, 4, 6, 8) if n != c])
    y = m * x + d
    return [number(f"Line A has the equation y = {linear(m, c)}. Line B is parallel to line A and passes through the point ({minus(x)}, {minus(y)}). Find the equation of line B.", f"y = {linear(m, d)}", f"uses the gradient {minus(m)}, or y = {linear(m, 0)} + c",
                   f"puts the point in: {minus(y)} = {minus(m)} × {minus(x) if x > 0 else '(' + minus(x) + ')'} + c", form="line", hint="Type it like y = 2x + 1.")]


@ask("Algebra", "Quadratic equations", 3)
def factorise_harder(r):
    p = r.choice([2, 3, 5])
    a = r.choice([n for n in range(1, 8) if n % p])
    b = r.choice([n for n in range(2, 7) if p * n != a])
    return whole([number(f"Factorise {quad(p, a - p * b, -a * b)}", f"({p}x + {a})(x − {b})", f"({p}x …)(x …), with numbers that multiply to {minus(-a * b)}", form="factorised"),
                  number(f"Write down the positive solution of {quad(p, a - p * b, -a * b)} = 0", b, check=f"(-({a - p * b})+sqrt(({a - p * b})**2+4*{p}*{a * b}))/(2*{p})")])


@ask("Algebra", "Quadratic equations", 3, "yes")
def quadratic_formula(r):
    while True:
        a, b, c = r.randint(2, 5), r.choice([-9, -8, -7, -5, 3, 4, 6, 7, 8, 9]), r.choice([-7, -5, -4, -3, -2, -1, 1, 2])
        d = b * b - 4 * a * c
        if d > 0 and math.isqrt(d) ** 2 != d:
            break
    one, two = (-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a)
    return [number(f"Solve {quad(a, b, c)} = 0\nGive your answers to 2 decimal places.", f"{show(F(one), 2)}, {show(F(two), 2)}", f"puts a = {a}, b = {minus(b)} and c = {minus(c)} into the quadratic formula", f"b² − 4ac = {d}, or gets √{d}",
                   form="list", hint="There are two answers. Put a comma between them.")]


@ask("Algebra", "Functions", 3)
def composite_inverse(r):
    a, b, c, x = r.randint(2, 6), r.randint(1, 9), r.randint(1, 6), r.randint(2, 5)
    return whole([number(f"Work out fg({x}).", a * (x * x + c) + b, f"does g first: g({x}) = {x * x + c}", check=f"{a}*{x}**2+{a}*{c}+{b}"),
                  number("Find f⁻¹(x).", f"(x − {b})/{a}", f"writes y = {a}x + {b} and starts to make x the subject, or works backwards: − {b} then ÷ {a}", form="factorised", accept=[f"x/{a} - {b}/{a}"], hint="Just type the part after the = sign, like (x + 1)/4.")],
                 f"f(x) = {a}x + {b} and g(x) = x² + {c}")


@ask("Algebra", "Iteration", 3, "yes")
def iteration(r):
    a, b, x = r.randint(3, 8), r.randint(1, 9), r.randint(2, 5)
    v = [float(x)]
    for _ in range(3):
        v.append(math.sqrt(a * v[-1] + b))
    if r.random() < 0.5 or abs(v[3] - v[2]) < 0.004:                    # x = b + a/x, which always settles down
        b = r.randint(3, 7)
        v = [float(x)]
        for _ in range(3):
            v.append(b + a / v[-1])
        rule, check = f"xₙ₊₁ = {b} + {a} ÷ xₙ", f"{b}+{a}/({b}+{a}/({b}+{a}/{x}))"
    else:
        rule, check = f"xₙ₊₁ = √({a}xₙ + {b})", f"sqrt({a}*sqrt({a}*sqrt({a}*{x}+{b})+{b})+{b})"
    return whole([number("Work out the value of x₃. Give your answer to 3 decimal places.", show(F(v[3]), 3), f"x₁ = {v[1]:.4f}".rstrip("0").rstrip("."), f"x₂ = {v[2]:.4f}, or uses your x₁ in the rule again", check=check, near=(v[3] - 0.0011, v[3] + 0.0011))],
                 f"{rule}\n\nx₀ = {x}")


@ask("Algebra", "Quadratic graphs", 4)
def complete_square(r):
    a, b = r.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6]), r.choice([-9, -7, -5, -4, -2, 1, 3, 4, 6])
    c = a * a + b
    return whole([number("Work out the value of a.", a, check=f"{2 * a}/2"), number("Work out the value of b.", b, f"takes away {a * a}, which is a²", check=f"{c}-{a * a}"),
                  number(f"Write down the coordinates of the turning point of the graph of y = {quad(1, 2 * a, c)}", f"({-a}, {b})", form="point", hint="Type them like (2, 5).")],
                 f"{quad(1, 2 * a, c)} can be written as (x + a)² + b, where a and b are integers.")


@ask("Algebra", "Inequalities", 4)
def quadratic_inequality(r):
    p, q = r.randint(1, 4), r.randint(2, 5)
    if p == q:
        q += 1
    equal = r.random() < 0.4
    fits = range(-p, q + 1) if equal else range(-p + 1, q)
    sign = "≤" if equal else "<"
    return [number(f"n is an integer and {quad(1, p - q, -p * q, 'n')} {sign} 0. Write down all the possible values of n.", ", ".join(map(str, fits)), f"factorises to (n + {p})(n − {q}), or finds where it equals 0: n = {minus(-p)} and n = {q}",
                   f"{minus(-p)} {sign} n {sign} {q}, or picks the numbers in between", form="list", hint="Integers can be negative, zero or positive. Put commas between them.")]


@ask("Algebra", "Algebraic fractions", 4)
def simplify_fraction(r):
    a, b = r.sample(range(2, 8), 2)
    if r.random() < 0.5:
        a = -a
    b = b if r.random() < 0.5 or a < 0 else -b
    # (x + a)(x + b) over (x + a)(x − a)
    return [number(f"Simplify fully ({quad(1, a + b, a * b)})/(x² − {a * a})", f"({linear(1, b)})/({linear(1, -a)})", f"factorises the top: ({linear(1, a)})({linear(1, b)})", f"factorises the bottom: (x + {abs(a)})(x − {abs(a)})", form="factorised", hint=BRACKETS)]


@ask("Algebra", "Sequences", 4)
def quadratic_sequence(r):
    while True:
        a, b, c = r.randint(1, 3), r.randint(-3, 5), r.randint(-4, 7)
        seq = [a * n * n + b * n + c for n in range(1, 6)]
        if b and c and min(seq) > 0:
            break
    left = [b * n + c for n in range(1, 4)]
    return whole([number("Find an expression, in terms of n, for the nth term.", quad(a, b, c, "n"), f"the second differences are all {2 * a}", f"the first part is {term(a, 'n²', True)}", f"takes {term(a, 'n²', True)} away from each term to leave {', '.join(map(minus, left))} and so on", form="simple", hint="Type n² as n^2.")],
                 "Here are the first five terms of a quadratic sequence.\n\n" + "      ".join(map(str, seq)))


@ask("Algebra", "Rearranging formulas", 4)
def rearrange_twice(r):
    a, c = r.sample(range(2, 8), 2)
    b = r.choice([n for n in range(1, 10) if math.gcd(n, c) == 1])
    return [number(f"Make x the subject of the formula y = ({a}x + {b})/(x − {c})", f"x = ({c}y + {b})/(y − {a})", f"multiplies both sides by (x − {c}): y(x − {c}) = {a}x + {b}", f"gets the x terms on one side: xy − {a}x = {c}y + {b}", f"takes x out as a factor: x(y − {a})", form="factorised",
                   hint=BRACKETS.replace("(x + 1)/(x - 2)", "(2y + 1)/(y - 3)"))]


@ask("Algebra", "Straight-line graphs", 4)
def perpendicular_line(r):
    m, k, c = r.randint(2, 5), r.choice([-2, -1, 1, 2, 3]), r.choice([-5, -3, -1, 2, 4, 6])
    x, d = m * k, r.choice([-4, -2, 1, 3, 5, 7])
    y = d - k
    return [number(f"Line A has the equation y = {linear(m, c)}. Line B is perpendicular to line A and passes through the point ({minus(x)}, {minus(y)}). Find the equation of line B.", f"y = -1/{m} x {'+' if d > 0 else '-'} {abs(d)}", f"the gradient of line A is {m}",
                   f"the gradient of line B is −1/{m}, or uses gradients that multiply to −1", f"puts the point ({minus(x)}, {minus(y)}) into y = mx + c with the new gradient", form="line", hint="Type a gradient of one half as 1/2 x or 0.5x.")]


@ask("Algebra", "Simultaneous equations", 5)
def line_and_circle(r):
    a, b = r.sample(range(1, 8), 2)
    c, total = b - a, a * a + b * b
    return whole([number("Find the solution where x is positive.", f"x = {a}, y = {b}", f"puts one equation into the other: x² + ({linear(1, c)})² = {total}", f"expands and collects: {quad(2, 2 * c, c * c - total)} = 0, or {quad(1, c, (c * c - total) // 2)} = 0", f"factorises to (x − {a})(x + {b}) = 0, or uses the quadratic formula",
                         form="xy", hint="Type it like x = 1, y = 2."),
                  number("Find the solution where x is negative.", f"x = {-b}, y = {-a}", form="xy")], f"These simultaneous equations have two solutions.\n\ny = {linear(1, c)}\nx² + y² = {total}")


@ask("Algebra", "Proof", 5)
def proof(r):
    who, a, kind = r.choice(PEOPLE), r.randint(2, 9), r.randint(1, 5)
    if kind == 1:
        said = "If you square two odd numbers that are next to each other, like 5 and 7, the difference between the squares is always a multiple of 8."
        points = ["uses algebra for both odd numbers, like 2n − 1 and 2n + 1", "squares one of them correctly, like 4n² + 4n + 1", "takes one square from the other and simplifies correctly, like 8n", "finishes the proof: the result is 8 × a whole number, so it's a multiple of 8"]
        model = "Yes. Call the numbers 2n − 1 and 2n + 1, where n is an integer. (2n + 1)² − (2n − 1)² = (4n² + 4n + 1) − (4n² − 4n + 1) = 8n. 8n is 8 times an integer, so it's always a multiple of 8."
    elif kind == 2:
        said = "If you square two odd numbers that are next to each other, like 5 and 7, and add the squares, the total is never a multiple of 4."
        points = ["uses algebra for both odd numbers, like 2n − 1 and 2n + 1", "squares one of them correctly, like 4n² + 4n + 1", "adds the squares and simplifies correctly, like 8n² + 2", "finishes the proof: it's 2 more than a multiple of 4 (or of 8), so it can't be a multiple of 4"]
        model = "Yes. Call the numbers 2n − 1 and 2n + 1, where n is an integer. (2n − 1)² + (2n + 1)² = 4n² − 4n + 1 + 4n² + 4n + 1 = 8n² + 2 = 4(2n²) + 2. That's always 2 more than a multiple of 4, so it's never a multiple of 4."
    elif kind == 3:
        said = "If you square three integers in a row and add the squares, the total is always 2 more than a multiple of 3."
        points = ["uses algebra for the three numbers, like n − 1, n and n + 1", "squares one of the brackets correctly, like n² + 2n + 1", "adds the squares and simplifies correctly, like 3n² + 2", "finishes the proof: 3n² (or the matching part) is a multiple of 3, and there are 2 more"]
        model = "Yes. Call the numbers n − 1, n and n + 1, where n is an integer. (n − 1)² + n² + (n + 1)² = n² − 2n + 1 + n² + n² + 2n + 1 = 3n² + 2. 3n² is a multiple of 3, so the total is always 2 more than a multiple of 3."
    else:
        said = f"(n + {a})² − (n − {a})² is a multiple of {4 * a} for every integer n."
        points = [f"expands (n + {a})² correctly: n² + {2 * a}n + {a * a}", f"expands (n − {a})² correctly: n² − {2 * a}n + {a * a}", f"takes one from the other and simplifies correctly to {4 * a}n", f"finishes the proof: {4 * a}n is {4 * a} × an integer, so it's a multiple of {4 * a}"]
        model = f"Yes. (n + {a})² − (n − {a})² = (n² + {2 * a}n + {a * a}) − (n² − {2 * a}n + {a * a}) = {4 * a}n. n is an integer, so {4 * a}n is always a multiple of {4 * a}."
    return [claim(f"{who} says, \"{said}\" Is {who} correct? Prove your answer using algebra.", True, points, model, "only trying some numbers, which isn't a proof")]


FRACTION_EQUATIONS = []                 # a/x + b/(x + c) = 1 with whole-number answers
for _a in range(2, 13):
    for _b in range(2, 13):
        for _c in range(1, 7):
            _d = (_c - _a - _b) ** 2 + 4 * _a * _c
            if math.isqrt(_d) ** 2 == _d and _c != _a + _b:
                FRACTION_EQUATIONS.append((_a, _b, _c, (_a + _b - _c - math.isqrt(_d)) // 2, (_a + _b - _c + math.isqrt(_d)) // 2))


@ask("Algebra", "Algebraic fractions", 5)
def fraction_equation(r):
    a, b, c, low, high = r.choice(FRACTION_EQUATIONS)
    return [number(f"Solve {a}/x + {b}/(x + {c}) = 1", f"{low}, {high}", f"multiplies by x or (x + {c}), or puts the left side over x(x + {c})", f"gets {a}(x + {c}) + {b}x = x(x + {c})", f"{quad(1, c - a - b, -a * c)} = 0", f"factorises to ({linear(1, -high)})({linear(1, -low)}) = 0, or uses the quadratic formula",
                   form="list", hint="There are two answers. Put a comma between them.")]


@ask("Algebra", "Circle graphs", 5)
def tangent_to_circle(r):
    a, b = r.choice([(4, 3), (8, 6), (2, 1), (1, 2), (1, 3), (2, 4), (4, 2), (2, 6), (5, 12), (4, 8), (8, 4), (5, 10), (10, 5)])
    if r.random() < 0.5:
        b = -b
    total = a * a + b * b
    slope, across = F(b, a), F(-a, b)
    return [number(f"The point P ({a}, {minus(b)}) is on the circle x² + y² = {total}. The tangent to the circle at P crosses the x-axis at the point Q. Work out the x-coordinate of Q.", show(F(total, a)), f"the gradient of the radius from (0, 0) to P is {minus(plain(slope))}",
                   f"the gradient of the tangent is {minus(plain(across))}, because it's perpendicular to the radius", f"an equation for the tangent, using its gradient and the point ({a}, {minus(b)})", "puts y = 0 into the equation of the tangent", check=f"{a}+({b})**2/{a}")]


# ================================================================ RATIO, PROPORTION AND PERCENTAGES

@ask("Ratio", "Percentages", 1)
def multipliers(r):
    p, q = r.choice([2, 3, 4, 6, 7, 8, 9]), r.choice([12, 15, 18, 24, 35, 45, 65])
    return [number(f"To increase an amount by {p}%, you can multiply it by one decimal number. Write down that number.", show(F(100 + p, 100)), check=f"1+{p}/100"),
            number(f"To decrease an amount by {q}%, you can multiply it by one decimal number. Write down that number.", show(F(100 - q, 100)), check=f"1-{q}/100")]


@ask("Ratio", "Proportion", 2)
def direct_proportion(r):
    k, n = r.randint(3, 12), r.randint(4, 9)
    m = r.choice([v for v in range(10, 26) if v != n])
    return whole([number("Find a formula for T in terms of n.", f"T = {k}n", f"T = kn, or {k * n} ÷ {n}", form="simple", hint="Start with T ="), number(f"Work out the value of n when T = {k * m}.", m, check=f"{k * m}/({k * n}/{n})")],
                 f"T is directly proportional to n.\n\nWhen n = {n}, T = {k * n}.")


@ask("Ratio", "Percentages", 3)
def two_changes(r):
    a, b = r.choice([(20, 10), (25, -10), (50, -20), (30, -10), (-20, -10), (10, 10), (40, -25), (20, -15), (-30, 20), (-10, -10), (60, -25), (-40, 30)])
    one, two = F(100 + a, 100), F(100 + b, 100)
    both = one * two
    up = both > 1
    what = r.choice(["price of a concert ticket", "number of people who use a bus", "price of a phone"])
    say = lambda p: f"{'increases' if p > 0 else 'decreases'} by {abs(p)}%"
    return [number(f"The {what} {say(a)} one year. The next year it {say(b)}. Work out the overall percentage {'increase' if up else 'decrease'}.", show(abs(both - 1) * 100), f"multiplies by {show(one)} or {show(two)}, or starts with an easy amount like 100 and gets {show(one * 100)}",
                   f"{show(one)} × {show(two)} = {show(both)}, or 100 becomes {show(both * 100)}", unit="%", check=f"abs(({a})+({b})+({a})*({b})/100)")]


@ask("Ratio", "Proportion", 3)
def inverse_proportion(r):
    k = r.choice([24, 36, 48, 60, 72, 120])
    a, b = r.sample([n for n in range(2, 16) if k % n == 0 and k // n > 1], 2)
    y, x = r.choice([("P", "V"), ("R", "A"), ("t", "s")])
    return [number(f"{y} is inversely proportional to {x}. When {x} = {a}, {y} = {k // a}. Work out the value of {y} when {x} = {b}.", k // b, f"{y} = k ÷ {x}, or {y} × {x} is always the same", f"k = {k}, or finds that {x} has been multiplied by {plain(F(b, a))}", check=f"{k // a}*{a}/{b}")]


@ask("Ratio", "Proportion", 3)
def square_proportion(r):
    k, a = r.randint(2, 6), r.randint(2, 5)
    b = r.choice([n for n in range(3, 11) if n != a])
    y, x = r.choice([("d", "t"), ("A", "w"), ("E", "v")])
    return whole([number(f"Find a formula for {y} in terms of {x}.", f"{y} = {k}{x}²", f"{y} = k{x}², or {k * a * a} = k × {a}²", form="simple", hint=f"Start with {y} = and type {x}² as {x}^2."),
                  number(f"Work out the value of {y} when {x} = {b}.", k * b * b, check=f"{k * a * a}/{a}**2*{b}**2")], f"{y} is directly proportional to the square of {x}.\n\nWhen {x} = {a}, {y} = {k * a * a}.")


@ask("Ratio", "Percentages", 4, "yes")
def value_when_new(r):
    p, rate, n = r.choice([4000, 6000, 8000, 12000, 16000, 20000]), *r.choice([(10, 2), (10, 3), (15, 2), (20, 2), (20, 3), (25, 2), (30, 2), (5, 2)])
    m = F(100 - rate, 100)
    now = p * m ** n
    return [number(f"The value of a {r.choice(['motorbike', 'van', 'tractor', 'boat'])} falls by {rate}% every year. After {n} years it is worth £{money(now)}. How much was it worth when it was new?", p, f"uses the multiplier {show(m)}, or {show(m)}{sup(n)} = {show(m ** n)}",
                   f"divides £{money(now)} by {show(m ** n)}, or divides by {show(m)} a total of {n} times", unit="£", check=f"{money(now)}/{show(m)}**{n}")]


@ask("Ratio", "Interest", 4, "yes")
def find_the_rate(r):
    p, rate, n = r.choice([1500, 2000, 2500, 4000, 5000]), F(r.choice([15, 20, 25, 30, 35, 40, 45]), 10), r.choice([2, 3])
    total = F(show(p * (1 + rate / 100) ** n, 2))
    who, root = r.choice(PEOPLE), "square" if n == 2 else "cube"
    return [number(f"{who} puts £{big(p)} into an account that pays compound interest at the same rate every year. After {n} years there is £{show(total, 2)} in the account. Work out the yearly interest rate. Give your answer to 1 decimal place.", show(rate), f"{p} × m{sup(n)} = {show(total, 2)}, where m is the multiplier",
                   f"{show(total, 2)} ÷ {p} = {show(total / p, 4)}", f"takes the {root} root to find the multiplier", unit="%", check=f"(({show(total, 2)}/{p})**(1/{n})-1)*100")]


@ask("Ratio", "Fractions and ratio", 4)
def ratio_fractions(r):
    a, b = r.choice([(3, 2), (2, 3), (3, 5), (4, 3), (1, 3), (5, 4), (7, 3)])
    p, q = r.sample([F(1, 2), F(2, 3), F(1, 4), F(3, 5), F(1, 3), F(3, 4), F(2, 5)], 2)
    x, y, where, does = r.choice([("adults", "children", "a swimming club", "can dive"), ("boys", "girls", "a youth club", "play chess"), ("cats", "dogs", "a rescue centre", "have a microchip")])
    one, two = F(a, a + b) * p, F(b, a + b) * q
    return [number(f"The ratio of {x} to {y} at {where} is {a}:{b}. {frac(p)} of the {x} and {frac(q)} of the {y} {does}. What fraction of all the {x} and {y} {does}?", plain(one + two), f"{a}/{a + b} are {x}, or {b}/{a + b} are {y}, or picks a sensible number of {x} and {y}",
                   f"{a}/{a + b} × {plain(p)} and {b}/{a + b} × {plain(q)}, or works both out for your numbers", check=f"({a}*{p.numerator}/{p.denominator}+{b}*{q.numerator}/{q.denominator})/({a}+{b})", hint="Type a fraction like 3/4.")]


@ask("Ratio", "Proportion", 4)
def inverse_square(r):
    k, a, b = r.choice([(100, 5, 2), (144, 6, 3), (36, 3, 2), (400, 10, 4), (144, 4, 2), (900, 10, 5), (64, 4, 2), (225, 5, 3), (400, 5, 2)])
    y, x = r.choice([("F", "d"), ("L", "r"), ("B", "h")])
    return whole([number(f"Find a formula for {y} in terms of {x}.", f"{y} = {k}/{x}²", f"{y} = k ÷ {x}²", f"puts the numbers in: {k // (a * a)} = k ÷ {a}²", form="simple", hint=f"Start with {y} = and type {x}² as {x}^2."),
                  number(f"Work out the value of {y} when {x} = {b}.", show(F(k, b * b)), check=f"{k // (a * a)}*({a}/{b})**2")], f"{y} is inversely proportional to the square of {x}.\n\nWhen {x} = {a}, {y} = {k // (a * a)}.")


@ask("Ratio", "Proportion", 5)
def linked_proportion(r):
    k, (m, a, b) = r.choice([2, 3, 4, 5]), r.choice([(24, 4, 8), (24, 6, 3), (36, 4, 9), (36, 12, 6), (60, 10, 12), (60, 15, 20), (40, 8, 5), (30, 5, 10)])
    c = r.choice([n for n in (2, 3, 4, 5) if n != m // b])
    return [number(f"y is directly proportional to the square of x. When x = {c}, y = {k * c * c}.\nx is inversely proportional to t. When t = {a}, x = {m // a}.\nWork out the value of y when t = {b}.", k * (m // b) ** 2, f"y = {k}x², or {k * c * c} ÷ {c}²", "x = k ÷ t, or x × t is always the same", f"x × t = {m}, or x = {m} ÷ t", f"x = {m // b} when t = {b}",
                   check=f"{k * c * c}/{c}**2*({m // a}*{a}/{b})**2")]


@ask("Ratio", "Ratio", 5)
def ratio_changes(r):
    while True:
        a, b = r.choice([(2, 3), (3, 5), (3, 4), (2, 5), (4, 7), (5, 8), (1, 3)])
        k, more = r.randint(3, 12), r.randint(4, 15)
        new = F(a * k + more, b * k)
        if new.numerator <= 9 and new.denominator <= 9 and new != 1:
            break
    c, d = new.numerator, new.denominator
    x, y = r.choice([("red", "blue"), ("green", "yellow"), ("black", "white")])
    return [number(f"A bag has only {x} and {y} counters. The ratio of {x} to {y} is {a}:{b}. {more} more {x} counters are put in the bag. Now the ratio of {x} to {y} is {c}:{d}. How many counters were in the bag at the start?", (a + b) * k, f"calls the numbers {term(a, 'x', True)} and {b}x, or makes the {y} parts of both ratios the same",
                   f"({term(a, 'x', True)} + {more})/{b}x = {c}/{d}, or finds how many parts were added", f"{d}({term(a, 'x', True)} + {more}) = {c * b}x, or matches the parts with {more} counters", f"x = {k}, or finds the number of {x} or {y} counters at the start",
                   check=f"{more}/({c}/{d}-{a}/{b})/{b}*({a}+{b})")]


@ask("Ratio", "Density", 5)
def mixed_density(r):
    d1, v1, d2, v2 = r.choice([(8, 30, 3, 20), (9, 25, 7, 75), (F(5, 2), 40, 5, 60), (8, 50, F(11, 2), 30), (9, 40, 4, 10), (7, 60, 2, 40), (8, 45, 3, 5), (11, 20, 7, 60)])
    m1, m2 = d1 * v1, d2 * v2
    return [number(f"Metal A has a density of {show(d1)} g/cm³. Metal B has a density of {show(d2)} g/cm³. {show(m1)} g of metal A is melted and mixed with {show(m2)} g of metal B to make one solid block. The total volume doesn't change. Work out the density of the block.", show(F(m1 + m2) / (v1 + v2)),
                   f"the volume of A is {show(m1)} ÷ {show(d1)} = {v1} cm³, or the volume of B is {show(m2)} ÷ {show(d2)} = {v2} cm³", f"a total mass of {show(m1 + m2)} g, or a total volume of {v1 + v2} cm³", "divides the total mass by the total volume, and doesn't just find the mean of the densities", unit="g/cm³",
                   check=f"({show(m1)}+{show(m2)})/({show(m1)}/{show(d1)}+{show(m2)}/{show(d2)})")]


@ask("Ratio", "Interest", 5, "yes")
def two_accounts(r):
    p, n = r.choice([3000, 4000, 5000, 6000]), 3
    c, first, later = r.choice([(3, 4, 2), (F(5, 2), 4, 2), (4, 7, 3), (2, 3, 1), (3, 6, 1), (4, 7, 2), (F(7, 2), 5, 3)])
    one, two = p * (1 + F(c) / 100) ** n, p * (1 + F(first, 100)) * (1 + F(later, 100)) ** (n - 1)
    who, right = r.choice(PEOPLE), two > one
    up = lambda x: show(1 + F(x) / 100)
    return [claim(f"{who} has £{big(p)} to save for {n} years. Account A pays {show(c)}% compound interest every year. Account B pays compound interest of {first}% in the first year, then {later}% in each year after that. {who} says, \"I will have more money after {n} years with Account B.\" Is {who} correct? Show how you know.", right,
                  [f"uses the multiplier {up(c)} for Account A, or finds £{money(p * (1 + F(c) / 100))} after one year", f"Account A comes to £{show(one, 2)}, or close to it", f"uses the multipliers {up(first)} and {up(later)} for Account B, or finds £{money(p * (1 + F(first, 100)))} after one year", f"Account B comes to £{show(two, 2)}, or close to it"],
                  f"{'Yes' if right else 'No'}. Account A: £{big(p)} × {up(c)}³ = £{show(one, 2)}. Account B: £{big(p)} × {up(first)} × {up(later)}² = £{show(two, 2)}. So Account {'B' if right else 'A'} gives more.", "adding up the percentages without working out any amounts")]


# ================================================================ GEOMETRY AND MEASURES

@ask("Geometry", "Similar shapes", 2)
def similar_lengths(r):
    (a, b, c), k = r.choice([(4, 6, 8), (6, 8, 12), (4, 10, 12), (6, 10, 14), (8, 10, 14), (8, 12, 18)]), r.choice([F(3, 2), F(5, 2), 3, 2])
    return [number(f"Triangle P and triangle Q are similar. The sides of triangle P are {a} cm, {b} cm and {c} cm long. The shortest side of triangle Q is {show(a * k)} cm long. Work out the length of the longest side of triangle Q.", show(c * k), f"the scale factor is {show(a * k)} ÷ {a} = {show(k)}", unit="cm", check=f"{c}/{a}*{show(a * k)}")]


@ask("Geometry", "Vectors", 1)
def column_vectors(r):
    a, b, c, d, k = r.randint(2, 6), -r.randint(1, 5), -r.randint(1, 5), r.randint(2, 7), r.choice([2, 3])
    if k * a + c == 0:
        a += 1
    if k * b + d == 0:
        d += 1
    return whole([number(f"Work out the top number of the column vector {k}a + b.", k * a + c, check=f"{k}*{a}+({c})"), number(f"Work out the bottom number of the column vector {k}a + b.", k * b + d, check=f"{k}*({b})+{d}")],
                 "a and b are column vectors. The table shows their numbers.", table(["", "a", "b"], ["Top number", a, minus(c)], ["Bottom number", minus(b), d]))


@ask("Geometry", "Trigonometry", 2, "no")
def exact_trig(r):
    c, where = 2 * r.randint(4, 15), r.choice(["sin", "cos"])
    angle, side = (30, "opposite") if where == "sin" else (60, "next to")
    say, value = r.choice([("tan 45°", 1), ("sin 90°", 1), ("cos 0°", 1), ("cos 60°" if where == "sin" else "sin 30°", F(1, 2))])
    return [number(f"Write down the exact value of {say}", plain(F(value)), check=f"{say[:3]}({say[4:-1]})"),
            number(f"In a right-angled triangle, the hypotenuse (the longest side) is {c} cm and one of the angles is {angle}°. Work out the length of the {'side opposite the' if where == 'sin' else 'shorter side next to the'} {angle}° angle.", c // 2, f"uses {where} {angle}° = 1/2, or {where} {angle}° = length ÷ {c}", unit="cm", check=f"{c}*{where}({angle})")]


@ask("Geometry", "Circles", 3)
def sector_area(r):
    n, angle = r.choice([(6, 60), (6, 40), (12, 30), (9, 40), (4, 45), (6, 120), (10, 36), (8, 45), (3, 80), (5, 72), (12, 150), (4, 135)])
    v = F(n * n * angle, 360)
    return [number(f"A sector of a circle has a radius of {n} cm. The angle at the centre is {angle}°. Work out the area of the sector. Give your answer in terms of π.", f"{show(v)}π", f"the sector is {angle}/360 of the circle, or {plain(F(angle, 360))}", f"the area of the whole circle is π × {n}² = {n * n}π", form="simple", check=f"{angle}/360*{n * n}", hint=IN_PI)]


@ask("Geometry", "Circle theorems", 3)
def angle_at_centre(r):
    c = r.randint(38, 74)
    return whole([number("Work out the size of angle ACB.", c, unit="°", check=f"{2 * c}/2"),
                  words("Write down the circle theorem that you used to find angle ACB.", 1, ["the angle at the centre is twice the angle at the circumference (or edge), or the angle at the edge is half the angle at the centre"], "The angle at the centre is twice the angle at the circumference.", "just saying you halved it"),
                  number("Work out the size of angle OAB.", 90 - c, "OA and OB are both radii, so triangle OAB is isosceles", unit="°", check=f"(180-{2 * c})/2")],
                 f"A, B and C are points on a circle with centre O. C is on the major arc AB (the longer way round from A to B). Angle AOB is {2 * c}°.")


@ask("Geometry", "Trigonometry", 3, "yes")
def area_with_sine(r):
    a, b = r.sample(range(6, 18), 2)
    c = r.choice([n for n in range(35, 140) if not 85 <= n <= 95])
    v = a * b * math.sin(math.radians(c)) / 2
    return [number(f"A triangle has sides of {a} cm and {b} cm. The angle between these two sides is {c}°. Work out the area of the triangle. Give your answer to 1 decimal place.", show(F(v), 1), f"uses area = 1/2 × a × b × sin C, or 1/2 × {a} × {b} × sin {c}°", unit="cm²", check=f"{a}*({b}*sin({c}))/2", near=(v - 0.06, v + 0.06))]


@ask("Geometry", "Similar shapes", 3)
def similar_areas(r):
    a, k = r.choice([4, 6, 8, 10]), r.choice([F(3, 2), F(5, 2), 2, 3])
    area = r.choice([12, 20, 24, 28, 36, 40])
    what = r.choice(["flags", "photos", "stickers", "leaves"])
    return [number(f"Two {what} are similar shapes. The smaller one is {a} cm tall and has an area of {area} cm². The larger one is {show(a * k)} cm tall. Work out the area of the larger one.", show(area * k * k), f"squares the scale factor for length: {show(k)}² = {show(k * k)}", unit="cm²", check=f"{area}*({show(a * k)}/{a})**2")]


@ask("Geometry", "Circles", 4, "yes")
def sector_perimeter(r):
    n, angle = r.randint(5, 16), r.choice([n for n in range(48, 160) if n % 10])
    arc = angle / 360 * 2 * math.pi * n
    v = arc + 2 * n
    return [number(f"A slice of a round cake is the shape of a sector of a circle. The radius is {n} cm and the angle at the centre is {angle}°. Work out the perimeter of the sector. Give your answer to 1 decimal place.", show(F(v), 1), f"the arc: {angle}/360 × 2 × π × {n}, which is {arc:.1f} cm", f"adds two radii: {n} + {n}", unit="cm",
                   check=f"{n}*(2+{angle}*pi/180)", near=(v - 0.06, v + 0.06))]


@ask("Geometry", "Sine and cosine rules", 4, "yes")
def sine_rule(r):
    a, c = r.randint(38, 75), r.randint(38, 65)
    side, b = r.randint(7, 16), 180 - a - c
    v = side * math.sin(math.radians(b)) / math.sin(math.radians(a))
    return [number(f"In triangle ABC, angle A is {a}°, angle C is {c}° and BC is {side} cm long. Work out the length of AC. Give your answer to 1 decimal place.", show(F(v), 1), f"angle B = 180 − {a} − {c} = {b}°", f"uses the sine rule: AC ÷ sin {b}° = {side} ÷ sin {a}°", f"{side} × sin {b}° ÷ sin {a}°", unit="cm",
                   check=f"{side}*sin({a}+{c})/sin({a})", near=(v - 0.06, v + 0.06))]


@ask("Geometry", "Sine and cosine rules", 4, "yes")
def cosine_rule(r):
    a, b = r.sample(range(5, 16), 2)
    c = r.choice([n for n in range(40, 135) if not 80 <= n <= 100])
    sq = a * a + b * b - 2 * a * b * math.cos(math.radians(c))
    v = math.sqrt(sq) + a + b
    return [number(f"In triangle PQR, PQ is {a} cm, PR is {b} cm and angle QPR is {c}°. Work out the perimeter of the triangle. Give your answer to 1 decimal place.", show(F(v), 1), f"uses the cosine rule: QR² = {a}² + {b}² − 2 × {a} × {b} × cos {c}°", f"QR² = {sq:.1f}, or QR = {math.sqrt(sq):.1f} cm, or close to them", unit="cm",
                   check=f"{a}+{b}+sqrt(({b}-{a}*cos({c}))**2+({a}*sin({c}))**2)", near=(v - 0.06, v + 0.06))]


@ask("Geometry", "Circle theorems", 4)
def cyclic_quadrilateral(r):
    c = r.choice([n for n in range(98, 137, 2) if n != 120])           # not 120, or two of the angles are the same
    return whole([number("Work out the size of angle ABD.", c // 2, f"angle BAD = 180 − {c} = {180 - c}°", f"AB = AD, so the other two angles in triangle ABD are equal and add to 180 − {180 - c}", unit="°", check=f"(180-(180-{c}))/2"),
                  words("Write down the circle theorem that you used.", 1, ["opposite angles in a cyclic quadrilateral add to 180° (a quadrilateral with all its corners on a circle)"], "Opposite angles in a cyclic quadrilateral add up to 180°.", "angles in a triangle or a quadrilateral, which aren't circle theorems")],
                 f"A, B, C and D are points on a circle, in that order. They make the quadrilateral ABCD. The sides AB and AD are the same length. Angle BCD is {c}°.")


@ask("Geometry", "Similar shapes", 4)
def similar_volumes(r):
    p, q, m = r.choice([(2, 3, 4), (2, 3, 9), (1, 2, 25), (2, 5, 4), (3, 4, 4), (1, 3, 16), (3, 5, 4), (4, 5, 4)])
    v = p ** 3 * r.choice([4, 5, 6, 10] if p > 1 else [35, 40, 60, 80])
    k = F(q, p)
    what = r.choice(["candles", "statues", "bottles", "vases"])
    return [number(f"Two {what} are similar solids. Their surface areas are {p * p * m} cm² and {q * q * m} cm². The volume of the smaller one is {v} cm³. Work out the volume of the larger one.", v // p ** 3 * q ** 3, f"takes the square root of {q * q * m}/{p * p * m}: the scale factor for length is {plain(k)}, or the lengths are in the ratio {p}:{q}", f"cubes it: the scale factor for volume is {plain(k ** 3)}, or {p ** 3}:{q ** 3}", unit="cm³", check=f"{v}*sqrt({q * q * m}/{p * p * m})**3")]


@ask("Geometry", "Volume", 4)
def cone_volume(r):
    n, h, s = r.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (9, 12, 15), (8, 15, 17), (12, 9, 15), (12, 5, 13)])
    return [number(f"A cone has a base with a radius of {n} cm. The sloping side of the cone is {s} cm long. Work out the volume of the cone. Give your answer in terms of π.\n\nVolume of a cone = {frac(1, 3)} × π × r² × h, where r is the radius and h is the height straight up.", f"{n * n * h // 3}π", f"uses Pythagoras to find the height: {s}² − {n}² = {h * h}", f"the height is {h} cm",
                   f"1/3 × π × {n}² × {h}", form="simple", check=f"{n}**2*sqrt({s}**2-{n}**2)/3", hint=IN_PI)]


@ask("Geometry", "Trigonometry", 5, "yes")
def cuboid_diagonal(r):
    a, b = r.sample(range(5, 15), 2)
    angle = r.randint(28, 55)
    base = math.sqrt(a * a + b * b)
    h = base * math.tan(math.radians(angle))
    v = a * b * h
    return [number(f"The base of a cuboid is a rectangle that is {a} cm long and {b} cm wide. A straight line inside the cuboid goes from one bottom corner to the top corner furthest away from it. This line makes an angle of {angle}° with the base. Work out the volume of the cuboid. Give your answer to 3 significant figures.",
                   show(sums_3sf(v)), f"uses Pythagoras on the base: {a}² + {b}² = {a * a + b * b}", f"the diagonal of the base is √{a * a + b * b} = {base:.2f} cm", f"height = {base:.2f} × tan {angle}°", f"the height is {h:.1f} cm, or close to it", unit="cm³", check=f"{a}*{b}*sqrt({a}**2+{b}**2)*sin({angle})/cos({angle})", near=(v * 0.99, v * 1.01))]


def sums_3sf(v):
    """Rounded to 3 significant figures."""
    size = F(10) ** (math.floor(math.log10(v)) - 2)
    return math.floor(F(v) / size + F(1, 2)) * size


@ask("Geometry", "Sine and cosine rules", 5, "yes")
def area_from_sides(r):
    a, b, c = r.choice([(7, 8, 11), (6, 9, 12), (8, 10, 13), (5, 9, 11), (9, 11, 15), (10, 12, 17), (6, 7, 10), (7, 11, 14), (8, 9, 14)])
    cos = F(a * a + b * b - c * c, 2 * a * b)
    angle = math.degrees(math.acos(cos))
    v = a * b * math.sin(math.radians(angle)) / 2
    s = F(a + b + c, 2)
    return [number(f"A triangular garden has sides of {a} m, {b} m and {c} m. Work out the area of the garden. Give your answer to 1 decimal place.", show(F(v), 1), "uses the cosine rule to find an angle, with the numbers put in correctly", "finds the cosine of the angle, like " + minus(f"{float(cos):.3f}") + f" for the angle opposite the {c} m side",
                   f"finds one angle, like {angle:.1f}°", "uses area = 1/2 × a × b × sin C with the angle between the two sides", unit="m²", check=f"sqrt({show(s)}*({show(s)}-{a})*({show(s)}-{b})*({show(s)}-{c}))", near=(v - 0.11, v + 0.11))]


@ask("Geometry", "Vectors", 5)
def vector_ratio(r):
    m, k = r.choice([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)])
    n = m + k
    p, q = r.sample([1, 2, 3], 2)
    x, y = k * p, m * q
    g = math.gcd(x, y)
    return [number(f"OAB is a triangle. The vector from O to A is {n * p}a. The vector from O to B is {n * q}b. The point P is on the line AB, and AP:PB = {m}:{k}. Find the vector from O to P in terms of a and b. Give your answer in its simplest form.", f"{term(x, 'a', True)}{term(y, 'b')}",
                   f"the vector from A to B is −{n * p}a + {n * q}b, or AP is {m}/{n} of AB", "goes from O to A and then from A to P, or from O to B and then from B to P", form="simple", accept=[f"{g}({term(x // g, 'a', True)}{term(y // g, 'b')})"] if g > 1 else [])]


@ask("Geometry", "Volume", 5)
def toy_volume(r):
    n, h = r.choice([(3, 7), (3, 10), (6, 8), (6, 11), (3, 5), (6, 14), (9, 10), (3, 12)])
    ball, cone = 2 * n ** 3 // 3, n * n * h // 3
    return [number(f"A solid toy is a cone on top of a hemisphere (half a sphere). The cone and the hemisphere both have a radius of {n} cm. The whole toy is {n + h} cm tall. Work out the volume of the toy. Give your answer in terms of π.\n\nVolume of a cone = {frac(1, 3)} × π × r² × h\nVolume of a sphere = {frac(4, 3)} × π × r³",
                   f"{ball + cone}π", f"the height of the cone is {n + h} − {n} = {h} cm", f"the cone: 1/3 × π × {n}² × {h} = {cone}π", f"halves the sphere: 1/2 × 4/3 × π × {n}³", f"the hemisphere is {ball}π", form="simple", check=f"{n}**2*({h}+2*{n})/3", hint=IN_PI)]


@ask("Geometry", "Circle theorems", 5)
def two_tangents(r):
    p = r.choice([n for n in range(32, 81, 4) if n != 60])
    return [number(f"A, B and C are points on a circle with centre O. The tangents to the circle at A and B meet at the point P. Angle APB is {p}°. C is on the major arc AB (the longer way round from A to B), and CA = CB. Work out the size of angle OBC.", (180 - p) // 4, f"angle AOB = 360 − 90 − 90 − {p} = {180 - p}°, because a tangent meets a radius at 90°",
                   f"angle ACB is half of angle AOB: {(180 - p) // 2}°", f"angle CBA = {45 + p // 4}° and angle OBA = {p // 2}°, or uses the equal angles in triangle OBC", unit="°", check=f"(180-(180-{p})/2)/2-{p}/2")]


# ================================================================ STATISTICS AND PROBABILITY

@ask("Statistics", "Box plots", 1)
def box_facts(r):
    low = r.randint(3, 15)
    q1 = low + r.randint(3, 8)
    mid = q1 + r.randint(3, 8)
    q3 = mid + r.randint(2, 9)
    high = q3 + r.randint(4, 12)
    what = r.choice(["waiting times, in minutes, at a clinic", "ages, in years, of the trees in a park", "journey times, in minutes, of some workers"])
    return whole([number("Work out the range.", high - low, check=f"{high}-{low}"), number("Work out the interquartile range.", q3 - q1, check=f"{q3}-{q1}")], f"The table has the information needed to draw a box plot of the {what}.",
                 table(["Lowest", "Lower quartile", "Median", "Upper quartile", "Highest"], [low, q1, mid, q3, high]))


@ask("Statistics", "Venn diagrams and sets", 2)
def set_union(r):
    top = r.choice([12, 14, 15, 16])
    kinds = [("even numbers", lambda n: n % 2 == 0), ("multiples of 3", lambda n: n % 3 == 0), ("factors of 12", lambda n: 12 % n == 0), ("multiples of 4", lambda n: n % 4 == 0), ("square numbers", lambda n: math.isqrt(n) ** 2 == n), ("numbers less than 7", lambda n: n < 7)]
    while True:
        (x, one), (y, two) = r.sample(kinds, 2)
        a, b = {n for n in range(1, top + 1) if one(n)}, {n for n in range(1, top + 1) if two(n)}
        if len(a & b) >= 2 and a - b and b - a and len(a | b) < top:
            break
    return whole([number("List the members of A ∩ B.", ", ".join(map(str, sorted(a & b))), form="list", hint="Put commas between them."), number("How many members are there in A ∪ B?", len(a | b), check=f"{len(a)}+{len(b)}-{len(a & b)}")],
                 f"ξ = whole numbers from 1 to {top}\nA = {x}\nB = {y}")


@ask("Statistics", "Cumulative frequency", 2)
def cumulative(r):
    while True:
        f = [r.randint(3, 9), r.randint(8, 20), r.randint(8, 20), r.randint(5, 15), r.randint(2, 7)]
        n, up = sum(f), [sum(f[:i + 1]) for i in range(5)]
        spot = next(i for i in range(5) if up[i] >= n / 2)
        if n % 10 == 0 and up[spot] > n // 2 and spot in (1, 2, 3):
            break
    a, b = spot * 10, spot * 10 + 10
    return whole([number("Work out the cumulative frequency for t ≤ 30.", up[2], check=f"{n}-{f[3]}-{f[4]}"),
                  number("Which group contains the median?", f"{a} < t ≤ {b}", f"the median is at position {n // 2} (or {show(F(n + 1, 2))})", form="words", accept=[f"{a}-{b}", f"{a} to {b}", f"{a}<t<={b}", f"{a}<t<{b}", f"{a}≤t≤{b}", f"{a}<=t<={b}", f"between {a} and {b}", f"{a} - {b} minutes", f"{a} to {b} minutes"], hint="Type it like 0 to 10.")],
                 f"The table shows the times, t minutes, that {n} people spent in a shop.", table(["Time, t (minutes)", "Frequency"], *[[f"{10 * i} < t ≤ {10 * i + 10}", k] for i, k in enumerate(f)]))


@ask("Statistics", "Histograms", 3)
def frequency_density(r):
    widths = r.choice([(10, 5, 15, 20), (20, 10, 5, 15), (5, 10, 20, 15), (10, 20, 15, 5)])
    f = [w * F(r.choice([4, 6, 8, 12, 14, 16, 18, 22, 24]), 10) for w in widths]
    ends = [sum(widths[:i]) for i in range(5)]
    i, j, other = r.sample(range(4), 3)
    rows = []
    for n in range(4):
        d = show(f[n] / widths[n])
        rows.append([f"{ends[n]} < h ≤ {ends[n + 1]}", "?" if n == j else show(f[n]), "?" if n in (i,) else d])
    return whole([number(f"Work out the frequency density for {ends[i]} < h ≤ {ends[i + 1]}.", show(f[i] / widths[i]), f"divides by the width of the group: {show(f[i])} ÷ {widths[i]}", check=f"{show(f[i])}/({ends[i + 1]}-{ends[i]})"),
                  number(f"Work out the frequency for {ends[j]} < h ≤ {ends[j + 1]}.", show(f[j]), check=f"{show(f[j] / widths[j])}*({ends[j + 1]}-{ends[j]})")],
                 "The table is for drawing a histogram of the heights, h cm, of some plants. Two numbers are missing.", table(["Height, h (cm)", "Frequency", "Frequency density"], *rows))


@ask("Statistics", "Sampling", 3)
def recapture(r):
    first, second, tagged = r.choice([(40, 50, 8), (30, 40, 6), (60, 45, 9), (50, 60, 12), (24, 50, 6), (80, 70, 14), (35, 40, 7), (45, 60, 10)])
    animal, where = r.choice([("fish", "lake"), ("newts", "pond"), ("beetles", "wood"), ("crabs", "rock pool")])
    who = r.choice(PEOPLE)
    return whole([number(f"Work out an estimate for the total number of {animal} in the {where}.", first * second // tagged, f"{tagged}/{second} of the second sample were marked, or writes {first}/N = {tagged}/{second}", check=f"{first}/({tagged}/{second})"),
                  words("Write down one thing you assumed to get your answer.", 1, [f"no {animal} were born, died, arrived or left between the two samples, or the total stayed the same, or the marks didn't come off, or the marked ones mixed in evenly, or every one was equally likely to be caught"], f"The marked {animal} mixed in with all the others before the second sample.", "the estimate is accurate")],
                 f"{who} wants to estimate how many {animal} there are in a {where}. {who} catches {first}, marks them and lets them go. The next day {who} catches {second}, and {tagged} of them are marked.")


@ask("Statistics", "Box plots", 3)
def compare_boxes(r):
    m1, i1, m2, i2 = r.choice([(24, 8, 31, 15), (42, 21, 36, 9), (18, 12, 15, 5), (55, 14, 61, 26), (33, 10, 27, 17)])
    s1, s2 = i1 // 2 + 1, i2 // 2
    x, y = r.choice([("Town A", "Town B"), ("Year 10", "Year 11"), ("Route 1", "Route 2")])
    stem = {"Town A": "A company rents out bikes in two towns. The table is about the number of bikes hired each day.", "Year 10": "Two year groups take the same quiz. The table is about their scores.", "Route 1": "A driver tries two routes to work. The table is about the journey times in minutes."}[x]
    more, less = (x, y) if m1 > m2 else (y, x)
    steady, loose = (x, y) if i1 < i2 else (y, x)
    usual = {"Town A": ("usually hired more bikes", "usually hired fewer"), "Year 10": ("usually scored higher", "usually scored lower"), "Route 1": ("usually took longer", "was usually quicker")}[x]
    row = lambda name, m, i, s: [name, m - s, m, m - s + i]
    return whole([words(f"Compare {x} and {y}. Write down two comparisons, using the median and the interquartile range.", 4, [f"compares the medians, {m1} and {m2}, with a word like higher or lower", f"says what that means: {more} {usual[0]}, or {less} {usual[1]}", f"works out and compares the interquartile ranges, {i1} and {i2}, with a word like bigger or smaller", f"says what that means: {steady} was more consistent, or {loose} was more spread out"],
                        f"{more} has a higher median ({max(m1, m2)} against {min(m1, m2)}), so it {usual[0]}. {steady} has a smaller interquartile range ({min(i1, i2)} against {max(i1, i2)}), so it was more consistent.", "numbers copied from the table with nothing compared")], stem,
                 table(["", "Lower quartile", "Median", "Upper quartile"], row(x, m1, i1, s1), row(y, m2, i2, s2)))


@ask("Statistics", "Probability", 4)
def same_colour(r):
    a, b = r.sample(range(3, 9), 2)
    n = a + b
    x, y = r.sample(["red", "blue", "green", "yellow", "purple"], 2)
    who = r.choice(PEOPLE)
    return [number(f"A bag has {a} {x} counters and {b} {y} counters. {who} takes two counters at random, without putting the first one back. Work out the probability that they are the same colour.", plain(F(a * (a - 1) + b * (b - 1), n * (n - 1))), f"both {x}: {a}/{n} × {a - 1}/{n - 1}, or both {y}: {b}/{n} × {b - 1}/{n - 1}", "adds the two probabilities, or finds the probability of different colours and takes it from 1",
                   check=f"1-2*{a}*{b}/({n}*{n - 1})", hint="Type a fraction like 3/8.")]


@ask("Statistics", "Venn diagrams and sets", 4)
def survey_given(r):
    a, both, b, none = r.randint(6, 16), r.randint(4, 11), r.randint(6, 16), r.randint(3, 9)
    n = a + both + b + none
    x, y = r.choice([("tennis", "football"), ("the guitar", "the piano"), ("chess", "darts"), ("the drums", "the violin")])
    return whole([number("How many of them play both?", both, f"{n} − {none} = {n - none} play at least one", f"{a + both} + {both + b} = {a + 2 * both + b}, which counts the ones who play both twice, or fills in a Venn diagram using x", check=f"{a + both}+{both + b}+{none}-{n}"),
                  number(f"One of the people who play {x} is picked at random. What is the probability that this person also plays {y}?", f"{both}/{a + both}", check=f"{both}/{a + both}", hint="Type a fraction like 3/8.")],
                 f"{n} people are asked what they play. {a + both} play {x}, {both + b} play {y}, and {none} play neither.")


@ask("Statistics", "Histograms", 4)
def part_of_a_group(r):
    f = [r.choice([10, 15, 20, 25]), r.choice([30, 40, 50]), r.choice([20, 30, 40]), r.randint(4, 15)]
    k = r.choice([2, 3, 4, 6, 7, 8])
    part = f[2] * (10 - k) // 10
    return whole([number(f"Estimate how many of the cars were going faster than {50 + k} mph.", part + f[3], f"{10 - k}/10 of the 50 < s ≤ 60 group is above {50 + k} mph", f"{part} cars from that group", f"adds on the {f[3]} cars in the fastest group", check=f"{f[2]}*(60-{50 + k})/(60-50)+{f[3]}"),
                  words("Write down one thing you assumed to get your estimate.", 1, ["the speeds in the group are spread out evenly, or the cars in the 50 < s ≤ 60 group are equally spread"], "The speeds in the 50 < s ≤ 60 group are spread out evenly.", "the cars all kept the same speed")],
                 "The table shows the speeds, s mph, of some cars on a road.", table(["Speed, s (mph)", "Number of cars"], ["30 < s ≤ 40", f[0]], ["40 < s ≤ 50", f[1]], ["50 < s ≤ 60", f[2]], ["60 < s ≤ 70", f[3]]))


@ask("Statistics", "Probability", 5)
def how_many_counters(r):
    red, n = r.choice([(6, 10), (3, 10), (4, 9), (3, 6), (5, 10), (6, 9), (4, 10), (3, 9), (6, 16), (7, 15), (4, 8), (5, 6), (10, 15), (5, 9)])
    chance, k = F(red * (red - 1), n * (n - 1)), n * (n - 1)
    who = r.choice(PEOPLE)
    return [number(f"A bag has n counters. {red} of them are red. {who} takes two counters at random, without putting the first one back. The probability that both counters are red is {frac(chance)}. Work out the value of n.", n, f"{red}/n × {red - 1}/(n − 1) = {plain(chance)}", f"n(n − 1) = {k}, or n² − n − {k} = 0",
                   f"factorises, uses the quadratic formula, or looks for two numbers next to each other that multiply to {k}", check=f"(1+sqrt(1+4*{red}*{red - 1}/({chance})))/2")]


@ask("Statistics", "Probability", 5)
def which_machine(r):
    a, p, q = r.choice([(60, 5, 10), (70, 2, 4), (30, 10, 5), (80, 5, 10), (40, 3, 7), (75, 4, 8), (20, 10, 5), (55, 4, 2), (65, 6, 2)])
    b, thing, bad = 100 - a, *r.choice([("light bulbs", "faulty"), ("mugs", "chipped"), ("phone cases", "scratched")])
    one, two = F(a * p, 10000), F(b * q, 10000)
    return [number(f"A factory has two machines that make {thing}. Machine A makes {a}% of them and Machine B makes the rest. {p}% of the {thing} from Machine A are {bad}. {q}% of the {thing} from Machine B are {bad}. One of the {bad} {thing} is picked at random. Work out the probability that it came from Machine A. Give your answer as a fraction.", plain(one / (one + two)),
                   f"Machine A and {bad}: {show(F(a, 100))} × {show(F(p, 100))} = {show(one)}, or the same idea with a total like 10,000", f"Machine B and {bad}: {show(F(b, 100))} × {show(F(q, 100))} = {show(two)}", f"divides the first one by the total: {show(one)} ÷ {show(one + two)}",
                   check=f"1/(1+{b}*{q}/({a}*{p}))", hint="Type a fraction like 3/8.")]


@ask("Statistics", "Histograms", 5)
def mean_from_histogram(r):
    widths, mids, ends = (10, 10, 20, 20), (5, 15, 30, 50), (0, 10, 20, 40, 60)
    while True:
        f = [r.randrange(2, 16), r.randrange(4, 22), r.randrange(4, 30, 2), r.randrange(2, 14, 2)]
        n, total = sum(f), sum(a * b for a, b in zip(f, mids))
        if n in (20, 25, 40, 50) and F(total, n).denominator in (1, 2, 5, 10):
            break
    d = [F(a, w) for a, w in zip(f, widths)]
    return whole([number("Work out an estimate for the mean time.", show(F(total, n)), f"multiplies each frequency density by the width of its group, like {show(d[2])} × 20 = {f[2]}", f"the frequencies are {', '.join(map(str, f))}, which add to {n}", "uses the middle of each group: 5, 15, 30 and 50", f"multiplies the middles by the frequencies and adds: {big(total)}",
                         unit="minutes", check="(" + "+".join(f"{show(x)}*{w}*{m}" for x, w, m in zip(d, widths, mids)) + ")/(" + "+".join(f"{show(x)}*{w}" for x, w in zip(d, widths)) + ")")],
                 "A histogram shows the times, t minutes, that some people spent at a gym. The table gives the height of each bar.", table(["Time, t (minutes)", "Frequency density"], *[[f"{a} < t ≤ {b}", show(x)] for a, b, x in zip(ends, ends[1:], d)]))
