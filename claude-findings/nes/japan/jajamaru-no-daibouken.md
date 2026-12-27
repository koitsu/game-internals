# Jajamaru no Daibouken (J)

Jajamaru no Daibouken (Japan).nes

- MD5: 07c8b833f5db97d9b61f016745e8a5e1
- SHA1: 018c4ca17a2164c3f481a09c6b20a9567c137300
- SHA256: f5a019f06cf6d6676188365725b0ae57615c399d0918600d2bde40d1bf974f8c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 2x16K PRG, 4x8K CHR. NMI $8475, RESET $8000, IRQ $8505.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $EF54. Buttons in `$7F`, `$82`, `$80`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
