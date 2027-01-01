# Infiltrator (U)

Infiltrator (USA).nes

- MD5: aff008665bbfb28bb1241fc7f8d6b63c
- SHA1: 26b481b98f8b8bc593c8954b596c7c82c65384d5
- SHA256: aa33eeb51c3a9d34d97fb95047a3102130059f0bd31d7354f72b416089b955d8

## Secrets

### The four passwords

The game has only four passwords: **NERV**, **HOOT**, **GUMP** and **BOMB**, in this order. Each one lets you choose a higher starting level.

These are normal passwords, not cheats: the game itself shows you the password for the next level. No secret button code was found.

From the code only, not tried.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F6A5, RESET $F70D, IRQ $F6F6.

Status: **read in the code; only normal passwords found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $F7E5. Buttons in `$00`, `$09`, `$0A`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The four short codes at bank 1 $967C (50.9, 20.3, 82.7, 27.4) are the radio frequencies of the missions.

The passwords are at bank 7 $FF45, four letters each. Bank 0 $82F6 compares the entered word with them; the number of the word + 1 goes to `$AC`, the highest level that SELECT YOUR STARTING LEVEL offers.
