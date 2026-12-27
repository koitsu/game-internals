# Samurai Sword (J) (disk)

Samurai Sword (Japan).fds

- MD5: 10c49f3e6b9cefd4769c52e044aa7692
- SHA1: 80cf0a44aed8545942d9e4f61bcf2c9fe60b1a44
- SHA256: ec0ddaf90f601f9ed166794a742e9558b6d65cb0ac442ed875155d9f1dc4bdaa

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 8 $7E7E: `lda F5; cmp #40; bne 7E90; inc 07; ldx 07; cpx #03; bne 7E90; ldx #00`
