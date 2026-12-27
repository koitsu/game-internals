# Legends of the Diamond - The Baseball Championship Game (U)

Legends of the Diamond - The Baseball Championship Game (USA).nes

- MD5: 3159fc44b4780d9d8cbdee0008000419
- SHA1: 8a2be81ee080791a3d63a76d879d2cc4d4a4c8fc
- SHA256: cb9fd69873ce3ce5e3dc07292201a914936351cca127f564f82d1a09db932c50

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E002, RESET $E100, IRQ $E005.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E53C. Buttons in `$49`, `$BE`, `$BD`, `$BB`, `$45`, `$BC`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 4 $A2A0: `lda BE; cmp #01; bne A2AE; ldy #00; jsr E03E; inc 0662; rts; lda 0663`
