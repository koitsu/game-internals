# Nakajima Satoru Kanshuu - F-1 Hero 2 (J)

Nakajima Satoru Kanshuu - F-1 Hero 2 (Japan).nes

- MD5: 73584500cc80988b62fdec3c10f0c0f3
- SHA1: ef544121214ea27ba33bc5430242f6ac8c056f1d
- SHA256: 293c433a6bffe2ce8ac0e935339c86a423b96fc2a8a007e976dd8253e4938a8b

## Secrets

### Start in any championship round

1. Choose **GRAND PRIX MODE**, then **CONTINUE**.
2. As the password enter **さとる**, leave one place empty, then one letter for the level and one letter for the round:

- Level 1-9: **あ い う え お ら り る れ**
- Round 1-16: **あ い う え お ら り る れ ろ か き く け こ や**. The levels have 4, 5, 6, 7, 8, 10, 12, 14 and 16 rounds.

3. Leave the rest empty and choose **おわり**.

The championship goes on at that level and round.

Confirmed: tried in the emulator. Tried with level 9, round 4. The letters were written into the memory by hand; the last step was done with the buttons.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB12, RESET $F9C6, IRQ $01FD.

Status: **read in the code; tried in MesenCE.**

Buttons: `$0300` held, `$0302` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $DEE2 calls $DFAB before the normal password check. It compares the password `$05F9`... with 14 22 07 46 at bank 7 $DFEE (さ と る empty; the values count the letters on the screen from あ = 0, row by row).
- The next two letters go to `$05D5` (level, below 9) and `$05D4` (round, below the number in the table at bank 6 $A131).
- Satoru is the first name of the racing driver Nakajima. The American version of F-1 Hero, [Michael Andretti's World GP](../../usa/k-o/michael-andrettis-world-gp.md), has the same trick with the word SAMMY.

### Seen in MesenCE

さとる, empty, れ, え: the ranking showed LEVEL 9 ROUND04.
