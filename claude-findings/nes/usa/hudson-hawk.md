# Hudson Hawk (U)

Hudson Hawk (USA).nes

- MD5: 3afe269469baad4540551f1ac7264a59
- SHA1: dea3cacb510b3d332ef2d15f98399c9619877bbf
- SHA256: f61fbefd4bde16f1c9fd3660374f1e06b6426990590b198c3de27fa03a95266e

## Secrets

### Endless lives

1. On the title screen press **Up, Up, Left, Left, Right, Left, Down, Select**. A sound plays.
2. Start the game. You no longer lose lives.

After a wrong button start again. The code stays on until you go back to the title.

Confirmed: tried in the emulator. (The deaths were set off by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FE52, IRQ $C013.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $F8D9. new `$16`, held `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: endless lives

On the title screen press **Up, Up, Left, Left, Right, Left, Down, Select** (bank 6 $80DA, table $8121). A sound plays and `$F6` = $FF.
As long as it is set, the game skips the instruction that takes away a life (bank 7 $C761: `dec $F2`), so you have **endless lives**.
Pressing a wrong button before the code is finished starts it over; after the code nothing can switch it off except going back to the title.

Seen in MesenCE (26 December 2026): in the first level the hero was killed twice by hand (`$044B` = $80). With the code `$F6` = $FF and `$F2` (lives) stayed 5; without it it went to 4 and 3. Without the code the lives also went down after normal deaths (energy `$0231` lowered by hand). The sound was not checked.
