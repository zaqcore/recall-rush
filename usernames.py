"""Username rules for Recall Rush accounts: the first, instant safety layer.

Usernames will show on the leaderboard, and many users are children, so every name is
checked before an account is made:

- 3 to 16 characters: letters, numbers and _ only, starting with a letter
  (so no spaces, emails, web links or look-alike characters)
- no long runs of numbers, which could be a phone number
- no rude, sexual, violent, hateful, drug or self-harm words, even when they're hidden:
  numbers for letters (k1ll), stretched letters (fuuuck), _ between letters, or joined
  to other words (terroristbomber)
- no names that pretend to be the app or its staff (admin, Ellie, RecallRush)

A word list can't catch everything, so moderation.py asks an AI safety model as well.
Real names can't be spotted reliably either, so the sign-up page asks people not to use
one, and offers safe ideas like BraveOtter42.
"""
import re
import secrets

MIN_LENGTH, MAX_LENGTH = 3, 16
PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9_]{2,15}")
LONG_NUMBER = re.compile(r"\d{6,}")   # could be a phone number

# Names that could make people think they're the app or its staff
RESERVED = {
    "admin", "administrator", "mod", "moderator", "staff", "support", "help", "official",
    "system", "root", "owner", "teacher", "ellie", "recallrush", "recall", "zaqcore",
    "guest", "anonymous", "null", "undefined", "signin", "signup", "login", "logout",
}
RESERVED_ANYWHERE = {"admin", "moderator", "recallrush", "zaqcore", "official"}

# Caught anywhere in a name, so joined-up names (terroristbomber) are caught too.
BLOCK_ANYWHERE = {
    # swearing
    "fuck", "fuk", "fuq", "fvck", "phuck", "phuk", "shit", "shyt", "bitch", "biatch", "bastard",
    "wank", "twat", "bollock", "bellend", "dickhead", "asshole", "arsehole", "motherf", "cunt",
    "kunt", "prick", "dumbass", "fatass", "jackass", "badass", "smartass",
    # sexual
    "porn", "penis", "vagina", "boobs", "boobies", "tits", "titty", "titties", "dildo", "horny",
    "sexy", "sexual", "nude", "naked", "orgasm", "blowjob", "handjob", "rimjob", "jizz",
    "erection", "milf", "pussy", "cock", "pedo", "paedo", "rape", "rapist", "molest",
    "incest", "stripper", "onlyfans",
    # hate and slurs
    "nigger", "nigga", "faggot", "retard", "spastic", "tranny", "gypo", "gyppo", "pikey",
    "nazi", "hitler", "heil", "kkk", "whitepower", "whitepride", "racist",
    # violence, weapons and terrorism
    "terror", "bomb", "jihad", "alqaeda", "alqaida", "taliban", "massacre", "genocide",
    "murder", "kill", "slaughter", "behead", "stabbing", "stabber", "schoolshoot", "massshoot",
    "gunman", "assassinat", "torture", "hostage", "kidnap", "warcrime",
    # self-harm and suicide
    "suicide", "selfharm", "cutmyself", "hangmyself", "proana", "thinspo",
    # drugs
    "cocaine", "heroin", "ketamine", "cannabis", "marijuana", "druggie", "drugdeal", "methhead",
    "weedsmok", "smokeweed",
    # bullying
    "idiot", "stupid", "moron", "loser",
}
# Caught only as a whole word (BigAss, Ass_99), because they hide inside harmless words
# like class, cucumber, Essex, Titan, method and raccoon.
BLOCK_WORDS = {
    "ass", "arse", "arsed", "cum", "sex", "tit", "fag", "dick", "knob", "nob", "poo", "poop",
    "crap", "damn", "piss", "hoe", "slag", "slut", "whore", "anal", "anus", "boob", "semen", "sperm",
    "coon", "wog", "paki", "chink", "kike", "dyke", "spaz", "spac", "mong", "nonce",
    "isis", "stab", "kms", "kys", "meth", "lsd", "dumb", "fatty", "wtf", "stfu", "fml",
}
# Real words that contain a blocked word. They're covered up before checking.
ALLOWED_INSIDE = {
    "scunthorpe", "penistone", "cockburn", "dickens", "hitchcock", "shitake", "skill",
    "peacock", "cockatoo", "cockatiel", "cockpit", "cocktail", "cockroach", "shuttlecock",
    "woodcock", "cockney", "cockerel", "cocker", "hancock", "babcock", "grape", "drape",
    "scrape", "trapez", "rapeseed", "parapet", "therapeu", "therapist", "torpedo", "pedometer",
    "thorny", "prickly", "swank", "bombay", "bombastic", "heroine", "badminton", "pussycat",
    "closer", "sheila", "phuket", "nazir", "nazia", "nazim", "nazish", "kshitij", "ashkenaz",
    "twater", "twatch", "cushit", "peshitta", "yamashita", "kinoshita", "matsushita", "morishita",
    "mishit", "empedocl", "sarpedon", "pedolog", "pedogen", "broadmind", "heilbron", "heilong",
    "heilung", "theiler", "killarney", "killeen", "cockle", "weathercock", "stopcock", "poppycock",
    "gamecock", "leacock", "cockcroft", "cockatrice", "prickl", "pinprick", "broomrape", "serape",
    "crape", "trapes", "milford", "camerap", "oxymoron",
}

