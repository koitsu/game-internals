# Raf World (J)

Rough World (Japan).nes

- MD5: f5fed1ed4ef6601dce1a45a8bc973712
- SHA1: 47621d6ed790bd873f8698671b1af99456de1db2
- SHA256: 3a467ff32b24a5131ae183d97ab06edd6f0aee1c4114b9fdb251d9b4b217cb5c

## Secrets

### Sound test and more continues

1. On the title screen press **B** exactly **33 times**.
2. Press **Start**. A menu opens. **Select** moves between its lines:

| Line | What it does |
|---|---|
| SOUND | **A** and **B** change the number (0 to 7), **Start** plays it |
| CONTINUE | **A** and **B** change the number of continues, 0 to 9 instead of the normal 3 |
| EXIT | **Start** goes back to the title |

It is the same as in the [American version](../../usa/f-j/journey-to-silius.md).

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C151, RESET $FFF3, IRQ $FFF3.

Status: **from code; the main code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C7FE. `$0162`/`$0164` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Journey to Silius.

### Secret: sound test and continues

**On the title press B exactly 33 times, then Start** (bank 1 $B411-$B43C). The menu at $B475 opens. It is the same as in the [American
version](../../usa/f-j/journey-to-silius.md): you can listen to the sounds and choose 0 to 9 continues instead of 3.

Select moves between the three lines ($B475-$B5DD):

| Line | What it does |
|---|---|
| SOUND | A and B change the number, 0 to 7. Start plays it |
| CONTINUE | A and B change the number of continues, 0 to 9 (`$BD`) |
| EXIT | Start goes back to the title |

Seen in MesenCE: 33 presses and Start open the menu (SOUND, CONTINUE, EXIT), and A raises CONTINUE from 3 to 4 (`$BD`). With 32 presses it does not open.
