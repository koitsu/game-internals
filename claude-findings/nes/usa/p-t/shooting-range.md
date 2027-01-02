# Shooting Range (U)

Shooting Range (USA).nes

- MD5: 3ba25f4646fab251b54e67e942d2c275
- SHA1: faa5d4dd23b827105555c2cc6bae07556fb929ba
- SHA256: 7307dc811a96e8e452a9a9981eb29a7739ae00cd94b579d476f731134475927d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

LEVEL SELECT is a line of the ordinary menu (NORMAL GAME, PARTY GAME, LEVEL SELECT).

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8894, RESET $80A0, IRQ $88DC.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $A407. New buttons of controller 1 in `$5E`. Bank 0 $A086 reads the light gun.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### LEVEL SELECT

The menu text is at bank 1 $EC84. It is the menu that every game starts with.

The uses of `$5E` are single buttons in the menus, Start to end a page, and the two characters that you choose at bank 0 $AF6A. Select is not used. Reset ($80A0) only looks for a mark (41 42 at `$0101`) that says that the memory was kept.
