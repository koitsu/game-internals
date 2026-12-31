# Kieta Princess (J) (disk)

Kieta Princess (Japan).fds

- MD5: 07d6bf1266db5de287f3a8c0168321af
- SHA1: 38148d65001c9784b7ce6b59348e1bf9ddc3fff1
- SHA256: 528e089ea7510966c3f4a8511d9aaf30ae79eeb5374a12deac789d4f10cfb896

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

The game listens to the microphone somewhere. Where, and what it does, is still open.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $CF0C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 5 $CEF1 waits up to 60 frames for noise in the microphone. Only a table at $CB16 points to it; at which place in the game it is used was not found out.
