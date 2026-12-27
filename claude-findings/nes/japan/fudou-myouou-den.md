# Fudou Myouou Den (J)

Fudou Myouou Den (Japan).nes

- MD5: 196c8ff8cb54d84b7a968562473de45c
- SHA1: 20d7d24de23e1b82ff4951032703ba8153520bf9
- SHA256: bf14e543a6eea5e39f0f7d4349063f0df6725d03d16c0999259c07ac14b182de

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 207, 16x16K PRG, 16x8K CHR. NMI $E2C1, RESET $E000, IRQ $E31B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E8D9. Buttons in `$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 15 $CA8B: `lda 1E; and #10; beq CAAA; lda 1E; and #C0; bne CAA1; lda 0218; bne CAA1`
