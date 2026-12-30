# Ganbare Pennant Race! (J)

Ganbare Pennant Race! (Japan).nes

- MD5: 66f43d8217cabeb57464940cf70d79a4
- SHA1: fdc0ae3e2a75710322dfe9a4f10eb52a7f70a5dd
- SHA256: 841be6fd8295e9a303a093f5fde347763304262f73dc16083a4f4423307ecba8

## Secrets

Both are passwords. Choose PENNANT RACE MODE, then CONTINUE. Type the password and choose おわり (end) at the bottom right.

### Sound test

Type only the letter **S**. The screen says SOUND CHECK MODE. Up and Down choose the sound, **B** plays it and **A** stops it. There are 39 sounds. The number of the sound is not shown.

Confirmed: tried in the emulator.

### See the ending

Type **ふらの** (furano). The team celebrates the championship, and then the names of the makers follow.

Confirmed: tried in the emulator.

## Technical details

Mapper 22, 8x16K PRG, 16x8K CHR. NMI $CEAC, RESET $CE4D, IRQ $CF37.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 4 $AE72. Buttons: `$F1`/`$F2` held, `$F5`/`$F6` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 1 $AC5E: takes the position of each letter away from its value and puts the result in `$03A0`. Then bank 7 $FF7A looks at the length `$056E`.
- Length 1 and value 01: state `$2C` = $1E, the sound test (bank 0 $BEA2). `$27` counts from 0 to $26; the sounds are listed at bank 0 $BF24.
- Length 3 and values 2F 27 7B ($FFA7), typed as 2F 28 7D: state `$2C` = $1D, the ending (bank 1 $BA14).
- The table at bank 1 $B352 gives the value of each letter on the screen. S is number 73, ふ 102, ら 25 and の 84.

Seen in MesenCE: both passwords typed with the buttons, up to the staff list.

The other lists that the filter found compare teams, players and field positions.
