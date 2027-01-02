# Super Real Baseball '88 (J)

Super Real Baseball '88 (Japan).nes

- MD5: ec8b7bbed9baa4d48e5e1e663267c871
- SHA1: 8f33bd1d582c0fd07c4b76b36c272186a8d118fe
- SHA256: 8ea837034ee5a3ce8e0f49f27356603b87757ed7d44ccc1eca5ec3835ab1364b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C01E, RESET $FF80, IRQ $FFFF.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $C54E. Held buttons in `$2D` (controller 1) and `$2E` (controller 2), new ones in `$2F` and `$30`. The computer writes its own buttons into `$2D`, `$2E` and `$30` (bank 2 $B3DB to $BD9F).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 7 $C24E: any button ends the demo and starts the program again at $FF80.
- Bank 7 $C6FA to $CD2B: the menus, the choice of the teams and the players. A chooses, B goes back.
- Bank 7 $CDB2 and $CE06: Select goes to the next page after a game; Start goes back to the title.
- Bank 7 $CFA1 and $D8FF: Start for the pause and for the change of players.
- Banks 0, 1, 2 and the rest of bank 7: throwing, batting and running.
