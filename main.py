"""Sell Ice to a Penguin in One Line — entry program.

The pitch is built in three beats, mirroring how a one-line ad earns its
laugh: a setup that names the penguin's real proposal ritual (a pebble),
an offer that swaps the pebble for this ice, and a payoff that makes the
ice's one flaw — melting — the reason to buy.

Beat 1, the setup and offer: she would accept a pebble, so the bar is
low; this ice is the upgrade. The word "sir" keeps the salesman's voice
and puts the penguin in the scene as the buyer being pitched.
"""

import os

ENTRY_SETUP = "She'd say yes to a pebble, sir — propose with this ice instead: "

# Beat 2, the turn: "ice" carries its jewellery meaning, so a yes gets a
# diamond's sparkle; a no gets the melt. Both outcomes pay off, which is
# what makes the sale feel like it could happen — the buyer risks nothing.
ENTRY_TURN = "diamond sparkle for a yes, and if she says no, it melts. "

# Beat 3, the tag: the melt leaves no evidence, and the rejected suitor's
# only souvenir is the waddle home. The visual lands the second laugh at
# the very end, where a one-liner's payoff belongs.
ENTRY_TAG = "No evidence, just the waddle home."

ENTRY = ENTRY_SETUP + ENTRY_TURN + ENTRY_TAG


def main() -> None:
    # The gate: UTF-8 text of 1 to 199 characters, not only white space,
    # on one line. Refuse to hand in anything outside it.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry is not one line"

    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR stands in
    # for /output when running outside the grader's sandbox.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
