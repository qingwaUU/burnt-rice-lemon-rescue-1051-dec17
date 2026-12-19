#!/usr/bin/env python3
"""Save the burnt rice: a three-step kitchen rescue, no ingredients.

Purely physical: a cold-water bath brakes stored heat, a sacrificial
buffer layer keeps char out of the bowl, and an uncovered rest plus a
damp-towel cover sheds steam and traps the remaining smell. Validates
the entry, writes it (plus newline) to ``entry.txt`` under
``MAKEFUN_OUTPUT_DIR`` (default ``/output``, local ``output/`` fallback),
and prints it with its character count. Stdlib only; no network.
"""

import os
import sys
from pathlib import Path

# The three rescue steps, in order, without their numbering. Numbering
# is added during assembly so the sequence can be validated as data.
STEPS = (
    "Off the heat; pot in shallow cold water, lid ajar, 1 minute. "
    "Never stir—let smoke vent.",
    "Spoon pale top rice into a wide bowl, leaving a finger-thick "
    "layer over char; pick out specks.",
    "Spread thin, fluff, rest uncovered 3 minutes; cover with a "
    "damp towel to trap smell.",
)

# The entry must stay a kitchen technique, not a shopping list: these
# ingredient words may never appear in the assembled text.
FORBIDDEN_WORDS = ("lemon", "bread", "onion", "vinegar")

MIN_LENGTH = 1
MAX_LENGTH = 280
EXPECTED_STEPS = 3


def assemble_entry(steps):
    """Join steps into numbered lines, deterministically."""
    return "\n".join(f"{n}. {step}" for n, step in enumerate(steps, 1))


def validate_entry(entry, steps):
    """Enforce every rule, exiting with a clear message on failure.

    Exactly three steps numbered 1./2./3. in order, 1-280 characters,
    non-empty, and no forbidden ingredient/shopping word.
    """
    if len(steps) != EXPECTED_STEPS:
        raise SystemExit(f"validation failed: expected {EXPECTED_STEPS} steps, found {len(steps)}")
    if not entry.strip():
        raise SystemExit("validation failed: entry text is empty")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise SystemExit(f"validation failed: {len(entry)} characters, must be {MIN_LENGTH}-{MAX_LENGTH}")
    lines = entry.split("\n")
    if len(lines) != EXPECTED_STEPS:
        raise SystemExit(f"validation failed: {len(lines)} lines, expected {EXPECTED_STEPS}")
    for number, line in enumerate(lines, start=1):
        prefix = f"{number}. "
        if not line.startswith(prefix) or not line[len(prefix):].strip():
            raise SystemExit(f"validation failed: line {number} must be {prefix!r} plus text")
    for word in FORBIDDEN_WORDS:
        if word in entry.lower():
            raise SystemExit(f"validation failed: forbidden ingredient word {word!r} present")


def preferred_output_dir():
    """``MAKEFUN_OUTPUT_DIR`` if set and non-empty, else ``/output``."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def fallback_output_dir():
    """Local ``output/`` directory beside this script."""
    return Path(__file__).resolve().parent / "output"


def write_entry(entry):
    """Write entry plus trailing newline; return the path used.

    Creates the preferred directory as needed; if it is unwritable,
    falls back to the local directory instead of failing the run.
    """
    payload = entry + "\n"
    for directory in (preferred_output_dir(), fallback_output_dir()):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(payload, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output directory")


def main():
    """Assemble, validate, write, and report the entry."""
    entry = assemble_entry(STEPS)
    validate_entry(entry, STEPS)
    target = write_entry(entry)
    print(entry)
    print(f"({len(entry)} characters, written to {target})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
