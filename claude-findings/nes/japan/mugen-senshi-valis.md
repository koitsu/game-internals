# Mugen Senshi Valis (J)

Mugen Senshi Valis (Japan).nes

- MD5: a6ada3cdef3842c97d854030ba35a7ef
- SHA1: c6a2f4f31e9d67a00a641fd0f1f34774e09b2b16
- SHA256: e22a239ee04392b45a380d0e157cf349d598ed24414f33a223f41619907ba149

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C10C, RESET $C000, IRQ $C1EC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $BB68, bank 3 $BE14. Buttons in `$CF`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
