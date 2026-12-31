# Karnov (U)

Karnov (USA).nes

- MD5: a7e40b7ef13bb9dae972c3558043f1c9
- SHA1: ce5da31ff7e5783d4e64b8ca015602778c22c49b
- SHA256: 0d49c1120fc13ead1efe4429f7cbb4f01b90e2486c66661c46e922dda6dc830a

## Secrets

### Stage select

1. On the title screen hold exactly **A + B + Select + Right** on controller 1.
2. Press **A** on controller 2 once for every stage you want to skip (8 at most). Three presses start at stage 4.
3. Press **Start** on controller 1.

Confirmed: tried in the emulator.

### Lose a life at once

Useful only when you are stuck.

1. During play hold **A + B** on controller 2.
2. Karnov dies, and the stage starts again with one life less.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C1DB, RESET $C000, IRQ $C200.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: $C0D6. `$1B`/`$1C` held, `$21`/`$22` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage select

On the title screen:

1. On controller 1 hold exactly **A + B + Select + Right**.
2. Press **A on controller 2** once for every stage you want to skip (8 at most).
3. Press Start on controller 1.

You start on stage 1 + the number of presses. The check is at $D169; the count is in `$43` and goes to the stage number `$61`.

Seen in MesenCE: three presses of A on controller 2 start the game with `$61` = 3, which is stage 4.

### Secret: lose a life at once

During play, hold **A + B on controller 2** ($D613). The game calls $C29D, the routine it uses when a hazard kills you, so you
lose a life. It does nothing if you are already dying or the stage is finished.

Seen in MesenCE: Karnov dies at once, the READY screen shows one life less, and the stage starts again.

### Other checks

Start pauses ($D5D2). The continue screen ($DEB2) has nothing hidden.

### Reset

No button check and no warm-start signature.
