# S.C.A.T. - Special Cybernetic Attack Team (U)

S.C.A.T. - Special Cybernetic Attack Team (USA).nes

- MD5: 430f0b60874cf2f3e6829013efcf2e91
- SHA1: 61db0ab351aa8d56f144ae638cade35753d78ce1
- SHA256: 5676d068aac20f5cd64739bb3ce925e15e5f765d834b40433f659daefb1fc915

## Secrets

### Level select, second character and double energy

You need two controllers.

1. On the title screen hold **A + B** on **controller 2**. You may add one or both of these:
   - **Up**: 12 energy instead of 6
   - **Right**: play as the second character (only for one player)
2. To start at a later level, hold one button on controller 1, and nothing else there:
   - **A**: level 2
   - **B**: level 3
   - **Right**: level 4
3. Press **Start** on controller 1.

If you start at level 1, you choose the character as usual.

Confirmed in the emulator: levels 2 and 4, and the double energy. Level 3 and the second character come from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05E, RESET $BFD0, IRQ $C0E2.
Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $C275 (each pad read twice). New presses in $04/$05, held buttons in $06/$07 (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: level select, character and double energy

The check at $CE28 runs once, at the moment the game starts from the title. It does nothing unless **controller 2 is holding A + B**. With those held:

| Also held | Effect |
|---|---|
| Controller 1: exactly **Start + A** | start at level 2 |
| Controller 1: exactly **Start + B** | start at level 3 |
| Controller 1: exactly **Start + Right** | start at level 4 |
| Controller 2: **Up** | 12 energy instead of 6, in one- and two-player games |
| Controller 2: **Right** (one-player game only) | play as the second character |

So: hold A + B (and Up and/or Right) on controller 2, hold A, B or Right on controller 1, and press Start.

- Controller 1 must match exactly ($06 = $90, $50 or $11), so nothing else may be held on it.
- Starting at level 2, 3 or 4 skips the opening and the character choice (bank 5 $9665). That is why Right on controller 2 exists: it makes the choice instead. In a normal start the character screen overwrites it.
- The energy is set at $CE9E (12) and $CEA3 (6), into $1C and $1D.

Seen in MesenCE: level 2 and level 4 begin directly. With Up on controller 2 the energy `$1C` is 12, and 6 without it.

### Other checks

| Where | What |
|---|---|
| $C3F0 | Select on the title: one or two players |
| $C1D9 | Start on the title |
| Bank 5 $970A | Character choice: Select changes, Start accepts |
| $CFFC | Continue screen: Select and Start |

### Reset

No reset counter and no reset trick found.
