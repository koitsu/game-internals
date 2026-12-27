# Sky Kid (U)

Sky Kid (USA).nes

- MD5: fc56cd651ea62f4d2557fcd251565c51
- SHA1: f4de46b612680e8f830883489c62343ebaad4e90
- SHA256: 0c706f7ce023a5f4d2c88266853eec325c8bcfedd06574ab20528d2df328ab40

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 16x8K CHR. NMI $F429, RESET $F212, IRQ $F212.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $F489. Buttons in `$56`, `$83`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
