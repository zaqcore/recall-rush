"""Try Ellie's paper writing with the real AI, and read what she comes up with.

Run it from the main folder:   py tools/try_exam_paper.py
Or on your own topic:          py tools/try_exam_paper.py "Paste a few sentences of notes here"

It writes the first and last five questions of a full paper for each topic, and prints the ones our
code and the checker kept, and why any were thrown out. It uses 4 to 12 of the day's free AI requests
for each topic, takes a few minutes, and saves nothing.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app
import exam

NOTES = {
    "Division": "Division means sharing into equal groups. 12 ÷ 3 = 4. The inverse of division is multiplication. Short division (bus stop) "
                "works for bigger numbers. A remainder is what is left over, like 17 ÷ 5 = 3 r 2. To divide by 10, 100 or 1000, move the digits "
                "right. To divide by a decimal, multiply both numbers by 10 first: 8.4 ÷ 0.7 = 84 ÷ 7 = 12.",
    "Data validation": "Data validation checks that data is sensible before it is saved. A range check makes sure a number is between two limits. "
                       "A type check makes sure it is the right kind of data. A length check counts the characters. A format check matches a "
                       "pattern, like a postcode. Validation can't tell if data is true: verification does that, by double entry or checking by eye.",
}


def show(topic, notes):
    kept = []
    print(f"\n{'=' * 70}\n{topic}  (our code says: {exam.style_of(notes, [topic])})\n{'=' * 70}")
    for part in (0, exam.parts_for(exam.PAPER) - 1):
        print(f"\n--- {'The first five' if part == 0 else 'The last five'} ---")
        for go in range(3):                 # like the app: up to 3 goes to replace the ones thrown out
            if not exam.still_to_write(kept, exam.PAPER, part):
                break
            lost = []
            raw = ask(app.ask_either, *exam.writing_request(notes, [topic], exam.PAPER, part, "GCSE", kept))
            new = exam.parse(raw, [topic], lost)
            own = exam.not_from_notes(new, notes)
            lost += [(q["question"], "copied from the notes") for q in new if q not in own]
            good, gone = exam.after_checking(ask(app.ask_big, *exam.checking_request(own, "GCSE", notes)), own) if own else ([], [])
            for question, why in lost:
                print(f"\n  OUR CODE THREW OUT: {question}\n         WHY: {why}")
            for question, why in gone:
                print(f"\n  THE CHECKER THREW OUT: {question}\n         WHY: {why}")
            kept = exam.add_new(kept, good, exam.PAPER, part)
        mine = [q for q in kept if q["go"] == part]
        print(f"\n  FINISHED WITH {len(exam.groups_of(mine))} OF 5:")
        for item in exam.layout(mine):
            if item["stem"] or item["picture"]:
                print(f"\n{item['number']}  {item['stem']}" + (f"\n   [{exam.picture_words(item['picture'])}]" if item["picture"] else ""))
            for p in item["parts"]:
                q = p["q"]
                print(f"\n{p['name']}  {q['question']}  [{q['marks']}]" + ("  (not in the notes)" if q["extra"] else ""))
                for point in q["points"]:
                    print("     MARK:", point)
                if len(q["points"]) > q["marks"]:
                    print(f"     (any {q['marks']} of these)")
                if q["kind"] == "text":
                    print("     FULL ANSWER:", q["model"])


def ask(how, *request):
    """Ask, and wait for a rest when the free AI is busy."""
    for _ in range(6):
        try:
            return how(*request, **({"first": app.HELPER_MODEL} if how is app.ask_either else {}))
        except app.AIUsedUpError:
            raise
        except app.AIBusyError:
            print("(The free AI needs a rest. Waiting 20 seconds...)", flush=True)
            time.sleep(20)
    raise app.AIBusyError("The free AI is still busy. Try again in a few minutes.")


def main():
    if not app.API_KEY:
        print("GROQ_API_KEY isn't in your .env file, so there's no AI to try.")
        return
    try:
        for topic, notes in ({"Your topic": sys.argv[1]} if len(sys.argv) > 1 else NOTES).items():
            show(topic, notes)
    except Exception as err:
        print(app.friendly_error(err))


if __name__ == "__main__":
    main()
