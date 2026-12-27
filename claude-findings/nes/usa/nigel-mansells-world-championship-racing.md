# Nigel Mansell's World Championship Racing (U)

Nigel Mansell's World Championship Racing (USA).nes

- MD5: 4ed2a428d4801c2c770b509bf07edc7b
- SHA1: e7ab24509050bfcc919b15594c49f9c85ea84c54
- SHA256: 3b500bac83024f06f33c682710d48e0fa461c0fff50bb6fb7486dc330cb994fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0104, RESET $C000, IRQ $0314.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $A735, bank 7 $E7EA. Buttons in `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $ACB3: `lda 17; cmp #10; bne ACD6; lda 0690; bne AD06; inc 0690; lda 1D; bpl ACD3`
