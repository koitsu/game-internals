# Dragon Wars (J)

Dragon Wars (Japan).nes

- MD5: 9f4513692bfb6e809d0348f821fc17c8
- SHA1: b75b55edb229e1d7bd58e2948853ce7d88d87342
- SHA256: 4ad566721ac27a1c678f604b62f314cfb01d26cd433b53379e55d95cbe0bd76b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $EF30, RESET $EA0C, IRQ $ED2F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $ED69. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
