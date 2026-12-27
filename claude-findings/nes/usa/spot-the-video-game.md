# Spot - The Video Game (U)

Spot - The Video Game (USA).nes

- MD5: 27619ec57908d0942309047f2eac80cc
- SHA1: c7571a5a7dd989727522e89667fb806b69b88f29
- SHA256: e6a4b75d2dc96e13ae8eb925648525fba1f5855adebe441b75d16002e89741ff

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D468, RESET $C000, IRQ $D466.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FE4F. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
