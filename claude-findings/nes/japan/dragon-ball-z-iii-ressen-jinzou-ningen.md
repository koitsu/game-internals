# Dragon Ball Z III - Ressen Jinzou Ningen (J)

Dragon Ball Z III - Ressen Jinzou Ningen (Japan).nes

- MD5: ecc673f438bf3ce00295589fef0e3c4a
- SHA1: 451874665504660ebe3e8cfc8f396862319551af
- SHA256: d42317c3c10aa57128ecc64cbf3d7745be3daf80e2e3646799c808f015780c0d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $C64D, RESET $FFD0, IRQ $C6D9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CBA9. Buttons in `$3E`, `$3C`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $86CD: `lda 3C; and #04; beq 86DE; lda 3E; and #02; beq 86DE; lda #01; jmp 869B`
