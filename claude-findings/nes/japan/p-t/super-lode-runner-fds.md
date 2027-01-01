# Super Lode Runner (J) (disk)

Super Lode Runner (Japan).fds

- MD5: e04b1dc0f76148f407bdb3f226fee533
- SHA1: 780f55a28b47477d3d9cd5b33244089ffce16e37
- SHA256: 7b6c62bb25677fb9f30822be0899080cd070065b6951c2c2599df568dd337f1c

## Secrets

### Two codes on the title: see the false floors, and enemies that cannot kill

Press a little slowly: every button must be down for about a tenth of a second. One wrong button spoils the code until the title comes again.

**Code 1**

1. On the title screen hold **A**. With A held, press **B**, let go, press **B**, let go, press **B** and keep it held.
2. Now with B held let go of **A** and press it again, three times. Then let go of both in the same moment.
3. Then two buttons in the same moment, and let go of both in the same moment: **A + Right, B + Left, A + Right, B + Left, A + Up, B + Down, A + Up**.
4. The lines with the copyright turn **green**.

**Code 2**

1. Leave the title alone until the demo game starts, and wait until the demo is over.
2. The title comes back out of the dark. Press **Start** at once, in the first half second. The title is then complete immediately, and the letters do not fly in.
3. Press **A, Up, B, Up, A, Up, B, Up**.
4. Then two buttons in the same moment, and let go of both in the same moment: **A + Up, B + Left, A + Down, B + Right, A + Up, B + Right, A + Down, B + Left, A + Up**. The lines with the copyright turn **red**.

**What the codes do.** Choose a line on GAME SELECT and keep **one more button** held when you press Start:

- after code 1 hold **B**: false floor bricks, which look like all others, get a mark. By the code other hidden pieces get one too.
- after code 2 hold **A**: the enemies cannot kill you.

Confirmed: both codes were tried in the emulator and accepted, and holding B or A then set the two switches. What the switches do was seen in [Super Lode Runner II](super-lode-runner-ii-fds.md); here it comes from the code.

### Another way to leave the title

1. On the title screen, with no other button held, hold **Select + Up + Right**.

The game goes on as if you had pressed Start, only without the fading of the colours. No other gain was found.

Tried, but it did not work: nothing special was seen. The code explains why: there is no round select behind it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** The title and the menus were read; the rest was compared with Super Lode Runner II.

Pad routine: the controllers are read at file 1 $8450, file 1 $DE03. `$B7` / `$B8` = held buttons of controller 1 / 2.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Other places with more than one button

- file 1 $81B0: `lda B7; cmp #94; bne 81BF; lda #0F; ora 93; sta 93; jmp 61C5; lda B7` (Select + Up + Right)
- file 1 $AAB8: `lda 3C; cmp #18; bne AAC4; inc 3D; lda #00; sta 3C; jmp 89E6; ldx 75` (Start + Up)
- file 1 $85C3: `ldy 96; cpy #06; beq 85D0; cpy #FF; beq 85D0; sec; sbc #01; sta 0204,x` (B + Select)
- file 1 $860B: `ldy 96; cpy #06; beq 8618; cpy #FF; beq 8618; sec; sbc #01; sta 0200,x` (B + Select)
- file 1 $987A: `lda 96; and #0F; cmp #06; bne 98D7; lda B6; beq 988C; jsr 791B; jmp 788F` (B + Select)

### Words in the program

The text ROUND SELECT belongs to the ordinary menu after GAME SELECT.

### Read again: no round select

The table of the title steps is `$27`: one step waits until Start is let go, the next one waits for Start **or** for `$B7` = $94 exactly. With $94, `$93` gets its low bits set and the program goes on at the same place as with Start. In the title steps `$93` is only used to leave out the colour changes and to skip hiding the sprites. The other places that read `$93` belong to a later part of the program that first sets `$93` to 0 itself ($9CC2-$9CD5). So an earlier version of this file was wrong about a hidden round select; the text ROUND SELECT belongs to an ordinary menu.

To test: title, Select + Up + Right: `$93` low bits = $0F and the title ends without Start.

### Two codes on the title

As in [Super Lode Runner II](super-lode-runner-ii-fds.md), with other lists. Addresses in file 1 as `tools/rd.py` counts them, the running address is $2000 lower. $EEB3 compares `$B7` every fourth frame:

- `$33` = 0: list $EFC7, 26 values `01 03 01 03 01 03 02 03 02 03 02 03 00 81 00 42 00 81 00 42 00 11 00 22 00 11`; `$6333` = $80.
- `$33` = 2: list $EFE1, 33 values `01 00 10 00 02 00 10 00 01 00 10 00 02 00 10 00 11 00 42 00 21 00 82 00 11 00 82 00 21 00 42 00 11`; `$6332` = $80. $F0B0 sets `$33` = 2, after Start or Select at $F064 while the title comes back after the demo.

$8BBB, GAME SELECT: Start with A, B or both puts 1, 2 or 3 into `$26`, cut down with `$6332` (bit 0) and `$6333` (bit 1). $9433 and $A87C use the two bits as in the second game.

Seen in MesenCE (31 December 2026): code 1: `$1E` = $FF, green lines, and B + Start on GAME SELECT gave `$26` = 2. Code 2 after the demo (the wait before it was cut short by hand): `$33` = 2, `$1E` = $FF; with `$33` = 2 set by hand, code 2 and A + Start gave `$26` = 1. With `$33` = 0 the second code was refused (`$1E` = $80).
