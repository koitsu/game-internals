# Sansuu 5 & 6 Nen - Keisan Game (J)

Sansuu 5 & 6 Nen - Keisan Game (Japan).nes

- MD5: 736fc9d73e9b93254a193993730d1523
- SHA1: b12ce30d521003d8c8e57476964defb33fb3fbf1
- SHA256: b6481582ea86f24e8a10112367a89c60e23d83c799e6c3d1c179c02a9bdde000

## Secrets

### Keep the level

Hold **Select + Start + Right** while you press **A** to begin again. By the code the game then keeps the level that was reached; normally it begins at 0.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $88C5, RESET $8000, IRQ $8054.

Status: **read in the code.** Nothing was run.

`$06`/`$07` held, `$08`/`$09` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 1 $C234: `$06` with all bits of $31 leaves `$78` and `$79` (one for each player) alone; otherwise they become 0. They choose the time and the numbers of the tasks (bank 0 $A48F, $B86A). Select + Start during a task ($C24E) ends it, an ordinary control.
