# Golf (J) (disk)

Golf (Japan) (Rev 1).fds

- MD5: 5518478491d4405d98298bc012da86a4
- SHA1: 8e84f5cc553d9bb07480bc5f92cb42e2a031eaed
- SHA256: 997df7a8fa146683a7448bb220505b454c7b1a106c00d2e43744ecfd3a0978d8

Golf (Japan).fds

- MD5: d3c9b18224b0e59f4e8a961841fd821a
- SHA1: 8a3470a4484a49dc94cfa7c5b8d568a9ed3f510a
- SHA256: 26df1fa92f9c64fa6f6e189f0b0a9279eecdfbd5e9767d5b941be5166411c00d

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: read bit by bit, A in `$2E`; there is no variable with all buttons. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
