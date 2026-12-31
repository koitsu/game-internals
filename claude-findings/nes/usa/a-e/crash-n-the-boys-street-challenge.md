# Crash 'n' the Boys - Street Challenge (U)

Crash 'n' the Boys - Street Challenge (USA).nes

- MD5: 83123c406816e2e370aec254e020411e
- SHA1: 226b75231dfaddef67850325bbc8efbb5e061ab5
- SHA256: 71f047f7b4210aac325a0b979a406309424bf56441d800f7e95765465faaf079

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

The word CHEAT is only part of the description of two items in the shop.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FFF1, RESET $FFF4, IRQ $FFF7.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F5FA. Buttons in `$05`, `$04`, `$0471`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word CHEAT: shop text

Bank 5 $9580 and $95CE: "THIS ITEM LETS YOU CHEAT", the descriptions of two items (oil on the opponent's course, tacks on his track). It is ordinary game text.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 4 $A893: `lda 27; and #7F; cmp #14; bne A8A9; lda 0058,x; and #7F; cmp #27; bne A8A9` (Start + Down)
- bank 4 $A951: `lda 27; and #7F; cmp #1A; bne A97A; lda 0058,x; and #7F; cmp #15; bne A97A` (Start + Up + Left)
- bank 7 $D9FE: `lda 27; cmp #05; bne D9EB; rts; ldy #00; sty 27; ldy 0329; lda 030B,y` (Down + Right)
- bank 7 $DA29: `lda 27; cmp #05; bne DA17; rts; jsr DAAE; lda AD12,y; sta 28; lda AD13,y` (Down + Right)

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
