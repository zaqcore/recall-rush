"""Try the AI username check for real, with your own Groq key from .env.

Run it from the project folder:   py tools/try_name_check.py
It checks a few names, one every 21 seconds (the safety model's free limit is 3 a minute),
and prints what the word list and the AI each decided. Your key is never printed.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dotenv import load_dotenv

load_dotenv()
import moderation
import usernames

NAMES = sys.argv[1:] or [
    "BraveOtter42", "terroristbomber", "IHateMaths", "ihategingers", "Peacock_Fan",
    "GrassHopper9", "bigbadbully", "druglord22", "EllieRose7", "Official_Ellie",
]

if not os.getenv("GROQ_API_KEY"):
    sys.exit("No GROQ_API_KEY found in .env")
for i, name in enumerate(NAMES):
    if i:
        time.sleep(21)
    words = usernames.check(name) or "allowed"
    ai, why = moderation.check_name(name)
    print(f"{name:18} word list: {words:32} AI: {ai} {why}")
