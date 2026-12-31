# USA Ice Hockey in FC (J)

USA Ice Hockey in FC (Japan).nes

- MD5: 520a647c561b573fd21d71ef59a1be69
- SHA1: f16ad458335e11625a941f82b980c8a4928e7351
- SHA256: 3a2096ef17e3b7d090fd1b6e59979d68ce0155cd12345b7ef1fcf3a392836dfb

## Secrets

No secret that you can use was found. The game has a music test and a screen that shows the players' movements, but nothing in the finished game opens them.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $F485, RESET $FB2B, IRQ $F66F.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $DED6. Buttons in `$6B`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $BA56: `lda 00; and BC48,x; eor BC49,x; and 01; ldy #05; ldx #00; lsr; bcc BA68`

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $FB85: "TakePong "

### The music test cannot be reached

The text is at bank 7 $C086. As in the American version, the music test is a screen in the lists at bank 3 $A969 and bank 6 $8359 and $8568. Screens are chosen with `jsr $DF03`. All callers were read and none of them chooses this screen. The code at $C0CF (player movements) is not used either.

The American version is [Pro Sport Hockey](../../usa/p-t/pro-sport-hockey.md).
