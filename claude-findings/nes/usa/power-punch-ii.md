# Power Punch II (U)

Power Punch II (USA).nes

- MD5: a70e90c1ead8d4411d8749456c2367e7
- SHA1: af17e140da8a98693d66a3cc7a39d4c334d7fa0d
- SHA256: d16db03fd2e5deb5256971205dc3be51b733484c3d69f78db058f5cb1cf64916

## Secrets

### Skip an opponent

1. Go through the training (choose SKIP WORKOUT to be faster) until the Federation Computer shows the card of your next opponent (PREPARE FOR FIGHT AGAINST...).
2. Hold **Select** and press **Start** to leave the card.

The fight does not take place. The computer goes on with the next opponent.

Confirmed: tried in the emulator. This is a help for the developers that is still switched on in the finished game.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E0E0, RESET $E000, IRQ $E0EB.

Status: **read in the code; tried in MesenCE.**

Buttons: `$69`, `$6C`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- At power-on and Reset $E0D6 sets `$0441` = 2. After the opponent's card, bank 7 $E756, $E7A4, $E7F2 and $E848 test bit 1 of `$0441` and Select in `$69`. If both are set, the opponent `$02D1` goes up by 1 without the fight ($EA72).
- Other bits of `$0441` do other things (01: Select in a fight, $C657; 04: $FB73; 08: $F55A). The only place that could change them, $CC3D, is never called.

### Seen in MesenCE

With Select held, `$02D1` went from 1 to 2 and the next card came. Without it the first fight began.
