# Bubble Bobble 2 (J)

Bubble Bobble 2 (Japan).nes

- MD5: fcc74d4fe6c5057070c54048547b5c64
- SHA1: f8e005f022f6369990febab2d951bd957437c3e2
- SHA256: f19ef05e74e31b62c70e73d5806d7e3563d4732fedcec6365f796a40b080ac5f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 48, 8x16K PRG, 16x8K CHR. NMI $E14F, RESET $E000, IRQ $E139.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E2E7. Buttons in `$0E`, `$72`, `$73`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
