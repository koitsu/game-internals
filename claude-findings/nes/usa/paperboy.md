# Paperboy (U)

Paperboy (USA).nes

- MD5: 5c5c1a4a1720f6d0b40f31a59c2e1610
- SHA1: 6b8ea14a6d061512c4b4ff2507b5e474299387ee
- SHA256: e4c6d99026a93e786175909c45f1e147dc7c63e8fd1cde09ea8b1f95eaf57f4e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8006, RESET $8048, IRQ $8047.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80F8. Buttons in `$00`, `$09`, `$0A`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
