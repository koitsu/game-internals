# Gorby no Pipeline Daisakusen (J)

Gorby no Pipeline Daisakusen (Japan).nes

- MD5: 3469b586bab30a009c9eafee4d8967ae
- SHA1: 99eb531812699f9f6043e6f2d7b084bea8baa784
- SHA256: 27911b94bb4960f8fe2f54d03b1782de3ec1cfb2db06cb91bf048d104dbdde47

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9246, RESET $8000, IRQ $9246.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $99D3. Buttons in `$18`, `$11`, `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $AA70: `lda 18; cmp #02; bne AA79; inc 0583; and #D0; bne AAD0; ldx #00; lda 18`
