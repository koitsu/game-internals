# Ninja Hattori-kun - Ninja wa Syugyou de Gozaru no Maki (J)

Ninja Hattori-kun - Ninja wa Syugyou de Gozaru no Maki (Japan).nes

- MD5: 4d9337fb682808b75299e1cc764a4ba4
- SHA1: e3e0ec66c44fc96a0162ac576b81118d1f0cda77
- SHA256: 86da9b2c3666eddb2769329def3c82fc680510777613bf3055976f35ffccde17

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8051, RESET $8000, IRQ $80DA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80EB. Buttons in `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
