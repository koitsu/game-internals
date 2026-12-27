# Dragon Buster (J)

Dragon Buster (Japan).nes

- MD5: abaf39f90c13bda0d7eb1e5e2c79230c
- SHA1: 07ac999e903c98ade44b7b2dcb7ba6fe62bc090c
- SHA256: 4e4ebd94cdd6d635c383ff8eebe78b57c3ee74a72000941144a705f239d2f8fc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 95, 8x16K PRG, 4x8K CHR. NMI $FB57, RESET $C000, IRQ $FC7D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F88D, bank 7 $FE21. Buttons in `$19`, `$1B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $F920: "D.BUSTER"
