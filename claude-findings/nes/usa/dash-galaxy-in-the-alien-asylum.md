# Dash Galaxy in the Alien Asylum (U)

Dash Galaxy in the Alien Asylum (USA).nes

- MD5: 019c65f48d3cfb8e9913ec7693a88640
- SHA1: 8cba1079f4b539d26993fafb9fe93d863f1a7af5
- SHA256: 5fa577ab876c838ee70e735ea34e5fb6d3ad1accd0d67ff8b875c681f712f0bb

## Secrets

### Level select

1. On the title screen hold **B + Select + Up + Left**.
2. The title shows "SELECT STARTING LEVEL: 00". Choose a level.
3. Press **Start**.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $919B, RESET $90AC, IRQ $9295.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $9358. Buttons in `$053E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage select

On the title screen hold **B + Select + Up + Left** (`$053E` = $6A): bank 0 $9D15 goes to $9D48, a hidden choice of the stage. Start leaves it.

Seen in MesenCE (26 December 2026): the title shows "SELECT STARTING LEVEL: 00". Start then begins the game at that level.

### Other places with more than one button

- bank 0 $9D15: `lda 053E; and #6A; cmp #6A; bne 9D27; jsr 9D48; lda #00; sta 055F; rts` (B + Select + Up + Left)
