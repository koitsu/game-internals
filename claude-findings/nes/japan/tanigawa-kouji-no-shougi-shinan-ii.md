# Tanigawa Kouji no Shougi Shinan II (J)

Tanigawa Kouji no Shougi Shinan II (Japan).nes

- MD5: 8fce2ababd0be3eefc0b440a6c1a9d2c
- SHA1: bbaecad28b6dc1e8e8173cc95c6814afa796b06f
- SHA256: d9d6b0dee96454914373dcb5eb6dfb15569f06402b23f167d21c778d1c0e5374

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $8200, RESET $FFB0, IRQ $FFD3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8BA7, bank 3 $AB3B. Buttons in `$C4`, `$C5`, `$C6`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
