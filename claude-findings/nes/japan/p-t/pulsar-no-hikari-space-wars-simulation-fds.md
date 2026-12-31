# Pulsar no Hikari - Space Wars Simulation (J) (disk)

Pulsar no Hikari - Space Wars Simulation (Japan).fds

- MD5: eb9c27d98c70d0241b6c75d8f52d32d4
- SHA1: 029cca5d0dfc5dbf7969e4b7810147fbc8b19929
- SHA256: 68084bee311456c83b7954a3ceea8ea3113f2c070800a23be331eed4268acd5d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

At the end the game can show a "SECRET CODE". That is a number for the player to read, not something to press.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The disk system BIOS reads the controllers: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The text SECRET CODE (file 14 `$C88C`) belongs to a result screen: the game computes a number from `$06DF` and `$06E0` (`$C8BB`) and shows it. It is not a button code. What the number is for was not found.
