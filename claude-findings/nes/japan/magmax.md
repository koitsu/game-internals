# Magmax (J)

Magmax (Japan).nes

- MD5: 180b71175a9f97fd6aa070f67a356e90
- SHA1: af01b2093cec548c33efb59e9061c5ccc990efeb
- SHA256: 7664c32e8b20ee113cab9f52d8ad955d5d959724924845b6c9868b5f8915873b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $BD76, RESET $BC76, IRQ $BC76.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $CF92. Buttons in `$54`, `$56`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
