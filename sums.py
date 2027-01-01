"""Numbers in exam papers: working out the right answer, and reading what a student typed.

AI can get sums wrong. So when Ellie writes a question with a number answer, she also has to send the
sum that gives it, like 45 / 5 * 3. We work that out here, and if it doesn't match her answer the
question is thrown away. A student's answer is checked here too, not by the AI.
"""
import ast
import math
import operator
import re
from fractions import Fraction

BIGGEST = 10 ** 15
DO = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def square_root(x):
    top, bottom = math.isqrt(max(0, x.numerator)), math.isqrt(x.denominator)
    if x >= 0 and top * top == x.numerator and bottom * bottom == x.denominator:
        return Fraction(top, bottom)            # an exact root stays exact
    return Fraction(math.sqrt(x))


def in_degrees(ratio):
    return lambda x: Fraction(round(ratio(math.radians(float(x))), 12))


CALLS = {"sqrt": square_root, "sin": in_degrees(math.sin), "cos": in_degrees(math.cos), "tan": in_degrees(math.tan), "ceil": lambda x: Fraction(math.ceil(x)), "floor": lambda x: Fraction(math.floor(x)),
         "abs": abs, "min": min, "max": max}


def work_out(sum_text):
    """Work out a sum written as text. None if it isn't a plain sum. Nothing else can run here:
    only numbers, + - * / **, brackets, pi and the few functions in CALLS are understood."""
    text = str(sum_text).strip().strip("`").split("=")[0]
    for old, new in (("×", "*"), ("÷", "/"), ("−", "-"), ("–", "-"), ("^", "**"), ("²", "**2"), ("³", "**3"), ("π", "pi"), ("£", ""), ("√", "sqrt")):
        text = text.replace(old, new)
    text = re.sub(r"(?<=\d),(?=\d{3}\b)(?![^(]*\))", "", text)      # 1,200 but not min(1,200)
    text = re.sub(r"(\d(?:\.\d+)?)\s*%", r"(\1/100)", text)
    if not text.strip() or len(text) > 200:
        return None
    try:
        value = walk(ast.parse(text.strip(), mode="eval").body)
        return value if abs(value) <= BIGGEST else None
    except (SyntaxError, ValueError, TypeError, ZeroDivisionError, OverflowError, RecursionError, MemoryError):
        return None


def steps_in(sum_text):
    """How many things you have to do to work out a sum: 45/5*3 is 2. Long multiplication or division by
    a bigger number counts as 2, because it's more work."""
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", str(sum_text)).replace("**", "^")
    done = len(re.findall(r"(?<=[\d)%.\s])\s*[-+*/^×÷−](?=\s*[-(\d.a-z])", text)) + len(re.findall(r"sqrt|ceil|floor|sin|cos|tan", text))
    numbers = [n.strip("0").replace(".", "") for n in re.findall(r"\d+(?:\.\d+)?", text)]
    return 2 if done == 1 and len(numbers) == 2 and all(len(n) >= 2 for n in numbers) and re.search(r"[*/×÷]", text) else done


def numbers_in(sum_text):
    return sorted(float(n) for n in re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3}\b)", "", str(sum_text))))


def walk(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        value = Fraction(str(node.value))
    elif isinstance(node, ast.Name) and node.id == "pi":
        value = Fraction(math.pi)
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        value = walk(node.operand) * (-1 if isinstance(node.op, ast.USub) else 1)
    elif isinstance(node, ast.BinOp) and type(node.op) in DO:
        value = Fraction(DO[type(node.op)](walk(node.left), walk(node.right)))
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        base, power = walk(node.left), walk(node.right)
        if abs(power) > 12 or abs(base) > 10 ** 6:
            raise ValueError("too big")
        value = Fraction(base ** power)
    elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in CALLS
          and node.args and not node.keywords and (len(node.args) == 1 or node.func.id in ("min", "max"))):
        args = [walk(a) for a in node.args]
        value = Fraction(CALLS[node.func.id](*args) if len(args) > 1 or node.func.id not in ("min", "max") else args[0])
    else:
        raise ValueError("not a plain sum")
    if abs(value) > 10 ** 30:
        raise ValueError("too big")
    return value


