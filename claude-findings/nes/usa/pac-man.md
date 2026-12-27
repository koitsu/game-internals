# Pac-Man (U)

Pac-Man (USA) (Namco).nes

- MD5: 45335ac1fab5aedaf25c0388e7e2b53b
- SHA1: ef76cebddc57b7c96cfc95b55dcc712fd5934b2c
- SHA256: a72c6f56b14be0f89ac08a3417b424565cdf0e7b53a501b786b25fa704643d80

Pac-Man (USA) (Tengen).nes

- MD5: 4de4b74d41638eabb2afd25cec60a7ea
- SHA1: aa3d1672d679a5ca8625ebe67ce46d805719d3fe
- SHA256: e06a095ebc2ed50dccf1f36b6e7ada38d278b17ee3b25fd2a19ecdfed8ea9e7f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C10E, RESET $C033, IRQ $C17E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C14F. Buttons in `$4D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Tengen

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0FA, RESET $FF00, IRQ $C16A.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Pac-Man (USA) (Namco).nes`.
