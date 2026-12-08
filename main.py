#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: a frozen egg yolk, grated over the steaming noodles like
parmesan, melting into a golden, custardy gloss. A real chef trick, fresh
past the usual egg / cheese / chili-oil answers, and any home cook can do
it tonight with one egg and a freezer.
"""

import os

ENTRY = (
    "Grate a frozen egg yolk over the steaming noodles so it melts into a "
    "golden, custardy gloss, then finish with scallion oil, crisp garlic "
    "and cracked black pepper."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-180 chars,
    # not only whitespace, in a single sentence. Fail loudly rather than
    # ever writing an entry that cannot be judged.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-180")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
