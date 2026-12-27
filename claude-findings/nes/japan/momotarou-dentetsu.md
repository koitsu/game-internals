# Momotarou Dentetsu (J)

Momotarou Dentetsu (Japan).nes

- MD5: c1c707689f32316950b726c668a571eb
- SHA1: d05b3e5f047997e7be4a396f39d0e6bea70addb3
- SHA256: f06cacedb7552b25197ba49761b1359aa1e35726f620bd601216e4a9c8c20f13

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $C140, RESET $C097, IRQ $C1B6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4A3. Buttons in `$39`, `$36`, `$BA`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
