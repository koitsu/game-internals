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

While you set up a new game hold exactly **B + Select + Start + Down** on controller 1. Every number of units becomes 20, for both sides. The units wait in the dock. It also works on the screen after CONTINUE.

Confirmed for a new game: tried in the emulator, and the dock showed 20 of each unit. After CONTINUE it was not tried.

### A harder start

While you set up a new game hold **A** or **B**, or **A + B**, on controller 2 until the set-up is over. The game then begins as if you had already finished it once (A or B) or twice (A + B): you own only 1 planet instead of 12 and have about half the money. After one finished game the enemy has 12 of the 24 planets, after two it has all the other 23.

Confirmed: tried in the emulator. The map showed these numbers.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C88E, RESET $FFD1, IRQ $C8F0.

Status: **from code; run in MesenCE.**

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 1 $94E7: `$F7` = $F9 goes to game state `$20` = $0A, the same as after the last stage (bank 3 $86AB).
- Bank 5 $829B: `$F7` = $74 fills `$69A0`-`$69BF` with $14.
- Bank 5 $828C: controller 2 sets `$69D3`, the number of finished games, which changes who owns the planets at the start (bank 7 $D994, table `$6C00`).

Seen in MesenCE (26 December 2026): `$20` = $0A and pictures of a space battle came.

Seen in MesenCE (30 December 2026): with $74 held on the set-up screen `$69A0`-`$69BF` = $14, and the list of the dock shows 20 for every unit; without it they are 0. With A, or A + B, held on controller 2 while ALL RIGHT? is chosen, `$69D3` = 1 or 2; without them 0. The map then shows (neutral, own, enemy planets; money): 0, 12, 12; 20800 without buttons, 11, 1, 12; 10900 with A, and 0, 1, 23; 10900 with A + B.
