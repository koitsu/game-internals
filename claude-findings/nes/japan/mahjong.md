# Mahjong (J)

Mahjong (Japan) (Rev 1).nes

- MD5: abbb1295845e99c8d5bdf4d26cd641a6
- SHA1: 5cfd224fdefe7d2e672d738cb9b6e3592c6ca422
- SHA256: b8ed20a0f266bd9b670df2128fbeabf7ce7e9abc3372a0f94fa38f287e6adf03

Mahjong (Japan) (Rev 2).nes

- MD5: 0648e6bdf652c24e2b1a680c890f3ec0
- SHA1: a924c5255344a62c1b2cd4c1f1ccbdcde7a6f594
- SHA256: cf932db16153aa0a303c4857d2d3819d68702693afeffe1acb8fa2f6da9545ca

Mahjong (Japan).nes

- MD5: 043e81d26cc44045ceb024c9071aca5c
- SHA1: 0ccb17c550b915e9caeba3d4d6bb7da052c37e82
- SHA256: 5cffbfe0460cd0108f1eb1274bb0118ebe9979922d46a6aeb53845c07927d404

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CE4C, RESET $CA43, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FCFB. Buttons in `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Rev 2

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CE4C, RESET $CA43, IRQ $FFF0.

The scan gives the same result as for the first ROM.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CE71, RESET $CA57, IRQ $FFF0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Mahjong (Japan) (Rev 1).nes`.
