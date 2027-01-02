# Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (J)

Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (Japan).nes

- MD5: 9a78d905e14af510649a014076e1d16f
- SHA1: f4c83bb987295e64c61f784860751a300709e22a
- SHA256: 22c51c623f614db3bc65f8e33c5e3d01380a933115285f0dfba78b91036fccda

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C17A, RESET $FFDF, IRQ $FFDF.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 2 $811C. Held buttons in `$2C` (controller 1) and `$2D` (controller 2); `$24` is both together, so each controller can do everything. `$0367` keeps the last buttons for the repeat.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Every use is ordinary: A to confirm and B to go back in the menus (bank 7 $DEA4, bank 5 $851B), the directions with a repeat ($DE7D), A to go on in the texts (bank 0 $A003), A or Start to skip the opening (bank 1 $8568), Start to skip a picture (bank 7 $D284), and Select or Start during the turns (bank 1 $AA60 and $AB13). Two animations also look at whether a button is held (bank 2 $8992 and $8CB2). Reset looks at no buttons.
