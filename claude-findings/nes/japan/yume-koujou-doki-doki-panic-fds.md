# Yume Koujou Doki Doki Panic (J) (disk)

Yume Koujou Doki Doki Panic (Japan) (DV 1).fds

- MD5: 8bbb37133ffbc3189bef2625665956e0
- SHA1: 6f227b22c1fff3b8dd9cb20ed6dfa3e4cffb91c8
- SHA256: 937894f56890d4c90d63037b656b9aede82f913c8eb1411511b6f7d52594192a

Yume Koujou Doki Doki Panic (Japan) (DV 2).fds

- MD5: dde8a651a7a57d58f1a0e6ad576f99c5
- SHA1: 138c6821ce826efd26c04c015ca6a1463ce21d87
- SHA256: f65cc381bbf79e2034d1a67dd2cd4484df4a6622c292f69067f0c85ae1017bae

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $891E. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: DV 2

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Yume Koujou Doki Doki Panic (Japan) (DV 1).fds`.
