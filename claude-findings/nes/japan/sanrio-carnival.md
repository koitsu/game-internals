# Sanrio Carnival (J)

Sanrio Carnival (Japan).nes

- MD5: e04532cc64ba5f9803e1398fee3603dd
- SHA1: 9ed2bb97085a284721f4bbf33ffebdc225c9a700
- SHA256: 970720f1e0126d3ce41a71ff1a391855ae3dc74b78947ec83c6a2d5cea2a5a38

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C0BB, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $ED83. Buttons in `$024D`, `$0208`, `$0209`, `$020C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $EDDB: `lda 020C; and EE7A,x; cmp EE7E,x; bne EDE9; inc 0204,x; dex; bpl EDC6; ldx #07`
