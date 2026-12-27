# Target - Renegade (U)

Target - Renegade (USA).nes

- MD5: 772a08465bd10363e7d23e9344da5718
- SHA1: 257d4a88c03ea3ed373c7e188cdae981a26ed00b
- SHA256: 0c61a80dfcaacfa2b36a4f89ae9fa185b10a823fdca585aa8d23978191546265

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $FFA6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F1EA. Buttons in `$81`, `$82`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
