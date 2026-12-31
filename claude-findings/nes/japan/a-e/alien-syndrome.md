# Alien Syndrome (J)

Alien Syndrome (Japan).nes

- MD5: a72cf36eaa29551487c828e6273b3249
- SHA1: ab10dbdd482341bd8545168f24560cb7e4f1c97c
- SHA256: 14f391b5dbc8a0858efa1f13929d81923350aea0253232f055d8d7166a05fec3

## Secrets

### Round select

1. On the title screen hold **Right on controller 2**.
2. Press **Start + Down on controller 1** together.
3. ROUND NO 1 appears. **Up** raises the number. **Start** goes on to the choice of Ricky or Mary, and the game begins in that round.

Confirmed: tried in the emulator.

There is one more combination in the program, **A + Up** on controller 1 with **Down** on controller 2 on the next screen. It does nothing in the finished game.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C004, RESET $FFD9, IRQ $C003.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $F9CC. Buttons in `$0336`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Two controllers

- On the title screen press **Start + Down on controller 1** with **Right on controller 2** held: `$1A` = 1 (bank 4 $8237).
- **A + Up on controller 1** with **Down on controller 2**: `$03B8` = 0 (bank 4 $8587).

What the two change was not worked out.

Seen in MesenCE (26 December 2026): Start + Down on controller 1 with Right on controller 2, pressed on the title screen, opens a **round select** ("ROUND NO 1"). Up raises the number (three presses gave ROUND NO 4), Start goes on to the choice of Ricky or Mary and the game begins. What A + Up with Down on controller 2 does was not found out.

### Other places with more than one button

- bank 4 $8237: `lda 0336; cmp #14; bne 8249; lda 0337; cmp #01; bne 8249; lda #01; sta 1A` (Start + Down)
- bank 4 $8587: `lda 0336; cmp #88; bne 859A; lda 0337; cmp #04; bne 859A; lda #00; sta 03B8` (A + Up)

### Read again in the code (26 December 2026)

**A + Up with Down on controller 2 has no effect.** It is read on the screen where you choose the player (bank 4 $8579, a new press of A or B in `$033A`). It writes 0 to `$03B8`. Everything that uses `$03B8`:

- $F37C: when it is not 0, the word at $F39D, **FREE**, is drawn instead of the number of lives.
- $CEF0 and $CFDC: when it is not 0, no life is taken away.
- Written only at $CA40 (0) and $8597 (0). The memory is cleared at the start, so it is always 0.

So this was the makers' switch for endless lives ("FREE"). In the cartridge it writes 0, the normal value: it was switched off. To see it, write 1 to `$03B8` by hand in play.
