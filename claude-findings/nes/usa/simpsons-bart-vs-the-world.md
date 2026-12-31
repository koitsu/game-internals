# The Simpsons - Bart vs. the World (U)

Simpsons, The - Bart vs. the World (USA).nes

- MD5: ddbf9726e9ef8ee1e976d6954e9282d3
- SHA1: c28043255655d32e2347be85b834bfaf801b9220
- SHA256: 7c5f6f47851d31f503fdb8a6b61e68236cb1491a4fdd07b23742edfba19dd88e

## Secrets

### Hidden names

The very first screen after switching on shows LICENSED BY NINTENDO and the copyright. Be quick; it begins to listen before the text is there:

1. Hold **Select**.
2. While holding it press **A, B, Up, Down, Left, Right, A, B**.

The first two lines change to CHRISTINE and ROBERT, SCOTT, VICTOR. The screen now stays until you press exactly **A + B** together; then the usual screen comes back and the game goes on.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $D0D7, RESET $FFDB, IRQ $D153.

Status: **read in the code; tried in MesenCE.**

`$0474` held, `$0516` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 3 $AF69 to $AFEC: while Select is held in `$0474`, `$0516` is compared with the list at $AFF3, read from the end ($AFFA down to $AFF3: 80 40 08 04 02 01 80 40); `$075F` is the number of buttons left. A wrong button sets it to 8 again ($AFED). At 0 the text at $AFFB is shown. $AFA6: `$0474` = $C0 leaves.

### Test notes

The names appeared about 100 frames after the start. Beginning 120 frames after the start was too late.
