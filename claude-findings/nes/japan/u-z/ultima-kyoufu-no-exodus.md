# Ultima - Kyoufu no Exodus (J)

Ultima - Kyoufu no Exodus (Japan).nes

- MD5: afa5db88ff714fcc70e769982c29fedf
- SHA1: 5b518260b75a7b178dced7f4753b9a532cfb26fe
- SHA256: 5f34b1bbec2173d8bf313c7571370ce54664ffc442bff583defd9a6f6db9a98d

## Secrets

### Skip the opening

Hold **B** while you switch the console on or press **Reset**. Hold it until the menu appears.

Not tried yet: this comes from reading the game's code. The American version has the same check and there it was confirmed in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $EA37, RESET $FFA0, IRQ $ED39.

Status: **read in the code.** Nothing was run.

Buttons: `$09` held, `$0A` changed. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. Pad routine: bank 11 $A500.

### Code

Bank 15 $C0CE: `lda $09`, `and #$40`, `bne $C0E3`: with B held the game goes past the opening. In the American version, [Ultima: Exodus](../../usa/u-z/ultima-exodus.md), the same code is at $C0D6.
