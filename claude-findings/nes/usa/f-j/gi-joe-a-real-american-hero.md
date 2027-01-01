# G.I. Joe - A Real American Hero (U)

G.I. Joe - A Real American Hero (USA).nes

- MD5: b218591e99da8814e26d2f75eb8e8caf
- SHA1: f366690291bea3025ff63733f52c91632dffa445
- SHA256: fb6da50d97e9bfb20157e63c5f4721aca2115aee6d43844c8034b958ec8c5585

## Secrets

### Test buttons that are switched off

The program still has two button combinations of the makers: **A + B + Right** loses a life and **A + B + Left** finishes the area. They were meant for the game itself, not for the password screen, and are switched off in the cartridge.

Tried, but it did not work: they are blocked in the finished game. On the password screen the buttons only take you back to the title.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $EF46, RESET $EED2, IRQ $F34C.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $F339. `$5E` = held buttons of both controllers together, `$60` = new; `$EA` / `$EB` = held / new in play.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Password screen shortcuts (wrong place, see below)

On the password screen hold **A + B + Right**: `$BF` becomes $81. **A + B + Left** makes it $21 (bank 6 $80E0). The high bits of `$BF` choose another way through $80F4 than a normal password, so they start a game in a special mode. Which one was not worked out.

Seen in MesenCE (26 December 2026): on the password screen both combinations take you back to the title screen. A new game started after that looked normal (`$BF` was 0 whenever it was read). What the two values are for is still not known.

### Other places with more than one button

- bank 6 $983D: `lda EA; and #84; cmp #84; bne 9863; lda #01; sta 4D; jsr D3D4; lda 48` (A + Down)
- bank 6 $80CD: `lda 5E; and #C1; cmp #C1; bne 80E0; lda #81; sta BF; ldy D6; lda #00` (A + B + Right)
- bank 6 $80E0: `lda 5E; and #C2; cmp #C2; bne 80EC; lda #21; sta BF; lda BF; lsr` (A + B + Left)

### Read again in the code (26 December 2026)

Bank 6 $80C6: `lda #$00; and #$08; beq $80EC`. This always jumps over both button checks. The byte after `lda` was the switch of the makers. The place is part of the game loop ($807A), not of the password screen. `$BF` = $81 is the value for a lost man, $21 for a finished area. Nothing to test.

Read again on 31 December 2026: the other places are menus, the password screen, choosing the team and play. A + Down (bank 6 $983D and $A5B6) is only a jump down from a ledge. Reset ($EED2) looks at no buttons. No other code was found.
