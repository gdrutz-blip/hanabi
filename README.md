# Hanabi Judge

A debrief helper for H-Group Hanabi conventions: replay a hanab.live game or set up a hand, try advanced rules, and browse the rule book.

"Get a ruling" asks Claude, so it only works in the copy published inside Claude, not on GitHub Pages.

`build.py` rebuilds `rules.json` from a checkout of hanabi/hanabi.github.io.

## Credit and licence

`rules.json` (rule text and example diagrams) is adapted from the [H-Group documentation](https://hanabi.github.io) ([source](https://github.com/hanabi/hanabi.github.io)), used under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: split into sections and converted to JSON. `rules.json` is shared under the same licence.
