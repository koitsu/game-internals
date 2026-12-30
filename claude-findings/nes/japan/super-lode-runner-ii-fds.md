# Super Lode Runner II (J) (disk)

Super Lode Runner II (Japan) (Disk Writer).fds

- MD5: fef13c16931b5b9457d8beb3ba5c9007
- SHA1: f91495bf76b7e1a6d4ab29c9c1816009d9608f4e
- SHA256: d7c7e77bdb71dd7795a1cf144748be2a40b50b28617178ae42bbce7d7cdaef78

## Secrets

### Another way to leave the title

1. On the title screen, with no other button held, hold **Select + Up + Right**.

The game goes on as if you had pressed Start, only without the fading of the colours. No other gain was found.

Tried, but it did not work: nothing special was seen. The code explains why: there is no round select behind it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at file 1 $8457, file 1 $DE13. Buttons in `$B7`, `$3C`, `$96`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Hidden menu line

On the title menu hold **Select + Up + Right** (`$B7` = $94): the low bits of `$93` are set. With them set, the menu entries lead to other places, and a text ROUND SELECT is in the file. So the combination opens the round select. The first Super Lode Runner has the same.

### Other places with more than one button

- file 1 $81B7: `lda B7; cmp #94; bne 81C6; lda #0F; ora 93; sta 93; jmp 61BC; lda B7` (Select + Up + Right)
- file 1 $AAAE: `lda 3C; cmp #18; bne AABA; inc 3D; lda #00; sta 3C; jmp 89CC; ldx 75` (Start + Up)
- file 1 $85CA: `ldy 96; cpy #06; beq 85D7; cpy #FF; beq 85D7; sec; sbc #01; sta 0204,x` (B + Select)
- file 1 $8612: `ldy 96; cpy #06; beq 861F; cpy #FF; beq 861F; sec; sbc #01; sta 0200,x` (B + Select)
- file 1 $9870: `lda 96; and #0F; cmp #06; bne 98CD; lda B6; beq 9882; jsr 7901; jmp 7875` (B + Select)

### Words in the program

These words were found as text: ROUND SELECT. They can be part of an ordinary menu; see above.

### Read again: no round select

The table of the title steps is `$27`: one step waits until Start is let go, the next one waits for Start **or** for `$B7` = $94 exactly. With $94, `$93` gets its low bits set and the program goes on at the same place as with Start. In the title steps `$93` is only used to leave out the colour changes and to skip hiding the sprites. The other places that read `$93` belong to a later part of the program that first sets `$93` to 0 itself ($9CCB). So the words above about menu entries and a round select are wrong; the text ROUND SELECT belongs to an ordinary menu.

To test: title, Select + Up + Right: `$93` low bits = $0F and the title ends without Start.
