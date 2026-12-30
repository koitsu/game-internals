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
| after winning the Rio Cup | a guest at the celebration |
| after the high school final, at the cheers | a funny scene with a boy who jumps too high |
| before the last match, at "five minutes to kick-off" | Schneider and Tsubasa talk about the Tecmo Hotline |

Not tried yet: this comes from reading the game's code. The texts were translated from the game, so the descriptions may not be exact.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C500, RESET $FFF0, IRQ $C506.

Status: **from code; run in MesenCE.**

Buttons: `$1C` held, `$1E` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Sound test: bank 0 $80D4, `$1C` and $C0 = $C0, then $A209.
- Scenes: bank 0 $874C, `$1C` and $44 = $44 leads to $876E, which calls another script. The waiting texts are at 3:03CF, 3:0F2F, 3:17AE and 4:1FDA (8K bank and place in the bank).

Seen in MesenCE (26 December 2026): A + B + Start showed SOUND 00.
