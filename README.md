# Hanabi Judge

A debrief helper for H-Group Hanabi conventions. Live at https://gdrutz-blip.github.io/hanabi/

## Debrief a game

1. Paste a hanab.live replay link (like `hanab.live/replay/1234567`) or just the game number, and press Load. Or open "My recent games": type your hanab.live name, open your history, copy the whole page (Ctrl+A, Ctrl+C), paste it in, and pick a game. hanab.live doesn't let other sites fetch your game list, so the paste is the only way.
2. The summary shows the score and every flagged moment (misplays, lost critical cards, cards touched twice, nice blind-plays). Tap one to jump there.
3. Step with ◀ ▶ or the arrow keys. On a desktop screen the board and hands, "What happened here" and the list of flagged moments sit side by side, so you can step turn by turn without scrolling. "What happened here" gives a quick read of each clue (play, save, finesse, prompt, bluff, double bluff…) with the rule cited. If you disagree, press **🙋 I disagree**: it starts a question to the judge with that turn and the coach's read filled in.
4. "Copy link to this turn" makes a link that opens the game at that turn.

If hanab.live won't let the page fetch a game, open `hanab.live/export/NUMBER`, copy the whole page and paste it under "Paste a game instead". No variants yet.

"Get a ruling" asks Claude live only in the copy published inside Claude. On GitHub Pages the button copies a ready-made question (situation plus the cited rule sections) to paste into any Claude chat.

## Chop moves

Up to your level, the debrief tracks the common chop moves: Trash Chop Move and 5's Chop Move (level 4), Tempo Clue Chop Move (level 6), and Scream and Shout Discards (level 7). Chop-moved cards get a white edge and "cm" under them, the chop label skips them, and clue focus treats them as already clued. If a player wrote "cm" on a card in the game, discarding past it isn't flagged. Order Chop Moves and the higher-level ones aren't tracked.

## Coach's marks and hypotheticals

Each turn, the debrief shows the coach's own marks as they change ("Coach's marks this turn"), like notes on hanab.live: **cm** chop-moved, **f** should blind-play (from a finesse), **kt** known trash. Players' real notes (📝) come from hanab.live, which only keeps them as they stood at the end of the game.

**🧪 Try a different move** starts a hypothetical line from the turn you're on: play, discard or clue for whoever is to act, see the coach's read, undo, and go back to the real game. A move made after stepping back replaces the moves after it.

## My habits

Type your hanab.live name, open your history with the link, copy the whole page, paste it in and press **Check my last 10 games**. It loads your last 10 No Variant games from the paste, counts what got flagged on your own moves (up to your level), and links each one to its rule's yes and no examples and to the turns where it happened. It's a rough guide.

## My level

Pick your level in the bar under the tabs (it remembers it). Rule chips and flags above that level are hidden in a debrief, and Levels and Rule book searches show only rules up to your level, with a button to show the higher ones. You can still pick a higher level in Levels or Rule book to look ahead.

## Levels

Pick a level to see each rule with a YES example (the rule applies) and a NO example (it looks similar but doesn't apply), plus a "watch out" line. "Quiz me" hides the answers.

## Files

- `rules.json`: rule sections from the H-Group docs. `build.py` rebuilds it from a checkout of hanabi/hanabi.github.io.
- `levels.json`: the yes and no examples, one entry per rule section id (`yes`/`no` have `text`, `call` and an optional `board`; card tokens are `x`, `r1`…`p5`, `*` for clued, `!` for the card that matters).

## Credit and licence

`rules.json` (rule text and example diagrams) is adapted from the [H-Group documentation](https://hanabi.github.io) ([source](https://github.com/hanabi/hanabi.github.io)), used under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: split into sections and converted to JSON. `levels.json` is written from those rules (simplified examples, not quotes). Both files are shared under the same licence.