NUMBER = r"-?(?:\d+(?:\.\d+)?|\.\d+)"
SHOWN = re.compile(rf"^({NUMBER})$")
FRACTION = re.compile(r"^(-?\d+)\s*/\s*(\d+)$")
MIXED = re.compile(r"^(-?)(\d+)\s+(?:and\s+)?(\d+)\s*/\s*(\d+)$")
REMAINDER = re.compile(r"^(\d+)\s*(?:r|rem|remainder)\.?\s*(\d+)$")
RATIO = re.compile(rf"^{NUMBER}(?:\s*:\s*{NUMBER})+$")
STANDARD = re.compile(rf"^({NUMBER})\s*[x*×]\s*10\s*(?:\^|\*\*)?\s*(-?\d+)$")
BIG_WORDS = {"thousand": 1000, "million": 10 ** 6, "billion": 10 ** 9}
RAISED = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")

# What each unit is worth, so 500 g is right for 0.5 kg
UNITS = {}
for kind, sizes in (("money", {"p": "1/100", "pence": "1/100", "penny": "1/100", "£": 1, "pounds": 1, "pound": 1}),
                    ("length", {"mm": "1/1000", "cm": "1/100", "m": 1, "metres": 1, "metre": 1, "km": 1000}),
                    ("mass", {"mg": "1/1000", "g": 1, "grams": 1, "kg": 1000}),
                    ("volume", {"ml": "1/1000", "l": 1, "litres": 1, "litre": 1}),
                    ("time", {"seconds": 1, "s": 1, "secs": 1, "minutes": 60, "minute": 60, "mins": 60, "min": 60, "hours": 3600, "hour": 3600, "hrs": 3600})):
    for name, size in sizes.items():
        UNITS[name] = (kind, Fraction(size))


def split_unit(text):
    """'36 cm²' -> ('36', 'cm2'). '£2.25' -> ('2.25', '£')."""
    said = str(text).lower().replace("−", "-").replace("–", "-").replace("⁄", "/").strip().rstrip(".")
    said = re.sub(r"^[a-z]\s*=\s*|^=\s*", "", said)               # x = 7
    for old, new in (("¼", " 1/4"), ("½", " 1/2"), ("¾", " 3/4"), ("⅓", " 1/3"), ("⅔", " 2/3")):
        said = said.replace(old, new).strip()
    said = re.sub(r"(10)([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", lambda found: found.group(1) + "^" + found.group(2).translate(RAISED), said)
    unit = ""
    if re.match(r"-?[£$€]", said):
        unit, said = re.search(r"[£$€]", said).group(), re.sub(r"[£$€]\s*", "", said, count=1)
    if not REMAINDER.match(said) and not STANDARD.match(said):
        found = re.search(r"(?<=[\d\s])([a-z°%][a-z°%²³/ ]*(?:(?<=[a-z])[23])?)$", said)
        if found:
            said = said[:found.start()].strip()
            unit = unit or found.group(1).replace("²", "2").replace("³", "3").strip()
    return re.sub(r"(?<=\d)[, ](?=\d{3}(?!\d))", "", said).strip(), unit


def read(text):
    """The number in an answer: a Fraction, or ("r", 5, 2) for 5 remainder 2, or (":", 2, 3) for a ratio.
    None if it isn't one clear number. Pound signs, commas and units around it are fine."""
    said, unit = split_unit(text)
    times = 1
    first = unit.split()[0] if unit.split() else ""
    if first in BIG_WORDS:
        times = BIG_WORDS[first]
    found = REMAINDER.match(said)
    if found:
        return "r", int(found.group(1)), int(found.group(2))
    if RATIO.match(said):
        return (":", *(Fraction(n.strip()) for n in said.split(":")))
    found = STANDARD.match(said)
    if found:
        return Fraction(found.group(1)) * Fraction(10) ** int(found.group(2)) if abs(int(found.group(2))) < 40 else None
    found = MIXED.match(said)
    if found and int(found.group(4)):
        value = int(found.group(2)) + Fraction(int(found.group(3)), int(found.group(4)))
        return -value if found.group(1) else value
    found = FRACTION.match(said)
    if found and int(found.group(2)):
        return Fraction(int(found.group(1)), int(found.group(2)))
    found = SHOWN.match(said)
    return Fraction(found.group(1)) * times if found else None


COUNT = {"one": 1, "two": 2, "three": 3, "1": 1, "2": 2, "3": 3, "4": 4}
NEAREST = {"whole number": 1, "integer": 1, "pound": 1, "ten": 10, "hundred": 100, "thousand": 1000, "million": 10 ** 6, "penny": Fraction(1, 100),
           "pence": Fraction(1, 100), "tenth": Fraction(1, 10), "hundredth": Fraction(1, 100), "degree": 1, "minute": 1, "metre": 1, "cm": 1, "mile": 1}


