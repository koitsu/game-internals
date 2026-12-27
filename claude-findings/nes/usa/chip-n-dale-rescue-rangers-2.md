# Chip 'n Dale Rescue Rangers 2 (U)

Chip 'n Dale - Rescue Rangers 2 (USA).nes

- MD5: e3200570577098ac9a77a8023736b711
- SHA1: f3be7e53547087ca2a7b0f9040a2bb5e8e773bd0
- SHA256: dff668a7885369bb6cbdacde8bfcbdfe8dbba26dd33bad52cd5cabefbdc86fdc

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$C003`, RESET/IRQ `$FFE0`.
Status: **from code, not yet run.**

Pad routine `$C17C`: held `$38`/`$39` (pads 1 and 2), new `$3C`/`$3D`.
Bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

No button sequence, no hidden stage select, no password, no debug menu.

### How it was checked

Buttons are read in two ways, and both were searched in all banks:

1. Normal code reading `$38`-`$3D`.
2. A small script language used for menus and cutscenes (interpreter `$DB90`, opcode table `$DB05`).
   Its opcode `$11` (`$DD43`) tests buttons: `11 <offset from $38> <mask> <address>`.

Every script test found is a single check, never a chain of different buttons:

| Script | Mask | Use |
|---|---|---|
| `$F353` | any | skip the intro scene |
| `$F3BF` | Start | leave the title |
| `$F3F8`, `$F405` | Select/Up/Down, then A/Start | choose from the menu |
| `$F4BA`, `$F81D`, `$F88E` | A | confirm |
| `$F5E8` | any | leave a screen |
| `$B69A` (bank 4) | Start | leave a screen |
| `$BC86`, `$BC93` (bank 4) | Left/Right, then A | choose between two items |

### Other checks

| Where | What |
|---|---|
| `$D206`, `$D228` | Start pauses and unpauses |
| `$D19D`, `$D234` | Select opens and closes the status screen |
| `$CF51`, `$CF5C` | B speeds up or closes text (either pad) |
| `$C5CE`, `$C5F8` | shared menu cursor |
| `$F64B` | merges the buttons of the active players for bonus games |
| bank 2 `$A846`-`$B3BE` | normal player movement |

### Reset

`$C106` clears all RAM and starts from the beginning. No reset trick.
