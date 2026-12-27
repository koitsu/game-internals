# Chubby Cherub (U)

Chubby Cherub (USA).nes

- MD5: 549d257d41e2649ead22fb8116767fac
- SHA1: d1e5359f2023676676978e21836603236cd1f786
- SHA256: bc6b2a20465549cadccc598130fcbba0ad2d0ec48d8070a20b69ed36df0ba897

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82B7, RESET $8000, IRQ $8331.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $849B. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
