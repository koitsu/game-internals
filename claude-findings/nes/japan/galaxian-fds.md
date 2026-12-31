# Galaxian (J) (disk)

Galaxian (Japan) (Disk Writer).fds

- MD5: efe50bb1e2e559a7693fc145fed6a5e4
- SHA1: ef88fd354a2a5a5231bc233088e9008e6fcbbe5b
- SHA256: f3fba972f44af073d01639843191a5f8db11dd88949a1e73c0e6ff2be68b204f

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret.

The hidden music of the first cartridge version is still on the disk, but the makers switched it off. This was tried in the emulator.

## Technical details

Status: **the unusual button checks that the script found were read in the code; no secret found; the Reset trick was tried in MesenCE.**

Buttons: `$EF` controller 1, `$F1` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The hidden music of the first cartridge version (45 times Reset, see [Galaxian](galaxian.md)) is still in the program of the disk: `$0115` counts the Resets, and file 2 $7E56-$7E94 tests for $2D and A + B on controller 2.
But the interrupt jumps over it ($7E53: `jmp $7E9A`), as in Rev 1 of the cartridge. In MesenCE the counter was seen counting; at 45 with A + B held the normal title screen came.
