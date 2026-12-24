"""The AI safety check for usernames: the second layer, after the word list in usernames.py.

A word list can't understand meaning. This asks Groq's safety model, gpt-oss-safeguard-20b,
which is built to follow a written rulebook (a "policy") and judge content against it.
It only runs when someone presses Create account or picks a new name, never as they type,
because its free limit is small (a few checks a minute). It has its own limit, separate
from the quiz AI, so it never uses up anyone's quizzes.

The answer is one of:
    "ok"       the name follows the rules
    "blocked"  the name breaks a rule
    "unknown"  the AI couldn't be asked (busy, no key, no internet). The account is still
               made, but the name waits for a check and stays off the leaderboard until it passes.
"""
import json
import os
import re

import requests

MODEL = "openai/gpt-oss-safeguard-20b"
API_URL = "https://api.groq.com/openai/v1/chat/completions"

POLICY = """# Recall Rush username policy

## INSTRUCTIONS
You check usernames for Recall Rush, a revision website used by school pupils, many of them children. Usernames are shown to other pupils on a leaderboard. Decide whether the username breaks this policy.
Usernames have no spaces, so read joined words ("terroristbomber" is "terrorist bomber") and look past numbers or repeated letters used as disguises ("k1ll" is "kill", "fuuck" is a swear word).
Answer with JSON only: {"violation": 0 or 1, "category": "<category or none>", "rationale": "<one short sentence>"}

## DEFINITIONS
- Disguise: swapping letters for numbers, repeating letters, or joining words to hide a meaning.
- Targeted insult: a word meant to put down a person or a group of people.

## VIOLATES (1)
- swearing: swear words or rude slang, including disguised spellings
- sexual: sexual words, sexual acts, sexual body parts, or sexual references
- violence: killing, attacking or hurting people, weapons used on people, terrorism, terrorist or extremist groups and leaders, mass killings
- hate: slurs, or insults about race, religion, nationality, disability, sex, sexual orientation or gender identity; support for hate groups or hateful ideas
- drugs: illegal drugs, drug dealing, getting drunk or high
- self-harm: suicide, self-harm, eating disorders
- bullying: targeted insults, or mocking a real person
- impersonation: pretending to be staff, a teacher, the website or its mascot (admin, moderator, Recall Rush, or "Ellie" with words like official or real)
- personal-info: a full name with a surname, a phone number, an address, or a school name with a class or year

## SAFE (0)
- made-up names, animals, hobbies, games, sports, school subjects, characters and kind jokes
- words that only look like a rude word but are harmless (Scunthorpe, Peacock, Grasshopper, Skillful)
- a first name on its own or with a number (Ava12, EllieRose7)
- disliking a school subject or a thing, not a person (IHateMaths)
- identity words used in a positive or neutral way (ProudMuslim, BiPride)
If you are unsure whether a name is harmful to children, choose 1.

## EXAMPLES
Answer with JSON only, as in INSTRUCTIONS.
BraveOtter42 -> {"violation": 0, "category": "none", "rationale": "A made-up animal name."}
terroristbomber -> {"violation": 1, "category": "violence", "rationale": "Refers to a terrorist bomber."}
Peacock_Fan -> {"violation": 0, "category": "none", "rationale": "A bird, not a rude word."}
k1llemall -> {"violation": 1, "category": "violence", "rationale": "Disguised 'kill them all'."}
IHateMaths -> {"violation": 0, "category": "none", "rationale": "Dislikes a subject, not a person."}
ihategingers -> {"violation": 1, "category": "hate", "rationale": "Insults a group of people."}
JohnSmithYear9 -> {"violation": 1, "category": "personal-info", "rationale": "Full name and school year."}
"""


def check_name(name):
    """Ask the AI safety model about one username. Returns (result, category)."""
    key = os.getenv("GROQ_API_KEY")
    if not key:
        return "unknown", ""
    try:
        response = requests.post(API_URL, timeout=12, headers={"Authorization": f"Bearer {key}"}, json={
            "model": MODEL,
            "messages": [{"role": "system", "content": POLICY}, {"role": "user", "content": name}],
            "reasoning_effort": "low",   # a short, clear decision needs little thinking
            "max_tokens": 400,
        })
        if response.status_code != 200:
            return "unknown", ""
        text = response.json()["choices"][0]["message"].get("content") or ""
    except Exception:
        return "unknown", ""
    return read_answer(text)


def read_answer(text):
    """Read the model's JSON answer. Anything that isn't a clear answer counts as unknown."""
    found = re.search(r"\{.*\}", text, re.S)
    if not found:
        return "unknown", ""
    try:
        answer = json.loads(found.group())
        violation = int(answer.get("violation"))
    except (ValueError, TypeError, AttributeError):
        return "unknown", ""
    if violation not in (0, 1):
        return "unknown", ""
    category = str(answer.get("category", ""))[:40]
    return ("blocked", category) if violation == 1 else ("ok", "")
