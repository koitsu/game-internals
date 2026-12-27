# Mega Man 4 (U)

Mega Man 4 (USA).nes

- MD5: 7daebae488795835f962e875ee1f75e8
- SHA1: d1a971a64288916e63cb0dfd23e3f9e894c3923b
- SHA256: 824452bc665b9c87a8e40146dcdb8b8a66efa25fbfc898354ce145719dfaf421

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The words STAGE SELECT in the game belong to the ordinary menu after a game over (CONTINUE or STAGE SELECT).

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FE00, IRQ $C149.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 31 $C388. Buttons in `$14`, `$0420`, `$00`, `$23`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words STAGE SELECT

They are part of the menu after a game over, at bank 28 $962A.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 18 $83BC: `ldx 00; sbc (CE),y; cmp (AE),y; bcs 8376; ldy B6,x`
- bank 28 $8073: `lda 00; cmp B180,y; bcc 807D; iny; bne 806A; sty 9F; rts; sty 04`
- bank 28 $806A: `lda 01; cmp B100,y; bcc 807D; bne 807A; lda 00; cmp B180,y; bcc 807D; iny`

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
