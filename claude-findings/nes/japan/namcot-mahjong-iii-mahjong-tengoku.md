# Namcot Mahjong III - Mahjong Tengoku (J)

Namcot Mahjong III - Mahjong Tengoku (Japan).nes

- MD5: 360bbabbedfc354a4540439c0d1a79b5
- SHA1: 7f042bf0a7c5a8581608ebf5329f599967cbb926
- SHA256: 494a45ec0ca9f1f00cff99c17a6fef3ec4249d624587c97ef51b6a1ed892370c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 88, 8x16K PRG, 16x8K CHR. NMI $E070, RESET $E000, IRQ $E000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CBDA. Buttons in `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
