# Patlabor - The Mobile Police - Daini Shoutai Shutsudou seyo! (J) (disk)

Patlabor - The Mobile Police - Daini Shoutai Shutsudou seyo! (Japan) (Disk Writer).fds

- MD5: 1e22f90cc35cafda8e60266ad7d8ae68
- SHA1: 3c365f7f0be57534d767b68181a19f89fd59d12a
- SHA256: 035e14dae96212acde23b7d02376927cbb57df038c8e729843c8953d17e77786

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 8 $9F87. Buttons in `$12`, `$61`, `$1C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 9 $D224: `lda (1F),y; cmp 1C; beq D22F; dey; dey; jmp D20C; lda 12; and #F0`
