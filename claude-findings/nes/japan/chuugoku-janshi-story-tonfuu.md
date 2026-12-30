# Chuugoku Janshi Story - Tonfuu (J)

Chuugoku Janshi Story - Tonfuu (Japan).nes

- MD5: 23f808e6dfb42dbfd38a36e4095a2ee4
- SHA1: 9ec1e9a74392c69633b951b7970d3b624e1e5775
- SHA256: 0705e924fcea68693b95c7e0e0749b3e01f9458facb600d286d6e58374bc017d

## Secrets

### Draw a winning tile

This may be in the manual.

1. When you wait for one tile (probably after riichi) and it is your turn to draw, press **A + Up** together.
2. The next tile can be the one you need. The chance is the percentage on the screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD8, IRQ $C003.

Status: **from code.** Nothing was run.

Buttons: `$23` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 6 $8FB3: `$23` = $11 goes to $A003. It needs bit 7 of `$03D2` and a winning tile (`$03FA`). The percentage is `$040B`.
