# Famicom Wars (J)

Famicom Wars (Japan).nes

- MD5: 9dad65bfaa2d11d91161b58a928a2f8b
- SHA1: 38d05f876e6873f0d1aeaa8a1d5e211dc99a4de7
- SHA256: 4d7f0449361fd8a0f3337a2e70de76445a75326316e2702126de89927bdef3e6

## Secrets

### Erase the saved game

Careful: your saved game is gone afterwards.

1. On the title menu hold **A + B** on both controllers.
2. Press **Start** for about half a second. Very short presses are missed.
3. The game shows SAVE DATA CLEARED.

Confirmed: tried in the emulator.

## Technical details

Mapper 10, 8x16K PRG, 8x8K CHR. NMI $C1ED, RESET $C10A, IRQ $C10A.

Status: **from code; the title screen code was run in MesenCE.**

Read again for this ROM: its program code is byte for byte the same as in the dump used before, so everything here applies. Only the graphics part has another size.

Pad routine: the controllers are read at bank 7 $C316. `$14`/`$15` new, `$16`/`$17` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: erase the saved game

**On the title menu hold A+B on both controllers and press Start** (bank 1 $850E-$852B).

The code at $856D sets `$6077` and `$6109` to 0, shows **SAVE DATA CLEARED** and starts again. The saved game is gone.

Seen in MesenCE: the message is **SAVE DATA CLEARED**. Press Start for about half a second, because the game misses very short presses here.
