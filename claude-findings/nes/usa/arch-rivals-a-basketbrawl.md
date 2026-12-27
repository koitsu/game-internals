# Arch Rivals - A Basketbrawl! (U)

Arch Rivals - A Basketbrawl! (USA).nes

- MD5: b6c6c62552f50976edabccf190e870de
- SHA1: 5220f01f5d0f08e41b237dddc751946625dbfe7c
- SHA256: 5da2b451cd95dd25fac3e1acd3e839f89b55f26ee33f58e37be86a392e726730

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $8095, RESET $FFDC, IRQ $8367.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BAAC. Buttons in `$68`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
