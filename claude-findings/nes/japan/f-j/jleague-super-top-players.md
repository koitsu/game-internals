# J.League Super Top Players (J)

J.League Super Top Players (Japan) (Datach).nes

- MD5: 402b4394e44883c2965f07d8501087fb
- SHA1: 432d9e4f6c38229f2603c3109c6b3dc39365266c
- SHA256: 608a3882b8066539a23185c05052fd3f166638be5466ef49911a493cafd8bc54

## Secrets

None found. The word DEBUG in the game belongs to the credits: it names the people who tested the game.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $C0ED, RESET $C001, IRQ $C18D.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8252, bank 15 $CAF5. Buttons in `$49`, `$47`, `$00`, `$10`, `$4A`, `$01`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The word DEBUG

It is a line of the credits, at bank 0 $B95C.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 15 $E252: `lda 47; and #08; beq E2A4; lda 47; and #04; beq E2A4; lda 47; and #02`
- bank 15 $E25E: `lda 47; and #02; beq E286; lda 47; and #20; beq E286; lda 47; and #40`
- bank 15 $E264: `lda 47; and #20; beq E286; lda 47; and #40; beq E286; lda #1E; sta 50`
- bank 11 $97C9: `lda 00; cmp 97F3,x; lda 01; sbc 97F4,x; bcc 97E4; txa; clc; adc 02`

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
