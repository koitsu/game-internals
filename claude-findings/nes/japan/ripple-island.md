# Ripple Island (J)

Ripple Island (Japan).nes

- MD5: dd7268d00e002096a4eb8675865999ee
- SHA1: 1b4a5e3983bb40bb91bf7ff1284e3e8c318a7e87
- SHA256: 59e95d78ca2f8ac08de708460098fdefa093c2eeb31d7aac99d9def3eeeec996

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FEF6, RESET $FFF0, IRQ $FFC8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FBFD. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $F083: `lda F5; cmp #01; bne F092; inx; cpx 4A; beq F0B1; bcc F0B1; bcs F0B3`