def rounded(value, question):
    """The answer rounded the way the question asks for. None if it doesn't ask."""
    text = question.lower()
    found = re.search(r"\b(one|two|three|[1-4])\s*(?:decimal place|d\.?p)", text)
    if found:
        return to_nearest(value, Fraction(1, 10 ** COUNT[found.group(1)]))
    found = re.search(r"\b(one|two|three|[1-4])\s*(?:significant fig|s\.?f\b)", text)
    if found and value:
        size = math.floor(math.log10(abs(float(value)))) + 1 - COUNT[found.group(1)]
        return to_nearest(value, Fraction(10) ** size)
    found = re.search(r"\bnearest\s+(\d[\d,]*|whole number|integer|pound|tenth|ten|hundredth|hundred|thousand|million|penny|pence|degree|minute|metre|cm|mile)\b", text)
    if found:
        name = found.group(1).replace(",", "")
        size = Fraction(name) if name.isdigit() else Fraction(NEAREST[name])
        return to_nearest(value, size) if size else None
    return None


def to_nearest(value, size):
    return (1 if value >= 0 else -1) * math.floor(abs(value) / size + Fraction(1, 2)) * size


def close(a, b):
    return abs(a - b) <= abs(b) * Fraction(1, 10 ** 9)


def comes_out_as(check):
    """What a sum comes to. It can be done in stages, like 96/8 = 12; 12/3 = 4, if every stage is right."""
    text = str(check)
    if "=" not in text:
        return work_out(text)
    value = None
    for stage in re.split(r"\s*(?:;|→|\bthen\b|,\s+(?=[(£\d]))\s*", text):
        sides = [work_out(side) for side in stage.split("=") if side.strip()]
        if not sides or None in sides or any(not close(side, sides[0]) for side in sides):
            return None
        value = sides[-1]
    return value


def answer_is_right(answer, check, question, unit=""):
    """True if Ellie's own answer is what the sum comes to (rounded, if the question asks for that)."""
    said = read(answer)
    if said is None:
        return False
    if isinstance(said, tuple):
        if said[0] == ":":
            sides = [work_out(side) for side in str(check).split(":")]
            return (len(sides) == len(said) - 1 and all(sides) and all(said[1:])
                    and len({side / n for side, n in zip(sides, said[1:])}) == 1)
        parts = re.fullmatch(r"\s*(\d+)\s*[/÷]\s*(\d+)\s*", str(check))
        return bool(parts and int(parts.group(2))) and said[1:] == divmod(int(parts.group(1)), int(parts.group(2)))
    comes_to = comes_out_as(check)
    if comes_to is None:
        return False
    if unit == "%" and close(said, comes_to * 100):
        return True
    wanted = rounded(comes_to, question)
    return close(said, comes_to) if wanted is None else close(said, wanted)


def same_number(typed, answer, unit=""):
    """Is the student's answer right? True, False, or None if a person (or the AI) needs to look:
    we can't tell what number they mean, or it's in a unit we don't know."""
    mine, right = read(typed), read(answer)
    if mine is None or right is None:
        return None
    if isinstance(mine, tuple) or isinstance(right, tuple):
        if mine == right:
            return True
        return None if type(mine) is not type(right) or mine[0] == ":" else False
    if STANDARD.match(split_unit(answer)[0]) and not STANDARD.match(split_unit(typed)[0]) and mine == right:
        return None                                         # the question may want standard form
    theirs, ours = split_unit(typed)[1], split_unit("1 " + unit)[1] if unit not in ("£", "$", "€") else unit
    if theirs in UNITS and ours in UNITS and UNITS[theirs][0] == UNITS[ours][0]:
        return mine * UNITS[theirs][1] == right * UNITS[ours][1]
    if mine == right:
        return True
    return None if theirs and theirs.rstrip("s") != ours.rstrip("s") and theirs.split()[0] not in BIG_WORDS else False


def last_number(working):
    """The answer a student ends their working with: what comes after the last = sign, or the last line."""
    lines = [line for line in str(working).strip().splitlines() if line.strip()]
    return lines[-1].rsplit("=", 1)[-1].strip() if lines else ""
