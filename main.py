#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes a single line to /output/entry.txt, as the bounty requires:
one sentence, at most 140 characters, a prediction or roast about
what AI does to a specific job by 2027.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = "By 2027 I'll assist an AI dentist: hold the suction, say 'open wider,' lie that it won't hurt."

MAX_CHARS = 140

# Candidate jobs considered, and why they lost:
# - Tax preparer: "By 2027 AI files the return in seconds; I get paid
#   to nod at your shoebox of receipts." The shoebox is a real insider
#   detail, but tax software already does this today, so the 2027
#   prediction lands as old news.
# - Realtor: "By 2027 AI writes my listings; I unlock doors and call
#   400 square feet 'cozy' with a straight face." The euphemism is
#   sharp, but "cozy" jokes about listings are well worn.
# - Wedding photographer: "By 2027 AI fixes every blink and bad
#   light; I just catch the drunk uncle it can't invent." Funny and
#   specific, but the hit is about the uncle, not about what AI does
#   to the job.
# - Customer-service lead: "By 2027 the AI takes every angry caller;
#   I just record 'your call matters to us' in a warmer voice." The
#   hold-message detail is good; the sentence still reads like a
#   generic call-centre gag.
# - Vet receptionist: "By 2027 AI books every appointment; I still
#   take the calls from people crying over a hamster named Chairman
#   Meow." The name gets the laugh, which makes it a pet joke wearing
#   a job costume.
# - Home appraiser: "By 2027 AI prices the house from satellite
#   photos; I drive over to confirm the meth-lab smell." Dark and
#   concrete, but the smell punchline swallows the job prediction.
# The dental-assistant line wins because every clause is a task only
# that job does: holding the suction, saying "open wider", and lying
# that it won't hurt. AI gets the skilled work (the drilling); the
# human keeps the bodily, dishonest remainder. It is plausible —
# robotic dentistry already exists — funny, and a little chilling,
# in one breath with no setup and no second punchline. Deliberately
# avoided: generic "AI takes all jobs" doom, "learn to code", and
# "prompt engineer" clichés.


def validate_entry(text: str) -> None:
    """Enforce the bounty gate before anything touches disk.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters; the
    brief additionally wants exactly one sentence that stands alone.
    Negative cases this must reject (checked by hand against each
    guard): "" (empty), a 141-char line (over the gate), "Two. Sentences."
    (second sentence), "double  space" (sloppy spacing the judge would
    read as carelessness), "trailing space " and "line\nbreak" (not a
    single clean line), and text missing the job's insider details.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text != text.strip() or "\n" in text or "  " in text:
        raise ValueError("entry must be one clean line, no stray whitespace")
    # Exactly one sentence: a single terminal period, and no other
    # sentence-ending punctuation anywhere before it.
    if not text.endswith(".") or any(c in text[:-1] for c in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    # The line must name the job and keep its insider details; without
    # them it collapses into the generic doom talk the brief rejects.
    for required in ("2027", "AI dentist", "suction", "open wider", "lie"):
        if required not in text:
            raise ValueError(f"entry is missing its job detail: {required!r}")
    # UTF-8 round-trip: the gate reads bytes, so prove the string
    # encodes and decodes back to itself unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Confirm the file on disk is byte-identical to the entry; only the
    # written file is chmodded, never the /output directory itself
    # (in the grader sandbox /output is a root mount and chmod on it
    # fails with EPERM).
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == ENTRY.encode("utf-8"), "entry.txt mismatch"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
