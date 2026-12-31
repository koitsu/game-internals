# Shooting Range (U)

Shooting Range (USA).nes

- MD5: 3ba25f4646fab251b54e67e942d2c275
- SHA1: faa5d4dd23b827105555c2cc6bae07556fb929ba
- SHA256: 7307dc811a96e8e452a9a9981eb29a7739ae00cd94b579d476f731134475927d

## Secrets

No secret was found. LEVEL SELECT is a line of the ordinary menu (NORMAL GAME, PARTY GAME, LEVEL SELECT).

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8894, RESET $80A0, IRQ $88DC.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $A086, bank 0 $A407. Buttons in `$5E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: LEVEL SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### LEVEL SELECT

The menu text is at bank 1 $EC84. It is the menu that every game starts with.
