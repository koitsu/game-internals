# Monopoly (U)

Monopoly (USA).nes

- MD5: 44dffe9378e5dac4170e74867da36d0e
- SHA1: 8b152d1948ce4113f06757d2f33c2dab9d5e7ccd
- SHA256: fe0b5b5ab5b6e6ab77c712e5dc24cbd47f3e1ac6c6e3a75a9b50640b63a36c77

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C005, RESET $FF70, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2F2. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 5 $80FF: `lda 00; cmp (7C),y; ldx 00; lda A77C,y`
