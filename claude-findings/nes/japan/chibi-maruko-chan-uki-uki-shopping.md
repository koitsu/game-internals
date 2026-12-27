# Chibi Maruko-chan - Uki Uki Shopping (J)

Chibi Maruko-chan - Uki Uki Shopping (Japan).nes

- MD5: 1c4a0bab012e3421067ed8c9638b52a1
- SHA1: 4e41d31c00e0336b0a9b8902100792f42ea88d03
- SHA256: e2f29095f6fe63af1d9b1f9450d044e9fb4c91634fd4ffd3ba459b148b354d50

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $F5A2, RESET $F521, IRQ $F521.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FC12. Buttons in `$00`, `$40`, `$41`, `$42`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
