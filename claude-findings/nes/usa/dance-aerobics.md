# Dance Aerobics (U)

Dance Aerobics (USA).nes

- MD5: deba372162824f28e50e5a906ca19d5d
- SHA1: 7516a519dd44c564c864ea52766e78bef5eefe13
- SHA256: bfb2a5e5e3c0f0d7fcbed9508a5c072e17b34e7de27957cfcda590d403b5514e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 4x16K PRG, 4x8K CHR. NMI $FC76, RESET $FFD8, IRQ $C0C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $F8E2, bank 3 $F955. Buttons in `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 3 $FB21: `lda 11; and #C0; eor (14),y; sta 0202,x; iny; rts; sta 10; lda 10`
