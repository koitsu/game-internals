# Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (J)

Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (Japan).nes

- MD5: e7cd610d8162933bd91c12a3f69c330e
- SHA1: 309f785f9a0e538d09e41ac54dd5b40707b92edd
- SHA256: 534570d41c9b9a705848bf6b4e62f8e96f66a8934f859b98501269ed6685b2a9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CC18, RESET $FFF3, IRQ $CC06.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CE51. Buttons in `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
