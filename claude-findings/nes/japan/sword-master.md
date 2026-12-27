# Sword Master (J)

Sword Master (Japan).nes

- MD5: 17245a9f605b930c234d305f96b7e786
- SHA1: 5953564bb2c14e48b3de63e76f12b91993882166
- SHA256: 9726ddb1a9b87c5659e3bd951cad75401c54fb4d5fa8bf2c4cf499c77412592b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0ED, RESET $E000, IRQ $E162.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E268. Buttons in `$71`, `$70`, `$72`, `$24`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
