# Phantom Fighter (U)

Phantom Fighter (USA).nes

- MD5: 642f253175fa6a7d320405eda03aec08
- SHA1: be4a1485e82e314a3448779fd903dea9cfb46897
- SHA256: c4c37210e802fe4f1afb4ab789a048925f56ce28d77f7ea13a4d378625f4e390

## Secrets

None that you can use. Two tools of the makers are still in the program, but nothing in the game starts them:

### Menu to change values (cannot be reached)

A or B on controller 2 would open a menu in which the directions change the values of the game.

From the code only.

### Jump to another town (cannot be reached)

Down on controller 2 would take you to the next town.

From the code only. In the emulator, Down on controller 2 does nothing in a normal game. We also changed the program to switch this on, but then the screen stayed black.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFB0, IRQ $0F00.

Status: **read in the code; only code that nothing calls was found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. In the password code no special word was seen, but it was not read completely.

Pad routine: bank 15 $C185. `$19` = new, `$1A` = held. Controller 2 has its own routine, bank 15 $C1D4 (`$1B`, `$1C`), which is called only from the two places below.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

15:$F5C1 moves the cursor of a menu; 2:$9424 and 13:$ACCE count how long Up or a direction is held.

### Tools of the makers

- Bank 4 $B1FD: A or B held on controller 2 opens the menu. Up and Down choose a line, Left and Right change the value, A or B on controller 1 leaves. The lists are at $B49F and $B4C4. No call to it was found.
- Bank 15 $CD1A: Down on controller 2 raises the town `$4B`. It stands right behind the `jmp $CCCE` at $CD17, so the program never gets there. The part for Up is skipped as well.

Tried in MesenCE (1 January 2027): with the jump changed to $CD1A in the emulator's memory the screen stayed black.

### Password

12 letters from an alphabet of 32 (bank 13 $B23E), decoded and tested with a checksum at bank 13 $B28E to $B405.

### The Japanese version

[Reigen Doushi (J)](../../japan/p-t/reigen-doushi.md) has the same two tools, and nothing calls them there either.
