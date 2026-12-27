# Cyberball (U)

Cyberball (USA).nes

- MD5: 7f752b85907af6d06d8becc5d624715f
- SHA1: b260faf00c5d8352245b3f915c0d97cdc5808003
- SHA256: fdeb9d26aea065312418346784aeaadbf92fba94618c3675492fb1423d3de9dc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F3BF, RESET $E000, IRQ $F5AE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E81E. Buttons in `$F6`, `$45`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
