# 1999 - Hore, Mitakotoka! Seikimatsu (J)

1999 - Hore, Mitakotoka! Seikimatsu (Japan).nes

- MD5: bd1c3d49fb1655b4221c69ac55298605
- SHA1: 3d7ea05daba172e7807212a8a2109fb9fa40f3bf
- SHA256: 235a86a29f2b6afda090d32afc2c138236b36aa41a6c9eba1c60c62ac8b6bfd5

## Secrets

### Sound test after the ending

1. Finish the game and let the names of the makers run through.
2. Before the last line has gone by, hold **A + B + Select + Start** together on controller 1 (a direction may be held too) and keep holding until the names stop.
3. A sound test opens. **Up** lowers the number of the music and **Down** raises it (0 to 32; Up at 0 goes to 32), **A** plays it.
4. **Right** and **Left** change the number of the sound effect (0 to 42), **B** plays it. **Select** leaves.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $FCAE, RESET $FFDD, IRQ $FD93.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $C783. held `$09` (pad 1) / `$0A` (pad 2), new `$0B`/`$0C`, repeating `$0D`/`$0E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Other checks

**A+B+Select+Start held together** on one screen (bank 13 $8F7A) sets `$069C` and `$069D` back to 0 and shows a message; without them the screen goes on normally.
From code only I cannot say which screen this is. It looks like a question about clearing something, not like a cheat. (Solved below: it is a sound test.)

### Reset

No reset trick.

### Read again in the code (26 December 2026)

The unknown screen is a **sound test at the end of the staff roll**. Bank 13 $8EA7 is the ending (called from bank 15 $D4C0). It shows the scrolling names: $8F3B waits for a frame, reads the pads ($C763) and runs $907B, until $907B returns 0 (the text is finished). Then $8F4C calls $8F7A once:

- `lda $09; and #$F0; cmp #$F0; beq $8F85; rts`: `$09` = held buttons of controller 1. All four must be held in this one frame.
- $8F85: `$069C` = 0, `$069D` = 0, then the loop at $8F9F with the repeating buttons `$0D` and the jump table $8FC9.
- $8FD7: starts sound `$069C` times 2 ($D5E1): the music number, 0 to $20 ($8FEE, $8FFC).
- $8FE2: `$95` = `$069D` times 3: the sound effect number, 0 to $2A ($900C, $901A).
- The table for $CBCF at $902B holds 80 40 08 04 01 02 20: A = play music, B = play effect, Up/Down = music number, Right/Left = effect number (routines $8FD7, $8FE2, $8FEE, $8FFC, $901A, $900C). Select = $902A, an `rts`: it leaves.

So it is a cheat after all, but not on a question screen.

To test: ending, after the last line of the staff roll (loop $8F3B), `$09` = $F0: the program reaches $8F85 and stays in $8F9F.

Seen in MesenCE (26 December 2026): the ending was called by hand from the first map (the first call of bank 0 was changed to $D4B6 in the emulator), so the names were very short. A + B + Select + Start held when they ended: a page "saundo efuku(to)" and "kyoku" (piece of music); Up: 32, Up again: 31, Right: effect 1. Without the four buttons the game went on. The sound itself was not listened to.
