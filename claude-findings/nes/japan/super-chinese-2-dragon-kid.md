# Super Chinese 2 - Dragon Kid (J)

Super Chinese 2 - Dragon Kid (Japan).nes

- MD5: ec1556c83cc3c1449608db715ec7bb6a
- SHA1: a34c2ca8f86b999131ad2ea165f60470b2cba3af
- SHA256: d04f1c5ca72ab770ac86267fc0d6a2764a8d2c47c9932ff2668f7a34d92b0375

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED6E, RESET $E307, IRQ $EC7C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F65E. Buttons in `$0130`, `$0131`, `$32`, `$33`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
