# Arkanoid (U)

Arkanoid (USA).nes

- MD5: 180bbdcbec8f65010b07d17600d46d84
- SHA1: 8dcd680a23b888d0e73133aeb1273ed4453c0216
- SHA256: b2102175e6a46a69890a744326b671a460bf9a4cce696918c278adcac55b4d55

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $80A0, RESET $8000, IRQ $809B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8C03. Buttons in `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
