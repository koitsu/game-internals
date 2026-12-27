# Hirake! Ponkikki (J)

Hirake! Ponkikki (Japan).nes

- MD5: 6aad386ae40c61f8a047e909bdef92b9
- SHA1: aca8cf0b797904396abfdd540b7a26f89229be45
- SHA256: a9c7caa88055c13ab6f145c4b51da954b7a4447beb21b029bc65961d1d692b0c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $8B86, RESET $FED2, IRQ $8C95.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8C54. Buttons in `$10`, `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
