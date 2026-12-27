# Prince of Persia (U)

Prince of Persia (USA).nes

- MD5: 89015d9b8b84576ab265c2b0ccab87c1
- SHA1: 597a147d19a6d4f6ef95dd4071db2bfc84f165ad
- SHA256: 5f14d4d31cc588ddcdfb2b4d46eb7051b06d02655c9208037ef7ae137c4740e4

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There is no special password either.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $FF13, RESET $C008, IRQ $FFEF.

Status: **from code, not yet run.**

Pad routine: bank 5 $835D. Controller 1 in $040A, controller 2 in $040B. Only held buttons are kept, there is no "new press" variable.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Every read of $040A was followed. Controller 2 is read into $040B, but nothing ever tests it (the only other use of $040B is as a scratch byte).

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 2 $9F42 | Start | Leaves the intro |
| Bank 2 $A53F | Select | Sound on/off on the title screen, with a visible text line |
| Bank 4 $B175 | Select | Shows the time left |
| Bank 2 $B88F, $B9E2 | Left/Right, Up/Down | Moves over and changes the password digits |
| Bank 7 $F020 | Start | Accepts the password |
| Bank 2 $A500 | Start, Select | Ends the demo |
| Bank 7 $F464 to $F89B, $FE67, $FE7A | A, B, directions | Moving, jumping, fighting |

### Password

Eight digits. The check at bank 2 $BB4F adds up the digits, compares the two sum digits with the ones in the password and then takes out the level (two 2-bit halves) and the minutes left (two digits), each shifted by one of two key digits. All zeros is refused at once. There is no fixed word or number that is compared, so there is no special password.

### Reset

$C008 clears $00-$FF and $0700-$07FF and starts over. No warm-boot check.
