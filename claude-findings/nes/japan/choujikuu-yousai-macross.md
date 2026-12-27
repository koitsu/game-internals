# Choujikuu Yousai - Macross (J)

Choujikuu Yousai - Macross (Japan).nes

- MD5: d9b540419aac4127aa591978350827b4
- SHA1: f56820e3dd7d97eabdb226249227205765886b0b
- SHA256: 0ae245fdb0eeec7aadcc382757a54d7653bac51fff0d2672f430be43f7fe4cd1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0CD, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FDBB. Buttons in `$12`, `$0E`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
