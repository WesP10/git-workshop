"""Pod launch control for the Cornell Hyperloop Git workshop.

Run from inside the git-workshop folder:

    python launch.py            # show the status board, launch if ready
    python launch.py --fast     # same, without the countdown delay

The pod launches only when every crew card in crew/ is filled in.
You do not need to edit this file.
"""

import importlib
import pathlib
import sys
import time

import check_telemetry
import pod_config

REQUIRED = ["GITHUB", "SUBTEAM", "CALLSIGN", "FUN_FACT"]
WIDTH = 66


def load_crew():
    """Import every crew card in crew/ and return them sorted by seat."""
    crew_dir = pathlib.Path(__file__).parent / "crew"
    cards = []
    for path in sorted(crew_dir.glob("*.py")):
        if path.name.startswith("_"):
            continue
        cards.append(importlib.import_module("crew." + path.stem))
    return sorted(cards, key=lambda card: getattr(card, "SEAT", 99))


def problems(card):
    """Return a list of what still needs fixing on one crew card."""
    found = []
    for field in REQUIRED:
        value = getattr(card, field, None)
        if not isinstance(value, str) or not value.strip() or "TODO" in value:
            found.append(field)
    subteam = getattr(card, "SUBTEAM", "")
    if "SUBTEAM" not in found and str(subteam).strip().lower() not in ("ecc", "power"):
        found.append('SUBTEAM must be "ECC" or "Power"')
    callsign = getattr(card, "CALLSIGN", "")
    if "CALLSIGN" not in found and len(callsign) > 16:
        found.append("CALLSIGN is over 16 characters")
    return found


def line(char="="):
    print(char * WIDTH)


def show_board(cards):
    line()
    print("  CORNELL HYPERLOOP  |  POD LAUNCH CONTROL")
    print("  Pod name: %s" % pod_config.POD_NAME)
    line()
    print("  %-5s %-17s %-17s %s" % ("SEAT", "CREW", "CALLSIGN", "STATUS"))
    line("-")
    ready = 0
    for card in cards:
        todo = problems(card)
        callsign = getattr(card, "CALLSIGN", "TODO")
        if "CALLSIGN" in todo:
            callsign = "---"
        if todo:
            status = "WAITING"
        else:
            status = "READY"
            ready += 1
        print("  %-5s %-17s %-17s %s" % (getattr(card, "SEAT", "?"), card.NAME, callsign, status))
        if todo:
            print("        still to fix: %s" % ", ".join(todo))
    line("-")
    return ready


def show_systems():
    results = check_telemetry.run_checks()
    passing = sum(1 for _, _, passed in results if passed)
    print("  Bonus systems check: %d of %d telemetry functions passing" % (passing, len(results)))
    print("  (details: python check_telemetry.py)")
    return passing == len(results)


def launch(cards, fast, all_systems):
    print()
    print("  All %d crew members are READY. Starting countdown." % len(cards))
    print()
    for count in (3, 2, 1):
        print("    T-minus %d ..." % count)
        if not fast:
            time.sleep(1)
    print()
    print("  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("                              ______________________")
    print("    = = = = = = = = = = =    /  o    o    o    o    \\___")
    print("   = = = = = = = = = = = =  |  %-22s    __>" % pod_config.POD_NAME[:22])
    print("    = = = = = = = = = = =    \\______________________/")
    print("  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print()
    top_speed = 400 if all_systems else 250
    print("  LIFTOFF! %s is cruising at %d mph." % (pod_config.POD_NAME, top_speed))
    if not all_systems:
        print("  (Fix all four telemetry bugs to unlock the full 400 mph.)")
    print()
    print("  Crew manifest:")
    for card in cards:
        print('    %s "%s" (%s, @%s)' % (card.NAME, card.CALLSIGN, card.SUBTEAM, card.GITHUB))
        print("      %s" % card.FUN_FACT)
    print()
    print("  Welcome to the team.")
    print()


def main():
    fast = "--fast" in sys.argv
    cards = load_crew()
    print()
    ready = show_board(cards)
    all_systems = show_systems()
    line()
    if cards and ready == len(cards):
        launch(cards, fast, all_systems)
    else:
        print()
        print("  LAUNCH ON HOLD: %d of %d crew ready." % (ready, len(cards)))
        print("  Fill in your crew card, merge your pull request, then run")
        print("  `git checkout main` and `git pull` to pick up everyone else.")
        print()


if __name__ == "__main__":
    main()
