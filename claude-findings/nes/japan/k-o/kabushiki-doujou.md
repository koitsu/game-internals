# Kabushiki Doujou (J)

Kabushiki Doujou (Japan).nes

- MD5: 590c9a2edffb48eacbc2f66105a72aed
- SHA1: 2ab9e1f567ee074edd7bcc8983c0b323bcc609a7
- SHA256: b5313d089b856e4ebc2b28827c256b4fe00094117e306693b6e44f396aa5ae14

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C105, RESET $FFD1, IRQ $C100.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $C4AE, controller 1 only. Held buttons in `$3C`, new ones in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Every use is ordinary: A to go on (most of bank 15 $DFFA to $EADB), the arrow in the menus with a repeat ($D575 to $D5B9), Start to leave one page ($EBE5), and B and Select for two other pages ($EE46). Reset looks at no buttons.
