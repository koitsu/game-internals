# SD Gundam Gaiden - Knight Gundam Monogatari 2 - Hikari no Knight (J)

SD Gundam Gaiden - Knight Gundam Monogatari 2 - Hikari no Knight (Japan).nes

- MD5: 9ab184b2daa2611465582e103d1f122a
- SHA1: 2e67761e005e3bfecee4cde3abb3e88a8e0a6cae
- SHA256: 7b01e9f433e47f82fdc1aca41c9e3e192ba2c28366d165010fdde6c5a739674b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $C9B3, RESET $C278, IRQ $CC1D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C6E0. Buttons in `$23`, `$25`, `$26`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 2 $8531: `bit 25; and 26; eor (51),y; eor (51),y; plp`
