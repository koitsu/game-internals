# Golf (J)

Golf (Japan) (En).nes

- MD5: a9c717fb3886c6fcd63f0d16751dc0f1
- SHA1: cf50b7e8faee51bcc174a9db6a908726a7c2ffe7
- SHA256: 206b121ffb753ce0d3df69088a054c8375c8303631266ac7d1306075d04d5b8a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0A6, RESET $C000, IRQ $C0C4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C5A7, bank 0 $CFEF. Buttons in `$30`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $C5DB: `lda 30; cmp #02; bne C5ED; inc 17; lda 17; cmp #0E; bcc C5F5; lda #00`
