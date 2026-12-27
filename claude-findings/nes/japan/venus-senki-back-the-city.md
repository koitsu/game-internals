# Venus Senki - Back the City (J)

Venus Senki - Back the City (Japan).nes

- MD5: 1eb4b0e8e51a51f5714d87823952580f
- SHA1: 30d2ab4aaad05c2202b1ad89abf93f4871b3fe21
- SHA256: 944c325a2f70d5b680ffa2f4d4873c9cbda900396287c220fc37ad3ca197f4d8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C36F, RESET $FFD8, IRQ $C0C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C6F7. Buttons in `$3B`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
