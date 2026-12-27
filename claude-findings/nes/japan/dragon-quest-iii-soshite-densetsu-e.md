# Dragon Quest III - Soshite Densetsu e... (J)

Dragon Quest III - Soshite Densetsu e... (Japan) (Rev 1).nes

- MD5: f0358f1b35ac5e43d0366b9a45f7ff3a
- SHA1: ab614c7184f5ab4202341adacd43f8620ae019e5
- SHA256: 59adeef8b7687023c9e64d33906c078ce50e891c7a3823af3eead3b3c58d3244

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C955, RESET $FFD8, IRQ $EF20.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $BE5A, bank 15 $CB38. Buttons in `$14`, `$06`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $B5C0: "MANABU YAMAN"
