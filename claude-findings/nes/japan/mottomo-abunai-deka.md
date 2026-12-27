# Mottomo Abunai Deka (J)

Mottomo Abunai Deka (Japan).nes

- MD5: dd280bff6b0e50fff1b4a8ce92f256cf
- SHA1: e9637724910b6799f07941d69a8f78e64a26ead5
- SHA256: a14002b5e3dd47b4eb46a2d0df58f96354e0fbd0caf2a09e8233ea5d490d1b89

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C08C, RESET $C008, IRQ $C008.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C2EB. Buttons in `$3F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $C4A2: `lda 3F; and #CF; cmp C687,x; lda #FF; sta 5C; jmp C4B7; inc 5C; lda #FF`
