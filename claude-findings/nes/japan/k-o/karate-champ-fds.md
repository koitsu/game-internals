# Karate Champ (J) (disk)

Karate Champ (Japan).fds

- MD5: ea2e0c2dd52a2d44bed229810c3da05c
- SHA1: 6481d88145639ef0e2b827c3b94f6454facfb017
- SHA256: bc52ce27e21f400e4304fa0fb24abfe680f103bb0fc93618a6ef49cb85b76bed

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$25` and `$26` held (controllers 1 and 2), `$2B` and `$2C` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The letters SAS in `$B9`-`$BB` (`$64FE`) are not a name: the game writes them itself at `$6EE9` before it starts again, to know that it came from there.
