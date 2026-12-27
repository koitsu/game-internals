# Track & Field (U)

Track & Field (USA).nes

- MD5: bcd0f30c5b5cc6537a81963edc6a13b6
- SHA1: d7ca36a988c2410be50b0cd51a3ccf8d019dcd25
- SHA256: c3dcf1d92e5bc4e2d7f6a8ae9ba5e58f9335e0cea12999dcfa8d11bf26f207a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $806F, RESET $8010, IRQ $80DA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8305, bank 1 $C425. Buttons in `$05`, `$09`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
