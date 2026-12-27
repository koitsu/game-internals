# Kabushiki Doujou (J)

Kabushiki Doujou (Japan).nes

- MD5: 590c9a2edffb48eacbc2f66105a72aed
- SHA1: 2ab9e1f567ee074edd7bcc8983c0b323bcc609a7
- SHA256: b5313d089b856e4ebc2b28827c256b4fe00094117e306693b6e44f396aa5ae14

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C105, RESET $FFD1, IRQ $C100.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4C4. Buttons in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
