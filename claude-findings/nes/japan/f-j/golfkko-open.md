# Golfkko Open (J)

Golfkko Open (Japan).nes

- MD5: c26c95f0a89faec063c137c4950fcfb6
- SHA1: 89eadce251de53273ddff840bb52707b18ae47a7
- SHA256: e39937da56e1c5a345e1ec64ee3a8b1984a46855dfcc7c091489246b6e344c9d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $C0A8, RESET $C000, IRQ $C13E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 6 $BCD5. New buttons in `$39` and `$3A` (controllers 1 and 2), held ones in `$3B` and `$3C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The uses are ordinary: the menus, the choice of the club, aiming, the stroke, and Select, B and Start to look at the hole. Bank 6 $A846: in the fourth kind of game on the menu (`$05FF`, set at bank 0 $AD82), Select counts `$05FB` from 0 to 2. Otherwise `$05FB` is chosen by chance ($A80B). Its meaning was not studied.

### Another controller

The routine reads 24 bits from each port. If two of them (`$DB` and $30) have the value $10 or $20, `$D8` becomes 1: a special controller is connected. Bank 6 $A2FC then turns two numbers from 0 to 15 (`$D9`) into the four directions, so it has a stick that measures how far you push it. We do not know which controller this is. It was not tried.

### Two special holes

Bank 7 $E64D and $DE47, in the story (`$C1` = 1): on holes 16 and 17 a thing appears before the first stroke, and a text comes after it, if some conditions are met. They depend on the place in the story (`$05C7`, `$05F4`, `$0665`) and not on buttons.
