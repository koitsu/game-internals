# Moero!! Pro Soccer (J)

Moero!! Pro Soccer (Japan).nes

- MD5: dc8160f3c20a79d86ca5932f249aec75
- SHA1: 22b8851a54a245ce5615de91eda0eab4eb5bcb8b
- SHA256: b5391f654dc46e1182c41c14941f7271b3643e7e9f5fbaf9b451079aed760353

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $07FD, RESET $8001, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $840C. Buttons in `$00`, `$57`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 11 $A562: `lda 00,x; cli; eor 9000,y; sta (00),y; stx 87`
