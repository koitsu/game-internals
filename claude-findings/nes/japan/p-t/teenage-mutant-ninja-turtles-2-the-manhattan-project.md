# Teenage Mutant Ninja Turtles 2 - The Manhattan Project (J)

Teenage Mutant Ninja Turtles 2 - The Manhattan Project (Japan).nes

- MD5: 3df526ebc53c4a889ca7ffbb2603b164
- SHA1: ace1632cf755ca80e44f8538feade930319a353e
- SHA256: b9b56e3e400a395cef56fcad58e4015cbb2e4c965fe593f8a75d3e6f93d50d6d

## Secrets

On the title screen, when "1 TURTLE, 2 TURTLES, OPTION" is shown, enter one of these on controller 1. The little turtle moves while you press; that does not matter. Then press **Start** (put the turtle on 1 TURTLE first).

### Stage select

**Down, Down, Up, Up, Right, Left, Right, Left, A, B**

After you choose a turtle, a menu appears: STAGE and EXIT. **Left** and **Right** change the stage.

Confirmed: tried in the emulator.

### Number of continues

**A, B, Right, Left, Right, Left, Down, Down, Up, Up**

After you choose a turtle, a menu appears: CONTINUE and EXIT. **Left** and **Right** change the number.

Confirmed: tried in the emulator.

### A thank-you for the Konami code

**Up, Up, Down, Down, Left, Right, Left, Right, B, A**

The usual Konami code does not help you here: a page thanks you for buying the game, and the title comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 25, 16x16K PRG, 32x8K CHR. NMI $F8F9, RESET $F88B, IRQ $00E3.

Status: **read in the code; tried in MesenCE.**

`$F8`/`$F9` new, `$FA`/`$FB` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 6 $862B (runs at $A62B) compares `$F8` with four lists at $8689. A list counts only when its byte at $867D is the same as the ROM byte $FFEF, which is 1 here. `$2E` = 1 opens the menu, `$2F` is its number: 2 stage, 3 thanks, 4 continues (bank 9 $B950 to $B99F).

The first list (Up, Up, Down, Down, Left, Right, Left, Right, A, B) needs $FFEF = 0, so it does nothing here. In the American version (TMNT III, $FFEF = 0) it is the other way round: only that list works, and opens a longer menu.

### Test notes

The lists 2, 3 and 4 gave `$2E` = 1 and `$2F` = 2, 3 and 4, the first list `$2E` = 0. The two menus and the page were seen.
