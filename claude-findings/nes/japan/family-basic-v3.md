# Family BASIC V3 (J)

Family BASIC V3 (Japan).nes

- MD5: 0cc06af39cb084885c34233b1b93b975
- SHA1: 04a2ad94ff02aab2135557c70900071eff41be82
- SHA256: 3ef89038057ad63bb6ab31e0e764d8d30062a4565b3ad8269680e064786e22bd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $80BA, IRQ $80BA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $884F, bank 0 $B971. Buttons in `$0634`, `$63`, `$24`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
