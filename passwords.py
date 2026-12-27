"""Which passwords are allowed. Sign-up, Forgot password and Settings all use this one file.

A new password needs at least 8 characters, a capital letter, a small letter, a number and a
special character. That isn't enough by itself: "Password1!" has all of those and is one of
the first things a guesser tries. So the password is also compared with 10,000 common ones,
after undoing the usual tricks (numbers and symbols on the end, @ for a, 0 for o).

The common ones are in common_passwords.txt.gz, from the SecLists project (MIT licence).
"""
import gzip
import os

MIN_LENGTH = 8
MAX_LENGTH = 128

try:
    with gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "common_passwords.txt.gz"), "rt", encoding="utf-8") as f:
        COMMON = frozenset(f.read().split())
except (OSError, EOFError, ValueError):   # a missing or damaged list must never stop the whole site
    COMMON = frozenset()
    print("WARNING: common_passwords.txt.gz can't be read, so only the basic password rules are checked", flush=True)

# Never allowed anywhere inside a password. The otter one was the example on the sign-up page.
NEVER = ("password", "qwerty", "letmein", "iloveyou", "recallrush", "otterlovesmaths",
         "12345", "54321", "abcdef")
SWAPS = str.maketrans({"@": "a", "4": "a", "3": "e", "1": "i", "!": "i", "0": "o", "$": "s", "5": "s", "7": "t"})

# The same list, in the same order, is in templates/_password_rules.html
RULES = (
    ("a capital letter", lambda p: any(c.isupper() for c in p)),
    ("a small letter", lambda p: any(c.islower() for c in p)),
    ("a number", lambda p: any(c.isdecimal() for c in p)),
    ("a special character, like ! ? or #", lambda p: any(not c.isalnum() for c in p)),
)


def listed(things):
    return things[0] if len(things) == 1 else ", ".join(things[:-1]) + " and " + things[-1]


def plain(text):
    return "".join(c for c in text if c.isalnum())


def versions(password):
    """The password with the usual disguises taken off, so P@ssw0rd1! is seen as password."""
    low = password.lower()
    bare = low.strip("".join(c for c in set(low) if not c.isalpha()))   # Tiger2024! -> tiger
    ends = low.rstrip("".join(c for c in set(low) if not c.isalnum()))  # P@ssw0rd1! -> p@ssw0rd1
    trimmed = ends.rstrip("0123456789")
    return {plain(low), plain(bare), plain(low.translate(SWAPS)), plain(bare.translate(SWAPS)),
            plain(ends.translate(SWAPS)), plain(trimmed.translate(SWAPS))}


def problem(password, username=""):
    """What's wrong with this password, in words for the user, or None if it's fine."""
    if len(password) < MIN_LENGTH:
        return f"Passwords need at least {MIN_LENGTH} characters."
    if len(password) > MAX_LENGTH:
        return "That password is too long."
    missing = [name for name, there in RULES if not there(password)]
    if missing:
        return f"Your password still needs {listed(missing)}."
    looks_like = versions(password)
    name = plain(username.lower())
    names = {name, name.translate(SWAPS), name.rstrip("0123456789")} - {""}   # BraveOtter42 also rules out BraveOtter99!
    if any(v == n or (len(n) >= 6 and n in v) for v in looks_like for n in names):
        return "Your password can't have your username in it."
    if len(set(password.lower())) < 5 or any(v in COMMON for v in looks_like) \
            or any(bad in v for v in looks_like for bad in NEVER):
        return "That password is too easy to guess. Try three random words that don't go together, with a number and a special character."
    return None
