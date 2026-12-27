# Obocchama-kun (J)

Obocchama-kun (Japan).nes

- MD5: 4ad8e48bc69f082cd88e3c4596df3114
- SHA1: 4c2175dc5a2160b2211566a643a9de4ade08ef3d
- SHA256: 31174d9cfe538bf8c22eb295b26807292587b851cc466f61a2566462b2454b5f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0EF, RESET $FFD9, IRQ $C35B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E535. Buttons in `$90`, `$88`, `$89`, `$8A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
