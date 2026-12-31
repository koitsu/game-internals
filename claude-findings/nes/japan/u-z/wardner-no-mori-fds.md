# Wardner no Mori (J) (disk)

Wardner no Mori (Japan).fds

- MD5: 7a547dbf30be63bbf939e0f9afcc6c3f
- SHA1: 775046ad27490d657916ed39982674dda4436adb
- SHA256: a2488dc66f16dd2455fedd350603006bdbea555330d4d835047b6c2353339a6d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Select (file 1 $C419) changes to the next magic that you have.
