#!/usr/bin/env python3
"""Roll a starting anchor for a thin brief.

Usage: python3 anchor.py "dental clinic marrakech whatsapp booking"

Prints a hand anchor, a world anchor lead, an odd-anchor prompt and one
signature-move kind. The roll uses system randomness mixed with the brief
text, so the same brief run twice still diverges, and two different briefs
almost never start from the same place. Anchors are starting points: a real
fact from the product always beats a rolled one.
"""
import argparse
import random
import sys

rng = random.SystemRandom()

HANDS = [
    "one thumb on a moving bus, screen in daylight",
    "at a desk, mouse in hand, second monitor open, in a hurry",
    "standing at a counter, phone in one hand, customer waiting",
    "on a couch at night, low light, half watching TV",
    "walking, glancing down for two seconds at a time",
    "at work wearing gloves or with wet hands nearby",
    "in a waiting room, nervous, checking the time often",
    "at a kitchen table doing bills, calculator beside the phone",
    "in a car passenger seat, connection dropping in and out",
    "at 03:00, tired, doing the one check that cannot wait",
]

WORLDS = {
    ("clinic", "dental", "health", "doctor", "pharmacy", "medical", "dentist"): [
        "appointment cards, white tile, a reception desk bell",
        "a paper register, a wall clock, numbered tickets",
        "gloved hands, steel trays, a light on an arm",
    ],
    ("finance", "bank", "wallet", "money", "remit", "payment", "invoice"): [
        "a stamped receipt, a queue number, a glass counter",
        "a ledger book, columns ruled by hand, a red total line",
        "an exchange-rate board rewritten every morning",
    ],
    ("data", "pipeline", "dashboard", "analytics", "developer", "devops", "log"): [
        "a run log at 03:00, green ticks and one red line",
        "a cron table, a terminal, a blinking cursor",
        "a whiteboard DAG with one box crossed out twice",
    ],
    ("food", "restaurant", "cafe", "coffee", "bakery", "delivery"): [
        "a chalk menu rewritten daily, steam on the pass",
        "a ticket rail, a bell, plates that do not match",
        "flour on the counter, a timer that rings too loud",
    ],
    ("shop", "store", "ecommerce", "market", "booking", "hotel", "travel"): [
        "a shelf edge label, a hand-written price tag",
        "a key rack behind the desk, rooms numbered by hand",
        "a market stall tarp, crates stacked as shelves",
    ],
    ("learn", "course", "school", "education", "quiz", "study"): [
        "a notebook margin full of corrections in red",
        "flashcards held with a rubber band",
        "a classroom board, last lesson half erased",
    ],
    ("fitness", "gym", "sport", "run", "workout", "health tracker"): [
        "a chalked hand, a whiteboard of personal bests",
        "a stopwatch, lane lines, wet footprints",
        "a paper training log, weeks crossed off",
    ],
}
WORLD_DEFAULT = [
    "the paper form this product replaces, filled in by hand",
    "the counter or desk where this service really happens",
    "the tool the user already trusts for this job, worn from use",
]

ODD_PROMPTS = [
    "the exact price, fee or number the user checks first",
    "the channel the users already live on (a chat app, a phone call, cash)",
    "the hour this product matters most, and what happens then",
    "the person who answers when something goes wrong, by name or role",
    "the local word users actually say for the main action",
    "the failure everyone in this field quietly expects",
    "the proof the user demands before paying or trusting",
    "the step competitors hide that this product can show openly",
]

MOVE_KINDS = [
    "layout: break the grid once, where the odd anchor lives",
    "type: set the key number or word in the world's own lettering style",
    "material: one real texture or photo treatment from the world anchor",
    "interaction: the primary action works the way the real-world version does",
    "structure: order sections by the user's day, not by marketing rank",
    "language: name sections with the words the users themselves use",
    "data: show the one live number competitors keep behind a click",
    "time: build one element around the hour this product matters most",
]


def world_for(brief: str):
    low = brief.lower()
    for keys, worlds in WORLDS.items():
        if any(k in low for k in keys):
            return rng.choice(worlds)
    return rng.choice(WORLD_DEFAULT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("brief", nargs="*", help="brief keywords")
    args = ap.parse_args()
    brief = " ".join(args.brief).strip()
    if not brief:
        print("give the brief keywords, for example: anchor.py \"dental clinic booking\"")
        sys.exit(2)
    print(f"brief: {brief}")
    print(f"hand anchor (rolled, replace with a real fact if you have one): {rng.choice(HANDS)}")
    print(f"world anchor lead: {world_for(brief)}")
    print(f"odd anchor to hunt: {rng.choice(ODD_PROMPTS)}")
    print(f"signature move kind: {rng.choice(MOVE_KINDS)}")
    print(f"second move kind: {rng.choice(MOVE_KINDS)}")


if __name__ == "__main__":
    main()
