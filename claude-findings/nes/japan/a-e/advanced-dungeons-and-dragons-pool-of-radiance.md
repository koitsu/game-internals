# Advanced Dungeons & Dragons - Pool of Radiance (J)

Advanced Dungeons & Dragons - Pool of Radiance (Japan).nes

- MD5: 140d08fd110ce61019e6f2164f69cfce
- SHA1: 133b771bdeda199139b8057652a594ffb9bd65a5
- SHA256: 8499b52d3d2fad88fbfdb4bf787862b65e88b87b568a46dc8b2d374c2cc16a0b

## Secrets

No secret that you can use was found.

The game has a hidden button check for the map command **エリア** (Area): hold **Select** and press **A** on it, and the map opens even in places that forbid it. But in those places the command is missing from the menu, so you can never do it in a normal game. It worked in the emulator only after the game's memory was changed.

### Useful in combat

If you gave a fighter to the computer with **Auto**, hold **B** when it is that fighter's turn: you take control back. This is a normal function, but easy to miss.

The same code was confirmed in the emulator in the American version. The Japanese version was not run for this.

### Leftover: win every battle

The makers had a test function: hold **Select** in combat, and all enemies die at once. You win the battle and get the experience and the money.

You cannot use it in a normal game. It needs a switch in the memory that the game only ever turns off.

The same code was confirmed in the emulator in the American version, with the switch turned on by hand. The Japanese version was not run for this.

## Technical details

Mapper 4, 32x16K PRG, 16x8K CHR. NMI $F68E, RESET $F64C, IRQ $D95A.

Status: **from code; the map check was run in MesenCE.**

Pad routine: the controllers are read at bank 31 $F787. new `$19`, held `$1A` (pad 1); `$1B`/`$1C` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: a button check for the map that can not be used

The command **エリア** (Area) in the menu opens a map of the district. Some places forbid it (`$760D` not 0).
The program lets you open the map there anyway if you **hold Select and press A** on the command. But in those places **エリア is missing from the menu**, so there is
nothing to press A on. In a normal game the buttons have no use.

File bank 29 $AC64 (mapped at $8C64 when it runs) tests for exactly A + Select held (`$1A` = $A0) before it looks at `$760D`, and then changes `$78`: 1 is the map, 0 the 3D view.
The [American version](../../usa/a-e/advanced-dungeons-and-dragons-pool-of-radiance.md) has the same check, with more explanation.

Seen in MesenCE, in the city of Phlan, with `$760D` written by hand:

| `$760D` | Buttons | Result |
|---|---|---|
| 0 | A on エリア | the map opens |
| 1 before the menu is opened | - | エリア is not in the menu |
| 1 while the cursor is already on エリア | A | the 3D view stays |
| 1 while the cursor is already on エリア | Select + A | the map opens |

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| combat, bank 26 $811F-$815B | hold Select, only if `$4F` is not 0 | all fighters on the side of the enemies (bit 6 of `$710C`) get the state $83 (dead). The only write to `$4F` in the game is the 0 at bank 28 $A126, when you leave the intro |
| combat, bank 26 $822D | hold B on the turn of a fighter that the computer plays | clears bit 7 of `$710C`: you take control back |

### Reset

RAM $0000-$07FF is cleared, no reset trick.

The two combat checks were run only in the American version (`usa/a-e/advanced-dungeons-and-dragons-pool-of-radiance.md`), 26 December 2026. The code here is the same.
