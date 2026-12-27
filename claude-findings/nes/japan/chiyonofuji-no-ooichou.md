# Chiyonofuji no Ooichou (J)

Chiyonofuji no Ooichou (Japan).nes

- MD5: 2e3fab8f64cfabdc7e6411b31cb58751
- SHA1: 8e90388ddec7eed5a244ef8b1bb672c291758293
- SHA256: ccccb8fc7c455f93026441bef052878e694a971aacb57ebaa2eb72d9000c9430

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C73C, RESET $FC00, IRQ $FD29.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3CF. Buttons in `$0343`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
