# Who Framed Roger Rabbit (U)

Who Framed Roger Rabbit (USA).nes

- MD5: e05f9f874bbe1dae2d50e8e20572f112
- SHA1: 8bca7360574b95d19406359f3ccc9819361d41c9
- SHA256: a9fa1cb65f769fdd7ec78d99c6a411d8709512409615fc526e2447a94070cdeb

## Secrets

### Secret password: some of every item

1. On the title choose **ENTER CODE** with **Select** and press **Start**.
2. Enter **ROGERTHE RABBIT ANDEDDIE**. **Right** and **Left** go through the letters, **A** takes one, **B** goes back. The gaps are skipped by themselves.

You begin the game with some of every item.

Confirmed: tried in the emulator.

### 6 lives with a password

1. Enter a right password, but do not take the last letter yet. It works with your own passwords and with the secret one above.
2. When the last letter is shown, hold **Select + Down** and press **A**.

You begin with 6 lives instead of 3.

Confirmed: tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FFB4, RESET $FFF2, IRQ $FFC3.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 0 $84F6. Held buttons in `$16` (controller 1) and `$18` (controller 2), new ones in `$17` and `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### More lives with a password

When you confirm a password with **Select + Down** held, `$C4` becomes 6: your lives or tries at the start.

### Other places with more than one button

- bank 1 $8D0F: `lda 16; and #20; beq 8D45; lda 17; and #0F; beq 8D45; lda #18; jsr E1B4`
- bank 1 $9F38: `lda 16; and #24; cmp #24; bne 9F44; lda #06; sta C4; jmp DF72; lda #00` (Select + Down)

### Read again: when the buttons are looked at

The addresses given above for bank 1 are half a 32K bank too low: the program at bank 1 $9F38 runs at $DF38.

The password screen (`$93` = 3) has 24 letters; `$94` is the place. After the 24th letter $82BE goes at once to $DEBE, which checks the password in the same frame. If everything is right, held `$16` is looked at: Select + Down ($24, other buttons may be held too) gives `$C4` = 6. $DFD6 keeps the 6; any other value becomes 3. With a wrong password nothing happens. An earlier try on the title had no effect because it is not read there.

Down (`$17`, with a repeat while it is held, `$E7`) also changes the letter `$DA`.

To test: a right password, Select + Down held at the last A: `$C4` = 6.

### Corrections and the fixed password

- Right and Left change the letter ($8225). Down and Select do nothing on this screen, so no quick timing is needed.
- $DEC5 compares the 24 places `$05BC`-`$05D3` with the text at $DE93, `ROGERTHE RABBIT ANDEDDIE`, before the normal check. If it is equal, $DEAC copies the table $E9C2 into the 23 item counts `$0574` to `$05A0`. The same table is what you get when you find an item ($E94F).

Seen in MesenCE (26 December 2026): 23 letters put in by hand, the last one with A. `$C4` = 3, `$0574` = 8, `$0576` = 5, `$05A0` = 3, and the game began. The same with Select + Down held: `$C4` = 6 and 6 faces on the screen. With one wrong letter: back to the title.

### The other button tests

Title: Select changes the line (bank 0 $816E), and a new button of either controller ends the demo (bank 0 $813F). In the game: Start for the pause (bank 1 $AADF), Select with a direction to choose an item (bank 1 $8D0F and $8D5D), walking, jumping and hitting. Controller 2 is used for nothing else. No other combination is tested.
