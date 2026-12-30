# Family Block (J)

Family Block (Japan).nes

- MD5: 5dc5b90f7df6ba2d4bbd0e51bb9d9688
- SHA1: fcec5938f902a7998fad419bf0967d92ec628b7b
- SHA256: b7195bd2e70d9020951e93877c5167bdd1427b85901e7005ed91e3b5bd5ff7f7

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $FFCA, RESET $FF50, IRQ $FFCD.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$051F`/`$0520` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game tests single buttons, any button, and Start. Nothing is compared with a list.

### Leftover

The odd banks hold a program for testing sounds, with its own pad routine ($A33F, $E33F). The game does not jump to it.
