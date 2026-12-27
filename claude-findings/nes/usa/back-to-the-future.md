# Back to the Future (U)

Back to the Future (USA).nes

- MD5: 0dfd79c5a2794bdf3919e12b59e0ec52
- SHA1: c61322730446eaabe8abfcbe655c4c6e2cf53d30
- SHA256: c923da981288f33624a96de4cb21bcdcf6de23a3f5f7ea05b07cd2203cf802bf

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8461, RESET $8033, IRQ $8464.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8FE6. Buttons in `$64`, `$04DD`, `$04DE`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
