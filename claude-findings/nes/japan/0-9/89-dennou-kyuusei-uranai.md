# '89 Dennou Kyuusei Uranai (J)

'89 Dennou Kyuusei Uranai (Japan).nes

- MD5: 44091221ff27af8f274f210dec670bb1
- SHA1: b4cbebec2a49f8bf5454a39424dff567c50d901c
- SHA256: e528c956eab225ad74b83d0eae2f280de8e4849e0341cf1d081b2b1ba5d787b3

## Secrets

There is one secret, on the title screen. The parts of the game's code that check the buttons were read, and no other code was found.

### Names of the makers

1. On the title screen (PUSH START) press **A and B** together.
2. Pages with the names of the people who made the game appear.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF60, IRQ $C003.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C225. held `$32` (pad 1) / `$33` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: names of the makers

**On the title screen press A+B together** ($C394 compares with exactly $C0, then $E500 shows the names). Start leaves the title the normal way, after a short fade ($C3AC).

There is no other code: there is no table of buttons and no counter of correct presses. Controller 2 is read but never used.

### Reset

No reset trick.

Seen in MesenCE (26 December 2026): on the title screen (PUSH START) A + B opened pages with names, first 制作 (production), then the music producer, the character designer, special thanks and Jingūkan-Polaris. Without the buttons the title simply stays.
