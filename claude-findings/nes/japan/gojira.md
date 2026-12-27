# Gojira (J)

Gojira (Japan).nes

- MD5: 86b1efedce301d22b16147f690f52c66
- SHA1: 9892db2dbd68ac67a9160f76cdeb325b179732e0
- SHA256: 3adcf058b9f28857c5be192a5e248df4e07896ca49496452f95ba1b29c2c98f0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C47C. Buttons in `$00`, `$01`, `$05`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
