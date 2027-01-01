# Daikoukai Jidai (J)

Daikoukai Jidai (Japan).nes

- MD5: 7520f16bf80a58cab28f1c6aadfa9c57
- SHA1: 30ed5fe0b37043da75e9b7b52c8a824dda57e7cb
- SHA256: 75a518f0499c75c3843f5b32e67e6509090ba225818e90d15bf2a429d82f48e1

## Secrets

### See durability and crew of all ships in a battle

1. In a battle, when you choose an order, press **Select** and let go. Every ship on the map, also the enemy's, turns into two numbers: its durability at the top and its crew below.
2. Press **Select** again: the ships are back.
3. When you choose a place on the map (and not an order), hold **Select** instead: the ships are back when you let go.

A crew of 100 or more is shown in tens (25 means 250 to 259); this detail is from the program only.

The rest was tried in the emulator, in a battle between two small fleets that we put into the game's memory (not reached by playing).

### Finish your name at once

On the screen where you type a name, **Start** ends the name right away. Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

### Nothing else

The other button checks are ordinary menus.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 835 routines.

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **all button checks were read in the code, in the script language too; the numbers of the ships in a battle were tried in MesenCE.** The rest was not run.

Buttons: `$9C`/`$9D`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is written in the bytecode of Koei; every use of its button calls was listed, and each tests one button, or any button.

### The numbers of the ships

$18983 draws two numbers over every ship ($183FE, $182EA), waits for Select ($18967) and draws the ships again. The numbers are durability (byte 0 of the ship, `$6C90`) and crew (bytes 4-5; above 99 divided by 10, with other tiles). It is called when the order list ($193DB, called by $19498) answers -2, which is Select, and from the two routines that choose a place ($18A74, $18E24). The first wait ends at once while Select is still down, so there the numbers stay only while it is held.

Tested with `claude-findings/nes/koei/koeibattle.py DJ` in MesenCE (1 January 2027): the records of two fleets of two ships (durability 60, crew 40) were written into memory, $1C9BA built the battle, $19594 ran the turn of a ship, and Select was pressed on the pad. All four ships showed 60 and 40, and the screen was exactly the same as before afterwards. An earlier version of this page said that Select shows the ground under the units; that was wrong.

### The other button checks

All 23 places that read the buttons, and all callers of the small helpers, were read in the scripts. They are menus, number entries, maps and "press a button". Left and Right held in the cargo list change the amount.

All addresses here are PRG offsets. Name entry: $0022F. The routines of the battle are the same as in the American version, [Uncharted Waters](../../usa/u-z/uncharted-waters.md).
