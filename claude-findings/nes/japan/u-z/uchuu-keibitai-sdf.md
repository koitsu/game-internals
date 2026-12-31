# Uchuu Keibitai SDF (J)

Uchuu Keibitai SDF (Japan).nes

- MD5: cb9698deb1cabe51dab4c1837a4723f5
- SHA1: 0566f5b86f89a2e9b9c8ac383c4d06c5b9fc60b6
- SHA256: 67251a1817619896580f4da517dd3d7fee08c0788570f1b3d45cf368a2dedec1

## Secrets

### Settings and sound test

1. On the title screen hold **A + B** and press **Start** or **Select**.
2. A menu opens. **Up** and **Down** choose the line, **Left** and **Right** change the value:
   - SHOT, OPTION and CAPSULE: which button does what
   - RANK: NORMAL or HARD
   - SHOT SE, BGM and SE: sounds and music. **A** plays, **B** stops.
3. **Start** goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 5, 8x16K PRG, 16x8K CHR. NMI $EC67, RESET $F916, IRQ $ECFE.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $EC4D. `$08` new, `$06` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: settings and sound test

**On the title hold A+B and press Start or Select** (bank 5 $81D4).

A screen with five lines opens (bank 6 $BE4C):

- Up and Down: choose the line, Left and Right: change the value
- Lines: the three buttons, RANK, SHOT SE, BGM (music) and SE (sound effects)
- A: play, B: stop, Start or Select: leave

Seen in MesenCE: it is a menu for settings: SHOT, OPTION and CAPSULE (which button does what), **RANK** (NORMAL or HARD), SHOT SE, BGM and SE.
Rank was changed to HARD. Start goes back to the title.
