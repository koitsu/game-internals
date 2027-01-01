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

### Take a life from your partner

In a game for two, when you have lost your last life, hold **A + B**. You take **one life from your partner** and come back at the place where your partner stands. It does not work when your partner is on the last life.

It works for both players. We do not know if the manual tells you this; the game itself does not.

Confirmed: tried in the emulator with both players. (The number of lives was set to 1 by hand before.) In a game for one it does not work.

### Leftover

There is one more combination in the program, **A + Up** on controller 1 with **Down** on controller 2 on the screen where you choose the player. It does nothing in the finished game.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C004, RESET $FFD9, IRQ $C003.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $F9CC. Buttons in `$0336`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Two controllers

- On the title screen press **Start + Down on controller 1** with **Right on controller 2** held: `$1A` = 1 (bank 4 $8237).
- **A + Up on controller 1** with **Down on controller 2**: `$03B8` = 0 (bank 4 $8587).

The first is the round select, the second does nothing (see below).

Seen in MesenCE (26 December 2026): Start + Down on controller 1 with Right on controller 2, pressed on the title screen, opens a **round select** ("ROUND NO 1"). Up raises the number (three presses gave ROUND NO 4), Start goes on to the choice of Ricky or Mary and the game begins.

### Read again in the code (26 December 2026)

**A + Up with Down on controller 2 has no effect.** It is read on the screen where you choose the player (bank 4 $8579, a new press of A or B in `$033A`). It writes 0 to `$03B8`. Everything that uses `$03B8`:

- $F37C: when it is not 0, the word at $F39D, **FREE**, is drawn instead of the number of lives.
- $CEF0 and $CFDC: when it is not 0, no life is taken away.
- Written only at $CA40 (0) and $8597 (0). The memory is cleared at the start, so it is always 0.

So this was the makers' switch for endless lives ("FREE"). In the cartridge it writes 0, the normal value: it was switched off. To see it, write 1 to `$03B8` by hand in play.

### Taking a life

- The players' data begin at `$0474` and `$04AD`. Byte $2A is what the player is doing, byte $2D the lives: `$049E`, `$04A1` for player 1 and `$04D7`, `$04DA` for player 2.
- Bank 7 $CE56 runs while byte $2A is 0 (out of the game). A + B held: if the partner's lives are not 1, they go down by 1, yours become 1, and the partner's position is copied.

Seen in MesenCE (31 December 2026), game for two, `$04A1` = 1 by hand, then killed by the aliens: with A + B `$04A1` = 1, `$049E` = 4 and player 1 was back; without A + B `$04A1` and `$049E` stayed 0. Player 2 took a life from player 1 in the same way. Game for one: GAME OVER with A + B too.
