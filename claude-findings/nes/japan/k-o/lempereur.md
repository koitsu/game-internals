# L'Empereur (J)

Empereur, L' (Japan).nes

- MD5: 8b63990edae3bbe8268f85e10234a233
- SHA1: 35120c12d77e032a0aa31b7959d951347dbfd00c
- SHA256: 820b2d02fae66f9a3cae5782c294c3e698d9c9145e1c6d4e02d9f5a7e4f75261

## Secrets

No secret code was found. One button is not explained on the screen:

### Settings in the list of orders

Press **Select** in the list of orders: the menu Function opens, with the music, the speed and saving.

Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 914 routines.

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF42.

Status: **all button checks were read in the code, in the script language too; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FA05. `$9C` holds the buttons.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

Most of the game is written in Koei's own script code, as in the American version ([lempereur.md](../../usa/k-o/lempereur.md)). In the machine code I found
only normal menu buttons. The scripts are described below.

### The scripts

All scripts that read the buttons were read, with all callers of the small helpers. They get the buttons with system function 16. `claude-findings/nes/koei/koeipad.py` lists the places, `claude-findings/nes/koei/koei.py` shows the scripts.
Select in the list of orders ($028A4 and $029CC, PRG offsets) chooses order 12 or 13, one more than the list shows; that is the menu Function ($0C000 bank, entries 2 and 6 of the table at $BA12). Select in the list of officers ($012A3) shows their other marks. Start skips the opening. No script compares two texts.
