# Top Gun (U): PRG0 and PRG1

Top Gun (USA).nes

- MD5: debafce6c31d727a7ed56f8b50b9db28
- SHA1: a39376136ccca0025063f3356b9eb41666aff0be
- SHA256: e7f3b03d59f8d8cfd4cda5ef301a59e3fa1af1533a9cc0f134d67091d7c2f94c

Top Gun (USA) (Rev 1).nes

- MD5: b1afe4364e1856ce5dbf84ab370ef5b7
- SHA1: e819b7b8484dc02c4337f8774a51307defbda492
- SHA256: 8319fa7084205d29766403d042fe58cffe25a7a29af316a4d82ed164bd870f85

## Secrets

No secret button code was found in either version. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code, not yet run.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$F1/$F2` = held P1/P2, `$F5/$F6` = newly pressed P1/P2.

Two versions were read. The result below is the same for both, at the same addresses.

### Version: PRG0

The older version.

### Version: PRG1

No program code changed from PRG0:

- Banks 0 and 2-6 are identical.
- Bank 1: a copyright-sign tile was added at $96E4, and a block of screen text and layout data at about $A7E6-$A887 changed. The
  data between them only moved.
- Bank 7: three pointer bytes at $C7F1-$C7F5 follow the moved data, and the two checksum-like bytes at $FFF0 differ.

### Result: no joypad or Reset secret found, in either version

| Address | Use |
|---|---|
| $C3C7 | title: Select changes the choice, Start begins; either leaves the intro/demo |
| $C14C | missile choice: Select changes it, Start accepts |
| $C1E7, $C20F, $C291 | Start leaves the game-over, continue and ending screens |
| $D153 | Start pauses |
| $D8DF-$DBD4, $DD25, $DD47 | flying; A and B fire |
| bank 5 $8573, bank 6 $8FFE, $B4A0-$B510 | flying and landing scenes |

**Reset:** the boot check at $07F0-$07FF only keeps the high score at $07E0. No Reset counter.

### Unused code

$E9FF: pad 2 moves an on-screen object (A/B change `$0368`, Up/Down change `$034E`). It looks
like a developer's positioning tool. It is the only code that uses pad 2, and nothing calls it.

### Not covered

Secrets that do not depend on buttons.
