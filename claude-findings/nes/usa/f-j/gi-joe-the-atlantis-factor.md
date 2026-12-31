# G.I. Joe - The Atlantis Factor (U)

G.I. Joe - The Atlantis Factor (USA).nes

- MD5: 2d3a603b580c41dd7a81a14b91f79267
- SHA1: f1e511789b5a9dc039bd79b853307432e68de5b0
- SHA256: 6a94c5741edc51ee199ca24c4f11768409784978c64d13d2ec4a9375d63274dc

## Secrets

### A test button that is switched off

The program still has a button combination of the makers: **Select + Left** finishes the area. It was meant for the game itself, not for the password screen, and is switched off in the cartridge.

Tried, but it did not work: it is blocked in the finished game (found by reading the code, not by a test).

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F3C1, RESET $F336, IRQ $F9CF.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $F9C2. Buttons in `$E6`, `$5A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Password screen shortcut (wrong place, see below)

On the password screen **Select + Left** sets `$BB` to $21. With one of its three high bits set, bank 6 $8350 no longer lets the time or the energy run down there. What the mode is was not worked out.

### Other places with more than one button

- bank 6 $9FCD: `lda E6; and #84; cmp #84; bne A03C; lda #01; sta 4B; jsr D25D; lda 46` (A + Down)
- bank 6 $8386: `lda 5A; and #22; cmp #22; bne 8392; lda #21; sta BB; rts; lda 074A` (Select + Left)

### Read again in the code (26 December 2026)

Bank 6 $8382: `lda #$00; beq $8392` always jumps over the check of Select + Left. The place is part of the game loop, not of the password screen. `$BB` = $21 is the value for a finished area; that is why time and energy stop then. Nothing to test.
