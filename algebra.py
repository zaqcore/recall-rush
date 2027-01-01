"""Answers that aren't one plain number: algebra like 3x + 12, lists of factors, coordinates and times.

sums.py checks numbers. This checks everything else a maths paper needs, so the AI never has to decide
if 12 + 3x is the same as 3x + 12. Two pieces of algebra are the same if they come to the same number
whatever the letters stand for, so we try a few values. The shape matters too: an answer to "Expand"
can't still have brackets in it, and an answer to "Factorise" must have them.
"""
import math
import re
from fractions import Fraction

import sums

SMALL = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
VALUES = ({}, {})       # filled in below: what each letter stands for, on each try
for n, letter in enumerate("abcdefghijklmnopqrstuvwxyzπ"):
    VALUES[0][letter], VALUES[1][letter] = Fraction(2 * n + 3, 7), Fraction(5 * n + 2, 3)


def clean(text):
    """Every way of typing the same thing, made the same: x^2, x², x**2; × or *; π or pi."""
    said = str(text).lower().replace("−", "-").replace("–", "-").replace("×", "*").replace("÷", "/").replace("⁄", "/").replace("·", "*")
    said = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", lambda found: "^" + found.group(1).translate(SMALL), said).replace("**", "^")
    said = re.sub(r"\bpi\b|(?<=\d)pi\b", "π", said)
    return re.sub(r"\s+", "", said).rstrip(".")


def value(text, letters):
    """What some algebra comes to. Raises ValueError if it isn't algebra we can read."""
    bits, at = re.findall(r"\d+(?:\.\d+)?|[a-zπ]|[-+*/^()]", text), 0
    if "".join(bits) != text or not bits or len(bits) > 60:
        raise ValueError("not algebra")

    def look():
        return bits[at] if at < len(bits) else ""

    def take():
        nonlocal at
        at += 1
        return bits[at - 1]

    def add():
        total = times()
        while look() in ("+", "-"):
            total = total + times() if take() == "+" else total - times()
        return total

    def times():
        total = power()
        while look() and look() not in "+-)":
            sign = take() if look() in ("*", "/") else "*"          # 3x means 3 times x
            total = total * power() if sign == "*" else total / power()
        return total

    def power():
        if look() in ("+", "-"):
            return power() if take() == "+" else -power()
        base = one()
        if look() == "^":
            take()
            raised = power()
            if raised.denominator != 1 or abs(raised) > 6:
                raise ValueError("too big")
            base = base ** int(raised)
        return base

    def one():
        bit = take() if look() else ""
        if bit == "(":
            inside = add()
            if not look() or take() != ")":
                raise ValueError("brackets don't match")
            return inside
        if re.match(r"\d", bit):
            return Fraction(bit)
        if bit in letters and bit:
            return letters[bit]
        raise ValueError("not algebra")

    total = add()
    if at != len(bits):
        raise ValueError("not algebra")
    return total


def equal(a, b):
    """True or False, or None if we can't read what was typed."""
    try:
        return all(value(a, letters) == value(b, letters) for letters in VALUES)
    except (ValueError, ZeroDivisionError, OverflowError, RecursionError):
        return None


def terms(text):
    return [t for t in re.split(r"(?<=[^-+*/^(])[-+]", text) if t]


def is_simple(typed, answer):
    """Expanded and collected up: no brackets, no more terms than the answer has, and nothing left to multiply."""
    if "(" in typed or len(terms(typed)) > len(terms(answer)):
        return False
    for term in terms(typed):
        plain = re.sub(r"\^-?\d+", "", term)
        letters = re.findall(r"[a-zπ]", plain)
        if len(re.findall(r"\d+(?:\.\d+)?", plain)) > 1 + ("/" in plain) or len(letters) != len(set(letters)):
            return False
    return True


def is_factorised(typed, answer):
    """As many brackets as the answer, with the same number and letter outside them."""
    def outside(text):
        return sorted(re.findall(r"\d+|[a-z]", re.sub(r"\([^)]*\)", "", text)))
    return "(" in typed and typed.count("(") == answer.count("(") and outside(typed) == outside(answer)


