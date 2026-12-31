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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CE4C, RESET $CA43, IRQ $FFF0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$14` held, `$15` new, `$17` for menus. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses are ordinary: Start pauses, Select goes to the title. The recorded demo ($CA01) was not decoded.
