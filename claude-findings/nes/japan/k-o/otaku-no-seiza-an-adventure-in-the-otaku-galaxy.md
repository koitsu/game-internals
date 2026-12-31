# Otaku no Seiza - An Adventure in the Otaku Galaxy (J)

Otaku no Seiza - An Adventure in the Otaku Galaxy (Japan).nes

- MD5: a277e0c877106b9f2a5047551a3d3c85
- SHA1: f6ca2f7dbcc3ae119a68acc41207a9ad875de524
- SHA256: bc2a7767750fce2ac15bb37423fa482e84c4d5b39cab5d622d8a254238b5e3fb

## Secrets

No secret that works on the cartridge was found.

### Leftover: test buttons on controller 2 (switched off)

The makers left test buttons in the game, but a value on the cartridge switches them off. With a changed copy of the game, A on controller 2 would switch one check of the game on and off, and B would jump to another part of the game.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $CD94, RESET $FFD8, IRQ $E2BC.

Status: **read in the code; the test buttons are off in this ROM.** Nothing was run.

Buttons: `$0302`, `$0303` held, `$0300`, `$0301` new (controllers 1 and 2). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Test buttons

- Bank 15 `$DCD5` and `$DCDF` test `$0301` (new on controller 2). A flips `$04AE`; when it is not 0, `$DE09` skips the call of `$C369`. B sets the state `$47` to 5. On controller 1, Start sets state 1 and Select flips `$73`.
- They only work when the ROM byte at bank 15 `$FFD0` is 0. It is `$FF`.
