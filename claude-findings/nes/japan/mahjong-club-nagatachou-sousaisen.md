# Mahjong Club Nagatachou - Sousaisen (J)

Mahjong Club Nagatachou - Sousaisen (Japan).nes

- MD5: 668bc40e58554f3f86b5f7b196ea8f33
- SHA1: ad81555216c602d05f1dd18710c2c240167676fc
- SHA256: 6fb3cd8b18c49f977273c09ddcd071028f4d7f29beec51f60c513b07faa4e9b3

## Secrets

### Leftover: test codes for a third controller

The game reads a controller in the **expansion port** of the Famicom twice and looks for exactly **B + Up + Down**. One place gives you a large number, by the look of it points or money; the other sets several marks for all players. A normal controller cannot do this, because it needs opposite directions pressed together.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $E662, RESET $FFD8, IRQ $E6F4.

Status: **read in the code.** Nothing was run.

`$13` held, `$14` last button, `$15` the reading of the expansion port. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Both places take bit 1 of $4016, that is the expansion port, not controller 1.

- Bank 26 $A4F6: $4C puts $B8, $0B, $0E and 1 in `$701A` to `$701D`, a long number.
- Bank 31 $CC6C (called from bank 20 $8413 and bank 22 $A8D0): $4C sets `$6FF7` to `$6FF9` = 1 and `$6522` = $80.
