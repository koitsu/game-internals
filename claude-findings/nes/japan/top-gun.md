# Top Gun (J)

Top Gun (Japan).nes

- MD5: c32926e0be85812c2e04fdb55bf219e6
- SHA1: e9a600f8ba15132f992178d5b62aba51053926d7
- SHA256: 27d3b8b3a927d73d344133e58ad523e615fdc8a39f4faa05905898ee230a63aa

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $ED99, RESET $ED2D, IRQ $EE13.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $96F8, bank 7 $C38A. Buttons in `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
