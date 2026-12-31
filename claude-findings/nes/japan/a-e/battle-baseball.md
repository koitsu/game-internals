# Battle Baseball (J)

Battle Baseball (Japan).nes

- MD5: 0477b677111181da841fd16424745f22
- SHA1: f914daafb1a61a5a3a9779d4ccbf67015fec23d1
- SHA256: 05eb07849254b8d9520d2455c97b23af779d93190a647be727b01c89f89931cb

## Secrets

### Sound test

1. On the title screen hold **A + B + Start + Up**.
2. The SOUND TEST opens, with numbers for the music (BGM) and the sound effects (SE).

Confirmed: tried in the emulator.

**A + B** on controller 2 also does something in this menu; what it does is not known.

The rest of the game was only checked by a script.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C9DB, RESET $FEC1, IRQ $FEC0.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 31 $CB1F. Buttons in `$10`, `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden menu

Hold **A + B + Start + Up** ($D8) when the game starts: bank 31 or the last bank goes to $C0EB, a hidden menu. **A + B on controller 2** copies values there. What the menu contains was not worked out.

Seen in MesenCE (26 December 2026): it is a **SOUND TEST** with BGM and SE numbers. Hold the four buttons on the title screen.

### Other places with more than one button

- bank 31 $C0CE: `lda 24; cmp #D8; bne C0EB; lda #18; ldy #80; jsr C974; jsr C97D; lda 2A` (A + B + Start + Up)

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 25 $84C3: "MINATO"
