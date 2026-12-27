# Ferrari Grand Prix Challenge (U)

Ferrari Grand Prix Challenge (USA).nes

- MD5: f13e3f96af68856ba3a83a6839d4478b
- SHA1: 5348099a0b87179a26a877d7944250a535ef00e0
- SHA256: 6d1ae9e0d09025dcc4f86c2275ae167c8a0052eca0dbbb3b4b684afce225b64c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0104, RESET $C000, IRQ $0314.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $AC4E, bank 4 $A95D. Buttons in `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
