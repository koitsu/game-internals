# Ripple Island (J)

Ripple Island (Japan).nes

- MD5: dd7268d00e002096a4eb8675865999ee
- SHA1: 1b4a5e3983bb40bb91bf7ff1284e3e8c318a7e87
- SHA256: 59e95d78ca2f8ac08de708460098fdefa093c2eeb31d7aac99d9def3eeeec996

## Secrets

### See the ending

1. In the game choose the last picture in the row (the letters) to get to the password screen.
2. Type **さかいあつし** as the first six letters. What stands behind them does not matter.
3. Press **Start**.

The ending begins at once. さかいあつし is a name, probably of somebody who made the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FEF6, RESET $FFF0, IRQ $FFC8.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $B45E: when Start is new, the first six letters (`$0710`-`$0715`) are compared with 0A 05 01 00 11 0B at $B4AC (あ = 00). If they are the same, `$57` (the place) = 9B.
- Else the ordinary check of the password follows ($ED7B).

### Seen in MesenCE

For the test the six letters were written into `$0710` and `$0724` by hand. `$57` = 9B, and the ending came.
