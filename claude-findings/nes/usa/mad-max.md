# Mad Max (U)

Mad Max (USA).nes

- MD5: f8ce0dbbe7a67ce7ea94bc9c8e2f8424
- SHA1: f4ddf42a8155148959c8711bc994bb008b839977
- SHA256: 498def79723be90e352ad329be3c0ee57e21fb486f0b35a4f595b677d04f5a3b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F200, RESET $F26A, IRQ $F253.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F405. Buttons in `$02`, `$27`, `$28`, `$2A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $8738: `lda 02; cmp 8B28,y; bcc 8725; dec 5B; jsr FC3E; rts; dec 5B; jsr 8D4D`
