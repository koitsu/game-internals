# Binary Land (J)

Binary Land (Japan).nes

- MD5: 4bf7d60f00d2b519c8771ce4e69d4c69
- SHA1: c63e9eeb109260e7007efc3f80df5785526df6d9
- SHA256: 7b0834b17924fc6ddff86612860755d4816d50b2ffe9bc344cd9e79d0015f11f

## Secrets

### Play as Kiku and Megu

The couple gets other names: KIKU and MEGU instead of GURIN and MALON. The title also shows the line LOVE STORY.

1. Hold **A + B** on both controllers. Do this before you switch on.
2. Switch the console on, or press **Reset**, while you hold them.

In the first round of the game no other difference was seen.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C06F, RESET $C000, IRQ $C0A7.

Status: **from code; the other names were run in MesenCE.**

Pad routine: the controllers are read at $C088. `$10`/`$11` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: other names for the couple

**Hold A+B on both controllers while you switch on or press Reset** ($C46B).

`$22` stays set. The title then uses another text ($DFBB, $E0DA): the couple is called **KIKU** and **MEGU** instead of
**GURIN** and **MALON**, and there is a line LOVE STORY. In the game one extra sprite is drawn with the player ($D78A,
tile $8A or $CA).

If the buttons are not held, `$22` is set back to 0.

Seen in MesenCE: the title shows KIKU., MEGU. and LOVE STORY. The buttons are read right at the start, so hold them before you switch on. In the
first round I saw no difference.
