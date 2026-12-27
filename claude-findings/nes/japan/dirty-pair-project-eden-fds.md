# Dirty Pair - Project Eden (J) (disk)

Dirty Pair - Project Eden (Japan) (Rev 1) (Disk Writer).fds

- MD5: 4722edf5caa94b134dbaf7d62b854283
- SHA1: 711370b62338bd063aba8594bafe813eaecd65c8
- SHA256: 48cf0267275687d4250e2bf7aad17ab51d0210436ec5b3d860b9f4e53f860fa5

Dirty Pair - Project Eden (Japan).fds

- MD5: 3339fe118797d085a272f89578f83dd4
- SHA1: 8710825437166a6c20687a9ca2d86eba5b28b26c
- SHA256: 773c225c308466a5aac9eee896f960a49a10879c5e44330038a162395374e162

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$00`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Dirty Pair - Project Eden (Japan) (Rev 1) (Disk Writer).fds`.
