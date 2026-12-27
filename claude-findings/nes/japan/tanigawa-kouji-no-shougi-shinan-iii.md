# Tanigawa Kouji no Shougi Shinan III (J)

Tanigawa Kouji no Shougi Shinan III (Japan).nes

- MD5: 77034daa068b266002ddc713eb8cdc19
- SHA1: 55f434887db5d83e0940265c8bcd65136edf6e0d
- SHA256: 3c9476a4d3fbd93a4422457df7a3720b2f70996e5377fdb220e71cbfdc56980e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $8100, RESET $FFB0, IRQ $FFD3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $89F3, bank 3 $A032. Buttons in `$E0`, `$E1`, `$E2`, `$E3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
