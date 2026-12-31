# Captain Tsubasa II - Super Striker (J)

Captain Tsubasa II - Super Striker (Japan).nes

- MD5: bfa2a7c745841c51527430f231f27a26
- SHA1: 49bb04a2165f80d1eb936b259e68cb9cf2b57143
- SHA256: bf5038afe4c9df1c1c7eff0bc74a12f3cd8ed994b9aab92617d066d9d10ad746

## Secrets

### Sound test

1. On the title menu (KICK OFF, CONTINUE) hold **A + B** and press **Start**.
2. SOUND 00 appears. **Up** and **Down** choose the number, **A** plays, **B** stops, **Start** leaves.

Confirmed in the emulator: SOUND 00 appears. The buttons in it come from reading the game's code.

### Four hidden scenes

When the text named below waits for **A**, hold **B + Down** instead. Another scene is shown, then the story goes on.

| When | What you see |
|---|---|
| opening, after the text that a new fight has begun | Brazil three years ago |
| after winning the Rio Cup | Mighty Bomb Jack, from another game of the same maker, comes to celebrate |
| after the high school final, at the cheers | a funny scene with a boy who jumps too high |
| before the last match, at "five minutes to kick-off" | Schneider and Tsubasa talk about the Tecmo Hotline |

In the opening the text is the one that comes after "three years later": Tsubasa has joined Sao Paulo and a new fight has begun.

Confirmed for the first scene: tried in the emulator from the start of the game. Mostly confirmed for the other three: they were seen in the emulator, but nobody played that far; the place in the story was set by hand. The texts were translated from the game, so the descriptions may not be exact.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C500, RESET $FFF0, IRQ $C506.

Status: **from code; the sound test and all four scenes were run in MesenCE, three scenes with help.**

Buttons: `$1C` held, `$1E` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Sound test: bank 0 $80D4, `$1C` and $C0 = $C0, then $A209.
- Scenes: bank 0 $874C, `$1C` and $44 = $44 leads to $876E, which calls another script. The waiting texts are at 3:03CF, 3:0F2F, 3:17AE and 4:1FDA (8K bank and place in the bank).

### Emulator notes

- 26 December 2026: A + B + Start showed SOUND 00.
- Opening (3:03CF): nothing set by hand. $874C runs when the text is complete; B + Down reached $876E and the scene in Brazil followed.
- Rio Cup (3:0F2F) and high school final (3:17AE): the text pointer `$4D`/`$4E` was moved by hand to the start of these texts ($AF00, $B745) during the opening. The text ran, waited at the right place, and B + Down gave the scene.
- Last match (4:1FDA): only the scene was seen. The number of the scene in the opening text (PRG $63D1, 5) was changed to 4 in the emulator's memory. Tsubasa and Schneider talk. The waiting text itself was not run.
