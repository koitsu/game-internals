# All-Pro Basketball (U)

All-Pro Basketball (USA).nes

- MD5: 24887e096d98ef913181bc5c9910c6d4
- SHA1: bd8e7e5da242592c394172e11553ac2297013383
- SHA256: a92ec2fefce5b9ec0051ac4a4ffdbe4ac236641f80b7e666efc2e8119c0b3190

## Secrets

### Short game

Hold exactly **A + Down** on **controller 2** while you switch the console on or press **Reset**. The clock of the game now runs about twice as fast.

Partly confirmed: the game accepted the buttons in the emulator. The speed comes from reading the code. The Japanese version, [Zenbei Pro Basket](../../japan/u-z/zenbei-pro-basket.md), has the same secret.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C26C, RESET $FFD0, IRQ $C2AD.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$07` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C172 `lda $07; cmp #$84` stores 8 instead of $0F in `$E8`, the start value of the divider `$6B` of the clock.

Seen in MesenCE: `$E8` = 8.
