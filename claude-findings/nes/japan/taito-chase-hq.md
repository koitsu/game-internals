# Taito Chase H.Q. (J)

Taito Chase H.Q. (Japan).nes

- MD5: 83bdf48633038fbf631600a9eab032c7
- SHA1: 3e79c57af5045bcb5b1d499f7e678ed6a8935cbd
- SHA256: c66b675d30d9f81f3678d1170898c0c7292ea5bcd693741568991649e3c07206

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C713, RESET $FFE0, IRQ $C7EC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C869, bank 7 $DFC9. Buttons in `$20`, `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $A00B: `lda 20; cmp A02C,x; beq A018; inx; dey; bne A00D; tya; rts`
