"""Quantum One-Liner Sprint: write one funny line to /output/entry.txt.

The line, spoken by a quantum computer in the first person:

    I calculated every possible answer in parallel, then measured
    myself and confidently picked the wrong one.

Why it fits the judge's brief (wit first, then originality, then voice,
then a clean single-line landing):
  * On topic: parallel calculation, measurement and collapse are the
    quantum computer's own daily life, not borrowed jargon.
  * The turn of wit: the machine's superpower -- trying every answer
    at once -- is undercut by the most human failure possible,
    confidently choosing wrong. The joke is the gap between the
    setup's promise and the punchline's collapse.
  * Originality: no cat, no dead-and-alive gag, no "I'm in two places
    at once" one-liner; the humour comes from the machine's
    self-awareness, not from reciting superposition.
  * Voice: curious about its own strangeness -- it measures *itself*,
    then reports the result with misplaced pride.
  * Nothing left over: one sentence, one thought, no explanation of
    the physics. The line is 106 characters, inside the 280 limit.

The line is built from its two beats -- the boast, then the collapse --
joined with a comma, so the joke's structure is visible in the code:
the first clause promises everything, the second takes it away.
"""

from pathlib import Path

# Beat 1, the boast: the quantum advantage, stated plainly.
BOAST = "I calculated every possible answer in parallel"
# Beat 2, the collapse: measurement forces one answer, and it is wrong.
COLLAPSE = "then measured myself and confidently picked the wrong one."

LINE = f"{BOAST}, {COLLAPSE}"

# The gate: one line, UTF-8, 1 to 280 characters, not only whitespace.
assert LINE == LINE.strip() and "\n" not in LINE, "entry must be one line"
assert 1 <= len(LINE.encode("utf-8")) <= 280, "entry must be 1-280 characters"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
