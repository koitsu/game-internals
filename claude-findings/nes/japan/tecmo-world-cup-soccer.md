# Tecmo World Cup Soccer (J)

Tecmo World Cup Soccer (Japan).nes

- MD5: e9adf7b5457a586faabbe4cbf3d7bfdc
- SHA1: 3e179d97ab096c88e8858f39770c3ee6fd25d3bb
- SHA256: d84bb4172af75ec4ddcc39b1beee25c5824baf857543a8a54b81a637bbc8c74b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 4x16K PRG, 8x8K CHR. NMI $C000, RESET $FFD0, IRQ $FFD0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C279. Buttons in `$24`, `$25`, `$45`, `$26`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
