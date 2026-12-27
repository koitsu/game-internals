# Oeka Kids - Anpanman to Oekaki Shiyou!! (J)

Oeka Kids - Anpanman to Oekaki Shiyou!! (Japan).nes

- MD5: ae2ed463ec61d8e6bd595bd277379116
- SHA1: e9a433da66690dcd9ee60107bf73012e5de65580
- SHA256: cd19662aed67d1e3cb75aa20bdd3f3749fafb4fc55c19283ce07d741dbf99e58

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 96, 8x16K PRG, no CHR ROM. NMI $FF0A, RESET $F008, IRQ $FF0A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B19E, bank 1 $B217. Buttons in `$22`, `$24`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
