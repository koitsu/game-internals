# Super Lode Runner (J) (disk)

Super Lode Runner (Japan).fds

- MD5: e04b1dc0f76148f407bdb3f226fee533
- SHA1: 780f55a28b47477d3d9cd5b33244089ffce16e37
- SHA256: 7b6c62bb25677fb9f30822be0899080cd070065b6951c2c2599df568dd337f1c

## Secrets

### Another way to leave the title

1. On the title screen, with no other button held, hold **Select + Up + Right**.

The game goes on as if you had pressed Start, only without the fading of the colours. No other gain was found.

Tried, but it did not work: nothing special was seen. The code explains why: there is no round select behind it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at file 1 $8450, file 1 $DE03. Buttons in `$B7`, `$3C`, `$96`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Hidden menu line

On the title menu hold **Select + Up + Right** (`$B7` = $94): file 1 $81C5 sets the low bits of `$93`. With them set, the menu entries lead to other places ($8157 and $81C5), and a text ROUND SELECT is in the file. So the combination opens the round select.

### Other places with more than one button

- file 1 $81B0: `lda B7; cmp #94; bne 81BF; lda #0F; ora 93; sta 93; jmp 61C5; lda B7` (Select + Up + Right)
- file 1 $AAB8: `lda 3C; cmp #18; bne AAC4; inc 3D; lda #00; sta 3C; jmp 89E6; ldx 75` (Start + Up)
- file 1 $85C3: `ldy 96; cpy #06; beq 85D0; cpy #FF; beq 85D0; sec; sbc #01; sta 0204,x` (B + Select)
- file 1 $860B: `ldy 96; cpy #06; beq 8618; cpy #FF; beq 8618; sec; sbc #01; sta 0200,x` (B + Select)
- file 1 $987A: `lda 96; and #0F; cmp #06; bne 98D7; lda B6; beq 988C; jsr 791B; jmp 788F` (B + Select)

### Words in the program

These words were found as text: ROUND SELECT. They can be part of an ordinary menu; see above.

### Read again: no round select

The table of the title steps is `$27`: one step waits until Start is let go, the next one waits for Start **or** for `$B7` = $94 exactly. With $94, `$93` gets its low bits set and the program goes on at the same place as with Start. In the title steps `$93` is only used to leave out the colour changes and to skip hiding the sprites. The other places that read `$93` belong to a later part of the program that first sets `$93` to 0 itself ($9CC2-$9CD5). So the words above about menu entries and a round select are wrong; the text ROUND SELECT belongs to an ordinary menu.

To test: title, Select + Up + Right: `$93` low bits = $0F and the title ends without Start.
