# Super Lode Runner II (J) (disk)

Super Lode Runner II (Japan) (Disk Writer).fds

- MD5: fef13c16931b5b9457d8beb3ba5c9007
- SHA1: f91495bf76b7e1a6d4ab29c9c1816009d9608f4e
- SHA256: d7c7e77bdb71dd7795a1cf144748be2a40b50b28617178ae42bbce7d7cdaef78

## Secrets

### Two codes on the title: see the false floors, and enemies that cannot kill

Press a little slowly: every button must be down for about a tenth of a second. One wrong button spoils the code until the title comes again.

**Code 1**

1. On the title screen press **A, A, B, B, A, B, A, Up, Up, Down, Down, Right, Left, Right**.
2. The lines with the copyright turn **green**.

**Code 2**

1. Leave the title alone until the demo game starts, and wait until the demo is over.
2. The title comes back out of the dark. Press **Start** at once, in the first half second. The title is then complete immediately, and the letters do not fly in.
3. Press **A, B, Right, Left, A, B, Right, Left**.
4. Then two buttons in the same moment, and let go of both in the same moment: **B + Left, A + Left, B + Right, A + Right, A + B**.
5. Press **Up, Down**. The lines with the copyright turn **red**.

**What the codes do.** Choose a line on GAME SELECT and keep **one more button** held when you press Start:

- after code 1 hold **B**: false floor bricks, which look like all others, get a mark. By the code other hidden pieces get one too.
- after code 2 hold **A**: the enemies cannot kill you.

Confirmed: tried in the emulator. Without the code, B at the start changed nothing. That the enemies are harmless was seen with the switch set by hand: they walked through the hero, and without the switch he died. (Pressing code 2 and then A set this same switch.)

### Another way to leave the title

1. On the title screen, with no other button held, hold **Select + Up + Right**.

The game goes on as if you had pressed Start, only without the fading of the colours. No other gain was found.

Tried, but it did not work: nothing special was seen. The code explains why: there is no round select behind it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at file 1 $8457, file 1 $DE13. `$B7` / `$B8` = held buttons of controller 1 / 2.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Other places with more than one button

- file 1 $81B7: `lda B7; cmp #94; bne 81C6; lda #0F; ora 93; sta 93; jmp 61BC; lda B7` (Select + Up + Right)
- file 1 $AAAE: `lda 3C; cmp #18; bne AABA; inc 3D; lda #00; sta 3C; jmp 89CC; ldx 75` (Start + Up)
- file 1 $85CA: `ldy 96; cpy #06; beq 85D7; cpy #FF; beq 85D7; sec; sbc #01; sta 0204,x` (B + Select)
- file 1 $8612: `ldy 96; cpy #06; beq 861F; cpy #FF; beq 861F; sec; sbc #01; sta 0200,x` (B + Select)
- file 1 $9870: `lda 96; and #0F; cmp #06; bne 98CD; lda B6; beq 9882; jsr 7901; jmp 7875` (B + Select)

### Words in the program

The text ROUND SELECT belongs to the ordinary menu after GAME SELECT.

### Read again: no round select

The table of the title steps is `$27`: one step waits until Start is let go, the next one waits for Start **or** for `$B7` = $94 exactly. With $94, `$93` gets its low bits set and the program goes on at the same place as with Start. In the title steps `$93` is only used to leave out the colour changes and to skip hiding the sprites. The other places that read `$93` belong to a later part of the program that first sets `$93` to 0 itself ($9CCB). So an earlier version of this file was wrong about a hidden round select; the text ROUND SELECT belongs to an ordinary menu.

To test: title, Select + Up + Right: `$93` low bits = $0F and the title ends without Start.

### Two codes on the title

The addresses are places in file 1 as `tools/rd.py` counts them; the running address is $2010 lower. $EF39, title (`$27` = 2): every fourth frame `$B7` is compared with a list that also holds the 00 between two presses. `$1E` counts; a wrong value makes it $80.

- `$33` = 0: list $F053, 27 values `01 00 01 00 02 00 02 00 01 00 02 00 01 00 10 00 10 00 20 00 20 00 80 00 40 00 80`; `$632A` = $80, colour $2A.
- `$33` = 2: list $F06E, 29 values `01 00 02 00 80 00 40 00 01 00 02 00 80 00 40 00 42 00 41 00 82 00 81 00 03 00 10 00 20`; `$6329` = $80, colour $26. Only $F13F sets `$33` = 2: Start or Select at $F0ED, in step `$27` = $38, while the title comes back after the demo.

$8BC2, GAME SELECT: Start with A, B or both puts 1, 2 or 3 into `$26`; without `$6329` bit 0 is taken away, without `$632A` bit 1. $9429: bit 0 skips the test whether an enemy touches the hero ($919C). $A872: bit 1 takes the second table of the pieces ($BB0A instead of $BACA), where pieces that look like bricks or like nothing have pictures of their own.

Seen in MesenCE (31 December 2026): code 1: `$1E` = $FF, green lines; B + Start on GAME SELECT: `$26` = 2, and in round 1 marks stood on two false bricks. Control run without the code: `$26` = 0, no marks. Code 2 after the demo, with Start 5 frames after the title step began (the wait before the demo was cut short by hand): `$33` = 2, `$1E` = $FF. Start 40 frames after the step began, or no Start: `$33` = 0. With `$33` = 2 set by hand, code 2 and A + Start: `$26` = 1. `$26` = 1 by hand in round 1: three enemies stood at the hero and he lived; without it he died. The first game has the same system with other lists.
