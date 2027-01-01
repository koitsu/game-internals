# Romance of the Three Kingdoms II (U)

Romance of the Three Kingdoms II (USA).nes

- MD5: ff9ee5c4349560eaa84dfb4db531cdc2
- SHA1: 6dda2577ea9fd655156c8cf80c18f55e28fc65c7
- SHA256: df344ed5f74e858daab37847bda5d44411e09947ecf1c16b6142d1869cf7b39a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 1171 routines.

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F671, RESET $F500, IRQ $FF66.
Status: **from code, not yet run.**

Pad routine: bank 15 $F9B9, results in $6E/$6F. Most of the game is bytecode; it reads the pad through call $EEE6 with 15.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

There is no button sequence and no unusual combination that unlocks anything.

### Other checks

| Where | What |
|---|---|
| Bank 9 $809C | Start, or Start + A, skips the opening |
| Bank 9 $86B9 | The same for the title |
| Bank 0 $BA1F | On the list of orders, Select, or Select + B, gives order $90 (`$782E`). It runs, and then the same list comes back (bank 0 $A0F1-$A104), so it does not use up your turn. B alone opens a view (bank 0 $BA77). Both are normal functions |

### Reset

No reset counter and no reset trick found.
