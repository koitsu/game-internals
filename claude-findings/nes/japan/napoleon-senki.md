# Napoleon Senki (J)

Napoleon Senki (Japan).nes

- MD5: 8f44f54613610d6e1ebb3814b22e0537
- SHA1: 85a8394f0e6b377d9c722230cd71e0997dd69ec7
- SHA256: 4ba4001607c1fec4d0206309602733fa134614d2a34c886280ef166bc4095cb6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 77, 8x16K PRG, 4x8K CHR. NMI $FDC6, RESET $FD5F, IRQ $FD5F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $BEEC, bank 3 $BEEC. Buttons in `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 4 $83E5: `lda 0B; inc AA; eor (FD),y; ror; ldy 1F; txs; lda #42; sbc 90AA,y`
