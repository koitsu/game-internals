# Gradius II (J)

Gradius II (Japan) (En).nes

- MD5: 2e3d053ee47ec7b58a90c132c4248684
- SHA1: 58785fce729c02c435b4ce9cacc528b57b822dae
- SHA256: 859bbc0fc5fa31dad15a4d24cd1df19140b55a2c4b4b5936eec439f035166cf7

## Secrets

### 30 lives

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** on controller 1.
   - If you skipped the opening with Start, begin at once: the title goes away after about 4 seconds.
   - If you watched the whole opening, press **Up** only once at the beginning, not twice.
2. Press **Start**.

After a wrong button the code does not work until the title starts again.

Confirmed: tried in the emulator.

### Sound test

1. On the title screen hold **A + B** and press **Start**.
2. In the list SOUND MODE:
   - **Up** and **Down**: choose one of 48 sounds
   - **B**: play
   - **A**: stop

The last line plays several pieces one after the other. To leave the screen, press **Reset**.

Confirmed: tried in the emulator.

## Technical details

Mapper 25, 8x16K PRG, 16x8K CHR. NMI $FA7F, RESET $FA03, IRQ $FB34.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $FCA9. `$F5` / `$F6` controllers 1 and 2 new, `$F7` / `$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: 30 lives

On the title screen, on controller 1: **Up, Up, Down, Down, Left, Right, Left, Right, B, A**, then Start.

$E3FB with the table at $E419. `$07FE` is set to 1 and $E45A then gives 30 lives ($1E) instead of 3. One wrong button blocks the code until the title starts again. The flag is not cleared by a game over.

- **If you skipped the opening with Start**, enter the code as written. The title goes away after about 4 seconds, so begin at once.
- **If you watched the whole opening**, press Up only once. The opening leaves 1 in `$50`, the place in the code, so the first Up already counts as done.

Seen in MesenCE: both ways set `$07FE`. In play the screen shows 27 lives, where it shows 00 without the code after the same time.

### Secret 2: sound test

On the title screen hold **A + B** and press **Start** ($E33F).

| Button | Effect |
|---|---|
| Up, Down | choose one of 48 sounds |
| B | play |
| A | stop |

The last entry plays several pieces one after the other. No button was found that leaves the screen, so Reset is needed.

Seen in MesenCE: the list is headed SOUND MODE. Its first two entries are OPTION and KUCHUSEN.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 3 $BC1D | Select, Up, Down, Start, A, B | choice of weapons before the game |
| $E904 | Select, Start | continue or end |
| bank 0 $9F8B | A | take the marked power-up |
| $E2B9, $E2E0 | Start, Select | skip the opening |

### Reset

No button is read there. RAM is checked for old values only to keep the high score.
