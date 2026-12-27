# Wit's (J)

Wit's (Japan).nes

- MD5: 0278c3118348526765965ed951d2266f
- SHA1: 77c4de4d3681cea01194525ae7706cb63177b39b
- SHA256: 34352cb9090fd00d1d677308dd3adbdfd4e76622de21bb48dffbffe19df9f195

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07A, RESET $C000, IRQ $C079.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C144, bank 7 $FE35. Buttons in `$1E`, `$54`, `$55`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
