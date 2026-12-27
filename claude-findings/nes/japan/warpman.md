# Warpman (J)

Warpman (Japan).nes

- MD5: 5edec08d550542c2d03fdd4503c29e2e
- SHA1: d83a4b1e060b3f0deddf3798a90beec3f04438ad
- SHA256: 9e11b19c1c7558fa8137b801e55e6e6563cb812b9de5b27c6a3ba8b83299eb46

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C10B, RESET $C040, IRQ $C10D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C192. Buttons in `$90`, `$12`, `$13`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
