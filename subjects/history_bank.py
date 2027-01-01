"""How the History papers are put together.

Each topic is set out like its real GCSE exam: the same kinds of question, in the same order, for the same
marks and time. Everything in them is our own: the questions, the mark schemes, and the sources and
interpretations too, which are written for practice and say so on the page.

The four topic files (history_medicine.py and so on) fill a Topic with things to choose from.
HistoryBank then picks from each list to make a paper.

Marking: the big questions have some MAIN points (reasons, or events), worth 2 or 3 marks each up to a limit,
and a few 1-mark points for skills, like giving a clear judgement. As in a real exam, an answer with fewer
than three main points can't get the top marks. exam.score() does the adding up.
"""
import random
import re

from subjects.bank import Bank, size, words

LABEL = "Written for practice"
USE_HINTS = "You must also use information of your own."


def either(things):
    """A list of good answers, as one mark point."""
    return "; or ".join(things)


def big(question, marks, main, most, skills, model, refuse="", each=3, need=0, cap=0, hints=(), spag=0):
    """A question marked with main points and skills. most: the most marks the main points can give.
    need and cap: with fewer than `need` main points, the mark stops at `cap`."""
    points, worth = [*main, *skills], [each] * len(main) + [1] * len(skills)
    if spag:
        points += ["the spelling, punctuation and grammar are right nearly all the way through, in full sentences",
                   "history words are used correctly, such as the proper names for people, events, laws and ideas"]
        worth += [spag // 2] * 2
    q = {**words(question, marks + spag, points, model, refuse), "worth": worth, "main": len(main), "most": most}
    if need:
        q.update(need=need, cap=cap)
    if hints:
        q["hints"] = list(hints)
    if spag:
        q["spag"] = spag
    return q


def paper_source(label, where, text):
    """One source or interpretation in the booklet. where says what it is: 'From the diary of a nurse, 1916.'"""
    return {"label": label, "from": where, "text": re.sub(r"(?<!\n)[ \t]*\n[ \t]*(?!\n)", " ", text.strip())}


class Topic:
    """Everything one topic's papers can use. Each method adds one thing to choose from."""

    def __init__(self, spag=0):
        self.spag = spag            # marks for spelling and grammar on its essays
        self.lists = {}

    def _keep(self, slot, topic, parts, booklet=None):
        parts = [{**p, "topic": topic} for p in parts]
        if booklet:
            parts[0]["booklet"] = booklet
        self.lists.setdefault(slot, []).append({"topic": topic, "parts": parts, "name": f"{slot}: {parts[0]['question']}"
                                                + (f" ({booklet[0]['from']})" if booklet else "")})

    def feature(self, topic, question, features, model):
        """Describe one feature of... (2 marks). features: [(a feature, a detail about it)], 4 or more."""
        self._keep("feature", topic, [words(question, 2, [
            "gives one real feature, such as: " + either(f for f, _ in features),
            "adds a true detail about that same feature, such as: " + either(d for _, d in features)], model)])

    def enquiry(self, topic, about, a, b, a_points, b_points, model, follow, follow_model):
        """How useful are Sources A and B for an enquiry into... (8), then how you'd follow one up (4).
        a and b: (what it is, the text). a_points and b_points: (what it shows, how who wrote it, when or why
        affects that, true background facts). follow: [(a detail in Source B, a question, a kind of source, how it helps)]."""
        booklet = [paper_source("Source A", *a), paper_source("Source B", *b)]
        self._keep("enquiry", topic, [self.useful(about, "A", "B", a_points, b_points, model), {
            **words(f"How could you follow up Source B to find out more about {about}? Give the detail you would follow up, "
                    "the question you would ask, the type of source you could use, and how it might help.", 4, [
                "picks out a detail that really is in Source B, such as: " + either(f[0] for f in follow),
                "asks a question that follows on from that detail, such as: " + either(f[1] for f in follow),
                "names a real type of source that historians could look at, such as: " + either(f[2] for f in follow),
                "explains how that source would help answer the question, such as: " + either(f[3] for f in follow)], follow_model),
            "boxes": ["Detail in Source B that I would follow up", "Question I would ask", "What type of source I could use",
                      "How this might help answer my question"]}], booklet)

    def useful(self, about, one, two, one_points, two_points, model):
        points = []
        for name, (shows, maker, facts) in ((one, one_points), (two, two_points)):
            points += [f"says what makes the content of Source {name} useful, using a detail from it, such as: {shows}",
                       f"explains how who made Source {name}, when or why makes it more or less useful, such as: {maker}",
                       f"uses true background knowledge to support or question Source {name}, such as: {facts}"]
        points += [f"gives a clear judgement on how useful the sources are for finding out about {about}",
                   "backs up that judgement with a reason, such as what the sources leave out or how typical they are"]
        return words(f"How useful are Sources {one} and {two} for an enquiry into {about}? Explain your answer, using Sources {one} and {two} "
                     "and your knowledge of the historical context.", 8, points, model, "just copying out the sources, or saying a source is biased without explaining how that matters")

    def compare(self, topic, question, first, second, ways, model):
        """Explain one way in which... was similar to or different from... (4). ways: [(the way, a fact about the first, a fact about the second)]."""
        self._keep("compare", topic, [words(question, 4, [
            "gives one real way, such as: " + either(w[0] for w in ways),
            f"backs it up with a precise, true fact about {first}, such as: " + either(w[1] for w in ways),
            f"backs it up with a precise, true fact about {second}, such as: " + either(w[2] for w in ways),
            "explains the comparison, by clearly linking the two instead of describing them separately"], model)])

    def explain(self, topic, question, hints, reasons, model):
        """Explain why... (12). hints: the two bullet points students are given. reasons: 5 or more."""
        self._keep("explain", topic, [big(question, 12, reasons, 9, [
            "uses precise facts, such as names, dates or numbers, instead of only general statements",
            "shows how the reasons led to what the question asks about, instead of only telling the story",
            f"uses at least one idea that isn't one of the two hints ({hints[0]}; {hints[1]})"], model, need=3, cap=8, hints=hints)])

    def essay(self, topic, statement, hints, agree, disagree, model):
        """'...' How far do you agree? (16). agree and disagree: 3 or more reasons each."""
        self._keep("essay", topic, [big(f"'{statement}' How far do you agree? Explain your answer.", 16,
            [f"for: {p}" for p in agree] + [f"against: {p}" for p in disagree], 12, [
            "looks at both sides, with at least one reason for and one against the statement",
            "uses precise facts, such as names, dates or numbers, instead of only general statements",
            "gives a clear overall judgement that answers how far they agree with the statement",
            "backs up the judgement with a reason, such as comparing two of the factors or showing how they link"],
            model, "a list of facts that never says how they support or challenge the statement", need=3, cap=11, hints=hints, spag=self.spag)])

    def infer(self, topic, about, source, inferences, model):
        """Give two things you can infer from Source A about... (4). inferences: [(what you can infer, the detail that shows it)]."""
        ideas, details = either(i for i, _ in inferences), either(d for _, d in inferences)
        self._keep("infer", topic, [{**words(f"Give two things you can infer from Source A about {about}.", 4, [
            "gives one thing you can work out from Source A, such as: " + ideas,
            "gives a detail from the source that shows it, quoted or in their own words, such as: " + details,
            "gives a second, different thing you can work out from Source A, such as: " + ideas,
            "gives a detail from the source that shows the second one, such as: " + details], model, "only copying a detail, without saying what it suggests"),
            "boxes": ["1. What I can infer", "Details in the source that tell me this", "2. What I can infer", "Details in the source that tell me this"]}],
            [paper_source("Source A", *source)])

    def interpretations(self, topic, about, b, c, one, two, b_points, c_points, useful_model, difference, difference_model,
                        reasons, reasons_model, which, agree, disagree, agree_model):
        """The big Paper 3 question: Sources B and C, Interpretations 1 and 2, and four parts (8, 4, 4, 20).
        difference: (the view in 1, a detail from 1, the view in 2, a detail from 2).
        reasons: [why the views differ]. which: the interpretation they judge, 1 or 2. agree and disagree: with that one."""
        view1, detail1, view2, detail2 = difference
        booklet = [paper_source("Source B", *b), paper_source("Source C", *c), paper_source("Interpretation 1", *one), paper_source("Interpretation 2", *two)]
        self._keep("interpretations", topic, [
            self.useful(about, "B", "C", b_points, c_points, useful_model),
            words(f"Interpretations 1 and 2 give different views about {about}. What is the main difference between these views? "
                  "Explain your answer, using details from both interpretations.", 4, [
                f"says what the overall view of Interpretation 1 is, such as: {view1}", f"backs that up with a detail from Interpretation 1, such as: {detail1}",
                f"says how the view of Interpretation 2 is different, such as: {view2}", f"backs that up with a detail from Interpretation 2, such as: {detail2}"], difference_model),
            words(f"Suggest one reason why Interpretations 1 and 2 give different views about {about}. You may use Sources B and C to help explain your answer.", 4, [
                "gives a sensible reason, such as: " + either(reasons),
                "uses a detail from Interpretation 1, or from a source that supports it, to back up the reason",
                "uses a detail from Interpretation 2, or from a source that supports it, to back up the reason",
                "explains how that reason leads to two different views, instead of just stating it"], reasons_model, "one historian is wrong or lying, with no reason why"),
            big(f"How far do you agree with Interpretation {which} about {about}? Explain your answer, using both interpretations and your knowledge of the historical context.", 16,
                [f"for Interpretation {which}: {p}" for p in agree] + [f"against Interpretation {which}: {p}" for p in disagree], 11, [
                    "uses a detail from Interpretation 1", "uses a detail from Interpretation 2",
                    f"gives a clear overall judgement on how far they agree with Interpretation {which}",
                    "backs up the judgement with a reason, such as which view the facts support better",
                    "looks at both sides, with something that supports the interpretation and something that challenges it"],
                agree_model, "only describing what the interpretations say", spag=4)], booklet)

    def consequence(self, topic, question, effects, model):
        """Explain one consequence of... (4). effects: [(what it led to, a precise fact)]."""
        self._keep("consequence", topic, [words(question, 4, [
            "gives one real consequence, such as: " + either(e for e, _ in effects),
            "backs it up with a precise, true fact, such as: " + either(d for _, d in effects),
            "explains how or why the event led to that consequence",
            "says what was different afterwards, such as how the two sides then acted or felt towards each other"], model, "only describing the event itself")])

    def narrative(self, topic, question, hints, events, model):
        """Write a narrative account... (8). events: 5 or more, in order."""
        self._keep("narrative", topic, [big(question, 8, events, 6, [
            "puts the events in the right order, as a clear account with a beginning, middle and end",
            "shows how one event led to the next, instead of only listing them"], model, each=2, need=3, cap=5, hints=hints)])

    def importance(self, topic, what, for_what, ways, model):
        """The importance of ... for ... (8). They answer two out of three. ways: 4 or more."""
        self._keep("importance", topic, [big(f"Explain the importance of {what} for {for_what}.", 8, ways, 6, [
            "uses precise facts, such as names, dates or numbers",
            f"explains what difference it made to {for_what}, instead of only describing it"], model)])


# ---------------------------------------------------------------- what's in each paper

# (slot, how many to put in, how many of those to answer, which parts to keep)
ALL = None
PLANS = {
    "medicine": {30: [("feature", 2, 2, ALL), ("enquiry", 1, 1, ALL), ("compare", 1, 1, ALL), ("explain", 1, 1, ALL), ("essay", 2, 1, ALL)],
                 10: [("feature", 2, 2, ALL), ("enquiry", 1, 1, ALL), ("compare", 1, 1, ALL)]},
    "germany": {30: [("infer", 1, 1, ALL), ("explain", 2, 1, ALL), ("interpretations", 1, 1, ALL)],
                10: [("infer", 1, 1, ALL), ("interpretations", 1, 1, 3)]},
    "elizabeth": {30: [("feature", 2, 2, ALL), ("explain", 1, 1, ALL), ("essay", 2, 1, ALL)],
                  10: [("feature", 2, 2, ALL), ("explain", 1, 1, ALL)]},
    "coldwar": {30: [("consequence", 2, 2, ALL), ("narrative", 1, 1, ALL), ("importance", 3, 2, ALL)],
                10: [("consequence", 2, 2, ALL), ("narrative", 1, 1, ALL)]},
}
SIZES = {   # marks and minutes, from the real exams
    "medicine": {10: size("Short paper", 20, 30, {}), 30: size("Full paper", 52, 80, {})},
    "germany": {10: size("Short paper", 20, 35, {}), 30: size("Full paper", 52, 90, {})},
    "elizabeth": {10: size("Short paper", 16, 25, {}), 30: size("Full paper", 32, 55, {})},
    "coldwar": {10: size("Short paper", 16, 25, {}), 30: size("Full paper", 32, 55, {})},
}


class HistoryBank(Bank):
    def __init__(self, *args, topics, **kwargs):
        super().__init__(*args, **kwargs)
        self.topics = topics

    def size_for(self, choice, code):
        return {**SIZES[choice][code], "questions": len(PLANS[choice][code])}

    def make(self, code, choice, avoid=(), seed=None):
        r, out, used = random.Random(seed), [], set()
        for group, (slot, many, answer, keep) in enumerate(PLANS[choice][code]):
            things = self.topics[choice].lists[slot]
            r.shuffle(order := list(things))
            # New to you first, then parts of the topic this paper hasn't asked about yet
            picked = []
            for _ in range(many):
                order.sort(key=lambda t: (t["name"] in avoid, t["topic"] in used))
                picked.append(order.pop(0))
                used.add(picked[-1]["topic"])
            for thing in picked:
                for part in thing["parts"][:keep]:
                    out.append({**part, "group": group, "from": thing["name"], **({"take": answer} if answer < many else {})})
        return out
