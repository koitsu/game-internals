# Maharaja (J)

Maharaja (Japan).nes

- MD5: f671afa642a6e90388858169981a9547
- SHA1: 0343d1dc5312babf863dfb5ac372d5f504099e0b
- SHA256: 667d6816d8f9b92453a879086a38c32790d2a119da38d3f0be90ddb2a535a2b1

## Secrets

### The name うえき ひとし!

1. On the title screen press **A 3 times**, **Right 8 times** and **Select at least once**. Then press **Start**.
2. Start a new game and type the name **うえき ひとし!** (the space is the 0 in the list). うえきひとし is the name of a Japanese comedian.
3. Press **Start** to end the name.

The game notices it: it stores how many times you pressed Select. But no place was found that uses this number, so it seems to do nothing more.

Confirmed: tried in the emulator. The number was stored; the beginning of the game looked as always.

## Technical details

Mapper 68, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **read in the code; tried in MesenCE.**

Buttons: `$0376` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Title screen, bank 7 $E871: `$40` counts A, `$41` counts Right, `$42` counts Select.
- $E71C, when Start ends the name: the 8 letters at `$0600` must be 82 83 86 10 9A 93 8B C5 ($E755), `$40` = 3, `$41` = 8 and `$42` not 0. Then `$06BB` = `$42`, `$037A` = 8 (a sound).
- `$06BB` is cleared at $E71E. No code that reads it was found.

### Seen in MesenCE

`$40` = 3, `$41` = 8, `$42` = 1 and after the name `$06BB` = 01.
