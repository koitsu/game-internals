# Pro Wres (J) (disk)

Pro Wres (Japan) (En).fds

- MD5: 4123185940971b3b5f3bbd00cbe1fdf7
- SHA1: 1ce6b58ec4ee95856012478687b6038279772b42
- SHA256: 1bdbbb2b81fb63f58650d00b30cbcba9d3bc7ac968a45402ec96c1a01fb2cd26

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: file 1 $62C7. Controller 1: held `$3C`, new `$3D`; controller 2: `$3E`, `$3F`. File 5 $837A copies those of the player whose turn it is to `$40` and `$41`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 1 $6DEF: Start skips the title.
- File 5 $6E2E: the buttons of each player on the page for choosing; Select changes the number of players, Start begins.
- File 5 $782C: Start for the pause.
- File 5 $83C8 to $A413: the moves in the ring.
- File 8 $82D8: Start after the congratulations.

The American cartridge, [Pro Wrestling (U)](../../usa/p-t/pro-wrestling.md), has the same tests. No combination of buttons is tested outside the ring.
