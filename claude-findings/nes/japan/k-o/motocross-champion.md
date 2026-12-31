# Motocross Champion (J)

Motocross Champion (Japan).nes

- MD5: f99abab485c74dfa3178b6535d63c853
- SHA1: ae1462e4042c89009446a793dfa0722c8b1a21f2
- SHA256: 3367f8fa66ddb88ca2758c61a6c199f70b2f44c502b5103cff01db2795b5334e

## Secrets

Both are passwords: choose パスワードをいれる (the third line), type the word and choose おわり.

### See the good ending

Password **あまのんけけら**. The game congratulates you.

Confirmed: tried in the emulator.

### See the bad ending

Password **いいたんたこす**. You see the sad ending for a rider who lost.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C01C, RESET $8000, IRQ $FFF0.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $C3AB. Buttons in `$0436`, `$0435`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 4 $A8CB compares what was typed (`$071E`) with the two words at $A8F4. The letters count row by row, 10 in a row (あ = 00, か = 0A); 80 = empty, FF = end.
- $A5B6: the number of the word (1 or 2) goes to the routine at $9627.

### Seen in MesenCE

For the test the words were written into `$071E` by hand and ended with おわり and A.
