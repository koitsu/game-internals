# Konamic Ice Hockey (J) (disk)

Konamic Ice Hockey (Japan).fds

- MD5: 1794cd0f37280f8e2ccb5d79d381473f
- SHA1: 7128d8bb30d6dcbbee41fd5c8d97e080836bbd9d
- SHA256: 9b7b626beab1d0fbfdc53b46cfbfed5509f7840e83b9f8bc679e050371f3ce54

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
