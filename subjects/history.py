"""GCSE History. Each topic has its own file, and history_bank.py says how a paper is set out."""
from subjects import history_coldwar, history_elizabeth, history_germany, history_medicine
from subjects.history_bank import SIZES, HistoryBank

BANK = HistoryBank("GCSE History", "Humanities and more", "scroll", {}, SIZES["medicine"], "Topic",
                   {"medicine": "Medicine in Britain", "germany": "Weimar and Nazi Germany", "elizabeth": "Early Elizabethan England", "coldwar": "The Cold War"},
                   note="Pick the topic you study at school. Each paper is set out like the real exam for that topic.",
                   topics={"medicine": history_medicine.T, "germany": history_germany.T, "elizabeth": history_elizabeth.T, "coldwar": history_coldwar.T})
