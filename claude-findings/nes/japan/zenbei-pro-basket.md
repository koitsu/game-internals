# Zenbei Pro Basket (J)

Zenbei Pro Basket (Japan).nes

- MD5: fd3fd72a9dd55bf7e1b3738f1e17394c
- SHA1: 80414d9ddcd02404568fab998b7e69d2183e295a
- SHA256: 8572b722467e1f414550d24761bcf2a566e4a472dc2e439d62a61ba4e7733d1b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C26C, RESET $FFD0, IRQ $C2AD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8676, bank 7 $C676. Buttons in `$97`, `$08`, `$07`, `$0E`, `$0D`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
