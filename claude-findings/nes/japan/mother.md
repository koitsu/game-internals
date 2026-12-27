# Mother (J)

Mother (Japan).nes

- MD5: bf1e0bc9c390fdbb2b3ca22d784db7d2
- SHA1: abd9710251cc5c99152f87b0b4078a3a40fe2950
- SHA256: ac14a63c080d810adcc1f43c102fcab8740425bd7404050216790aedc396ee2b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F892, RESET $FF40, IRQ $FE7B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FEC3. Buttons in `$C0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 13 $AFDA: `ldy C0; cmp (FD),y; cmp E4D0,y; ldx 01; txs; ldy #94`
