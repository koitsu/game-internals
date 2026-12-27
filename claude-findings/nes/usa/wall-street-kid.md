# Wall Street Kid (U)

Wall Street Kid (USA).nes

- MD5: 6daac011632dc64159a1583920dd711a
- SHA1: caba8f34159eba1ecff38dd7097218c63c240ad7
- SHA256: 385817e252c45e08b6b04cfaddaccc52f27b18a2cc2f7be5ce07af327b8dca6f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F95C, RESET $C000, IRQ $F9E2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F8FE. Buttons in `$18`, `$19`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
