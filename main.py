#!/usr/bin/env python3
"""One-line entry: the funniest excuse for being late to work.

The sponsor caps the line at 160 characters; the gate accepts 1-500
characters of UTF-8 text in entry.txt. The published judge brief asks
for a real App Store description (what the app does first, core benefit
in the first sentence, concrete features, a fresh close inviting a
download), so the winning shape is a hybrid: a store listing for an
excuse app whose quoted sample is itself the late-to-work excuse.

Three original candidates drafted in-session:

1. "I'm 47 minutes late because a wedding rerouted my 6:10 bus, and
   the groom's uncle detained me for breakfast to apologize."
   Rejected: the excuse lands, but it is not an App Store description,
   so it loses judge criterion 1 to any listing on subject.

2. "LateAgain turns one tap into a boss-ready excuse with a
   timestamped alibi - today: 'A wedding rerouted my 6:10 bus; the
   groom's uncle owes me breakfast.'"
   Rejected: clear benefit, but "timestamped alibi" is vague filler
   and there is no closing invitation to download.

3. CHOSEN (below): names the app, the input (47 late minutes), the
   benefit (boss-ready excuse), the speed (9 seconds) and the one
   concrete action (tap 'bus'), then quotes the excuse itself, whose
   last clause twists from reroute to a breakfast debt, and closes
   with the download invitation. Exactly 160 characters.
"""

import os

ENTRY = (
    "Alibi9 turns 47 late minutes into a boss-ready excuse in 9 seconds "
    "\u2014 tap 'bus': 'A wedding rerouted my 6:10 bus; the groom's uncle "
    "owes me breakfast.' Download."
)

MAX_CHARS = 160


def main() -> None:
    # Sponsor cap is 160 characters on one line; keep the file byte-exact
    # (no trailing newline) so the judged text is the line itself.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
