# Argus (J)

Argus (Japan).nes

- MD5: 851e8614b1e79124647e5f9cf59dc38f
- SHA1: 05d261fc834e348086fc3ce109404baf8dedf5a0
- SHA256: c4174587a4598e0216d83e702e75ef82703018c6c6c24729169c77c88ed081ae

## Secrets

### You cannot be killed

Hold **Select** on **controller 2** while you press **Start** on the title screen. It lasts until Reset.

The normal controller 2 of the Famicom has no Select button. You need a console with two full controllers, or a second controller in the expansion port.

Partly confirmed: the game accepted the button in the emulator. The effect comes from reading the code, and there may be ways to die that it does not cover.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $82DE, RESET $8000, IRQ $837C.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$78` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$80AF `lda $78; and #$04` lowers `$B5` to $FF. $97F6 then skips the bit in `$83` that kills you. Bit 1 of $4017 is read too.

Seen in MesenCE: `$B5` = $FF.
