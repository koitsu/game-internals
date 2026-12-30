# Tokoro-san no Mamoru mo Semeru mo (J)

Tokoro-san no Mamoru mo Semeru mo (Japan).nes

- MD5: 222f491ac9adadb6f911976e81133ede
- SHA1: e451dd97977dc3d8644883d90dc8f7f70537c9c1
- SHA256: 4994d4be777dc60f131ed2c74e302485eb955af260055d2925fd999ca8f56dd0

## Secrets

### Stage select

1. On the title screen press **Up, Down, Down, B, Right, A, Left**. Be quick: the title goes on by itself after a while.
2. Hold **B** and press **A**. Each press goes to the next of 14 starting places. Nothing on the screen shows the number, so count your presses.
3. Press **Start** to begin there.

If you hold **A** while you press Start, something else changes too. What it is, is not known.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $819A, RESET $8133, IRQ $8199.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $BBBA. held `$05`, new `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select

On the title screen press **Up, Down, Down, B, Right, A, Left** (bank 0 $8557, table $856A, read from the end). Then:

- **hold B and press A**: every press goes to the next of **14 starting places** (`$25`, $8571),
- **Start** begins there (list at $85AA).

Nothing on the screen shows the number. Holding **A** while you press Start also sets `$1C` = 1 ($858D); what that changes I did not find.
Be quick: after 240 steps the title screen goes on by itself.

Seen in MesenCE (26 December 2026): three presses set `$25` = 3 and the game began at another place.
