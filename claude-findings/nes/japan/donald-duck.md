# Donald Duck (J)

Donald Duck (Japan).nes

- MD5: 0eb65236ec3b9ea01641461e28d6f30b
- SHA1: fa15c69172b4332ed39c0f591003cf84e9b93971
- SHA256: a2bd1702266279cc8c210dbd45d6bf933895a6ffbae98fed2c420684c8753a17

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $E800, IRQ $F219.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B7F0, bank 5 $B253. Buttons in `$1C`, `$F5`, `$1D`, `$10`, `$11`, `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
