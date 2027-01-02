# Pulsar no Hikari - Space Wars Simulation (J) (disk)

Pulsar no Hikari - Space Wars Simulation (Japan).fds

- MD5: eb9c27d98c70d0241b6c75d8f52d32d4
- SHA1: 029cca5d0dfc5dbf7969e4b7810147fbc8b19929
- SHA256: 68084bee311456c83b7954a3ceea8ea3113f2c070800a23be331eed4268acd5d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

At the end the game can show a "SECRET CODE". That is a number for the player to read, not something to press.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The text SECRET CODE (file 14 `$C88C`) belongs to a result screen: the game computes a number from `$06DF` and `$06E0` (`$C8BB`) and shows it. It is not a button code. What the number is for was not found.

### All uses of the buttons

- File 3 (TTL MAIN) $B209, $B235 and $B6D8: the title and its settings.
- File 14 (MAIN PRG) $9F22 to $9F58: Select opens a choice; Up, Down and Select are used in it.
- File 14 $B0FE, $C71C, $CAE5, $CC60, $CCB7, $CDCB and $CE9C: the rest of the game.

They are tested one button at a time. Controller 2 is not used.
