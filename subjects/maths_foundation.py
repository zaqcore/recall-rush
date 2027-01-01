"""Whole GCSE Maths Foundation papers, with no notes needed. Written by our code, not by AI.

Why not AI? Maths has one right answer, and AI gets sums wrong. So each function below is a question
we wrote ourselves, with the numbers, names and stories left open. Every paper fills them in again,
so there's always a new one, it's ready at once, and the answer is worked out by the computer. The AI
only helps at the end, reading the working and the written answers.

How it fits together:
- @ask(...) puts a question in the bank with its part of maths, its topic, how hard it is (1 to 5,
  a fifth of the paper each) and which paper it suits: "no" calculator, "yes", or "any".
- Each function gets r, a random number maker, and gives back a list of parts. number(), words() and
  claim() make the parts (see subjects/bank.py).
- subjects/bank.py picks the questions so the marks add up and each part of maths gets its share. The
  shares are the ones the government sets for every GCSE Maths Foundation paper.

These are our own questions. They aren't copied from, or based on, any exam board's papers.
"""
import math
import random
from fractions import Fraction as F

from subjects.bank import Bank, chart, claim, number, size, table, whole, words

SHARES = {"Number": 25, "Algebra": 20, "Ratio": 25, "Geometry": 15, "Statistics": 15}     # % of the marks
SIZES = {10: size("10 questions", 30, 35, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 43, 50, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 80, 90, {k: 5 for k in range(1, 6)})}
CALCULATOR = {"no": "Non-calculator", "yes": "Calculator"}
RULES = {"no": "You must not use a calculator.", "yes": "You can use a calculator."}
FOUNDATION = Bank("GCSE Maths Foundation", "Maths", "calculator", SHARES, SIZES, "Paper", CALCULATOR, RULES, "maths")
PEOPLE = ["Mia", "Amir", "Josh", "Priya", "Leah", "Omar", "Chloe", "Ben", "Zara", "Tom", "Aisha", "Callum", "Grace", "Yusuf", "Ella", "Dan"]


def ask(strand, topic, level, calculator="any"):
    return FOUNDATION.ask(strand, topic, level, None if calculator == "any" else calculator)


def show(n, places=None):
    """12.50 -> 12.5, 3.0 -> 3, or exactly this many decimal places."""
    if places is not None:
        size = F(10) ** places
        n = F(math.floor(abs(F(n)) * size + F(1, 2)) * (1 if n >= 0 else -1), size)
        return f"{float(n):.{places}f}"
    n = F(n)
    return str(n.numerator) if n.denominator == 1 else f"{float(n):.6f}".rstrip("0").rstrip(".")


def money(n):
    """Pounds, with pence only if there are some."""
    return show(n) if F(n).denominator == 1 else show(n, 2)


def big(n):
    return f"{n:,}"


def minus(n):
    return str(n).replace("-", "−")


def frac(top, bottom=None):
    """A fraction for a question. The page turns ⁄ into a proper stacked fraction."""
    f = F(top) if bottom is None else F(top, bottom)
    return f"{f.numerator}⁄{f.denominator}"


def plain(f):
    return f"{f.numerator}/{f.denominator}" if f.denominator != 1 else str(f.numerator)


def people(r, n):
    return r.sample(PEOPLE, n)


def term(n, letter, first=False):
    """+ 3x, − x, or 3x at the start."""
    size = "" if abs(n) == 1 and letter else str(abs(n))
    return (("−" if n < 0 else "") if first else (" − " if n < 0 else " + ")) + size + letter


def clock(minutes):
    return f"{minutes // 60 % 24:02d}:{minutes % 60:02d}"


POWERS = "Type x² as x^2."
OF_TEN = "Type 10⁶ as 10^6."


# ================================================================ NUMBER

@ask("Number", "Decimals", 1)
def smallest_decimal(r):
    a = r.randint(2, 7)
    b = r.randint(1, 9)
    c = r.choice([n for n in range(1, 10) if n != b])
    choices = [f"0.{a}", f"0.{a}0{b}", f"0.0{a}{c}", f"0.{a + 1}", f"0.{a - 1}{c}"]
    low, high = min(choices, key=float), max(choices, key=float)
    r.shuffle(choices)
    return whole([number("Write down the smallest number.", low, check=f"min({', '.join(choices)})"),
                  number("Write down the largest number.", high, check=f"max({', '.join(choices)})")], "Here are some numbers.\n\n" + "      ".join(choices))


