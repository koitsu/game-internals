# Samurai Sword (J) (disk)

Samurai Sword (Japan).fds

- MD5: 10c49f3e6b9cefd4769c52e044aa7692
- SHA1: 80cf0a44aed8545942d9e4f61bcf2c9fe60b1a44
- SHA256: ec0ddaf90f601f9ed166794a742e9558b6d65cb0ac442ed875155d9f1dc4bdaa

## Secrets

None that a player can use. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. A secret that is hidden in another way could still have been missed.

A code of the makers is left over on the disk, but the game never runs it: **A, B twice, Right three times, Left four times, Up five times, Down six times** (21 presses), which put another line of text on a screen that waited for Start. The beginning of this piece of program was overwritten before the disk was made. In the emulator the code did nothing on the opening screens.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; only a left-over code found; tried in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

14:$7E7E: B counts `$07` from 0 to 2 and A counts `$08` from 0 to 5; this belongs to the left-over piece below. 2:$C12A and 2:$C443 look for items.

The left-over code: files ACT.1TBL and ACT.3TBL, $7E0E: `cmp $7F75,y`, counter `y` = `inc $07`, 21 values at $7F75 (80, 40 twice, 01 three times, 02 four times, 08 five times, 04 six times); at the end `$26` / `$27` = $7F95, a text. No jump to it was found, and the bytes in front of it are not code. The screen at $7E70 with two counters is part of the same left-over piece. In MesenCE $7E0E did not run while the buttons were pressed after the opening screens.
