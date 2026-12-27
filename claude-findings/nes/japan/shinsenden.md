# Shinsenden (J)

Shinsenden (Japan).nes

- MD5: 93586577d4ff5a52f3c5e0ab3d157753
- SHA1: 7bed195dc5dcf9cb0d9faa04be8bfd875f7f62c2
- SHA256: ce36ddc8eaf4661814a0b1cf7947b122666c54140e6e2581f10e8a93d13074dd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2D0, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 13 $BD30, bank 15 $FBD9. Buttons in `$16`, `$0301`, `$0405`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
