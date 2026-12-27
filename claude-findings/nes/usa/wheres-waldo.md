# Where's Waldo (U)

Where's Waldo (USA).nes

- MD5: 3ebb353825598cab1b31a53e5da62afa
- SHA1: fafa5569cab753dcec6f59b4cde3425af69cce48
- SHA256: 975d8fa4ef5ee0ac6002ad90d44b62fde0915f3e926fdac576bf02682edfbf0f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E237, RESET $E000, IRQ $E468.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E522. Buttons in `$0203`, `$0204`, `$06`, `$07`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
