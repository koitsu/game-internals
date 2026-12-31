# Lutter (J) (disk)

Lutter (Japan) (Disk Writer).fds

- MD5: 3288b749c656d1dc309330ab06df2d05
- SHA1: 26be501588915378dc560add6cdcd168cc2dab12
- SHA256: 748334aa04ed1b6512630f28a8449446e8a42e389c5a8ee2e3dc1d65059e696c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $D9E9, file 16 $9418. Buttons in `$00`, `$67`, `$68`, `$0687`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
