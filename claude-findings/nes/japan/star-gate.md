# Star Gate (J)

Star Gate (Japan).nes

- MD5: 4f96a26d4c2bcf2fd2bfc27fcf8a6b6c
- SHA1: b048f540642399aa0679e049b76640c91e9a3152
- SHA256: af827734c3b05aa923c997d441524bd43f718f1bae703107b31a130a5041d861

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $D000, RESET $CAFA, IRQ $CAFA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C45D. Buttons in `$19`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
