# Emoyan no 10 Bai Pro Yakyuu (J)

Emoyan no 10 Bai Pro Yakyuu (Japan).nes

- MD5: 97d5d78847d348b22ce70a6dcef20462
- SHA1: 747cc6842597a1841ecba8703a72468d85abadb4
- SHA256: c8e185d93326c7cedb4f5f47bd5eea15ce32b8d7b5973ed0b1707ccc77b877b5

## Secrets

### Two people play one team

Hold **B** on controller 1 while you switch the console on or press **Reset**. With one player, **controller 2** now steers the runners. With two players, the computer does the throwing. It looks like a test of the makers.

Partly confirmed: the game accepted the button in the emulator. What it does comes from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $DE2B, RESET $C100, IRQ $DE84.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$19`/`$1A` held, `$17`/`$18` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C1D2 `lda $19; and #$40` sets `$FE` = 1; used at bank 3 $8A33 and $8D41.

Leftover: numbers for testing (bank 3 $89DA) that need `$FF`; nothing sets it.

Seen in MesenCE: `$FE` = 1.
