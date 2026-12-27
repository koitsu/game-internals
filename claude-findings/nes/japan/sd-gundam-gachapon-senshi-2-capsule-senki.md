# SD Gundam - Gachapon Senshi 2 - Capsule Senki (J)

SD Gundam - Gachapon Senshi 2 - Capsule Senki (Japan).nes

- MD5: 166b069427bbc75f41a42c0330c1f1de
- SHA1: 30c8796dfe781c937f9512450989c4d4fe3f1bb7
- SHA256: 9b1a2a12a79a136a0cc3feb7bccec3b9ba2e43b618806cb4aacf9673d36e05e7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC6E, RESET $F9C1, IRQ $F8DE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EE95. Buttons in `$99`, `$18`, `$96`, `$98`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 6 $B6D8: `lda 18; asl; eor (1C),y; eor 1B; bpl B6FB; lda (1C),y; bit 18; bvc B6EC`
