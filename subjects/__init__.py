"""Every subject on the Exam papers page, in the order they're shown.

To add one: write its file (biology.py is a good one to copy), then add a line here.
"""
from subjects import (biology, chemistry, computer_science, english_language, english_literature,
                      geography, history, maths_foundation, maths_higher, physics)

SUBJECTS = {
    "maths-foundation": maths_foundation.FOUNDATION,
    "maths-higher": maths_higher.HIGHER,
    "english-language": english_language.BANK,
    "english-literature": english_literature.BANK,
    "biology": biology.BANK,
    "chemistry": chemistry.BANK,
    "physics": physics.BANK,
    "history": history.BANK,
    "geography": geography.BANK,
    "computer-science": computer_science.BANK,
}


def by_group():
    """[(heading, [(key, subject)])] for the page."""
    groups = {}
    for key, bank in SUBJECTS.items():
        groups.setdefault(bank.group, []).append((key, bank))
    return list(groups.items())
