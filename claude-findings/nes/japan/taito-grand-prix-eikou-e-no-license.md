# Taito Grand Prix - Eikou e no License (J)

Taito Grand Prix - Eikou e no License (Japan).nes

- MD5: 4414f12417ac00eb9dc35a815ddfd64f
- SHA1: d43088d09de229c6abdb34624f616edd6edfbf7b
- SHA256: ebf6dc0f486c2105f83f4d0127f01fbb23a5928a4be68270df092771adf98169

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $E298, RESET $E220, IRQ $E220.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E489. Buttons in `$10`, `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 3 $B4C7: `lda 02; ora (04,x); cmp (D0),y; stx 97,y; ora (03,x)`
