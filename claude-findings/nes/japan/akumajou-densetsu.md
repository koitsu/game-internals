# Akumajou Densetsu (J)

Akumajou Densetsu (Japan).nes

- MD5: cec72ea12b1e5c1798631c9024410f65
- SHA1: c3248da0b075ffe93f1d65aa8a1579c91e560309
- SHA256: 87d47be4241e9a3ef9d868f18d9488e850da4c6b0949092ef682f0ac96f14405

## Secrets

### Sound test

1. On the title menu hold **A** or **B** and press **Start**.
2. In the sound mode:
   - **Down**: next number, **Up**: previous number
   - **B**: play
   - **A**: stop
   - **Start**: leave

Confirmed: tried in the emulator.

### Leftover

An editor for the stage and the character is still in the game, but nothing was found that opens it. No special names, like the one in the American Castlevania III, were found.

## Technical details

Mapper 24, 16x16K PRG, 16x8K CHR. NMI $E057, RESET $E00B, IRQ $E0F5.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $E2A6. `$28` new (copy in `$F8`), `$2A` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Castlevania III.

### Secret: sound mode

**On the title menu hold A or B and press Start** (bank 15 $E405). The game goes to state $0F ($E3DD), the sound mode
(bank 12 $BC4C):

- Down: next number, Up: previous number (0-$19, in `$0780`)
- B: play, A: stop, Start: leave

### Leftover: stage and character editor

Bank 0 $8994-$8A38 is a small editor for the stage and the character. I found nothing that calls it.

### Other checks

I did not find a comparison for special names like the one in the American Castlevania III.

Seen in MesenCE (26 December 2026): A + Start on the title menu opens the sound mode. Holding B instead of A was not tried.
