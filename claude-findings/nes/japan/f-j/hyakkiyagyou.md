# Hyakkiyagyou (J)

Hyakkiyagyou (Japan).nes

- MD5: 88a39d834802f184c5de953914676981
- SHA1: 0597a1b491124467162cb89cad632da9d76ece6f
- SHA256: 8e6cbb33edbc1c4e0b3afe9db9c5be1f93333d5bbd3f6b9925294f1b90191c4d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $EBDE, RESET $EC3E, IRQ $EC15.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E267. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
