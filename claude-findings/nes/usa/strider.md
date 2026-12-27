# Strider (U)

Strider (USA).nes

- MD5: bc62cbfe9e49479404e55981ad708627
- SHA1: 7b482029bb0bd4f32eaca9a4896fd4e8dd0c04d0
- SHA256: 02c255a2d21105b63b460025f257c4f86ccb597c06494690aba28e6f921f5fe6

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game also has no special password.

## Technical details

Mapper 1, PRG 16 x 16K (bank 15 fixed at $C000), CHR RAM.

Status: **from code, not yet run.**

**Result: no joypad or Reset secret found.**

Pad routine $C33F/$C386. Held `$47`/`$48`, previous `$49`/`$4A`, newly pressed `$54`/`$55`
(copy in `$5A`/`$5B`). `$050E` is the held D-pad copy used for movement, with Left+Right cancelled.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Each pad is also read a second time for the Famicom expansion port. Nothing reads pad 2's variables,
so pad 2 does nothing.

### Consumers checked

| Code | Use |
|---|---|
| $C607-$C667 | Title: Select moves the cursor, Start chooses |
| $C74B | Pause (Start) |
| bank 1 $A5C3 | Select opens the status/equipment screen |
| bank 1 $A7A2, $A887, $B0EF | Status screen |
| bank 1 $AC64, $AD09, $ADB2 | Blue Dragon menu and destination choice |
| bank 1 $AE3E | File analysis screen |
| bank 1 $B197-$B25E | Password entry |
| bank 7 $80C1, $8195, $825F, $83BC | Advance text |
| bank 14 $9705, $A419 | Moves using held Down, held Up and B |

No sequence table, held start-up combination or press counter in any of them.

### Password

12 characters, bank 1 $B25E-$B32D. It holds five state bytes `$048B-$048F` (level and item flags) plus a checksum.
The first character shifts all the others. The code compares nothing against a fixed text, so
**there is no special password**. Bad entries fail the checksum, the level limit (below 10) or the reserved-bit tests.

### Leftover: four-way title cursor

$C656: if bit 7 of `$04CF` is set, the title cursor steps through 4 positions instead of 2.
Nothing in the ROM writes `$04CF`, so this is unused. Only bit 0 of the choice is ever tested ($AB09),
so the extra positions would repeat the normal two.

### Reset

$C093 clears RAM with no signature test and no counter.
