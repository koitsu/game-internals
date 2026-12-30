# Cosmic Wars (J)

Cosmic Wars (Japan).nes

- MD5: 5a08942ca771d90290a79831b21e690c
- SHA1: 387669e5666164f93f6051f7f063dfe693f4bb7a
- SHA256: 24b2da17404659b009a76575c12d74d4fb9b66848b302508cdccadb9bd1db111

## Secrets

### See the ending

1. On the title menu (NEW GAME, CONTINUE) hold **A + B + Select + Up + Right** and press **Start**.
2. The scene that comes after all stages is shown.

Confirmed: tried in the emulator.

### 20 of every unit

While you set up a new game hold exactly **B + Select + Start + Down** on controller 1. Every number of units becomes 20, for both sides. It also works on the screen after CONTINUE.

Not tried yet: this comes from reading the game's code.

### Another set of enemies

While you set up a new game hold **A** or **B**, or **A + B**, on controller 2 until the set-up is over. The enemies are then those of a game that was already finished once (A or B) or twice (A + B).

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C88E, RESET $FFD1, IRQ $C8F0.

Status: **from code; run in MesenCE.**

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 1 $94E7: `$F7` = $F9 goes to game state `$20` = $0A, the same as after the last stage (bank 3 $86AB).
- Bank 5 $829B: `$F7` = $74 fills `$69A0`-`$69BF` with $14.
- Bank 5 $828C: controller 2 sets `$69D3`, the number of finished games, which changes the units (bank 7 $D994).

Seen in MesenCE (26 December 2026): `$20` = $0A and pictures of a space battle came.
