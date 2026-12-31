# Musashi no Ken - Tadaima Shugyou Chuu (J)

Musashi no Ken - Tadaima Shugyou Chuu (Japan).nes

- MD5: aad28c98db32a3f1b5e94e738f7f993a
- SHA1: 06c42bcd976e3b15d4fdc8873c71adcb7c94c635
- SHA256: 23475666c538c13f2748d081e56646cbb3cef3287f9a378e89aa6a71cf8580b5

## Secrets

### Shout instead of pressing B

Noise in the **microphone** of controller 2 counts as the **B** button of controller 2. So player 2 can shout instead of pressing B, for example to choose a fighter for the match of two players. The sword strike is on A, so shouting does not strike.

Confirmed: tried in the emulator with noise in the microphone.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $80A2, RESET $8000, IRQ $80A2.

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at bank 0 $80EE, bank 0 $86A0. Buttons in `$02`, `$10`, `$C0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 0 $80EE looks if bit 2 of $4016 has changed; then `$1A` = 1. $86B3: when the buttons of controller 2 are ready and `$1A` is set, 40 (B) is added to them; `$19` keeps it for a moment.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): on the screen where two players choose their fighters, noise chose one for player 2 exactly as B did; without noise nothing was chosen. In the match, the pictures after a noise while walking were the same as with B, and different from those without either.
