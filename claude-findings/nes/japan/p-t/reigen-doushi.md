# Reigen Doushi (J)

Reigen Doushi (Japan).nes

- MD5: 4e74727188be34026e893ce4a71df68f
- SHA1: 92a9f739693d4107ba072eeb588f7c69b0864b9e
- SHA256: a4d8b8b5285946df5aa0715852c19a955310a3a3e88357ee638c56416f741a99

## Secrets

None that you can use. Two tools of the makers are still in the program, but nothing in the game starts them. They are the same as in the American version, Phantom Fighter:

### Menu to change values (cannot be reached)

A or B on controller 2 would open a menu in which the directions change the values of the game.

From the code only.

### Jump to another town (cannot be reached)

Down on controller 2 would take you to the next town.

From the code only.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFB0, IRQ $0F00.

Status: **read in the code; only code that nothing calls was found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $C185. `$19` = new, `$1A` = held. Controller 2 has its own routine, bank 15 $C1D4 (`$1B`, `$1C`). $AA51 in bank 7, which we named here before, is not a program.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

15:$F585 moves the cursor of a menu; 2:$9424 and 13:$B1D9 count how long Up or a direction is held. The same places as in [Phantom Fighter (U)](../../usa/p-t/phantom-fighter.md).

### Tools of the makers

- Bank 4 $B9D2: A or B held on controller 2 opens the menu, whose loop is at $B9F4. No call to it was found.
- Bank 15 $CCFA: Down on controller 2 raises the town `$4B`. It stands right behind the `jmp $CCAE` at $CCF7, and nothing jumps to it. The part for Up is skipped ($CD03).

Apart from addresses, 72 of the 73 tests of the buttons are the same in both versions.
