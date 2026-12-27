# Barbie (U)

Barbie (USA) (Rev 1).nes

- MD5: 79e00b14f5861780646d459467a35fb2
- SHA1: a04f4d1a57cc88bda024619ba13574e0f0d18510
- SHA256: 5202e12a9bbb2e8a94fd8bb16db1178fa2ffb3a1f14e2b430dd0942ceb33374d

Barbie (USA).nes

- MD5: 04b910bf604c3df39ea24fbdf47b0514
- SHA1: 4c3fe5f2a773da78edea36cdd9ea8ed5af66ac58
- SHA256: 9391b2a0dbcb7a87b9548171273e349c406f5a310b268b70aa9313a4ef9486e4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CCD0, RESET $FFF1, IRQ $CD19.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CFBC. Buttons in `$0465`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CCCE, RESET $FFF1, IRQ $CD17.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Barbie (USA) (Rev 1).nes`.
