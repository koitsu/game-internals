# Fester's Quest (U)

Fester's Quest (USA).nes

- MD5: 3450a1cbcc1bad13f041ff283773d74e
- SHA1: d19d1ddef6a778444daa1a30601dbe723687669f
- SHA256: 0f06f047e6e7cf88d2f4963eee2df574c08e91b20ef019980268d9ba761ac889

## Secrets

### Keep your Continue after pressing Reset

You can press Reset after a game over without losing your equipment.

1. Wait until the game is over. Reset **during** play loses the game.
2. Press **Reset**.
3. In the title menu the cursor is now on CONTINUE. Choose it. You keep your health and your gun.

If you choose START instead, a new game begins.

Confirmed: tried in the emulator.

### Other secrets

No secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 1, 8x16K PRG. NMI $C364, RESET $FFF3.

Status: **from code; the Reset behaviour was run in MesenCE.**

Pad routine: bank 7 $C053, called through $C000. `$F5`/`$F6` new, `$F7`/`$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Famicom expansion port pads are merged in. Controller 2 is read but never used.

### Result: no secret codes found

### Reset keeps your Continue

After a game over, pressing Reset does not lose the Continue option:

- RESET ($C1DB) looks for $35 and $53 or $AC at $0100-$0101. If they are there, page 1 and the rest of the
  game's memory are not cleared.
- Game over (bank 4 $A7C9) sets `$0103` = 1. The title menu ($A6DB) then starts on the second choice, and choosing
  it keeps the stored equipment. Without that flag, both choices start a new game ($A73D).

So Reset **during** play loses the game, but Reset **after** a game over does not.

Seen in MesenCE, with health 4 and gun level 3 set by hand:

| Reset pressed | Cursor on the menu | Chosen | Health and gun |
|---|---|---|---|
| during play | START | START | 2 and 1, a new game |
| after a game over | CONTINUE | CONTINUE | 4 and 3, kept |
| after a game over | CONTINUE | START | 2 and 1, a new game |

`$0102` counts the Resets, but no code reads it.

### Other checks

| Where | What it does |
|---|---|
| Bank 4 $A6FF | Title menu: A, B, Select, Up or Down (mask $EC) toggles the choice |
| Bank 5 $8189 | Inside a building: D-pad turns and walks, Start opens the item menu |
| Bank 7 $CAB6, $E248 | Start opens the item menu, D-pad chooses, A, B or Select leaves it |
| Bank 7 $C322 | Select pauses, Select again continues. Nothing else is read |
| Bank 6 $B679 | Start skips the opening story |