# Numbers that people use for letters. Only swapped when they sit between letters,
# so Josh17 stays Josh17 (and doesn't become "joshit").
LEET = {"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "6": "g", "7": "t", "8": "b", "9": "g"}


def _stretchy(word):
    """A pattern that also finds a word with a letter stretched to 3 or more (fuuuck).
    Only 3 or more, so "rape" isn't found in "rapper" or "porn" in "poorness".
    Double letters stay double, so "nigger" isn't found in "Nigeria"."""
    out = []
    for run, letter in re.findall(r"((.)\2*)", word):
        c = re.escape(letter)
        out.append(c + "(?:" + c + c + "+)?" if len(run) == 1 else c + "{%d,}" % len(run))
    return "".join(out)


def _longest_first(words):
    return sorted(words, key=len, reverse=True)


ANYWHERE_RE = re.compile("|".join(_stretchy(w) for w in _longest_first(BLOCK_ANYWHERE)))
WORDS_RE = re.compile("(?:" + "|".join(_stretchy(w) for w in _longest_first(BLOCK_WORDS)) + ")")
ALLOWED_RE = re.compile("|".join(_longest_first(ALLOWED_INSIDE)))


def _swap_numbers(name, one="i"):
    """sh1t -> shit and b00bs -> boobs, but only for numbers between letters.
    1 can stand for i or l, so both are tried."""
    table = dict(LEET, **{"1": one})
    return re.sub(r"(?<=[A-Za-z])\d+(?=[A-Za-z])", lambda m: "".join(table.get(d, d) for d in m.group()), name)


def _versions(name):
    """The same name written a few ways, so tricks don't hide a word:
    numbers swapped, _ removed, and numbers removed altogether."""
    seen = [re.sub(r"[^a-z]", "", name.lower())]   # numbers and _ simply left out
    for one in ("i", "l"):
        swapped = _swap_numbers(name, one).lower()
        for text in (swapped.replace("_", ""), re.sub(r"[^a-z]", "", swapped)):
            if text not in seen:
                seen.append(text)
    return seen


def _words(name):
    """Split a name into its words: BigAss_99 -> big, ass. Done with numbers swapped
    (B1gA55 -> big, ass) and as typed (Ass99 -> ass)."""
    words = set()
    for text in (_swap_numbers(name), _swap_numbers(name, "l"), name):
        spaced = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
        spaced = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", spaced)
        for w in re.split(r"[_\s]+|(?<=\D)(?=\d)|(?<=\d)(?=\D)", spaced):
            if w and not w.isdigit():
                words.add(w.lower())
    return words


def is_rude(name):
    for text in _versions(name):
        if ANYWHERE_RE.search(ALLOWED_RE.sub("#", text)):
            return True
    return any(WORDS_RE.fullmatch(w) for w in _words(name) | set(_versions(name)))


def is_reserved(name):
    low = name.lower()
    if low in RESERVED or low.rstrip("0123456789_") in RESERVED:
        return True
    squashed = ALLOWED_RE.sub("#", _swap_numbers(low).replace("_", ""))
    return any(r in squashed for r in RESERVED_ANYWHERE)


def check(name):
    """Return a friendly problem with this username, or None if it's fine.
    (Whether it's already taken is checked against the database separately.)"""
    name = (name or "").strip()
    if len(name) < MIN_LENGTH:
        return f"Usernames need at least {MIN_LENGTH} characters."
    if len(name) > MAX_LENGTH:
        return f"Usernames can be {MAX_LENGTH} characters at most."
    if not PATTERN.fullmatch(name):
        if not name[0].isalpha():
            return "Usernames start with a letter."
        return "Use only letters, numbers and _ (no spaces or symbols)."
    if LONG_NUMBER.search(name):
        return "Please don't put long numbers in your username (they could be a phone number)."
    if is_reserved(name):
        return "That name is saved for Recall Rush. Please pick another."
    if is_rude(name):
        return "Please pick a kinder username."
    return None


def key(name):
    """How usernames are compared: BraveOtter and braveotter are the same name."""
    return (name or "").strip().lower()


ADJECTIVES = ["Brave", "Clever", "Swift", "Happy", "Bright", "Calm", "Lucky", "Sunny", "Bold", "Quick",
              "Jolly", "Mighty", "Cosmic", "Gentle", "Witty", "Super", "Rapid", "Shiny", "Chill", "Keen"]
ANIMALS = ["Otter", "Panda", "Fox", "Owl", "Tiger", "Koala", "Falcon", "Dolphin", "Badger", "Lynx",
           "Hedgehog", "Penguin", "Llama", "Puffin", "Gecko", "Bison", "Raven", "Turtle", "Elephant", "Seal"]


def ideas(count=3):
    """Fun usernames that give nothing away about the person, like BraveOtter42."""
    out = set()
    while len(out) < count:
        name = secrets.choice(ADJECTIVES) + secrets.choice(ANIMALS) + str(secrets.randbelow(90) + 10)
        if len(name) <= MAX_LENGTH and check(name) is None:
            out.add(name)
    return sorted(out)
