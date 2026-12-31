# My Life My Love - Boku no Yume - Watashi no Negai (J)

My Life My Love - Boku no Yume - Watashi no Negai (Japan).nes

- MD5: 395f8a078ab1d0694966a77e1d416a2c
- SHA1: 94d5ada7c2fa12157ad4a0b9842a6d26090fe84a
- SHA256: b362bb4179c091e26d064b7285e632778642750f8fce9b2c59c95dc4b780ff8f

## Secrets

None found. The word DEBUG in the game belongs to the credits: it names the people who tested the game.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $F908, RESET $F800, IRQ $FC0A.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C25C. Buttons in `$44`, `$01`, `$0A`, `$03`, `$00`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

DEBUGGER is a line of the credits, at bank 0 $B26E.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 9 $B612: `lda 00; cmp B627,y; bcc B5ED; cmp B631,y; bcs B5F8; jsr C00F; and #1F; bne B5ED`
- bank 11 $9905: `lda 00; cmp (A6),y; php; sbc (A7,x)`
- bank 11 $9B1A: `ldx 02; inx; cmp (A7),y; beq 9AF2; tay`
- bank 15 $EFB1: `lda 02; cmp (00),y; iny; bcc EFBE; lda (00),y; cmp 02; bcs EFC6; inx`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
