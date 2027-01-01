"""The engine behind the whole-subject exam papers.

Each subject has a Bank: a big set of questions we wrote ourselves, each with its own mark scheme. A paper
is made by picking from it, so it's ready at once and the AI never has to invent a fact. The AI only
helps at the end, marking written answers one point at a time.

How it fits together:
- bank.add(...) puts in a question that's always worded the same way.
- @bank.ask(...) puts in a question whose numbers change every time. It's a function that gets r, a
  random number maker, and gives back a list of parts.
- number(), words() and claim() make the parts, in the same shape as exam.py's.
- Every question has a level from 1 (quick) to 5 (hardest). A size says how many of each level a paper
  has, and how many marks it should come to.
- bank.make(...) picks the questions so the marks add up, each part of the subject gets its share, and
  questions from your last two papers are left out if there are enough others.
"""
import random
import re


# ---------------------------------------------------------------- making the parts of a question

def number(question, answer, *steps, unit="", check=None, form=None, accept=(), near=None, hint=""):
    """One right answer. Each step is worth a mark, and the answer is worth one more.
    check is another way to get the answer, which the tests compare with it."""
    answer = str(answer)
    shown = unit + answer if unit == "£" else answer + (unit if unit in ("%", "°", "p") else " " + unit if unit else "")
    q = {"kind": "number", "question": question, "marks": len(steps) + 1, "steps": list(steps), "points": [*steps, f"the right answer: {shown}"],
         "answer": answer, "unit": unit, "model": "", "check": str(check if check is not None else answer), "extra": False}
    if form:
        q.update(form=form, accept=list(accept))
    if near:
        q["near"] = [float(n) for n in near]
    if hint:
        q["hint"] = hint
    return q


def words(question, marks, points, model, refuse="", each=1):
    """An answer in words. points is the mark scheme: each one is worth `each` marks, up to `marks`.
    List more points than are needed, so different good answers can all get full marks."""
    q = {"kind": "text", "question": question, "marks": marks, "points": list(points), "model": model, "extra": False}
    if refuse:
        q["refuse"] = refuse
    if each > 1:
        q["each"] = each
    return q


def claim(question, right, points, model, refuse=""):
    """Is somebody correct? They tick Yes or No, and the marks are for the reasons."""
    return {**words(question, len(points), points, model, refuse), "tick": "Yes" if right else "No"}


def whole(parts, stem="", picture=None, source=None):
    """Put the shared story, picture or extract on a question."""
    parts = [dict(p) for p in parts]
    if stem:
        parts[0]["stem"] = stem
    if picture:
        parts[0]["picture"] = picture
    if source:
        parts[0]["source"] = source
    return parts


def table(*rows):
    return {"kind": "table", "rows": [[str(c) for c in row] for row in rows]}


def chart(kind, title, points):
    """kind is bar, line or pie. points is [(name, amount)], up to 8, with short names."""
    return {"kind": kind, "title": title, "points": [[n, float(v)] for n, v in points]}


def scatter(across, up, dots, said):
    """across and up are (name, biggest number, gap between lines). said describes it for screen readers."""
    return {"kind": "scatter", "dots": dots, "across": list(across), "up": list(up), "words": said}


def code(text):
    """A few lines of program, kept lined up and shown as code."""
    return "\n".join("`" + line.replace(" ", "\u00a0") + "`" for line in text.strip("\n").split("\n"))


# ---------------------------------------------------------------- a subject

def size(label, marks, minutes, levels):
    """levels is {1: how many level 1 questions, 2: ...}"""
    return {"label": label, "marks": marks, "minutes": minutes, "levels": levels, "questions": sum(levels.values())}


