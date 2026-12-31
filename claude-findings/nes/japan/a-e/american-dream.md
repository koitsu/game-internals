# American Dream (J)

American Dream (Japan).nes

- MD5: c55479b01bc23d24431d5d03d38ddeb9
- SHA1: c4e75c7e9af4053ef954ff6a9d8e1cd9e6d98ff0
- SHA256: 3c8d11aa4ab530673c42d3fe404c25751415ee6248c99ded2043f2ee5a01f01d

## Secrets

### Password COCONUTS

1. Choose GAME MODE, then CONTINUE. In the password screen (SECRET NUMBER, 40 letters; **Up** and **Down** change the letter, **Right** goes on) put **COCONUTS** in the last 8 places. The other letters can stay **A**. A new game begins.
2. From now on hold **Select**:
   - at the slot machine: the same picture on all reels
   - in another gambling game: always the same result
   - on the map: you walk through walls and over water, and nothing stops you (Select first opens the page DREAM BANK; keep Select held and close the page with **A**)

Confirmed: tried in the emulator with the password and the map. The slot machine and the other gambling game come from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C1DE, IRQ $C1DE.

Status: **from code; the password and walking on the map were run in MesenCE.**

Buttons: `$2E` held, `$2D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 5 $91F1 compares `$0568`-`$056F` with $9209 and raises `$B9`. With `$B9` set, Select is tested at bank 1 $903F (slot machine), $AB3F (result 0), $AF4E (one more game, not followed) and $C3F8 (map: walls, doors, events, random fights).

### Emulator notes (December 2026)

The password was entered with the buttons (`$0568`-`$056F` = 02 0E 02 0E 0D 14 13 12): `$B9` = 1 and a new game starts. In Brooklyn, Down stops at the shore of the lake without Select; with Select held the player walks on into the water.
