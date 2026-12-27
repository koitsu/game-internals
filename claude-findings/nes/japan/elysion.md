# Elysion (J)

Elysion (Japan).nes

- MD5: 43c385d3bb2e4ec90079c65a44f52f05
- SHA1: 679c78425c5d98ba7fc199ba506a15f0cd6a62b7
- SHA256: dc8a3b91c26437b20fd47cbcd3e96d26bafbb3e0d46844377e4af62542107d41

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C08B, RESET $FFD9, IRQ $C08A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C526. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
