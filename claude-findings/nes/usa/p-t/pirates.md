# Pirates! (U)

Pirates! (USA).nes

- MD5: 7b8bdcb7201254ea1e8308bd3759bc6e
- SHA1: d2c1ad14ee7eacfa52e825c93cdddfe83cdeffda
- SHA256: a1e6d984c2d7bb7ab0584ad07b1e14a1c82706e04e2c8f67298a850d217f504a

## Secrets

### Erase the saved games

Careful: this deletes saved games for good.

1. Hold **A + B + Select + Right** when you switch on, and press nothing else.
2. Keep them held until the opening is over.

All saved games are marked as empty.

Confirmed: tried in the emulator.

### Clear the Hall of Fame

Careful: this deletes the list of the best pirates for good.

1. In the first menu choose **Look at the hall of fame?**
2. On the page with the list hold **B + Select + Right**, all at the same moment.

The game goes back to the menu, and the list is empty.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F0F3, RESET $FFF1, IRQ $FBFF.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $9FEC, bank 5 $A0AF. Buttons in `$26`, `$27`, `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Erase the saved games

At the start of the program there is a short time in which two combinations are read:

- **B + Select + Right** ($61) writes $FE to `$627C` and `$62FC`: the Hall of Fame no longer counts (see the end of this file),
- **A + B + Select + Right** ($E1) clears the first 16 pages of the save memory (bank 7 $F20D).

Do not try them with a saved game you want to keep.

### Other places with more than one button

- bank 7 $D8DA: `lda 26; cmp #61; bne D8ED; lda #FE; sta 627C; sta 62FC; lda #36; jsr 0757` (B + Select + Right)
- bank 7 $F1FE: `lda 26; cmp #E1; bne F217; ldy #30; sty 0C; lda #63; sta 0D; ldx #10` (A + B + Select + Right)

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; see above.

### Read again

- $F1FE: the held buttons `$26` are looked at when the time of the opening (`$65`/`$66`) has run out; they must be exactly $E1. The program then writes $FE to **one** place in each of 16 pages ($6360, $6460 and so on up to $7260). It does not clear the whole pages; it marks every slot as empty.
- $D8DA: belongs to one entry of a start menu ($D894-$D8B0, routine $D8B6). It shows a message, waits for a button and then needs exactly $61: `$627C` and `$62FC` = $FE, message $36.

To test (with saved games you do not need): hold A + B + Select + Right through the opening: $6360 = $FE and $7260 = $FE.

Seen in MesenCE (26 December 2026): $6360 and $7260 were set to $55 by hand. With the four buttons held through the opening both became $FE; without them both stayed $55.

Seen in MesenCE (26 December 2026): three bytes of the list ($6210, $6240, copy $6290) were set by hand. After B + Select + Right on the page PIRATE'S HALL OF FAME, $6210 and $6290 were 0; with only B + Select they stayed. $D8E0 puts $FE in the two marks ($627C, $62FC), and then bank 4 $AE34 builds an empty list with new marks ($C9). So it is not a saved game, as we thought before.
