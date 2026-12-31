# Pro Sport Hockey (U)

Pro Sport Hockey (USA).nes

- MD5: d10379082a05761c89bbfe865ce4ac0e
- SHA1: 023855829d60da990d5b9eca775d2b5012d52fb6
- SHA256: 49da8c59e4cadda2e8d8d56e10228c46c862a8746a57a7d2d00b0e85effb1759

## Secrets

No secret that you can use was found. The game has a music test and a screen that shows the players' movements, but nothing in the finished game opens them.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 118, 8x16K PRG, 16x8K CHR. NMI $F887, RESET $FD14, IRQ $FA84.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E2E6. Buttons in `$6B`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $BA5A: `lda 00; and BC4C,x; eor BC4D,x; and 01; ldy #05; ldx #00; lsr; bcc BA6C`

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $FD60: "TakePong "

### The music test cannot be reached

The music test is screen $0D in the list at bank 6 $8020 (start $820B and bank 7 $C39C, controls $C430, drawing $C475). Screens are chosen with `jsr $E313` (A = number). All callers were read and none of them uses $0D. The viewer for player movements ($C06F, screen 2) is not chosen either.

The Japanese version, [USA Ice Hockey in FC](../../japan/u-z/usa-ice-hockey-in-fc.md), is the same.
