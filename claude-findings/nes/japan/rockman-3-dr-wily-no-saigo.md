# Rockman 3 - Dr. Wily no Saigo! (J)

Rockman 3 - Dr. Wily no Saigo! (Japan).nes

- MD5: b24d6fb41b89a7575093ba27882ec018
- SHA1: df033bec111bbd9466bc972cfabb79770bd27576
- SHA256: b316d6ce3a62019d64186ba6630c3751f84b5b33d3be7a69b85999bcb1dbded6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C143.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $977B, bank 15 $C550. Buttons in `$14`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 13 $9C73: `lda 00; cmp AC00,y; bcc 9C7D; iny; bne 9C6A; sty 9F; rts; tya`
