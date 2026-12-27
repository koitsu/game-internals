# Lethal Weapon (U)

Lethal Weapon (USA).nes

- MD5: e3b34d5647e56ae5db22ff8fd0c5d989
- SHA1: 99c8a5c2fb08521748a2e6d5a0d35ecf99424876
- SHA256: a05b7b7d0b209f840de6104603428797018320f6bcba15c2b2ff944e3d20b6f5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FB46, RESET $FFF3, IRQ $CA48.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA2B. Buttons in `$12`, `$2A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
