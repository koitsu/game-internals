# Ninja-kun - Ashura no Shou (J)

Ninja-kun - Ashura no Shou (Japan).nes

- MD5: 97a5cf2b0756602028069ddcec6299c3
- SHA1: ec8c841b374c30600e1cb4923a5d701310d286ec
- SHA256: ad037315548420ed463d271ae08225fa8b04f1861d8070201d1e4cc5def103e5

## Secrets

### A title code without a visible gain

1. On the title screen press **A, B, A, B, B, A, B, A**.
2. Press **Start**.

The only effect in the program: your score is **not** kept as the new high score. No help for the player was found.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0D0, RESET $C008, IRQ $61E3.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C2E5. `$44`, `$45`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret (effect unknown): a title code

On the title screen press **A, B, A, B, B, A, B, A**, then **Start** (bank 7 $C4AA, table $C569). `$5E` becomes 0 instead of $FF.
The only place that reads it afterwards is $D91C: with the code your score is **not** taken over as the new high score. That usually belongs to a cheat, but I did not find what the cheat gives.

Seen in MesenCE (26 December 2026): the code is accepted on the title screen (`$5E` = 0, without it $FF). The bonus game and the start looked the same as without the code.

### Reset

RESET compares `$9D`/`$9E` with $14/$22 and `$D8` with $3C. No button is involved.

### Read again

`$5E` is used only at $C4A4, $C539 and $D91C, and no indexed access to it was found. So the high score rule is everything the code does. Nothing is left to test.
