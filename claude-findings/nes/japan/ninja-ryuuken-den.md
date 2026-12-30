# Ninja Ryuuken Den (J)

Ninja Ryuuken Den (Japan).nes

- MD5: 026592190eb40035a3dd03e6d47aa702
- SHA1: fcd14af737d32eb33081262b91c609bea861aa77
- SHA256: 34e2b5b37349bac6217eb36532b3a7709d6eb0995e8e4410b6944bc5a00b6494

## Secrets

### Sound test

1. On the title screen hold **A + B + Select + Down + Left**.
2. Press **Start** and keep the five buttons held.

The sound test comes instead of the game.

Confirmed: tried in the emulator.

### Leftover: a stage select

The program still has a sound and stage select (**A + B + Up + Start**), but the line that would start it was taken out. You cannot reach it.

Confirmed: with the missing line put back in the emulator, the select appears and takes a number. In the real game it cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F907, RESET $FFDA, IRQ $FA0C.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 5 $9CEA, bank 7 $E811. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test and stage select

**Sound test.** On the title screen hold **A + B + Select + Down + Left** (`$28` = $E6). Bank 4 $8059 does not go on to $80AE as usual but runs the code between the two, the hidden sound test.

**Stage select.** Hold **A + B + Start + Up** (`$28` = $D8) when the game starts. Bank 7 $C0F5 then draws a number with $F0E0 and lets you change it: first `$0600`, then the stage `$6D`.

### Other places with more than one button

- bank 4 $8059: `lda 28; and #E6; cmp #E6; bne 80AE; lda #00; sta 038B; sta 038D; sta 038E` (A + B + Select + Down + Left)
- bank 5 $A083: `lda 28; cmp #81; beq A0BC; bne A0A3; lda 28; cmp #82; beq A0BC; bne A0A3` (A + Right)
- bank 5 $A08B: `lda 28; cmp #82; beq A0BC; bne A0A3; lda 28; tax; cmp #82; beq A0BC` (A + Left)
- bank 5 $A093: `lda 28; tax; cmp #82; beq A0BC; and #08; bne A0A8; txa; and #04` (A + Left)
- bank 7 $C0F5: `lda 28; cmp #D8; bne C110; lda #00; sta 01; lda #04; jsr F0E0; lda 01` (A + B + Start + Up)
- bank 7 $C15B: `lda 28; and #93; cmp #81; beq C172; cmp #82; beq C177; cmp #10; bne C11F` (A + Right)
- bank 7 $EBE8: `lda 28; cmp #81; beq EC21; bne EC08; lda 28; cmp #82; beq EC21; bne EC08` (A + Right)
- bank 7 $EBF0: `lda 28; cmp #82; beq EC21; bne EC08; lda 28; tax; cmp #82; beq EC21` (A + Left)

### Read again

- **Sound test:** the title is scene 0 of bank 4 $8046. The held buttons are looked at only after Start has ended the title ($8128 new Start, $813E), so holding them without Start does nothing (an earlier try had no effect). Then `$5C` = 5, `$038F` = $9A, `$038A` = $0F and the program goes to $BF98 with X = $43.
- **Stage select:** nothing calls bank 7 $C0E9. After the call at $C0D3 there are three empty instructions (NOP) where the call must have been. It was removed.

To test: title, hold A + B + Select + Down + Left, press Start, keep holding: `$5C` = 5, `$038F` = $9A.

Seen in MesenCE (26 December 2026): A + B + Select + Down + Left held on the title, then Start: `$5C` = 5, `$038F` = $9A and the line SOUND 00 on the title.

Seen in MesenCE (26 December 2026): the call was put back in the emulator memory only (JSR $C0E9 over the three NOPs at bank 7 $C0D7). With A + B + Up + Start held when the first stage began, the screen showed SOUND 00; Start there gave SCENE 00. A held with Right raised the number, and Start wrote it to `$6D` (05 and 0D were tried). The next stage was not played.
