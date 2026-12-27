# Honoo no Toukyuuji - Dodge Danpei 2 (J)

Honoo no Toukyuuji - Dodge Danpei 2 (Japan).nes

- MD5: 56ab159c03869ae06f1439497d97092c
- SHA1: c8132a722875937dd7c49ccf76ec4c2eb9a123bf
- SHA256: 8bad67c4a77703f2b00d41eeece1457c5249a23e3090ceba2682a2721d67ad7d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 69, 16x16K PRG, 32x8K CHR. NMI $F645, RESET $F536, IRQ $F816.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $9D85, bank 3 $97E8. Buttons in `$F5`, `$F7`, `$11`, `$F8`, `$26`, `$040E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $8CBB: `lda 91AD,y; eor 26; bne 8D08; lda #80; sta 29; lda #00; sta 27; lda 24`
