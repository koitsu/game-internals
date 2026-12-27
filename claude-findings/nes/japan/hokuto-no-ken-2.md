# Hokuto no Ken 2 (J)

Hokuto no Ken 2 (Japan).nes

- MD5: 4e44940551e330e30d0f10629d0ff81c
- SHA1: 0ba41ec735c5cc1dea8003335ab899d40038b203
- SHA256: d797076997e62ea5126bf01574a0720adef1264207eb918b1ea67c4facb1a094

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $CF18, RESET $C000, IRQ $CFDA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $973A, bank 7 $D277. Buttons in `$02`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
