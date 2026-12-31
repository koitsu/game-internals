# Thunderbirds (U)

Thunderbirds (USA).nes

- MD5: d291869d4d6ccf2c59e8fae7b5bcda05
- SHA1: 155108009fbf581e5dbb115a64dc29a4fa47f87d
- SHA256: 35f7b23437340133ead7dbcbf9a9bd3f6d82cf2ff1150e0e63908c453b353bbb

## Secrets

### Skip a stage

1. Press **Start** to pause.
2. Hold **A + B + Select + Up + Left** and press **Start**.
3. The mission is over at once, as if you had finished it.

Confirmed: tried in the emulator in the first flying stage.

The Japanese version has the same code.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C7A9, RESET $C600, IRQ $C85B.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $CAB5. Buttons in `$7D`, `$7E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip in the pause

Pause the game and hold **A + B + Select + Up + Left** (`$EA`), then press Start: bit 7 of `$87` is set. The stage ends the same way as when it is finished. The Japanese version has the same code.

Seen in MesenCE (26 December 2026): in the first flying stage, pause and press Start with A + B + Select + Up + Left held. `$87` became $C0 and the mission was over at once: the game went back to the base with the pilots.

### Other places with more than one button

- bank 7 $C6A7: `lda 7E; cmp #0A; beq C6B0; jmp C6D8; lda #00; sta 7D; lda 7D; beq C6B4` (Up + Left)
- bank 7 $CFED: `lda 7E; cmp #60; beq D038; jsr D091; jsr D103; txa; pha; tya` (B + Select)
- bank 7 $D03B: `lda 7E; cmp #60; beq CFE0; lda 0147; and #80; bne D064; jsr D155; cmp #F2` (B + Select)
- bank 7 $D468: `lda 7E; eor #EA; bne D474; lda 87; ora #80; sta 87; jmp D459; lda #04` (A + B + Select + Up + Left)
