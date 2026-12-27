# The Miracle Piano Teaching System (U)

Miracle Piano Teaching System, The (USA).nes

- MD5: cfed80e296c25f4421a7651b822dbe35
- SHA1: 0d0cf1cd850416fbd2986a00c8344b82cad62eb1
- SHA256: b1aba746cb4e028a242f40ddf1935362e64aaa7d0a58c555d79b0c078e78283e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 11 $95FF, bank 11 $96EE. Buttons in `$1A`, `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $AC61: `ldy 1A; inc B0,x; cmp (7D),y; lda E97B`
