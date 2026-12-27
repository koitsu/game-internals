# Galaga (J) (disk)

Galaga (Japan) (Disk Writer).fds

- MD5: 8d8e58dad1241e53b3ee940fceb521fe
- SHA1: 81f36beaa914704e17d6d20ca085f29de24ca3a4
- SHA256: 3b0f42572d3160c01903e2423c55577033e66aea3635fe687804da822400fb35

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $029A, file 0 $0521. Buttons in `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
