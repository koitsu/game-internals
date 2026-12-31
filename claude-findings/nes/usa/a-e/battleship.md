# Battleship (U)

Battleship (USA).nes

- MD5: d0c1d27728c61cd8903fd924aa824d47
- SHA1: 9d91005d8bbdf62afbab2940a2a9042e9f0522ce
- SHA256: 8efee0da7cf785b6a73d47ab3cad155eb19af1ebe35b5829024a2550411c8afd

## Secrets

### Special codes

Choose **CODE** in the menu, enter the four digits and press **Start**.

- **0914**: special weapons never run out, also for the opponent. You stay in the menu; now start a game or enter the code of a level.
- **0528**: in your turn press **Start**, then **Start** again. After your own map a second one appears, ENEMY GRID, with all the ships of the enemy.
- **1992**: goes to the last screen of the game at once.

Confirmed: tried in the emulator. 0528 was used in a battle. 0914 was accepted; that the weapons never run out comes from reading the code. For 1992 the digits were put in by hand; it showed a ship at night with fireworks and GAME OVER.

### Music test

You need two controllers. In the same menu press **Select** on **controller 2**. Each press plays the next of 6 tunes.

Confirmed: tried in the emulator. (The tune number changed; nobody listened to it.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8000, RESET $8003, IRQ $8006.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$04`/`$05` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Codes: menu at bank 0 $B2F3, entry at $B445 (digits `$0661`-`$0664`), compared at $B4EF with 43 codes at $BFDD. The first 40 are ordinary level codes.
- 0914: `$065A` = 1; $A089 and $A767 then do not lower `$A8`/`$C1`.
- 0528: `$065B` = 1; $9FAA, $A5E7, $A538 draw the ships of list `$0616` and the shots of `$0460`.
- 1992: $8C66, then $8CC2.
- Music: $B3D8 `lda $05; cmp #$20`, tune `$06B1`.

Seen in MesenCE: `$065A` = 1, `$065B` = 1, the night screen, and `$06B1` from 1 to 2.

### Emulator notes (December 2026)

0914 and 0528 were typed with the buttons: `$065A` = 1 and `$065B` = 1. With 0528, Start in the first turn shows SHIP GRID, the next Start ENEMY GRID with four ships, the next Start goes back to the battle.
