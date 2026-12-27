# Athletic World (U)

Athletic World (USA).nes

- MD5: f32924590552ccbe905785b3d1c87b82
- SHA1: 8b447e67729a1ee3b5f26d04d11ed04692a6510f
- SHA256: 8fd8da840061b7bde31f354eae86da6ca6948fab6c5824718e9d585b4993fd8d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FB74, RESET $F9F9, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8026. Buttons in `$0315`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
