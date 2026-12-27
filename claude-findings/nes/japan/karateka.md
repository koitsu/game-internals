# Karateka (J)

Karateka (Japan).nes

- MD5: 5fd1e26ccae878ce4fa56d40b62d48fd
- SHA1: 31956d2c7d719c3558382b42e44228d852bbda22
- SHA256: d0f22ceb6336700562a0577cd627f2f1c6e47214d83a0e1264c7a36075d845dc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $D652, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $D474, bank 0 $DD88. Buttons in `$E0`, `$E1`, `$E2`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
