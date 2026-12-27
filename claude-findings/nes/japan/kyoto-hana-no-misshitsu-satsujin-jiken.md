# Kyoto Hana no Misshitsu Satsujin Jiken (J)

Kyoto Hana no Misshitsu Satsujin Jiken (Japan).nes

- MD5: 043a089faa9280e64b4d1e020caf326b
- SHA1: 5a4e9b6457339223cd3956e218f59a9fef77436b
- SHA256: 161a77407905ca22a5e53db56641436f4bc1d2376417c6bdb1d5aaaf7098988c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C100, RESET $E100, IRQ $E791.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E2CC. Buttons in `$00`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $CC81: `lda 17; cmp #01; bne CC8C; inc 50; jmp CC8E; dec 50; ldy 50; bmi CC9E`
