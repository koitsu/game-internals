# Power Soccer (J)

Power Soccer (Japan).nes

- MD5: 617ef5fafa00ce4f9b68cbdd3419b73b
- SHA1: 32b04ff3d173a972ffb7f55071baa80f5d7acda9
- SHA256: 08693c69436cd3ddafdc710d0a025f14c3710d834eed60fa65112bdad13099ae

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8062, RESET $8004, IRQ $8004.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8467. Buttons in `$15`, `$00`, `$EC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
