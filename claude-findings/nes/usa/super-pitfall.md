# Super Pitfall (U)

Super Pitfall (USA).nes

- MD5: 177d2ed56cacb4a4dd0892605a817b02
- SHA1: e14b91096dd1f81997075c7050632dd068be65ec
- SHA256: e76fbb3c60152d45c734ddb81648ac328dd7783d18e2d308945db542f4881ca5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0F3, RESET $C020, IRQ $61E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2B3. Buttons in `$3E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
