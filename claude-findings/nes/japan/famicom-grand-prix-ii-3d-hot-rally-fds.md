# Famicom Grand Prix II - 3D Hot Rally (J) (disk)

Famicom Grand Prix II - 3D Hot Rally (Japan) (DV 5).fds

- MD5: 9e58c6d5ca801ea70d2347fa1338a81e
- SHA1: c10c2ea23f2a72db809cb13eedc3a399aa5074dd
- SHA256: 0f343cb030867a59998da2beac6200c8c6ec251f5e22dda501f9d163be6346c9

Famicom Grand Prix II - 3D Hot Rally (Japan) (DV 7).fds

- MD5: d6a75e0df5029474164da1ae2d35671a
- SHA1: 5771ef5b4aa3129eb5f5bb5cf22f964736204784
- SHA256: a27dffbfb6353df93eb4b8a9b816341f90675cf802d891bd9e704aaef069fdc3

Famicom Grand Prix II - 3D Hot Rally (Japan) (DV 8) (Disk Writer).fds

- MD5: abf46970690f4b4b597468c2adc2767b
- SHA1: c61d722b9da56a170dfd207391b2db0effcb3639
- SHA256: 98cc0ebf72fafb03c98d8671923635195dc301053253c13cc451416508eaacb1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $AB90, file 1 $DEB2. Buttons in `$1A`, `$28`, `$2A`, `$16`, `$29`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: DV 7

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

### Version: DV 8, Disk Writer

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Famicom Grand Prix II - 3D Hot Rally (Japan) (DV 5).fds`.
