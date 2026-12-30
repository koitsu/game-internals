# Thunderbirds (J)

Thunderbirds (Japan).nes

- MD5: f2bc3114b0b319c6e244dc4d57c0edbd
- SHA1: c0253d05858c80c0acc92931b8287c39d3d15824
- SHA256: 5a4703dc92f0eb9fa8e22dfdba4aef2547638e34471646284338d6d3b00736f5

## Secrets

### Stage skip

1. In a stage pause the game.
2. Hold **A + B + Select + Up + Left**.
3. Press **Start**. The stage should end.

Tried in the emulator: the game accepts the combination in the first flying stage. The end of the stage itself was not seen here, but in the American version the mission ended at once.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D1A9, RESET $D000, IRQ $D240.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D498. Buttons in `$7D`, `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip in the pause

Pause the game and hold **A + B + Select + Up + Left** (`$7E` = $EA), then press Start: bank 7 $DDC0 sets bit 7 of `$87`. The stage ends the same way as at bank 3 $A1E5, which sets the same bit.

Seen in MesenCE (26 December 2026): the combination in the pause of the first flying stage sets bit 7 of `$87` ($80), as in the American version, where the mission then ended at once. The end of the stage itself was not seen here.

### Other places with more than one button

- bank 7 $D0A7: `lda 7E; cmp #0A; beq D0B0; jmp D0D8; lda #00; sta 7D; lda 7D; beq D0B4` (Up + Left)
- bank 7 $D95D: `lda 7E; cmp #60; beq D9A8; jsr DA01; jsr DA6B; txa; pha; tya` (B + Select)
- bank 7 $D9AB: `lda 7E; cmp #60; beq D950; lda 0147; and #80; bne D9D4; jsr DABD; cmp #F2` (B + Select)
- bank 7 $DDD0: `lda 7E; eor #EA; bne DDDC; lda 87; ora #80; sta 87; jmp DDB6; lda #04` (A + B + Select + Up + Left)
