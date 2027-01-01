# Uncharted Waters (U)

Uncharted Waters (USA).nes

- MD5: fbc0b8844db48ab0fbf7825524f775ef
- SHA1: 1e455c5bdce08b971e911f2211744b9e434ba94d
- SHA256: 8534d65168c926deb601f12df524b686c77efb63b9c9ab01485ed1db91894a6f

## Secrets

### See durability and crew of all ships in a battle

1. In a battle, when you choose an order, press **Select** and let go. Every ship on the map, also the enemy's, turns into two numbers: its durability at the top and its crew below.
2. Press **Select** again: the ships are back.
3. When you choose a place on the map (and not an order), hold **Select** instead: the ships are back when you let go.

A crew of 100 or more is shown in tens (25 means 250 to 259); this detail is from the program only.

The rest was tried in the emulator, in a battle between two small fleets that we put into the game's memory (not reached by playing).

### Finish your name at once

On the screen where you type a name, **Start** ends the name right away, so you do not have to go to the end mark. Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

### Nothing else

A typed name is compared only with the names of the other captains, so that no name is used twice. There is no special name.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 846 routines.

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **all button checks were read in the code, in the script language too; the numbers of the ships in a battle were tried in MesenCE.** The rest was not run.

Pad routine: the controllers are read at bank 31 $FA06. Buttons in `$9C`, `$9D`, `$9E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The pad routine is near bank 31 $FA06 (`$9C`-`$9E`). The scripts get the buttons with system function 16. `claude-findings/nes/koei/koeipad.py` lists the places, `claude-findings/nes/koei/koei.py` shows the scripts. For the Japanese version see [Daikoukai Jidai (J)](../../japan/a-e/daikoukai-jidai.md).

### The numbers of the ships

$18978 draws two numbers over every ship, waits for Select ($1895C) and draws the ships again. The numbers are durability (byte 0 of the ship, `$6C90`) and crew (bytes 4-5; above 99 divided by 10, with other tiles). It is called when the order list ($193D2, called by $1948F) answers -2, which is Select, and from the two routines that choose a place ($18A69, $18E19). The first wait ends at once while Select is still down, so there the numbers stay only while it is held.

Tested with `claude-findings/nes/koei/koeibattle.py UW` in MesenCE (1 January 2027): the records of two fleets of two ships (durability 60, crew 40) were written into memory, $1C99D built the battle, $1958B ran the turn of a ship, and Select was pressed on the pad. All four ships showed 60 and 40, and the screen was exactly the same as before afterwards. An earlier version of this page said that Select shows the ground under the units; that was wrong.

### The other button checks

All 23 places that read the buttons, and all callers of the small helpers, were read in the scripts. They are menus, number entries, maps and "press a button". Left and Right held in the cargo list change the amount.

All addresses here are PRG offsets. Name entry: $001F3, with Start at CPU address $82F6. The comparison of names is $040D0, called only by the character creation $041BD; it goes through the 40 other people.
