# Sanrio Carnival 2 (J)

Sanrio Carnival 2 (Japan).nes

- MD5: 55846d03b532463464203b852e405d24
- SHA1: 7eb4107f2000d644c5dc107e9173a9512cd2049f
- SHA256: 9703e8e7791e1d9db77bb7c5f2086ca2ee9900c67332aea394e8137bc8d6ef2d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FCEA, RESET $FBC0, IRQ $FF46.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FF53. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
