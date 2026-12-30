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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: title program `$14` held, `$16`/`$17` new; race program `$28` held, `$29` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. Only one of the three disk versions (DV 5) was read. Leftover: every press goes into a list of letters at `$0551` (file 3 $AC54), but the routine that would read it ($AC24) has no caller.
