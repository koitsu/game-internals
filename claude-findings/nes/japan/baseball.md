# Baseball (J)

Baseball (Japan) (En).nes

- MD5: 24030c80b5e147a670dfdbfe2a5ebbc3
- SHA1: fec58420d8f5e31790b0bcfd1f62d4587198723a
- SHA256: e3b36a113bb14c07b7d7bf8bb96d2e7088f48f6d5c6fdc2cfef7f1cfc1069845

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C000, RESET $C3C5, IRQ $C3F8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C06D. Buttons in `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
