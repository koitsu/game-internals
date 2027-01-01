# Superman (J)

Superman (Japan).nes

- MD5: f3f9963a0819dc4debf219d50f4e6ccd
- SHA1: 27d781a35b11f60f572418a21917d501c2114d44
- SHA256: d99f3bf81ee8560107d3ef6707db44c446773557747b5e7e1628aaa7300a3050

## Secrets

### Stronger powers

You need two controllers.

1. Enter your name and choose END. Now the arrow is at your blood type (A, B, O, AB).
2. Hold exactly **A + B + Up** on **controller 2**. A small sign appears in two places.
3. Let go, and choose the blood type with controller 1.

Superman's powers now have other starting values, up to five times as high. The password remembers it.

Confirmed: tried in the emulator with blood type A. That the password remembers it comes from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E3, RESET $FFED, IRQ $EE37.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$874E `lda $F8; cmp #$C8` stores $80 in `$05D7`. $E2DF then takes the powers from the table $E321 instead of $E317 (three numbers at `$05BA`): for blood type A 500/500/320 instead of 120/100/100. They are used for movement ($99F5) and for damage ($DD65). The status screen shows another sign ($8561).

### Seen in MesenCE

Seen in MesenCE (31 December 2026): with the buttons `$05D7` = $80 and `$05BA`-`$05BF` = F4 01 F4 01 40 01; without them 0 and 78 00 64 00 64 00. The bar SUPER POWER was longer at the start of the game.