NUMBERS = r"-?\d+(?:\.\d+)?"


def same_answer(kind, typed, answer, accept=()):
    """Is a student's answer right? True, False, or None if a person (or the AI) should look at it."""
    said, right = clean(typed), clean(answer)
    if not said:
        return False
    if said == right or said in [clean(a) for a in accept]:
        return True
    if kind in ("simple", "factorised"):
        said, right = (re.sub(r"^[a-z]=", "", s) for s in (said, right))
        same = equal(said, right)
        return same and (is_simple if kind == "simple" else is_factorised)(said, right)
    if kind == "lowest":                                            # a fraction that can't be made any simpler
        found = re.fullmatch(r"(\d+)/(\d+)", said)
        return bool(found) and int(found.group(2)) > 0 and math.gcd(int(found.group(1)), int(found.group(2))) == 1 and equal(said, right) if equal(said, right) is not None else None
    if kind == "line":                                              # y = 2x + 1
        if not re.match(r"y=", said):
            return False if equal(said, right[2:]) is not None else None
        return equal(said[2:], right[2:])
    if kind == "inequality":                                        # x > 4, or 4 < x
        flip = {"<": ">", ">": "<", "≤": "≥", "≥": "≤"}
        def read(s):
            s = s.replace(">=", "≥").replace("=>", "≥").replace("<=", "≤").replace("=<", "≤")
            found = re.fullmatch(rf"([a-z])([<>≤≥])({NUMBERS})", s)
            other = re.fullmatch(rf"({NUMBERS})([<>≤≥])([a-z])", s)
            return (found.group(1), found.group(2), Fraction(found.group(3))) if found else (
                other.group(3), flip[other.group(2)], Fraction(other.group(1))) if other else None
        return read(said) == read(right) if read(said) else None
    if kind == "list":                                              # any order: 1, 2, 3, 6
        words = re.sub(r"\b(and|or)\b", ",", str(typed).lower().replace("−", "-").replace("–", "-"))
        words = re.sub(r"[a-z]\s*=", "", words)
        if re.search(r"[a-z(]", words):
            return None
        return sorted({Fraction(n) for n in re.findall(NUMBERS, words)}) == sorted(Fraction(n) for n in re.findall(NUMBERS, right))
    if kind == "primes":                                            # 2² × 3 × 5
        if not re.fullmatch(r"[\d*^]+", said):
            return None
        total = 1
        for bit in said.split("*"):
            found = re.fullmatch(r"(\d{1,3})(?:\^(\d))?", bit)
            if not found or not is_prime(int(found.group(1))):
                return False
            total *= int(found.group(1)) ** int(found.group(2) or 1)
        return total == sums.work_out(right)
    if kind == "point":                                             # (3, -2)
        found = re.fullmatch(rf"\(?({NUMBERS}),({NUMBERS})\)?", said)
        return found.groups() == re.fullmatch(rf"\(({NUMBERS}),({NUMBERS})\)", right).groups() if found else None
    if kind == "xy":                                                # x = 3, y = -1
        found = dict(re.findall(rf"([xy])=({NUMBERS})(?![\d/])", said))
        return {k: Fraction(v) for k, v in found.items()} == {k: Fraction(v) for k, v in re.findall(rf"([xy])=({NUMBERS})", right)} if len(found) == 2 else None
    if kind == "time":                                              # 14:35, 1435, 2.35pm
        mine, ours = clock(typed), clock(answer)
        return None if mine is None else mine == ours
    return None if right in said else False                         # words: "a hexagon" needs a look, "square" doesn't


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def clock(text):
    """Minutes after midnight, or None if it isn't a time."""
    found = re.fullmatch(r"(\d{1,2})[:. ]?(\d{2})\s*(am|pm|a\.m|p\.m)?\.?", str(text).strip().lower())
    if not found or int(found.group(1)) > 23 or int(found.group(2)) > 59:
        return None
    hour, half = int(found.group(1)), (found.group(3) or "")[:1]
    if half and hour <= 12:
        hour = hour % 12 + (12 if half == "p" else 0)
    return hour * 60 + int(found.group(2))