class Bank:
    def __init__(self, name, group, icon, shares, sizes, asks, choices, rules=None, formulas=None, note=""):
        self.name = name            # Biology
        self.group = group          # the heading it sits under on the page
        self.icon = icon
        self.shares = shares        # {part of the subject: % of the marks}, or {} not to mind
        self.sizes = sizes          # {10: size(...), 15: ..., 30: ...}, shortest first
        self.asks = asks            # what the choice is called: Paper, Topic, Book
        self.choices = choices      # {"p1": "Paper 1"}: the first is picked to start with
        self.rules = rules or {}    # {choice: a line for the front page}
        self.formulas = formulas    # which formula sheet it has
        self.note = note            # one line under the name
        self.questions = {}
        self._worth = {}

    def ask(self, strand, topic, level, only=None):
        """only: the choices this suits, like "p1" or ("p1", "p2"). Leave it out if it suits them all."""
        def keep(write):
            self._keep(write.__name__, write, strand, topic, level, only)
            return write
        return keep

    def add(self, strand, topic, level, *parts, stem="", picture=None, source=None, only=None):
        made = whole(parts, stem, picture, source)
        name = re.sub(r"[^a-z0-9]+", "-", f"{strand} {made[0].get('stem', '')[:40]} {made[0]['question']}".lower())[:90]
        while name in self.questions:
            name += "-"
        self._keep(name, lambda r: made, strand, topic, level, only)

    def _keep(self, name, write, strand, topic, level, only):
        if name in self.questions:
            raise ValueError(f"two questions are called {name}")
        self.questions[name] = {"write": write, "strand": strand, "topic": topic, "level": level,
                                "only": None if only is None else (only,) if isinstance(only, str) else tuple(only)}

    def size_for(self, choice, code):
        """The marks, time and number of questions. History's are different for each topic."""
        return self.sizes[code]

    def fits(self, choice):
        return [n for n, q in self.questions.items() if q["only"] is None or choice in q["only"]]

    def worth(self, name):
        """The marks for a question. They're always the same, whatever the numbers."""
        if name not in self._worth:
            self._worth[name] = sum(p["marks"] for p in self.questions[name]["write"](random.Random(1)))
        return self._worth[name]

    def choose(self, r, code, choice, avoid=()):
        """Names of the questions for a paper, easiest first. Starts with a random set, then swaps one at a
        time until the marks add up, the shares are right and no topic comes up too often."""
        wanted, info, worth = self.sizes[code], self.questions, self.worth
        fits = self.fits(choice)
        levels = {k: [n for n in fits if info[n]["level"] == k] for k in wanted["levels"]}
        marks, spare = wanted["marks"], max(3.0, wanted["marks"] * 0.05)
        often = max(2, round(wanted["questions"] / 8))          # how many times a topic can come up
        shares = {s: n for s, n in self.shares.items() if any(info[f]["strand"] == s for f in fits)}
        out_of = sum(shares.values()) or 1

        def cost(names):
            topics = [info[n]["topic"] for n in names]
            out = 4 * abs(sum(map(worth, names)) - marks) + 0.4 * sum(n in avoid for n in names)
            out += sum(3 * max(0, topics.count(t) - (often if wanted["questions"] > 12 else 1)) for t in set(topics))
            for strand, share in shares.items():
                got = sum(worth(n) for n in names if info[n]["strand"] == strand)
                out += 2 * max(0, abs(got - marks * share / out_of) - spare)
            return out

        best, best_cost = None, None
        for _ in range(12):
            names = [n for k, many in wanted["levels"].items() for n in r.sample(levels[k], many)]
            now = cost(names)
            for _ in range(700):
                if now < 0.01:
                    break
                i = r.randrange(len(names))
                swap = r.choice(levels[info[names[i]]["level"]])
                if swap in names:
                    continue
                tried = names[:i] + [swap] + names[i + 1:]
                new = cost(tried)
                if new <= now or r.random() < 0.02:             # now and then a worse swap, so it doesn't get stuck
                    names, now = tried, new
            if best is None or now < best_cost:
                best, best_cost = names, now
            if best_cost < 0.01:
                break
        r.shuffle(best)
        return sorted(best, key=lambda n: (info[n]["level"], worth(n)))

    def make(self, code, choice, avoid=(), seed=None):
        """A new paper, in the same shape as the ones Ellie writes: a flat list with an entry for each part."""
        r, out = random.Random(seed), []
        for group, name in enumerate(self.choose(r, code, choice, avoid)):
            for part in self.questions[name]["write"](r):
                out.append({**part, "topic": self.questions[name]["topic"], "group": group, "from": name})
        return out


class ExtractBank(Bank):
    """English Language: every reading question is about the same extract, and a full paper ends with a
    writing task. Each extract has its own questions, in order."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.extracts, self.tasks = [], []

    def extract(self, choice, title, text, *questions):
        """questions: a list of parts for each question, easiest first."""
        self.extracts.append({"choice": choice, "title": title, "text": text.strip(), "questions": questions, "name": "extract-" + title.lower()})

    def writing(self, choice, topic, part):
        self.tasks.append({"choice": choice, "topic": topic, "part": part, "name": "task-" + part["question"][:60].lower()})

    def pick(self, r, things, choice, avoid):
        fits = [t for t in things if t["choice"] == choice]
        return r.choice([t for t in fits if t["name"] not in avoid] or fits)

    def make(self, code, choice, avoid=(), seed=None):
        r, out = random.Random(seed), []
        e = self.pick(r, self.extracts, choice, avoid)
        for group, (topic, *parts) in enumerate(e["questions"]):
            for i, part in enumerate(parts):
                out.append({**part, "topic": topic, "group": group, "from": e["name"], **({"source": {"title": e["title"], "text": e["text"]}} if i == 0 else {})})
        if self.sizes[code]["levels"].get("writing"):
            task = self.pick(r, self.tasks, choice, avoid)
            out.append({**task["part"], "topic": task["topic"], "group": len(e["questions"]), "from": task["name"]})
        return out
