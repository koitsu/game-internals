# Pro Wres (J) (disk)

Pro Wres (Japan) (En).fds

- MD5: 4123185940971b3b5f3bbd00cbe1fdf7
- SHA1: 1ce6b58ec4ee95856012478687b6038279772b42
- SHA256: 1bdbbb2b81fb63f58650d00b30cbcba9d3bc7ac968a45402ec96c1a01fb2cd26

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $62E7. Buttons in `$40`, `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
