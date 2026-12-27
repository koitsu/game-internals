# Obake no Q Tarou - Wanwan Panic (J)

Obake no Q Tarou - Wanwan Panic (Japan).nes

- MD5: 4047bf40ac438c6dfc8b86e20d246b03
- SHA1: 57aafc62abccd0cebe82c08f304aee80980bf119
- SHA256: 3622dade07869911238fbef2e1a7b1c15d7c58b9491605c0ba3f58c8eaadae44

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82B7, RESET $8000, IRQ $8331.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $83B2, bank 0 $84AD. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
