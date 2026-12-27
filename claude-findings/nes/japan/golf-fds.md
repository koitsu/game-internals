# Golf (J) (disk)

Golf (Japan) (Rev 1).fds

- MD5: 5518478491d4405d98298bc012da86a4
- SHA1: 8e84f5cc553d9bb07480bc5f92cb42e2a031eaed
- SHA256: 997df7a8fa146683a7448bb220505b454c7b1a106c00d2e43744ecfd3a0978d8

Golf (Japan).fds

- MD5: d3c9b18224b0e59f4e8a961841fd821a
- SHA1: 8a3470a4484a49dc94cfa7c5b8d568a9ed3f510a
- SHA256: 26df1fa92f9c64fa6f6e189f0b0a9279eecdfbd5e9767d5b941be5166411c00d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $A585, file 0 $AFD2. Buttons in `$30`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 0 $A5B9: `lda 30; cmp #02; bne A5CB; inc 17; lda 17; cmp #0E; bcc A5D3; lda #00`

### Version: first release

Famicom Disk System image, 1 side. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Golf (Japan) (Rev 1).fds`.
