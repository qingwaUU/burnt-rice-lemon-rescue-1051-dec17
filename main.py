"""Cold Brake, Shallow Spoon, Open Vent — a burnt-rice rescue.

Attempt 2 for "Save the Burnt Rice: A Three-Step Kitchen Rescue".
Attempt 1 (lemon juice, damp-towel steam rest) placed 5208 of 5531 in
round 1, so this version changes mechanism, not just wording:

1. Arrest the scorch. Turning the burner off is not enough: the pot's
   stored heat keeps cooking the bottom and pushing smoke upward into
   the layer worth saving. Standing the pot on a cold, soaked towel
   brakes that carryover heat, and taking the lid off lets the smoky
   steam leave instead of condensing back onto the rice. No stirring —
   one stir drags bitter, charred grains through the whole pot.

2. Separate at a sensory stop-line. The burnt flavour lives in the
   scorched bottom and the smoke-soaked grains just above it. Spooning
   only the pale top rice, shallowly, and stopping at the first tan or
   smoky-smelling grains keeps charred bits out far more reliably than
   guessing a depth. Never scrape: the crust stays in the pot.

3. Vent, do not steam. Covering rescued rice traps the very steam and
   smoke you are trying to lose and turns the grains mushy. Spread thin
   and uncovered in the wide, warm bowl, surface area lets steam and
   smoke escape for two minutes while the warm bowl keeps the rice at
   serving temperature; the grains firm up separate and fluffy, then a
   gentle fluff with the spoon's edge and it is ready to serve.

Every tool named — towel, lid, spoon, bowl, stove heat — is already in
the kitchen. No ingredient is added, so the saved rice still tastes
like rice.

The program is pure standard library and deterministic: it validates
the entry (1-280 characters, exactly three numbered steps in order)
and writes it to entry.txt under MAKEFUN_OUTPUT_DIR (default /output,
falling back to a local output/ directory if that is unwritable).
"""

import os

ENTRY = (
    "1. Off the heat now: stand the pot on a cold, soaked towel, lid off; "
    "do not stir. "
    "2. Spoon only the pale top rice into a wide, warm bowl, stopping at the "
    "first tan, smoky grains; never scrape. "
    "3. Spread it thin, uncovered, 2 minutes to vent steam and smoke; "
    "fluff and serve."
)


def validate(entry):
    """Assert the gate: 1-280 chars, three numbered steps in order."""
    assert 1 <= len(entry) <= 280, "entry length %d outside 1..280" % len(entry)
    assert entry.strip(), "entry must not be only white space"
    positions = []
    for marker in ("1. ", "2. ", "3. "):
        assert entry.count(marker) == 1, "marker %r must appear once" % marker
        positions.append(entry.index(marker))
    assert positions == sorted(positions), "steps must run 1, 2, 3 in order"
    assert entry.startswith("1. "), "entry must start with step 1"


def output_dir():
    """Return the directory entry.txt should be written to."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY), "characters; gate is 1-280")


if __name__ == "__main__":
    main()
