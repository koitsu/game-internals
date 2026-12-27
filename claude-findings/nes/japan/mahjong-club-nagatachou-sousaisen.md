# Mahjong Club Nagatachou - Sousaisen (J)

Mahjong Club Nagatachou - Sousaisen (Japan).nes

- MD5: 668bc40e58554f3f86b5f7b196ea8f33
- SHA1: ad81555216c602d05f1dd18710c2c240167676fc
- SHA256: 6fb3cd8b18c49f977273c09ddcd071028f4d7f29beec51f60c513b07faa4e9b3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $E662, RESET $FFD8, IRQ $E6F4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $BF06, bank 23 $BF06. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
