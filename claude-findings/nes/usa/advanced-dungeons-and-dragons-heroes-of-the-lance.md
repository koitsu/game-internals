# Advanced Dungeons & Dragons - Heroes of the Lance (U)

Advanced Dungeons & Dragons - Heroes of the Lance (USA).nes

- MD5: 4820e72508975d220c200b8b38fd87f4
- SHA1: 18801ba279f5dc97218a4aea49d426ed5cc38fed
- SHA256: 305a3ca405a84a3400fcfc5ccb72a652d6d8bb6232ec8d62b3ce6a9fd9c12847

## Secrets

No secret button code that works was found.

A developer mode on controller 2 (choose the map to start in, walk over pits) is still in the game, but it is switched off, and no buttons can turn it on. It worked in the emulator only after the game itself was changed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C06B, RESET $C000, IRQ $C063.

Status: **from code; the developer mode was run in MesenCE by changing `$FFDF` in memory.**

Pad routine: the controllers are read at bank 7 $C136. `$C5` (pad 1), `$C7` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes, but a developer mode that is switched off

One byte of the program, **`$FFDF`**, switches a developer mode on controller 2. It is $01 in this cartridge and the mode needs $00, so **no buttons can reach it**.
Someone who changes that byte in a copy would get:

| Where | Controller 2 | What it does |
|---|---|---|
| GAME START / LOAD GAME menu ($9926-$992B, bank 5) | hold Down, press A or B | show "MAP No." and choose the map to start in, 00 to 52 in hexadecimal (`$3E`). A adds 1, B adds 10 |
| in play ($DB66) | hold A | walk over pits: the check at $DB73 that makes the heroes fall is skipped |
| in play ($C617) | hold A | show four digits on the second portrait: the position in the map (`$62`) and the map number (`$3E`), drawn by $8060 in bank 3 |

In the normal game controller 2 does nothing special.

Seen in MesenCE, with $00 written to `$FFDF` in the emulator's memory: "MAP No. 21H" started the game in another place, in the middle of a fight. In the first room, holding A on controller 2
showed 0000, and Goldmoon walked over the pit to the right; the digits then said 0500. Without A two heroes fell in and died. With the byte unchanged neither the menu nor A did anything.

### Reset

No signature in RAM and no reset trick.
