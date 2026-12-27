# NES Open Tournament Golf (U)

NES Open Tournament Golf (USA).nes

- MD5: 470b2ca8693a3b96cbca32a189853fd8
- SHA1: 53b47f2b68c353afbc822baee0a9172eb16e38af
- SHA256: d32010cdef7e07a4b23201b92576c06499992ae55a2c048d4ff2396ad8b12575

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2BF, RESET $FFF3, IRQ $CD73.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D127. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
