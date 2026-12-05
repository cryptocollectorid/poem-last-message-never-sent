#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes one original poem, in English, about the last message the writer
never sent, to /output/entry.txt.

Fully deterministic: the poem is hardcoded, with no randomness, no time,
and no network. Running this program twice produces byte-identical output.
"""

import os

POEM = """2:04 a.m.

The cursor blinks where your name used to be.
I typed it all once — the whole small truth of it —
how the rain came down the night you left
and the kettle kept boiling for two.

My thumb hovered, then chose the quieter thing:
delete, delete, until the screen was clean
as a kitchen after everyone has gone home.

Now the phone remembers what I can't.
It offers your name when I type the first letter,
patient as a dog at a door that never opens.

Somewhere between sent and never was,
the message lives — a lit room, a held breath,
with no one left inside to turn it off.

If you ever wonder what I meant to say:
the light is still on. The door is still unlocked.
I just never learned how to knock.
"""


def main() -> None:
    # Determinism: POEM is a fixed literal — no randomness, no clock,
    # no network — so every run writes byte-identical output. The gate
    # below enforces the bounty limit (1-1000 chars) at runtime and
    # fails loudly instead of writing an out-of-spec entry.
    if not 1 <= len(POEM) <= 1000:
        raise SystemExit(f"poem length {len(POEM)} outside 1-1000 chars")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
