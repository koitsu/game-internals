# Short Order + Eggsplode! (U)

Short Order + Eggsplode! (USA).nes

- MD5: bada8b1e8483ac6293af91be331138a2
- SHA1: 197ebd6c2cd570272e81c13232eaa417c98315a3
- SHA256: 02edf1fdf1097641bf941c0aa93f06c13513c087cc3ea328a0e5c4a33b531b84

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 4x16K PRG, 4x8K CHR. NMI $C4AF, RESET $FFB0, IRQ $C4EE.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 3 $C5BA, bank 3 $C632. Buttons in `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is played on the Power Pad. `$11` = new buttons of controller 1, `$12` and `$13` = new steps on the mat, `$16` and `$18` = feet on the mat. Controller 1 is used only for Start, the pause (bank 0 $81F2). The steps are tested in the games and the menus (bank 0 $9E30, bank 2 $B7B1), one field at a time. No sequence of steps is compared with a list.
