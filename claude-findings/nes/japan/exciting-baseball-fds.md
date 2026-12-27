# Exciting Baseball (J) (disk)

Exciting Baseball (Japan).fds

- MD5: 78fe1042f00bf119d486a2c2972e27ed
- SHA1: d02b34dceb2b54b53d4494b5039bbf88f6067f88
- SHA256: 8c090665a1c3601c25b9401fc3fca3403253d1143f5cd5cb3d604353fa7c894f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F7`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 10 $705B: `lda F8; cmp #01; bne 7052; beq 7052; inc 0512; lda 0512; cmp #09; bne 70A1`
