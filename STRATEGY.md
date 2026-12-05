# Strategy

## The entry

One original free-verse poem in English about the last message the writer
never sent. The poem is hardcoded in `main.py` and written unchanged to
`/output/entry.txt` — fully deterministic, no randomness, no time, no
network, no extra files.

## The angle

A single concrete scene instead of a general lament: 2:04 a.m., a cursor
blinking where a name used to be, a thumb hovering over delete. The poem
turns on one fresh image — the phone remembering what the writer doesn't,
offering the name back at the first letter, "patient as a dog at a door
that never opens" — and ends on a quieter turn than the expected apology:
the light is still on, the door is still unlocked, the writer simply never
learned how to knock.

## What we avoided

- Stating the theme plainly ("words left unsaid", "unsent letters") — the
  feeling is carried by the scene instead.
- Explaining the message — the poem never says what the message was, only
  what it cost not to send it.
- Length for its own sake — 710 characters, well inside the 1000-character
  gate, so every line has to earn its place.

## Verification

Run `python3 main.py` twice into separate output directories and compare:
the outputs are byte-identical, valid UTF-8, 1–1000 characters, and no
other files are created.
