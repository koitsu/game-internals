# Casino Kid II (U)

Casino Kid II (USA).nes

- MD5: edcd377c1b0cd994f2929b8bc69cf6ea
- SHA1: 3d34d6ad9cb98b77d84cc1af4f724cecf188056e
- SHA256: 7ead3a8f19bbf5f706433225ca47f1c5184ae83a59a36bed7d95f299c9799079

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EA74, RESET $C000, IRQ $EA82.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D751, bank 7 $E9AE. Buttons in `$F7`, `$A2`, `$A3`, `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
