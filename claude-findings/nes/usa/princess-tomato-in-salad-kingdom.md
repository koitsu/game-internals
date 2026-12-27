# Princess Tomato in Salad Kingdom (U)

Princess Tomato in the Salad Kingdom (USA).nes

- MD5: df671613013e8dde047aac275acbf07c
- SHA1: 5dedbf077b5a5e895d169922523f2e24b7aced70
- SHA256: 9efa2abd3f15443721ddebd049bc0e79be4bf9205c15adeb97f9f96044ea90b5

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There is no special password either. During the finger game, **Start** changes the music.

## Technical details

Mapper 1, 16x16K PRG, CHR RAM. NMI $C05C, RESET $C000, IRQ $C0D5.

Status: **from code, not yet run.**

Pad routine: bank 15 $C22B. Held buttons in $15/$16 (controller 1/2), new presses in $19/$1A.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Every read of $15 and $19 was followed. Controller 2 is read, but nothing tests it.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 13 $8A53 | Select, Start | Title: new game or password |
| Bank 13 $B310, $B420, $B550, $B5D8 | A, B, Start | Password screen |
| Bank 14 $8564 to $8AD2 | A, B, directions | Command menu |
| Bank 14 $A7D1 | A | Finger game |
| Bank 14 $A7F2 | Start | Changes the music track number during the finger game |

### Password

The check is at bank 13 $B3AD (unscrambles the letters, then compares a sum) and $B34D (unpacks the bits, compares a second sum and the length). No fixed word is compared, so there is no special password.

### Reset

$C000 clears all RAM. No warm-boot check.
