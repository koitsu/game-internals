# Little Nemo - The Dream Master (U)

Little Nemo - The Dream Master (USA).nes

- MD5: b13469fa546240b1645e39dc0f9dc369
- SHA1: 01456a52e6f8b217a3975ba970404bf04bf51fcb
- SHA256: 308e30112311ce46acf8ce040780af8140aae80500b29a30edfc81e72fe81437

## Secrets

### Dream select

1. On the title screen after switching on or Reset, press **Up, Select, Left, Right, A, A, B**. It does not work on the title screen with the continue choice.
2. The words DREAM SELECT appear.
3. Press **A** to go to the next dream, up to the eighth. For example, twice for the third dream.
4. Press **Start** to begin there.

After a wrong button start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4D9, RESET $F444, IRQ $F9D2.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $F97F. `$25`/`$26` held, `$29`/`$2A` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: dream select

On the title screen, press **Up, Select, Left, Right, A, A, B**.

The words "DREAM SELECT" appear. Every press of **A** adds 1 to the dream (`$97`), up to the eighth. **Start** begins there.

The check is at $CA06, the list at $CAD7. A wrong button starts the list again from the beginning; Start begins the game at once.
It works only on the title screen after power-on or Reset, not on the one with the continue choice (`$93` is then not 0).

Seen in MesenCE: DREAM SELECT appears under START. Two presses of A and Start begin at the third dream, HOUSE OF TOYS.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $CA64 | Select, Start | title with the continue choice |
| $D30F | Start | pause |
| $D4F2 | Select | leave the animal; in the last dream, change the weapon |

### Reset

The RAM is cleared. No button check and no Reset counter.