@ask("Number", "Place value", 1)
def digit_value(r):
    digits = r.sample(range(1, 10), 5)
    n, at = int("".join(map(str, digits))), r.randint(1, 3)
    value = digits[at] * 10 ** (4 - at)
    names = {1: "thousand", 2: "hundred", 3: "ten"}
    near = 10 ** (4 - at)
    return whole([number(f"Write down the value of the digit {digits[at]}.", value, check=f"{digits[at]}*{near}", accept=()),
                  number(f"Round the number to the nearest {names[at]}.", (n + near // 2) // near * near, check=str(n))], f"Here is a number: {big(n)}")


@ask("Number", "Decimals", 1, "no")
def times_ten(r):
    a, b = F(r.choice([n for n in range(21, 99) if n % 10]), 10), r.choice([n for n in range(23, 98) if n % 10])
    return [number(f"Work out {show(a)} × 100", show(a * 100), check=f"{show(a)}*100"), number(f"Work out {b} ÷ 10", show(F(b, 10)), check=f"{b}/10")]


@ask("Number", "Fractions, decimals and percentages", 1)
def swap_forms(r):
    f = r.choice([F(3, 4), F(1, 4), F(2, 5), F(3, 5), F(4, 5), F(7, 10), F(3, 10), F(1, 5), F(9, 10)])
    p = r.choice([n for n in range(11, 98) if n % 10])
    return [number(f"Write {frac(f)} as a decimal.", show(f), check=f"{f.numerator}/{f.denominator}"),
            number(f"Write 0.{p} as a percentage.", p, unit="%", check=f"0.{p}*100")]


@ask("Number", "Negative numbers", 1)
def temperatures(r):
    low, rise = -r.randint(3, 9), r.randint(12, 19)
    fall = r.randint(3, 6)
    return whole([number("How many degrees did the temperature rise by?", rise, unit="°C", check=f"{low + rise}-({low})"),
                  number(f"By midnight it was {fall} degrees colder than at 6 am. What was the temperature at midnight?", low - fall, unit="°C", check=f"{low}-{fall}")],
                 f"One winter day in {r.choice(['Leeds', 'Durham', 'Glasgow', 'Cardiff'])} it was {minus(low)}°C at 6 am and {low + rise}°C at noon.")


@ask("Number", "Factors and multiples", 1)
def all_factors(r):
    n = r.choice([12, 18, 20, 28, 32, 45, 50])
    fs = [d for d in range(1, n + 1) if n % d == 0]
    return [number(f"Write down all the factors of {n}.", ", ".join(map(str, fs)), f"at least {len(fs) - 2} of the {len(fs)} factors, with no more than one wrong", form="list",
                   hint="Put commas between them.")]


@ask("Number", "Time", 1)
def film_ends(r):
    start, long = r.randint(13, 18) * 60 + r.choice([10, 25, 35, 40, 50]), r.choice([85, 95, 105, 110, 115, 125])
    who = r.choice(PEOPLE)
    return [number(f"{who} watches a film that starts at {clock(start)}. It lasts {long} minutes. What time does the film end?", clock(start + long),
                   f"{long} minutes is {long // 60} hour{'s' if long >= 120 else ''} {long % 60} minutes, or a time after adding part of it, like {clock(start + 60)}", form="time")]


@ask("Number", "Money", 2)
def change_from(r):
    (a, pa), (b, pb) = r.sample([("sandwiches", 2.45), ("coffees", 2.35), ("cakes", 1.85), ("bottles of water", 1.15), ("bowls of soup", 3.25), ("muffins", 1.65)], 2)
    na, nb = r.sample([2, 3, 4], 2)
    pa, pb = F(str(pa)), F(str(pb))
    cost = na * pa + nb * pb
    note = 20 if cost < 19 else 30
    return whole([number(f"{r.choice(PEOPLE)} buys {na} {a} and {nb} {b}, and pays with £{note}. How much change is there?", show(note - cost, 2),
                         f"{na} × £{show(pa, 2)} = £{show(na * pa, 2)}, or {nb} × £{show(pb, 2)} = £{show(nb * pb, 2)}", f"a total of £{show(cost, 2)}", unit="£",
                         check=f"{note}-({na}*{show(pa)}+{nb}*{show(pb)})")], "", table(["In a café", "Price each"], [a.capitalize(), f"£{show(pa, 2)}"], [b.capitalize(), f"£{show(pb, 2)}"]))


@ask("Number", "Multiplying and dividing", 2, "no")
def long_multiply(r):
    a, b = r.randint(124, 389), r.choice([n for n in range(23, 68) if n % 10])
    return [number(f"Work out {a} × {b}", a * b, f"one part right: {a} × {b % 10} = {big(a * (b % 10))}, or {a} × {b // 10 * 10} = {big(a * (b // 10 * 10))}", "adds the two parts together", check=f"{a}*{b // 10 * 10}+{a}*{b % 10}")]


@ask("Number", "Multiplying and dividing", 2, "no")
def long_divide(r):
    b, n = r.choice([13, 14, 16, 17, 18, 23, 24]), r.randint(23, 58)
    return [number(f"{r.choice(['A baker packs', 'A shop packs', 'A farmer packs'])} {big(b * n)} eggs into boxes of {b}. How many boxes are filled?", n,
                   f"starts the division {b * n} ÷ {b}, or takes away lots of {b}", check=f"{b * n}/{b}")]


@ask("Number", "Fractions", 2)
def fraction_of(r):
    d = r.choice([5, 6, 7, 8, 9])
    t = r.choice([n for n in range(2, d) if math.gcd(n, d) == 1])
    each = r.randint(6, 15)
    thing = r.choice(["cars in a car park are red", "books on a shelf are novels", "seeds in a packet grow", "children at a club are girls"])
    noun = thing.split()[0]
    return [number(f"There are {d * each} {noun}{thing[len(noun):].split(' are ')[0].split(' grow')[0]}. {frac(t, d)} of them {'grow' if 'grow' in thing else 'are ' + thing.split(' are ')[1]}. How many is that?", t * each,
                   f"{d * each} ÷ {d} = {each}, or {d * each} × {t}", check=f"{d * each}*{t}/{d}")]


@ask("Number", "Fractions", 2, "no")
def add_fractions(r):
    while True:
        b, d = r.sample([3, 4, 5, 7, 8], 2)
        a, c = r.randint(1, b - 1), r.randint(1, d - 1)
        if math.gcd(a, b) == 1 == math.gcd(c, d) == math.gcd(b, d) and F(a, b) + F(c, d) < 1:
            break
    return [number(f"Work out {frac(a, b)} + {frac(c, d)}", plain(F(a, b) + F(c, d)), f"both over the same bottom number, like {a * d}/{b * d} and {c * b}/{b * d}", check=f"{a}/{b}+{c}/{d}", hint="Type a fraction like 3/4.")]


@ask("Number", "Order of operations", 2)
def order_of_operations(r):
    a, b, c = r.randint(4, 9), r.randint(3, 6), r.randint(3, 5)
    x, y, z = r.randint(20, 40), r.randint(3, 6), r.randint(2, 5)
    who = r.choice(PEOPLE)
    return [number(f"Work out ({a} + {b}) × {c}", (a + b) * c, check=f"{a}*{c}+{b}*{c}"),
            claim(f"{who} says, \"{x} − {y} × {z} = {(x - y) * z}\". Is {who} correct?", False, [f"you multiply first, or {y} × {z} = {y * z}, or the answer is {x - y * z}"],
                  f"No. You multiply before you subtract, so it's {x} − {y * z} = {x - y * z}.")]


@ask("Number", "Estimating", 2, "no")
def estimate(r):
    a, b = r.choice([3, 4, 6, 7, 8]), r.choice([2, 3, 4, 5])
    n, price = a * 10 + r.choice([-2, -1, 1, 2]), F(b * 100 + r.choice([-7, -5, 5, 7, 12]), 100)
    return [number(f"{r.choice(PEOPLE)} buys {n} metres of ribbon. It costs £{show(price, 2)} for each metre. By rounding each number to 1 significant figure, estimate the total cost.", a * 10 * b,
                   f"{a * 10} and {b}", unit="£", check=f"{a * 10}*{b}+0*({n}*{show(price)})")]


@ask("Number", "Powers and roots", 2)
def powers_roots(r):
    a, b = r.choice([2, 3, 4, 5]), r.choice([6, 7, 8, 9, 11, 12])
    return [number(f"Work out the value of {a}³", a ** 3, check=f"{a}*{a}*{a}"), number(f"Work out √{b * b} + {a}²", b + a * a, f"√{b * b} = {b}, or {a}² = {a * a}", check=f"sqrt({b * b})+{a}*{a}")]


@ask("Number", "Factors and multiples", 3)
def buses_leave(r):
    a, b = r.choice([(12, 15), (8, 12), (10, 12), (15, 20), (12, 18), (9, 12), (10, 15)])
    every, start = math.lcm(a, b), r.choice([7, 8, 9]) * 60
    first, second = r.sample(["the town centre", "the hospital", "the beach", "the college"], 2)
    return [number(f"Buses to {first} leave every {a} minutes. Buses to {second} leave every {b} minutes. A bus to each place leaves at {clock(start)}. When is the next time both buses leave together?",
                   clock(start + every), f"lists the multiples of {a} and {b}, or lists the times of both buses", f"{every} minutes, or finds {every} as the lowest common multiple", form="time")]


@ask("Number", "Prime factors", 3)
def prime_factors(r):
    n, answer = r.choice([(60, "2² × 3 × 5"), (72, "2³ × 3²"), (84, "2² × 3 × 7"), (90, "2 × 3² × 5"), (120, "2³ × 3 × 5"), (126, "2 × 3² × 7"), (140, "2² × 5 × 7"), (150, "2 × 3 × 5²")])
    return [number(f"Write {n} as a product of its prime factors.", answer, f"starts a factor tree or divides by a prime, like {n} = 2 × {n // 2}", "finds all the prime factors",
                   form="primes", check=answer.replace(" ", ""), hint="Type 2² × 3 as 2^2 x 3.")]


@ask("Number", "Fractions", 3)
def class_travel(r):
    a, b = r.choice([(F(1, 4), F(2, 5)), (F(1, 3), F(1, 4)), (F(3, 8), F(1, 4)), (F(1, 2), F(1, 5)), (F(1, 6), F(1, 4)), (F(2, 5), F(1, 3)), (F(1, 5), F(3, 10))])
    size = math.lcm(a.denominator, b.denominator)
    total = size * r.choice([n for n in range(2, 13) if 60 <= size * n <= 240] or [6])
    return [number(f"There are {total} students in a year group. {frac(a)} of them walk to school. {frac(b)} of them cycle. The rest come by bus. How many students come by bus?", total - a * total - b * total,
                   f"{plain(a)} of {total} = {a * total}, or {plain(b)} of {total} = {b * total}, or adds the two fractions", f"{a * total + b * total} students walk or cycle, or {plain(1 - a - b)} come by bus",
                   check=f"{total}*(1-{a}-{b})")]


@ask("Number", "Fractions", 3, "no")
def divide_fractions(r):
    while True:
        w, (a, b), (c, d) = r.randint(1, 3), r.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]), r.choice([(2, 5), (3, 5), (5, 6), (3, 8), (5, 8), (4, 9)])
        top = F(w * b + a, b)
        if (top / F(c, d)).denominator <= 12:
            break
    return [number(f"Work out {w} {frac(a, b)} ÷ {frac(c, d)}\nGive your answer as a fraction or a mixed number.", plain(top / F(c, d)), f"{top.numerator}/{top.denominator}, writing the first number as a top-heavy fraction",
                   f"turns the second fraction upside down and multiplies: × {d}/{c}", check=f"({w}+{a}/{b})/({c}/{d})", hint="Type a fraction like 3/4.")]


@ask("Number", "Standard form", 4)
def standard_form(r):
    a, p = F(r.choice([n for n in range(12, 98) if n % 10]), 10), r.randint(4, 6)
    b, c, m, n = *r.choice([(2, 3), (2, 4), (3, 2), (3, 3)]), r.randint(3, 6), r.randint(2, 5)
    small = r.choice([n for n in range(2, 10)])
    return [number(f"Write {show(a)} × 10{'⁰¹²³⁴⁵⁶'[p]} as an ordinary number.", int(a * 10 ** p), check=f"{show(a)}*10**{p}"),
            number(f"Write 0.000{small} in standard form.", f"{small} × 10^-4", check=f"{small}/10000", hint="Type 10⁻³ as 10^-3."),
            number(f"Work out ({b} × 10{'⁰¹²³⁴⁵⁶'[m]}) × ({c} × 10{'⁰¹²³⁴⁵⁶'[n]})\nGive your answer in standard form.", f"{b * c} × 10^{m + n}", f"{b} × {c} = {b * c}, or adds the powers to get {m + n}", check=f"{b * c}*10**{m}*10**{n}", hint=OF_TEN)]


@ask("Number", "Rounding and bounds", 4)
def bounds(r):
    n = F(r.choice([k for k in range(31, 98) if k % 10]), 10)
    what = r.choice(["length of a pencil case", "width of a book", "height of a mug"])
    return whole([number(f"Write down the smallest length it could be.", show(n - F(1, 20)), unit="cm", check=f"{show(n)}-0.05"),
                  words(f"{r.choice(PEOPLE)} says the length must be less than {show(n + F(1, 20))} cm. Explain why.", 1, [f"{show(n + F(1, 20))} would round up to {show(n + F(1, 10))}, or it's the upper bound, or it's halfway to the next one"],
                        f"Because {show(n + F(1, 20))} cm would round up to {show(n + F(1, 10))} cm.")], f"The {what} is {show(n)} cm, correct to 1 decimal place.")


@ask("Number", "Fractions", 5)
def water_tank(r):
    a, b = r.choice([(F(1, 4), F(3, 5)), (F(1, 3), F(3, 4)), (F(1, 5), F(3, 4)), (F(1, 6), F(2, 3)), (F(3, 8), F(5, 6)), (F(1, 4), F(5, 6))])
    gap = b - a
    full = math.lcm(a.denominator, b.denominator) * r.choice([5, 6, 8, 10])
    added = gap * full
    return [number(f"A water tank is {frac(a)} full. When {added} litres of water are added, it is {frac(b)} full. How much water does the tank hold when it is full?", full,
                   f"takes one fraction from the other: {plain(b)} − {plain(a)}", f"{plain(gap)} of the tank is {added} litres", f"finds one part: {added} ÷ {gap.numerator} = {added / gap.numerator}, or divides {added} by {plain(gap)}", unit="litres", check=f"{added}/({b}-{a})")]


@ask("Number", "Money", 5)
def party_cost(r):
    people_, food, hall, hours = r.choice([24, 30, 32, 36, 40]), F(r.choice([425, 475, 525, 575]), 100), r.choice([18, 22, 24]), r.choice([3, 4, 5])
    cost = people_ * food + hall * hours
    ticket = math.ceil(cost / people_) + r.choice([1, 2])
    who = r.choice(PEOPLE)
    return [number(f"{who} plans a party for {people_} people. Food costs £{show(food, 2)} for each person. The hall costs £{hall} for each hour, for {hours} hours. {who} sells {people_} tickets for £{ticket} each. How much money is left over after paying for everything?",
                   money(people_ * ticket - cost), f"food: {people_} × £{show(food, 2)} = £{money(people_ * food)}", f"hall: {hall} × {hours} = £{hall * hours}", f"tickets: {people_} × £{ticket} = £{people_ * ticket}",
                   f"total cost £{money(cost)}", unit="£", check=f"{people_}*({ticket}-{show(food)})-{hall}*{hours}")]


@ask("Number", "Standard form", 5, "yes")
def light_travel(r):
    a, planet = r.choice([(1.5, "Earth"), (2.28, "Mars"), (1.08, "Venus"), (7.78, "Jupiter")])
    a = F(str(a))
    p = 11 if planet != "Venus" else 11
    seconds = a * 10 ** p / (3 * 10 ** 8)
    return [number(f"Light travels 3 × 10⁸ metres every second. {planet} is about {show(a)} × 10¹¹ metres from the Sun. How many minutes does light take to get from the Sun to {planet}? Give your answer to 1 decimal place.", show(seconds / 60, 1),
                   "divides the distance by the speed", f"{show(seconds, 0)} seconds", "divides by 60", unit="minutes", check=f"{show(a)}*10**11/(3*10**8)/60")]


# ================================================================ ALGEBRA

@ask("Algebra", "Simplifying", 1)
def like_terms(r):
    x, y = r.sample("abcmpty", 2)
    a, b, c, d = r.randint(3, 8), r.randint(2, 6), r.randint(1, 2), r.randint(1, 5)
    return [number(f"Simplify {a}{x} + {b}{y} − {'' if c == 1 else c}{x} + {'' if d == 1 else d}{y}", f"{a - c}{x} + {b + d}{y}", f"{a - c}{x}, or {b + d}{y}", form="simple")]


@ask("Algebra", "Simplifying", 1)
def multiply_letters(r):
    x = r.choice("yatmp")
    a, b, z = r.randint(3, 9), r.randint(2, 7), r.choice("ckw")
    return [number(f"Simplify {x} × {x} × {x}", f"{x}³", form="simple", hint=f"Type {x}² as {x}^2."), number(f"Simplify {a} × {b}{z}", f"{a * b}{z}", form="simple")]


@ask("Algebra", "Solving equations", 1)
def one_step(r):
    a, x, b, y = r.randint(6, 19), r.randint(4, 15), r.randint(3, 9), r.randint(3, 12)
    return [number(f"Solve x + {a} = {a + x}", x, check=f"{a + x}-{a}"), number(f"Solve {b}y = {b * y}", y, check=f"{b * y}/{b}")]


@ask("Algebra", "Coordinates", 1)
def read_points(r):
    ax, ay, bx, by = r.randint(1, 5), r.choice([-4, -3, -2, 2, 3, 4]), -r.randint(1, 5), r.choice([-4, -3, 1, 3, 4])
    if ax == ay:
        ay = -ay
    pic = {"kind": "grid", "from": -6, "to": 6, "points": [["A", ax, ay], ["B", bx, by]], "words": f"A grid from −6 to 6. Point A is {abs(ax)} right and {abs(ay)} {'up' if ay > 0 else 'down'} from the middle. Point B is {abs(bx)} left and {abs(by)} {'up' if by > 0 else 'down'}."}
    return whole([number("Write down the coordinates of point A.", f"({ax}, {ay})", form="point", hint="Type them like (2, 5)."), number("Write down the coordinates of point B.", f"({bx}, {by})", form="point")],
                 "Points A and B are marked on the grid.", pic)


@ask("Algebra", "Sequences", 1)
def next_term(r):
    a, d = r.randint(2, 12), r.randint(3, 9)
    seq, far, who = [a + d * n for n in range(4)], a + d * r.randint(8, 12) + r.randint(1, d - 1), r.choice(PEOPLE)
    n = (far - a) // d
    return whole([number("Write down the next number in the sequence.", a + 4 * d, check=f"{seq[3]}+{d}"),
                  claim(f"{who} says, \"{far} is in this sequence.\" Is {who} correct?", False, [f"the sequence goes {a + d * n} then {a + d * (n + 1)} and misses {far}, or {far} − {a} doesn't divide by {d}"], f"No, because the sequence goes {a + d * n}, {a + d * (n + 1)}, so it misses {far}.", "it isn't in the first few numbers")],
                 "Here are the first four numbers in a sequence.\n\n" + "      ".join(map(str, seq)))


@ask("Algebra", "Solving equations", 2)
def two_step(r):
    a, x, b = r.randint(3, 8), r.randint(3, 12), r.randint(4, 17)
    up = r.random() < 0.5
    return [number(f"Solve {a}x {'+' if up else '−'} {b} = {minus(a * x + (b if up else -b))}", x, f"{a}x = {a * x}", check=f"({a * x + (b if up else -b)}{'-' if up else '+'}{b})/{a}")]


@ask("Algebra", "Substitution", 2)
def substitute(r):
    p, q, a, b = r.randint(3, 7), -r.randint(2, 5), r.randint(2, 6), r.randint(2, 5)
    if a * p + b * q == 0:
        a += 1
    return whole([number(f"Work out the value of {a}p + {b}q", a * p + b * q, f"{a} × {p} = {a * p}, or {b} × {minus(q)} = {minus(b * q)}", check=f"{a}*{p}+{b}*({q})"),
                  number("Work out the value of p²", p * p, check=f"{p}**2")], f"p = {p} and q = {minus(q)}")


@ask("Algebra", "Expanding and factorising", 2)
def expand_factorise(r):
    a, b = r.randint(3, 8), r.randint(2, 9)
    g, m, n = r.choice([(3, 2, 5), (4, 3, 5), (5, 2, 3), (6, 2, 5), (4, 2, 7), (7, 2, 3), (5, 3, 4)])
    return [number(f"Expand {a}(x + {b})", f"{a}x + {a * b}", form="simple"), number(f"Factorise {g * m}y − {g * n}", f"{g}({m}y − {n})", form="factorised")]


@ask("Algebra", "Function machines", 2)
def number_machine(r):
    a, b, x, y = r.randint(3, 7), r.randint(2, 9), r.randint(4, 9), r.randint(10, 15)
    return whole([number(f"Work out the output when the input is {x}.", a * x - b, check=f"{x}*{a}-{b}"), number(f"Work out the input when the output is {a * y - b}.", y, f"adds {b} to get {a * y}, or works backwards: + {b} then ÷ {a}", check=f"({a * y - b}+{b})/{a}")],
                 f"Here is a number machine.\n\nInput  →  × {a}  →  − {b}  →  Output")


@ask("Algebra", "Solving equations", 3)
def letters_both_sides(r):
    c, x, b = r.randint(2, 4), r.randint(3, 9), r.randint(2, 9)
    a = c + r.randint(2, 5)
    d = (a - c) * x + b
    return [number(f"Solve {a}x + {b} = {c}x + {d}", x, f"collects the letters on one side: {a - c}x", f"{a - c}x = {(a - c) * x}", check=f"({d}-{b})/({a}-{c})")]


@ask("Algebra", "Sequences", 3)
def nth_term(r):
    d, a = r.randint(3, 8), r.randint(4, 15)
    k, at, who = a - d, r.choice([20, 30, 40, 50]), r.choice(PEOPLE)
    rule = f"{d}n" + (term(k, "") if k else "")
    return whole([number("Find an expression, in terms of n, for the nth term.", rule, f"{d}n", form="simple"), number(f"Work out the {at}th term.", d * at + k, check=f"{a}+({at}-1)*{d}")],
                 "Here are the first four terms of a sequence.\n\n" + "      ".join(str(a + d * n) for n in range(4)))


@ask("Algebra", "Forming equations", 3)
def rectangle_equation(r):
    x, extra = r.randint(4, 12), r.randint(2, 8)
    return whole([number(f"The perimeter of the rectangle is {4 * x + 2 * extra} cm. Work out the value of x.", x, f"adds all four sides: 4x + {2 * extra}, or x + x + {extra} = {2 * x + extra}", f"4x = {4 * x}, or 2x = {2 * x}", check=f"({4 * x + 2 * extra}-2*{extra})/4")],
                 f"A rectangle is (x + {extra}) cm long and x cm wide.", {"kind": "rectangle", "labels": [f"x + {extra}", "x"]})


@ask("Algebra", "Inequalities", 3)
def inequality(r):
    a, x, b, low, high = r.randint(2, 6), r.randint(3, 9), r.randint(1, 9), -r.randint(1, 3), r.randint(1, 3)
    return [number(f"Solve {a}x + {b} > {a * x + b}", f"x > {x}", f"{a}x > {a * x}", form="inequality"),
            number(f"n is a whole number, and {minus(low)} < n ≤ {high}. Write down all the possible values of n.", ", ".join(str(n) for n in range(low + 1, high + 1)), form="list", hint="Put commas between them.")]


@ask("Algebra", "Formulas", 3)
def plumber(r):
    fixed, rate, h, k = r.choice([25, 30, 35, 40]), r.choice([18, 22, 24, 28]), r.randint(3, 4), r.randint(5, 8)
    job, who = r.choice([("plumber", "plumber"), ("gardener", "gardener"), ("electrician", "electrician")])
    return whole([number(f"Work out the cost of a {h}-hour job.", fixed + rate * h, f"{rate} × {h} = {rate * h}", unit="£", check=f"{fixed}+{rate}*{h}"), number(f"Another job costs £{fixed + rate * k}. How many hours did it take?", k, f"takes away {fixed} to get {rate * k}", unit="hours", check=f"({fixed + rate * k}-{fixed})/{rate}")],
                 f"A {job} uses this formula to work out what to charge.\n\nCost in pounds = {fixed} + {rate} × number of hours")


@ask("Algebra", "Expanding and factorising", 4)
def double_brackets(r):
    a, b = r.sample(range(2, 8), 2)
    c, d = r.sample(range(1, 7), 2)
    return [number(f"Expand and simplify (x + {a})(x + {b})", f"x² + {a + b}x + {a * b}", f"three of these four: x², {a}x, {b}x, {a * b}", form="simple", hint=POWERS),
            number(f"Factorise x² + {c + d}x + {c * d}", f"(x + {c})(x + {d})", f"two brackets starting with x, with numbers that add to {c + d} or multiply to {c * d}", form="factorised")]


@ask("Algebra", "Straight-line graphs", 4)
def line_on_grid(r):
    m, c = r.choice([(2, 1), (2, -1), (1, 2), (3, -2), (2, -3), (3, 1), (1, -3)])
    low, high = -5, 5
    xs = sorted([F(low - c, m), F(high - c, m)])
    a, b = max(F(low), xs[0]), min(F(high), xs[1])
    pic = {"kind": "grid", "from": low, "to": high, "line": [[float(a), float(m * a + c)], [float(b), float(m * b + c)]], "words": f"A grid from −5 to 5 with a straight line going up from left to right. It passes through (0, {minus(c)}) and (1, {minus(m + c)})."}
    return whole([number("Work out the gradient of the line.", m, "picks two points on the line and compares how far it goes up with how far it goes across", check=f"(({m + c})-({c}))/1"),
                  number("Write down the equation of the line.", f"y = {term(m, 'x', True)}{term(c, '')}", f"y = {term(m, 'x', True)} + something, or something with {term(c, '').strip()} on the end", form="line")], "The graph shows a straight line.", pic)


@ask("Algebra", "Forming equations", 4)
def ticket_prices(r):
    adult, child, n = r.randint(8, 14), r.randint(4, 7), r.choice([2, 3])
    a = n * adult + 3 * child
    b = n * adult + child
    place = r.choice(["zoo", "castle", "theme park", "museum"])
    return [number(f"At a {place}, {n} adult tickets and 3 child tickets cost £{a}. {n} adult tickets and 1 child ticket cost £{b}. Work out the cost of one adult ticket.", adult,
                   f"compares the two: 2 child tickets cost £{2 * child}", f"one child ticket costs £{child}", f"{n} adult tickets cost £{n * adult}", unit="£", check=f"({b}-({a}-{b})/2)/{n}")]


@ask("Algebra", "Forming equations", 5)
def triangle_angles(r):
    x, a, b = r.choice([(30, 10, 50), (25, 15, 40), (35, 5, 35), (32, 12, 40), (28, 22, 46), (33, 7, 41)])
    # angles x + b, 2x + a and the rest as a multiple of x
    third = 180 - (x + b) - (2 * x + a)
    k = F(third, x)
    if k.denominator != 1 or k < 1:         # keep it tidy: make the last one a plain number
        names, total, sum_ = [f"(x + {b})°", f"(2x + {a})°", f"{third}°"], 3 * x, a + b + third
        many = 3
    else:
        names, total, sum_ = [f"(x + {b})°", f"(2x + {a})°", term(int(k), "x", True) + "°"], (3 + int(k)) * x, a + b
        many = 3 + int(k)
    largest = max(x + b, 2 * x + a, third)
    return whole([number("Work out the size of the largest angle.", largest, "adds the three angles and makes them equal 180", f"{many}x + {sum_} = 180, or {many}x = {180 - sum_}", f"x = {x}", unit="°", check=f"max({x}+{b}, 2*{x}+{a}, 180-({x}+{b})-(2*{x}+{a}))")],
                 "The diagram shows a triangle.", {"kind": "triangle", "labels": names})


@ask("Algebra", "Quadratic equations", 5)
def solve_quadratic(r):
    a, b = r.sample(range(1, 8), 2)
    return [number(f"Solve x² + {a + b}x + {a * b} = 0", f"{-max(a, b)}, {-min(a, b)}", f"two brackets, with numbers that add to {a + b} or multiply to {a * b}", f"(x + {a})(x + {b}) = 0", form="list", hint="There are two answers. Put a comma between them.")]


@ask("Algebra", "Simultaneous equations", 5)
def simultaneous(r):
    x, y = r.randint(2, 6), r.choice([-3, -2, -1, 1, 2, 3])
    a, b, c = r.randint(2, 5), r.choice([2, 3]), r.randint(1, 2)
    d = a + c
    return [number(f"Solve these simultaneous equations.\n\n{d}x + {b}y = {minus(d * x + b * y)}\n{'' if c == 1 else c}x − {b}y = {minus(c * x - b * y)}", f"x = {x}, y = {y}", "adds the two equations to get rid of y", f"{d + c}x = {(d + c) * x}", "puts the first answer back in to find the other", form="xy", hint="Type them like x = 1, y = 2.")]


@ask("Algebra", "Sequences", 5)
def tile_patterns(r):
    first, extra = r.choice([(3, 2), (4, 3), (5, 3), (5, 4)])
    def cells(n):
        count = first + extra * (n - 1)
        if (first, extra) == (3, 2):
            return [(0, i) for i in range(n + 1)] + [(i, 0) for i in range(1, n + 1)]
        if (first, extra) == (4, 3):
            return [(i, 0) for i in range(2 * n + 1)] + [(n, i) for i in range(1, n + 1)]
        if (first, extra) == (5, 3):
            return [(i, 0) for i in range(n + 2)] + [(0, i) for i in range(1, n + 1)] + [(n + 1, i) for i in range(1, n + 1)]
        return [(n + i, n) for i in range(-n, n + 1)] + [(n, n + i) for i in range(-n, n + 1) if i]
    k = first - extra
    most = r.randint(14, 22)
    have = extra * most + k + r.randint(1, extra - 1)
    pic = {"kind": "tiles", "patterns": [cells(n) for n in (1, 2, 3)], "words": f"Three patterns made of squares. Pattern 1 has {first} squares, Pattern 2 has {first + extra} and Pattern 3 has {first + 2 * extra}."}
    who = r.choice(PEOPLE)
    return whole([number("Find an expression, in terms of n, for the number of squares in Pattern n.", f"{extra}n{term(k, '')}", f"{extra}n", form="simple"),
                  number(f"{who} has {have} squares. What is the number of the biggest pattern {who} can make?", most, f"{extra}n{term(k, '')} = {have}, or tries a pattern near it", f"takes away {k} and divides by {extra}, or finds a pattern on each side of {have}", check=f"floor(({have}-{k})/{extra})")],
                 "Here are some patterns made from squares.", pic)


# ================================================================ RATIO, PROPORTION AND PERCENTAGES

@ask("Ratio", "Ratio", 1)
def simplest_ratio(r):
    a, b = r.choice([(2, 3), (3, 5), (4, 5), (2, 5), (3, 4), (5, 7), (3, 7)])
    k = r.choice([4, 6, 8, 9])
    x, y = r.choice([("red", "blue"), ("green", "yellow"), ("black", "white")])
    return [number(f"A box has {a * k} {x} pens and {b * k} {y} pens. Write the ratio of {x} pens to {y} pens in its simplest form.", f"{a}:{b}", f"{a * k}:{b * k}, or any step towards simplifying it", check=f"{a * k}:{b * k}", hint="Type it like 2:5.")]


@ask("Ratio", "Percentages", 1, "no")
def easy_percent(r):
    a, b, p = r.choice([60, 80, 120, 140, 250, 320]), r.choice([40, 60, 80, 120, 200]), r.choice([25, 50, 75])
    return [number(f"Work out 10% of {a}", show(F(a, 10)), check=f"{a}*0.1"), number(f"Work out {p}% of {b}", show(F(b * p, 100)), check=f"{b}*{p}/100")]


@ask("Ratio", "Units", 1)
def units(r):
    km, g = F(r.choice([n for n in range(12, 88) if n % 10]), 10), r.choice([1250, 2400, 3600, 750, 4350])
    return [number(f"Change {show(km)} kilometres to metres.", int(km * 1000), unit="metres", check=f"{show(km)}*1000"), number(f"Change {big(g)} grams to kilograms.", show(F(g, 1000)), unit="kg", check=f"{g}/1000")]


@ask("Ratio", "Fractions and ratio", 1)
def shaded_fraction(r):
    total, off = r.choice([(12, 9), (20, 8), (15, 6), (24, 18), (16, 10), (18, 12)])
    f = F(off, total)
    noun = r.choice(["players in a team are left-handed", "shops in a street are open", "eggs in a tray are brown"])
    first, _, rest = noun.partition(" ")
    where, _, what = rest.partition(" are ")
    return [number(f"There are {total} {first} {where}. {off} of them are {what}. What fraction of the {first} are {what}? Give your answer in its simplest form.", plain(f), f"{off}/{total}", form="lowest", check=f"{off}/{total}", hint="Type a fraction like 3/4.")]


@ask("Ratio", "Percentages", 1, "yes")
def calculator_percent(r):
    p, n = r.choice([17, 23, 34, 42, 8, 64]), r.choice([250, 350, 450, 850, 1200])
    return [number(f"Work out {p}% of {big(n)}", show(F(p * n, 100)), f"{p} ÷ 100 × {n}, or finds 1% or 10% first", check=f"{n}*{p}/100")]


@ask("Ratio", "Ratio", 2)
def share_ratio(r):
    a, b = r.choice([(2, 3), (3, 5), (1, 4), (2, 7), (4, 5), (3, 4)])
    each, (x, y) = r.randint(6, 14), people(r, 2)
    return [number(f"{x} and {y} share £{(a + b) * each} in the ratio {a}:{b}. How much does {y} get?", b * each, f"{a} + {b} = {a + b} parts", f"one part is £{each}", unit="£", check=f"{(a + b) * each}*{b}/({a}+{b})")]


@ask("Ratio", "Proportion", 2)
def recipe(r):
    base, want = r.choice([(12, 30), (8, 20), (10, 25), (6, 15), (8, 28), (12, 42)])
    flour, butter, k = r.choice([240, 360, 480]), r.choice([120, 180, 240]), F(want, base)
    food = r.choice(["biscuits", "pancakes", "scones", "muffins"])
    who = r.choice(PEOPLE)
    return whole([number(f"{who} wants to make {want} {food}. How much flour is needed?", show(flour * k), f"{want} ÷ {base} = {show(k)}, or finds the flour for one", unit="g", check=f"{flour}/{base}*{want}"),
                  number(f"How many {food} can you make with {butter * 3} g of butter?", base * 3, check=f"{butter * 3}/{butter}*{base}")], "", table([f"Makes {base} {food}", "Amount"], ["Flour", f"{flour} g"], ["Butter", f"{butter} g"], ["Milk", f"{r.choice([150, 200, 300])} ml"]))


@ask("Ratio", "Best value", 2)
def best_value(r):
    n1, n2 = r.choice([(4, 6), (5, 8), (6, 10), (4, 10), (5, 12)])
    p1 = r.randint(24, 48)
    p2 = p1 + r.choice([-3, -2, 2, 3])
    who, thing = r.choice(PEOPLE), r.choice(["yoghurts", "juice cartons", "cereal bars", "bread rolls"])
    better = p2 < p1
    return [claim(f"A pack of {n1} {thing} costs £{show(F(n1 * p1, 100), 2)}. A pack of {n2} {thing} costs £{show(F(n2 * p2, 100), 2)}. {who} says, \"The pack of {n2} is better value.\" Is {who} correct? Show how you know.", better,
                  [f"the pack of {n1}: {p1}p each, or another fair way to compare it", f"the pack of {n2}: {p2}p each, or another fair way to compare it"],
                  f"{'Yes' if better else 'No'}. In the pack of {n1} they cost {p1}p each, and in the pack of {n2} they cost {p2}p each.", "just saying one is cheaper, with no numbers")]


@ask("Ratio", "Percentages", 2)
def sale_price(r):
    price, off = r.choice([40, 60, 80, 120, 160]), r.choice([15, 20, 30, 35])
    thing = r.choice(["coat", "pair of trainers", "bag", "lamp", "jacket"])
    return [number(f"A {thing} normally costs £{price}. In a sale there is {off}% off. Work out the sale price.", money(F(price * (100 - off), 100)), f"finds 10% = £{money(F(price, 10))}, or another useful part of {price}", f"{off}% = £{money(F(price * off, 100))}, or multiplies by {show(F(100 - off, 100))}", unit="£", check=f"{price}-{price}*{off}/100")]


@ask("Ratio", "Speed, distance and time", 2)
def speed(r):
    v, t = r.choice([48, 52, 56, 60, 64]), r.choice([F(3, 2), F(5, 2), F(2), F(7, 2)])
    hours = f"{int(t)} hours" if t.denominator == 1 else f"{int(t)} hour{'s' if t > 2 else ''} 30 minutes"
    return [number(f"A coach travels {show(v * t)} miles in {hours}. Work out its average speed.", v, f"divides the distance by the time: {show(v * t)} ÷ {show(t)}", unit="miles per hour", check=f"{show(v * t)}/{show(t)}")]


@ask("Ratio", "Ratio", 3)
def ratio_difference(r):
    a, b = r.choice([(3, 5), (2, 5), (4, 7), (3, 7), (5, 8), (2, 6 + 1)])
    k = r.randint(4, 12)
    x, y, where = r.choice([("cats", "dogs", "an animal shelter"), ("goalkeepers", "strikers", "a football camp"), ("teachers", "parents", "a meeting"), ("vans", "cars", "a car park")])
    return [number(f"The ratio of {x} to {y} at {where} is {a}:{b}. There are {(b - a) * k} more {y} than {x}. How many {x} and {y} are there altogether?", (a + b) * k, f"{b} − {a} = {b - a} parts is {(b - a) * k}", f"one part is {k}", check=f"{(b - a) * k}/({b}-{a})*({a}+{b})")]


@ask("Ratio", "Exchange rates", 3, "yes")
def exchange(r):
    rate, pounds = F(r.choice([112, 114, 116, 118, 121]), 100), r.choice([65, 85, 95, 110])
    euros = r.choice([n for n in range(60, 140) if (F(n) / rate) % 1 and abs(F(n) / rate - pounds) > 3])
    cost, who = F(euros) / rate, r.choice(PEOPLE)
    thing = r.choice(["watch", "tablet case", "suitcase", "pair of boots"])
    cheaper = "France" if cost < pounds else "England"
    return whole([number(f"Work out the cost of the {thing} in France, in pounds. Give your answer to the nearest penny.", show(cost, 2), f"divides by the rate: {euros} ÷ {show(rate)}", unit="£", check=f"{euros}/{show(rate)}"),
                  words("In which country is it cheaper, and by how much?", 1, [f"{cheaper}, by about £{show(abs(cost - pounds), 2)}, or the right country and difference for your own answer"], f"{cheaper}, by £{show(abs(F(show(cost, 2)) - pounds), 2)}.", "only naming the country")],
                 f"{who} sees the same {thing} for sale in two countries. It costs £{pounds} in England and €{euros} in France. The exchange rate is £1 = €{show(rate)}.")


@ask("Ratio", "Interest", 3)
def simple_interest(r):
    p, rate, n = r.choice([200, 300, 400, 600, 800]), r.choice([2, 3, 4, 5]), r.choice([3, 4, 5])
    return [number(f"{r.choice(PEOPLE)} puts £{p} into a savings account. It pays {rate}% simple interest each year. How much is in the account after {n} years?", money(F(p * (100 + rate * n), 100)), f"{rate}% of £{p} = £{money(F(p * rate, 100))}", f"{n} years of interest = £{money(F(p * rate * n, 100))}", unit="£", check=f"{p}+{p}*{rate}/100*{n}")]


@ask("Ratio", "Percentages", 3)
def percent_change(r):
    old, p = r.choice([(40, 15), (60, 25), (80, 35), (50, 18), (120, 45), (250, 12), (200, 23)])
    up = r.random() < 0.6
    new = F(old * (100 + (p if up else -p)), 100)
    what = r.choice(["members of a gym", "visitors to a website each day", "books in a library corner"])
    return [number(f"The number of {what} {'goes up' if up else 'goes down'} from {old} to {show(new)}. Work out the percentage {'increase' if up else 'decrease'}.", p, f"the change is {show(abs(new - old))}", f"divides the change by {old}, not by {show(new)}", unit="%", check=f"abs({show(new)}-{old})/{old}*100")]


@ask("Ratio", "Density", 3)
def density(r):
    d, v = r.choice([(8, 25), (9, 40), (3, 60), (7, 30), (F(5, 2), 80)])
    metal = r.choice(["metal", "stone", "glass"])
    return whole([number(f"A block of {metal} has a mass of {show(d * v)} g and a volume of {v} cm³. Work out its density.", show(d), f"divides the mass by the volume: {show(d * v)} ÷ {v}", unit="g/cm³", check=f"{show(d * v)}/{v}"),
                  number(f"Another block of the same {metal} has a volume of {v * 3} cm³. Work out its mass.", show(d * v * 3), unit="g", check=f"{show(d)}*{v * 3}")])


@ask("Ratio", "Percentages", 4, "yes")
def profit(r):
    n, cost, p = r.choice([20, 24, 40, 50]), F(r.choice([60, 75, 80, 120, 150]), 100), r.choice([20, 40, 60, 80])
    sell = cost * (100 + p) / 100
    who = r.choice(PEOPLE)
    return [number(f"{who} buys {n} candles for £{money(n * cost)} altogether, and sells every one for £{show(sell, 2)}. Work out the percentage profit.", p, f"gets £{money(n * sell)} from selling them, or finds that one costs £{show(cost, 2)}", f"the profit is £{money(n * (sell - cost))}, or {show((sell - cost) * 100)}p on each one", f"divides the profit by what {who} paid", unit="%", check=f"({n}*{show(sell)}-{show(n * cost)})/{show(n * cost)}*100")]


@ask("Ratio", "Percentages", 4)
def before_the_sale(r):
    off, old = r.choice([(20, 45), (20, 65), (25, 60), (10, 70), (30, 90), (40, 85), (15, 80)])
    thing = r.choice(["game", "jumper", "pair of headphones", "chair"])
    return [number(f"In a sale, prices are cut by {off}%. A {thing} costs £{money(F(old * (100 - off), 100))} in the sale. What was the price before the sale?", old, f"£{money(F(old * (100 - off), 100))} is {100 - off}% of the old price", f"divides by {show(F(100 - off, 100))}, or finds 1% or {math.gcd(100 - off, 100)}% first", unit="£", check=f"{show(F(old * (100 - off), 100))}/{show(F(100 - off, 100))}")]


@ask("Ratio", "Interest", 4, "yes")
def compound_interest(r):
    p, rate, n = r.choice([1500, 2000, 2500, 3000, 4000]), r.choice([2, 3, 4, F(5, 2)]), 3
    total = p * (1 + F(rate) / 100) ** n
    return [number(f"{r.choice(PEOPLE)} invests £{big(p)} for {n} years. It earns {show(rate)}% compound interest each year. Work out the total amount at the end of the {n} years. Give your answer to the nearest penny.", show(total, 2),
                   f"£{money(p * (1 + F(rate) / 100))} after one year, or multiplies by {show(1 + F(rate) / 100)}", f"does it for all {n} years: × {show(1 + F(rate) / 100)}³", unit="£", check=f"{p}*{show(1 + F(rate) / 100)}**{n}")]


@ask("Ratio", "Proportion", 4)
def workers(r):
    a, d, b = r.choice([(6, 10, 4), (8, 9, 6), (5, 12, 4), (6, 8, 4), (4, 15, 6), (3, 20, 5)])
    job = r.choice(["build a wall", "paint a school", "dig a garden"])
    return whole([number(f"How long would it take {b} workers?", a * d // b, f"{a} × {d} = {a * d} days for one worker", unit="days", check=f"{a}*{d}/{b}"),
                  words("Write down one thing you assumed to get your answer.", 1, ["all the workers work at the same speed, or they all work the same hours each day"], "All the workers work at the same speed.", "repeating that there are more or fewer workers")], f"It takes {a} workers {d} days to {job}.")


@ask("Ratio", "Speed, distance and time", 4)
def two_part_trip(r):
    v1, t1, v2, t2 = r.choice([(40, 2, 60, 3), (30, 1, 50, 3), (50, 2, 65, 1), (60, 3, 30, 1), (45, 2, 60, 1), (70, 2, 40, 1)])
    who = r.choice(PEOPLE)
    total, time = v1 * t1 + v2 * t2, t1 + t2
    return [number(f"{who} drives for {t1} hour{'s' if t1 > 1 else ''} at {v1} mph, then for {t2} hour{'s' if t2 > 1 else ''} at {v2} mph. Work out the average speed for the whole journey.", show(F(total, time)), f"{v1} × {t1} = {v1 * t1} miles, or {v2} × {t2} = {v2 * t2} miles", f"a total of {total} miles", f"divides by the total time, {time} hours", unit="mph", check=f"({v1}*{t1}+{v2}*{t2})/({t1}+{t2})")]


@ask("Ratio", "Ratio", 4)
def join_ratios(r):
    a, b, c, d = r.choice([(2, 3, 4, 5), (1, 2, 3, 4), (3, 4, 6, 5), (2, 5, 3, 4), (3, 2, 5, 4), (4, 3, 2, 5)])
    m = math.lcm(b, c)
    out = [a * m // b, m, d * m // c]
    g = math.gcd(*out)
    return [number(f"The ratio of red to blue counters in a bag is {a}:{b}. The ratio of blue to green counters is {c}:{d}. Work out the ratio of red to blue to green counters. Give your answer in its simplest form.", ":".join(str(n // g) for n in out), f"makes the blue parts the same, like {m}", f"{a * m // b}:{m}, or {m}:{d * m // c}", check=":".join(map(str, out)), hint="Type it like 2:5:7.")]


@ask("Ratio", "Percentages", 5)
def drinks_sold(r):
    tea, coffee, choc, part, p = r.choice([(3, 4, 1, 30, 25), (2, 5, 1, 40, 35), (3, 5, 2, 24, 15), (4, 5, 3, 20, 40), (1, 3, 2, 40, 45)])
    total = (tea + coffee + choc) * part
    q = F(coffee * part * p, 100)
    return [number(f"A café sells {total} hot drinks in a day. The ratio of tea to coffee to hot chocolate is {tea}:{coffee}:{choc}. {p}% of the coffees are decaf. How many coffees are not decaf?", show(coffee * part - q), f"{tea + coffee + choc} parts altogether", f"one part is {part}", f"{coffee * part} coffees", f"{show(q)} are decaf, or finds {100 - p}%", check=f"{total}*{coffee}/({tea}+{coffee}+{choc})*(100-{p})/100")]


@ask("Ratio", "Percentages", 5, "yes")
def car_value(r):
    p, rate, target = r.choice([(12000, 15, 8000), (9500, 12, 6000), (14000, 18, 8000), (11000, 10, 8000), (16000, 20, 8000)])
    v = [p]
    for _ in range(3):
        v.append(v[-1] * F(100 - rate, 100))
    who, true = r.choice(PEOPLE), v[3] < target
    return [claim(f"A car costs £{big(p)} new. Its value goes down by {rate}% each year. {who} says, \"After 3 years it will be worth less than £{big(target)}.\" Is {who} correct? Show how you know.", true,
                  [f"£{money(v[1])} after one year, or multiplies by {show(F(100 - rate, 100))}", f"takes {rate}% off the new amount each time, not off £{big(p)} every time", f"£{show(v[3], 2)} after 3 years"],
                  f"{'Yes' if true else 'No'}. £{big(p)} × {show(F(100 - rate, 100))}³ = £{show(v[3], 2)}, which is {'less' if true else 'more'} than £{big(target)}.", "an answer with no working")]


@ask("Ratio", "Speed, distance and time", 5)
def arrive_in_time(r):
    d1, v1, d2, v2, stop = r.choice([(90, 60, 40, 40, 20), (75, 50, 30, 60, 15), (120, 60, 20, 40, 25), (100, 50, 45, 60, 15), (105, 70, 25, 50, 30)])
    start, who = r.choice([8, 9, 10]) * 60 + r.choice([0, 15, 30]), r.choice(PEOPLE)
    one, two = d1 * 60 // v1, d2 * 60 // v2
    return [number(f"{who} sets off at {clock(start)} and drives {d1} miles at an average speed of {v1} mph. After a {stop}-minute stop, {who} drives another {d2} miles at an average speed of {v2} mph. At what time does the journey end?",
                   clock(start + one + stop + two), f"first part: {d1} ÷ {v1} = {show(F(d1, v1))} hours", f"second part: {d2} ÷ {v2} = {show(F(d2, v2)) if F(d2, v2).denominator in (1, 2, 4, 5) else plain(F(d2, v2))} hours",
                   f"changes hours to minutes: {one} minutes, or {two} minutes", f"adds everything up: {one + stop + two} minutes", form="time")]


# ================================================================ GEOMETRY AND MEASURES

@ask("Geometry", "Angles", 1)
def straight_line(r):
    a, b = r.randint(28, 75), r.randint(35, 70)
    if a == b:
        b += 1
    pic = {"kind": "on a line", "names": [f"{a}°", "x", f"{b}°"], "sizes": [a, 180 - a - b, b], "rough": True, "words": f"Three angles that make a straight line: {a} degrees, x and {b} degrees."}
    return whole([number("Work out the size of angle x.", 180 - a - b, f"takes {a} or {b} away from 180", unit="°", check=f"180-({a}+{b})")], "The three angles are on a straight line.", pic)


@ask("Geometry", "Shapes", 1)
def shape_facts(r):
    n, name = r.choice([(5, "pentagon"), (6, "hexagon"), (8, "octagon"), (10, "decagon")])
    m, other = r.choice([(4, "square"), (3, "equilateral triangle"), (6, "regular hexagon"), (5, "regular pentagon"), (8, "regular octagon")])
    solid, faces = r.choice([("cube", 6), ("cuboid", 6), ("triangular prism", 5), ("square-based pyramid", 5)])
    return [number(f"Write down the name of a shape with {n} sides.", name, form="words", accept=[name + "s", "a " + name, "an " + name]), number(f"How many lines of symmetry does {'an' if other[0] in 'aeiou' else 'a'} {other} have?", m), number(f"How many faces does a {solid} have?", faces)]


@ask("Geometry", "Area and perimeter", 1)
def rectangle_facts(r):
    a, b = r.randint(7, 14), r.randint(3, 6)
    return whole([number("Work out the perimeter of the rectangle.", 2 * (a + b), unit="cm", check=f"{a}+{b}+{a}+{b}"), number("Work out the area of the rectangle.", a * b, unit="cm²", check=f"{a}*{b}")], "", {"kind": "rectangle", "labels": [f"{a} cm", f"{b} cm"]})


@ask("Geometry", "Angles", 2)
def isosceles_angle(r):
    base = r.randint(38, 74)
    who = r.choice(PEOPLE)
    pic = {"kind": "isosceles", "names": ["x", f"{base}°", ""], "rough": True, "words": f"A triangle with two equal sides. The angle at the bottom left is {base} degrees. The angle at the top is x."}
    return whole([number("Work out the size of angle x.", 180 - 2 * base, f"the other bottom angle is {base}°, or {base} + {base} = {2 * base}", unit="°", check=f"180-{base}-{base}")], "The two marked sides are the same length.", pic)


@ask("Geometry", "Area and perimeter", 2)
def triangle_area(r):
    a, b, c = r.choice([(8, 6, 10), (12, 5, 13), (12, 9, 15), (16, 12, 20), (15, 8, 17), (24, 7, 25)])
    return whole([number("Work out the area of the triangle.", a * b // 2, f"{a} × {b} = {a * b}, or halves one of the sides first", unit="cm²", check=f"0.5*{a}*{b}"), number("Work out the perimeter of the triangle.", a + b + c, unit="cm", check=f"{a}+{b}+{c}")], "", {"kind": "right triangle", "labels": [f"{a} cm", f"{b} cm", f"{c} cm"]})


@ask("Geometry", "Volume", 2)
def cuboid_volume(r):
    a, b, c, small = r.choice([(12, 6, 8, 2), (10, 5, 15, 5), (9, 6, 12, 3), (16, 8, 12, 4), (20, 10, 5, 5)])
    pic = {"kind": "cuboid", "sides": [f"{a} cm", f"{b} cm", f"{c} cm"], "rough": True, "words": f"A cuboid {a} cm long, {b} cm deep and {c} cm high."}
    return whole([number("Work out the volume of the box.", a * b * c, f"{a} × {b} = {a * b}, or multiplies two of the sides", unit="cm³", check=f"{a}*{b}*{c}"),
                  number(f"How many cubes with sides of {small} cm fit exactly in the box?", a * b * c // small ** 3, f"the volume of one cube is {small ** 3} cm³, or {a} ÷ {small} = {a // small} fit along one side", check=f"({a}/{small})*({b}/{small})*({c}/{small})")], "The diagram shows a box.", pic)


@ask("Geometry", "Area and perimeter", 3)
def l_shape_area(r):
    w, h, t, s = r.randint(12, 16), r.randint(10, 14), r.randint(5, 7), r.randint(4, 6)
    pic = {"kind": "l-shape", "sides": [f"{w} cm", f"{h} cm", f"{t} cm", f"{s} cm"], "rough": True, "words": f"An L-shape. The bottom is {w} cm, the left side is {h} cm, the top is {t} cm and the right side is {s} cm. All the corners are right angles."}
    return whole([number("Work out the area of the shape.", t * h + (w - t) * s, f"splits it into two rectangles, or finds a missing side: {w - t} cm or {h - s} cm", f"one area right, like {t} × {h} = {t * h}, or {w} × {s} = {w * s}", unit="cm²", check=f"{w}*{h}-({w}-{t})*({h}-{s})")], "All the corners are right angles.", pic)


@ask("Geometry", "Circles", 3, "yes")
def circle_calculator(r):
    n = r.randint(4, 14)
    c, a = 2 * math.pi * n, math.pi * n * n
    return whole([number("Work out the circumference. Give your answer to 1 decimal place.", f"{c:.1f}", f"2 × π × {n}, or π × {2 * n}", unit="cm", check=f"2*pi*{n}", near=(c * 0.998, c * 1.002)),
                  number("Work out the area. Give your answer to 1 decimal place.", f"{a:.1f}", f"π × {n}²", unit="cm²", check=f"pi*{n}*{n}", near=(a * 0.998, a * 1.002))], f"A circle has a radius of {n} cm.", {"kind": "circle", "labels": [f"{n} cm"]})


@ask("Geometry", "Circles", 3, "no")
def circle_in_pi(r):
    n = r.randint(3, 11)
    return whole([number("Work out the area. Give your answer in terms of π.", f"{n * n}π", f"π × {n}²", form="simple", hint="Type π as pi."), number("Work out the circumference. Give your answer in terms of π.", f"{2 * n}π", f"2 × π × {n}", form="simple", hint="Type π as pi.")],
                 f"A circle has a radius of {n} cm.", {"kind": "circle", "labels": [f"{n} cm"]})


@ask("Geometry", "Angles", 3)
def parallel_lines(r):
    a = r.randint(112, 134)
    kind = r.choice(["alternate", "corresponding"])
    # the line leans right, so the angle to the left of it under a parallel line is the big one
    where = {"top right": "", "low left": "x"}
    if kind == "corresponding":
        where, value, spots = {"top left": f"{a}°", "low left": "x"}, a, "above each line, to the left"
        reason = ["corresponding angles are equal", "corresponding"]
    else:
        where, value, spots = {"top right": f"{180 - a}°", "low right under": "", "low left": "x"}, a, "x is above the lower line, to the left"
        reason = ["corresponding angles are equal, with angles on a straight line adding to 180°, or allied or co-interior angles add to 180°", "allied"]
    where = {k: v for k, v in where.items() if v}
    given = a if kind == "corresponding" else 180 - a
    pic = {"kind": "parallel", "where": where, "rough": True, "words": f"Two parallel lines with a straight line across them. Above the top line, one angle is {given} degrees, {'to the left' if kind == 'corresponding' else 'to the right'} of the line across. Above the bottom line, to the left of the line across, is angle x."}
    if kind == "corresponding":
        first = number("Write down the size of angle x.", value, unit="°", check=str(given))
    else:
        first = number("Work out the size of angle x.", value, unit="°", check=f"180-{given}")
    return whole([first, words("Give a reason for your answer.", 1, [reason[0]], reason[0][0].upper() + reason[0].split(", or")[0][1:] + ".", "just \"they are parallel\", or \"they look the same\"")], "The diagram shows two parallel lines and a straight line that crosses them.", pic)


@ask("Geometry", "Pythagoras", 4, "yes")
def pythagoras(r):
    a, b = r.sample(range(5, 15), 2)
    if math.isqrt(a * a + b * b) ** 2 == a * a + b * b:
        b += 1 if b + 1 != a else 2
    c = math.sqrt(a * a + b * b)
    return whole([number("Work out the length x. Give your answer to 1 decimal place.", f"{c:.1f}", f"{a}² + {b}², or {a * a} + {b * b}", f"√{a * a + b * b}", unit="cm", check=f"sqrt({a}**2+{b}**2)", near=(c - 0.051, c + 0.051))], "The diagram shows a right-angled triangle.", {"kind": "right triangle", "labels": [f"{a} cm", f"{b} cm", "x"]})


@ask("Geometry", "Pythagoras", 4, "no")
def pythagoras_exact(r):
    a, b, c = r.choice([(6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)])
    return whole([number("Work out the length x.", b, f"{c}² − {a}², or {c * c} − {a * a}", f"√{b * b}", unit="cm", check=f"sqrt({c}**2-{a}**2)")], "The diagram shows a right-angled triangle.", {"kind": "right triangle", "labels": ["x", f"{a} cm", f"{c} cm"]})


@ask("Geometry", "Area and perimeter", 4)
def paving(r):
    long, wide, pack, cost = r.choice([(6, 4, 5, 32), (8, 5, 6, 45), (7, 4, 3, 26), (9, 4, 8, 55), (5, 4, 3, 24), (8, 6, 5, 38)])
    n, who = math.ceil(F(long * wide, pack)), r.choice(PEOPLE)
    return whole([number(f"{who} wants to cover the whole patio with tiles. One box of tiles covers {pack} m² and costs £{cost}. {who} can only buy whole boxes. Work out the total cost.", n * cost, f"area: {long} × {wide} = {long * wide} m²", f"{long * wide} ÷ {pack} = {show(F(long * wide, pack))[:5]}", f"rounds up to {n} boxes", unit="£", check=f"ceil({long}*{wide}/{pack})*{cost}")],
                 "The diagram shows a patio in the shape of a rectangle.", {"kind": "rectangle", "labels": [f"{long} m", f"{wide} m"]})


@ask("Geometry", "Angles", 4)
def polygon_angle(r):
    n, name = r.choice([(5, "pentagon"), (6, "hexagon"), (8, "octagon"), (9, "nonagon"), (10, "decagon")])
    return [number(f"Work out the size of one interior (inside) angle of a regular {name}. A {name} has {n} sides.".replace("A octagon", "An octagon"), 180 - 360 // n, f"360 ÷ {n}, or ({n} − 2) × 180", f"{360 // n}, or {(n - 2) * 180}", unit="°", check=f"({n}-2)*180/{n}")]


@ask("Geometry", "Trigonometry", 5, "yes")
def trigonometry(r):
    length, angle = r.randint(4, 14), r.randint(28, 64)
    where = r.choice(["sin", "cos"])
    v = length * (math.sin if where == "sin" else math.cos)(math.radians(angle))
    if where == "sin":
        return [number(f"A ladder {length} metres long leans against a wall. It makes an angle of {angle}° with the ground. The ground is level and the wall goes straight up. How far up the wall does the ladder reach? Give your answer to 1 decimal place.", f"{v:.1f}", f"uses sin, or sin {angle}° = height ÷ {length}", f"{length} × sin {angle}°", unit="metres", check=f"{length}*sin({angle})", near=(v - 0.051, v + 0.051))]
    return [number(f"A straight ramp is {length} metres long. It makes an angle of {angle}° with the level ground. How far along the ground does the ramp stretch? Give your answer to 1 decimal place.", f"{v:.1f}", f"uses cos, or cos {angle}° = distance ÷ {length}", f"{length} × cos {angle}°", unit="metres", check=f"{length}*cos({angle})", near=(v - 0.051, v + 0.051))]


@ask("Geometry", "Circles", 5, "yes")
def shaded_area(r):
    n = r.randint(4, 12)
    v = 4 * n * n - math.pi * n * n
    pic = {"kind": "square and circle", "sides": [f"{2 * n} cm"], "rough": True, "words": f"A square with sides of {2 * n} cm. A circle inside it touches all four sides. The parts of the square outside the circle are shaded."}
    return whole([number("Work out the total shaded area. Give your answer to 1 decimal place.", f"{v:.1f}", f"the square: {2 * n} × {2 * n} = {4 * n * n}", f"the radius is {n} cm", f"the circle: π × {n}² = {math.pi * n * n:.1f}", unit="cm²", check=f"(2*{n})**2-pi*{n}**2", near=(v * 0.99, v * 1.01))], f"A circle fits exactly inside a square with sides of {2 * n} cm.", pic)


@ask("Geometry", "Volume", 5)
def prism_mass(r):
    top, bottom, high, long, d = r.choice([(6, 10, 5, 20, 3), (4, 8, 5, 30, 2), (5, 9, 4, 25, 8), (8, 12, 6, 10, 7), (3, 7, 6, 20, 5)])
    area = F((top + bottom) * high, 2)
    pic = {"kind": "trapezium", "sides": [f"{top} cm", f"{bottom} cm", f"{high} cm"], "rough": True, "words": f"A trapezium. The top is {top} cm, the bottom is {bottom} cm and the height is {high} cm."}
    return whole([number(f"Work out the mass of the bar in kilograms.", show(area * long * d / 1000), f"end area: ({top} + {bottom}) ÷ 2 × {high} = {show(area)} cm²", f"volume: {show(area)} × {long} = {show(area * long)} cm³", f"mass: {show(area * long)} × {d} = {show(area * long * d)} g", unit="kg", check=f"({top}+{bottom})/2*{high}*{long}*{d}/1000")],
                 f"A metal bar is a prism. This trapezium is the shape of its end. The bar is {long} cm long, and 1 cm³ of the metal has a mass of {d} g.", pic)


@ask("Geometry", "Pythagoras", 5, "no")
def isosceles_area(r):
    half, high, side = r.choice([(5, 12, 13), (6, 8, 10), (9, 12, 15), (8, 15, 17), (3, 4, 5)])
    return [number(f"A triangle has two sides of {side} cm. The third side, along the bottom, is {2 * half} cm. Work out the area of the triangle.", half * high, f"halves the bottom to make a right-angled triangle: {half} cm", f"{side}² − {half}² = {high * high}", f"the height is {high} cm", unit="cm²", check=f"{half}*sqrt({side}**2-{half}**2)")]


# ================================================================ STATISTICS AND PROBABILITY

@ask("Statistics", "Probability", 1)
def simple_probability(r):
    a, b, c = r.choice([(3, 4, 5), (2, 5, 4), (4, 7, 9), (5, 6, 2), (3, 7, 5)])
    x, y, z = r.sample(["red", "blue", "green", "yellow", "purple"], 3)
    who = r.choice(PEOPLE)
    n = a + b + c
    return whole([number(f"What is the probability that it is {y}?", f"{b}/{n}", check=f"{b}/{n}", hint="Type a fraction like 3/8."), number(f"What is the probability that it is not {x}?", f"{b + c}/{n}", check=f"1-{a}/{n}")],
                 f"A bag has {a} {x} counters, {b} {y} counters and {c} {z} counters. {who} takes one without looking.")


@ask("Statistics", "Averages", 1)
def mode_range(r):
    low = r.randint(2, 9)
    nums = [low, low + 2, low + 2, low + 3, low + r.randint(5, 6), low + r.randint(7, 12), low + 2]
    mid, high = sorted(nums)[3], max(nums)
    shown = nums[:]
    r.shuffle(shown)
    return whole([number("Write down the mode.", low + 2), number("Work out the range.", high - low, check=f"{high}-{low}"), number("Work out the median.", mid)], "Here are the scores of seven players in a game.\n\n" + "      ".join(map(str, shown)))


@ask("Statistics", "Charts", 1)
def bar_chart(r):
    vals = r.sample(range(4, 20), 5)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    a, b = r.sample(range(5), 2)
    if vals[a] < vals[b]:
        a, b = b, a
    full = {"Mon": "Monday", "Tue": "Tuesday", "Wed": "Wednesday", "Thu": "Thursday", "Fri": "Friday"}
    vals = [v + v % 2 for v in vals]
    if vals[a] == vals[b]:
        vals[a] += 2
    title = r.choice(["Bikes hired each day", "Parcels delivered each day", "Tickets sold each day"])
    noun = title.split()[0].lower() + " " + title.split()[1]
    return whole([number(f"How many {noun} on {full[days[b]]}?".replace("hired on", "were hired on").replace("delivered on", "were delivered on").replace("sold on", "were sold on"), vals[b]),
                  number(f"How many more were there on {full[days[a]]} than on {full[days[b]]}?", vals[a] - vals[b], check=f"{vals[a]}-{vals[b]}")], "The bar chart shows one week.", chart("bar", title, list(zip(days, vals))))


@ask("Statistics", "Averages", 2)
def mean_of(r):
    while True:
        nums = [r.randint(4, 19) for _ in range(5)]
        if sum(nums) % 5 == 0 and len(set(nums)) >= 4:
            break
    who = r.choice(PEOPLE)
    return [number(f"{who} counted the birds in the garden on five days: {', '.join(map(str, nums))}. Work out the mean number of birds each day.", sum(nums) // 5, f"adds them up: {sum(nums)}", check=f"({'+'.join(map(str, nums))})/5")]


@ask("Statistics", "Tables", 2)
def two_way(r):
    a, b, c, d = r.randint(8, 18), r.randint(6, 16), r.randint(7, 17), r.randint(5, 15)
    x, y = r.choice([("Swimming", "Climbing"), ("Drama", "Football"), ("Chess", "Art")])
    t = a + b + c + d
    return whole([number(f"How many Year 11 students chose {y.lower() if y != 'Art' else 'art'}?", d, f"{c + d} Year 11 students altogether, or {b + d} chose it altogether", check=f"{t}-{a + b}-{c}"),
                  number(f"One of the {t} students is picked at random. What is the probability that they are in Year 10 and chose {x.lower()}?", f"{a}/{t}", check=f"{a}/{t}", hint="Type a fraction like 3/8.")],
                 "The table shows which club some students chose. Two numbers are missing.", table(["", x, y, "Total"], ["Year 10", a, b, a + b], ["Year 11", c, "?", "?"], ["Total", a + c, b + d, t]))


@ask("Statistics", "Charts", 2)
def pie_angle(r):
    total, k = r.choice([(60, 6), (72, 5), (90, 4), (120, 3), (40, 9), (36, 10)])
    n = r.choice([v for v in range(5, total // 2) if v % 5 == 0 or v % 6 == 0])
    thing = r.choice(["tea", "pizza", "rugby", "comedy films"])
    other = r.choice([v for v in range(30, 150, 10) if F(v, k).denominator == 1 and F(v, k) != n] or [360 // 2])
    return whole([number(f"{n} of them chose {thing}. Work out the angle for {thing} on the pie chart.", n * k, f"360 ÷ {total} = {k}° for each person, or {n}/{total} of 360", unit="°", check=f"360*{n}/{total}"),
                  number(f"Another part of the chart has an angle of {other}°. How many people is that?", other // k, check=f"{other}/360*{total}")], f"{total} people are asked to pick their favourite. The answers go on a pie chart.")


@ask("Statistics", "Probability", 3)
def spinner(r):
    p = r.choice([(35, 20, 15), (25, 30, 10), (40, 15, 25), (15, 45, 10), (30, 25, 5)])
    last, spins = 100 - sum(p), r.choice([200, 300, 400])
    names = r.sample(["Red", "Blue", "Green", "Yellow", "Pink", "White"], 4)
    f = lambda n: show(F(n, 100))
    return whole([number(f"Work out the probability that it lands on {names[3].lower()}.", f(last), f"adds the others: {f(sum(p))}, or takes them away from 1", check=f"1-{f(p[0])}-{f(p[1])}-{f(p[2])}"),
                  number(f"The spinner is spun {spins} times. How many times would you expect it to land on {names[0].lower()}?", spins * p[0] // 100, f"{spins} × {f(p[0])}", check=f"{spins}*{p[0]}/100")],
                 "The table shows the probability of a spinner landing on each colour.", table(["Colour", *names], ["Probability", *(f(n) for n in p), "?"]))


@ask("Statistics", "Averages", 3)
def mean_from_table(r):
    while True:
        f = [r.randint(2, 9) for _ in range(5)]
        n, total = sum(f), sum(i * k for i, k in enumerate(f))
        if n in (20, 25, 30, 40, 16, 10) and F(total, n).denominator in (1, 2, 4, 5, 10, 20, 25):
            break
    what = r.choice(["Pets", "Goals", "Texts sent", "Books read"])
    return whole([number(f"Work out the mean.", show(F(total, n)), f"multiplies each number by how often it comes up, like {4} × {f[4]} = {4 * f[4]}", f"a total of {total}, divided by {n}", check="(" + "+".join(f"{i}*{k}" for i, k in enumerate(f)) + f")/{n}")],
                 f"{n} people were asked a question. The table shows their answers.", table([what, "Number of people"], *[[i, k] for i, k in enumerate(f)]))


@ask("Statistics", "Probability", 3)
def venn_diagram(r):
    a, both, b, none = r.randint(8, 19), r.randint(4, 11), r.randint(6, 17), r.randint(3, 9)
    t = a + both + b + none
    x, y = r.choice([("Tea", "Coffee"), ("Cats", "Dogs"), ("Rock", "Pop"), ("Maths", "Science")])
    verb = f"like {x.lower() if x != 'Maths' else 'maths'}"
    pic = {"kind": "venn", "names": [x, y], "amounts": [a, both, b, none], "words": f"A Venn diagram. {x} only: {a}. Both: {both}. {y} only: {b}. Neither: {none}."}
    return whole([number(f"How many people {verb} altogether?", a + both, check=f"{a}+{both}"), number(f"One of these people is picked at random. What is the probability that they like only one of the two?", f"{a + b}/{t}", f"{a} + {b} = {a + b}, or a total of {t} people", check=f"({a}+{b})/{t}", hint="Type a fraction like 3/8.")],
                 "The Venn diagram shows what some people like.", pic)


@ask("Statistics", "Charts", 3)
def scatter_graph(r):
    up = r.random() < 0.5
    dots = []
    for i, x in enumerate([2, 4, 5, 7, 9, 11, 13, 14, 16, 18]):
        base = 10 + 2.4 * x if up else 56 - 2.4 * x
        dots.append((x, round(base + r.uniform(-3, 3))))
    odd = (17, 14) if up else (3, 12)
    names = r.choice([("Hours of sunshine", "Ice creams sold")] if up else [("Age of car (years)", "Value (£100s)")])
    pic = {"kind": "scatter", "dots": dots + [odd], "across": [names[0], 20, 4], "up": [names[1], 60, 10], "words": f"A scatter graph of {names[0].lower()} (across) and {names[1].lower()} (up). The points go {'up' if up else 'down'} from left to right: " + ", ".join(f"({x}, {y})" for x, y in dots) + f". One more point is at ({odd[0]}, {odd[1]})."}
    kind = "positive" if up else "negative"
    return whole([words("What type of correlation does the graph show?", 1, [kind], f"{kind.capitalize()} correlation."),
                  words("One point doesn't fit the pattern. Write down its coordinates, and say how you know it doesn't fit.", 2, [f"({odd[0]}, {odd[1]}), or close to it", "it's far away from the other points, or it isn't near the line they make", "it's much lower than the points beside it, or it breaks the up or down pattern"], f"({odd[0]}, {odd[1]}), because it's a long way from the line the other points make.")], "Each cross on the scatter graph is one record.", pic)


@ask("Statistics", "Probability", 4)
def probability_tree(r):
    a, b = r.choice([(3, 10), (2, 5), (1, 5), (7, 10), (3, 5)]), r.choice([(1, 2), (1, 4), (3, 4), (4, 5)])
    p, q = F(*a), F(*b)
    who = r.choice(PEOPLE)
    f = lambda v: show(v)
    pic = {"kind": "tree", "names": ["Win", "Lose"], "goes": ["Game 1", "Game 2"], "chance": [f(p), "?", f(q), f(1 - q), f(q), f(1 - q)],
           "words": f"A probability tree. Game 1: win {f(p)}, lose is missing. Game 2: win {f(q)}, lose {f(1 - q)}, whatever happens in Game 1."}
    return whole([number("Work out the missing probability on the diagram.", f(1 - p), check=f"1-{f(p)}"), number(f"Work out the probability that {who} loses both games.", f((1 - p) * (1 - q)), f"{f(1 - p)} × {f(1 - q)}", check=f"(1-{f(p)})*(1-{f(q)})")], f"{who} plays two games. The tree diagram shows the probability of winning or losing each one.", pic)


@ask("Statistics", "Averages", 4)
def missing_score(r):
    n, m1 = r.choice([4, 5, 6]), r.randint(11, 18)
    m2 = m1 + r.choice([1, 2])
    who = r.choice(PEOPLE)
    new = (n + 1) * m2 - n * m1
    return [number(f"{who} has a mean score of {m1} from {n} games. After one more game, the mean score is {m2}. What did {who} score in the last game?", new, f"{n} × {m1} = {n * m1}", f"{n + 1} × {m2} = {(n + 1) * m2}", check=f"{n + 1}*{m2}-{n}*{m1}")]


@ask("Statistics", "Averages", 4, "yes")
def grouped_mean(r):
    while True:
        f = [r.randint(2, 9) for _ in range(4)]
        n, total = sum(f), sum(k * m for k, m in zip(f, (5, 15, 25, 35)))
        if n in (20, 25, 10):
            break
    return whole([number("Work out an estimate for the mean time.", show(F(total, n)), "uses the middle of each group: 5, 15, 25 and 35", f"multiplies and adds: {total}, then divides by {n}", unit="minutes", check=f"({f[0]}*5+{f[1]}*15+{f[2]}*25+{f[3]}*35)/{n}"),
                  words("Why is it only an estimate?", 1, ["you don't know the exact times, or the middle values are only a guess at the real times"], "Because the table doesn't give the exact times.", "it was rounded")],
                 f"The table shows how long {n} people waited for a bus.", table(["Time, t (minutes)", "Number of people"], *[[f"{a} < t ≤ {a + 10}", k] for a, k in zip((0, 10, 20, 30), f)]))


@ask("Statistics", "Probability", 5)
def school_fair(r):
    people_, cost, p, prize = r.choice([(240, 50, 8, 2), (180, 50, 6, 2), (300, 100, 5, 3), (200, 50, 10, 3), (400, 50, 8, 2)])
    take, give = F(people_ * cost, 100), F(people_, p) * prize
    who = r.choice(PEOPLE)
    return [number(f"{who} runs a game at a school fair. It costs {'50p' if cost == 50 else '£1'} to play once. The probability of winning is {frac(1, p)}. Each winner gets £{prize}. {people_} people play once each. How much profit should {who} expect to make?", money(take - give), f"money in: £{money(take)}", f"expected winners: {people_} ÷ {p} = {people_ // p}", f"prizes: £{money(give)}", unit="£", check=f"{people_}*{show(F(cost, 100))}-{people_}/{p}*{prize}")]


@ask("Statistics", "Averages", 5)
def two_groups(r):
    a, ma, b, mb = r.choice([(12, 64, 18, 54), (10, 71, 15, 61), (20, 58, 30, 68), (16, 45, 24, 55), (8, 62, 12, 72)])
    who = r.choice(PEOPLE)
    return [number(f"In a class, {a} girls have a mean score of {ma} in a test. {b} boys have a mean score of {mb}. Work out the mean score for the whole class.", show(F(a * ma + b * mb, a + b)), f"{a} × {ma} = {big(a * ma)}, or {b} × {mb} = {big(b * mb)}", f"a total of {big(a * ma + b * mb)}", f"divides by {a + b}, not by 2", check=f"({a}*{ma}+{b}*{mb})/({a}+{b})")]


@ask("Statistics", "Averages", 5)
def compare_groups(r):
    m1, r1, m2, r2 = r.choice([(24, 9, 31, 15), (42, 21, 36, 8), (18, 12, 15, 5), (55, 14, 61, 27)])
    x, y = r.choice([("Bus A", "Bus B"), ("Shop A", "Shop B"), ("Team A", "Team B")])
    more, less = (x, y) if m1 > m2 else (y, x)
    steady = x if r1 < r2 else y
    what = {"Bus A": "minutes late", "Shop A": "customers each hour", "Team A": "points in each game"}[x]
    return whole([words(f"Compare {x} and {y}. Write down two comparisons.", 4, [f"compares the medians: {m1} and {m2}, with a word like higher or lower", f"says what that means: {more} usually had more {what}, or {less} usually had fewer", f"compares the ranges: {r1} and {r2}, with a word like bigger or smaller", f"says what that means: {steady} was more consistent, or the other one was more spread out"],
                        f"{more} has the higher median ({max(m1, m2)} against {min(m1, m2)}), so it usually had more {what}. {steady} has the smaller range ({min(r1, r2)} against {max(r1, r2)}), so it was more consistent.", "numbers copied from the table with nothing compared")],
                 f"The table is about {what}.", table(["", "Median", "Range"], [x, m1, r1], [y, m2, r2]))
