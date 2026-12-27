# Playbox BASIC (J)

Playbox BASIC (Japan).nes

- MD5: 67529c437db68e4a49902a7b87adcf6c
- SHA1: 7abba2f7eb75b6906e2249b4d47a0042333dda21
- SHA256: 77548f0dd7916879f4502699ea96e5fc3a03884fbb634f4f01d58844f63791d2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
